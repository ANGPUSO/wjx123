# -*- coding: utf-8 -*-
"""
@Auth ： Fanghe.Lin
@File ：fakeVideoProcess.py
@IDE ：PyCharm
@Time ： 2024/10/31 9:53
@Institution: Hikvision, China
"""
from operator import index
from xml.etree.ElementPath import prepare_self

from PyQt6.QtCore import QThread
import multiprocessing
import time, datetime
import traceback
import sys, os
from secrets import token_urlsafe
import json
import re
from PyQt6.QtCore import pyqtSignal
from multiprocessing import Queue
import queue
import uuid
import requests
import socket
import asyncio
from urllib.parse import unquote, urlparse
from qdTools import LIB_ISAPI, LIB_HIKSDK
from qdTools.utils.zhimakaimen_ssh import MySShConnect
from qdTools.LogHelp import Logger
from CONFIG.fakeVideoConfig import *
from LIBS.toolComFun import get_local_ip, insert_or_update_data_to_databse
from LIBS.comClass import AutoVivification
from LIBS.toolComFun import get_current_time, notice_by_hiklink
# from SRC.alarmListenServer import AlarmListenServer
from LIBS.comClass import HTTPDigestAuth
from CONFIG import BASE_PATH, OUTPUT_BASE_PATH
from SRC.deviceBase import SshClientForLog
from CONFIG.physicalTrainingConfig import RULE_CONFIG_URL_DICT

class FakeVideoProcess(multiprocessing.Process):
    show_log = pyqtSignal(int, str, int)
    CHANNEL_ID_DICT = {
        1: 0,
        2: 1,
        3: 2,
        4: 3,
        5: 4,
    }

    def __init__(
            self,
            VCA: str,
            test_config_info: dict,
            msg_queue: Queue,
            status_queue: Queue,
            # device_cmd_queue: Queue,
            #TODO
            # 增加一个ps_queue,用于存储过视频ps流封装的状态
            status_ps_queue:Queue,
            manual_stop_flag: object,
            single_task_terminate_and_start_flag: object,
            fakevideoV40_imageShow_list:object,
            log_pipe: object,
            log_parse_id: int=1,
            log_raw_id: int=2,
            fake_video_config: dict = None,
            sample_rule_config_dict: dict=None,
            device_info_dict: dict = None,
            tool_log_path: str="",
            fakeVideotTimeout: int=180,
            eventType: str="",
            advancedConfig: dict=None,
            projectInfo: dict=None,
            *args, **kwargs
    ):
        super().__init__()
        # 智能名称
        self.VCA = VCA
        # 智能下的具体事件类型
        self.eventType = eventType
        # 智能过视频测试类型
        self.test_config_info = test_config_info
        # 过视频监听-msg队列
        self._msg_queue = msg_queue
        # 过视频监听-状态队列
        self._status_queue = status_queue
        # 过视频V4.0 私有流封装状态标志队列
        self._status_ps_queue = status_ps_queue
        # # 设备操作队列
        # self._device_cmd_queue = device_cmd_queue
        # 解析日志-id
        self._log_parse_id = log_parse_id
        # 原始日志-id
        self._log_raw_id = log_raw_id
        # 过视频参数配置
        self._fake_video_config = fake_video_config
        # 样本-规则配置映射表
        self._sample_rule_config_dict = sample_rule_config_dict
        # 手动停止标志位
        self.manual_stop_flag = manual_stop_flag
        # 单次任务终止并执行下一次任务
        self.single_task_terminate_and_start_flag = single_task_terminate_and_start_flag
        # 高级参数
        self.advancedDetectionConfigFlag = advancedConfig.get("advancedDetectionConfigFlag", False)
        self.advanceDetectionConfigList = advancedConfig.get("advancedDetectionConfigList", [])
        self.advancedSshCmdFlag = advancedConfig.get("advancedSshCmdFlag", [])
        self.advancedSshCmdList = advancedConfig.get("advancedSshCmdList", [])
        self.advancedAlarmParseFlag = advancedConfig.get("advancedAlarmParseFlag", False)
        self.advancedAlarmParseList = advancedConfig.get("advancedAlarmParseList", [])
        # 项目信息
        self.projectInfo = projectInfo
        
        # todo 过视频回传jpeg
        self.fakevideoV40_imageShow_list=fakevideoV40_imageShow_list
        print(f"FakeVideoProcess初始化时列表类型: {type(self.fakevideoV40_imageShow_list)}")
        # 测试停止标志位
        self.stop_flag = False
        # 视频样本任务id
        self.exe_id = str(uuid.uuid4())
        # 测试总任务exe_id
        self.test_exe_id = str(uuid.uuid4())
        # 登录用户
        self.login_user = str(os.getlogin())
        # 下发开始过视频报文置于before 中具体赋值
        self.start_fake_video_json = {}
        # 下发停止过视频报文
        # TODO 将停止报文初始化放在参数获取中，区别3.0 4.0
        self.stop_fake_video_json = {}
        # 设备信息
        self._device_info_dict = device_info_dict
        # 设备ip
        self._device_ip = self._device_info_dict.get("ip")
        # 设备用户名
        self._device_username = self._device_info_dict.get("username")
        # 设备密码
        self._device_password = self._device_info_dict.get("password")
        # 设备sdk端口
        self._device_sdk_port = self._device_info_dict.get("port")
        # # 设备操作线程序
        # self._device_thread = device_thread
        # 设备通道
        self._channel_id = self._device_info_dict.get("channel_id")
        # 码流录像id
        self._stream_id = self._device_info_dict.get("stream_id")
        # 设备通道号list
        self._channel_list =self._device_info_dict.get("channelList")
        # 过视频通道数量，默认1
        self._channelNum = 1
        # 过视频超时时间，默认180min
        self.fakeVideotTimeout = fakeVideotTimeout * 60
        print(f"超时时间为:{self.fakeVideotTimeout}")
        # 测试结果存储表
        self.test_result_dict = AutoVivification()
        # 测试类型标志位
        self.sshLogFlag = 0                 # 是否需要记录ssh日志
        self.sshCmdFlag = 0                 # 是否需要发送ssh命令（默认前置）
        self.sshCmdList = {}                # ssh命令信息
        self.sshCmdStep = 1                 # ssh命令列表
        self.posEnabled_V3 = 0              # 是否需要开启使能 过视频V3
        self.posEnabled_V4 = 0              # 是否需要开启使能 过视频V4
        self.isapiConfigFlag = 0            # 是否需要配置isapi
        self.isapiConfigStep = 0            # 智能场景对应的默认配置参数执行阶段 0-不执行配置 1-过视频下发前（caseBefore）2-过视频画面出现后
        self.recordFlag = 0                 # 是否录像
        self.alarmParseFlag = 0             # 是否需要解析报警  0-不解析 1-解析 2-自定义解析规则
        self.enabledClose = 0               # 测试结束后，是否关闭使能 0-不关闭 1-caseAfter中关闭
        self.pvsStartPassStatusList = []    # 过视频成功回填状态判断列表，列表中的所有状态存在且errCod与之对应才算通过
        self.alarmActivate = 0              # 是否需要布防
        self.alarmActivateAd = {}           # 布防高级参数
        self.alarmFliterCap = 0             # 工具是否过滤报警能力

        # 日志管道
        self.log_pipe = log_pipe
        # 过视频版本类型
        self.fakeVideoType=self._fake_video_config.get("fakeVideoType","")
        # # 设备报警任务下发管道-1
        # self._alarm_task_parent_pipe = None
        # # 设备报警任务下发管道-2
        # self._alarm_task_child_pipe = None
        # # 设备报警任务结果反馈管道-1
        # self._alarm_result_parent_pipe = None
        # # 设备报警任务结果反馈管道-2
        # self._alarm_result_child_pipe = None
        # 设备sdk
        self._sdk = None
        # 设备isapi
        self._isapi = None
        # 设备芝麻开门
        self._zhimakaimen = None
        # 设备ssh
        self._ssh = None
        # ssh client
        self._ssh_client = None
        # 设备ssh日志记录线程
        self._ssh_log_thread = None
        # ssh日志记录路径
        self.ssh_log_path = ""
        # 设备录像句柄
        self._record_handle = -1
        # 设备登录句柄
        self._login_handle = -1
        # 设备初始PTZ位置
        self.initPTZ = {}
        # 总测试结果
        self.testMsg = "正在测试中...."
        # 测试进度
        self.testProgress = 0

        # 本机IP
        self._local_ip = get_local_ip()
        # 设备原始数据路径
        self.raw_data_path = os.path.join(BASE_PATH, "results", self._device_ip)
        print(f"listener server status queue id:{id(self._status_queue)}")
        print(f"listener server msg queue id:{id(self._msg_queue)}")
        # 工具日志路径
        self.tool_log_path = tool_log_path

        # AIOP智能存在taskID 用于查询智能报警
        self.aiopTaskID = ""
        # AIOP能力信息
        self.aiopInfo = {}
        # 体育考智能算法检测模式
        self.PhysicalTraining_detectionMode = ""

    # def __init__(
    #         self,
    #         *args,
    #         **kwargs
    # ):
    #     super().__init__()
    #
    #     # 测试停止标志位
    #     self.stop_flag = False
    #     # 任务id
    #     self.exe_id = str(uuid.uuid4())
    #     # 下发开始过视频报文
    #     self.start_fake_video_json = START_FAKE_VIDEO_JSON
    #     # 下发停止过视频报文
    #     self.stop_fake_video_json = STOP_FAKE_VIDEO_JSON
    #     # 测试结果存储表
    #     self.test_result_dict = AutoVivification()
    #     # 设备sdk
    #     self._sdk = None
    #     # 设备isapi
    #     self._isapi = None
    #     # 设备录像句柄
    #     self._record_handle = -1
    #     # 总测试结果
    #     self.testMsg = "正在测试中...."
    #     # 本机IP
    #     self._local_ip = get_local_ip()

    def render(self, **kwargs) -> None:
        """
        :return: None
        """
        # 智能
        self.VCA = kwargs.get("VCA")
        # 智能下的算法模式
        self._mode = kwargs.get("mode")
        # 过视频监听-msg队列
        self._msg_queue = kwargs.get("msg_queue")
        # 过视频监听-状态队列
        # self._status_queue = kwargs.get("status_queue")
        # # 设备操作队列
        # self._device_cmd_queue = kwargs.get("device_cmd_queue")
        # 解析日志-id
        self._log_parse_id = kwargs.get("log_parse_id")
        # 原始日志-id
        self._log_raw_id = kwargs.get("log_raw_id")
        # 过视频参数配置
        self._fake_video_config = kwargs.get("fake_video_config")
        # 样本-规则配置映射表
        self._sample_rule_config_dict = kwargs.get("sample_rule_config_dict")
        # 手动停止标志位
        self.manual_stop_flag = kwargs.get("manual_stop_flag")
        # 单次任务终止并执行下一次任务标志位
        self.single_task_terminate_and_start_flag = kwargs.get("single_task_terminate_and_start_flag")
        # todo 回传图片jpeglist
        self.fakevideoV40_imageShow_list=kwargs.get("fakevideoV40_imageShow_list")
        # 设备信息
        self._device_info_dict = kwargs.get("device_info_dict")
        # 设备操作线程序
        # self._device_thread = kwargs.get("device_thread")
        # 设备ip
        self._device_ip = self._device_info_dict.get("ip")
        # 设备用户名
        self._device_username = self._device_info_dict.get("username")
        # 设备密码
        self._device_password = self._device_info_dict.get("password")
        # 设备sdk端口
        self._device_sdk_port = self._device_info_dict.get("port")
        # 设备通道
        self._channel_id = self._device_info_dict.get("channel_id")
        # 日志管道
        self.log_pipe = self._device_info_dict.get("log_pipe")
        # 设备原始数据路径
        self.raw_data_path = os.path.join(BASE_PATH, "results", self._device_ip)

    def _device_init(self, objList = ["isapi"], **kwargs) -> [bool, str]:
        """
        设备初始化（sdk/isapi）
        :params objList : [str] 需要初始化的设备对象列表
        **kwargs
            - sdkConfig sdk初始化需要额外传入的参数
        :return: None
        """
        init_flag = False
        errMsg = "【初始化】"
        try:
            if "sdk" in objList:
                self._sdk = LIB_HIKSDK.LIB_HIKSDK(ip=self._device_ip,
                                                 username=self._device_username,
                                                 password=self._device_password,
                                                 port=self._device_sdk_port,
                                                 ssh_enable_try=True,
                                                 **kwargs.get("sdkConfig", {})
                                                 )
                if not self._sdk.isInitOK:
                    self._sdk = None
                    errMsg += "SDK初始化失败"
                    return
    
                # sdk登录句柄更新
                self._login_handle = self._sdk.gUserId

            if "isapi" in objList:
                self._isapi = LIB_ISAPI.LIB_ISAPI(ip=self._device_ip,
                                                 username=self._device_username,
                                                 password=self._device_password
                                                 )
                if not self._isapi.IsLogin:
                    self._isapi = None
                    errMsg += "ISAPI初始化失败"
                    return

            # SSH client
            # ssh连接设备
            if "ssh" in objList:
                zhimakaimen = MySShConnect(self._device_ip, self._device_username, self._device_password)
    
                # 获取芝麻开门客户端
                flag, (ssh, client) = zhimakaimen.zhimakaimeng_debug()
                if not flag:
                    if ssh is not None and not isinstance(ssh, str):
                        ssh.close()
                        client.close()
                    ssh = None
                    client = None
                    self._zhimakaimen = None
                    errMsg += "设备SSH连接失败，无法判断是否无预览!"
                    return
                self._zhimakaimen = zhimakaimen
                self._ssh = ssh
                self._ssh_client = client
            init_flag = True
        except Exception as e:
            traceback.print_exc()
            errMsg += f"设备初始化异常:{e}!"
        finally:
            if init_flag:
                return init_flag, f"【初始化】设备{'/'.join(objList)}初始化成功!"
            else:
                return init_flag, errMsg

    def ssh_log_start(self, filePath: str="") -> [bool, str]:
        """
        设备ssh日志记录开启
        """
        try:
            if filePath != "":
                self.ssh_log_path = filePath
            else:
                if self.ssh_log_path == "":
                    nowdate_path = datetime.datetime.now().strftime('%Y-%m-%d')
                    nowdate = datetime.datetime.now().strftime('%Y%m%dT%H%M%S')

                    # 组装日志路径
                    log_path = os.path.join(BASE_PATH, "results", self._device_ip, "sshLogs")
                    if not os.path.exists(log_path):
                        os.makedirs(log_path)

                    log_name = f"{nowdate}_{self._device_ip}_ssh_log.txt"
                    self.ssh_log_path = os.path.join(log_path, log_name)

            device_ssh_thread = SshClientForLog(self._device_ip, self._device_username, self._device_password,
                                                22, self._login_handle,
                                                self.ssh_log_path)
            if device_ssh_thread:
                self.device_ssh_thread = device_ssh_thread
                self.device_ssh_thread.finished.connect(
                    lambda: self.initialize_thread_variable('self.device_ssh_thread.finished'))

                # 开启ssh使能
                # flag, msg = self.device_ssh_thread.ssh_enable()
                # if not flag:
                #     return False, f"设备ssh日志记录开启异常:{msg}!"
                self.device_ssh_thread.start()
            return True, f"设备ssh日志记录开启成功，日志路径为:{self.ssh_log_path}"
        except Exception as e:
            traceback.print_exc()
            return False, f"设备ssh日志记录开启异常:{e}!"

    def ssh_log_stop(self) -> [bool, str]:
        """
        设备ssh日志记录关闭
        """
        try:
            if self.device_ssh_thread is not None:
                self.device_ssh_thread.stop_ssh()
                return True, "设备ssh日志记录关闭成功"
            return True, "设备ssh日志记录关闭失败，未开启ssh日志线程为空!"
        except Exception as e:
            traceback.print_exc()
            return False, f"设备ssh日志记录关闭异常:{e}!"
        
    def initialize_thread_variable(self, var_name: str):
        '''
        将线程变置为None
        :params var_name: 需要重置的线程变量名
        '''
        try:
            exec(f'{var_name} = None')
            return True, f"重置线程变量{var_name}成功"
        except Exception as e:
            traceback.print_exc()
            return False, f"重置线程变量异常:{e}!"

    def get_device_info(self, paramsList: list) -> [bool, str]:
        """
        获取设备信息
        :param paramsList: 参数列表
            - model: 设备型号
            - platfromName: 设备平台
            - firmwareVersion: 软件版本号
        """
        resultDict = {
            
        }
        try:
            url = f"/ISAPI/System/deviceInfo"
            ret = self._isapi.get(url, timeout=25)
            if "</DeviceInfo>" not in ret:
                return False, f"获取设备信息失败，{ret}"
            
            if "model" in ret:
                model = re.findall(r"model>(.*?)</model>", ret)
                if len(model) > 0:
                    resultDict["model"] = model[0]
                else:
                    print(f"设备信息中未找到model字段，{ret}!")
            
            if "platformName" in ret:
                platformName = re.findall(r"platformName>(.*?)</platformName>", ret)
                if len(platformName) > 0:
                    resultDict["platformName"] = platformName[0]
                else:
                    print(f"设备信息中未找到platformName字段，{ret}!")

            if "firmwareVersion" in ret:
                firmwareVersion = re.findall(r"firmwareVersion>(.*?)</firmwareVersion>", ret)
                if len(firmwareVersion) > 0:
                    firmwareVersion = firmwareVersion[0]
                else:
                    print(f"设备信息中未找到firmwareVersion字段，{ret}!")

                firmwareReleasedDate = re.findall(r"firmwareReleasedDate>(.*?)</firmwareReleasedDate>", ret)
                if len(firmwareReleasedDate) > 0:
                    firmwareReleasedDate = firmwareReleasedDate[0]
                else:
                    print(f"设备信息中未找到firmwareReleasedDate字段，{ret}!")

                firmwareVersion = f"{firmwareVersion} {firmwareReleasedDate}"
                resultDict["firmwareVersion"] = firmwareVersion

            return True, resultDict
        except Exception as e:
            traceback.print_exc()
            errMsg = f"获取设备信息异常:{e}!"
            return False, errMsg

    def hiktest_token_get(self) -> [bool, str]:
        """
        获取hiktest的token
        :return:
            bool: 是否获取成功
            str: token
        """

        ret = None
        token_flag = False
        token_msg = ""
        content = ""
        try:
            ret = requests.post(url=GET_TOKEN_URL,
                                json=GET_TOKEN_BODY,
                                timeout=30)

            content = ret.text
            print(content)
            content = json.loads(content)
            if content.get("success") != "true":
                token_flag = False
                token_msg = f"获取token失败，{content.get('msg')}"
            else:
                token_flag = True
                token = content.get("data").get("access_token")
        except Exception as e:
            traceback.print_exc()
            token_flag = False
            token_msg = f"获取token异常{e}"
        finally:
            print(f"[method:post][url:{GET_TOKEN_URL}][putData:{GET_TOKEN_BODY}][result:{content}]")
            if ret:
                ret.close()
            if not token_flag:
                return False, token_msg
            return True, token

    def judge_device_isSupportSSH(self) -> [bool, str]:
        """
        判断设备是否支持SSH连接
        :params None
        :return:
            bool: 是否支持SSH
            str: 执行信息
        """
        try:
            # 判断SSH能力
            sshCapUrl = f'http://{self._device_ip}/ISAPI/System/Network/ssh/capabilities'
            req = requests.get(sshCapUrl,
                               auth=HTTPDigestAuth(self._device_username,
                                                   self._device_password),
                               timeout=25)
            content = req.text
            req.close()
            print(f"[method:get][url:{sshCapUrl}][putData:{''}][result:{content}]")

            sshUrl = f'http://{self._device_ip}/ISAPI/System/Network/ssh'
            req2 = requests.get(sshUrl,
                                auth=HTTPDigestAuth(self._device_username,
                                                    self._device_password),
                                timeout=25)
            content2 = req2.text
            req2.close()
            print(f"[method:get][url:{sshUrl}][putData:{''}][result:{content2}]")

            if "notSupport" in content or "invalidOperation" in content:
                print("该设备不支持SSH能力!")
                return True, False

            if '</SSH>' in content or '</SSH>' in content2:
                return True, True
            else:
                return False, "通过/ISAPI/System/Network/ssh/capabilities协议获取设备SSH能力是否支持执行失败!"
        except Exception as e:
            traceback.print_exc()
            return False, f"判断设备是否支持SSH连接操作出现异常:{str(e)}!"

    def ssh_client_retry(self, retryTimes: int=20) -> [bool, str]:
        """
        SSH连接重试
        :params retryTimes: 重试次数
        :return: [bool, str]
        """
        index = 0
        # 使用最新无预览判断命令ssh是否断连
        cmd = "ln -s /bin/da_info /bin/debug;debug test::getFrmCounte"
        ssh_flag = False
        try:
            while index <= 20 and not self.stop_flag:
                sshData = self._zhimakaimen.send_cmd(self._ssh, cmd, 1024, 10, 5)
                print(f"ssh_client_retry test sshData = {sshData}")
                if "timeout()" in sshData or "OSError('Socket is closed')" in sshData:
                    try:
                        if self._ssh:
                            self._zhimakaimen = None
                            self._ssh.close()
                            self._ssh_client.close()
                            self._ssh = None
                            self._ssh_client = None
                    except Exception as e:
                        traceback.print_exc()
                        print(f"关闭ssh连接出现异常:{str(e)}!")

                    time.sleep(2)

                    # ssh连接设备
                    zhimakaimen = MySShConnect(
                        self._device_ip,
                        self._device_username,
                        self._device_password)
                    flag, (ssh, client) = zhimakaimen.zhimakaimeng_debug()
                    if not flag:
                        if ssh is not None and not isinstance(ssh, str):
                            ssh.close()
                            client.close()
                        ssh = None
                        client = None
                        return False, "设备重新创建SSH连接失败，无法判断是否无预览!"
                    else:
                        self._zhimakaimen = zhimakaimen
                        self._ssh = ssh
                        self._ssh_client = client

                        sshData = self._zhimakaimen.send_cmd(self._ssh, cmd, 1024, 10, 5)
                        print(f"ssh_client_retry test sshData = {sshData}")
                        if "timeout()" in sshData or "OSError('Socket is closed')" not in sshData:
                            ssh_flag = True
                            return True, f"第{index}次重试SSH连接成功!"
                        else:
                            continue
                else:
                    ssh_flag = True
                    break
            if not ssh_flag:
                return False, f"SSH连接重试操作失败，重试{retryTimes}次后仍无法连接!"
            return True, "SSH连接正常!"
        except Exception as e:
            traceback.print_exc()
            return False, f"SSH连接重试操作出现异常:{str(e)}!"

    def move_files(self, src_path, dst_path) -> [bool, str]:
        """
        移动文件
        :params src_path: 源路径
        :params dst_path: 目标路径
        :return:
            bool: 是否移动成功
            str: 执行信息
        """
        try:
            # 检查源文件是否存在
            if not os.path.exists(src_path):
                return False, f"源路径{src_path}不存在!"
            os.makedirs(dst_path, exist_ok=True)
            # 移动文件
            fileList = os.listdir(src_path)
            if len(fileList) == 0:
                return True, f"源路径{src_path}下无文件,无需移动!"
            for item in fileList:
                src_item = os.path.join(src_path, item)
                dst_item = os.path.join(dst_path, item)
                os.rename(src_item, dst_item)
            return True, f"移动文件夹{src_path}下的文件至{dst_path}操作成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"移动文件夹{src_path}下的文件至{dst_path}操作出现异常:{str(e)}!"

    def rm_files(self, path) -> [bool, str]:
        """
        删除文件夹下的所有文件
        :param path:
        :return:
        """
        try:
            fileList = os.listdir(path)
            for item in fileList:
                item_path = os.path.join(path, item)
                if os.path.isfile(item_path):
                    os.remove(item_path)
            return True, f"删除文件夹{path}下的所有文件操作成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"删除文件夹{path}下的所有文件操作出现异常:{str(e)}!"

    def dsp_lostPreview_judge(self, channelID: int=1) -> [bool, object]:
        """
        设备通道是否无预览判断
        :params channelID: 通道ID，默认为1
        :return:
            bool: 是否支持无预览判断
            object: 执行信息

            --------- 示例 --------
            [True, [False, False, "设备不支持判断无预览命令!"]]
            [True, [True, True, "设备支持无预览，继续测试!"]]
            [False, f"设备通过无预览命令判断各通道是否无预览操作时出现异常:{str(e)}!"]
            ----------------------

            第一个bool代表是否执行成功
            第二个object代表执行信息
                第一个bool代表是否支持无预览的判断，支持为True，不支持为False
                第二个bool代表判断后是否为无预览，无预览为True，预览正常为False
                第三个str代表执行信息
        """
        # ssh = None
        # client = None
        try:
            sshFlag, sshMsg = self.judge_device_isSupportSSH()
            if not sshFlag:
                return False, sshMsg
            elif not sshMsg:
                return True, [False, False, "设备不支持SSH连接，无法判断是否无预览，默认继续测试!"]
            else:
                print("设备支持SSH连接，开始判断是否无预览")

            # 最新无预览判断命令
            cmd = "ln -s /bin/da_info /bin/debug;debug test::getFrmCounte"

            # 判断是否支持无预览判断命令
            sshData = self._zhimakaimen.send_cmd(self._ssh, cmd, 1024, 10, 5)
            print(f"sshData = {sshData}")
            if "maxEnChanNo" not in sshData:
                # if ssh:
                #     ssh.close()
                #     client.close()
                return True, [False, False, "设备不支持判断无预览命令!"]

            # 兼容陈天泳工提出的“测试针对 通道不是相机自己的,不做码流是否存在的判断”
            # 通道数优先基于/ISAPI/System/capabilities协议的videoEncodeChannel的获取结果
            # 否则基于ssh命令获取的结果作为通道能力
            url_chan_flag = False
            chanCapUrl = f"/ISAPI/System/capabilities"
            ret = self._isapi.isapi_get(chanCapUrl,
                                 path=[".//videoEncodeChannel"],
                                 type=["attrib"],
                                 attrib=['opt'])
            print(f"[method:get][url:{chanCapUrl}][ret:{ret}]")
            if not ret['success']:
                msg = f"设备通过{chanCapUrl}协议获取支持视频参数显示的通道的能力集协议执行失败:{ret['msg']}!"
                print(msg)
            else:
                url_chan_flag = False
                try:
                    EnChanNoList = ret['data'][0][0].split(',')
                    getMaxEnChanNo = max([int(i) for i in EnChanNoList])
                    print(
                        f"设备通过{chanCapUrl}协议获取到的设备通道数maxEnChanNo={getMaxEnChanNo}!"
                    )

                    # 发送ssh命令并收集打印
                    sshData = self._zhimakaimen.send_cmd(self._ssh, cmd, 1024, 10, 5)
                    print(f"sshData = {sshData}")
                    if "maxEnChanNo" not in sshData:
                        return True, [False, False, "设备不支持判断无预览命令!"]

                    vFrmCounterDict = {}
                    vFrmCounterList = re.findall(
                        "chanel \[(.*?)] vFrmCounter = (.*?)\r\n", sshData, re.S)

                    for i in vFrmCounterList:
                        if i[0] in EnChanNoList:
                            vFrmCounterDict[i[0]] = [i[1]]

                    url_chan_flag = True
                except Exception as e:
                    traceback.print_exc()
                    print(
                        f"设备解析videoEncodeChannel节点下的支持视频参数显示的通道的能力集时出现异常:{e}")
                    url_chan_flag = False

            if not url_chan_flag:
                # 发送ssh命令并收集打印
                sshData = self._zhimakaimen.send_cmd(self._ssh, cmd, 1024, 10, 5)
                print(f"sshData = {sshData}")
                if "maxEnChanNo" not in sshData:
                    # if ssh:
                    #     ssh.close()
                    #     client.close()
                    return True, [False, False, "设备不支持判断无预览命令!"]

                getMaxEnChanNo = int(
                    re.findall("maxEnChanNo = (.*?)\r\n", sshData, re.S)[0])
                print(f"通过无预览判断命令获取到的设备通道数maxEnChanNo={getMaxEnChanNo}!")

                vFrmCounterDict = {}
                vFrmCounterList = re.findall(
                    "chanel \[(.*?)] vFrmCounter = (.*?)\r\n", sshData, re.S)

                for i in vFrmCounterList:
                    vFrmCounterDict[i[0]] = [i[1]]

            index = 1
            lostPreview = True
            okList = []
            while index <= 20:
                sshData = self._zhimakaimen.send_cmd(self._ssh, cmd, 1024, 10, 5)
                print(f"sshData = {sshData}")
                if "timeout()" in sshData or "OSError('Socket is closed')" in sshData:
                    try:
                        if self._ssh:
                            self._zhimakaimen = None
                            self._ssh.close()
                            self._ssh_client.close()
                            self._ssh = None
                            self._ssh_client = None
                    except Exception as e:
                        traceback.print_exc()
                        print(f"关闭ssh连接出现异常:{str(e)}!")

                    time.sleep(2)

                    # ssh连接设备
                    zhimakaimen = MySShConnect(
                        self._device_ip,
                        self._device_username,
                        self._device_password)
                    flag, (ssh, client) = zhimakaimen.zhimakaimeng_debug()
                    if not flag:
                        if ssh is not None and not isinstance(ssh, str):
                            ssh.close()
                            client.close()
                        ssh = None
                        client = None
                        return False, "设备重新创建SSH连接失败，无法判断是否无预览!"
                    else:
                        self._zhimakaimen = zhimakaimen
                        self._ssh = ssh
                        self._ssh_client = client
                    continue
                if "maxEnChanNo" not in sshData:
                    print("无预览判断命令发送后的打印中没有看到相关打印信息, 尝试重新发送!")
                    time.sleep(3)
                    index += 1
                    continue

                vFrmCounterList = re.findall(
                    "chanel \[(.*?)] vFrmCounter = (.*?)\r\n", sshData, re.S)

                for i in vFrmCounterList:
                    if i[0] not in vFrmCounterDict:
                        continue
                    if i[0] in okList:
                        continue
                    elif vFrmCounterDict[i[0]][-1] == i[1]:
                        print(f"设备通道{i[0]}连续获取到的无预览判断参数值相同, 尝试重新发送!")
                        vFrmCounterDict[i[0]].append(i[1])
                    else:
                        vFrmCounterDict.pop(i[0])
                        okList.append(i[0])

                if len(okList) != int(getMaxEnChanNo):
                    time.sleep(3)
                    index += 1
                    continue

                lostPreview = False
                break

            print(f"无预览命令获取到的设备各通道的vFrmCounter参数字典为:{vFrmCounterDict}")
            if lostPreview:
                for item in [
                    "dsp_debug gme", "dsp_debug gme_fld",
                    "debug test::getFrmCounte", "getPreviewStatus",
                    "dsp_debug dtom_stream", "dsp_debug venc_status",
                    "dsp_debug sdk_venc", "cat /proc/driver/bind_all",
                    "dsp_debug dtom_fld_stream", "dsp_debug gfov",
                    "top -n 1"
                ]:
                    print(f"-----------开始发送SSH命令:{item}-----------")
                    sshData = self._zhimakaimen.send_cmd(self._ssh, item, 2048, 10, 5)
                    print(sshData)
                    print(f"-----------完成发送SSH命令:{item}-----------")
                return True, [
                    True, True,
                    f"连续1分钟通过无预览判断命令判断到设备通道{','.join(list(vFrmCounterDict.keys()))}出现无预览"
                ]

            return True, [True, False, "设备各通道预览正常!"]
        except Exception as e:
            traceback.print_exc()
            return False, f"设备通过无预览命令判断各通道是否无预览操作时出现异常:{str(e)}!"
        # finally:
            # try:
            #     if ssh and not isinstance(ssh, str):
            #         ssh.close()
            # except Exception as e:
            #     print(str(e))
            # try:
            #     if client and not isinstance(client, str):
            #         client.close()
            # except Exception as e:
            #     print(str(e))

    def judge_device_PvGoing_port(self, port=41010) -> [bool, str]:
        """测试设备过视频端口是否能够正常通信"""
        s = None
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.connect((self._device_ip, port))
            print(f"设备过视频端口{port}可以正常通信!")
            return True, True
        except Exception as e:
            print(traceback.print_exc())
            msg = f"设备过视频端口{port}无法正常通信, 无法进行过视频操作:{e}!"
            print(msg)
            return False, msg
        finally:
            try:
                if s:
                    s.close()
            except Exception as e:
                print(str(e))

    def device_fakeVideoServer_enabled(self, enabled: bool = "true") -> [bool, str]:
        """
        开启/关闭过视频服务
        :param enabled:开启/关闭
        :return:
            bool: 是否开启关闭成功
            str：执行信息
        """
        enabled_dict = {
            "true": 1,
            "false": 0
        }
        enabled_cn_dict = {
            "true": "开启",
            "false": "关闭"
        }
        msg = ""
        try:
            # 下发命令前，ssh重连
            sshFlag, sshMsg = self.ssh_client_retry()
            if not sshFlag:
                self.stop_flag = True
                return False, sshMsg
            if self.fakeVideoType == "3.0":
                if len(self._channel_list) == 1:
                    cmd = f"dsp_debug set_pv_net 0 {enabled_dict.get(enabled)}"
                    sshData = self._zhimakaimen.send_cmd(self._ssh, cmd)
                    time.sleep(2)
                    print(f"pv_net sshData = {sshData}")
                    # if "pv_net server create success" not in sshData:
                    #     if "dsp_pv_net_start" not in sshData:
                    #         print(
                    #             f"发送的命令set_pv_net返回中没有查询到预期的dsp_pv_net_start字符,{enabled_cn_dict.get(enabled)}过视频服务失败!")
                    #         self.display_logs(0,
                    #                           f"通过SSH发送(set_pv_net){enabled_cn_dict.get(enabled)}通道{int(self._channel_id)}过视频服务(主通道)失败！！",
                    #                           self._log_parse_id)
                    #         return False, f"发送的命令set_pv_net返回中没有查询到预期的dsp_pv_net_start字符,{enabled_cn_dict.get(enabled)}过视频服务失败!"
                    #     else:
                    #         print(f"设备通道{int(self._channel_id)}支持过视频！！")
                    #         self.display_logs(0,
                    #                           f"通过SSH发送(set_pv_net){enabled_cn_dict.get(enabled)}通道{int(self._channel_id)}过视频服务(主通道)成功！！",
                    #                           self._log_parse_id)
                    #         return True, f"使用ssh命令({cmd}){enabled_cn_dict.get(enabled)}过视频服务(主通道)成功!"
                else:
                    cmd = f"dsp_debug dtom_pv_net {int(self._channel_id)} {enabled_dict.get(enabled)}"
                    sshData = self._zhimakaimen.send_cmd(self._ssh, cmd)
                    time.sleep(2)
                    print(f"dsp_debug dtom_pv_net recv {sshData}")

                # 判断过视频端口是否开启，开启认为过视频开始生效
                if enabled == "true":
                    portFlag, portMsg = self.judge_device_PvGoing_port()
                    if not portFlag:
                        return False, portMsg


                if len(self._channel_list) == 1:
                    return True, f"使用ssh命令({cmd}){enabled_cn_dict.get(enabled)}过视频服务(主通道)成功!"
                else:
                    return True, f"使用ssh命令(dsp_debug dtom_pv_net){enabled_cn_dict.get(enabled)}过视频服务成功!"

                # if "pv_net server create success" not in sshData:
                #     print(f"通过SSH发送{cmd} 开启通道{int(self._channel_id)}过视频服务失败，需要通过set_pv_net 命令{enabled_cn_dict.get(enabled)}过视频服务(主通道)")
                #     self.display_logs(0,f"通过SSH发送{cmd} {enabled_cn_dict.get(enabled)}通道{int(self._channel_id)}过视频服务失败，需要通过set_pv_net 命令{enabled_cn_dict.get(enabled)}过视频服务(主通道)",self._log_parse_id)
                #     sshData = self._zhimakaimen.send_cmd(
                #         self._ssh, f"dsp_debug set_pv_net 0 {enabled_dict.get(enabled)}")
                #     print(f"set_pv_net sshData = {sshData}")
                #     if "dsp_pv_net_start" not in sshData:
                #         print(f"发送的命令set_pv_net返回中没有查询到预期的dsp_pv_net_start字符,{enabled_cn_dict.get(enabled)}过视频服务失败!")
                #         self.display_logs(0,
                #                           f"通过SSH发送(set_pv_net){enabled_cn_dict.get(enabled)}通道{int(self._channel_id)}过视频服务(主通道)失败！！",
                #                           self._log_parse_id)
                #         return False,f"发送的命令set_pv_net返回中没有查询到预期的dsp_pv_net_start字符,{enabled_cn_dict.get(enabled)}过视频服务失败!"
                #     else:
                #         print(f"设备通道{int(self._channel_id)}支持过视频！！")
                #         self.display_logs(0,
                #                           f"通过SSH发送(set_pv_net){enabled_cn_dict.get(enabled)}通道{int(self._channel_id)}过视频服务(主通道)成功！！",
                #                           self._log_parse_id)
                #         return True,f"使用ssh命令({cmd}){enabled_cn_dict.get(enabled)}过视频服务(主通道)成功!"
                # else:
                #     print(f"设备通道{int(self._channel_id)}支持过视频！！")
                #     self.display_logs(0,
                #                       f"通过SSH发送(dtom_pv_net){enabled_cn_dict.get(enabled)}通道{int(self._channel_id)}过视频服务成功！！",
                #                       self._log_parse_id)


            else:
                # 4.0 dsp_debug pvs_set_status 0 1
                # cmd = f"dsp_debug set_pvs {int(self._channel_id) - 1} {enabled_dict.get(enabled)}"
                # cmd = f"dsp_debug set_pvs 0 {enabled_dict.get(enabled)}"

                # TODO 先走主通道
                # cmd = f"dsp_debug pvs_set_status {int(self._channel_id) - 1} {enabled_dict.get(enabled)}"
                cmd = f"dsp_debug pvs_set_status 0 {enabled_dict.get(enabled)}"

                sshData = self._zhimakaimen.send_cmd(
                    self._ssh, cmd)
                print(f"dsp_debug set_pvs sshData = {sshData}")

                if "dsp_pv_net_start." not in sshData:
                    print(
                        f"发送的命令(dsp_debug set_pvs)返回中没有查询到预期的dsp_pv_net_start字符,{enabled_cn_dict.get(enabled)}过视频服务v4.0失败!")
                    self.display_logs(0,
                                      f"通过SSH发送(dsp_debug set_pvs){enabled_cn_dict.get(enabled)}通道{int(self._channel_id)}过视频服务v4.0失败！！",
                                      self._log_parse_id)
                    return False, f"发送的命令(dsp_debug set_pvs)返回中没有查询到预期的dsp_pv_net_start字符,{enabled_cn_dict.get(enabled)}过视频服v4.0务失败!"
                else:
                    print(
                        f"发送的命令(dsp_debug set_pvs)返回中没有查询到预期的dsp_pv_net_start字符,{enabled_cn_dict.get(enabled)}过视频服务v4.0成功!")
                    self.display_logs(0,
                                      f"通过SSH发送(dsp_debug set_pvs){enabled_cn_dict.get(enabled)}通道{int(self._channel_id)}过视频服务v4.0成功！！",
                                      self._log_parse_id)
                    return True, f"发送的命令(dsp_debug set_pvs)返回中没有查询到预期的dsp_pv_net_start字符,{enabled_cn_dict.get(enabled)}过视频服务v4.0成功!"

            # 执行命令
            # msg = self._zhimakaimen.send_cmd(self._ssh, cmd)
            # print(f"{cmd}:{msg}")
            # config_check_keyword = f"pv_enable {enabled_dict.get(enabled)}"
            # if config_check_keyword not in msg:
            #     return False, f"使用ssh命令({cmd}){enabled_cn_dict.get(enabled)}过视频服务后未获取到{config_check_keyword}字段!"
            # return True, f"使用ssh命令({cmd}){enabled_cn_dict.get(enabled)}过视频服务成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"{enabled_cn_dict.get(enabled)}过视频服务异常:{e}!"

    def change_video_resolution(
            self,
            channel_id: int=1,
            stream_id: int=1,
            resolution: list=None
    ) -> [bool, object]:
        """
        修改设备分辨率，保证设备不黑屏，若指定了分辨率，则切换至指定的分辨率，若不指定，则切换至除当前分辨率之外的其他分辨率再切回来
        :param channel_id: 通道id，默认为1
        :param stream_id: 码流id，默认为1（主码流）
        :param resolution: 分辨率，[3860, 2160]
        :return:
            bool: 是否执行成功
            object: 执行结果
                执行成功，且配置成功: True, [True, str]
                执行成功，但是未配置成功: True, [False, str]
                执行失败: False, str
        """
        streamIdDict = {1: "主码流", 2: "子码流", 3: "三码流", 4: "四码流", 5: "五码流"}
        defaultResolution = None
        try:
            curStreamName = streamIdDict[stream_id]
            # 1、判断设备当前通道能力
            mainStreamUrl = '/ISAPI/Streaming/channels'
            ret = self._isapi.get(mainStreamUrl)
            print(f"[method:get][url:{mainStreamUrl}][ret:{ret}]")
            if f"<id>{channel_id}0{stream_id}</id>" not in ret:
                msg = f"通道{channel_id}没有{stream_id}码流!"
                return True, [False, msg]

            chanlCapUrl = f'/ISAPI/Streaming/channels/{channel_id}0{stream_id}/capabilities'
            cap = self._isapi.get(chanlCapUrl)
            print(f"[method:get][url:{chanlCapUrl}][ret:{cap}]")
            if "</StreamingChannel>" not in cap:
                msg = f"通道{channel_id}{curStreamName}获取视频参数能力协议执失败:{self._isapi.get_xml_subStatusCode(cap)}!"
                return True, [False, msg]

            if '</Video>' not in cap:
                msg = f"通道{channel_id}{curStreamName}不支持视频功能!"
                return True, [False, msg]

            if '</videoResolutionWidth>' not in cap:
                msg = f"通道{channel_id}{curStreamName}不支持分辨率功能!"
                return True, [False, msg]

            # 2.获取当前通道分辨率能力集
            ret = self._isapi.isapi_get(chanlCapUrl,
                                 path=[
                                     ".//Video/videoResolutionWidth",
                                     ".//Video/videoResolutionHeight",
                                     ".//Video/videoResolutionWidth",
                                     ".//Video/videoResolutionHeight"
                                 ],
                                 type=["attrib", "attrib", "value", "value"],
                                 attrib=['opt', 'opt'])
            print(f"[method:get][url:{chanlCapUrl}][ret:{cap}]")
            if not ret['success']:
                msg = f"通道{channel_id}{curStreamName}获取视频分辨率能力集协议执行失败:{ret['msg']}!"
                return True, [False, msg]

            videoResolutionWidth = ret['data'][0][0].split(",")
            videoResolutionHeight = ret['data'][1][0].split(",")
            defaultWidth = ret['data'][2][0]
            defaultHeight = ret['data'][3][0]

            # 3.获取码流默认参数
            ResolutionUrl = f'/ISAPI/Streaming/channels/{channel_id}0{stream_id}'
            ret = self._isapi.isapi_get(ResolutionUrl)
            print(f"[method:get][url:{ResolutionUrl}][ret:{ret}]")
            if not ret['success']:
                msg = f'通道{channel_id}获取{curStreamName}默认参数协议执行失败:{ret["msg"]}!'
                return True, [False, msg]
            defaultResolution = ret["data"]

            change_width, change_height = "", ""
            if resolution is not None:
                if resolution[0] not in videoResolutionWidth or resolution[1] not in videoResolutionHeight:
                    msg = f"通道{channel_id}{curStreamName}不支持分辨率{resolution[0]}*{resolution[1]}!"
                    return True, [False, msg]
                change_width, change_height = resolution[0], resolution[1]
            else:
                for i in range(len(videoResolutionWidth)):
                    if videoResolutionWidth[i] == defaultWidth and \
                            videoResolutionHeight[i] == defaultHeight:
                        continue
                    change_width, change_height = videoResolutionWidth[i], videoResolutionHeight[i]
                    break

            if change_width == "" or change_height == "":
                msg = f"通道{channel_id}{curStreamName}获取没有可以用于配置的分辨率信息!"
                return True, [False, msg]


            xpath = [
                "//*[local-name()='videoResolutionWidth']",
                "//*[local-name()='videoResolutionHeight']"
            ]
            value = [change_width, change_height]

            response = self._isapi.set_by_xpath(ResolutionUrl, xpath, value)
            print(f"[method:set][url:{ResolutionUrl}][ret:{response}]")
            if 'OK' not in response:
                msg = f'通道{channel_id}{curStreamName}修改分辨率为{videoResolutionWidth[i]}*{videoResolutionHeight[i]}协议执行失败:{self._isapi.get_xml_subStatusCode(response)}!'
                return True, [False, msg]

            time.sleep(0.5)

            # 4、分辨率配置确认
            ret = self._isapi.isapi_get(ResolutionUrl,
                                 path=[
                                     ".//Video/videoResolutionWidth",
                                     ".//Video/videoResolutionHeight"
                                 ],
                                 type=["value", "value"])
            print(f"[method:get][url:{ResolutionUrl}][ret:{ret}]")
            if not ret['success']:
                msg = f'通道{channel_id}{curStreamName}修改分辨率为{videoResolutionWidth[i]}*{videoResolutionHeight[i]}后重新获取视频分辨率参数协议执行失败:{ret["msg"]}!'
                return True, [False, msg]

            CurWidth, CurHeight = ret['data']
            CurWidth = CurWidth[0]
            CurHeight = CurHeight[0]
            if CurWidth != change_width or CurHeight != change_height:
                msg = f'通道{channel_id}{curStreamName}修改分辨率为{change_width}*{change_height}后重新获取视频分辨率参数校验失败,当前分辨率为:{CurWidth}*{CurHeight}!'
                return True, [False, msg]
            if resolution is None:
                msg = f"通道{channel_id}{curStreamName}修改分辨率为{change_width}*{change_height}成功（配置后恢复为原始分辨率）!"
            else:
                msg = f"通道{channel_id}{curStreamName}修改分辨率为{change_width}*{change_height}成功!"
            return True, [True, msg]
        except Exception as e:
            traceback.print_exc()
            return False, f"修改设备分辨率异常:{e}!"
        finally:
            # 5、恢复默认分辨率
            if resolution is None and defaultResolution is not None:
                ret = self._isapi.put(ResolutionUrl, defaultResolution)
                print(f"[method:put][url:{ResolutionUrl}][putData:{json.dumps(defaultResolution)}][ret:{ret}]")
                print(f"恢复默认分辨率:{ret}")

    def getAIOP_info(self, MPName: str="") -> [bool, str]:
        """
        获取AIOP引擎信息
        :param MPName: 智能分析模块名称
        :return:
            bool: 是否执行成功
            object: 执行结果或引擎信息
        """
        runningStatus = 1
        returnDict = {}
        url = f"/ISAPI/Intelligent/AIOpenPlatform/algorithmModel/engines?format=json"
        try:
            ret = self._isapi.get(url)
            if "LoadingInfoList" not in ret:
                return False, f"获取AIOP引擎信息失败:{ret}!"
            
            ret = json.loads(ret)
            loadingList = ret.get("LoadingInfoList", [])
            if len(loadingList) == 0:
                return True, "当前无AIOP引擎信息"
            
            for i in range(len(loadingList)):
                subDict = loadingList[i]
                if subDict["MPName"] == MPName and subDict["status"] == runningStatus:
                    returnDict["engine"] = subDict["engine"]
                    returnDict["MPName"] = subDict["MPName"]
                    returnDict["status"] = subDict["status"]
                    returnDict["MPID"] = subDict["MPID"]
                    return True, returnDict
        except Exception as e:
            traceback.print_exc()
            return False, f"获取AIOP引擎信息异常:{e}!"

    def getAIOP_SortMsg(self, engineID: int) -> [bool, bool]:
        """
        获取AIOP引擎的模型类型
        :param engineID: 引擎ID
        :return:
            bool: 是否执行成功
            object: 模型类型,True-编排模型，False-非编排模型
        """
        try:
            url = f"/ISAPI/Intelligent/AIOpenPlatform/capabilities?format=json&engine={engineID}"
            ret = self._isapi.get(url)
            # if "engineList" not in ret:
            #     return False, f"获取AIOP引擎模型类型信息失败:{ret}!"
            capabilities = json.loads(ret)
            if "isSupportAlgSorting" in capabilities and capabilities["isSupportAlgSorting"] == True:
                return True, True
            return True, False
            
        except Exception as e:
            traceback.print_exc()
            msg = f"获取AIOP引擎的模型类型异常:{e}!"
            return False, msg

    def getAIOP_AlgorithmInfo(self) -> [bool, dict]:
        """
        获取AIOP引擎的模型信息
        """
        try:
            url = f"/ISAPI/Intelligent/AIOpenPlatform/algorithmModel/management?format=json"
            ret = self._isapi.get(url)
            if "AlgorithmModels" not in ret:
                return False, f"获取AIOP引擎模型信息失败:{self._isapi.get_subStatusCode(ret)}!"
            ret = json.loads(ret)
            return True, ret
        except Exception as e:
            traceback.print_exc()
            msg = f"获取AIOP的模型管理信息异常:{e}!"
            return False, msg

    def config_total(self, rule_config_file_path) -> [bool, str]:
        """设备配置总入口"""
        try:
            if self.VCA == "ElevatorRunningDetection-aiop-1":
                configFlag, configMsg = self.ElevatorRunningDetection_nonVehicles_config(
                    channelID=self._channel_id,
                    config_payload_path=rule_config_file_path
                )
            elif self.VCA == "Smart":
                configFlag, configMsg = self.Smart_config(
                    channelID=self._channel_id,
                    config_payload_path=rule_config_file_path,
                    eventType=self.eventType,
                    enabled=True
                )
            elif self.VCA == "Smart-ATK":
                configFlag, configMsg = self.Smart_ATK_config(
                    channelID=self._channel_id,
                    config_payload_path=rule_config_file_path,
                    eventType=self.eventType,
                    regionId=1,
                    enabled=True
                )
            elif self.VCA == "personDensityQueueLeavePosition":
                configFlag, configMsg = self.personDensityQueueLeavePosition_config(
                    regionID=1,
                    eventType=self.eventType,
                    channelID=self._channel_id,
                    config_payload_path=rule_config_file_path)
            elif self.VCA == "personDensity":
                configFlag, configMsg = self.personDensity_config(
                    regionID=1,
                    channelID=self._channel_id,
                    config_payload_path=rule_config_file_path)
            elif self.VCA == "verticalPeopleCounting":
                configFlag, configMsg = self.counting_config(
                    channelID=self._channel_id,
                    config_payload_path=rule_config_file_path,
                    enabled=True
                )
            elif self.VCA == "multidimensionalPeopleCounting":
                configFlag, configMsg = self.counting_config(
                    channelID=self._channel_id,
                    config_payload_path=rule_config_file_path,
                    enabled=True
                )
            elif self.VCA == "heelPDC":
                configFlag, configMsg = self.counting_config(
                    channelID=self._channel_id,
                    config_payload_path=rule_config_file_path,
                    enabled=True
                )
            elif self.VCA == "gaugeRead":
                configFlag, configMsg = self.gaugeRead_config(
                    channelID=self._channel_id,
                    config_payload_path=rule_config_file_path,
                    enabled=True
                )
            elif self.VCA == "PhysicalTraining":
                self.PhysicalTraining_detectionMode = ""
                configFlag, configMsg = self.Phy_config(
                    channelID=self._channel_id,
                    config_payload_path=rule_config_file_path,
                    eventType=self.eventType,
                    enabled=True
                )
            else:
                configFlag, configMsg = self.configDetectionRule(
                    VCA=self.VCA,
                    channelID=self._channel_id,
                    config_payload_path=rule_config_file_path
                )
            printType = 0 if configFlag else 2
            self.display_logs(printType, configMsg, self._log_parse_id)
            if not configFlag:
                return False, configMsg
            else:
                return True, configMsg
        except Exception as e:
            traceback.print_exc()
            return False, f"设备参数配置异常:{e}!"

    def ElevatorRunningDetection_nonVehicles_config(self, channelID: int, config_payload_path: str) -> [bool, str]:
        """
        电梯半球智能-电瓶车人体检测配置
        :params channelID: 通道号
        :params config_payload_path: 配置报文文件路径
        :return: bool, str
        """
        try:
            # 1.查询aiop任务ID
            taskIdUrl = f"/ISAPI/Intelligent/AIOpenPlatform/videoTask?format=json"
            capRet = self._isapi.get(taskIdUrl)
            capRet = json.loads(capRet)
            capRet = capRet.get("Tasks", {})[0].get("taskID", "")
            if capRet == "":
                return False, f"【电梯半球-电瓶车人体检测】获取aiop任务ID失败,无法进行配置!"

            self.aiopTaskID = capRet

            # 2.规则配置
            configUrl = f"/ISAPI/Intelligent/AIOpenPlatform/AIRuleConfig/task/{capRet}/channels/{channelID}?format=json"
            json_flag, json_msg = self.trans_ruleTxt_to_json(config_payload_path)
            if not json_flag:
                return False, f"单个过视频任务开始前初始化将规则配置文件转为json失败:{json_msg}!"

            ret = self._isapi.put(configUrl, json.dumps(json_msg))
            print(f"[method:put][url:{configUrl}][putData:{json.dumps(json_msg)}][ret:{ret}]")

            if "ok" not in ret:
                return False, f"为{self.VCA}智能配置规则信息失败:{ret}!"

            response = self._isapi.get(configUrl)
            print(f"[method:get][url:{configUrl}][ret:{response}]")

            # 3.其他参数使能配置（默认开启）
            # 获取AIOP视频任务信息能力
            capUrl = f"/ISAPI/Intelligent/AIOpenPlatform/videoTask/capabilities?format=json"
            capJson = self._isapi.get(capUrl)
            capJson = json.loads(capJson)
            alarmTargetOverlayList = capJson.get("alarmTargetOverlay", {}).get("@opt", [])
            if "true" not in alarmTargetOverlayList and True not in alarmTargetOverlayList:
                msg = f"通道{channelID}AIOP视频任务信息能力中alarmTargetOverlayList参数不支持开启,无法进行配置!"
                self.display_logs(1, msg, self._log_parse_id)
            alarmRuleOverlayList = capJson.get("alarmRuleOverlay", {}).get("@opt", [])
            if "true" not in alarmRuleOverlayList and True not in alarmRuleOverlayList:
                msg = f"通道{channelID}AIOP视频任务信息能力中alarmRuleOverlay参数不支持开启,无法进行配置!"
                self.display_logs(1, msg, self._log_parse_id)
            debugEnabledList = capJson.get("debugEnabled", {}).get("@opt", [])
            if "true" not in debugEnabledList and True not in debugEnabledList:
                msg = f"通道{channelID}AIOP视频任务信息能力中debugEnabled参数不支持开启,无法进行配置!"
                self.display_logs(1, msg, self._log_parse_id)
            frameList = capJson.get("frameRate", {}).get("@opt", [])
            if len(frameList) == 0:
                msg = f"通道{channelID}AIOP视频任务信息能力中frameRate参数不支持配置,无法进行配置!"
                self.display_logs(1, msg, self._log_parse_id)
                
            if len(frameList) == 0 or len(alarmTargetOverlayList) == 0 or len(alarmRuleOverlayList) == 0 or len(debugEnabledList) == 0:
                return True, f"通道{channelID}AIOP视频任务信息能力中部分参数不支持配置,无法进行配置!"

            # 查询aiop engineID
            MPName = f"电瓶车人数"
            aiopFlag, aiopMsg = self.getAIOP_info(MPName)
            if not aiopFlag:
                return False, f"【电梯半球-电瓶车人体检测】获取aiop引擎ID失败,无法进行配置!{aiopMsg}"
            engineID = aiopMsg.get("engine", "")
            if engineID == "":
                return False, f"【电梯半球-电瓶车人体检测】获取aiop引擎ID失败,无法进行配置!"
            
            # 查询该为编排模型还是非编排模型
            if self.aiopInfo.get("isSupportAlgSorting") is None:
                AlgSortFlag, AlgSortMsg = self.getAIOP_SortMsg(engineID)
                if not AlgSortFlag:
                    return False, f"【电梯半球-电瓶车人体检测】获取aiop引擎编排模型信息失败:{AlgSortMsg}!"
            
            # 查询模型能力
            if self.aiopInfo.get("algorithmCapInfo") is None:
                AlgInfoFlag, AlgInfoMsg = self.getAIOP_AlgorithmInfo()
                if not AlgInfoFlag:
                    return False, f"【电梯半球-电瓶车人体检测】获取aiop模型管理信息失败:{AlgInfoMsg}!"

            # 该协议不支持GET，智能直接配置
            videoTaskParamsUrl = f"/ISAPI/Intelligent/AIOpenPlatform/videoTask/{capRet}?format=json"
            DATA = {
                "engine": int(engineID),
                "channel": [
                    int(channelID)
                ],
                "TimeRange": [
                    {
                        "week": 1,
                        "beginTime": "00:00",
                        "endTime": "24:00"
                    },
                    {
                        "week": 2,
                        "beginTime": "00:00",
                        "endTime": "24:00"
                    },
                    {
                        "week": 3,
                        "beginTime": "00:00",
                        "endTime": "24:00"
                    },
                    {
                        "week": 4,
                        "beginTime": "00:00",
                        "endTime": "24:00"
                    },
                    {
                        "week": 5,
                        "beginTime": "00:00",
                        "endTime": "24:00"
                    },
                    {
                        "week": 6,
                        "beginTime": "00:00",
                        "endTime": "24:00"
                    },
                    {
                        "week": 7,
                        "beginTime": "00:00",
                        "endTime": "24:00"
                    }
                ],
                "frameRate": frameList[0],
                "alarmTargetOverlay": True,
                "alarmRuleOverlay": True,
                "debugEnabled": True,
                "taskID": capRet
            }
            ret = self._isapi.put(videoTaskParamsUrl, json.dumps(DATA))
            print(f"[method:put][url:{videoTaskParamsUrl}][putData:{json.dumps(DATA)}][ret:{ret}]")
            if "ok" not in ret:
                return False, f"【电梯半球-电瓶车人体检测】高级参数配置信息失败:{ret}!"

            if self.aiopInfo.get("isSupportAlgSorting") is None and \
                    self.aiopInfo.get("algorithmCapInfo") is None:
                self.aiopInfo = {
                    "isAIOP": True,
                    "isSupportAlgSorting": AlgSortMsg,
                    "algorithmCapInfo": AlgInfoMsg,
                    "MPID": aiopMsg["MPID"]
                }

            return True, "【电梯半球-电瓶车人体检测】规则配置成功！"
        except Exception as e:
            traceback.print_exc()
            return False, f"【电梯半球-电瓶车人体检测】规则配置异常:{e}!"

    def Smart_config(
            self,
            channelID: int,
            config_payload_path: str='',
            eventType: str='FieldDetection',
            regionId: int=1,
            enabled:bool=True
    ) -> [bool, str]:
        """
        周界智能-配置
        :params channelID: 通道号
        :params config_payload_path: 配置报文文件路径
        :params eventType: 触发事件类型, 区域入侵（FieldDetection）/越界侦测（LineDetection）
        :params regionId: 区域ID
        :return: bool, str
        """
        calibrationsDATA ="""
        <?xml version: "1.0" encoding="UTF-8"?>
        <SmartCalibrationList>
            <SmartCalibration>
                <ID>1</ID>
                <FilterSize>
                    <MinTargetSize>
                        <RegionCoordinatesList>
                            <RegionCoordinates>
                                <positionX>0</positionX>
                                <positionY>0</positionY>
                            </RegionCoordinates>
                            <RegionCoordinates>
                                <positionX>0</positionX>
                                <positionY>0</positionY>
                            </RegionCoordinates>
                            <RegionCoordinates>
                                <positionX>0</positionX>
                                <positionY>0</positionY>
                            </RegionCoordinates>
                            <RegionCoordinates>
                                <positionX>0</positionX>
                                <positionY>0</positionY>
                            </RegionCoordinates>
                        </RegionCoordinatesList>
                    </MinTargetSize>
                    <MaxTargetSize>
                        <RegionCoordinatesList>
                            <RegionCoordinates>
                                <positionX>0</positionX>
                                <positionY>1000</positionY>
                            </RegionCoordinates>
                            <RegionCoordinates>
                                <positionX>1000</positionX>
                                <positionY>1000</positionY>
                            </RegionCoordinates>
                            <RegionCoordinates>
                                <positionX>1000</positionX>
                                <positionY>0</positionY>
                            </RegionCoordinates>
                            <RegionCoordinates>
                                <positionX>0</positionX>
                                <positionY>0</positionY>
                            </RegionCoordinates>
                        </RegionCoordinatesList>
                    </MaxTargetSize>
                </FilterSize>
            </SmartCalibration>
            <SmartCalibration>
                <ID>2</ID>
                <FilterSize>
                    <MinTargetSize>
                        <RegionCoordinatesList>
                            <RegionCoordinates>
                                <positionX>0</positionX>
                                <positionY>0</positionY>
                            </RegionCoordinates>
                            <RegionCoordinates>
                                <positionX>0</positionX>
                                <positionY>0</positionY>
                            </RegionCoordinates>
                            <RegionCoordinates>
                                <positionX>0</positionX>
                                <positionY>0</positionY>
                            </RegionCoordinates>
                            <RegionCoordinates>
                                <positionX>0</positionX>
                                <positionY>0</positionY>
                            </RegionCoordinates>
                        </RegionCoordinatesList>
                    </MinTargetSize>
                    <MaxTargetSize>
                        <RegionCoordinatesList>
                            <RegionCoordinates>
                                <positionX>0</positionX>
                                <positionY>1000</positionY>
                            </RegionCoordinates>
                            <RegionCoordinates>
                                <positionX>1000</positionX>
                                <positionY>1000</positionY>
                            </RegionCoordinates>
                            <RegionCoordinates>
                                <positionX>1000</positionX>
                                <positionY>0</positionY>
                            </RegionCoordinates>
                            <RegionCoordinates>
                                <positionX>0</positionX>
                                <positionY>0</positionY>
                            </RegionCoordinates>
                        </RegionCoordinatesList>
                    </MaxTargetSize>
                </FilterSize>
            </SmartCalibration>
            <SmartCalibration>
                <ID>3</ID>
                <FilterSize>
                    <MinTargetSize>
                        <RegionCoordinatesList>
                            <RegionCoordinates>
                                <positionX>0</positionX>
                                <positionY>0</positionY>
                            </RegionCoordinates>
                            <RegionCoordinates>
                                <positionX>0</positionX>
                                <positionY>0</positionY>
                            </RegionCoordinates>
                            <RegionCoordinates>
                                <positionX>0</positionX>
                                <positionY>0</positionY>
                            </RegionCoordinates>
                            <RegionCoordinates>
                                <positionX>0</positionX>
                                <positionY>0</positionY>
                            </RegionCoordinates>
                        </RegionCoordinatesList>
                    </MinTargetSize>
                    <MaxTargetSize>
                        <RegionCoordinatesList>
                            <RegionCoordinates>
                                <positionX>0</positionX>
                                <positionY>1000</positionY>
                            </RegionCoordinates>
                            <RegionCoordinates>
                                <positionX>1000</positionX>
                                <positionY>1000</positionY>
                            </RegionCoordinates>
                            <RegionCoordinates>
                                <positionX>1000</positionX>
                                <positionY>0</positionY>
                            </RegionCoordinates>
                            <RegionCoordinates>
                                <positionX>0</positionX>
                                <positionY>0</positionY>
                            </RegionCoordinates>
                        </RegionCoordinatesList>
                    </MaxTargetSize>
                </FilterSize>
            </SmartCalibration>
            <SmartCalibration>
                <ID>4</ID>
                <FilterSize>
                    <MinTargetSize>
                        <RegionCoordinatesList>
                            <RegionCoordinates>
                                <positionX>0</positionX>
                                <positionY>0</positionY>
                            </RegionCoordinates>
                            <RegionCoordinates>
                                <positionX>0</positionX>
                                <positionY>0</positionY>
                            </RegionCoordinates>
                            <RegionCoordinates>
                                <positionX>0</positionX>
                                <positionY>0</positionY>
                            </RegionCoordinates>
                            <RegionCoordinates>
                                <positionX>0</positionX>
                                <positionY>0</positionY>
                            </RegionCoordinates>
                        </RegionCoordinatesList>
                    </MinTargetSize>
                    <MaxTargetSize>
                        <RegionCoordinatesList>
                            <RegionCoordinates>
                                <positionX>0</positionX>
                                <positionY>0</positionY>
                            </RegionCoordinates>
                            <RegionCoordinates>
                                <positionX>1000</positionX>
                                <positionY>0</positionY>
                            </RegionCoordinates>
                            <RegionCoordinates>
                                <positionX>1000</positionX>
                                <positionY>1000</positionY>
                            </RegionCoordinates>
                            <RegionCoordinates>
                                <positionX>0</positionX>
                                <positionY>1000</positionY>
                            </RegionCoordinates>
                        </RegionCoordinatesList>
                    </MaxTargetSize>
                </FilterSize>
            </SmartCalibration>
        </SmartCalibrationList>
        """
        try:
            if enabled:
                # 1.配置最大最小框
                maxMinFrameUrl = f"/ISAPI/Smart/channels/{channelID}/calibrations/{eventType}"
                ret = self._isapi.put(maxMinFrameUrl, calibrationsDATA)
                print(f"[method:put][url:{maxMinFrameUrl}][putData:{json.dumps(calibrationsDATA)}][ret:{ret}]")
                if "OK" not in ret:
                    return False, f"设备通道{channelID}配置Smart事件{eventType}最大最小框协议执行失败:{self._isapi.get_xml_subStatusCode(ret)}!"

                ret = self._isapi.get(maxMinFrameUrl)
                print(f"[method:get][url:{maxMinFrameUrl}][ret:{ret}]")

                # 报文路径不为空，根据路径保温信息进行配置
                if config_payload_path not in [None, '', "", "\n"]:
                    # 2.配置检测框
                    eventUrl = f"/ISAPI/Smart/{eventType}/{channelID}"
                    # if eventType == "LineDetection":
                    #     eventUrl = f"/ISAPI/Smart/{eventType}/{channelID}/LineItem/{regionId}"
                    # else:
                    #     eventUrl = f"/ISAPI/Smart/{eventType}/{channelID}/regions/{regionId}"

                    # 加载报文
                    with open(config_payload_path, 'r') as f:
                        DATA = f.read()

                    ret = self._isapi.put(eventUrl, DATA)
                    print(f"[method:put][url:{eventUrl}][putData:{json.dumps(DATA)}][ret:{ret}]")
                    if "OK" not in ret:
                        return False, f"设备通道{channelID}配置Smart事件{eventType}检测区域协议执行失败:{self._isapi.get_xml_subStatusCode(ret)};"

                    time.sleep(2)

                    ret = self._isapi.get(eventUrl)
                    print(f"[method:get][url:{eventUrl}][ret:{ret}]")
                    return True, f"设备通道{channelID}配置Smart事件{eventType}检测区域成功!"
                else:
                    eventUrl = f"/ISAPI/Smart/{eventType}/{channelID}"
                    DATA = self._isapi.get(eventUrl)
                    if "</enabled>" not in DATA:
                        return False, f"设备通道{channelID}获取Smart事件{eventType}检测使能为{enabled}失败:未在报文中检索到enabled字段;"

                    # 非贪婪模式匹配
                    DATA = re.sub("<enabled>[a-zA-Z]*</enabled>", "<enabled>true</enabled>", DATA)
                    ret = self._isapi.put(eventUrl, DATA)
                    print(f"[method:put][url:{eventUrl}][putData:{json.dumps(DATA)}][ret:{ret}]")
                    if "OK" not in ret:
                        return False, f"设备通道{channelID}配置Smart事件{eventType}检测使能为{enabled}失败:{self._isapi.get_xml_subStatusCode(ret)};"

                    time.sleep(2)

                    ret = self._isapi.get(eventUrl)
                    print(f"[method:get][url:{eventUrl}][ret:{ret}]")
                    return True, f"设备通道{channelID}配置Smart事件{eventType}检测使能为{enabled}失败成功!"
            else:
                # 2.配置检测框
                eventUrl = f"/ISAPI/Smart/{eventType}/{channelID}"
                DATA = self._isapi.get(eventUrl)
                if "<enabled>true</enabled>" not in DATA:
                    return False, f"设备通道{channelID}获取Smart事件{eventType}检测使能为{enabled}失败:未在报文中检索到enabled字段;"

                DATA = DATA.replace("<enabled>true</enabled>", "<enabled>false</enabled>")
                ret = self._isapi.put(eventUrl, DATA)
                print(f"[method:put][url:{eventUrl}][putData:{json.dumps(DATA)}][ret:{ret}]")
                if "OK" not in ret:
                    return False, f"设备通道{channelID}配置Smart事件{eventType}检测使能为{enabled}失败:{self._isapi.get_xml_subStatusCode(ret)};"

                time.sleep(2)

                ret = self._isapi.get(eventUrl)
                print(f"[method:get][url:{eventUrl}][ret:{ret}]")
                return True, f"设备通道{channelID}配置Smart事件{eventType}检测使能为{enabled}失败成功!"

        except Exception as e:
            traceback.print_exc()
            return False, f"【{self.VCA}】规则配置异常:{e}!"

    def Smart_ATK_config(
            self,
            channelID: int,
            config_payload_path: str='',
            eventType: str='FieldDetection',
            regionId: int=1,
            enabled:bool=True
    ) -> [bool, str]:
        """
        Smart ATK 配置
        :param channelID: 通道ID
        :param config_payload_path: 配置报文文件路径
        :param eventType: 智能事件类型
        :param regionId: 区域ID
        :param enabled: 是否使能
        :return:
        """
        calibrationsDATA = """
                <?xml version: "1.0" encoding="UTF-8"?>
                <SmartCalibrationList>
                    <SmartCalibration>
                        <ID>1</ID>
                        <FilterSize>
                            <MinTargetSize>
                                <RegionCoordinatesList>
                                    <RegionCoordinates>
                                        <positionX>0</positionX>
                                        <positionY>0</positionY>
                                    </RegionCoordinates>
                                    <RegionCoordinates>
                                        <positionX>0</positionX>
                                        <positionY>0</positionY>
                                    </RegionCoordinates>
                                    <RegionCoordinates>
                                        <positionX>0</positionX>
                                        <positionY>0</positionY>
                                    </RegionCoordinates>
                                    <RegionCoordinates>
                                        <positionX>0</positionX>
                                        <positionY>0</positionY>
                                    </RegionCoordinates>
                                </RegionCoordinatesList>
                            </MinTargetSize>
                            <MaxTargetSize>
                                <RegionCoordinatesList>
                                    <RegionCoordinates>
                                        <positionX>0</positionX>
                                        <positionY>1000</positionY>
                                    </RegionCoordinates>
                                    <RegionCoordinates>
                                        <positionX>1000</positionX>
                                        <positionY>1000</positionY>
                                    </RegionCoordinates>
                                    <RegionCoordinates>
                                        <positionX>1000</positionX>
                                        <positionY>0</positionY>
                                    </RegionCoordinates>
                                    <RegionCoordinates>
                                        <positionX>0</positionX>
                                        <positionY>0</positionY>
                                    </RegionCoordinates>
                                </RegionCoordinatesList>
                            </MaxTargetSize>
                        </FilterSize>
                    </SmartCalibration>
                    <SmartCalibration>
                        <ID>2</ID>
                        <FilterSize>
                            <MinTargetSize>
                                <RegionCoordinatesList>
                                    <RegionCoordinates>
                                        <positionX>0</positionX>
                                        <positionY>0</positionY>
                                    </RegionCoordinates>
                                    <RegionCoordinates>
                                        <positionX>0</positionX>
                                        <positionY>0</positionY>
                                    </RegionCoordinates>
                                    <RegionCoordinates>
                                        <positionX>0</positionX>
                                        <positionY>0</positionY>
                                    </RegionCoordinates>
                                    <RegionCoordinates>
                                        <positionX>0</positionX>
                                        <positionY>0</positionY>
                                    </RegionCoordinates>
                                </RegionCoordinatesList>
                            </MinTargetSize>
                            <MaxTargetSize>
                                <RegionCoordinatesList>
                                    <RegionCoordinates>
                                        <positionX>0</positionX>
                                        <positionY>1000</positionY>
                                    </RegionCoordinates>
                                    <RegionCoordinates>
                                        <positionX>1000</positionX>
                                        <positionY>1000</positionY>
                                    </RegionCoordinates>
                                    <RegionCoordinates>
                                        <positionX>1000</positionX>
                                        <positionY>0</positionY>
                                    </RegionCoordinates>
                                    <RegionCoordinates>
                                        <positionX>0</positionX>
                                        <positionY>0</positionY>
                                    </RegionCoordinates>
                                </RegionCoordinatesList>
                            </MaxTargetSize>
                        </FilterSize>
                    </SmartCalibration>
                    <SmartCalibration>
                        <ID>3</ID>
                        <FilterSize>
                            <MinTargetSize>
                                <RegionCoordinatesList>
                                    <RegionCoordinates>
                                        <positionX>0</positionX>
                                        <positionY>0</positionY>
                                    </RegionCoordinates>
                                    <RegionCoordinates>
                                        <positionX>0</positionX>
                                        <positionY>0</positionY>
                                    </RegionCoordinates>
                                    <RegionCoordinates>
                                        <positionX>0</positionX>
                                        <positionY>0</positionY>
                                    </RegionCoordinates>
                                    <RegionCoordinates>
                                        <positionX>0</positionX>
                                        <positionY>0</positionY>
                                    </RegionCoordinates>
                                </RegionCoordinatesList>
                            </MinTargetSize>
                            <MaxTargetSize>
                                <RegionCoordinatesList>
                                    <RegionCoordinates>
                                        <positionX>0</positionX>
                                        <positionY>1000</positionY>
                                    </RegionCoordinates>
                                    <RegionCoordinates>
                                        <positionX>1000</positionX>
                                        <positionY>1000</positionY>
                                    </RegionCoordinates>
                                    <RegionCoordinates>
                                        <positionX>1000</positionX>
                                        <positionY>0</positionY>
                                    </RegionCoordinates>
                                    <RegionCoordinates>
                                        <positionX>0</positionX>
                                        <positionY>0</positionY>
                                    </RegionCoordinates>
                                </RegionCoordinatesList>
                            </MaxTargetSize>
                        </FilterSize>
                    </SmartCalibration>
                    <SmartCalibration>
                        <ID>4</ID>
                        <FilterSize>
                            <MinTargetSize>
                                <RegionCoordinatesList>
                                    <RegionCoordinates>
                                        <positionX>0</positionX>
                                        <positionY>0</positionY>
                                    </RegionCoordinates>
                                    <RegionCoordinates>
                                        <positionX>0</positionX>
                                        <positionY>0</positionY>
                                    </RegionCoordinates>
                                    <RegionCoordinates>
                                        <positionX>0</positionX>
                                        <positionY>0</positionY>
                                    </RegionCoordinates>
                                    <RegionCoordinates>
                                        <positionX>0</positionX>
                                        <positionY>0</positionY>
                                    </RegionCoordinates>
                                </RegionCoordinatesList>
                            </MinTargetSize>
                            <MaxTargetSize>
                                <RegionCoordinatesList>
                                    <RegionCoordinates>
                                        <positionX>0</positionX>
                                        <positionY>0</positionY>
                                    </RegionCoordinates>
                                    <RegionCoordinates>
                                        <positionX>1000</positionX>
                                        <positionY>0</positionY>
                                    </RegionCoordinates>
                                    <RegionCoordinates>
                                        <positionX>1000</positionX>
                                        <positionY>1000</positionY>
                                    </RegionCoordinates>
                                    <RegionCoordinates>
                                        <positionX>0</positionX>
                                        <positionY>1000</positionY>
                                    </RegionCoordinates>
                                </RegionCoordinatesList>
                            </MaxTargetSize>
                        </FilterSize>
                    </SmartCalibration>
                </SmartCalibrationList>
                """
        try:
            if enabled:
                # 1.配置最大最小框
                maxMinFrameUrl = f"/ISAPI/Smart/channels/{channelID}/calibrations/{eventType}"
                ret = self._isapi.put(maxMinFrameUrl, calibrationsDATA)
                print(f"[method:put][url:{maxMinFrameUrl}][putData:{json.dumps(calibrationsDATA)}][ret:{ret}]")
                if "OK" not in ret:
                    return False, f"设备通道{channelID}配置Smart事件{eventType}最大最小框协议执行失败:{self._isapi.get_xml_subStatusCode(ret)}!"

                ret = self._isapi.get(maxMinFrameUrl)
                print(f"[method:get][url:{maxMinFrameUrl}][ret:{ret}]")

                # 2.配置检测框(只修改使能使能状态)
                # 开启事件使能
                enableUrl = f"/ISAPI/Smart/{eventType}/{channelID}"
                DATA = f"""
                    <?xml version: "1.0" encoding="UTF-8"?>
                    <{eventType} xmlns="http://www.hikvision.com/ver20/XMLSchema" version="2.0">
                        <id>1</id>
                        <enabled>true</enabled>
                        <normalizedScreenSize>
                            <normalizedScreenWidth>1000</normalizedScreenWidth>
                            <normalizedScreenHeight>1000</normalizedScreenHeight>
                        </normalizedScreenSize>
                    </{eventType}>
                """
                ret = self._isapi.put(enableUrl, DATA)
                if "ok" not in ret:
                    return False, f"设备通道{channelID}配置Smart-{eventType}使能状态为({enabled})失败:{ret}!"

                # 配置区域参数
                eventUrl = f"/ISAPI/Smart/{eventType}/{channelID}/regions/{regionId}"
                setResult = self._isapi.set_by_xpath(
                    eventUrl, xpath="//*[local-name()='enabled']", value="true")
                if "ok" not in setResult:
                    return False, f"配置Smart-{eventType}区域{regionId}参数为{enabled}失败:{setResult}!"

                print(f"[method:put][url:{eventUrl}][res:{json.dumps(setResult)}]")

                time.sleep(2)

                ret = self._isapi.get(eventUrl)
                print(f"[method:get][url:{eventUrl}][ret:{ret}]")

                # 3.配置触发帧参数
                # 加载报文
                with open(config_payload_path, 'r') as f:
                    DATA = f.read()

                atkUrl = f"/ISAPI/System/ATKTrack/channels/{channelID}/trackInfo?format=json"
                print(f"[method:put][url:{atkUrl}][putData:{json.dumps(DATA)}]")
                ret = self._isapi.put(atkUrl, DATA)
                if "OK" not in ret:
                    return False, f"设备通道{channelID}配置ATK触发帧协议执行失败:{self._isapi.get_xml_subStatusCode(ret)};"

                time.sleep(2)
                ret = self._isapi.get(atkUrl)
                print(f"[method:get][url:{atkUrl}][ret:{ret}]")
                
                # 4.发送ssh命令保证触发不提前返回
                sshFlag, sshMsg = self.Smart_ATK_track_ssh_cmd()
                if not sshFlag:
                    return False, sshMsg
                
                return True, f"设备通道{channelID}配置ATK过视频相关参数成功(最大最小检测狂/检测区域使能为{enabled}/触发帧参数/ssh命令)!"
            else:
                # 1.配置检测框
                eventUrl = f"/ISAPI/Smart/{eventType}/{channelID}"
                DATA = self._isapi.get(eventUrl)
                if "<enabled>true</enabled>" not in DATA:
                    return False, f"设备通道{channelID}获取Smart事件{eventType}检测使能为{enabled}失败:未在报文中检索到enabled字段;"

                DATA = DATA.replace("<enabled>true</enabled>", "<enabled>false</enabled>")
                ret = self._isapi.put(eventUrl, DATA)
                print(f"[method:put][url:{eventUrl}][putData:{json.dumps(DATA)}][ret:{ret}]")
                if "OK" not in ret:
                    return False, f"设备通道{channelID}配置Smart事件{eventType}检测使能为{enabled}失败:{self._isapi.get_xml_subStatusCode(ret)};"

                time.sleep(2)

                ret = self._isapi.get(eventUrl)
                print(f"[method:get][url:{eventUrl}][ret:{ret}]")

                return True, f"设备通道{channelID}配置Smart事件{eventType}检测使能为{enabled}失败成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"【{self.VCA}】规则配置异常:{e}!"

    def Smart_ATK_track_ssh_cmd(self):
        """
        ssh命令 track_cmd -x 100 配置设备ATK触发不要提前返回
        :return
            bool
            str
        """
        cmd = "track_cmd -x 100"
        try:
            # 下发命令前，ssh重连
            sshFlag, sshMsg = self.ssh_client_retry()
            if not sshFlag:
                self.stop_flag = True
                return False, sshMsg
            
            sshData = self._zhimakaimen.send_cmd(self._ssh, cmd)
            time.sleep(2)
            print(f"{cmd} sshData:{sshData}")
            if "test_time_ratio" not in sshData:
                return False, f"设备发送ssh命令{cmd}返回数据中未包含test_time_ratio字段!"
            return True, f"设备发送ssh命令{cmd}成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"【{self.VCA}】发送ssh({cmd})命令异常:{e}!"

    def personDensityQueueLeavePosition_config(
            self,
            channelID: int,
            eventType: str,
            config_payload_path: str,
            regionID: int = 1,
            enabled: bool = True, 
            *args, 
            **kwargs
    ) -> [bool, str]:
        """
        人数统计规则配置
        :param channelID: 通道ID
        :param eventType: 事件类型
        :param config_payload_path: 配置报文文件路径
        :param regionId: 区域ID
        :param enabled: 是否使能
        :return:
            bool
            str
        """
        try:
            if eventType not in ["behaviorRule", "personQueueDetection"]:
                return False, f"【{self.VCA}】事件类型{eventType}不支持配置!"
            
            if eventType == "behaviorRule":
                configUrl = f"/ISAPI/Intelligent/channels/{channelID}/behaviorRule/{regionID}"
                if enabled:
                    # 加载报文
                    with open(config_payload_path, 'r') as f:
                        DATA = f.read()
                    print(f"[method:put][url:{configUrl}][putData:{json.dumps(DATA)}]")
                    ret = self._isapi.put(configUrl, DATA)
                    if "OK" not in ret:
                        return False, f"设备通道{channelID}配置岗位值守检测检测规则协议执行失败:{self._isapi.get_xml_subStatusCode(ret)};"

                    time.sleep(2)
                    ret = self._isapi.get(configUrl)
                    print(f"[method:get][url:{configUrl}][ret:{ret}]")
                    return True, f"设备通道{channelID}配置岗位值守检测检测规则协议使能为{enabled}成功!"
                else:
                    DATA = self._isapi.get(configUrl)
                    if "<enabled>true</enabled>" not in DATA:
                        return False, f"设备通道{channelID}获取人数统计岗位值守检测事件使能字段失败:未在报文中检索到enabled字段;"

                    DATA = DATA.replace("<enabled>true</enabled>", "<enabled>false</enabled>")
                    ret = self._isapi.put(configUrl, DATA)
                    print(f"[method:put][url:{configUrl}][putData:{json.dumps(DATA)}][ret:{ret}]")
                    if "OK" not in ret:
                        return False, f"设备通道{channelID}配置人数统计岗位值守检测事件使能为{enabled}失败:{self._isapi.get_xml_subStatusCode(ret)};"

                    time.sleep(2)

                    ret = self._isapi.get(configUrl)
                    print(f"[method:get][url:{configUrl}][ret:{ret}]")

                    return True, f"设备通道{channelID}配置岗位值守检测检测规则协议使能为{enabled}成功!"

            elif eventType == "personQueueDetection":
                configUrl= f"/ISAPI/Intelligent/channels/{channelID}/personQueueDetection?format=json"
                if enabled:
                    # 加载报文
                    with open(config_payload_path, 'r') as f:
                        DATA = f.read()
                    print(f"[method:put][url:{configUrl}][putData:{json.dumps(DATA)}]")
                    ret = self._isapi.put(configUrl, DATA)
                    if "OK" not in ret:
                        return False, f"设备通道{channelID}配置区域关注度检测规则协议执行失败:{self._isapi.get_xml_subStatusCode(ret)};"

                    time.sleep(2)
                    ret = self._isapi.get(configUrl)
                    print(f"[method:get][url:{configUrl}][ret:{ret}]")
                    return True, f"设备通道{channelID}配置区域关注度检测规则协议使能为{enabled}成功!"
                else:
                    DATA = self._isapi.get(configUrl)
                    if "<enabled>true</enabled>" not in DATA:
                        return False, f"设备通道{channelID}获取区域关注度检测检测事件使能字段失败:未在报文中检索到enabled字段;"

                    DATA = DATA.replace("<enabled>true</enabled>", "<enabled>false</enabled>")
                    ret = self._isapi.put(configUrl, DATA)
                    print(f"[method:put][url:{configUrl}][putData:{json.dumps(DATA)}][ret:{ret}]")
                    if "OK" not in ret:
                        return False, f"设备通道{channelID}配置区域关注度检测检测事件使能为{enabled}失败:{self._isapi.get_xml_subStatusCode(ret)};"

                    time.sleep(2)

                    ret = self._isapi.get(configUrl)
                    print(f"[method:get][url:{configUrl}][ret:{ret}]")
                    return True, f"设备通道{channelID}配置区域关注度检测规则协议使能为{enabled}成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"【{self.VCA}】{eventType}事件规则配置异常:{e}!"
        
    def personDensity_config(
            self,
            channelID: int,
            config_payload_path: str,
            enabled: bool = True,
            *args,
            **kwargs           
    ) -> [bool, str]:
        """
        人员密度规则配置
        :param channelID: 通道ID
        :param config_payload_path: 配置报文文件路径
        :param enabled: 使能状态
        """
        try:
            configUrl = f"/ISAPI/Intelligent/channels/{channelID}/PersonDensityDetection"
            if enabled:
                # 加载报文
                with open(config_payload_path, 'r') as f:
                    DATA = f.read()
                print(f"[method:put][url:{configUrl}][putData:{json.dumps(DATA)}]")
                ret = self._isapi.put(configUrl, DATA)
                if "OK" not in ret:
                    return False, f"设备通道{channelID}配置人员密度检测规则协议执行失败:{self._isapi.get_xml_subStatusCode(ret)};"

                time.sleep(2)
                ret = self._isapi.get(configUrl)
                print(f"[method:get][url:{configUrl}][ret:{ret}]")
                return True, f"设备通道{channelID}配置人员密度检测规则协议使能为{enabled}成功!"
            else:
                DATA = self._isapi.get(configUrl)
                if "<enabled>true</enabled>" not in DATA:
                    return False, f"设备通道{channelID}获取人员密度检测使能字段失败:未在报文中检索到enabled字段;"

                DATA = DATA.replace("<enabled>true</enabled>", "<enabled>false</enabled>")
                ret = self._isapi.put(configUrl, DATA)
                print(f"[method:put][url:{configUrl}][putData:{json.dumps(DATA)}][ret:{ret}]")
                if "OK" not in ret:
                    return False, f"设备通道{channelID}配置人员密度检测使能为{enabled}失败:{self._isapi.get_xml_subStatusCode(ret)};"

                time.sleep(2)

                ret = self._isapi.get(configUrl)
                print(f"[method:get][url:{configUrl}][ret:{ret}]")

                return True, f"设备通道{channelID}配置人员密度检测协议使能为{enabled}成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"【{self.VCA}】人员密度事件规则配置异常:{e}!"

    def counting_config(
            self,
            channelID: int,
            config_payload_path: str,
            enabled: bool = True,
            *args,
            **kwargs
    ) -> [bool, str]:
        """
        垂直客流/倾斜客流/多维客流规则配置
        :param channelID: 通道ID
        :param config_payload_path: 配置报文文件路径
        :param enabled: 使能状态
        """
        try:
            configUrl = f"/ISAPI/System/Video/inputs/channels/{channelID}/counting"
            if enabled:
                # 加载报文
                with open(config_payload_path, 'r') as f:
                    DATA = f.read()
                print(f"[method:put][url:{configUrl}][putData:{json.dumps(DATA)}]")
                ret = self._isapi.put(configUrl, DATA)
                if "OK" not in ret:
                    return False, f"设备通道{channelID}配置垂直客流检测规则协议执行失败:{self._isapi.get_xml_subStatusCode(ret)};"

                time.sleep(2)
                ret = self._isapi.get(configUrl)
                print(f"[method:get][url:{configUrl}][ret:{ret}]")
                return True, f"设备通道{channelID}配置垂直客流检测规则协议使能为{enabled}成功!"
            else:
                DATA = self._isapi.get(configUrl)
                if "<enabled>true</enabled>" not in DATA:
                    return False, f"设备通道{channelID}获取垂直客流检测使能字段失败:未在报文中检索到enabled字段;"

                DATA = DATA.replace("<enabled>true</enabled>", "<enabled>false</enabled>")
                ret = self._isapi.put(configUrl, DATA)
                print(f"[method:put][url:{configUrl}][putData:{json.dumps(DATA)}][ret:{ret}]")
                if "OK" not in ret:
                    return False, f"设备通道{channelID}配置垂直客流检测使能为{enabled}失败:{self._isapi.get_xml_subStatusCode(ret)};"

                time.sleep(2)

                ret = self._isapi.get(configUrl)
                print(f"[method:get][url:{configUrl}][ret:{ret}]")

                return True, f"设备通道{channelID}配置垂直客流检测协议使能为{enabled}成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"【{self.VCA}】垂直客流事件规则配置异常:{e}!"

    def gaugeRead_config(
            self,
            channelID: int,
            config_payload_path: str='',
            enabled: bool = True,
            *args,
            **kwargs
    ) -> [bool, str]:
        """
        智能水尺规则配置
        :param channelID: 通道ID
        :param config_payload_path: 配置报文文件路径
        :param enabled: 使能状态
        """
        try:
            configUrl = f"/ISAPI/Event/channels/{channelID}/gaugeReading/sceneCfg?format=json"
            enabledUrl = f"/ISAPI/Event/channels/{channelID}/gaugeReading/commonCfg?format=json"
            if enabled:
                # 加载报文
                with open(config_payload_path, 'r') as f:
                    DATA = f.read()
                print(f"[method:put][url:{configUrl}][putData:{json.dumps(DATA)}]")
                ret = self._isapi.put(configUrl, DATA)
                if "OK" not in ret:
                    return False, f"设备通道{channelID}配置智能水尺检测规则协议执行失败:{self._isapi.get_xml_subStatusCode(ret)};"

                time.sleep(2)
                ret = self._isapi.get(configUrl)
                print(f"[method:get][url:{configUrl}][ret:{ret}]")

                enabledRes = self._isapi.get(enabledUrl)
                if "enabled" not in enabledRes:
                    return False, f"设备通道{channelID}配置智能水尺检测使能字段失败:未在报文中检索到enabled字段;"
                enabledRes = json.loads(enabledRes)
                enabledRes["enabled"] = True
                ret = self._isapi.put(enabledUrl, json.dumps(enabledRes))
                print(f"[method:put][url:{enabledUrl}][putData:{json.dumps(enabledRes)}][ret:{ret}]")
                if "OK" not in ret:
                    return False, f"设备通道{channelID}配置智能水尺检测使能为{enabled}失败:{self._isapi.get_xml_subStatusCode(ret)}"

                ret = self._isapi.get(enabledUrl)
                print(f"[method:get][url:{enabledUrl}][ret:{ret}]")
                return True, f"设备通道{channelID}配置智能水尺检测规则协议并设置使能为{enabled}成功!"
            else:
                DATA = self._isapi.get(enabledUrl)
                if "enabled" not in DATA:
                    return False, f"设备通道{channelID}获取智能水尺检测使能字段失败:未在报文中检索到enabled字段;"

                DATA = json.loads(DATA)
                DATA["enabled"] = False
                ret = self._isapi.put(enabledUrl, json.dumps(DATA))
                print(f"[method:put][url:{enabledUrl}][putData:{json.dumps(DATA)}][ret:{ret}]")
                if "OK" not in ret:
                    return False, f"设备通道{channelID}配置智能水尺检测使能为{enabled}失败:{ret};"

                time.sleep(2)

                ret = self._isapi.get(enabledUrl)
                print(f"[method:get][url:{enabledUrl}][ret:{ret}]")

                return True, f"设备通道{channelID}配置智能水尺检测协议使能为{enabled}成功!"

        except Exception as e:
            traceback.print_exc()
            return False, f"【{self.VCA}】智能水尺事件规则配置异常:{e}!"

    def Phy_config(
            self,
            channelID: int,
            config_payload_path: str='',
            eventType: str='',
            *args,
            **kwargs
    ) -> [bool, str]:
        """
        体育考规则配置
        :param channelID: 通道ID
        :param config_payload_path: 配置报文文件路径
        :param eventType: 算法类型
        """
        try:
            if eventType == "personnelGestureDetection":
                rule_url = f"/ISAPI/Event/channels/{self._channel_id}{RULE_CONFIG_URL_DICT[eventType]}"
            else:
                rule_url = f"/ISAPI/Intelligent/PhysicalTraining/channels/{self._channel_id}{RULE_CONFIG_URL_DICT[eventType]}"
            json_flag, json_msg = self.trans_ruleTxt_to_json(config_payload_path)
            if not json_flag:
                return False, f"单个过视频任务开始前初始化将规则配置文件转为json失败:{json_msg}!"

            ret = self._isapi.put(rule_url, json.dumps(json_msg))
            print(f"[method:put][url:{rule_url}][putData:{json.dumps(json_msg)}][ret:{ret}]")
            if "ok" not in ret:
                return False, f"为{self.VCA}智能{config_payload_path}算法模式配置规则信息失败:{ret}!"
            self.display_logs(0, f"为{self.VCA}智能{eventType}算法模式配置规则信息成功", self._log_parse_id)

            detectMode = json_msg.get("detectionMode", "")
            # if detectMode in [None, ""]:
            #     msg = f"未在配置规则的报文中索引到{eventType}的检测模式(detectionMode)字段，无法在过视频过程中判断报警有效性!"
            #     return False, msg

            self.PhysicalTraining_detectionMode = detectMode

            # 下发停止训练，保证训练数据清零
            algCmdFlag, algCmdMsg = self.send_physicalTraining_alg_cmd(self._channel_id, "stop")
            if not algCmdFlag:
                return False, f"单个过视频任务开始前初始化下发停止训练命令失败:{algCmdMsg}!"
            self.display_logs(0, "单个过视频任务开始前初始化下发停止训练命令成功(保证训练数据清零)", self._log_parse_id)
            return True, f"【{self.VCA}】智能{eventType}算法检测规则协议成功!"

        except Exception as e:
            traceback.print_exc()
            return False, f"【{self.VCA}】智能{eventType}算法规则配置异常:{e}!"

    def send_physicalTraining_alg_cmd(self, channel_ID: int, status: str) -> [bool, str]:
        """
        下发体育训练算法指令
        :param channel_ID:通道号
        :param status:算法指令
        :return:
            bool: 是否执行成功
            str: 返回信息
        """
        alg_set = ("faceContract", "ready", "start", "stop")
        if status not in alg_set:
            return False, f"指令参数错误, status:{status}, 可选参数:{alg_set}"
        errMsg = ""
        try:
            cmd_url = f"/ISAPI/Intelligent/PhysicalTraining/channels/{channel_ID}/SendPhysicalTrainingAlgCmd?format=json"
            DATA = {"physicalTrainingRunCmd": status}
            num = 3 if status == "stop" else 1
            flag = False
            for i in range(num):
                print(f"第{i+1}次下发体育训练算法指令:{status}")
                ret = self._isapi.put(cmd_url, json.dumps(DATA))
                print(f"[method:put][url:{cmd_url}][putData:{json.dumps(DATA)}][ret:{ret}]")
                if "ok" not in ret:
                    errMsg = f"下发体育训练算法指令{status}失败:{ret}"
                    # return False, f"下发体育训练算法指令{status}失败:{ret}"
                else:
                    flag = True
            if not flag:
                return False, errMsg
            else:
                return True, f"下发体育训练算法指令{status}成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"下发体育训练算法指令{status}异常:{e}"

    def physicalTrainingRunCmd_ready(
            self,
            channel_ID: int,
            mode: str,
            detectionMode: str,
            videoName: str,
            timeout: int = 20) -> [bool, str]:
        """
        判断是否有准备好的报文
        :param args:
        :param kwargs:
            - channelID 通道号
            - mode：pullUp/pushUp/sitUpWithHandsBehindHead/sitUpWithArmsOnChest/jumpRope/standingLongJump/volleyballSport
            - detectionMode: single/double
            - videoName: 视频名称
            - timeout: 超时时间
        :return:
            bool: 是否执行成功
            str: 返回信息
        """
        try:
            # 1、下发报警
            algCmdFlag, algCmdMsg = self.send_physicalTraining_alg_cmd(channel_ID, "ready")
            if not algCmdFlag:
                return False, algCmdMsg

            # 2、等待报警
            self.display_logs(0, f"下发[准备]报文，等待[ready]报警...", self._log_parse_id)
            t1 = time.time()
            t2 = time.time()
            while (t2 - t1) < int(timeout) and\
                    not self.stop_flag  and not self.manual_stop_flag.value and\
                    not self.single_task_terminate_and_start_flag.value:
                t2 = time.time()
                time.sleep(0.1)
                alarm_list = self._sdk.getAlarmInfoResult()
                # 展示原始报警
                if len(alarm_list) == 0:
                    continue
                display_alarm = f'{"-" * 40}\n'.join([str(alarm) for alarm in alarm_list])
                self.display_logs(0, display_alarm, self._log_raw_id)
                self.display_logs(0, f'{"-" * 40}\n', self._log_raw_id)
                for alarm in alarm_list:
                    if alarm.get("Info", {}).get("channelID", "") == channel_ID and \
                            alarm.get("Info", {}).get('PhysicalTrainingStatus', {}).get("physicalTrainingMode", "") == mode:
                        status = alarm.get("Info", {}).get("PhysicalTrainingStatus", {}).get("physicalTrainingStatus", "NoneStatus")
                        file_path = self.create_file_path(
                            os.path.join(self.raw_data_path, "alarm"),
                            'json',
                            *(videoName, f"channel{channel_ID}", self.VCA, mode, detectionMode, status)
                        )

                        os.makedirs(os.path.dirname(file_path), exist_ok=True)
                        with open(file_path, 'w', encoding="utf-8") as f:
                            json.dump(alarm.get("Info", {}), f, indent=4, ensure_ascii=False)

                        if alarm.get("Info", {}).get("PhysicalTrainingStatus", {}).get("physicalTrainingStatus", "") == "ready":
                            msg = f"接收到{self.VCA}智能{mode}算法模式{detectionMode}检测模式的[准备完毕]报警，文件路径为：{file_path}"
                            return True, msg
            if self.manual_stop_flag.value:
                msg = f"手动停止测试，退出{self.VCA}智能{mode}算法模式{detectionMode}检测模式的[准备完毕]的报警检索!"
            else:
                msg = f"未接收到{self.VCA}智能{mode}算法模式{detectionMode}检测模式的[准备完毕]报警，超时时间{timeout}秒!"
            return False, msg
        except Exception as e:
            traceback.print_exc()
            msg = f"接收到{self.VCA}智能{mode}算法模式{detectionMode}检测模式的[准备完毕]报警过程出现异常:{e}!"
            return False, msg

    def physicalTrainingRunCmd_training(
            self,
            channel_ID: int,
            mode: str,
            detectionMode: str,
            alarmList: list,
            videoName: str,) -> [bool, object]:
        """
        判断是否有准备好的报文
        :param args:
        :param kwargs:
            - channelID 通道号
            - mode：pullUp/pushUp/sitUpWithHandsBehindHead/sitUpWithArmsOnChest/jumpRope/standingLongJump/volleyballSport
            - detectionMode: single/double
            - alarmList: 报警列表
            - videoName: 视频名称
        :return:
            bool: 是否执行成功
            object[str|dict]: 执行信息或成绩
        """
        mode_trans_dict = {
            "pullUp": "PullUp",
            "pushUp": "PushUp",
            "sitUpWithHandsBehindHead": "SitUpWithHandsBehindHead",
            "sitUpWithArmsOnChest": "SitUpWithArmsOnChest",
            "jumpRope": "JumpRope",
            "standingLongJump": "StandingLongJump",
            "dash": "Dash",
            "longDistanceRace": "LongDistanceRace",
            "solidBallSport": "SolidBallSport",
            "volleyballSport": "VolleyballSport",
            "soccerSport": "SoccerSport",
            "basketballSport": "BasketballSport",
            "personnelGestureDetection": "PersonnelGestureDetection"
        }
        modeScro = mode_trans_dict.get(mode)
        resultList = []
        if modeScro is None:
            return False, f"{mode}算法未所应到对应的报警检索关键字，请检查！"

        errMsg = ""
        resultList = []
        for alarm in alarmList:
            try:
                # 2、等待报警
                self.display_logs(0, f"下发[训练]报文，等待[训练数据]报警...", self._log_parse_id)
                t1 = time.time()
                t2 = time.time()
                continue_not_alarm = 0
                pvs_finished = False

                # 展示原始报警
                self.display_logs(0, alarm, self._log_raw_id)
                self.display_logs(0, f'{"*" * 20}\n', self._log_raw_id)

                if alarm.get("Info", {}).get("channelID", "") == channel_ID and \
                        alarm.get("Info", {}).get("eventType", "") == modeScro:
                    file_path = self.create_file_path(
                        os.path.join(self.raw_data_path, "alarm"),
                        'json',
                        *(videoName, f"channel{channel_ID}", self.VCA, mode, detectionMode, "training")
                    )

                    os.makedirs(os.path.dirname(file_path), exist_ok=True)
                    with open(file_path, 'w', encoding="utf-8") as f:
                        json.dump(alarm, f, indent=4, ensure_ascii=False)

                    resultList.append(alarm.get("Info", {}).get(modeScro, {}))

                    # 移动图片
                    picPath = alarm.get("ImagePath", "")
                    if picPath != "" and len(picPath) > 0:
                        dstPath = os.path.dirname(file_path)
                        if not os.path.exists(picPath):
                            print(f"移动的图片不存在:{picPath}")
                        else:
                            if isinstance(picPath, list):
                                picPath = picPath[0]
                            os.rename(picPath, dstPath)
                            print(f"移动图片:{picPath} -> {dstPath}")
                    else:
                        print(f"未获取到图片:{picPath}")
                        continue

                if self.manual_stop_flag.value:
                    msg = f"手动停止训练，停止接收训练报文!"
                    return False, msg

            except Exception as e:
                traceback.print_exc()
                msg = f"【{self.VCA}】{self.eventType}报警解析异常:{e}!"
                print(msg)

        return True, resultList

    def physicalTrainingRunCmd_stop(
            self,
            channel_ID: int,
            mode: str,
            detectionMode: str,
            timeout: int = 10) -> [bool, str]:
        """
        下发结束训练报文
        :param args:
        :param kwargs:
            - channelID 通道号
            - mode：pullUp/pushUp/sitUpWithHandsBehindHead/sitUpWithArmsOnChest/jumpRope/standingLongJump/volleyballSport
            - detectionMode: single/double
            - timeout: 超时时间
        :return:
            bool: 是否执行成功
            str: 返回信息
        """
        try:
            self.display_logs(0, f"下发[停止]报文...", self._log_parse_id)
            algCmdFlag, algCmdMsg = self.send_physicalTraining_alg_cmd(channel_ID, "stop")
            return algCmdFlag, algCmdMsg
        except Exception as e:
            traceback.print_exc()
            msg = f"{self.VCA}智能{mode}算法模式{detectionMode}检测模式的下发[停止训练]协议出现异常:{e}!"
            return False, msg

    def advanced_config(self, execStep:str, configList: list) -> [bool, str]:
        """
        高级参数配置
        :param configList: 配置列表
        :return:
            bool
            str
        """
        stepDict = {
            1: "过视频开始前",
            2: "过视频出现面",
            3: "过视频结束后"
        }
        noExecFlag = True
        step = 0
        try:
            for config in configList:
                isapi = config["isapi"]
                cfgPath = config["AdvCfPath"]
                method = config["method"]
                step = config["step"]
                if step != execStep:
                    print(f"{isapi}协议预期执行步骤{stepDict.get(step, '')}与当前执行步骤{execStep}不匹配,跳过执行!")
                    continue
                if cfgPath is None:
                    return False, f"【{self.VCA}】【{stepDict.get(step, '')}】高级参数配置异常:配置文件路径为空, 请检查样本配置文件是否填写正确!"
                if not os.path.exists(cfgPath):
                    return False, f"【{self.VCA}】【{stepDict.get(step, '')}】高级参数配置异常:配置文件{cfgPath}不存在!"
                
                noExecFlag = False
                # 加载报文
                DATA = ""
                with open(cfgPath, 'r') as f:
                    DATA = f.read()

                if method == "PUT":
                    print(f"[method:{method}][url:{isapi}][putData:{json.dumps(DATA)}]")
                    ret = self._isapi.put(isapi, DATA)
                elif method == "POST":
                    print(f"[method:{method}][url:{isapi}][putData:{json.dumps(DATA)}]")
                    ret = self._isapi.post(isapi, DATA)
                else:
                    return False, f"【{self.VCA}】【{stepDict.get(step, '')}】高级参数配置异常:不支持的请求方法{method}!"
                if "OK" not in ret:
                    return False, f"【{self.VCA}】【{stepDict.get(step, '')}】设备配置协议{isapi}执行失败:{self._isapi.get_xml_subStatusCode(ret)};"
                    
                time.sleep(2)
                ret = self._isapi.get(isapi)
                print(f"[method:get][url:{isapi}][ret:{ret}]")
            
            if noExecFlag:
                return True, f"设备在步骤{stepDict.get(execStep, '')}没有需要执行的isapi命令!"
            return True, f"【{stepDict.get(step, '')}】设备配置高级参数协议执行成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"【{self.VCA}】高级参数配置异常:{e}!"

    def advanced_ssh(self, execStep:str, configList: list, tryNums:int=10) -> [bool, str]:
        """
        高级参数配置
        :params execStep: 执行步骤
        :params configList: 配置列表
        :params tryNums: 重试次数
        :return:
            bool
            str
        """
        errList = []
        noExecFlag = True
        step = ''
        try:
            for config in configList:
                index = 0
                cmd = config[0]
                checkFlag = False
                if len(config) == 3:
                    keyWord = config[2]
                else:
                    keyWord = None
                step = config[1]
                if step != execStep:
                    print(f"{cmd}命令预期执行步骤{step}与当前执行步骤{execStep}不匹配,跳过执行!")
                    continue
                
                noExecFlag = False
                while index <= tryNums:
                    sshData = self._zhimakaimen.send_cmd(self._ssh, cmd, 1024, 10, 5)
                    print(f"sshData = {sshData}")
                    if "timeout()" in sshData or "OSError('Socket is closed')" in sshData:
                        try:
                            if self._ssh:
                                self._zhimakaimen = None
                                self._ssh.close()
                                self._ssh_client.close()
                                self._ssh = None
                                self._ssh_client = None
                        except Exception as e:
                            traceback.print_exc()
                            print(f"关闭ssh连接出现异常:{str(e)}!")

                        time.sleep(2)

                        # ssh连接设备
                        zhimakaimen = MySShConnect(
                            self._device_ip,
                            self._device_username,
                            self._device_password)
                        flag, (ssh, client) = zhimakaimen.zhimakaimeng_debug()
                        if not flag:
                            if ssh is not None and not isinstance(ssh, str):
                                ssh.close()
                                client.close()
                            ssh = None
                            client = None
                            return False, f"【{step}】设备重新创建SSH连接失败，无法发送ssh命令!"
                        else:
                            self._zhimakaimen = zhimakaimen
                            self._ssh = ssh
                            self._ssh_client = client
                        continue
                        
                    if keyWord is not None and keyWord != '':
                        if keyWord not in sshData:  
                            print(f"在{cmd}命令返回打印中没有看到相关打印信息{keyWord}, 尝试重新发送!")
                            time.sleep(3)
                            index += 1
                            continue
                        else:
                            print(f"在{cmd}命令返回打印中看到相关打印信息{keyWord}, 继续执行!")
                            checkFlag = True
                            break
                    else:
                        break
                if (keyWord is not None and keyWord not in ['', ""]) and not checkFlag:
                    errList.append(f"在{cmd}命令返回打印中没有看到相关打印信息{keyWord}")
            if len(errList) > 0:
                return False, f"【{self.VCA}】【{step}】高级参数配置异常:{errList}!"
            if noExecFlag:
                return True, f"设备在{execStep}没有需要执行的ssh命令!"
            return True, f"【{step}】设备配置ssh高级参数协议执行成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"【{self.VCA}】ssh高级参数配置异常:{e}!"

    def send_ssh_cmd(self, cmdList: list, tryNums: int = 10) -> [bool, str]:
        """
        高级参数配置
        :params cmdList: 配置列表
        :params tryNums: 重试次数
        :return:
            bool
            str
        """
        errList = []
        try:
            for config in cmdList:
                index = 0
                cmd = config

                while index <= tryNums:
                    sshData = self._zhimakaimen.send_cmd(self._ssh, cmd, 1024, 10, 5)
                    print(f"sshData = {sshData}")
                    if "timeout()" in sshData or "OSError('Socket is closed')" in sshData:
                        try:
                            if self._ssh:
                                self._zhimakaimen = None
                                self._ssh.close()
                                self._ssh_client.close()
                                self._ssh = None
                                self._ssh_client = None
                        except Exception as e:
                            traceback.print_exc()
                            print(f"关闭ssh连接出现异常:{str(e)}!")

                        time.sleep(2)

                        # ssh连接设备
                        zhimakaimen = MySShConnect(
                            self._device_ip,
                            self._device_username,
                            self._device_password)
                        flag, (ssh, client) = zhimakaimen.zhimakaimeng_debug()
                        if not flag:
                            if ssh is not None and not isinstance(ssh, str):
                                ssh.close()
                                client.close()
                            ssh = None
                            client = None
                            return False, f"设备重新创建SSH连接失败，无法发送ssh命令!"
                        else:
                            self._zhimakaimen = zhimakaimen
                            self._ssh = ssh
                            self._ssh_client = client
                        index += 1
                        continue
                    else:
                        break
            if len(errList) > 0:
                return False, f"【{self.VCA}】发送ssh命令发送异常:{errList}!"
            return True, f"【{self.VCA}】发送ssh命令执行成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"【{self.VCA}】发送ssh命令异常:{e}!"

    def configDetectionRule(self, VCA: str, channelID: int, config_payload_path: str,*args, **kwargs) -> [bool, str]:
        """
        检测规则框配置
        :param VCA: ElevatorRunningDetection
        :param channelID: 通道ID
        :param config_payload_path: 配置报文文件路径
        :param args: 位置参数
        :param kwargs: 关键字参数，若有其他的参数可以通过关键字参数传入
        :return:
        """
        RULE_CONFIG_URL_DICT = {
            "ElevatorRunningDetection": {
                "url": f"/ISAPI/Intelligent/channels/{channelID}/ElevatorRunningDetection/ElevatorAbnormalParams?format=json",
                "payloadType": "json"
            },
            "Smart": {
                "url": f"/ISAPI/Smart/FieldDetection/{channelID}",
                "payloadType": "xml"
            },
            "mixedTargetDetection": {
                "url": f"/ISAPI/Intelligent/channels/{channelID}/mixedTargetDetection?format=json",
                "payloadType": "json"
            },
            "faceCapture": {
                "url": f"/ISAPI/Intelligent/channels/{channelID}/faceRule",
                "payloadType": "xml"
            }
        }
        try:
            if VCA not in RULE_CONFIG_URL_DICT:
                return False, f"工具暂不支持{VCA}智能的规则配置!"

            rule_url = RULE_CONFIG_URL_DICT[VCA]["url"]
            if RULE_CONFIG_URL_DICT[VCA]["payloadType"] == "json":
                json_flag, json_msg = self.trans_ruleTxt_to_json(config_payload_path)
                if not json_flag:
                    return False, f"单个过视频任务开始前初始化将规则配置文件转为json失败:{json_msg}!"
                ret = self._isapi.put(rule_url, json.dumps(json_msg))
            else:
                with open(config_payload_path, 'r') as f:
                    json_msg = f.read()
                ret = self._isapi.put(rule_url, json_msg)
            print(f"[method:put][url:{rule_url}][putData:{json.dumps(json_msg)}][ret:{ret}]")
            if "ok" not in ret:
                return False, f"为{self.VCA}智能配置规则信息失败:{ret}!"
            
            response = self._isapi.get(rule_url)
            print(f"[method:get][url:{rule_url}][ret:{response}]")
            return True, f"为{self.VCA}智能配置规则信息成功:{ret}!"
        except Exception as e:
            traceback.print_exc()
            return False, f"{VCA}智能配置检测规则框异常:{e}!"

    def getPTZStatus(self, channelID: int=1) -> [bool, str]:
        """
        获取设备PTZ状态
        :params
            channelID: 通道ID
        :return:
            bool: 是否获取成功
            str: 设备PTZ状态
        """
        try:
            statusUrl = f'/ISAPI/PTZCtrl/channels/{channelID}/absoluteEx'
            ret = self._isapi.isapi_get(statusUrl,
                                 path=[
                                     './/azimuth',
                                     './/elevation',
                                     './/absoluteZoom'
                                 ],
                                 type=["value", "value", "value"])
            if not ret['success']:
                msg = f"设备通道{channelID}获取初始位置配置协议执行失败!" + ret['msg']
                return False, msg

            getP = ret['data'][0][0]
            getT = ret['data'][1][0]
            getZ = ret['data'][2][0]
            return True, [getP, getT, getZ]
            
        except Exception as e:
            traceback.print_exc()
            return False, f"获取PTZ状态失败:{e}!"

    def movePTZ2AbsoluteStatus(
            self, 
            pan: int, 
            tilt: int, 
            zoom: int, 
            channelID: int=1,
            check_status=True) -> [bool, str]:
        """
        移动PTZ到绝对位置
        :param pan: 水平角度
        :param tilt: 垂直角度
        :param zoom: 缩放比例
        :param channelID: 通道ID
        :param check_status: 是否检查移动是否成功
        :return:
            bool: 是否移动成功
            str: 移动结果
        """
        try:
            DATA = f"""
                    <?xml version="1.0" encoding="UTF-8"?>
                    <PTZAbsoluteEx version="2.0" xmlns="http://www.hikvision.com/ver20/XMLSchema">
                        <elevation>{tilt}</elevation>
                        <azimuth>{pan}</azimuth>
                        <absoluteZoom>{zoom}</absoluteZoom>
                    </PTZAbsoluteEx>
                    """

            absoluteExUrl = f"/ISAPI/PTZCtrl/channels/{channelID}/absoluteEx"
            ret = self._isapi.put(absoluteExUrl, DATA)

            if "OK" not in ret:
                return False, f"配置设备通道{channelID}运动到指定位置({','.join([pan, tilt, zoom])})协议/ISAPI/PTZCtrl/channels/{channelID}/absoluteEx执行失败:{ret}!"

            time.sleep(3)
            if not check_status:
                return True, f"配置设备通道{channelID}运动到指定位置({','.join([pan, tilt, zoom])})协议/ISAPI/PTZCtrl/channels/{channelID}/absoluteEx执行成功!"

            flag, status = self.getPTZStatus(channelID)
            if not flag:
                return False, status

            if status == [pan, tilt, zoom]:
                return True, f"配置设备通道{channelID}运动到指定位置({','.join([pan, tilt, zoom])})协议/ISAPI/PTZCtrl/channels/{channelID}/absoluteEx执行成功!"
            else:
                return False, f"配置设备通道{channelID}运动到指定位置({','.join([pan, tilt, zoom])})协议/ISAPI/PTZCtrl/channels/{channelID}/absoluteEx执行失败，当前位置为{','.join(status)}!"
        except Exception as e:
            traceback.print_exc()
            return False, f"移动PTZ到绝对位置失败:{e}!"
        
    def ptzctrl_channels_ID_continuous(self,
                                       channel=1,
                                       moveType="LEFT",
                                       moveSpeed=50,
                                       moveTime=5):
        """键控PTZ运动"""
        moveTypeDict = {
            "LEFT":
            f"<PTZData><pan>-{moveSpeed}</pan><tilt>0</tilt></PTZData>",
            "RIGHT":
            f"<PTZData><pan>{moveSpeed}</pan><tilt>0</tilt></PTZData>",
            "UP": f"<PTZData><pan>0</pan><tilt>{moveSpeed}</tilt></PTZData>",
            "DOWN":
            f"<PTZData><pan>0</pan><tilt>-{moveSpeed}</tilt></PTZData>",
            "LEFT-UP":
            f"<PTZData><pan>-{moveSpeed}</pan><tilt>{moveSpeed}</tilt></PTZData>",
            "RIGHT-UP":
            f"<PTZData><pan>{moveSpeed}</pan><tilt>{moveSpeed}</tilt></PTZData>",
            "LEFT-DOWN":
            f"<PTZData><pan>-{moveSpeed}</pan><tilt>-{moveSpeed}</tilt></PTZData>",
            "RIGHT-DOWN":
            f"<PTZData><pan>{moveSpeed}</pan><tilt>-{moveSpeed}</tilt></PTZData>",
            "ZOOM-IN": f"<PTZData><zoom>{moveSpeed}</zoom></PTZData>",
            "ZOOM-OUT": f"<PTZData><zoom>-{moveSpeed}</zoom></PTZData>"
        }
        if not moveTypeDict.get(moveType, None):
            return False, f"输入的移动类型moveType={moveType}不在支持的移动方向中,请确认!"

        if moveType in ["ZOOM-IN", "ZOOM-OUT"]:
            STOP_DATA = "<PTZData><zoom>0</zoom></PTZData>"
        else:
            STOP_DATA = "<PTZData><pan>0</pan><tilt>0</tilt></PTZData>"

        DATA = moveTypeDict[moveType]
        moveUrl = f"/ISAPI/PTZCtrl/channels/{channel}/continuous"

        try:
            # 配置运动
            ret = self._isapi.put(moveUrl, DATA)
            if "OK" not in ret:
                return False, f"键控设备通道{channel}向{moveType}方向以{moveSpeed}速度移动{moveTime}秒协议执行失败:{self._isapi.get_xml_subStatusCode(ret)}!"

            time.sleep(moveTime)

            # 停止运动
            ret = self._isapi.put(moveUrl, STOP_DATA)
            if "OK" not in ret:
                return False, f"键控设备通道{channel}在{moveType}方向停止键控运动协议执行失败:{self._isapi.get_xml_subStatusCode(ret)}!"

            return True, f"键控设备通道{channel}向{moveType}方向以{moveSpeed}速度移动{moveTime}秒成功!"
        except Exception as e:
            print(traceback.format_exc())
            msg = f"键控设备通道{channel}向{moveType}方向以{moveSpeed}速度移动{moveTime}秒操作执行出现异常:{str(e)}!"
            return False, msg

    def startFakeVideo(
            self,
            video_url: str,
            rule_config_file_path: str,
            timeout: int=120,
            advancedParamsList: list = None,
            advancedSshCmdList: list = None,
            advancedAlarmRuleList: list = None
    ) -> [bool, str]:
        """
       下发开始过视频
        :param video_url: 单个视频在KING平台样本管理中心对应的URL链接
        :param timeout: 过视频状态判断超时时间，超过超时时间还未收到过视频开始的回填信息则认为过视频失败
        :return:
            bool: 是否下发成功
            str: 下发结果
        """
        pvs_image = False
        try:
            # 1、组装过视频参数（样本配置相关）
            video_url = video_url.replace("http://", "")
            video_url = video_url.split("/")
            if len(video_url) != 2:
                return False, f"未能将{video_url}解析为adress和fileId，该视频无法下发过视频任务..."
            address, fileId = video_url[0], video_url[1]
            tmp = {
                "address": address,
                "fileId": fileId
            }
            # 2、下发过视频任务
            fake_video_exe_ip = self._fake_video_config.get("executorId")
            if fake_video_exe_ip == "":
                return False, f"executorId为空，请检查过视频配置文件!"
            if self.fakeVideoType=="3.0":
                self.start_fake_video_json["videolist"] = [tmp]
                self.start_fake_video_json["jobId"] = self.exe_id
                start_fake_video_url = f"http://{fake_video_exe_ip}/fake-video-service/v1/start"
            else:
                # TODO 区别4.0 start url
                self.start_fake_video_json["VideoList"] = [tmp]
                self.start_fake_video_json["jobId"]=self.exe_id
                start_fake_video_url = f"http://{fake_video_exe_ip}/fake-video-service/v4/start"


            print(f"设备{self._device_ip}过视频下发的报文为{self.start_fake_video_json}")

            ret = None
            start_flag = False
            errMsg = ""
            try:
                ret = requests.post(
                    url=start_fake_video_url,
                    json=self.start_fake_video_json,
                    timeout=100)
                content = ret.text
                print(f"下发过视频任务返回结果:{content}")

                content = json.loads(content)
                if not content.get("success"):
                    errMsg += f'过视频任务下发失败:{content.get("msg")}'
                    start_flag = False
                else:
                    start_flag = True
            except Exception as e:
                traceback.print_exc()
                start_flag = False
                errMsg = f"下发过视频任务异常:{e}"
            finally:
                print(f"start_fake_video_url:{start_fake_video_url}")
                print(f"start_fake_video_json:{json.dumps(self.start_fake_video_json)}")
                print(f"start_fake_video_ret:{ret}")
                if ret:
                    ret.close()
                if not start_flag:
                    return False, errMsg

            # startFlag = False
            # startErrcode = ''
            # loadFileFlag = False
            # loadFileErrcode = ''

            # 判断过视频任务回填状态是否成功()}
            passFlagDict = {
                k: {
                    "errCode": -1,
                    "statusFlag": False,
                    "passErrcode": v,
                    "getTime": time.time()
                } for Dict in self.pvsStartPassStatusList for k, v in Dict.items()
            }

            time1 = time.time()
            time2 = time.time()
            successFlag = False
            while time2 - time1 < timeout and not self.stop_flag and not self.manual_stop_flag.value:
                if (sum(item["statusFlag"] for item in passFlagDict.values()) == len(passFlagDict) and
                        all(item["errCode"] == item["passErrcode"] for item in passFlagDict.values())):
                    successFlag = True
                    break
                
                if any(item["errCode"] != item["passErrcode"] for item in passFlagDict.values() if item["errCode"] != -1):
                    failErrcode = {k: [v["errCode"], v["passErrcode"]] for k, v in passFlagDict.items() if v["errCode"] != v["passErrcode"]}
                    if len(failErrcode) > 0:
                        msgList= [
                            f"{k}的预期errCode是{v[1]}, 实际收到的errCode是 {v[0]}" for k, v in failErrcode.items()
                        ]
                        return False, f"过视频任务下发失败:{'/'.join(msgList)}!"

                if (sum(item["statusFlag"] for item in passFlagDict.values()) == len(passFlagDict) and
                        any(item["errCode"] != item["passErrcode"] for item in passFlagDict.values() if item["errCode"] != -1)):
                    failErrcode = {k: [v["errCode"], v["passErrcode"]] for k, v in passFlagDict.items() if v["errCode"] != v["passErrcode"]}
                    if len(failErrcode) > 0:
                        msgList= [
                            f"{k}的预期errCode是{v[1]}, 实际收到的errCode是 {v[0]}" for k, v in failErrcode.items()
                        ]
                        return False, f"过视频任务下发失败:{'/'.join(msgList)}!"

                time.sleep(0.2)
                time2 = time.time()
                try:
                    params = self._status_queue.get(block=True, timeout=1)
                    jobId = params.get("jobId", "")
                    deviceIp = params.get("deviceIp", "")
                    actionType = params.get("actionType", "")
                    errCode = params.get("errCode", "")
                    if jobId == self.exe_id and deviceIp == self._device_ip and \
                            actionType in passFlagDict.keys():
                        passFlagDict[actionType]["errCode"] = errCode
                        passFlagDict[actionType]["statusFlag"] = True
                        passFlagDict[actionType]["getTime"] = time.time()
                except queue.Empty:
                    print(f"{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')} 获取过视频任务回填状态...")
                    pass

            failStatus = [k for k, v in passFlagDict.items() if v["statusFlag"] == False]
            if len(failStatus) > 0:
                return False, f"过视频任务下发失败:{failStatus}未收到预期的回填信息!"

            while (time.time() - passFlagDict["pvs_start"]["getTime"]) < 2:
                time.sleep(0.1)

            if "pvs_start" in passFlagDict.keys() and (time.time() - passFlagDict["pvs_start"]["getTime"]) > 2:
                pvs_image = True

            # while time2 - time1 < timeout and not self.stop_flag and not self.manual_stop_flag.value:
            #     if startFlag and loadFileFlag and (startErrcode == "200") and (loadFileErrcode == "200"):
            #         return True, f"过视频任务下发成功!(video_url:{video_url})"
            #     if startErrcode == "500":
            #         return False, f"过视频任务下发失败:设备初始化失败!(video_url:{video_url})"
            #     if loadFileErrcode == "500":
            #         return False, f"过视频任务下发失败:文件加载失败!(video_url:{video_url})"
            #
            #     time.sleep(1)
            #     time2 = time.time()
            #     try:
            #         params = self._status_queue.get(block=True, timeout=1)
            #         jobId = params.get("jobId", "")
            #         deviceIp = params.get("deviceIp", "")
            #         actionType = params.get("actionType", "")
            #         errCode = params.get("errCode", "")
            #         if jobId == self.exe_id and deviceIp == self._device_ip and \
            #                 actionType == "pvs_start":
            #             startFlag = True if errCode == '200' else False
            #             startErrcode = errCode
            #             continue
            #
            #         if jobId == self.exe_id and deviceIp == self._device_ip and \
            #                 actionType == "pvs_loadFile":
            #             loadFileFlag = True if errCode == '200' else False
            #             loadFileErrcode = errCode
            #             continue
            #     except queue.Empty:
            #         print(f"{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')} 获取过视频任务回填状态...")
            #         pass


            # 6.配置信息（基于配置顺序和configFlag共同判断）
            if self.isapiConfigFlag == 1 and self.isapiConfigStep == 2 and pvs_image:
                self.display_logs(0, "开始设备配置(过视频画面出现后)...", self._log_parse_id)
                configFlag, configMsg = self.config_total(rule_config_file_path)
                printType = 0 if configFlag else 2
                self.display_logs(printType, configMsg, self._log_parse_id)
                if not configFlag:
                    return False, configMsg

            if self.sshCmdFlag and self.sshCmdStep == 2:
                cmdFlag, cmdMsg = self.send_ssh_cmd(self.sshCmdList)
                if not cmdFlag:
                    self.display_logs(2, cmdMsg, self._log_parse_id)
                    return False, cmdMsg
                else:
                    self.display_logs(0, cmdMsg, self._log_parse_id)


            # 7.高级参数（基于配置顺序和configFlag共同判断）
            # 7.1.isapi高级参数
            if self.advancedDetectionConfigFlag:
                if pvs_image:
                    advancedParamsFlag, advancedParamsMsg = self.advanced_config(execStep=2, configList=advancedParamsList)
                    printType = 0 if advancedParamsFlag else 2
                    self.display_logs(printType, advancedParamsMsg, self._log_parse_id)
                    if not advancedParamsFlag:
                        return False, advancedParamsMsg
                    self.display_logs(0, "高级参数配置成功", self._log_parse_id)

            # pvs_start 2s后一定出画面 不需要回填
            # 7.2.ssh高级参数
            if self.advancedSshCmdFlag and pvs_image:
                advancedSshCmdFlag, advancedSshCmdMsg = self.advanced_ssh(execStep="过视频出画面", configList=advancedSshCmdList)
                printType = 0 if advancedSshCmdFlag else 2
                self.display_logs(printType, advancedSshCmdMsg, self._log_parse_id)
                if not advancedSshCmdFlag:
                    return False, advancedSshCmdMsg

            if self.manual_stop_flag.value:
                return False, "手动停止过视频任务!"
            if successFlag:
                return True, f"过视频任务下发成功,url:{video_url}!"
            return False, f"过视频任务下发成功，但是超过{timeout}s仍未获取到[过视频开始]的回填字段!"
        except Exception as e:
            traceback.print_exc()
            return False, f"过视频任务下发异常:{e}"

    def stopFakeVideo(self) -> [bool, str]:
        """
        下发停止过视频
        :return:
        """
        ret = None
        stop_flag = False
        errMsg = ""
        if self.fakeVideoType=="3.0":
            stop_fake_video_url = f"http://{self._fake_video_config.get('executorId')}/fake-video-service/v1/stop"
        else:
            stop_fake_video_url = f"http://{self._fake_video_config.get('executorId')}/fake-video-service/v4/stop"
        try:
            ret = requests.post(
                url=stop_fake_video_url,
                json=self.stop_fake_video_json,
                timeout=20)
            content = ret.text
            print(f"停止过视频任务返回结果:{content}")
            content = json.loads(content)
            if content.get("success") != True:
                errMsg += f'停止过视频任务下发失败:{content.get("msg")}'
                stop_flag = False
            else:
                stop_flag = True
        except Exception as e:
            traceback.print_exc()
            stop_flag = False
            errMsg = f"停止过视频任务出现异常:{e}"
        finally:
            print(f"stop_fake_video_url:{stop_fake_video_url}")
            print(f"stop_fake_video_ret:{ret}")
            if ret:
                ret.close()
            if not stop_flag:
                return False, errMsg
            return True, f"停止过视频任务下发成功!"

    def create_file_path(self, path, file_type: str, *args, **kwargs) -> str:
        """
        根据传入的参数生成文件名
        :param path: 文件路径
        :param file_type:文件类型后缀
        :param args: 根据该参数生成具体的文件名
        :param kwargs:
        :return:
        """
        os.makedirs(path, exist_ok=True)
        return os.path.join(
            path,
            datetime.datetime.now().strftime("%Y%m%d%H%M%S") + \
            '_' + '_'.join([str(i) for i in list(args)]) + "." + file_type
        )

    def download_fakevideo_psFile(self,url,videoName):
        try:
            # 提取文件名（自动处理URL编码）
            parsed_url = urlparse(url)
            # filename = os.path.basename(unquote(parsed_url.query.split("=")[1]))
            filename =os.path.basename(parsed_url.path)

            # 发起下载请求
            response = requests.get(url, stream=True)
            response.raise_for_status()  # 检查HTTP错误

            file_path_root=os.path.join(self.raw_data_path, f"{videoName}")
            file_path=os.path.join(self.raw_data_path, f"{videoName}", filename)
            """确保目录存在，不存在则创建"""
            if not os.path.exists(file_path_root):
                os.makedirs(file_path_root)
                print(f"目录已创建: {file_path_root}")
            else:
                print(f"目录已存在: {file_path_root}")

            # 写入文件
            with open(file_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:  # 过滤掉保持连接的chunk
                        f.write(chunk)

            print(f"文件下载成功！保存为: {file_path}")
            print(f"文件大小: {os.path.getsize(file_path) // 1024} KB")
            return  True ,file_path

        except Exception as e:
            print(f"下载失败: {str(e)}")
            return False,f"下载失败: {str(e)}"

    def get_fakevideo_ps(self,videoName,
            timeout: int = 1800):
        t1 = time.time()
        t2 = time.time()
        print("开始封装ps流，请耐心等待，一般需要20-60s...")
        self.display_logs(0, "开始封装ps流，请耐心等待，一般需要20-60s...", self._log_parse_id)

        while (time.time()-t1)<timeout:
            try:
                params = self._status_ps_queue.get(block=True, timeout=10)
                print(f"get_fakevideo_ps 当前队列大小: {self._status_ps_queue.qsize()}")
                jobId = params.get("jobId", "")
                deviceIp = params.get("deviceIp", "")
                actionType = params.get("actionType", "")
                errCode = params.get("errCode", "")
                msg=params.get("msg","")
                print(f"jobid {jobId}\nexid {self.exe_id}\ndeviceip {deviceIp}\nactionType {actionType}\nmsg {msg}\n")
                if jobId == self.exe_id and deviceIp == self._device_ip:
                    if actionType in ["pvs_ps_video_finish","pvs_ps_bin_finish","pvs_ps_h264_finish"]:
                        # pvs_finished = True
                        logmsg=f"接收到过视频任务结束后私有信息回填(actionType:{actionType}({msg}))"
                        print(logmsg)
                        if errCode=="200":
                            dowflag,filename=self.download_fakevideo_psFile(msg,videoName)
                            if not dowflag:
                                self.display_logs(2,
                                                  f"私有信息{actionType}类型数据下载失败",
                                                  self._log_parse_id)
                                return False
                            self.display_logs(0,
                                              f"私有信息{actionType}类型数据下载成功，名称为{filename}",
                                              self._log_parse_id)
                        else:
                            self.display_logs(2, f"接收到过视频任务结束后私有信息回填(actionType:{actionType}异常：({msg}))", self._log_parse_id)
                            return False
                        continue
                    elif actionType in ["pvs_process_finish"]:
                        pvs_finished = True
                        print(f"接收到过视频任务结束后私有信息回填(actionType:{actionType}({msg}))")
                        self.display_logs(0, msg, self._log_parse_id)
                        return True
                    else:
                        # print("等待5s....")
                        # time.sleep(1)
                        continue
            except queue.Empty:
                print(f"get_status_ps_queue is empty")
                continue
        print(f"接收到过视频任务ps流相关回填信息(actionType:{actionType}({msg}))超时{timeout}")
        self.display_logs(0, f"接收到过视频任务ps流相关回填信息(actionType:{actionType}({msg}))超时3600s", self._log_parse_id)
        return False

    def faceCapture_alarm_parse(
            self,
            channelID: int,
            alarm_list: dict,
            pathPrefix: str,
            alarmStartIndex: int,
            picIndexDict: dict
    ) -> [bool, str]:
        """
        人脸抓拍报警解析及存储
        :params channelID: 通道ID
        :param alarm_list: 报警信息
        :params pathPrefix: 文件路径前缀
        :return bool, str
        """
        errMsg = ""
        resultList = []
        for alarm in alarm_list:
            try:
                if self.single_task_terminate_and_start_flag.value:
                    break
                if str(alarm.get("Info", {}).get("Channel", "")) == str(channelID) and \
                        (alarm.get("Info", {}).get("RuleType", "") == self.VCA or \
                         alarm.get("Info", {}).get("eventType", "") == self.VCA
                        ):
                    os.makedirs(os.path.join(self.raw_data_path, pathPrefix), exist_ok=True)

                    # 输出报警
                    self.display_logs(0, alarm, self._log_raw_id)
                    self.display_logs(0, f'{"*" * 20}\n', self._log_raw_id)

                    # 移动人脸图片
                    facePicPath = alarm.get("Info", {}).get("FacePicPath", "")
                    if facePicPath != "":
                        if picIndexDict[os.path.basename(facePicPath)] > 0:
                            continue
                        dstPath = os.path.join(
                            os.path.join(self.raw_data_path, pathPrefix),
                            os.path.basename(facePicPath)
                        )
                        exist_flag = os.path.exists(facePicPath)
                        # 增加重试方式alarm生成时图片还没推上来
                        for i in range(10):
                            if exist_flag:
                                break
                            time.sleep(0.5)
                            exist_flag = os.path.exists(facePicPath)
                        if not exist_flag:
                            self.display_logs(2, f"移动的图片不存在:{facePicPath}")
                            continue
                        else:
                            os.rename(facePicPath, dstPath)
                            self.display_logs(0, f"移动图片:{facePicPath} -> {dstPath}", self._log_raw_id)
                            picIndexDict[os.path.basename(facePicPath)] += 1
                    else:
                        self.display_logs(1, f"未获取到图片:{facePicPath}", self._log_raw_id)

                    # 移动背景图片
                    BgPicPath = alarm.get("Info", {}).get('BackgroundPicPath', "")
                    if BgPicPath != "":
                        if picIndexDict[os.path.basename(BgPicPath)] > 0:
                            continue
                        dstPath = os.path.join(
                            os.path.join(self.raw_data_path, pathPrefix),
                            os.path.basename(BgPicPath)
                        )
                        exist_flag = os.path.exists(BgPicPath)
                        # 增加重试方式alarm生成时图片还没推上来
                        for i in range(10):
                            if exist_flag:
                                break
                            time.sleep(0.5)
                            exist_flag = os.path.exists(BgPicPath)
                        if not exist_flag:
                            self.display_logs(2, f"移动的图片不存在:{BgPicPath}")
                            continue
                        else:
                            os.rename(BgPicPath, dstPath)
                            self.display_logs(0, f"移动图片:{BgPicPath} -> {dstPath}", self._log_raw_id)
                            picIndexDict[os.path.basename(BgPicPath)] += 1

                    else:
                        self.display_logs(1, f"未获取到图片:{BgPicPath}", self._log_raw_id)

                    alarmStartIndex += 1
                    # 输出json
                    file_path = self.create_file_path(
                        os.path.join(self.raw_data_path, pathPrefix),
                        'json',
                        *(f"channel{channelID}", self.VCA, pathPrefix, alarmStartIndex)
                    )

                    os.makedirs(os.path.dirname(file_path), exist_ok=True)
                    with open(file_path, 'w', encoding="utf-8") as f:
                        json.dump(alarm["Info"], f, indent=4, ensure_ascii=False)

                    resultList.append(alarm.get("Info", {}))
            except Exception as e:
                traceback.print_exc()
                msg = f"人脸抓拍报警解析异常:{e}!"
                print(msg)
        return True, resultList

    @classmethod
    def clean_data(cls, data):
        if isinstance(data, dict):
            return {k: cls.clean_data(v) for k, v in data.items()}
        elif isinstance(data, list):
            return [cls.clean_data(item) for item in data]
        elif isinstance(data, bytes):
            return data.decode('utf-8', errors='replace')  # 或使用base64编码
        return data

    def mixedTargetDetection_alarm_parse(
            self,
            channelID: int,
            alarm_list: dict,
            pathPrefix: str,
            alarmStartIndex: int,
            picIndexDict: dict
    ) -> [bool, list]:
        """
        全结构化报警解析及存储
        :params channelID: 通道ID
        :param alarm_list: 报警信息
        :params pathPrefix: 文件路径前缀
        :return bool, str
        """
        errMsg = ""
        resultList = []
        for alarm in alarm_list:
            try:
                if self.single_task_terminate_and_start_flag.value:
                    break
                if str(alarm.get("Info", {}).get("channelID", "")) == str(channelID) and \
                        (alarm.get("Info", {}).get("RuleType", "") == self.VCA or \
                         alarm.get("Info", {}).get("eventType", "") == self.VCA
                        ):
                    os.makedirs(os.path.join(self.raw_data_path, pathPrefix), exist_ok=True)

                    # 输出报警
                    self.display_logs(0, alarm, self._log_raw_id)
                    self.display_logs(0, f'{"*" * 20}\n', self._log_raw_id)

                    # 移动图片
                    imageList = alarm.get('ImagePath', [])
                    for image in imageList:
                        if image != "":
                            if picIndexDict[os.path.basename(image)] > 0:
                                continue
                            dstPath = os.path.join(
                                os.path.join(self.raw_data_path, pathPrefix),
                                os.path.basename(image)
                            )
                            exist_flag = os.path.exists(image)
                            # 增加重试方式alarm生成时图片还没推上来
                            for i in range(10):
                                if exist_flag:
                                    break
                                if self.single_task_terminate_and_start_flag.value:
                                    break
                                time.sleep(0.5)
                                exist_flag = os.path.exists(image)
                            if not exist_flag:
                                self.display_logs(2, f"移动的图片不存在:{image}")
                                continue
                            else:
                                os.rename(image, dstPath)
                                self.display_logs(0, f"移动图片:{image} -> {dstPath}", self._log_raw_id)
                                picIndexDict[os.path.basename(image)] += 1
                        else:
                            print(1, f"未获取到图片:{image}", self._log_raw_id)

                    alarmStartIndex += 1
                    # 输出json
                    jsonPath = alarm.get('JsonPath','')
                    if jsonPath == "":
                        self.display_logs(2, f"未获取到json文件路径:{jsonPath}", self._log_raw_id)
                    else:
                        if picIndexDict[os.path.basename(jsonPath)] > 0:
                            continue
                        dstJsonPath = os.path.join(
                            os.path.join(self.raw_data_path, pathPrefix),
                            os.path.basename(jsonPath)
                        )
                        exist_flag = os.path.exists(jsonPath)
                        # 增加重试方式alarm生成时还没推上来
                        for i in range(10):
                            if exist_flag:
                                break
                            if self.single_task_terminate_and_start_flag.value:
                                break
                            time.sleep(0.5)
                            exist_flag = os.path.exists(jsonPath)
                        if not exist_flag:
                            self.display_logs(2, f"移动的json不存在:{jsonPath}")
                        else:
                            os.rename(jsonPath, dstJsonPath)
                            self.display_logs(0, f"移动json:{jsonPath} -> {dstJsonPath}", self._log_raw_id)
                            picIndexDict[os.path.basename(jsonPath)] += 1
                    resultList.append(alarm.get("Info", {}))
            except Exception as e:
                traceback.print_exc()
                msg = f"全结构化报警解析异常:{e}!"
                print(msg)
        return True, resultList

    def elevatorAiop_alarm_parse(
            self,
            channelID: int,
            alarm_list: dict,
            pathPrefix: str,
            alarmStartIndex: int,
            picIndexDict: dict,
            taskID: str
    ) -> [bool, list]:
        """
        电梯半球-AIOP报警解析及存储（如电瓶车人体检测）
        """
        errMsg = ""
        resultList = []
        for alarm in alarm_list:
            try:
                if self.single_task_terminate_and_start_flag.value:
                    break
                if str(alarm.get("Info", {}).get("Channel", "")) == str(channelID) and \
                        alarm.get("Info", {}).get("TaskID", "").decode("utf-8") == taskID:
                    os.makedirs(os.path.join(self.raw_data_path, pathPrefix), exist_ok=True)

                    # 输出报警
                    self.display_logs(0, alarm, self._log_raw_id)
                    self.display_logs(0, f'{"*" * 20}\n', self._log_raw_id)

                    # 移动图片
                    PicPath = alarm.get("Info", {}).get("ImagePath", "")
                    if PicPath != "":
                        if picIndexDict[os.path.basename(PicPath)] > 0:
                            continue
                        dstPath = os.path.join(
                            os.path.join(self.raw_data_path, pathPrefix),
                            os.path.basename(PicPath)
                        )
                        exist_flag = os.path.exists(PicPath)
                        # 增加重试方式alarm生成时还没推上来
                        for i in range(10):
                            if exist_flag:
                                break
                            time.sleep(0.5)
                            exist_flag = os.path.exists(PicPath)
                        if not exist_flag:
                            self.display_logs(2, f"移动的图片不存在:{PicPath}")
                            continue
                        else:
                            os.rename(PicPath, dstPath)
                            self.display_logs(0, f"移动图片:{PicPath} -> {dstPath}", self._log_raw_id)
                            picIndexDict[os.path.basename(PicPath)] += 1
                    else:
                        self.display_logs(1, f"未获取到图片:{PicPath}", self._log_raw_id)

                    alarmStartIndex += 1
                    # 输出json
                    file_path = self.create_file_path(
                        os.path.join(self.raw_data_path, pathPrefix),
                        'json',
                        *(f"channel{channelID}", self.VCA, pathPrefix, alarmStartIndex)
                    )

                    os.makedirs(os.path.dirname(file_path), exist_ok=True)
                    cleaned_info = self.clean_data(alarm["Info"].get("AIOPData",{}))
                    cleaned_info = json.loads(cleaned_info)
                    with open(file_path, 'w', encoding="utf-8") as f:
                        json.dump(cleaned_info, f, indent=4, ensure_ascii=False)

                    resultList.append(cleaned_info)
            except Exception as e:
                traceback.print_exc()
                msg = f"电梯半球(taskID:{self.aiopTaskID})报警解析异常:{e}!"
                print(msg)
        return True, resultList

    def smart_alarm_parse(
            self,
            channelID: int,
            alarm_list: dict,
            pathPrefix: str,
            alarmStartIndex: int,
            picIndexDict: dict
    ) -> [bool, list]:
        """
        smart报警解析及存储
        :params channelID: 通道ID
        :param alarm_list: 报警信息
        :params pathPrefix: 文件路径前缀
        :return bool, list
            解析结果, 报警信息列表
        """
        errMsg = ""
        resultList = []
        for alarm in alarm_list:
            try:
                if self.single_task_terminate_and_start_flag.value:
                    break
                if str(alarm.get("Info", {}).get("Channel", "")) == str(channelID) and \
                        "VCA" in alarm.get("Info", {}).get("RuleType", ""):
                    os.makedirs(os.path.join(self.raw_data_path, pathPrefix), exist_ok=True)
                    alarm_tmp = alarm.copy()
                    # 输出报警
                    self.display_logs(0, alarm, self._log_raw_id)
                    self.display_logs(0, f'{"*" * 20}\n', self._log_raw_id)

                    # 移动图片
                    PicPath = alarm.get("Info", {}).get("PicPath", "")
                    if PicPath != "":
                        if picIndexDict[os.path.basename(PicPath)] > 0:
                            continue
                        dstPath = os.path.join(
                            os.path.join(self.raw_data_path, pathPrefix),
                            os.path.basename(PicPath)
                        )
                        exist_flag = os.path.exists(PicPath)
                        # 增加重试方式alarm生成时图片还没推上来
                        for i in range(10):
                            if exist_flag:
                                break
                            time.sleep(0.5)
                            exist_flag = os.path.exists(PicPath)
                        if not exist_flag:
                            self.display_logs(2, f"移动的图片不存在:{PicPath}")
                            continue
                        else:
                            if picIndexDict[os.path.basename(PicPath)] > 0:
                                continue
                            os.rename(PicPath, dstPath)
                            self.display_logs(0, f"移动图片:{PicPath} -> {dstPath}", self._log_raw_id)
                            picIndexDict[os.path.basename(PicPath)] += 1
                            time.sleep(0.5)
                            alarm_tmp["Info"]["PicPath"] = dstPath
                    else:
                        self.display_logs(1, f"未获取到图片:{PicPath}", self._log_raw_id)

                    alarmStartIndex += 1
                    # 输出json
                    file_path = self.create_file_path(
                        os.path.join(self.raw_data_path, pathPrefix),
                        'json',
                        *(f"channel{channelID}", self.VCA, pathPrefix, alarmStartIndex)
                    )

                    os.makedirs(os.path.dirname(file_path), exist_ok=True)
                    with open(file_path, 'w', encoding="utf-8") as f:
                        json.dump(alarm_tmp["Info"], f, indent=4, ensure_ascii=False)

                    resultList.append(alarm_tmp.get("Info", {}))
            except Exception as e:
                traceback.print_exc()
                msg = f"smart报警解析异常:{e}!"
                print(msg)
        return True, resultList

    def get_alarm(
            self,
            channel_ID: int,
            videoName: str,
            timeout: int = 300) -> [bool, object]:
        """
        判断是否有准备好的报文
        :param args:
        :param kwargs:
            - channelID 通道号
            - mode：pullUp/pushUp/sitUpWithHandsBehindHead/sitUpWithArmsOnChest/jumpRope/standingLongJump/volleyballSport
            - detectionMode: single/double
            - timeout: 超时时间
        :return:
            bool: 是否执行成功
            object[str|dict]: 执行信息或成绩
        """
        resultList = []
        from collections import defaultdict
        tempDict = defaultdict(int)
        alarm_index = 0
        try:
            # ***** 体育考智能-准备操作 *****
            # 训练下发及报警监听
            # 准备阶段
            # 手势识别无“准备”指令，直接“训练”
            if self.VCA == "PhysicalTraining":
                if self.eventType not in ["personnelGestureDetection"]:
                    readyFlag, readyMsg = self.physicalTrainingRunCmd_ready(
                        channel_ID=self._channel_id,
                        mode=self.eventType,
                        detectionMode=self.PhysicalTraining_detectionMode,
                        videoName=f"{videoName}",
                        timeout=120
                    )
                    if not readyFlag:
                        return False, readyMsg
                    else:
                        self.display_logs(0, readyMsg, self._log_parse_id)

                # 下发报警
                algCmdFlag, algCmdMsg = self.send_physicalTraining_alg_cmd(channel_ID, "start")
                if not algCmdFlag:
                    return False, algCmdMsg

            # 1、等待报警
            if self.alarmParseFlag == 1:
                self.display_logs(0, f"等待报警...", self._log_parse_id)
            else:
                self.display_logs(0, f"过视频进行中...", self._log_parse_id)
            t1 = time.time()
            t2 = time.time()
            continue_not_alarm = 0
            pvs_finished = False
            pvs_linkStatus = True
            pvs_linkStatus_errCode = ""

            global_alarm_start_index = 0
            while float(time.time() - t1) < timeout and not pvs_finished and\
                    not self.stop_flag  and not self.manual_stop_flag.value and\
                    not self.single_task_terminate_and_start_flag.value:
                if self.alarmParseFlag == 1:
                    print(f"等待报警数据:[time:{time.time()-t1}] [pvs_finished:{pvs_finished}] [stop_flag:{self.stop_flag}] [manual_stop_flag:{self.manual_stop_flag.value}]")
                else:
                    print(f"过视频进行中:[time:{time.time()-t1}] [pvs_finished:{pvs_finished}] [stop_flag:{self.stop_flag}] [manual_stop_flag:{self.manual_stop_flag.value}]")
                # if continue_not_alarm > 30:
                #     break
                try:
                    params = self._status_queue.get(block=True, timeout=1)
                    jobId = params.get("jobId", "")
                    deviceIp = params.get("deviceIp", "")
                    actionType = params.get("actionType", "")
                    errCode = params.get("errCode", "")
                    msg=params.get("msg","")
                    print(f"msg {msg} {actionType}")
                    if jobId == self.exe_id and deviceIp == self._device_ip:
                        if actionType in ["pvs_ps_packaging"] and errCode=="200":
                            # TODO 增加PS 流程封装状态回填记录
                            fakevideoPsFlag = self.get_fakevideo_ps(videoName, timeout=1800)
                            if not fakevideoPsFlag:
                                self.display_logs(2, "封装ps流失败，请联系工具组", self._log_parse_id)
                                return False, "封装ps 流失败，请联系工具组"
                            pvs_finished = True
                            print(f"接收到过视频任务停止相关回填信息(actionType:{actionType})")
                            continue
                        if actionType in ["pvs_jpeg_finished"] and errCode=="200":
                            # todo 增加4.0 的jpeg 抓图回传
                            self.display_logs(0,f"jpeg回传图片+1,地址为-{msg}")
                            self.fakevideoV40_imageShow_list.append(msg)
                            continue
                        if actionType in ["pvs_stop", "pvs_uninit"]:
                            pvs_finished = True
                            print(f"接收到过视频任务停止相关回填信息(actionType:{actionType})")
                            continue
                        if actionType == "pvs_linkStatus" and errCode == "500":
                            pvs_linkStatus = True
                            pvs_linkStatus_errCode = errCode
                            msg = f"设备测试过程接收到【设备连接状态异常】的回填，pvs_linkStatus:{pvs_linkStatus},pvs_linkStatus_errCode:{pvs_linkStatus_errCode},请联系过视频服务负责人排查!"
                            print(msg)
                            return False, msg
                except queue.Empty:
                    pass

                t2 = time.time()
                time.sleep(2)
                if self.alarmParseFlag == 1:
                    alarm_list = self._sdk.getAlarmInfoResult()[global_alarm_start_index:]

                    # if len(alarm_list) > 1:
                    #     continue_not_alarm = 0
                    # else:
                    #     continue_not_alarm += 1
                    #     continue

                    # 展示原始报警
                    print(f"获取到报警信息长度:{len(alarm_list)}")
                    global_alarm_start_index += len(alarm_list)
                    display_alarm = f'{"*"*15}\n'.join([str(alarm) for alarm in alarm_list])
                    # print(0, display_alarm, self._log_raw_id)
                    # print(0, f'{"*"*15}\n', self._log_raw_id)

                    if self.alarmFliterCap == 1:
                        if self.VCA == "faceCapture":
                            getAlarmFlag, getAlarmInfo = self.faceCapture_alarm_parse(
                                channel_ID,
                                alarm_list,
                                videoName,
                                alarm_index,
                                tempDict
                            )
                            alarm_index += len(getAlarmInfo)
                            if getAlarmFlag:
                                resultList += getAlarmInfo
                        elif self.VCA == "mixedTargetDetection":
                            getAlarmFlag, getAlarmInfo = self.mixedTargetDetection_alarm_parse(
                                channel_ID,
                                alarm_list,
                                videoName,
                                alarm_index,
                                tempDict
                            )
                            alarm_index += len(getAlarmInfo)
                            if getAlarmFlag:
                                resultList += getAlarmInfo
                        elif self.VCA == "ElevatorRunningDetection-aiop-1":
                            getAlarmFlag, getAlarmInfo = self.elevatorAiop_alarm_parse(
                                channel_ID,
                                alarm_list,
                                videoName,
                                alarm_index,
                                tempDict,
                                self.aiopTaskID
                            )
                            alarm_index += len(getAlarmInfo)
                            if getAlarmFlag:
                                resultList += getAlarmInfo
                        elif self.VCA == "Smart":
                            getAlarmFlag, getAlarmInfo = self.smart_alarm_parse(
                                channel_ID,
                                alarm_list,
                                videoName,
                                alarm_index,
                                tempDict
                            )
                            alarm_index += len(getAlarmInfo)
                            if getAlarmFlag:
                                resultList += getAlarmInfo
                        elif self.VCA == "PhysicalTraining":
                            getAlarmFlag, getAlarmInfo = self.physicalTrainingRunCmd_training(
                                channel_ID = channel_ID,
                                mode = self.eventType,
                                detectionMode = self.PhysicalTraining_detectionMode,
                                alarmList = alarm_list,
                                videoName = videoName
                            )
                            alarm_index += len(getAlarmInfo)
                            if getAlarmFlag:
                                resultList += getAlarmInfo
                        else:
                            for alarm in alarm_list:
                                if self.single_task_terminate_and_start_flag.value:
                                    break
                                if str(alarm.get("Info", {}).get("Channel", "")) == str(channel_ID) and \
                                        (alarm.get("Info", {}).get("RuleType", "") == self.VCA or \
                                                alarm.get("Info", {}).get("eventType", "") == self.VCA
                                        ):
                                    os.makedirs(os.path.join(self.raw_data_path, videoName), exist_ok=True)

                                    # 输出报警
                                    self.display_logs(0, alarm, self._log_raw_id)
                                    self.display_logs(0, f'{"*" * 20}\n', self._log_raw_id)

                                    # 移动图片
                                    picPath = alarm.get("Info", {}).get("PicPath", "")
                                    if picPath != "":
                                        if tempDict[os.path.basename(picPath)] >= 1:
                                            continue
                                        alarm_index += 1
                                        dstPath = os.path.join(
                                            os.path.join(self.raw_data_path, videoName),
                                            os.path.basename(picPath)
                                        )
                                        exist_flag = os.path.exists(picPath)

                                        # 增加重试方式alarm生成时还没推上来
                                        for i in range(10):
                                            if exist_flag:
                                                break
                                            time.sleep(0.5)
                                            exist_flag = os.path.exists(picPath)
                                        if not exist_flag:
                                            print(2, f"移动的图片不存在:{picPath}")
                                            continue
                                        else:
                                            os.rename(picPath, dstPath)
                                            print(0, f"移动图片:{picPath} -> {dstPath}", self._log_raw_id)
                                    else:
                                        print(1, f"未获取到图片:{picPath}", self._log_raw_id)
                                        continue

                                    # 输出json
                                    file_path = self.create_file_path(
                                        os.path.join(self.raw_data_path, videoName),
                                        'json',
                                        *(f"channel{channel_ID}", self.VCA, videoName, alarm_index)
                                    )

                                    os.makedirs(os.path.dirname(file_path), exist_ok=True)
                                    with open(file_path, 'w', encoding="utf-8") as f:
                                        json.dump(alarm, f, indent=4, ensure_ascii=False)

                                    resultList.append(alarm.get("Info", {}))

                                    # TODO
                                    tempDict[os.path.basename(picPath)] += 1
                    else:
                        # 存储所有报警信息
                        getAlarmFlag, getAlarmInfo = self.save_all_alarm(
                            alarm_list,
                            videoName,
                            alarm_index
                        )
                        if getAlarmFlag:
                            resultList += getAlarmInfo


                # # 获取图片
                # srcPath = os.path.join(BASE_PATH, "Picture")
                # dstPath = os.path.join(self.raw_data_path, videoName)
                # moveFlag, moveMsg = self.move_files(srcPath, dstPath)
                # if not moveFlag:
                #     self.display_logs(2, moveMsg)
                # else:
                #     self.display_logs(0, moveMsg)

            if self.manual_stop_flag.value:
                # if self.fakeVideoType=="4.0":
                #     # TODO 增加PS 流程封装状态回填记录
                #     fakevideoPsFlag = self.get_fakevideo_ps(videoName, timeout=1800)
                #     if not fakevideoPsFlag:
                #         self.display_logs(2, "手动强制停止，封装ps流失败，请联系工具组", self._log_parse_id)
                #         return False, "手动强制停止任务，封装ps 流失败，请联系工具组"
                #     self.display_logs(0, "手动强制停止，封装ps流成功", self._log_parse_id)
                msg = f"强制手动停止过视频任务!"
                return False, msg

            if self.alarmParseFlag == 1:
                if self.single_task_terminate_and_start_flag.value:
                    msg = f"终止当前视频任务并进入下一个任务!"
                    return False, msg

                # 有的报警推送较慢，增加等待时间，保证所有报警都解析完毕
                time.sleep(5)
                print(f"等待报警数据:[time:{time.time() - t1}] [pvs_finished:{pvs_finished}] [stop_flag:{self.stop_flag}]")
                alarm_list = self._sdk.getAlarmInfoResult()[global_alarm_start_index:]
                # 展示原始报警
                display_alarm = f'{"*"*15}\n'.join([str(alarm) for alarm in alarm_list])
                print(0, display_alarm, self._log_raw_id)
                print(0, f'{"*"*15}\n', self._log_raw_id)

                if self.alarmFliterCap == 1:
                    if self.VCA == "faceCapture":
                        getAlarmFlag, getAlarmInfo = self.faceCapture_alarm_parse(
                            channel_ID,
                            alarm_list,
                            videoName,
                            alarm_index,
                            tempDict
                        )
                        alarm_index += len(getAlarmInfo)
                        if getAlarmFlag:
                            resultList += getAlarmInfo
                    elif self.VCA == "mixedTargetDetection":
                        getAlarmFlag, getAlarmInfo = self.mixedTargetDetection_alarm_parse(
                            channel_ID,
                            alarm_list,
                            videoName,
                            alarm_index,
                            tempDict
                        )
                        alarm_index += len(getAlarmInfo)
                        if getAlarmFlag:
                            resultList += getAlarmInfo
                    elif self.VCA == "ElevatorRunningDetection-aiop-1":
                        getAlarmFlag, getAlarmInfo = self.elevatorAiop_alarm_parse(
                            channel_ID,
                            alarm_list,
                            videoName,
                            alarm_index,
                            tempDict,
                            self.aiopTaskID
                        )
                        alarm_index += len(getAlarmInfo)
                        if getAlarmFlag:
                            resultList += getAlarmInfo
                    elif self.VCA == "Smart":
                        getAlarmFlag, getAlarmInfo = self.smart_alarm_parse(
                            channel_ID,
                            alarm_list,
                            videoName,
                            alarm_index,
                            tempDict
                        )
                        alarm_index += len(getAlarmInfo)
                        if getAlarmFlag:
                            resultList += getAlarmInfo
                    elif self.VCA == "PhysicalTraining":
                        getAlarmFlag, getAlarmInfo = self.physicalTrainingRunCmd_training(
                            channel_ID=channel_ID,
                            mode=self.eventType,
                            detectionMode=self.PhysicalTraining_detectionMode,
                            alarmList=alarm_list,
                            videoName=videoName
                        )
                        alarm_index += len(getAlarmInfo)
                        if getAlarmFlag:
                            resultList += getAlarmInfo
                    else:
                        for alarm in alarm_list:
                            if self.single_task_terminate_and_start_flag.value:
                                break
                            if str(alarm.get("Info", {}).get("Channel", "")) == str(channel_ID) and \
                                        alarm.get("Info", {}).get("RuleType", "") == self.VCA:
                                os.makedirs(os.path.join(self.raw_data_path, videoName), exist_ok=True)

                                # 输出报警
                                self.display_logs(0, alarm, self._log_raw_id)
                                self.display_logs(0, f'{"*" * 20}\n', self._log_raw_id)
                                # 移动图片
                                picPath = alarm.get("Info", {}).get("PicPath", "")
                                if picPath != "":
                                    if tempDict[os.path.basename(picPath)] >= 1:
                                        continue
                                    alarm_index += 1
                                    dstPath = os.path.join(
                                        os.path.join(self.raw_data_path, videoName),
                                        os.path.basename(picPath)
                                        )
                                    exist_flag = os.path.exists(picPath)
                                    # 增加重试方式alarm生成时还没推上来
                                    for i in range(10):
                                        if exist_flag:
                                            break
                                        time.sleep(0.5)
                                        exist_flag = os.path.exists(picPath)
                                    if not exist_flag:
                                        print(2, f"移动的图片不存在:{picPath}")
                                        continue
                                    else:
                                        os.rename(picPath, dstPath)
                                        print(0, f"移动图片:{picPath} -> {dstPath}", self._log_raw_id)
                                else:
                                    print(1, f"未获取到图片:{picPath}", self._log_raw_id)
                                    continue

                                file_path = self.create_file_path(
                                    os.path.join(self.raw_data_path, videoName),
                                    'json',
                                    *(f"channel{channel_ID}", self.VCA, videoName, alarm_index)
                                )

                                os.makedirs(os.path.dirname(file_path), exist_ok=True)
                                with open(file_path, 'w', encoding="utf-8") as f:
                                    json.dump(alarm, f, indent=4, ensure_ascii=False)

                                resultList.append(alarm.get("Info", {}))
                                # TODO
                                tempDict[os.path.basename(picPath)] += 1
                else:
                    # 存储所有报警信息
                    getAlarmFlag, getAlarmInfo = self.save_all_alarm(
                        alarm_list,
                        videoName,
                        alarm_index
                    )
                    if getAlarmFlag:
                        resultList += getAlarmInfo

            # # 获取图片
            # srcPath = os.path.join(BASE_PATH, "Picture")
            # dstPath = os.path.join(self.raw_data_path, videoName)
            # moveFlag, moveMsg = self.move_files(srcPath, dstPath)
            # if not moveFlag:
            #     self.display_logs(2, moveMsg)
            # else:
            #     self.display_logs(0, moveMsg)

            # TODO
            # tempFile = file_path = self.create_file_path(
            #             os.path.join(self.raw_data_path, videoName),
            #             'json',
            #             *("tempFile",)
            #         )
            # with open(tempFile, 'w', encoding="utf-8") as f:
            #     json.dump(tempDict, f, indent=4, ensure_ascii=False)
            if self.single_task_terminate_and_start_flag.value:
                msg = f"终止当前视频任务并进入下一个任务!"
                return False, msg

            if self.alarmParseFlag == 1 and len(resultList) == 0:
                if self.alarmFliterCap == 1:
                    msg = f"未接收到报警数据，超时时间{timeout}秒"
                else:
                    msg = f"未接收到报警数据，请确认该智能是否会产生报警信息"
                return False, msg
            else:
                return True, resultList
        except Exception as e:
            traceback.print_exc()
            msg = f"接收报警的过程出现异常:{e}!"
            return False, msg

    def save_all_alarm(
            self,
            alarm_list: dict,
            pathPrefix: str,
            alarmStartIndex: int
    ) -> [bool, list]:
        """
        保存所有报警信息
        :param alarm_list: 报警信息列表
        :param pathPrefix: 保存路径前缀
        :return:
            bool 是否执行成功
            list 所有报警信息
        """
        errMsg = ""
        resultList = []
        for alarm in alarm_list:
            try:
                if self.single_task_terminate_and_start_flag.value:
                    break

                if len(alarm) == 0:
                    continue

                # 过滤GIS等信息
                if len(alarm.get("Info")) == 0:
                    continue

                alarmStartIndex += 1
                # 输出json
                file_path = self.create_file_path(
                    os.path.join(self.raw_data_path, pathPrefix),
                    'json',
                    *(pathPrefix, alarmStartIndex)
                )

                os.makedirs(os.path.dirname(file_path), exist_ok=True)
                with open(file_path, 'w', encoding="utf-8") as f:
                    json.dump(alarm["Info"], f, indent=4, ensure_ascii=False)

                resultList.append(alarm.get("Info", {}))
            except Exception as e:
                traceback.print_exc()
                msg = f"报警信息保存异常:{e}!"
                print(msg)

        return True, resultList

    def startRecord(
            self,
            video_path: str,
            channel_id: int=1,
            stream_id: int=1
    ) -> [bool, str]:
        """
        开始录像
        :param video_path: 录像文件路径
        :param channel_id: 通道号
        :param stream_id: 码流号
        :return:
            bool 是否执行成功
            str 执行信息
        """
        stream_dict = {
            0: "主码流",
            1: "子码流",
            2: "三码流",
            3: "虚拟码流",
        }
        try:
            play_handler = self._sdk.StartClientRecord(
                video_file_path=video_path,
                channel=channel_id,
                streamType=stream_id)
            if play_handler == -1:
                return False, f"设备第{channel_id}通道第{stream_dict.get(stream_id, '')}码流开启录像失败，取流句柄为{play_handler}!"
            self._record_handle = play_handler
            return True, f"设备第{channel_id}通道第{stream_dict.get(stream_id, '')}码流开启录像成功，取流句柄为{play_handler}!"
        except Exception as e:
            traceback.print_exc()
            return False, f"设备第{channel_id}通道第{stream_dict.get(stream_id, '')}码流开启录像异常:{e}"

    def stopRecord(self):
        """
        停止录像
        :return:
        """
        try:
            if self._record_handle != -1:
                self._sdk.StopClientRecord(self._record_handle)
                self._record_handle = -1
        except Exception as e:
            traceback.print_exc()
            print(f"设备停止录像异常:{e}!")

    def trans_ruleTxt_to_json(self,file_path):
        # 方法1: 自动检测编码
        flag = False
        errMsg = ""
        try:
            import chardet
            with open(file_path, 'rb') as f:
                raw_data = f.read()
                encoding = chardet.detect(raw_data)['encoding']
                # 如果检测不到编码，使用常见的中文编码
                if not encoding:
                    encoding = 'gbk'  # 或 'gb2312', 'gb18030'

            with open(file_path, 'r', encoding=encoding) as f:
                content = f.read()
                content = json.loads(content)
                flag = True
            return True, content
        except UnicodeDecodeError:
            # 方法2: 尝试常见的中文编码
            encodings = ['gbk', 'gb2312', 'gb18030', 'utf-8', 'latin-1']
            for encoding in encodings:
                try:
                    with open(file_path, 'r', encoding=encoding) as f:
                        content = f.read()
                        content = json.loads(content)
                    flag = True
                    break
                except UnicodeDecodeError:
                    continue
            if flag:
                return True, content
            else:
                return False, f"无法解码文件 {file_path}"
        except Exception as e:
            flag = False
            errMsg = f"转换规则文件异常:{e}"
            return flag, errMsg

    def save_result_to_json(self, rawDict: dict) -> [bool, str]:
        """
        将检测结果保存到json文件中
        :param rawDict:
        :return:
            bool: 是否保存成功
            str: 保存信息
        """
        try:
            file_path = self.create_file_path(
                os.path.join(self.raw_data_path, "testResult"),
                'json',
                *(f"channel{self._channel_id}", self.VCA, "testResult")
            )
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(rawDict, f, indent=4, ensure_ascii=False)
            return True, f"检测结果保存成功，保存路径为:{file_path}"
        except Exception as e:
            traceback.print_exc()
            return False, f"过视频测试结果保存异常:{e}!"

    def clear_queue(self, q):
        """
        清空队列
        """
        while not q.empty():
            print(f"{q} queue clean")
            try:
                q.get_nowait()
            except queue.Empty:
                print("queue.Empty")
                break
        return

    # 测试初始化日志
    def init_dev_log(self, log_path: str=None) -> [bool, str]:
        """
        测试日志初始化
        :params: log_path: 日志路径
        :return:
            [bool, str]: [日志初始化是否成功，日志初始化信息]
        """

        try:
            if log_path is None or log_path == "":
                # 1.获取当前执行路径
                nowdate_path = datetime.datetime.now().strftime('%Y-%m-%d')
                nowdate = datetime.datetime.now().strftime('%Y%m%dT%H%M%S')

                # 组装日志路径
                log_dir_path = os.path.join(BASE_PATH, 'logs', nowdate_path)
                log_name = f"{nowdate}_device_operation_log.txt"
            else:
                log_dir_path = os.path.dirname(log_path)
                log_name = os.path.basename(log_path)

            os.makedirs(log_dir_path, exist_ok=True)

            # 输出重定向
            sys.stdout = Logger(path=log_dir_path, name=log_name)
            return True, f"测试日志初始化成功，日志路径为:{log_dir_path}"
        except Exception as e:
            traceback.print_exc()
            msg = f"测试日志初始化失败：{e}!"
            print(msg)
            return False, msg

    def check_resolution(self) -> [bool, str]:
        """
        校验过视频参数配置和设备实际sensor分辨率是否一致
        """
        try:
            # 下发命令前，ssh重连
            sshFlag, sshMsg = self.ssh_client_retry()
            if not sshFlag:
                self.stop_flag = True
                return False, sshMsg

            cmd = f"dsp_debug gfov"
            sshData = self._zhimakaimen.send_cmd(self._ssh, cmd)
            time.sleep(2)
            print(f"dsp_debug gfov = {sshData}")
            if "org_w" not in sshData:
                return False, "获取设备sensor分辨率失败，请检查设备是否正常!"

            org_w_list = re.findall(r'org_w\s*=\s*(\d+)', sshData)
            org_h_list = re.findall(r'org_h\s*=\s*(\d+)', sshData)
            if len(org_w_list) == 0 or len(org_h_list) == 0:
                return False, "获取设备sensor分辨率失败，请检查设备是否正常!"

            org_w = int(org_w_list[0])
            org_h = int(org_h_list[0])
            if org_w != int(self._fake_video_config["dstWidth"]) or org_h != int(self._fake_video_config["dstHeight"]):
                return False, f"设备sensor分辨率为{org_w}*{org_h}，与过视频配置参数中设置的目标分辨率{int(self._fake_video_config['dstWidth'])}*{int(self._fake_video_config['dstHeight'])}不一致!"
            return True, f"设备sensor分辨率为{org_w}*{org_h}，与过视频配置参数中设置的目标分辨率{int(self._fake_video_config['dstWidth'])}*{int(self._fake_video_config['dstHeight'])}一致!"
        except Exception as e:
            traceback.print_exc()
            msg = f"校验分辨率出现异常:{e}"
            return False, msg

    def stop(self):
        """
        终止整个测试进程
        :return:
        """
        self.manual_stop_flag.value = True
        # self.stop_flag = True

    def Before(self) -> [bool, str]:
        """
        测试前操作
        :return: bool, str
            是否执行成功，执行信息
        """
        try:
            self.sshLogFlag = self.test_config_info["sshLogFlag"]
            self.sshCmdFlag = self.test_config_info["sshCmdFlag"]
            self.sshCmdList = self.test_config_info["sshCmdList"]
            self.sshCmdStep = self.test_config_info["sshCmdStep"]
            self.posEnabled_V3 = self.test_config_info["posEnabled_V3"]
            self.posEnabled_V4 = self.test_config_info["posEnabled_V4"]
            self.isapiConfigFlag = self.test_config_info["isapiConfigFlag"]
            self.isapiConfigStep = self.test_config_info["isapiConfigStep"]
            self.recordFlag = self.test_config_info["recordFlag"]
            self.alarmParseFlag = self.test_config_info["alarmParseFlag"]
            self.enabledClose = self.test_config_info["enabledClose"]
            self.pvsStartPassStatusList = self.test_config_info["pvsStartPassStatusList"]
            self.alarmActivate = self.test_config_info["alarmActivate"]
            self.alarmActivateAd = self.test_config_info["alarmActivateAd"]
            self.alarmFliterCap = self.test_config_info["alarmFliterCap"]
            self.resolutionCheck = self.test_config_info["resolutionCheck"]
            self.hiklinkNoticeFlag = self.test_config_info["hiklinkNoticeFlag"]
            self.hiklinkRecipient = self.test_config_info["hiklinkRecipient"]

            # 日志重定向
            log_init_flag, log_init_msg = self.init_dev_log(self.tool_log_path)
            if not log_init_flag:
                msg = f"测试进程日志重定向失败，测试进程日志可能记录失败!"
                self.display_logs(2, msg, self._log_parse_id)
            else:
                msg = f"测试进程日志重定向成功，测试进程日志将记录在:{self.tool_log_path}!"
                self.display_logs(0, msg, self._log_parse_id)

            self.display_logs(0, f"整个测试任务开始前初始化...", self._log_parse_id)
            init_flag, init_msg = self._device_init(["isapi", "ssh"])
            if not init_flag:
                return False, init_msg

            # 过视频参数与设备sensor分辨率校验
            if self.fakeVideoType=="3.0":
                if self.resolutionCheck == 1:
                    res_flag, res_msg = self.check_resolution()
                    if not res_flag:
                        return False, res_msg
                else:
                    self.display_logs(0, f"用户选择不校验分辨率!", self._log_parse_id)

            # # 记录设备ssh日志
            # sshFlag, sshMsg = self.ssh_log_start()
            # msg = f"设备ssh日志记录失败"
            # if not sshFlag:
            #     self.display_logs(2, msg, self._log_parse_id)
            # self.display_logs(0, sshMsg, self._log_parse_id)

            # 1、本机ip校验 # TODO 可增加IP是否有效的校验
            if self._local_ip == "":
                return False, "获取本机ip为空，无法下发过视频任务，即将退出任务..."

            # 2、组装过视频参数（视频参数配置相关）
            if self.fakeVideoType=="3.0":
                self.start_fake_video_json=START_FAKE_VIDEO_JSON
                self.start_fake_video_json["srcHeight"] = int(self._fake_video_config["srcHeight"])
                self.start_fake_video_json["srcWidth"] = int(self._fake_video_config["srcWidth"])
                self.start_fake_video_json["dstHeight"] = int(self._fake_video_config["dstHeight"])
                self.start_fake_video_json["dstWidth"] = int(self._fake_video_config["dstWidth"])
                self.start_fake_video_json["spScale"] = int(self._fake_video_config["spScale"])
                self.start_fake_video_json["srcFPS"] = int(self._fake_video_config["srcFPS"])
                self.start_fake_video_json["dstFPS"] = int(self._fake_video_config["dstFPS"])
                self.start_fake_video_json["spPick"] = int(self._fake_video_config["spPick"])
                self.start_fake_video_json["formatType"] = int(self._fake_video_config["formatType"])
                self.start_fake_video_json["ip"] = self._device_info_dict["ip"]
                self.start_fake_video_json["channelNum"] = int(self._channelNum)
                self.start_fake_video_json["channelCapabs"] = [self.CHANNEL_ID_DICT[int(self._device_info_dict["channel_id"])]]
                self.start_fake_video_json["jobId"] = self.exe_id
                self.start_fake_video_json["kingIp"] = f"{self._local_ip}:{FAKE_VIDEO_LISTENER_SERVER_PORT}"

                # 停止报文
                self.stop_fake_video_json = STOP_FAKE_VIDEO_JSON
                self.stop_fake_video_json["ip"]=self._device_info_dict["ip"]

            elif self.fakeVideoType=="4.0":
                # TODO 组装V4.0参数
                self.start_fake_video_json = START_FAKE_VIDEO_V4_JSON
                self.start_fake_video_json["pvsType"] = int(pvsTypeDic.get(self._fake_video_config["pvsType"],1))
                self.start_fake_video_json["DataType"] = int(dataTypeDic.get(self._fake_video_config["DataType"],1))
                self.start_fake_video_json["formatType"] = int(pvsFormatTypeDic.get(self._fake_video_config["formatType"],1))
                self.start_fake_video_json["videoStreamSd"] = int(videoStreamSdDic.get(self._fake_video_config["videoStreamSd"],1))
                self.start_fake_video_json["PvsDevicePorN"] = self._fake_video_config["PvsDevicePorN"]
                self.start_fake_video_json["DeviceIP"] = self._device_info_dict["ip"]
                self.start_fake_video_json["loginName"] =self._device_username
                self.start_fake_video_json["loginPwd"]=self._device_password
                self.start_fake_video_json["channelCapabs"] = [
                    self.CHANNEL_ID_DICT[int(self._device_info_dict["channel_id"])]]
                self.start_fake_video_json["channel"]=int(self._device_info_dict["channel_id"])
                self.start_fake_video_json["jobId"] = self.exe_id
                self.start_fake_video_json["KingIP"] = f"{self._local_ip}:{FAKE_VIDEO_LISTENER_SERVER_PORT}"
                self.start_fake_video_json["JpegStartInterval"]=self._fake_video_config["JpegStartInterval"]
                self.start_fake_video_json["JpegCapTimesFlag"]=self._fake_video_config["JpegCapTimesFlag"]
                # 后续可能增加 是否同步  本地local

                # 停止报文
                self.stop_fake_video_json = STOP_FAKE_VIDEO_V4_JSON
                self.stop_fake_video_json["DeviceIP"]=self._device_info_dict["ip"]

            else:
                return False,f"整个测试任务开始前初始化失败!，不支持该过视频类型"

            # TODO
            # 3.POS使能开启
            # 3.1.V3使能

            # 3.2.V4使能

            # ATK智能获取初始PTZ位置
            if self.VCA == "Smart-ATK":
                flag, positionList = self.getPTZStatus(channelID=self._channel_id)
                if not flag:
                    return False, f"测试前获取PTZ初始位置失败啊:{positionList}!"
                self.initPTZ["pan"] = positionList[0]
                self.initPTZ["tilt"] = positionList[1]
                self.initPTZ["zoom"] = positionList[2]

            return True, f"整个测试任务开始前初始化成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"整个过视频进程任务执行前初始化操作出现异常:{str(e)}"

    def After(self, printType, exceptMsg, traceMsg):
        """
        测试后操作
        :params printType: 打印类型
        :params exceptMsg: 异常信息
        :params traceMsg: 调用栈信息
        :return: None
        """
        try:
            self.display_logs(0, f"整个测试任务结束后去初始化...", self._log_parse_id)
            # 1、保存测试结果
            saveResFlag, saveResMsg = self.save_result_to_json(self.test_result_dict)
            if not saveResFlag:
                print(f"保存测试结果失败:{saveResMsg}")
            else:
                print(f"保存测试结果成功:{saveResMsg}")
                
            # 测试结果通知
            if self.hiklinkNoticeFlag == 1 and self.hiklinkRecipient not in [None, "", " "]:
                summaryFlag, summaryMsg = self.testResultSummary()
                if not summaryFlag:
                    self.display_logs(1, f"测试结果汇总失败:{summaryMsg}", self._log_parse_id)
                else:
                    noticeFlag, noticeMsg = asyncio.run(
                        notice_by_hiklink(recipient=[self.hiklinkRecipient], content=summaryMsg)
                    )
                    if not noticeFlag:
                        self.display_logs(1, f"测试结果通知失败:{noticeMsg}", self._log_parse_id)
                    else:
                        self.display_logs(0, f"测试结果通知成功!", self._log_parse_id)
            else:
                print(f"不发送测试结果通知!")

            # 2、手动中断或其他方式中断需再执行停止训练、停止停止过视频服务等操作
            if self.manual_stop_flag.value or self.stop_flag:
                # 2.1、停止过视频任务报文
                # self.stop_fake_video_json["ip"] = self._device_info_dict["ip"]
                stopTestFlag, stopTestMsg = self.stopFakeVideo()
                if not stopTestFlag:
                    self.display_logs(2, f"手动或其他方式中断测试进程后停止过视频任务失败:{stopTestMsg}", self._log_parse_id)
                else:
                    self.display_logs(0, f"手动或其他方式中断测试进程后停止过视频任务成功!", self._log_parse_id)

                # 2.2、ssh命令开启过视频使能
                enabledFlag, enabledMsg = self.device_fakeVideoServer_enabled("false")
                if not enabledFlag:
                    self.display_logs(2, f"手动或其他方式中断测试进程后ssh停止过视频使能失败:{enabledMsg}", self._log_parse_id)
                else:
                    self.display_logs(0, f"手动或其他方式中断测试进程后ssh停止过视频使能成功!", self._log_parse_id)

            # 2.3、关闭设备布防
            if self._sdk is not None and self._sdk.alarm_handle != -1:
                self._sdk.closeAlarmChan(self._sdk.alarm_handle)


            # 3、释放sdk、isapi等资源
            if self._sdk is not None:
                self._sdk.logout()
                self._sdk = None
            self._isapi = None
            
            # # 4.关闭ssh日志记录线程
            # sshFlag, sshMsg = self.ssh_log_stop()
            # if not sshFlag:
            #     self.display_logs(2, f"关闭ssh日志记录线程失败:{sshMsg}", self._log_parse_id)
            # self.display_logs(0, f"关闭ssh日志记录线程成功!", self._log_parse_id)
            

            del self._sample_rule_config_dict
            del self.test_result_dict
            # 发送测试结束信号
            self.endTestPrint(printType=printType, exceptMsg=exceptMsg, traceMsg=traceMsg)
        except Exception as e:
            traceback.print_exc()
            print(f"整个测试任务结束后去初始化出现异常:{str(e)}")

    def caseBefore(
            self,
            video_url: str,
            videoName: str,
            rule_config_file_path: str,
            advancedParamsList: list=None,
            advancedSshCmdList: list=None,
            advancedAlarmRuleList: list=None
    ) -> [bool, object]:
        """
        单个过视频任务开始前操作
        :params video_url: 视频地址
        :params rule_config_file_path: 规则文件路径
        :params advancedParamsList: 高级参数
        :return:
            bool 执行成功
            object 执行失败原因 | 执行反馈结果
        """
        returnDict = {}
        try:
            self.display_logs(0, f"单个过视频任务开始前初始化...", self._log_parse_id)
            # # 删除Picture文件夹下的所有文件夹
            # if os.path.exists(os.path.join(BASE_PATH, "Picture")):
            #     delAllDirFlag, delAllDirMsg = self.rm_files(os.path.join(BASE_PATH, "Picture"))
            #     if not delAllDirFlag:
            #         return False, delAllDirMsg

            # todo 过视频4.0 协议判断是否支持过视频
            # if self.fakeVideoType == "4.0":
            #     flag,reqMsg=self.pvs_judge_capability(self._device_ip,"80",self._device_username,self._device_password)
            #     if not flag:
            #         print(reqMsg)
            #         return False,reqMsg
            # 清空轮播列表
            # self.fakevideoV40_imageShow_list=[]

            init_flag, init_msg = self._device_init(["sdk"], **{"sdkConfig": {
                "alarmPicPath": os.path.join(self.raw_data_path, videoName)},
                "customAlarmType": self.alarmParseFlag,
                "customAlarmRules": advancedAlarmRuleList
            })
            if not init_flag:
                return False, init_msg

            # 2.ssh日志记录
            os.makedirs(os.path.join(self.raw_data_path, videoName), exist_ok=True)
            ssh_log_path = self.create_file_path(
                os.path.join(self.raw_data_path, videoName),
                "txt",
                *("ssh_log",)
            )
            sshFlag, sshMsg = self.ssh_log_start(ssh_log_path)
            if not sshFlag:
                self.display_logs(2, sshMsg, self._log_parse_id)
            self.display_logs(0, sshMsg, self._log_parse_id)
            returnDict["sshLog"] = ssh_log_path
            
            # 发送ssh命令
            if self.sshCmdFlag and self.sshCmdStep == 1:
                cmdFlag, cmdMsg = self.send_ssh_cmd(self.sshCmdList)
                if not cmdFlag:
                    self.display_logs(2, cmdMsg, self._log_parse_id)
                    return False, cmdMsg
                else:
                    self.display_logs(0, cmdMsg, self._log_parse_id)

            # 3、无预览判断
            # 强制下发停止
            self.device_fakeVideoServer_enabled("false")
            lostPreviewFlag, lostPreviewMsg = self.dsp_lostPreview_judge()
            if not lostPreviewFlag:
                return False, lostPreviewMsg
            elif not lostPreviewMsg[0]:
                print(lostPreviewMsg[2])
            elif not lostPreviewMsg[1]:
                print(lostPreviewMsg[2])
            else:
                self.stop_flag = True
                msg = lostPreviewMsg[2] + ",停止测试任务保留设备无预览环境!"
                return False, msg
            self.display_logs(0, f"无预览判断通过!", self._log_parse_id)

            # 4、规则框配置（基于配置顺序和configFlag共同判断）
            if self.isapiConfigFlag == 1 and self.isapiConfigStep == 1:
                self.display_logs(0, "开始设备配置(过视频测试前)...", self._log_parse_id)
                configFlag, configMsg = self.config_total(rule_config_file_path)
                printType = 0 if configFlag else 2
                self.display_logs(printType, configMsg, self._log_parse_id)
                if not configFlag:
                   return False, configMsg

            # 5.高级参数配置（基于配置顺序和configFlag共同判断）
            # 5.1.isapi高级参数
            if self.advancedDetectionConfigFlag:
                advancedParamsFlag, advancedParamsMsg = self.advanced_config(execStep=1, configList=advancedParamsList)
                printType = 0 if advancedParamsFlag else 2
                self.display_logs(printType, advancedParamsMsg, self._log_parse_id)
                if not advancedParamsFlag:
                    return False, advancedParamsMsg
                self.display_logs(0, "高级参数配置成功", self._log_parse_id)

            # 5.2.ssh高级参数
            if self.advancedSshCmdFlag:
                advancedSshCmdFlag, advancedSshCmdMsg = self.advanced_ssh(execStep="过视频开始前", configList=advancedSshCmdList)
                printType = 0 if advancedSshCmdFlag else 2
                self.display_logs(printType, advancedSshCmdMsg, self._log_parse_id)
                if not advancedSshCmdFlag:
                    return False, advancedSshCmdMsg

            # 6、ssh命令开启过视频使能
            enabledFlag, enabledMsg = self.device_fakeVideoServer_enabled("true")
            if not enabledFlag:
                return False, enabledMsg
            self.display_logs(0, "单个过视频任务开始前初始化通过ssh开启过视频使能成功", self._log_parse_id)

            # todo 过视频4.0 协议判断是否支持过视频
            if self.fakeVideoType == "4.0":
                reqFlag,pvsFlag,reqMsg=self.pvs_judge_capability_or_pvsStatus(channel=self._channel_id,enable=1)
                if not reqFlag:
                    print(reqMsg)
                    self.display_logs(2, reqMsg, self._log_parse_id)
                    return False,reqMsg
                print(reqMsg)
                self.display_logs(0, reqMsg, self._log_parse_id)

            # 7、开启设备布防
            if self.alarmParseFlag == 1:
                setUp_alarm_flag = self._sdk.setupAlarmChan(
                    level=0,
                    alarm_info_type="new_alarm_type",
                    deploy_type="realtime",
                    upload_way="variable_length"
                )
                if setUp_alarm_flag == -1:
                    return False, f"单个过视频任务开始前初始化开启设备布防失败!"
                self.display_logs(0, "单个过视频任务开始前初始化开启设备布防成功", self._log_parse_id)

            # 8、开始录像
            if self.recordFlag == 1:
                os.makedirs(os.path.join(self.raw_data_path, videoName), exist_ok=True)
                video_path = self.create_file_path(
                    os.path.join(self.raw_data_path, videoName),
                    "mp4",
                    *(f"channel{self._channel_id}", self.VCA)
                )
                record_flag, record_msg = self.startRecord(
                    video_path,
                    self._channel_id,
                    self._stream_id
                )
                if not record_flag:
                    return False, f"单个过视频任务开始前初始化开始录像失败:{record_msg}!"
                self.display_logs(0, f"单个过视频任务开始前初始化开始录像成功:{video_path}", self._log_parse_id)

            # 9、清空消息队列
            self.clear_queue(self._status_queue)
            self.clear_queue(self._status_ps_queue)
            self.clear_queue(self._msg_queue)

            return True, returnDict
        except Exception as e:
            traceback.print_exc()
            return False, f"单个过视频任务开始前初始化操作出现异常:{str(e)}"

    def caseAfter(
            self,
            if_stop_fakeVideo: bool=True,
            advancedParamsList: list = None,
            advancedSshCmdList: list = None,
            advancedAlarmRuleList: list = None
    ) -> [bool, str]:
        """
        单个过视频任务结束后操作
        :params: if_stop_fakeVideo: bool, 是否停止过视频任务
        :return: bool, str
        """
        self.display_logs(0, f"单个过视频任务结束后去初始化...", self._log_parse_id)
        errMsg = ""
        try:
            # 1、停止过视频任务报文
            if if_stop_fakeVideo:
                # self.stop_fake_video_json["ip"] = self._device_info_dict["ip"]
                stopTestFlag, stopTestMsg = self.stopFakeVideo()
                if not stopTestFlag:
                    errMsg += stopTestMsg
                else:
                    self.display_logs(0, "单个过视频任务结束后去初始化下发停止过视频任务报文成功!", self._log_parse_id)

            # 2、ssh命令关闭过视频使能
            enabledFlag, enabledMsg = self.device_fakeVideoServer_enabled("false")
            if not enabledFlag:
                errMsg += enabledMsg
            else:
                self.display_logs(0, "单个过视频任务结束后去初始化通过ssh关闭过视频使能成功", self._log_parse_id)

            # TODO 使能关闭过视频之后获取当前过视频状态，如果未关闭，需要进行关闭
            if self.fakeVideoType == "4.0":
                reqFlag,pvsFlag,reqMsg=self.pvs_judge_capability_or_pvsStatus(channel=self._channel_id,enable=0)
                if not reqFlag:
                    print(reqMsg)
                    self.display_logs(2, reqMsg, self._log_parse_id)
                    # return False,reqMsg
                    # 关闭失败就再关一次
                    self.device_fakeVideoServer_enabled("false")
                print(reqMsg)
                self.display_logs(0, reqMsg, self._log_parse_id)

            # 发送ssh命令
            if self.sshCmdFlag and self.sshCmdStep == 3:
                cmdFlag, cmdMsg = self.send_ssh_cmd(self.sshCmdList)
                if not cmdFlag:
                    self.display_logs(2, cmdMsg, self._log_parse_id)
                    errMsg += cmdMsg
                else:
                    self.display_logs(0, cmdMsg, self._log_parse_id)

            # 3、关闭设备布防
            if self._sdk is not None and self._sdk.alarm_handle != -1:
                # 清空报警
                alarm_list = self._sdk.getAlarmInfoResult()
                # 关闭布防
                self._sdk.closeAlarmChan(self._sdk.alarm_handle)

            # 后置使能关闭
            # 4.Smart关闭使能
            if self.enabledClose == 1:
                if self.VCA == "Smart":
                    # 先关闭
                    configFlag, configMsg = self.Smart_config(
                        channelID=self._channel_id,
                        eventType=self.eventType,
                        enabled=False
                    )
                    if not configFlag:
                        errMsg += configMsg
                    else:
                        self.display_logs(0, "单个过视频任务结束后去初始化通过Smart关闭使能成功", self._log_parse_id)

                    # 再开启
                    configFlag, configMsg = self.Smart_config(
                        channelID=self._channel_id,
                        eventType=self.eventType,
                        enabled=True
                    )
                    if not configFlag:
                        errMsg += configMsg
                    else:
                        self.display_logs(0, "单个过视频任务结束后去初始化通过Smart关闭后再开启使能成功", self._log_parse_id)
                elif self.VCA == "Smart-ATK":
                    # 先关闭
                    configFlag, configMsg = self.Smart_ATK_config(
                        channelID=self._channel_id,
                        eventType=self.eventType,
                        enabled=False
                    )
                    if not configFlag:
                        errMsg += configMsg
                    else:
                        self.display_logs(0, "单个过视频任务结束后去初始化通过Smart-ATK关闭使能成功", self._log_parse_id)

                    # 再开启
                    configFlag, configMsg = self.Smart_config(
                        channelID=self._channel_id,
                        eventType=self.eventType,
                        enabled=True
                    )
                    if not configFlag:
                        errMsg += configMsg
                    else:
                        self.display_logs(0, "单个过视频任务结束后去初始化通过Smart关闭后再开启使能成功",
                                          self._log_parse_id)
                elif self.VCA == "gaugeRead":
                    configFlag, configMsg = self.gaugeRead_config(
                        channelID=self._channel_id,
                        enabled=False
                    )
                    if not configFlag:
                        errMsg += configMsg
                    else:
                        self.display_logs(0, "单个过视频任务结束后去初始化通过关闭智能水尺使能成功", self._log_parse_id)


            # 5.ATK测试的PTZ去初始化
            if self.VCA == "Smart-ATK":
                defaultFlag = True
                if len(self.initPTZ) == 0:
                    self.display_logs(0, "单个过视频任务结束后去获取到初始PTZ位置,不执行回到原位操作...", self._log_parse_id)
                    defaultFlag = False
                
                # 键控PTZ运动
                for moveType in ["LEFT", "RIGHT", "UP", "DOWN"]:
                    moveFlag1, moveMsg1 = self.ptzctrl_channels_ID_continuous(
                        channel = self._channel_id,
                        moveType=moveType,
                        moveSpeed=50,
                        moveTime=1
                    )
                    if not moveFlag1:
                        errMsg += f"单个过视频任务结束后去初始化通过键控PTZ往{moveType}运动失败:{moveMsg1}!"
                        break

                # 回到初始位置
                if defaultFlag:
                    moveFlag2, moveMsg2 = self.movePTZ2AbsoluteStatus(
                        pan = self.initPTZ["pan"],
                        tilt = self.initPTZ["tilt"],
                        zoom = self.initPTZ["zoom"],
                        channelID=self._channel_id,
                        check_status=True
                    )
                    if not moveFlag2:
                        errMsg += f"单个过视频任务结束后去初始化通过键控PTZ运动到初始位置失败:{moveMsg2}!"

            # 6.体育考项目停止训练
            if self.VCA == "PhysicalTraining":
                # if self.PhysicalTraining_detectionMode not in [None, ""]:
                stopTrainFlag, stopTrainMsg = self.physicalTrainingRunCmd_stop(
                    channel_ID=self._channel_id,
                    mode=self.eventType,
                    detectionMode=self.PhysicalTraining_detectionMode,
                    timeout=10)
                if not stopTrainFlag:
                    errMsg += stopTrainMsg

            # 7.高级参数（基于配置顺序和configFlag共同判断）
            # 7.1.isapi高级参数
            if self.advancedDetectionConfigFlag:
                advancedParamsFlag, advancedParamsMsg = self.advanced_config(execStep=3, configList=advancedParamsList)
                printType = 0 if advancedParamsFlag else 2
                self.display_logs(printType, advancedParamsMsg, self._log_parse_id)
                if not advancedParamsFlag:
                    errMsg += advancedParamsMsg
                else:
                    self.display_logs(0, "高级参数配置成功", self._log_parse_id)

            # 7.2.ssh高级参数
            if self.advancedSshCmdFlag:
                advancedSshCmdFlag, advancedSshCmdMsg = self.advanced_ssh(execStep="过视频结束后", configList=advancedSshCmdList)
                printType = 0 if advancedSshCmdFlag else 2
                self.display_logs(printType, advancedSshCmdMsg, self._log_parse_id)
                if not advancedSshCmdFlag:
                    errMsg += advancedSshCmdMsg

            # 6.停止SSH日志
            if self.sshLogFlag:
                sshFlag, sshMsg = self.ssh_log_stop()
                if not sshFlag:
                    self.display_logs(2, f"关闭ssh日志记录线程失败:{sshMsg}", self._log_parse_id)
                self.display_logs(0, f"关闭ssh日志记录线程成功!", self._log_parse_id)
        except Exception as e:
            traceback.print_exc()
            errMsg += f"单个过视频任务结束后去初始化操作出现异常:{str(e)}"
        finally:
            # 4、停止录像
            if self.recordFlag:
                self.stopRecord()

            if errMsg == "":
                return True, "单个过视频任务结束后去初始化操作成功!"
            else:
                return False, errMsg

    def pvs_judge_capability_or_pvsStatus(self,channel=1, enable=1):
        """
        判断设备是否为过视频4.0架构以及是否支持过视频4.0；获取过视频状态
        该接口在获取过视频状态时要配合过视频命令dsp_debug pvs_set_status 0 1 来使用

        Args:
            channel (int): 通道号，默认为主通道，单soc多通道 或者单通道默认为1，多soc 多通道默认主通道
            enable (int): 启用状态，1-获取开启使能状态，0-获取关闭状态，如果未关闭直接关闭

        Returns:
            True/False:表示接口无报错
            True/False:表示过视频是否支持4.0
            Msg:返回的接口信息
        """
        response=None
        try:
            # 构建URL
            url = f'http://{self._device_ip}:80/ISAPI/System/channels/{channel}/calibrationOperate?format=json'

            # 生成唯一boundary
            boundary = str(uuid.uuid4()).replace('-', '')

            # 构建multipart/form-data请求体
            json_str = '''{
                "version": 1,
                "mode": "factory",
                "operate": "import",
                "mainCmdType": "PassVideo",
                "subCmdType": "PassVideoParam",
                "Param": {
                    "port": %d,
                    "enable": %d
                }
            }''' % (41010, enable)

            # json_data1 = '''{
            #         "version": 1,
            #         "mode": "factory",
            #         "operate": "import",
            #         "mainCmdType": "PassVideo",
            #         "subCmdType": "PassVideoParam",
            #         "Param": {
            #             "port": 41010,
            #             "enable":1
            #         }
            #     }'''

            # 构建请求体
            body = f"--{boundary}\r\n"
            body += 'Content-Disposition: form-data; name="json_part"\r\n'
            body += "Content-Type: application/json\r\n\r\n"
            body += f"{json_str}\r\n"
            body += f"--{boundary}--\r\n"

            # 设置请求头
            headers = {
                "Content-Type": f"multipart/form-data; boundary={boundary}",
                "Content-Length": str(len(body))
            }

            # 发送请求
            response = requests.post(
                url,
                data=body,
                headers=headers,
                auth=HTTPDigestAuth(self._device_username, self._device_password),
                timeout=30  # 设置超时时间
            )
            response.raise_for_status()
            print("response test ", response.text)
            # 检查响应状态
            if response.status_code == 200:
                # 返回成功结果 提取json
                flag, reqMsg = self.extract_json_from_string(response.text)
                if not flag:
                    return False, True, reqMsg
                pvs_errcode = reqMsg["param"]["errorCode"]
                # 当进行能力判断时
                if enable == -1 and pvs_errcode == 0:
                    return True, True, "设备判断过视频能力正常，设备采用过视频4.0架构且支持过视频4.0功能"
                if enable == -1 and pvs_errcode != 0:
                    return False, True, "设备判断过视频能力正常，设备采用过视频4.0架构,设备暂未集成过视频4.0功能"
                if pvs_errcode in (0x10000002, 0x10000003):
                    return True, True, f"设备过视频4.0功能支持且{pvs_cap_status[enable]}服务成功"
                if pvs_errcode == 0x10000007:
                    return False, True, f'设备过视频采用4.0架构,设备支持过视频但是过视频未使能'
                if pvs_errcode != 0:
                    return False, True, f'设备过视频采用4.0架构，设备当前过视频的{pvs_cap_status[enable]}状态为：{pvs_cap_code[pvs_errcode]} \r\n {reqMsg["param"]["errorMsg"]}'
                return True, True, f"设备过视频4.0功能支持且{pvs_cap_status[enable]}服务成功"

                # return True,True,f"设备当前过视频的状态为 {pvs_cap_code[pvs_errcode]}"

                # print(response.text)
                # print(type(response.text))
                # flag,reqMsg=extract_json_from_string(response.text)
                # if not flag:
                #     return False,reqMsg
                # print(reqMsg["Param"]["errorMsg"])
                # print(reqMsg["Param"]["errorCode"])
                # return {
                #     "success": True,
                #     "status_code": response.status_code,
                #     "headers": dict(response.headers),
                #     "content": response.text,
                #     "message": "请求成功"
                # }
            else:
                return False, False, f"设备判断过视频能力异常，协议调用失败，不支持过视频4.0，状态码为{response.status_code}"

        except requests.exceptions.RequestException as e:
            # 处理请求异常
            error_msg = f"请求失败: {str(e)}"
            if hasattr(e, 'response') and e.response is not None:
                error_msg += f", 状态码: {e.response.status_code} \r\n{traceback.format_exc()}"
            return False, False, error_msg
            # return {
            #     "success": False,
            #     "error": error_msg,
            #     "status_code": getattr(e.response, 'status_code', None) if hasattr(e, 'response') else None
            # }

        except Exception as e:
            # 处理其他异常
            # traceback.print_exc()
            return False, False, f"发生未知错误: {str(e)},暂不进行过视频测试，先查明设备原因！！{traceback.format_exc()}"
        finally:
            if response:
                response.close()

    def extract_json_from_string(self,text):
        """
        从字符串中提取JSON部分

        Args:
            text (str): 包含JSON的原始字符串

        Returns:
            dict: 解析后的JSON字典，失败返回None
        """
        try:
            # 使用正则表达式匹配JSON部分（从第一个{到最后一个}）
            json_pattern = r'\{[^{}]*\{[^{}]*\}[^{}]*\}'  # 匹配嵌套的JSON
            match = re.search(json_pattern, text, re.DOTALL)

            if match:
                json_str = match.group()
                # 解析JSON字符串
                return True, json.loads(json_str)
            else:
                # 如果嵌套匹配失败，尝试简单匹配
                simple_pattern = r'\{.*\}'
                match = re.search(simple_pattern, text, re.DOTALL)
                if match:
                    json_str = match.group()
                    return True, json.loads(json_str)

            return False, "json提取失败"
        except (json.JSONDecodeError, AttributeError) as e:
            print(f"JSON提取失败: {e}")
            return False, f"JSON提取失败: {e}"

    def testResultSummary(self) -> [bool, str]:
        """
        测试结果汇总
        :return: bool, str
        bool: 是否执行成功
        str: 通知结果
        """
        totalNum = 0
        P_num = 0
        F_num = 0
        NA_num = 0
        msg = ""
        try:
            total = len(self._sample_rule_config_dict.get("SAMPLE_RULE_DICT"))
            testTotal = len(self.test_result_dict.get("testResultList", []))
            P_num = sum(1 for result in self.test_result_dict.get("testResultList", []) if result["result"] == "P")
            F_num = sum(1 for result in self.test_result_dict.get("testResultList", []) if result["result"] == "F")
            NA_num = sum(1 for result in self.test_result_dict.get("testResultList", []) if result["result"] == "NA")
            msgSet = set(result["msg"] for result in self.test_result_dict.get("testResultList", []))
            msg = f"""*****[智能效果自动化测试结果汇总]*****:
您好:
    您创建【{self.projectInfo.get('projectName', '')}】项目的过视频测试任务已完成!
    1. 总投入视频数: {total}
    2. 总测试视频数: {testTotal}
    3. 通过数: {P_num}
    4. 失败数: {F_num}
    5. 未执行数: {total - testTotal}
    6. 消息详情总结: 【{'/'.join(list(msgSet))}】
请确认测试结果!
"""
            return True, msg
        except Exception as e:
            traceback.print_exc()
            msg = f"测试结果汇总异常: {str(e)}"
            return False, msg

    # 结束执行打印
    def endTestPrint(self, printType=1, exceptMsg="", traceMsg="") -> None:
        """
        :结束执行打印
        :param printType: 打印类型
        :param exceptMsg: 异常信息
        :param traceMsg: 调用栈信息
        :return: None
        """
        if self.manual_stop_flag.value:
            printType = 2
            exceptMsg = "手动停止测试进程!"
            self.display_logs(0, "*" * 20, self._log_parse_id)
            self.display_logs(2, exceptMsg, self._log_parse_id)
            self.display_logs(2, "TEST OVER (ManualStop)".center(20, "*"), self._log_parse_id)
        elif self.single_task_terminate_and_start_flag.value:
            printType = 2
            exceptMsg = "单个过视频任务终止并开始下一个过视频任务!"
            self.display_logs(0, "*" * 20, self._log_parse_id)
            self.display_logs(2, exceptMsg, self._log_parse_id)
            self.display_logs(2, "SINGLE TASK OVER (SingleTaskTerminateAndStart)".center(20, "*"), self._log_parse_id)
        elif printType == 0:
            self.display_logs(0, "*" * 20, self._log_parse_id)
            self.display_logs(0, f'样本配置文件中的所有视频的过视频测试结束!', self._log_parse_id)
            self.display_logs(0, "TEST OVER".center(20, "*"), self._log_parse_id)
        else:
            self.display_logs(0, "*" * 20, self._log_parse_id)
            self.display_logs(2, f'过视频测试任务进程出现异常!', self._log_parse_id)
            self.display_logs(2, f'异常信息为: {exceptMsg}', self._log_parse_id)
            self.display_logs(2, '请联系工具开发人员排查!', self._log_parse_id)
            self.display_logs(2, f'样本配置文件中的所有视频的过视频测试结束!', self._log_parse_id)
            self.display_logs(2, "TEST OVER".center(20, "*"), self._log_parse_id)

    def display_logs(self, print_type: int, msg: str, log_ID: int=1) -> None:
        """
        显示日志
        :param print_type: 日志类型
            0:INFO
            1:WARNING
            2:ERROR
        :param msg: 日志信息
        :param log_ID: 日志ID
        :return: None
        """
        try:
            # 判断管道是否已经关闭
            if self.log_pipe.poll():
                print(f"fakeVideoProcess to log pipe is closed!")
                return
            self.log_pipe.send((print_type, msg, log_ID, self.testProgress))
        except Exception as e:
            traceback.print_exc()
            print(f"日志发送失败:{str(e)}")

    def run(self):
        print_type = 0
        except_msg = ""
        trace_msg = ""

        # 1、测试前初始化
        # print(f"fakevideoV40 type is {type(self.fakevideoV40_imageShow_list)}")
        # print(f"主进程创建的列表类型: {type(self.fakevideoV40_imageShow_list)}")
        # print(f"是否有append方法: {hasattr(self.fakevideoV40_imageShow_list, 'extend')}")
        # self.fakevideoV40_imageShow_list.append(
        #     "http://10.41.203.43/10.41.203.43/data/10.184.142.100/ssdfassssssbbbbbbxxxx/jpegPicture/frame_111.jpeg")
        # self.fakevideoV40_imageShow_list.append(
        #     "http://10.41.203.43/10.41.203.43/data/10.184.142.100/ssdfassssssbbbbbbxxxx/jpegPicture/frame_108.jpeg")

        if self.fakeVideoType=="4.0":
            if isinstance(self.fakevideoV40_imageShow_list, tuple):
                # 如果是元组，转换为列表再添加
                temp_list = list(self.fakevideoV40_imageShow_list)
                temp_list.append("http://10.41.203.43/10.41.203.43/data/10.184.142.100/ssdfassssssbbbbbbxxxx/jpegPicture/frame_111.jpeg")
                temp_list.append(
                    "http://10.41.203.43/10.41.203.43/data/10.184.142.100/ssdfassssssbbbbbbxxxx/jpegPicture/frame_108.jpeg")
                self.fakevideoV40_imageShow_list = tuple(temp_list)  # 或者保持为列表
            else:
                # 正常添加
                self.fakevideoV40_imageShow_list.append("http://10.41.203.43/10.41.203.43/data/10.184.142.100/ssdfassssssbbbbbbxxxx/jpegPicture/frame_108.jpeg")
                time.sleep(0.5)
                # self.fakevideoV40_imageShow_list.append(
                #     "http://10.41.203.43/10.41.203.43/data/10.184.142.100/ssdfassssssbbbbbbxxxx/jpegPicture/frame_90.jpeg")
                # time.sleep(0.5)
                # self.fakevideoV40_imageShow_list.append(
                #     "http://10.41.203.43/10.41.203.43/data/10.184.142.100/ssdfassssssbbbbbbxxxx/jpegPicture/frame_9.jpeg")
                # time.sleep(0.5)
                # self.fakevideoV40_imageShow_list.append(
                #     "http://10.41.203.43/10.41.203.43/data/10.184.142.100/ssdfassssssbbbbbbxxxx/jpegPicture/frame_12.jpeg")

        self.testProgress = 0
        beforeFlag, beforeMsg = self.Before()
        if not beforeFlag:
            print_type = 2
            msg = f"整个过视频任务前公共操作执行失败,无法正常下发过视频任务:{beforeMsg}"
            self.display_logs(print_type, msg, self._log_parse_id)
            self.testMsg = msg
            self.endTestPrint(printType=print_type, exceptMsg=beforeMsg)
            return
        else:
            self.display_logs(0, "整个过视频任务前公共操作执行成功", self._log_parse_id)

        try:
            video_index = 0
            total_video_number = len(self._sample_rule_config_dict.get("SAMPLE_RULE_DICT"))
            self.test_result_dict["VCA"] = self.VCA
            self.test_result_dict["testResultList"] = []

            # 获取设备信息
            deviceFlag, deviceMsg = self.get_device_info(paramsList=["model", "platform", "firmwareVersion"])
            if deviceFlag:
                self.test_result_dict["deviceInfo"] = deviceMsg
                self.test_result_dict["deviceInfo"]["deviceIP"] = self._device_ip
            else:
                print(f"获取设备信息失败:{deviceMsg}")

            for indexNumber, configDict in self._sample_rule_config_dict.get("SAMPLE_RULE_DICT").items():
                # todo 清理空轮播列表
                # if self.fakeVideoType=="4.0":
                #     self.fakevideoV40_imageShow_list=[]

                # 判断是否结束整个任务
                if self.stop_flag or self.manual_stop_flag.value:
                    self.display_logs(0, "停止整个过视频任务!", self._log_parse_id)
                    break
                    
                # 终止当前视频任务并进入下一个任务
                if self.single_task_terminate_and_start_flag.value:
                    self.display_logs(0, "终止当前视频任务并进入下一个任务!", self._log_parse_id)
                    continue

                video_index += 1
                sub_result = {
                    "video_url": "",
                    "video_name": "",
                    "data_dir": "",
                    "specification": "",
                    "specificationDesc": "",
                    "videoNumber": "",
                    "videoDesc": "",
                    "rule_name": "",
                    "detectMode": "",
                    "result": "F",
                    "resultDetail": [],
                    "msg": ""
                }
                self.test_result_dict["testResultList"].append(sub_result)

                caseMsg = f'{configDict.get("videoName", "")}:过视频任务执行失败!'
                caseResult = "F"
                self.test_result_dict["testResultList"][video_index - 1]["video_url"] = configDict.get("videoUrl", "")
                self.test_result_dict["testResultList"][video_index - 1]["video_name"] = configDict.get("videoName", "")
                self.test_result_dict["testResultList"][video_index - 1]["specification"] = configDict.get("specification", "")
                self.test_result_dict["testResultList"][video_index - 1]["specificationDesc"] = configDict.get("specificationDesc", "")
                self.test_result_dict["testResultList"][video_index - 1]["videoNumber"] = configDict.get("videoNumber", "")
                self.test_result_dict["testResultList"][video_index - 1]["videoDesc"] = configDict.get("videoDesc", "")
                self.test_result_dict["testResultList"][video_index - 1]["configPayloadPath"] = configDict.get("configPath", "")
                self.test_result_dict["testResultList"][video_index - 1]["result"] = caseResult
                # self.test_result_dict["testResultList"][video_index-1]["resultDetail"] = AutoVivification()
                self.test_result_dict["testResultList"][video_index - 1]["msg"] = caseMsg

                data_dir = os.path.join(self.raw_data_path, f'{video_index}_{configDict.get("videoName", "")}')
                os.makedirs(data_dir, exist_ok=True)
                self.test_result_dict["testResultList"][video_index - 1]["data_dir"] = data_dir
                start_fake_video_flag = False
                # 创建任务id
                self.exe_id = str(uuid.uuid4())

                # 数据库插入记录组装
                insertDATA = {
                    "test_exe_id": self.test_exe_id,
                    "exe_id": self.exe_id,
                    "Creator": self.login_user,
                    "testType": "fvAutoTest",
                    "deviceInfo": {},
                    "projectInfo": self.projectInfo,
                    "testVcaMode": self.VCA,
                    "testCreateTime": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "testConfig":{
                        "fakeVideoVersion": self.fakeVideoType,
                        "testConfigInfo": self.test_config_info,
                        "commonConfig": {
                            "channelID": self._channel_id,
                            "streamID": self._stream_id,
                            "timeout": self.fakeVideotTimeout,
                            **self.test_config_info
                        },
                        "advancedConfig": {
                            "advancedDetectionConfigFlag": self.advancedDetectionConfigFlag,
                            "advanceDetectionConfigList": self.advanceDetectionConfigList,
                            "advancedSshCmdFlag": self.advancedSshCmdFlag,
                            "advancedSshCmdList": self.advancedSshCmdList,
                            "advancedAlarmParseFlag": self.advancedAlarmParseFlag,
                            "advancedAlarmParseList": self.advancedAlarmParseList,                            
                        }
                    }
                }
                if deviceFlag:
                    insertDATA["deviceInfo"] = deviceMsg
                insertDATA["deviceInfo"]["deviceIP"] = self._device_ip
                insertDATA["deviceInfo"]["username"] = self._device_username
                insertDATA["deviceInfo"]["password"] = self._device_password
                try:

                    self.display_logs(0,
                                      f"开始执行第{video_index}/{total_video_number}个过视频任务【{self.exe_id}】...",
                                      self._log_parse_id)

                    # 终止当前视频任务并进入下一个任务
                    if self.single_task_terminate_and_start_flag.value:
                        msg = "终止当前视频任务并进入下一个任务!"
                        self.test_result_dict["testResultList"][video_index - 1]["result"] = "F"
                        self.test_result_dict["testResultList"][video_index - 1]["msg"] = msg
                        self.display_logs(2, msg, self._log_parse_id)
                        continue

                    # 单条视频过视频任务下发前初始化
                    caseBeforeFlag, caseBeforeMsg = self.caseBefore(
                        configDict.get("videoUrl", ""),
                        f'{video_index}_{configDict.get("videoName", "")}',
                        configDict.get("configPath", ""),
                        advancedParamsList=configDict.get("advancedDetectionConfig", []),
                        advancedSshCmdList=self.advancedSshCmdList,
                        advancedAlarmRuleList=self.advancedAlarmParseList
                    )
                    if not caseBeforeFlag:
                        self.test_result_dict["testResultList"][video_index-1]["result"] = "F"
                        self.test_result_dict["testResultList"][video_index-1]["msg"] = caseBeforeMsg
                        except_msg = caseBeforeMsg
                        self.display_logs(2, caseBeforeMsg, self._log_parse_id)
                        continue
                    self.display_logs(0, "单条视频过视频任务下发前初始化成功!", self._log_parse_id)
                    self.test_result_dict["testResultList"][video_index - 1]['sshLog'] = caseBeforeMsg.get('sshLog', '')

                    if self.single_task_terminate_and_start_flag.value:
                        msg = "终止当前视频任务并进入下一个任务!"
                        self.test_result_dict["testResultList"][video_index - 1]["result"] = "F"
                        self.test_result_dict["testResultList"][video_index - 1]["msg"] = msg
                        self.display_logs(2, msg, self._log_parse_id)
                        continue

                    # 单条视频过视频任务下发
                    startTestFlag, startTestMsg = self.startFakeVideo(
                        video_url=configDict.get("videoUrl", ""),
                        rule_config_file_path=configDict.get("configPath", ""),
                        advancedParamsList=configDict.get("advancedDetectionConfig", []),
                        advancedSshCmdList=self.advancedSshCmdList,
                        advancedAlarmRuleList=self.advancedAlarmParseList
                    )
                    if not startTestFlag:
                        self.test_result_dict["testResultList"][video_index-1]["result"] = "F"
                        self.test_result_dict["testResultList"][video_index-1]["msg"] = startTestMsg
                        except_msg = startTestMsg
                        if self.manual_stop_flag.value :
                            self.display_logs(1, startTestMsg, self._log_parse_id)
                        else:
                            self.display_logs(2, startTestMsg, self._log_parse_id)
                        continue
                    else:
                        self.display_logs(0, startTestMsg, self._log_parse_id)
                        self.display_logs(0, f"正在过视频中...", self._log_parse_id)
                    start_fake_video_flag = True

                    # todo判断过视频是否有过进去没有

                    # 切换分辨率，保证设备不黑屏
                    changeResFlag, changeResMsg = self.change_video_resolution(
                        channel_id=self._channel_id,
                        stream_id=1
                    )

                    if self.single_task_terminate_and_start_flag.value:
                        msg = "终止当前视频任务并进入下一个任务!"
                        self.test_result_dict["testResultList"][video_index - 1]["result"] = "F"
                        self.test_result_dict["testResultList"][video_index - 1]["msg"] = msg
                        self.display_logs(2, msg, self._log_parse_id)
                        continue

                    trainFlag, trainMsg = self.get_alarm(
                        channel_ID=self._channel_id,
                        videoName=f'{video_index}_{configDict.get("videoName", "")}',
                        timeout=self.fakeVideotTimeout
                    )
                    if not trainFlag:
                        self.test_result_dict["testResultList"][video_index-1]["result"] = "F"
                        self.test_result_dict["testResultList"][video_index-1]["msg"] = trainMsg
                        self.test_result_dict["testResultList"][video_index-1]["resultDetail"] = []
                        except_msg = trainMsg
                        self.display_logs(2, trainMsg, self._log_parse_id)
                        continue
                    else:
                        msg = f"已接收到报警数据!" if self.alarmParseFlag == 1 else f'{configDict.get("videoName", "")}过视频结束!'
                        self.display_logs(0, msg, self._log_parse_id)
                        self.test_result_dict["testResultList"][video_index-1]["resultDetail"] = trainMsg
                except Exception as e:
                    print_type = 2
                    except_msg = str(e)
                    trace_msg = str(traceback.format_exc())
                    self.display_logs(print_type, f"{except_msg}:{trace_msg}", self._log_parse_id)
                finally:
                    if self.test_result_dict.get("aiopInfo") is None:
                        self.test_result_dict["aiopInfo"] = self.aiopInfo
                    startFlag = self.test_result_dict["testResultList"][video_index-1]["resultDetail"]
                    if self.test_result_dict["testResultList"][video_index-1]["msg"] != "":
                        if self.single_task_terminate_and_start_flag.value:
                            self.test_result_dict["testResultList"][video_index - 1]["result"] = "F"
                            self.test_result_dict["testResultList"][video_index - 1]["msg"] = "手动终止当前视频测试!"
                        elif self.alarmParseFlag in [1] and len(startFlag) > 0:
                            self.test_result_dict["testResultList"][video_index - 1]["result"] = "P"
                            self.test_result_dict["testResultList"][video_index - 1]["msg"] = "过视频测试成功,获取到报警数据!"
                        elif self.alarmParseFlag == 0:
                            self.test_result_dict["testResultList"][video_index - 1]["result"] = "P"
                            self.test_result_dict["testResultList"][video_index - 1]["msg"] = "过视频测试成功(工具未布防获取报警信息)!"

                    caseResult = self.test_result_dict["testResultList"][video_index-1].get("result")
                    caseMsg = self.test_result_dict["testResultList"][video_index-1].get("msg")
                    caseResultDict = self.test_result_dict["testResultList"][video_index-1].get("resultDetail")

                    insertDATA["testResult"] = self.test_result_dict["testResultList"][video_index-1]
                    insertDATA["testEndTime"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    insertFlag, insertMsg = insert_or_update_data_to_databse(
                        toolName="FVTT",
                        inserData=insertDATA
                    )
                    if not insertFlag:
                        self.display_logs(1, insertMsg, self._log_parse_id)
                    else:
                        self.display_logs(0, insertMsg, self._log_parse_id)
                    
                    if video_index == total_video_number and not self.stop_flag and not self.manual_stop_flag.value:
                        self.testMsg = "任务测试完成!"

                    caseAfterFlag, caseAfterMsg = self.caseAfter(
                        start_fake_video_flag,
                        advancedParamsList=configDict.get("advancedDetectionConfig", []),
                        advancedSshCmdList=self.advancedSshCmdList,
                        advancedAlarmRuleList=self.advancedAlarmParseList
                    )
                    if not caseAfterFlag:
                        self.display_logs(2, caseAfterMsg, self._log_parse_id)

                    # 测试结果打印
                    self.testProgress = min(100, int(video_index/total_video_number*100))
                    msg = f"""
                            测试视频url:{configDict.get("videoUrl", "")}\n
                            测试状态结果:{caseResult}\n
                            测试信息描述:{caseMsg}\n
                            """
                    self.display_logs(0, msg, self._log_parse_id)
                    self.display_logs(0,
                                      f"第{video_index}/{total_video_number}个过视频任务执行结束【{self.exe_id}】",
                                      self._log_parse_id)

                    # 单次视频任务终止并执行下一个视频任务测试
                    if self.single_task_terminate_and_start_flag.value:
                        printType = 2
                        self.endTestPrint(printType=printType, exceptMsg="", traceMsg="")
                        self.single_task_terminate_and_start_flag.value = False
                        self.display_logs(0, "已终止当前视频任务并进入下一个视频任务测试!", self._log_parse_id)
                        continue
        except Exception as e:
            traceback.print_exc()
            self.stop_flag = True
            print_type = 2
            except_msg = str(e)
            trace_msg = str(traceback.format_exc())
            self.display_logs(print_type, f"{except_msg}:{trace_msg}", self._log_parse_id)
        finally:
            self.testProgress = 100
            self.After(print_type, except_msg, trace_msg)
            
            
