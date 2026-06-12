# -*- coding: utf-8 -*-
"""
@Auth ： Fanghe.Lin
@File ：COM_CLASS.py
@IDE ：PyCharm
@Time ： 2024/3/18 19:44
@Institution: Hikvision, China
"""

class NotSupportPlatformError(Exception):
    """Not support platform error"""
    def __init__(self, ErrorInfo):
        self.ErrorInfo = ErrorInfo
    def __str__(self):
        return self.ErrorInfo

