# -*- coding: utf-8 -*-
"""
@Auth ： Fanghe.Lin
@File ：LIB_SSH_LOG.py
@IDE ：PyCharm
@Time ： 2024/8/23 14:24
@Institution: Hikvision, China
"""
import os
import time
from PyQt5.QtCore import QThread
from qdTools.utils.HikSdkStruct import *
from qdTools.utils.zhimakaimen_ssh import MySShConnect
import importlib.util
spec = importlib.util.find_spec('qdTools')
if spec is not None:
    package_path = os.path.dirname(spec.origin)
    print(f"package path:{package_path}")
    PyDepend_path_lib = os.path.join(package_path, 'libs')
    PyDepend_path_util = os.path.join(package_path, 'utils')
    print(f"PyDepend_path_lib:{PyDepend_path_lib}")
    print(f"PyDepend_path_util:{PyDepend_path_util}")

HIK_SDK = cdll.LoadLibrary(os.path.join(PyDepend_path_lib, "HCNetSDK", "win64", "HCNetSDK.dll"))

# SSH 日志记录线程
class SshClientForLog(QThread):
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
            HIK_SDK.NET_DVR_GetDVRConfig(self.login_handle, command, 1, byref(securityParam), sizeof(securityParam),
                                         byref(returned))

            if securityParam.bySSHServer == enabled:
                print(f"设备SSH功能已经为{enabledDict[enabled]}状态，无需再{enabledDict[enabled]}!")
                return True
            else:
                securityParam.byTelnetServer = 1
                securityParam.bySSHServer = enabled
                command = NET_DVR_SET_SECURITY_CFG
                ret = HIK_SDK.NET_DVR_SetDVRConfig(self.login_handle, command, 1, byref(securityParam),
                                                   sizeof(securityParam))
                if not ret:
                    lastErrCode = HIK_SDK.NET_DVR_GetLastError()
                    lastErrMsg = ErrorCode.get(lastErrCode, lastErrCode)
                    if HIK_SDK.NET_DVR_GetLastError() != 23:  # 若返回的是设备不支持，则不报错，否则报错
                        print(f"设备通过SDK配置{enabledDict[enabled]}SSH失败，错误信息为:{lastErrMsg}!")
                        return False
                    else:
                        print(f"该设备不支持SSH功能，不进行日志记录!")
                        self.isSupportSSH = False
                        return True
                time.sleep(1)
            HIK_SDK.NET_DVR_GetDVRConfig(self.login_handle, command, 1, byref(securityParam), sizeof(securityParam),
                                         byref(returned))
            if securityParam.bySSHServer == enabled:
                print(f"配置{enabledDict[enabled]}设备SSH功能成功，已{enabledDict[enabled]}SSH功能!")
                return True
            else:
                print(f"设备通过SDK配置{enabledDict[enabled]}SSH失败:设置无报错，但获取与设置不一致!")
                return False
        except Exception as e:
            print(f"设备通过SDK配置{enabledDict[enabled]}SSH异常:{e}")
            return False

    def run(self):
        connectIndex = 0

        flag = self.ssh_enable()
        if not flag:
            return

        if not self.isSupportSSH:
            return

        while not self.isStop:
            if connectIndex == 5:
                print(f"工具连接设备SSH次数已达到5次，重新禁用和启用一下设备的SSH功能再连接!")
                connectIndex = 0
                self.ssh_enable(0)
                time.sleep(1)
                self.ssh_enable(1)
            sshLogObj = open(self.sshLogFile, "a+", encoding="utf-8", errors="ignore")
            try:
                zhimakaimen = MySShConnect(self.ip, self.username, self.password)
                self.client, connectMsg, result = zhimakaimen.SSH_client(self.port)
                connectIndex += 1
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
                            sshLogObj.write(recv.replace("\r\n", "\n"))
                            if ("receive REDIRECTION_OUTPUT_CLOSE" in recv or "receive BROADCAST_OUTPUT_CLOSE" in recv) \
                                    and self.devicePlat.startswith("E"):
                                print(f"设备{self.ip}接收到了来自其他连接的关闭打印信息，等待5秒后重新开启记录打印!")
                                time.sleep(5)
                                # self.ssh.send("outputClose\n")
                                self.ssh.send("outputOpen\n")
                        else:
                            isNoneIndex += 1

                        if isNoneIndex == 5:
                            print(f"连续读取设备SSH日志5次获取到的日志内容都为空，等待3秒后重新连接SSH重试!")
                            if self.isStop:
                                break
                            time.sleep(3)
                            break

                        if time.time() - startTime > 30 * 60:
                            print(f"设备{self.ip}的SSH日志线程：每隔30分钟定时发送prtHardInfo命令，确保当前SSH连接保活!")
                            self.ssh.send("prtHardInfo\n")
                            startTime = time.time()
                except Exception as why:
                    print(f"读取设备SSH日志过程中出现异常:{str(why)}，等待3秒后重试!")
                    time.sleep(3)
                    continue
            except Exception as why:
                print(f"设备SSH连接出现异常:{str(why)}，等待3秒后重试!")
            finally:
                sshLogObj.close()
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
