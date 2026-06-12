# -*- coding: utf-8 -*-
"""
@Auth ： Fanghe.Lin
@File ：apsTestProcess.py
@IDE ：PyCharm
@Time ： 2026/3/17 20:21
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
from urllib.parse import unquote, urlparse
from qdTools import LIB_ISAPI, LIB_HIKSDK
from qdTools.utils.zhimakaimen_ssh import MySShConnect
from qdTools.LogHelp import Logger
from CONFIG.fakeVideoConfig import *
from LIBS.toolComFun import get_local_ip, insert_or_update_data_to_databse
from LIBS.comClass import AutoVivification
from LIBS.toolComFun import get_current_time, create_file_path
# from SRC.alarmListenServer import AlarmListenServer
from LIBS.comClass import HTTPDigestAuth
from CONFIG import BASE_PATH, OUTPUT_BASE_PATH
from SRC.deviceBase import SshClientForLog

# 实际点位测试进程
class ApsTestProcess(multiprocessing.Process):

    def __init__(
            self,
            VCA: str,
            test_config_info: dict,
            data_path: str,
            log_parse_id: int,
            log_raw_id: int,
            projectInfo: str,
            manual_stop_flag: object,
            log_pipe: object,
            device_info_dict: dict = None,
            tool_log_path: str = "",
            *args,
            **kwargs
    ):
        super().__init__()
        # 智能名称
        self.VCA = VCA
        # 智能过视频测试类型
        self.test_config_info = test_config_info
        # 数据存储路径
        self.data_path = data_path
        # 测试场景名称
        self.scene = os.path.basename(self.data_path)
        # 解析日志-id
        self._log_parse_id = log_parse_id
        # 原始日志-id
        self._log_raw_id = log_raw_id
        # 项目信息
        self.projectInfo = projectInfo
        # 测试停止标志位
        self.stop_flag = False
        # 任务id
        self.exe_id = str(uuid.uuid4())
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
        self._channel_list = self._device_info_dict.get("channelList")
        # 日志管道
        self.log_pipe = log_pipe
        # 过视频通道数量，默认1
        self._channelNum = 1
        # 工具日志路径
        self.tool_log_path = tool_log_path
        # 设备录像句柄
        self._record_handle = -1

        # 测试类型标志位
        # 是否需要记录ssh日志
        self.sshLogFlag = 0
        # 是否需要发送ssh命令（默认前置）
        self.sshCmdFlag = 0
        # ssh命令信息
        self.sshCmdInfo = {}
        # 是否需要开启使能 过视频V3
        self.posEnabled_V3 = 0
        # 是否需要开启使能 过视频V4
        self.posEnabled_V4 = 0
        # 是否录像
        self.recordFlag = 0
        # 是否需要解析报警
        self.alarmParseFlag = 0
        # 是否需要布防
        self.alarmActivate = 0
        # 布防高级参数
        self.alarmActivateAd = {}

        # 总测试结果
        self.testMsg = "正在测试中...."
        # 测试进度
        self.testProgress = 0
        
        # sdk
        self._sdk = None
        # isapi
        self._isapi = None
        # ssh
        self._ssh = None
        self._ssh_client = None
        self._zhimakaimen = None

        # 手动停止标志位
        self.manual_stop_flag = manual_stop_flag

    def _device_init(self, objList=["isapi"], **kwargs) -> [bool, str]:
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

    def ssh_client_retry(self, retryTimes: int = 20) -> [bool, str]:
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

    def send_ssh_cmd(self, configList: list, tryNums: int = 10) -> [bool, str]:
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
                            return False, "设备重新创建SSH连接失败，无法发送ssh命令!"
                        else:
                            self._zhimakaimen = zhimakaimen
                            self._ssh = ssh
                            self._ssh_client = client
                        continue

                    if keyWord is not None:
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
                if keyWord is not None and not checkFlag:
                    errList.append(f"在{cmd}命令返回打印中没有看到相关打印信息{keyWord}")
            if len(errList) > 0:
                return False, f"【{self.VCA}】ssh命令发送出现异常:{errList}!"
            return True, f"设备ssh命令发送执行成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"【{self.VCA}】ssh命令发送出现异常:{e}!"

    def ssh_log_start(self, filePath: str = "") -> [bool, str]:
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

    def set_pos_enabled(self, enabled: bool, version='v3') -> [bool, str]:
        """
        设置设备pos使能
        """
        # TODO 完善接口
        return True, f"设备当前尚不支持pos使能配置"
        try:
            if version == 'v3':
                return True, f"设备pos使能({version})设置成功!"
            elif version == 'v4':
                return True, f"设备pos使能({version})设置成功!"
            else:
                return False, "设备pos使能设置异常:不支持的版本号!"
        except Exception as e:
            traceback.print_exc()
            return False, f"设置设备pos({version})使能异常:{e}!"

    def startRecord(
            self,
            video_path: str,
            channel_id: int = 1,
            stream_id: int = 1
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

    # 测试初始化日志
    def init_dev_log(self, log_path: str = None) -> [bool, str]:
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
            self.display_logs(1, exceptMsg, self._log_parse_id)
            self.display_logs(1, "TEST OVER (ManualStop)".center(20, "*"), self._log_parse_id)
        elif printType == 0:
            self.display_logs(0, "*" * 20, self._log_parse_id)
            self.display_logs(0, f'测试结束!', self._log_parse_id)
            self.display_logs(0, "TEST OVER".center(20, "*"), self._log_parse_id)
        else:
            self.display_logs(0, "*" * 20, self._log_parse_id)
            self.display_logs(2, f'测试任务进程出现异常!', self._log_parse_id)
            self.display_logs(2, f'异常信息为: {exceptMsg}', self._log_parse_id)
            self.display_logs(2, '请联系工具开发人员排查!', self._log_parse_id)
            self.display_logs(2, f'样本配置文件中的所有视频的过视频测试结束!', self._log_parse_id)
            self.display_logs(2, "TEST OVER".center(20, "*"), self._log_parse_id)

    def display_logs(self, print_type: int, msg: str, log_ID: int = 1) -> None:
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
                print(f"ApsProcess to log pipe is closed!")
                return
            self.log_pipe.send((print_type, msg, log_ID, self.testProgress))
        except Exception as e:
            traceback.print_exc()
            print(f"日志发送失败:{str(e)}")

    def Before(self):
        try:
            self.sshLogFlag = self.test_config_info["sshLogFlag"]
            self.sshCmdFlag = self.test_config_info["sshCmdFlag"]
            self.sshCmdInfo = self.test_config_info["sshCmdInfo"]
            self.posEnabled_V3 = self.test_config_info["posEnabled_V3"]
            self.posEnabled_V4 = self.test_config_info["posEnabled_V4"]
            self.recordFlag = self.test_config_info["recordFlag"]
            self.alarmParseFlag = self.test_config_info["alarmParseFlag"]
            self.alarmActivate = self.test_config_info["alarmActivate"]
            self.alarmActivateAd = self.test_config_info["alarmActivateAd"]

            # 日志重定向
            log_init_flag, log_init_msg = self.init_dev_log(self.tool_log_path)
            if not log_init_flag:
                msg = f"测试进程日志重定向失败，测试进程日志可能记录失败!"
                self.display_logs(2, msg, self._log_parse_id)
            else:
                msg = f"测试进程日志重定向成功，测试进程日志将记录在:{self.tool_log_path}!"
                self.display_logs(0, msg, self._log_parse_id)

            self.display_logs(0, f"整个测试任务开始前初始化...", self._log_parse_id)
            init_flag, init_msg = self._device_init(["isapi", "ssh", "sdk"], **{"sdkConfig": {
                "alarmPicPath": self.data_path}
            })
            if not init_flag:
                return False, init_msg

            # 日志记录
            ssh_log_path = create_file_path(
                self.data_path,
                "txt",
                *("ssh_log",)
            )
            sshFlag, sshMsg = self.ssh_log_start(ssh_log_path)
            if not sshFlag:
                self.display_logs(2, sshMsg, self._log_parse_id)
            self.display_logs(0, sshMsg, self._log_parse_id)

            # 发送ssh命令
            if self.sshCmdFlag:
                sshCmdFlag, sshCmdMsg = self.send_ssh_cmd(self.sshCmdInfo)
                if not sshCmdFlag:
                    self.display_logs(2, sshCmdMsg, self._log_parse_id)
                    return False, sshCmdMsg
                self.display_logs(0, sshCmdMsg, self._log_parse_id)

            # 开启pos使能
            version = 'v3' if self.posEnabled_V3 else 'v4'
            posEnabledFlag, posEnabledMsg = self.set_pos_enabled(True, version)
            if not posEnabledFlag:
                self.display_logs(2, posEnabledMsg, self._log_parse_id)
                return False, posEnabledMsg
            self.display_logs(0, posEnabledMsg, self._log_parse_id)

            # 布防
            if self.alarmParseFlag == 1 and len(self.alarmActivateAd) == 0:
                setUp_alarm_flag = self._sdk.setupAlarmChan(
                    level=0,
                    alarm_info_type="new_alarm_type",
                    deploy_type="realtime",
                    upload_way="variable_length"
                )
                if setUp_alarm_flag == -1:
                    return False, f"开启设备布防失败!"
                self.display_logs(0, "开启设备布防成功", self._log_parse_id)

            # 录像
            if self.recordFlag == 1:
                video_path = create_file_path(
                    self.data_path,
                    "mp4",
                    *(f"channel{self._channel_id}_streamId{self._stream_id}", self.VCA)
                )
                record_flag, record_msg = self.startRecord(
                    video_path,
                    self._channel_id,
                    self._stream_id
                )
                if not record_flag:
                    return False, f"开始录像失败:{record_msg}!"
                self.display_logs(0, f"开始录像成功:{video_path}", self._log_parse_id)

            return True, f"一键配置成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"一键配置操作出现异常:{str(e)}"

    def After(self, printType, exceptMsg, traceMsg):
        try:
            self.display_logs(0, f"测试任务结束后去初始化...", self._log_parse_id)

            # 1.关闭设备布防
            if self._sdk is not None and self._sdk.alarm_handle != -1:
                # 清空报警
                alarm_list = self._sdk.getAlarmInfoResult()
                self._sdk.closeAlarmChan(self._sdk.alarm_handle)

            # 2.停止录像
            if self.recordFlag:
                self.stopRecord()

            # 3.释放sdk、isapi等资源
            if self._sdk is not None:
                self._sdk.logout()
                self._sdk = None
            self._isapi = None

            # 4.关闭ssh日志记录线程
            sshFlag, sshMsg = self.ssh_log_stop()
            if not sshFlag:
                self.display_logs(2, f"关闭ssh日志记录线程失败:{sshMsg}", self._log_parse_id)
            self.display_logs(0, f"关闭ssh日志记录线程成功!", self._log_parse_id)

            # 5.发送测试结束信号
            self.endTestPrint(printType=printType, exceptMsg=exceptMsg, traceMsg=traceMsg)
        except Exception as e:
            traceback.print_exc()
            msg = f"整个测试任务结束后去初始化出现异常:{str(e)}"
            print(msg)
            self.endTestPrint(printType=2, exceptMsg=msg, traceMsg=traceMsg)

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
                if str(alarm.get("Info", {}).get("Channel", "")) == str(channelID) and \
                        (alarm.get("Info", {}).get("RuleType", "") == self.VCA or \
                         alarm.get("Info", {}).get("eventType", "") == self.VCA
                        ):
                    os.makedirs(os.path.join(self.data_path, pathPrefix), exist_ok=True)

                    # 输出报警
                    self.display_logs(0, alarm, self._log_raw_id)
                    self.display_logs(0, f'{"*" * 20}\n', self._log_raw_id)

                    # 移动人脸图片
                    facePicPath = alarm.get("Info", {}).get("FacePicPath", "")
                    if facePicPath != "":
                        if picIndexDict[os.path.basename(facePicPath)] > 0:
                            continue
                        dstPath = os.path.join(
                            os.path.join(self.data_path, pathPrefix),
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
                            os.path.join(self.data_path, pathPrefix),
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
                    file_path = create_file_path(
                        os.path.join(self.data_path, pathPrefix),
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
                if str(alarm.get("Info", {}).get("channelID", "")) == str(channelID) and \
                        (alarm.get("Info", {}).get("RuleType", "") == self.VCA or \
                         alarm.get("Info", {}).get("eventType", "") == self.VCA
                        ):
                    os.makedirs(os.path.join(self.data_path, pathPrefix), exist_ok=True)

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
                                os.path.join(self.data_path, pathPrefix),
                                os.path.basename(image)
                            )
                            exist_flag = os.path.exists(image)
                            # 增加重试方式alarm生成时图片还没推上来
                            for i in range(10):
                                if exist_flag:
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
                    jsonPath = alarm.get('JsonPath', '')
                    if jsonPath == "":
                        self.display_logs(2, f"未获取到json文件路径:{jsonPath}", self._log_raw_id)
                    else:
                        if picIndexDict[os.path.basename(jsonPath)] > 0:
                            continue
                        dstJsonPath = os.path.join(
                            os.path.join(self.data_path, pathPrefix),
                            os.path.basename(jsonPath)
                        )
                        exist_flag = os.path.exists(jsonPath)
                        # 增加重试方式alarm生成时还没推上来
                        for i in range(10):
                            if exist_flag:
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
                if str(alarm.get("Info", {}).get("Channel", "")) == str(channelID) and \
                        alarm.get("Info", {}).get("TaskID", "").decode("utf-8") == taskID:
                    os.makedirs(os.path.join(self.data_path, pathPrefix), exist_ok=True)

                    # 输出报警
                    self.display_logs(0, alarm, self._log_raw_id)
                    self.display_logs(0, f'{"*" * 20}\n', self._log_raw_id)

                    # 移动图片
                    PicPath = alarm.get("Info", {}).get("ImagePath", "")
                    if PicPath != "":
                        if picIndexDict[os.path.basename(PicPath)] > 0:
                            continue
                        dstPath = os.path.join(
                            os.path.join(self.data_path, pathPrefix),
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
                    file_path = create_file_path(
                        os.path.join(self.data_path, pathPrefix),
                        'json',
                        *(f"channel{channelID}", self.VCA, pathPrefix, alarmStartIndex)
                    )

                    os.makedirs(os.path.dirname(file_path), exist_ok=True)
                    cleaned_info = self.clean_data(alarm["Info"].get("AIOPData", {}))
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
                    os.makedirs(os.path.join(self.data_path, pathPrefix), exist_ok=True)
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
                            os.path.join(self.data_path, pathPrefix),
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
                    file_path = create_file_path(
                        os.path.join(self.data_path, pathPrefix),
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
            - vca: 智能类型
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
        global_alarm_start_index = 0
        try:
            # 1、等待报警
            if self.alarmParseFlag == 1:
                self.display_logs(0, f"等待报警...", self._log_parse_id)
            else:
                return True, f"【{self.VCA}】无需解析报警.."
            t1 = time.time()
            t2 = time.time()
            continue_not_alarm = 0

            while float(time.time() - t1) < timeout and \
                    not self.stop_flag and not self.manual_stop_flag.value:
                t2 = time.time()
                time.sleep(2)

                alarm_list = self._sdk.getAlarmInfoResult()[global_alarm_start_index:]
                if len(alarm_list) > 0:
                    print(f"获取到报警信息长度:{len(alarm_list)}")
                    global_alarm_start_index += len(alarm_list)
                else:
                    continue

                # 展示原始报警
                display_alarm = f'{"*" * 15}\n'.join([str(alarm) for alarm in alarm_list])

                if self.VCA == "faceCapture":
                    getAlarmFlag, getAlarmInfo = self.faceCapture_alarm_parse(
                        channel_ID,
                        alarm_list,
                        self.scene,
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
                        self.scene,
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
                        self.scene,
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
                        self.scene,
                        alarm_index,
                        tempDict
                    )
                    alarm_index += len(getAlarmInfo)
                    if getAlarmFlag:
                        resultList += getAlarmInfo
                else:
                    for alarm in alarm_list:
                        if str(alarm.get("Info", {}).get("Channel", "")) == str(channel_ID) and \
                                (alarm.get("Info", {}).get("RuleType", "") == self.VCA or \
                                 alarm.get("Info", {}).get("eventType", "") == self.VCA
                                ):
                            os.makedirs(self.data_path, exist_ok=True)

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
                                    self.data_path,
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
                            file_path = create_file_path(
                                self.data_path,
                                'json',
                                *(f"channel{channel_ID}", self.VCA, self.scene, alarm_index)
                            )

                            os.makedirs(os.path.dirname(file_path), exist_ok=True)
                            with open(file_path, 'w', encoding="utf-8") as f:
                                json.dump(alarm, f, indent=4, ensure_ascii=False)

                            resultList.append(alarm.get("Info", {}))

                            # TODO
                            tempDict[os.path.basename(picPath)] += 1

            if self.alarmParseFlag == 1:
                # 有的报警推送较慢，增加等待时间，保证所有报警都解析完毕
                time.sleep(5)
                alarm_list = self._sdk.getAlarmInfoResult()[global_alarm_start_index:]
                # 展示原始报警
                display_alarm = f'{"*" * 15}\n'.join([str(alarm) for alarm in alarm_list])
                print(0, display_alarm, self._log_raw_id)
                print(0, f'{"*" * 15}\n', self._log_raw_id)

                if self.VCA == "faceCapture":
                    getAlarmFlag, getAlarmInfo = self.faceCapture_alarm_parse(
                        channel_ID,
                        alarm_list,
                        self.scene,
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
                        self.scene,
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
                        self.scene,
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
                        self.scene,
                        alarm_index,
                        tempDict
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
                            os.makedirs(self.data_path, exist_ok=True)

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
                                    self.data_path,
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

                            file_path = create_file_path(
                                self.data_path,
                                'json',
                                *(f"channel{channel_ID}", self.VCA, self.scene, alarm_index)
                            )

                            os.makedirs(os.path.dirname(file_path), exist_ok=True)
                            with open(file_path, 'w', encoding="utf-8") as f:
                                json.dump(alarm, f, indent=4, ensure_ascii=False)

                            resultList.append(alarm.get("Info", {}))
                            # TODO
                            tempDict[os.path.basename(picPath)] += 1

            if self.alarmParseFlag == 1 and len(resultList) == 0:
                msg = f"未接收到报警数据，超时时间{timeout}秒"
                return True, msg
            else:
                return True, resultList
        except Exception as e:
            traceback.print_exc()
            msg = f"接收报警的过程出现异常:{e}!"
            return False, msg

    def stop(self):
        """
        终止整个测试进程
        :return:
        """
        self.manual_stop_flag.value = True

    def run(self):
        print_type = 0
        except_msg = ""
        trace_msg = ""
        timeout = 5
        try:
            # 创建路径
            os.makedirs(self.data_path, exist_ok=True)

            # 测试前置操作
            beforeFlag, beforeMsg = self.Before()
            if not beforeFlag:
                self.stop_flag = True
                print_type = 2
                msg = f"整个过视频任务前公共操作执行失败,无法正常下发过视频任务:{beforeMsg}"
                self.display_logs(print_type, msg, self._log_parse_id)
                self.testMsg = msg
                self.endTestPrint(printType=print_type, exceptMsg=beforeMsg)
                return
            else:
                self.display_logs(0, "整个过视频任务前公共操作执行成功", self._log_parse_id)

            while not self.manual_stop_flag.value and not self.stop_flag:
                print(f"manual_stop_flag:{self.manual_stop_flag.value}, stop_flag:{self.stop_flag}")
                trainFlag, trainMsg = self.get_alarm(
                    channel_ID=self._channel_id,
                    videoName=self.scene,
                    timeout=timeout
                )
                if not trainFlag:
                    self.display_logs(2, trainMsg, self._log_parse_id)
                else:
                    self.display_logs(0, trainMsg, self._log_parse_id)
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
