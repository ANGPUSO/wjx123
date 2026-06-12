#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
@Auth ： Fanghe.Lin
@File ：LIB_HIKSDK.py
@IDE ：PyCharm
@Time ： 2024/3/18 19:12
@Institution: Hikvision, China
"""
import sys
import time
import string
from ctypes import Structure
if sys.platform == 'win32':
    from ctypes.wintypes import BYTE
    from ctypes.wintypes import FLOAT
    from ctypes import c_ushort as c_char
    if sys.hexversion > 0x03000000:
        import winreg
    else:
        import winreg as winreg
elif sys.platform.startswith('linux'):
    from ctypes import c_ubyte as BYTE
    from ctypes import c_float as FLOAT
    from ctypes import c_char


def timestamp():
    return time.strftime("%Y%m%d%X", time.localtime()).replace(":","")


def log_timestamp():
    return time.strftime("[%Y-%m-%d %X] ", time.localtime())


def file_timestamp():
    return time.strftime("%Y-%m-%d_%X_", time.localtime()).replace(":","")


def file_timestamp_suffix():
    return time.strftime("_%Y-%m-%d_%X", time.localtime()).replace(":","")



def cbytearray_to_string(byte_array):
    string = ""
    for i in byte_array:
        if i == 0:
            break
        else:
            if i < 0:
                i = 256 + i
            string = string + chr(i)
    return string


def cbytearray_to_chr_list(byte_array):
    chr_list = []
    for i in byte_array:
        chr_list.append(chr(i))
    return chr_list


def mac_string_to_byte_array(mac_address):
    '''
    将MAC地址例如 50:E5:49:49:FE:68 转换为6位的byte数组
    '''
    class DATA_STRUCT(Structure):
        _fields_ = [("byMACAddr", BYTE * 6)]
    datastruct = DATA_STRUCT()
    mac_num_list = mac_address.split(":")
    if len(mac_num_list) == 6:
        for i in range(6):
            datastruct.byMACAddr[i] = string.atoi(mac_num_list[i], 16)
    else:
        raise Exception("Wrong Mac format !")
    return datastruct.byMACAddr


def byte_array_to_mac_string(byte_array):
    '''
    将6位的byte数组转换为字符串MAC地址，如50:E5:49:49:FE:68
    '''
    string_list = []
    for byte in byte_array:
        string_list.append('%02X' % (byte))
    return ":".join(string_list)


def gbk_cbytearray_to_unicode(byte_array):
    '''
    将字节数据（支持ASCII与GBK混合编码），转换为unicode编码
    '''

    #modify by shaoan
    text = ""
    for i in byte_array:
        #字节数组的结束符
        if i == 0:
            break
        #转化时兼容ASCII编码的字母，数字和符号，以及GBK编码的汉字，全角符号
        else:
            text = text + chr(i & 0xff)
    return text


def gbk_floatarray_to_string(float_array):
    '''
    将浮点数数据，转换为string
    '''
    #modify by yuhouqiang
    text = ""
    for i in float_array:
        #浮点数数组的结束符
        if i == 0:
            break
        else:
            text = text + "," + str(i)
    return text.strip(',')


def gbk_floatarrayarray_to_string(float_array):
    '''
    将浮点数数组数据，转换为string
    '''
    #modify by yuhouqiang
    text = ""
    text_array = ""
    float_array_list = []
    for array in float_array:
        float_array_list.append(array)
    for item in float_array_list:
        text = gbk_floatarray_to_string(item)
        text_array = text_array + ";" + text
    return text_array.strip(';')


def unicode_to_gbk_cbytearray(hanzi, byte_size):
    '''
    将输入的unicode编码的汉字，转换为gbk编码并保存为长度为byte_size的字节序列
    参数：
        hanzi ：   汉字
        byte_size: byte大小
    '''
    class DATA_STRUCT(Structure):
        _fields_ = [("data", BYTE * byte_size)]        # "HKMI": 0x484B4D49 Hikvi

    datastruct = DATA_STRUCT()
    string = hanzi.strip()
    string_length = len(string)
    if string_length > byte_size:
        string_length = byte_size
    for i in range(string_length):
        datastruct.data[i] = ord(string[i])-256
    return datastruct.data


def string_to_gbk_floatarray(string, float_size):
    '''
    将输入的字符串，转换为并保存为长度为float_size的float序列
    参数：
        string: 字符串
        float_size: float大小
    '''
    class DATA_STRUCT(Structure):
        _fields_ = [("data", FLOAT * float_size)]

    datastruct = DATA_STRUCT()
    string = string.strip()
    string_list = string.split(',')
    string_length = len(string_list)
    if string_length > float_size:
        string_length = float_size
    for i in range(string_length):
        datastruct.data[i] = float(string_list[i])
    return datastruct.data


def string_to_gbk_floatarrayarray(string_array, float_row_size, float_column_size):
    '''
    将输入的字符串，转换为并保存为长度为float_size的float二维序列
    参数：
        string_array: 字符串
        float_row_size: 行的float大小
        float_column_size: 列的float大小
    '''
    class DATA_STRUCT(Structure):
        _fields_ = [("data", FLOAT * float_row_size * float_column_size)]

    datastruct = DATA_STRUCT()
    string_array = string_array.strip()
    string_array_list = string_array.split(';')
    string_array_length = len(string_array_list)
    if string_array_length > float_row_size:
        string_array_length = float_row_size
    for i in range(string_array_length):
        string_list = string_array_list[i].strip().split(',')
        string_length = len(string_list)
        if string_length > float_column_size:
            string_length = float_column_size
        for j in range(string_length):
            datastruct.data[i][j] = float(string_list[j])
    return datastruct.data


def string_to_cbytearray(string, byte_size):
    class DATA_STRUCT(Structure):
        _fields_ = [("data", BYTE * byte_size)]        # "HKMI": 0x484B4D49 Hikvi

    datastruct = DATA_STRUCT()
    string = str(string).strip()
    # print('string=',string)
    for i in range(len(string)):
        datastruct.data[i] = ord(string[i])
        # print(datastruct.data[i])
    # print(datastruct.data)
    return datastruct.data


def string_to_cchararray(string, byte_size):
    class DATA_STRUCT(Structure):
        _fields_ = [("data", c_char * byte_size)]        # "HKMI": 0x484B4D49 Hikvi

    datastruct = DATA_STRUCT()
    string = str(string).strip()
    for i in range(len(string)):
        datastruct.data[i] = ord(string[i])
    return datastruct.data




# 以下用于环境变量的获取



class Win32Environment(object):
    def __init__(self, scope):
        assert scope in ('user', 'system')
        self.scope = scope
        if scope == 'user':
            self.root = winreg.HKEY_CURRENT_USER
            self.subkey = 'Environment'
        else:
            self.root = winreg.HKEY_LOCAL_MACHINE
            self.subkey = r'SYSTEM\CurrentControlSet\Control\Session Manager\Environment'

    def get_env_variable(self, name):
        '''
        获取环境变量

        >>> system_env = Win32Environment("system")
        >>> system_env.get_env_variable("NUMBER_OF_PROCESSORS")
        u'4'
        '''
        key = winreg.OpenKey(self.root, self.subkey, 0, winreg.KEY_READ)
        try:
            value, _ = winreg.QueryValueEx(key, name)
        except WindowsError as e:
            print((e.message))
            value = ''
        return value

    def set_env_variable(self, name, value):
        key = winreg.OpenKey(self.root, self.subkey, 0, winreg.KEY_ALL_ACCESS)
        winreg.SetValueEx(key, name, 0, winreg.REG_EXPAND_SZ, value)
        winreg.CloseKey(key)
