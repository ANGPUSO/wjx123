# -*- coding: utf-8 -*-
"""
@Auth ： Fanghe.Lin
@File ：LIB_BASE.py
@IDE ：PyCharm
@Time ： 2024/3/19 19:14
@Institution: Hikvision, China
"""
from qdTools import LIB_HIKSDK, LIB_ISAPI, LIB_SADP

class Common_Module:

    def __init__(self, ip: str, username: str, password: str) -> None:
        self.ip = ip
        self.password = password
        self.username = username
        self.isapi = None
        self.sdk = None
        self.sadp = None

    def SDK(self, port: int = 8000, ssh_enable_try: bool = True) -> object:
        self.sdk = LIB_HIKSDK.LIB_HIKSDK(ip=self.ip, username=self.username,
                                         password=self.password, port=port,
                                         ssh_enable_try=ssh_enable_try)
        if not self.sdk.isInitOK:
            self.sdk = None
        return self.sdk

    def ISAPI(self, port: int = 80) -> object:
        self.isapi = LIB_ISAPI.LIB_ISAPI(ip=self.ip, username=self.username,
                                         password=self.password, port=port)
        if not self.isapi.IsLogin:
            self.isapi = None
        return self.isapi



