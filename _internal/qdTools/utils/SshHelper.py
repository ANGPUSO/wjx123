# -*- coding: utf-8 -*-
"""
@Auth ： Fanghe.Lin
@File ：SshHelper.py
@IDE ：PyCharm
@Time ： 2024/5/31 11:01
@Institution: Hikvision, China
"""

import base64
import json
import requests
import paramiko
import time
import os
import sys

PyDepend_path = os.path.dirname(os.path.dirname(__file__))
sys.path.insert(0, PyDepend_path)

from qdTools.LIB_MYSQL import LIB_MYSQL


class SshBase:

    def __init__(self, ip, usrname, password, port, sshType):
        self.ip = ip  # 设备IP
        self.username = usrname  # 设备用户名
        self.password = password  # 设备密码
        self.port = port  # 设备SSH连接端口
        self.sshType = sshType  # SSH类型

    def Write(self, cmdStr):
        pass

    def Read(self):
        pass

    def Connect(self):
        pass

    def Close(self):
        pass


class SshLib(SshBase):

    def __init__(self, ip, username, password, port, sshType):
        SshBase.__init__(self, ip, username, password, port, sshType)
        self.IsConnected = False
        self.shell = None

    def Write(self, cmdStr):
        if not self.shell:
            print("*WARNING* neet to connect.")
        try:
            if type(cmdStr) == bytes:
                self.shell.send(cmdStr + u'\n'.encode("utf-8"))
            if type(cmdStr) == str:
                self.shell.send(cmdStr + u'\n')
        except Exception as e:
            print(
                "*WARNING* SshLib write failed: %s %s, waitting for connect." %
                (type(e), e))

    def Read(self):
        if not self.shell:
            print("*WARNING* neet to connect.")
        try:
            recv = self.shell.recv(1024 * 1024)
            if recv is None:
                return b''
            else:
                return recv
        except Exception as e:
            print(
                "*WARNING* SshLib read failed: %s %s, waitting for connect." %
                (type(e), e))
            return b''

    def Connect(self):
        try:
            self.client = paramiko.SSHClient()
            self.client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            self.client.connect(hostname=self.ip,
                                port=self.port,
                                username=self.username,
                                password=self.password)
            self.shell = self.client.invoke_shell()
            self.shell.settimeout(10)
            if self.sshType == 0:
                self.Write(u'outputClose'.encode("utf-8"))
                time.sleep(1)
                self.Read()
                self.Write(u'outputOpen'.encode("utf-8"))
                time.sleep(1)
                self.Read()
            self.IsConnected = True
            return True
        except Exception as e:
            print("*WARNING* SshLib connect failed: %s" % e)
            self.IsConnected = False
            return False

    def Close(self):
        try:
            if self.IsConnected:
                self.Write("outputClose")
                self.IsConnected = False
                return self.client.close()
        except Exception as e:
            print("*WARNING* SshLib close failed: %s" % e)


class SshServer(SshBase):

    def __init__(self, serverAddr, serverPort, ip, username, password, port,
                 sshType):
        SshBase.__init__(self, ip, username, password, port, sshType)
        self.serverAddr = serverAddr  # 设备所在服务器地址，公网端
        self.serverPort = serverPort  # 设备所在服务器通信端口，公网端

    def OpenReadSw(self):
        """
        打开连接开关
        """
        try:
            sci = {"user": "pyer", "devip": self.ip, "cmd": 31, "param": "3"}
            page = self.session.post(f"{self.host}/api/uni_processing",
                                     json=sci)
            print(page.text)
            result = json.loads(page.text)
            return result['success']
        except Exception as e:
            print("*WARNING* connect failed: %s" % e)
            return False

    def Read(self):
        """
        读取
        """
        try:
            sci = {"user": "pyer", "devip": self.ip, "cmd": 32, "param": ""}
            page = self.session.post(f"{self.host}/api/uni_processing",
                                     json=sci)
            # print(page.text)
            result = json.loads(page.text)
            if not result['success']:
                return ""

            return str(base64.b64decode(result['message']).decode("utf-8", "ignore"))
        except Exception as e:
            print("*WARNING* read failed: %s" % e)
            self.Connect()
            return ""

    def Connect(self):
        """
        连接
        """
        self.session = requests.Session()
        self.host = f"http://{self.serverAddr}:{self.serverPort}"
        self.IsConnected = self.OpenReadSw()
        return self.IsConnected

    def Write(self, cmdStr):
        try:
            sci = {"user": "pyer", "devip": self.ip, "cmd": 6, "param": cmdStr}
            page = self.session.post(f"{self.host}/api/uni_processing",
                                     json=sci)
            print(page.text)
            result = json.loads(page.text)
            return result['success']
        except Exception as e:
            print("*WARNING* write failed: %s" % e)
            return False

    def Close(self):
        """
        关闭
        """
        pass


server_ip = None


def CheckDevInServer(ip):
    """
    检测设备是否在子服务器中
        ip: 设备IP
    返回：
        （检查结果，子服务器IP，端口号）没找到设备则服务器IP返回None，端口号返回-1
    """
    try:
        mysql = LIB_MYSQL()
        sql = f"SELECT ServerAddr,WebApiPort FROM device_info WHERE DeviceIP='{ip}' LIMIT 1"
        dev = mysql.execute_replay(sql)
        print(dev)
        if len(dev) == 0:
            return (False, 0, 0)
        dev_webapi_addr = dev[0][0]
        dev_webapi_port = dev[0][1]
        print(f"dev webapi:{dev_webapi_addr}, port:{dev_webapi_port}")
        return (True, dev_webapi_addr, dev_webapi_port)
    except Exception as e:
        print("*WARNING* CheckDevInServer failed: %s" % e)
        return (False, 0, 0)


def SshHelperInit(ip, username, password, port, sshType):
    """
    判断设备是否在服务器上
    返回：
        实例
            在服务器上：Sshserver
            不在服务器上：SshLib
    """
    if sshType == 1:
        return SshLib(ip, username, password, port, 1)
    if sshType == 0:
        global server_ip
        if server_ip is None or not server_ip[0]:
            server_ip = CheckDevInServer(ip)
        if server_ip[0]:
            return SshServer(server_ip[1], server_ip[2], ip, username,
                             password, port, 0)
    return SshLib(ip, username, password, port, 0)


if __name__ == "__main__":
    sshInit = SshHelperInit("10.41.203.148", "admin", "abcd1234", 22, 0)
    ret = sshInit.Connect()
    # f = open('wlogServer.txt', 'w+')
    while True:
        print("读到啦")
        _str = sshInit.Read()
        print(_str)
        time.sleep(0.5)
