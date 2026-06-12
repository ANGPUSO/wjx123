# -*- coding: utf-8 -*-
"""
@Auth ： Fanghe.Lin
@File ：deviceBase.py
@IDE ：PyCharm
@Time ： 2024/10/31 10:26
@Institution: Hikvision, China
"""
import queue
import re
import time
from PyQt6.QtCore import QThread, pyqtSignal
from qdTools import LIB_HIKSDK, LIB_ISAPI, LIB_COM_FUNC
import traceback
import json
from LIBS.HikSdkStruct import *
import os
from ctypes import cdll
from qdTools.utils.zhimakaimen_ssh import MySShConnect
import logging
from logging.handlers import RotatingFileHandler
import requests
from requests.auth import HTTPDigestAuth
import uuid
import datetime
from LIBS.toolComFun import get_current_time, create_file_path
# 工作路径
from CONFIG import BASE_PATH
import threading

pvs_cap_code={
    0x10000000:"过视频4.0功能支持",
    0x10000001:"过视频4.0功能不支持",
    0x10000002: "过视频4.0功能已开启",
    0x10000003: "过视频4.0功能已关闭",
    0x10000004: "过视频4.0功能运行中，关闭失败",
    0x10000005: "过视频4.0服务端口开启失败",
    0x10000006: "过视频4.0服务端口关闭失败",
    0x10000007: "过视频4.0功能未使能"
}

pvs_cap_status={
    1:"开启",
    0:"关闭",
    -1:"能力"
}

# TODO 判断当前工具是否已经判断了过视频是3.0还是4.0的标志
isJudgePvs_flag=False

class DeviceBase(QThread):
    show_log = pyqtSignal(int, str, int)                        # 0:INFO,1:WARNING,2:ERROR；日志信息；log ID号
    device_info_signal = pyqtSignal(int, bool, str, dict)       # 【0:登录 1:退出, 2:智能能力获取, 3:当前智能获取, 4:智能资源切换，5: 算法能力获取，6：算法切换，7：测试完成】；【True:成功 False:失败】；【执行信息】；【设备信息】

    def __init__(self,
                 device_ip: str,
                 device_username: str,
                 device_password: str,
                 cmd_queue: object,
                 device_sdk_port: int = 8000,
                 device_isapi_port: int = 80,
                 parent=None):
        super(DeviceBase, self).__init__(parent)
        self._running = False
        self._device_ip = device_ip
        self._device_sdk_port = device_sdk_port
        self._device_isapi_port = device_isapi_port
        self._device_username = device_username
        self._device_password = device_password
        self._device_serial = ""
        self._device_channel = None
        self._login_handle = -1
        self._record_handle = -1

        self.sdk = None
        self.isapi = None
        self.zhimakaimen = None
        self.ssh = None
        self.ssh_client = None
        self.com_func = None

        self._VCAResource = []
        self._algorithm = []

        self.ssh_log_path = ""
        self.device_ssh_thread = None

        self._log_parse_id = 1
        self._log_raw_id = 2
        self.cmd_queue = cmd_queue
        self.is_stop = False
        self.get_alarm_flag = False
        # self.isJudgePvs_flag=False


    def _device_init(self, *args, **kwargs) -> [bool, str]:
        """
        设备初始化（sdk/isapi）
        :return: None
        """
        init_flag = False
        errMsg = "【初始化】"
        try:
            self.sdk = LIB_HIKSDK.LIB_HIKSDK(ip=self._device_ip,
                                             username=self._device_username,
                                             password=self._device_password,
                                             port=self._device_sdk_port,
                                             ssh_enable_try=True,
                                             **kwargs.get("sdkConfig", {})
                                             )
            if not self.sdk.isInitOK:
                self.sdk = None
                errMsg += "SDK初始化失败"
                return

            # sdk登录句柄更新
            self._login_handle = self.sdk.gUserId

            self.isapi = LIB_ISAPI.LIB_ISAPI(ip=self._device_ip,
                                             username=self._device_username,
                                             password=self._device_password,
                                             port=self._device_isapi_port
                                             )
            if not self.isapi.IsLogin:
                self.isapi = None
                errMsg += "ISAPI初始化失败"
                return

            self.com_func = LIB_COM_FUNC.LIB_COM_FUNC(ip=self._device_ip,
                                                      username=self._device_username,
                                                      password=self._device_password
                                                      )

            zhimakaimen = MySShConnect(self._device_ip, self._device_username, self._device_password)

            # 获取芝麻开门客户端
            flag, (ssh, client) = zhimakaimen.zhimakaimeng_debug()
            if not flag:
                if ssh is not None and not isinstance(ssh, str):
                    ssh.close()
                    client.close()
                ssh = None
                client = None
                self.zhimakaimen = None
                errMsg += "设备SSH连接失败，无法判断是否无预览!"
                return
            self.zhimakaimen = zhimakaimen
            self.ssh = ssh
            self.ssh_client = client
            init_flag = True
        except Exception as e:
            traceback.print_exc()
            errMsg += f"设备初始化异常:{e}!"
        finally:
            if init_flag:
                return init_flag, f"【初始化】设备初始化成功!"
            else:
                return init_flag, errMsg

    def device_login(self, *args, **kwargs) -> None:
        """
        设备登录
        :return: None
        """
        info_result = {}
        try:
            sdkConfig = {
                "alarmPicPath": os.path.join(BASE_PATH, "results", self._device_ip, "alarm"),
            }
            
            # 1、初始化
            device_flag, device_msg = self._device_init(**{"sdkConfig": sdkConfig})
            if device_flag:
                self.show_log.emit(0, device_msg, self._log_parse_id)
            else:
                self.show_log.emit(2, device_msg, self._log_parse_id)
                self.device_info_signal.emit(0, False, "", info_result)
                return

            # 2、设备信息获取
            info_result = self.sdk.netsdk_get_device_info_cfg('SerialNumber', 'ChanNum')
            self._device_serial = info_result.get("SerialNumber", "")
            self._device_channel = info_result.get("ChanNum", None)
            if self._device_channel is None:
                self.show_log.emit(2, "【初始化】设备通道获取失败!", self._log_parse_id)
                self.device_info_signal.emit(0, False, "", info_result)
                return
            elif self._device_serial == "":
                self.show_log.emit(2, "【初始化】设备序列号获取失败!", self._log_parse_id)
                self.device_info_signal.emit(0, False, "", info_result)
                return
            else:
                self.show_log.emit(0, "【初始化】设备登录成功!", self._log_parse_id)
                self.device_info_signal.emit(0, True, "", info_result)

            # # 3、智能资源能力获取
            # self.intelligent_VCAResource_cap_get(self._device_channel)

            # # 4、算法能力获取
            # self.algorithm_cap_get(self._device_channel, "")

            # # 5、过视频是否支持4.0
            self.show_log.emit(1, f"【过视频版本信息获取】请耐心等待最多15s之后再进行下一步操作......", self._log_parse_id)
            self.device_info_signal.emit(0, True, "", info_result)
            global isJudgePvs_flag
            if isJudgePvs_flag==False:
                pvs4_flag, pvs4_msg=self.pvs4_judge_Software()
                isJudgePvs_flag = True
                if not pvs4_msg:
                    self.show_log.emit(2, f"【过视频4.0判断】{pvs4_msg}", self._log_parse_id)
                    self.device_info_signal.emit(2, True, "", info_result)
                else:
                    self.show_log.emit(1, f"【过视频4.0判断】{pvs4_msg}", self._log_parse_id)
                    self.device_info_signal.emit(0, True, "", info_result)
            return
        except Exception as e:
            traceback.print_exc()
            self.show_log.emit(2, f"【初始化】设备登录异常:{e};{device_msg}!", self._log_parse_id)
            self.device_info_signal.emit(0, False, "", info_result)

    def device_logout(self):
        try:
            if self.sdk:
                self.sdk.logout()
                self.sdk = None

            if self.isapi:
                self.isapi = None
            global isJudgePvs_flag
            isJudgePvs_flag=False
            self.show_log.emit(0, f"设备退出登录成功!", self._log_parse_id)
            self.device_info_signal.emit(1, True, "", {})
        except Exception as e:
            traceback.print_exc()
            print(f"【初始化】设备退出登录异常:{e}!")
            self.device_info_signal.emit(1, True, "", {})

    def intelligent_VCAResource_change(self, channel: int, vcaType: str) -> [bool, str]:
        """
        智能资源切换
        :params channel: 通道号
        :params vcaType: 智能资源类型
        :return:
            :bool 是否成功
            :str  执行信息
        """
        try:
            self.show_log.emit(0, f"设备通道{channel}开始切换智能{vcaType}...", self._log_parse_id)
            capList = self.intelligent_VCAResource_cap_get(channel, ignored=True)
            if vcaType not in capList:
                msg = f"设备通道{channel}不支持智能资源{vcaType}!"
                self.device_info_signal.emit(4, False, msg, {})
                return False, msg

            # 智能资源切换
            capFlag, capMsg = self.com_func.channel_VCAResourse_cap_judge(channel, vcaType)
            if not capFlag:
                self.device_info_signal.emit(4, False, capMsg, {"vcaName": vcaType})
                return False, capMsg

            if not capMsg[1]:
                msg = f"设备通道{channel}不支持智能资源{vcaType}!"
                self.device_info_signal.emit(4, False, msg, {"vcaName": vcaType})
                return False, msg

            # 设备智能资源之间是否存在关联
            isRelative = capMsg[2]

            # 设备是否为开放HEOP架构
            isOpenHeop = capMsg[3]

            appId = capMsg[4] if isOpenHeop else 0

            isCurrentFlag = capMsg[5] if isOpenHeop else capMsg[4]

            # 智能资源切换
            changeFlag, changeMsg = self.com_func.channel_Intelligent_VCAResource_change(
                channel, vcaType, isRelative, isOpenHeop, appId)

            if not changeFlag:
                msg = f"通道{channel}切换智能资源{vcaType}失败:{changeMsg}"
                self.device_info_signal.emit(4, False, msg, {"vcaName": vcaType})
                return False, changeMsg

            msg = f"通道{channel}切换智能资源{vcaType}成功!"
            self.device_info_signal.emit(4, True, msg, {"vcaName": vcaType})
            return True, msg
        except Exception as e:
            traceback.print_exc()
            msg = f"通道{channel}切换智能资源{vcaType}失败:{e}!"
            self.device_info_signal.emit(4, False, msg, {"vcaName": vcaType})
            return False, msg

    def intelligent_VCAResource_cap_get(self, channel: int, ignored: bool=False) -> list:
        """
        智能能力获取
        :param channel: 通道号
        :param ignored: UI是否忽略能力更新的信息，作为标志位通过信号函数的方式发送
        :return list: 智能能力列表
        """
        result_dict = {
            "channel": channel,
            "VCAResource": [],
            "ignored": ignored
        }
        # 所有支持的智能资源能力列表
        resultCapList = []
        try:
            # 关联智能资源能力
            relatedVCAResourceCapUrl = "/ISAPI/System/RelatedVCAResource/capabilities?format=json"
            relatedVCAResourceCap = self.isapi.get(relatedVCAResourceCapUrl)
            print(relatedVCAResourceCap)

            # 非关联智能资源能力
            vcaResourceCapUrl = f"/ISAPI/System/Video/inputs/channels/{channel}/VCAResource/capabilities"
            vcaResourceCap = self.isapi.get(vcaResourceCapUrl)
            print(vcaResourceCap)

            # 不存在智能应用概念
            if ("notSupport" in relatedVCAResourceCap
                or "invalidOperation" in relatedVCAResourceCap
                or "Not Found" in relatedVCAResourceCap
                or "RequestUrlNotFound" in relatedVCAResourceCap) and (
                    "notSupport" in vcaResourceCap or "invalidOperation"
                    in vcaResourceCap or "Not Found" in vcaResourceCap
                    or "RequestUrlNotFound" in vcaResourceCap):
                result_dict["VCAResource"] = resultCapList
                self.show_log.emit(f"不存在智能应用概念!")
                self.device_info_signal.emit(2, False, "不存在智能应用概念!", result_dict)
            # 关联智能模式
            elif ("notSupport" not in relatedVCAResourceCap
                  and "invalidOperation" not in relatedVCAResourceCap
                  and "Not Found" not in relatedVCAResourceCap
                  and "RequestUrlNotFound" not in relatedVCAResourceCap
            ) and "RelatedVCAResourceCap" in relatedVCAResourceCap:
                isRelative = True
                relationResuleList = []
                capList = json.loads(relatedVCAResourceCap
                                     )["RelatedVCAResourceCap"]["ResourceList"]
                for item in capList:
                    tempDict = {}
                    for key, value in item.items():
                        if key == "MainChannelResource":
                            MainChannelId = value['channelID']
                            MainChannelType = value['resourceType']
                            tempDict[str(MainChannelId)] = MainChannelType
                        elif key == "RelatedChannelsResource":
                            for sonChannel in value:
                                sonChannelId = sonChannel['channelID']
                                sonChannelType = sonChannel['resourceType']
                                tempDict[str(sonChannelId)] = sonChannelType
                    relationResuleList.append(tempDict)
                print(relationResuleList)
                for item in relationResuleList:
                    temp = item[str(channel)]
                    if isinstance(temp, list):
                        resultCapList += temp
                    elif temp not in capList:
                        resultCapList.append(temp)
                resultCapList = list(set(resultCapList))
                # 当前智能获取
                getCurrentFlag, getCurrentResult = self.intelligent_VCAResource_current(
                    channel=channel, vcaType="Relative"
                )
                if not getCurrentFlag:
                    msg = f"通道{channel}获取当前智能失败:{getCurrentResult}"
                    self.device_info_signal.emit(3, False, msg, {})
                else:
                    msg = f"通道{channel}当前智能为:{getCurrentResult}"
                    self.device_info_signal.emit(3, True, msg, {"channel": channel, "currentVCA": getCurrentResult})

                time.sleep(1)
                result_dict["VCAResource"] = resultCapList
                self.device_info_signal.emit(2, True, f"关联智能模式能力集为:{','.join(resultCapList)}",result_dict)
                self._VCAResource = resultCapList
                print(f"VCAResource:{resultCapList}")
                return resultCapList
            # 非关联智能模式
            elif ("notSupport" not in vcaResourceCap and "invalidOperation"
                  not in vcaResourceCap and "Not Found" not in vcaResourceCap
                  and "RequestUrlNotFound" not in vcaResourceCap
            ) and "</VCAResource>" in vcaResourceCap:
                resultCapList = re.findall('<type opt="(.*?)">',
                                           vcaResourceCap, re.S)[0].split(',')
                result_dict["VCAResource"] = resultCapList

                # 当前智能获取
                getCurrentFlag, getCurrentResult = self.intelligent_VCAResource_current(
                    channel=channel,
                    vcaType="Normal"
                )
                if not getCurrentFlag:
                    msg = f"通道{channel}获取当前智能失败:{getCurrentResult}"
                    self.device_info_signal.emit(3, False, msg, {})
                else:
                    msg = f"通道{channel}当前智能为:{getCurrentResult}"
                    self.device_info_signal.emit(3, True, msg, {"channel": channel, "currentVCA": getCurrentResult})

                time.sleep(1)
                self.device_info_signal.emit(2, True, f"非关联智能模式能力集为:{','.join(resultCapList)}", result_dict)
                self._VCAResource = resultCapList
                print(f"VCAResource:{resultCapList}")
                return resultCapList
            else:
                result_dict["VCAResource"] = resultCapList
                self.device_info_signal.emit(2, False, f"设备通道{channel}获取智能资源能力失败!", result_dict)
                print(f"VCAResource:{resultCapList}")
                return resultCapList
        except Exception as e:
            traceback.print_exc()
            print(f"【智能】智能能力获取异常:{e}!")
            self.device_info_signal.emit(2, False, f"设备通道{channel}获取智能资源能力异常:{e}!", result_dict)
            return []

    def intelligent_VCAResource_current(self, channel: int, vcaType: str="Normal") -> [bool, str]:
        """
        获取当前智能
        :param channel: 通道号
        :param vcaType: 智能类型
        :return:
            1、是否执行成功
            2、当前智能
        """
        vcaName = ""
        flag = False
        try:
            if vcaType == "Relative":
                vcaResourceUrl = '/ISAPI/System/RelatedVCAResource?format=json'
                vcaResource = self.isapi.get(vcaResourceUrl)
                print(vcaResource)
                if "RelatedVCAResource" not in vcaResource:
                    return False, f"设备通道{channel}获取关联智能资源能力失败:{self._get_json_node_value(vcaResource, 'subStatusCode')}!"

                channelsResource = json.loads(
                    vcaResource)['RelatedVCAResource']['ChannelsResource']
                print(channelsResource)

                for item in channelsResource:
                    if int(item['channelID']
                           ) == channel:
                        vcaName = item['resourceType']
                        flag = True
            elif vcaType == "OpenHeop":
                flag = False
                pass
            else:
                # 获取当前设备该通道智能资源
                vcaResourceUrl = f'/ISAPI/System/Video/inputs/channels/{channel}/VCAResource'
                ret = self.isapi.get(vcaResourceUrl)
                print(ret)
                if "</VCAResource>" not in ret:
                    return False, f'设备通道{channel}获取当前智能资源协议执行失败:{self.isapi.get_xml_subStatusCode(ret)}!'

                currentType = re.findall("<type>(.*?)</type>", ret, re.S)[0]
                print("currentType=", currentType)
                vcaName = currentType
                flag = True
            return flag, vcaName
        except Exception as e:
            print(traceback.print_exc())
            return False, f"获取设备通道{channel}当前智能模式操作出现异常:{str(e)}!"

    def algorithm_cap_get(self, channel: int, vcaName: str) -> [bool, str]:
        """
        获取对应智能下的算法list
        :param channel: 通道号
        :param vcaName: 智能资源名称
        :return: [bool, msg]
            bool: 是否执行成功
            msg: 执行结果
        """
        msg = ""
        try:
            if vcaName == "PhysicalTraining":
                AiCapUrl = f'/ISAPI/Intelligent/PhysicalTraining/channels/{channel}/PhysicalTrainingModeParams/capabilities?format=json'
                ret = self.isapi.get(AiCapUrl)
                if "PhysicalTrainingModeParamsCap" not in ret:
                    msg += f"设备通道{channel}获取{vcaName}智能算法能力失败:{ret}!"
                    self.device_info_signal.emit(5, False, msg, {})
                    return False, msg

                PhysicalTrainingModeParamsCap = json.loads(ret)
                physicalTrainingMode = PhysicalTrainingModeParamsCap.get("PhysicalTrainingModeParamsCap", {}).get("physicalTrainingMode", {}).get("@opt",[])
                defaultMode = PhysicalTrainingModeParamsCap.get("PhysicalTrainingModeParamsCap", {}).get("physicalTrainingMode", {}).get("@def", "")
                if len(physicalTrainingMode) == 0:
                    msg += f"设备通道{channel}获取{vcaName}智能算法能力为空!"
                    self.device_info_signal.emit(5, False, msg, {})
                    return False, msg

                if defaultMode == "":
                    msg += f"设备通道{channel}获取{vcaName}智能算法默认模式为空!"
                    self.device_info_signal.emit(5, False, msg, {})
                    return False, msg

                # 获取当前算法模式
                cur_mode_url = f"/ISAPI/Intelligent/PhysicalTraining/channels/{channel}/PhysicalTrainingModeParams?format=json"
                cur_mode_ret = self.isapi.get(cur_mode_url)
                if "physicalTrainingMode" not in cur_mode_ret:
                    msg = f"设备通道{channel}获取{vcaName}智能当前算法模式失败:{cur_mode_ret}!"
                    self.device_info_signal.emit(5, False, msg, {})
                    return False, msg

                cur_mode = json.loads(cur_mode_ret).get("physicalTrainingMode", "")
                msg += f"设备通道{channel}获取{vcaName}智能算法能力为:{physicalTrainingMode},当前模式为{cur_mode}!"

                self.device_info_signal.emit(5, True, msg,
                                             {
                                                 "vcaName":vcaName,
                                                 "channel":channel,
                                                 "physicalTrainingMode": physicalTrainingMode,
                                                 "defaultMode": defaultMode,
                                                 "cur_mode": cur_mode
                                             }
                                             )
                return True, msg
            else:
                msg += f"工具暂不支持{vcaName}智能的相关测试!"
                self.device_info_signal.emit(5, False, msg, {})
                return False, msg
        except Exception as e:
            traceback.print_exc()
            msg += f"获取设备通道{channel}智能{vcaName}算法能力异常:{e}!"
            self.device_info_signal.emit(5, False, msg, {})
            return False, msg

    def algorithm_change(self, channel: int, vcaName: str, mode: str, if_check: bool=True) -> [bool, str]:
        """
        算法切换
        :param channel: 通道号
        :param vcaName: 智能资源名称
        :param mode: 算法模式
        :param if_check: 是否需要校验配置是否生效
        :return: bool, str"
            bool: 是否执行成功
            str: 执行结果信息
        """
        msg = ""
        try:
            if vcaName == "PhysicalTraining":
                AiConfigUrl = f'/ISAPI/Intelligent/PhysicalTraining/channels/{channel}/PhysicalTrainingModeParams?format=json'
                DATA = {
                            "physicalTrainingMode": mode
                        }
                ret = self.isapi.put(path=AiConfigUrl, data=json.dumps(DATA))
                if "ok" not in ret:
                    msg += f"设备通道{channel}配置{vcaName}智能算法模式{mode}失败:{ret}!"
                    self.device_info_signal.emit(6, False, msg, {})
                    return False, msg

                if if_check:
                    physicalTrainingMode = self.isapi.get(path=AiConfigUrl)
                    if "physicalTrainingMode" in physicalTrainingMode:
                        physicalTrainingMode = json.loads(physicalTrainingMode)
                        if physicalTrainingMode.get("physicalTrainingMode", "") != mode:
                            msg += f"设备通道{channel}配置{vcaName}智能算法模式{mode}后并未生效:{physicalTrainingMode}!"
                            self.device_info_signal.emit(6, False, msg, {})
                            return False, msg

                msg = f"设备通道{channel}配置{vcaName}智能算法模式{mode}成功!"
                self.device_info_signal.emit(6, True, msg, {"channel": channel, "cur_mode": mode})
                return True, msg
        except Exception as e:
            traceback.print_exc()
            msg += f"配置设备通道{channel}智能{vcaName}的算法模式{mode}出现异常:{e}!"
            self.device_info_signal.emit(6, False, msg, {})
            return False, msg

    def _setup_alarm(self):
        pass

    def _close_alarm(self):
        pass

    def startRecord(
            self,
            video_path: str = "",
            channel_id: int = 1,
            stream_id: int = 1
    ) -> None:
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
            if video_path == "":
                nowdate = datetime.datetime.now().strftime('%Y%m%dT%H%M%S')

                # 组装日志路径
                record_path = os.path.join(BASE_PATH, "results", self._device_ip, "record")
                if not os.path.exists(record_path):
                    os.makedirs(record_path)

                name = f"{nowdate}_{self._device_ip}_channel{channel_id}_streamId{stream_id}.mp4"
                video_path = os.path.join(record_path, name)
            
            play_handler = self.sdk.StartClientRecord(
                video_file_path=video_path,
                channel=channel_id,
                streamType=stream_id)
            if play_handler == -1:
                msg = f"设备第{channel_id}通道第{stream_dict.get(stream_id, '')}码流开启录像失败，取流句柄为{play_handler}!"
                self.device_info_signal.emit(14, False, msg, {})
            else:
                self._record_handle = play_handler
                msg = f"设备第{channel_id}通道第{stream_dict.get(stream_id, '')}码流开启录像成功，取流句柄为{play_handler}!"
                self.device_info_signal.emit(14, True, msg, {"channel": channel_id, "stream_id": stream_id})
        except Exception as e:
            traceback.print_exc()
            msg = f"设备第{channel_id}通道第{stream_dict.get(stream_id, '')}码流开启录像异常:{e}"
            self.device_info_signal.emit(14, False, msg, {})

    def stopRecord(self):
        """
        停止录像
        :return:
        """
        try:
            if self._record_handle != -1:
                self.sdk.StopClientRecord(self._record_handle)
                self._record_handle = -1
                msg = "设备停止录像成功!"
                self.device_info_signal.emit(15, True, msg, {})
            else:
                msg = "设备录像句柄为-1，无需停止录像!"
                self.device_info_signal.emit(15, True, msg, {})
        except Exception as e:
            traceback.print_exc()
            msg = f"设备停止录像异常:{e}!"
            self.device_info_signal.emit(15, False, msg, {})
            
    def setupAlarm(self, *args, **kwargs) -> [bool, str]:
        """
        开启布防
        """
        try:
            setUp_alarm_flag = self.sdk.setupAlarmChan(
                level=0,
                alarm_info_type="new_alarm_type",
                deploy_type="realtime",
                upload_way="variable_length",
                **kwargs)
            
            if setUp_alarm_flag == -1:
                msg = f"单个过视频任务开始前初始化开启设备布防失败!"
                return False, msg
            else:
                msg = f"单个过视频任务开始前初始化开启设备布防成功!"
                return True, msg
        except Exception as e:
            traceback.print_exc()
            msg = f"设备开启布防异常:{e}!"
            self.device_info_signal.emit(16, False, msg, {})
            
    def closeAlarm(self, *args, **kwargs):
        """
        关闭布防
        """
        try:
            if self.sdk is not None and self.sdk.alarm_handle != -1:
                # 清空报警
                alarm_list = self.sdk.getAlarmInfoResult()
                # 关闭布防
                self.sdk.closeAlarmChan(self.sdk.alarm_handle)
                msg = f"设备关闭布防成功!"
                self.device_info_signal.emit(17, True, msg, {})
                self.get_alarm_flag = False
            else:
                msg = f"设备关闭布防失败,报警句柄为-1!"
                self.device_info_signal.emit(17, False, msg, {})
                self.get_alarm_flag = False
        except Exception as e:
            traceback.print_exc()
            msg = f"设备关闭布防异常:{e}!"
            self.device_info_signal.emit(17, False, msg, {})
            self.get_alarm_flag = False

    def save_all_alarm(
            self,
            save_path:str,
            alarm_list: dict,
            pathPrefix: str,
            alarmStartIndex: int
    ) -> [bool, list]:
        """
        保存所有报警信息
        :param save_path: 保存路径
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
                if len(alarm) == 0:
                    continue

                # 过滤GIS等信息
                alarm = alarm["Info"]
                if len(alarm) == 0:
                    continue

                alarmStartIndex += 1
                # 输出json
                file_path = create_file_path(
                    save_path,
                    'json',
                    *(pathPrefix, alarmStartIndex)
                )

                os.makedirs(os.path.dirname(file_path), exist_ok=True)
                with open(file_path, 'w', encoding="utf-8") as f:
                    json.dump(alarm, f, indent=4, ensure_ascii=False)

                self.device_info_signal.emit(20, True, "*"*20, {})
                self.device_info_signal.emit(20, True, str(alarm), {})
                resultList.append(alarm)
            except Exception as e:
                traceback.print_exc()
                msg = f"报警信息保存异常:{e}!"
                print(msg)

        return True, resultList

    def get_alarm_thread(self):
        alarm_index = 0
        # 组装日志路径
        alarm_path = os.path.join(BASE_PATH, "results", self._device_ip, "alarm")
        if not os.path.exists(alarm_path):
            os.makedirs(alarm_path)
        global_alarm_start_index = 0
        try:
            while self.get_alarm_flag:
                time.sleep(0.2)
                alarm_list = self.sdk.getAlarmInfoResult()[global_alarm_start_index:]
                if len(alarm_list) > 0:
                    print(f"获取到报警信息长度:{len(alarm_list)}")
                    global_alarm_start_index += len(alarm_list)
                else:
                    continue
                # 存储所有报警信息
                getAlarmFlag, getAlarmInfo = self.save_all_alarm(
                    alarm_path,
                    alarm_list,
                    '',
                    alarm_index
                )
                alarm_index += len(getAlarmInfo)
            self.closeAlarm()
        except Exception as e:
            traceback.print_exc()
            msg = f"获取报警信息线程异常:{e}!"
            self.device_info_signal.emit(16, False, msg, {})

    def setupAndGetAlarm(self, *args, **kwargs):
        try:
            # 布防
            setupFlag, setUpMsg = self.setupAlarm()
            # 清空一下
            alarm_list = self.sdk.getAlarmInfoResult()
            print(f"所清空布防前的报警信息：{alarm_list}")
            if not setupFlag:
                self.device_info_signal.emit(16, False, setUpMsg, {})
                return
            self.get_alarm_flag = True

            background_thread = threading.Thread(target=self.get_alarm_thread)
            # 将线程设置为守护线程
            # 这样当主程序退出时，后台线程也会自动结束，避免程序无法退出。
            background_thread.daemon = True
            background_thread.start()
            self.device_info_signal.emit(16, True, setUpMsg, {})
        except Exception as e:
            traceback.print_exc()
            msg = f"设备开启布防并获取报警异常:{e}!"
            self.device_info_signal.emit(16, False, msg, {})
        
    def set_isapi(self, url: str, method: str, data: str="", *args, **kwargs) -> None:
        """
        发送ISAPI请求
        """
        try:
            if method == "POST":
                ret = self.isapi.post(path=url, data=data)
                msg = f"设备发送isapi协议({method})执行成功!"
                self.device_info_signal.emit(18, True, ret, {"data": ret})
            elif method == "GET":
                ret = self.isapi.get(path=url)
                msg = f"设备发送isapi协议({method})执行成功!"
                self.device_info_signal.emit(18, True, ret, {"data": ret})
            elif method == "PUT":
                if data != None or data == "":
                    ret = self.isapi.put(path=url, data=data)
                else:
                    ret = self.isapi.put(path=url)
                msg = f"设备发送isapi协议({method})执行成功!"
                self.device_info_signal.emit(18, True, ret, {"data": ret})
            else:
                msg = "不支持的请求方法:%s" % method
                self.device_info_signal.emit(18, False, msg, {})
        except Exception as e:
            traceback.print_exc()
            msg = f"设备ssh命令发送异常:{e}!"
            self.device_info_signal.emit(18, False, msg, {})
        
    def send_ssh_cmd(self, cmd: str, keyWord: str=None, tryNums: int = 10) -> None:
        """
        高级参数配置
        :params cmd: 需要发送的命令
        :params keyWord: 校验字段
        :params tryNums: 重试次数
        :return:
        """
        errMsg = ""
        try:
            index = 0
            checkFlag = False
            sshData = ""
            while index <= tryNums:
                sshData = self.zhimakaimen.send_cmd(self.ssh, cmd, 1024, 10, 5)
                print(f"sshData = {sshData}")
                if "timeout()" in sshData or "OSError('Socket is closed')" in sshData:
                    try:
                        if self.ssh:
                            self.zhimakaimen = None
                            self.ssh.close()
                            self.ssh_client.close()
                            self.ssh = None
                            self.ssh_client = None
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
                        msg = "设备重新创建SSH连接失败，无法发送ssh命令!"
                        self.device_info_signal.emit(19, False, msg, {})
                    else:
                        self.zhimakaimen = zhimakaimen
                        self.ssh = ssh
                        self.ssh_client = client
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
                msg = f"在{cmd}命令返回打印中没有看到相关打印信息{keyWord}!"
                self.device_info_signal.emit(19, False, msg, {"data": sshData})
                return
                
            if errMsg != "":
                msg = f"设备ssh命令发送出现异常:{errMsg}!"
                self.device_info_signal.emit(19, False, msg, {"data": sshData})
            else:
                msg = f"设备ssh命令发送执行成功!"
                self.device_info_signal.emit(19, True, msg, {"data": sshData})
            return True, f"设备ssh命令发送执行成功!"
        except Exception as e:
            traceback.print_exc()
            msg = f"设备ssh命令发送异常:{e}!"
            self.device_info_signal.emit(19, False, msg, {"data": sshData})

    def _rule_configuration(self):
        pass

    def stop(self):
        self.is_stop = True

    def pvs4_judge_Software(self):

        # 获取主通道、判断主通道过视频是否为4.0架构 通道默认为1
        try:
            reqFlag,pvsFlag,reqMsg=self.pvs_judge_capability_or_pvsStatus(enable=-1)
            if not pvsFlag:
                print(reqMsg)
                return False,"设备不支持过视频4.0软件架构，请使用过视频3.0触发过视频"
            return True,f"设备支持过视频4.0软件架构"
        except Exception as e:
            return False ,f"调用判断设备是否支持过视频4.0软件架构接口失败，{traceback.format_exc()}"

    def pvs_judge_capability_or_pvsStatus(self,channel=1, enable=1):
        """
        判断设备是否为过视频4.0架构以及是否支持过视频4.0；获取过视频状态
        该接口在获取过视频状态时要配合过视频命令dsp_debug pvs_set_status 0 1 来使用
        过视频4.0的流程：协议判断是否支持过视频、命令开启服务和端口、连接设备、过视频启动、过视频绑定、过视频数据下发、结束之后关闭、协议关闭服务和端口

        Args:
            channel (int): 通道号，默认为主通道，单soc多通道 或者单通道默认为1，多soc 多通道默认主通道
            enable (int): 启用状态，1-获取开启使能状态，0-获取关闭状态，如果未关闭直接关闭 -1 表示能力判断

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

                if "param" not in reqMsg:
                    return False, False, "设备判断过视频能力正常，设备不支持过视频4.0架构"
                pvs_errcode = reqMsg["param"]["errorCode"]
                # 当进行能力判断时
                if enable == -1 and pvs_errcode == 0:
                    return True, True, "设备判断过视频能力正常，设备采用过视频4.0架构且支持过视频4.0功能"
                if enable == -1 and pvs_errcode == 0x10000001:
                    return False, False, "设备判断过视频能力正常，设备采用过视频4.0架构,设备暂未集成过视频4.0功能"
                if pvs_errcode in (0x10000002, 0x10000003):
                    return True, True, f"设备过视频4.0功能支持且{pvs_cap_status[enable]}服务成功"
                if pvs_errcode == 0x10000007:
                    return False, True, f'设备过视频采用4.0架构,设备支持过视频但是过视频未使能'
                if pvs_errcode != 0 and pvs_errcode != 0x10000001:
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

    def ssh_log_start(self, filePath: str = "") -> [bool, str]:
        """
        设备ssh日志记录开启
        """
        info_result = {}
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
            msg = f"设备ssh日志记录开启成功，日志路径为:{self.ssh_log_path}"
            self.device_info_signal.emit(12, True, msg, info_result)
        except Exception as e:
            traceback.print_exc()
            msg = f"设备ssh日志记录开启异常:{e}!"
            self.device_info_signal.emit(12, True, msg, info_result)

    def ssh_log_stop(self) -> [bool, str]:
        """
        设备ssh日志记录关闭
        """
        try:
            if self.device_ssh_thread is not None:
                self.device_ssh_thread.stop_ssh()
                msg = "设备ssh日志记录关闭成功"
                self.device_info_signal.emit(13, True, msg, {})
            else:
                msg = "设备ssh日志记录关闭失败，未开启ssh日志线程为空!"
                self.device_info_signal.emit(13, False, msg, {})
        except Exception as e:
            traceback.print_exc()
            msg = f"设备ssh日志记录关闭异常:{e}!"
            self.device_info_signal.emit(13, False, msg, {})

    def run(self):
        cmd_dict = {
            "login": "self.device_login",                               # 登录
            "logout": "self.device_logout",                             # 退出
            "VCA_cap": "self.intelligent_VCAResource_cap_get",          # 智能能力获取
            "VCA_change": "self.intelligent_VCAResource_change",        # 智能切换
            "AI_cap": "self.algorithm_cap_get",                         # 算法能力获取
            "AI_change": "self.algorithm_change",                       # 算法切换
            "PVS_judge_capability":"self.pvs4_judge_Software",           # 过视频4.0能力判断
            "ssh_log_open": "self.ssh_log_start",                       # 开启ssh日志记录
            "ssh_log_close": "self.ssh_log_stop",                       # 关闭ssh日志记录
            "startRecord": "self.startRecord",                          # 开启录像
            "stopRecord": "self.stopRecord",                            # 关闭录像
            "setupAndGetAlarm": "self.setupAndGetAlarm",                            # 报警布防
            "closeAlarm": "self.closeAlarm",                           # 报警撤防
            "send_ssh_cmd": "self.send_ssh_cmd",                        # 发送ssh命令
            "set_isapi": "self.set_isapi",                              # 下发isapi
        }
        try:
            while not self.is_stop:
                # print("devices thread running...")
                try:
                    task_ID, task_params = self.cmd_queue.get(block=True, timeout=3)
                    task_name = cmd_dict.get(task_ID, None)
                    if not task_ID:
                        print(f"未在命令映射表中找到对应的函数!")
                        continue
                    result = eval(f"{task_name}(**{task_params})")
                except queue.Empty:
                    # print("command queue is empty!")
                    pass
                except Exception as e:
                    traceback.print_exc()
                    print(f"获取并执行队列任务异常:{e}!")
        except Exception as e:
            traceback.print_exc()
            print(f"函数运行异常:{e}!")

# SSH 日志记录线程
class SshClientForLog(QThread):
    show_log = pyqtSignal(int, str, int)

    def __init__(self, ip, username, password, port, login_handle, sshLogFile, devicePlat=None):
        super().__init__()
        self.ip = ip
        self.port = port
        self.username = username
        self.password = password
        self.login_handle = login_handle

        self.sshLogFile = sshLogFile
        self.devicePlat = str(devicePlat)

        self.isSupportSSH = True
        self.isStop = False
        self.ssh = None
        self.client = None

        # 添加日志分包配置参数
        self.max_log_size_mb = 30  # 每个日志文件最大100MB
        self.backup_count = 30  # 保留30个备份文件

        # 库文件导入
        self.HIK_SDK = cdll.LoadLibrary(os.path.join(BASE_PATH, "LIBS", "HCNetSDK", "win64", "HCNetSDK.dll"))

        # 初始化时设置日志记录器
        self._setup_ssh_logger()

    def _setup_ssh_logger(self):
        """设置SSH日志记录器，支持按大小分包"""
        # 确保日志目录存在
        log_dir = os.path.dirname(self.sshLogFile)
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)

        # 创建logger
        self.ssh_logger = logging.getLogger(f"ssh_{self.ip}")
        self.ssh_logger.setLevel(logging.DEBUG)

        # 避免重复添加handler
        if self.ssh_logger.handlers:
            for handler in self.ssh_logger.handlers:
                self.ssh_logger.removeHandler(handler)

        # 使用RotatingFileHandler实现分包
        file_handler = RotatingFileHandler(
            self.sshLogFile,
            maxBytes=self.max_log_size_mb * 1024 * 1024,  # 转换为字节
            backupCount=self.backup_count,  # 保留10个备份文件
            encoding='utf-8'
        )

        # 设置日志格式
        # formatter = logging.Formatter(
        #     "%(asctime)s - %(levelname)s - %(message)s",
        #     "%Y-%m-%d %H:%M:%S"
        # )
        # file_handler.setFormatter(formatter)
        self.ssh_logger.addHandler(file_handler)

    def write_ssh_log(self, message):
        """写入SSH日志"""
        if message and not self.isStop:
            try:
                # 清理消息中的特殊字符
                cleaned_message = message.replace('\r\n', '\n').strip()
                if cleaned_message:
                    self.ssh_logger.info(cleaned_message)
            except Exception as e:
                traceback.print_exc()
                print(f"写入SSH日志失败: {e}")

    def ssh_enable(self, enabled=1):
        """
            启用ssh
        """
        try:
            enabledDict = {0: "禁用", 1: "启用"}
            print(f"配置{enabledDict[enabled]}设备SSH功能!")
            command = NET_DVR_GET_SECURITY_CFG
            securityParam = NET_DVR_SECURITY_CFG()
            returned = dwReturned()
            self.HIK_SDK.NET_DVR_GetDVRConfig(self.login_handle, command, 1, byref(securityParam), sizeof(securityParam),
                                         byref(returned))

            if securityParam.bySSHServer == enabled:
                msg = f"设备SSH功能已经为{enabledDict[enabled]}状态，无需再{enabledDict[enabled]}!"
                return True, msg
            else:
                securityParam.byTelnetServer = 1
                securityParam.bySSHServer = enabled
                command = NET_DVR_SET_SECURITY_CFG
                ret = self.HIK_SDK.NET_DVR_SetDVRConfig(self.login_handle, command, 1, byref(securityParam),
                                                   sizeof(securityParam))
                if not ret:
                    lastErrCode = self.HIK_SDK.NET_DVR_GetLastError()
                    lastErrMsg = ErrorCode.get(lastErrCode, lastErrCode)
                    if self.HIK_SDK.NET_DVR_GetLastError() != 23:  # 若返回的是设备不支持，则不报错，否则报错
                        msg = f"设备通过SDK配置{enabledDict[enabled]}SSH失败，错误信息为:{lastErrMsg}!"
                        return False, msg
                    else:
                        msg = f"该设备不支持SSH功能，不进行日志记录!"
                        self.isSupportSSH = False
                        return True, msg
                time.sleep(1)
            self.HIK_SDK.NET_DVR_GetDVRConfig(self.login_handle, command, 1, byref(securityParam), sizeof(securityParam),
                                         byref(returned))
            if securityParam.bySSHServer == enabled:
                msg = f"配置{enabledDict[enabled]}设备SSH功能成功，已{enabledDict[enabled]}SSH功能!"
                return True, msg
            else:
                msg = f"设备通过SDK配置{enabledDict[enabled]}SSH失败:设置无报错，但获取与设置不一致!"
                return False, msg
        except Exception as e:
            msg = f"设备通过SDK配置{enabledDict[enabled]}SSH异常:{e}"
            return False, msg

    def run(self):
        print("******************************* ssh log run11 *******************************")
        connectIndex = 0

        if not self.isSupportSSH:

            print("******************************* ssh log run22 *******************************")
            return

        while not self.isStop:
            if connectIndex == 5:
                print(f"工具连接设备SSH次数已达到5次，重新禁用和启用一下设备的SSH功能再连接!")
                connectIndex = 0
                self.ssh_enable(0)
                time.sleep(1)
                self.ssh_enable(1)

            # 不再使用直接文件操作，改为使用logger
            try:
                zhimakaimen = MySShConnect(self.ip, self.username, self.password)
                self.client, connectMsg, result = zhimakaimen.SSH_client(self.port)
                connectIndex += 1
                print(f"ssh link result flag is {result}")
                if not result:
                    print(f"SSH连接失败，请确认是否真的支持SSH或功能是否正常:{connectMsg}，等待3秒后重试!")
                    time.sleep(3)
                    continue

                self.ssh = self.client.invoke_shell()
                self.ssh.settimeout(10)

                try:
                    self.ssh.send("outputClose\n")
                    self.ssh.send("setDebug -l 7 -m all -d 111\n")
                    self.ssh.send("outputOpen\n")
                    isNoneIndex = 0

                    startTime = time.time()
                    while not self.isStop:
                        recv = self.ssh.recv(1024 * 1024).decode("utf-8", "ignore")
                        if recv:
                            # 使用logger写入日志，自动处理分包
                            self.write_ssh_log(recv)
                            if ("receive REDIRECTION_OUTPUT_CLOSE" in recv or "receive BROADCAST_OUTPUT_CLOSE" in recv) \
                                    and self.devicePlat.startswith("E"):
                                print(f"设备{self.ip}接收到了来自其他连接的关闭打印信息，等待5秒后重新开启记录打印!")
                                time.sleep(5)
                                self.ssh.send("outputOpen\n")
                        else:
                            isNoneIndex += 1

                        if isNoneIndex == 5:
                            print(f"连续读取设备SSH日志5次获取到的日志内容都为空，等待3秒后重新连接SSH重试!")
                            if self.isStop:
                                break
                            time.sleep(3)
                            try:
                                if self.ssh and type(self.ssh) != str:
                                    self.ssh.close()
                                    self.ssh = None
                            except Exception as why:
                                print(f"结束ssh对象出现异常:{str(why)}!")
                            try:
                                if self.client and type(self.client) != str:
                                    self.client.close()
                                    self.client = None
                            except Exception as why:
                                print(f"结束client对象出现异常:{str(why)}!")
                            break
                        if time.time() - startTime > 30 * 60:
                            print(f"设备{self.ip}的SSH日志线程：每隔30分钟定时发送prtHardInfo命令，确保当前SSH连接保活!")
                            self.ssh.send("prtHardInfo\n")
                            startTime = time.time()
                except Exception as why:
                    print(1, f"读取设备SSH日志过程中出现异常:{str(why)}，等待3秒后重试!")
                    time.sleep(3)
                    continue
            except Exception as why:
                print(f"设备SSH连接出现异常:{str(why)}，等待3秒后重试!")
            finally:
                try:
                    if self.ssh and type(self.ssh) != str:
                        self.ssh.close()
                        self.ssh = None
                except Exception as why:
                    print(f"结束ssh对象出现异常:{str(why)}!")
                try:
                    if self.client and type(self.client) != str:
                        self.client.close()
                        self.client = None
                except Exception as why:
                    print(f"结束client对象出现异常:{str(why)}!")

    def stop_ssh(self):
        self.isStop = True

if __name__=='__main__':
    cmd_queue = queue.Queue()
    device_ip = "10.187.61.113"
    device_pwd = "abcd!234"
    device_user = "admin"
    device_thread = DeviceBase(device_ip=device_ip,
                                device_username=device_user,
                                device_password=device_pwd,
                                cmd_queue=cmd_queue)
    device_thread.start()
    device_thread.pvs_judge_capability_or_pvsStatus(1,1)

    cmd_queue.put(("login", {}))
    cmd_queue.put(("VCA_cap", {"channel": 1}))
    # cmd_queue.put(("VCA_change", {"channel": 1, "vcaType": "PhysicalTraining"}))

    while True:
        time.sleep(1)
