# -*- coding: utf-8 -*-
"""
@Auth ： Fanghe.Lin
@File ：LIB_HIKSDK.py
@IDE ：PyCharm
@Time ： 2024/3/18 19:12
@Institution: Hikvision, China
"""

# -*- coding: utf-8 -*-
import os
import sys
from PIL import Image
import locale

 #----------------------------- 添加环境变量1 --------------------------------------
# # 直接在本文件中运行时，需要把LIB_PACKAGES的上级目录加到环境变量中，否则找不到LIB_PACKAGES
# # 使用这个获取当前运行路径只有在调试环境下有效，exe运行时会只想pyinstaller创建的临时文件夹
PyDepend_path = os.path.dirname(os.path.dirname(__file__))
PyDepend_path_2 = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'utils')
sys.path.insert(0, PyDepend_path)
sys.path.insert(1, PyDepend_path_2)
# --------------------------------------------------------------------------------

# ----------------------------- 添加环境变量2 --------------------------------------
# 获取工具运行主路径
def get_exe_running_path():
    # PyInstaller创建的exe中，sys.argv[0]可能是打包后的可执行文件的路径
    if getattr(sys, 'frozen', False):
        # PyInstaller创建的exe
        exe_path = sys.executable
    else:
        # 通常的python脚本运行
        exe_path = os.path.abspath(sys.argv[0])

    return os.path.dirname(exe_path)

BASE_PATH = get_exe_running_path()
print(f"当前运行目录: {BASE_PATH}")
# PyDepend_path = os.path.join(BASE_PATH, 'qdTools')
# PyDepend_path_2 = os.path.join(PyDepend_path, 'utils')
# print(f"PyDepend_path:{PyDepend_path}")
# print(f"PyDepend_path_2:{PyDepend_path_2}")
# sys.path.insert(0, PyDepend_path)
# sys.path.insert(1, PyDepend_path_2)
# --------------------------------------------------------------------------------

# ----------------------------- 添加环境变量3 --------------------------------------
import importlib.util
spec = importlib.util.find_spec('qdTools')
if spec is not None:
    package_path = os.path.dirname(spec.origin)
    print(f"package path:{package_path}")
    PyDepend_path_lib = os.path.join(package_path, 'libs')
    PyDepend_path_util = os.path.join(package_path, 'utils')
    print(f"PyDepend_path_lib:{PyDepend_path_lib}")
    print(f"PyDepend_path_util:{PyDepend_path_util}")

# --------------------------------------------------------------------------------

from qdTools.utils.HikSdkDefine import *
import qdTools.utils.HikSdkStruct as HikSdkStruct
import qdTools.utils.PlayCtrlStruct as PlayCtrlStruct
import ctypes
from ctypes import *
import qdTools.utils.LIB_utils as utils
import time
import datetime
import random
# import settings
import sys
import re
import json
import math
import traceback
import threading
from lxml import etree
import zipfile
import cv2
from qdTools.utils.COM_CLASS import *

# print(sys.path)
if sys.platform == 'win32':
    #-------------------------------- v1.0 -----------------------------------------
    # # 直接在本文件中运行时，需要把LIB_PACKAGES的上级目录加到环境变量中，否则找不到LIB_PACKAGES
    # PyDepend_path = os.path.dirname(os.path.dirname(__file__))
    # print(PyDepend_path)
    # sys.path.insert(0, PyDepend_path)
    # # win32位下的文件导入时显示OSError: [WinError 193] %1 不是有效的 Win32 应用程序, win64下没有该问题
    # libs_path = os.path.join(PyDepend_path, 'qdTools', 'libs', 'HCNetSDK', 'win64')
    # sys.path.insert(0, libs_path)
    # PlayCtrl = ctypes.cdll.LoadLibrary(libs_path + "\\" + "PlayCtrl.dll")
    # --------------------------------------------------------------------------------

    # -------------------------------- v2.0 2024.6.18 --------------------------------
    # 直接在本文件中运行时，需要把LIB_PACKAGES的上级目录加到环境变量中，否则找不到LIB_PACKAGE
    sys.path.insert(0, package_path)
    # win32位下的文件导入时显示OSError: [WinError 193] %1 不是有效的 Win32 应用程序, win64下没有该问题
    libs_path = os.path.join(package_path, 'libs', 'HCNetSDK', 'win64')
    sys.path.insert(0, libs_path)
    PlayCtrl = ctypes.cdll.LoadLibrary(libs_path + "\\" + "PlayCtrl.dll")
    # --------------------------------------------------------------------------------


elif sys.platform == 'win64':
    PyDepend_path = os.path.dirname(os.path.dirname(__file__))
    print(PyDepend_path)
    sys.path.insert(0, PyDepend_path)
    libs_path = os.path.join(PyDepend_path, 'qdTools', 'libs', 'HCNetSDK', 'win64')
    sys.path.insert(0, libs_path)
    PlayCtrl = ctypes.cdll.LoadLibrary(libs_path + "\\" + "PlayCtrl.dll")
else:
    PlayCtrl = ctypes.cdll.LoadLibrary("libPlayCtrl.so")
    print('暂不支持linux系统')
    raise NotSupportPlatformError('暂不支持linux系统')

sys_encode = sys.getfilesystemencoding()  # 获取文件的系统编码

if sys.platform == 'win32' or sys.platform == 'win64':
    # -------------------------------- v1.0 -----------------------------------------
    # File_PATH = os.path.join(os.path.abspath(os.path.dirname(__file__))[:3], 'Picture')
    # Picture_PATH = File_PATH
    # if not os.path.exists(File_PATH):
    #     os.makedirs(Picture_PATH)
    #
    # proj_root_dir = os.path.dirname(os.path.dirname(__file__))  # 项目的根目录
    # proj_father_dir = os.path.dirname(proj_root_dir)  # 项目的上一级目录
    # if os.environ.get('__at_debug__'):
    #     File_PATH = os.path.join(proj_root_dir, 'pyExe', 'SdkOut')
    # else:
    #     File_PATH = os.path.join(proj_father_dir, 'pyExe', 'SdkOut')
    # print('File_PATH=' + File_PATH)
    # if not os.path.exists(File_PATH):
    #     os.makedirs(File_PATH)
    # Picture_PATH = File_PATH
    # --------------------------------------------------------------------------------

    # -------------------------------- v2.0 2024.6.18---------------------------------
    File_PATH = os.path.join(BASE_PATH, 'Picture')
    Picture_PATH = File_PATH
    if not os.path.exists(File_PATH):
        os.makedirs(Picture_PATH)
    # --------------------------------------------------------------------------------

elif sys.platform.startswith('linux'):
    # File_PATH = '/home/atserver/work/Project/Output/Picture'
    # File_PATH = '/home/atserver/work/Project/pyExe/SdkOut'
    proj_root_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))  # 项目的根目录
    proj_father_dir = os.path.dirname(proj_root_dir)  # 项目的上一级目录
    if os.environ.get('__at_debug__'):
        File_PATH = os.path.join(proj_root_dir, 'pyExe', 'SdkOut')
    else:
        File_PATH = os.path.join(proj_father_dir, 'pyExe', 'SdkOut')
    print('File_PATH=' + File_PATH)
    if not os.path.exists(File_PATH):
        os.makedirs(File_PATH)
    Picture_PATH = File_PATH

if sys.platform == 'win32' or sys.platform == 'win64':
    ctypes.windll.LoadLibrary(libs_path + "\\" + u"HCCore.dll")
    # ctypes.windll.LoadLibrary(u"HCNetSDKCom\\HCGeneralCfgMgr.dll")
    ctypes.windll.LoadLibrary(libs_path + "\\" + u"HCNetSDKCom\\HCCoreDevCfg.dll")
    ctypes.windll.LoadLibrary(libs_path + "\\" + u"HCNetSDKCom\\HCPreview.dll")
    CHCNetSDK = ctypes.windll.LoadLibrary(libs_path + "\\" + u"HCNetSDK.dll")

elif sys.platform.startswith('linux'):
    # CHCNetSDK = ctypes.cdll.LoadLibrary(u"/home/chenyiru/intelligenteventtest/libs/HCNetSDK/libhcnetsdk.so")
    # struComPath = HikSdkStruct.NET_DVR_LOCAL_SDK_PATH()
    # struComPath.sPath = b"/home/chenyiru/intelligenteventtest/libs/HCNetSDK"
    # CHCNetSDK.NET_DVR_SetSDKInitCfg(2, ctypes.pointer(struComPath))

    CHCNetSDK = ctypes.cdll.LoadLibrary("libhcnetsdk.so")
    struComPath = HikSdkStruct.NET_DVR_LOCAL_SDK_PATH()
    struComPath.sPath = b"/home/atserver/work/ATServer/lib/HCNetSDK/lib"
    CHCNetSDK.NET_DVR_SetSDKInitCfg(2, ctypes.pointer(struComPath))
CHCNetSDK.NET_DVR_Init()
dwVersion = CHCNetSDK.NET_DVR_GetSDKBuildVersion()
print(f'hik sdk ver:{dwVersion}')
print("HCNetSDK V%d.%d.%d.%d" % (
(0xff000000 & dwVersion) >> 24, (0x00ff0000 & dwVersion) >> 16, (0x0000ff00 & dwVersion) >> 8,
(0x000000ff & dwVersion)))

all_alarm_info_list = []
alarm_info_list_limit = 1000000
received_alarm_info_count = 0
CUSTOM_ALARM_TYPE = 0   # 0代表按照默认规则解析（当前回调逻辑），1代表基于输入的规则解析
CUSTOM_ALARM_RULE = None  # 保存用户输入的规则

def memcopy(dst, src, data_len) -> None:
    '''将数据写入指定内存地址中
        参数：
            dst: 待写入的内存地址
            src_data: 原内存地址, 或待写入的字符串
            data_len: 写入长度
        返回值：无
    '''

    if type(src) == type(''):
        src = src.encode()

    if sys.platform.startswith('win32') or sys.platform.startswith('win64'):
        cdll.msvcrt.memcpy(dst, src, data_len)
    elif sys.platform.startswith('linux'):
        # linux上用cdll.msvcrt.memcpy会报OSError: msvcrt: cannot open shared object file: No such file or directory, 故需要特殊处理
        dll = ctypes.CDLL('libc.so.6')
        dll.memcpy.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_int32]
        dll.memcpy(dst, src, data_len)
    # print('dst text=',ctypes.string_at(dst, data_len))


def _limit_list_append_Alarm(list_info, lcmd, struInfo) -> None:
    """
    把每次捕获的报警信息结构体添加到列表中
    参数:
        list_info:要添加的列表,一般均是传入all_alarm_info_list
        lcmd:报警的类型,一般是传入回调的lCommand
        struInfo:报警的NET_DVR_ALARMER结构体,一般是传入回调的pAlarmer中的数据
    """
    print(f'----_limit_list_append_Alarm---lcmd={lcmd}')
    while len(list_info) >= alarm_info_list_limit:
        print(r"*WARN* The number of alarm reach the threshold!")
        list_info.pop(0)
    global received_alarm_info_count
    received_alarm_info_count += 1
    temp_dict = {
        "CountNo": received_alarm_info_count,
        "Time": time.strftime("%Y-%m-%d %H:%M:%S"),
        # 截去前6字节后的字符串作为类型描述，
        # 以场景变更报警为例，则为"DVR_SCENECHANGE_DETECTION_RESULT"
        "Type": command_alarminfo_map[lcmd][6:],
        "Info": {}
    }
    print(f'temp_dict={temp_dict}')
    if struInfo.byUserIDValid:
        temp_dict["UserID"] = struInfo.lUserID
    if struInfo.bySerialValid:
        temp_dict["SerialNumber"] = utils.gbk_cbytearray_to_unicode(struInfo.sSerialNumber)
    if struInfo.byVersionValid:
        main_version = str((struInfo.dwDeviceVersion >> 24) & 0xff)
        sub_version = str((struInfo.dwDeviceVersion >> 16) & 0xff)
        fix_version = str(struInfo.dwDeviceVersion & 0xffff)
        # V3.0以上版本支持的设备最高8位为主版本号，次高8位为次版本号，低16位为修复版本号
        # V3.0以下版本支持的设备高16位表示主版本，低16位表示次版本
        # 此处简单判断为：最高8位全0则认为是V3.0以下版本（一般V3.0以下版本的主版本号也不会超过256）
        temp_dict["DeviceVersion"] = ".".join(
            [main_version, sub_version, fix_version]) if main_version != "0" else ".".join([sub_version, fix_version])
    if struInfo.byDeviceNameValid:
        temp_dict["DeviceName"] = struInfo.sDeviceName.decode()
    if struInfo.byMacAddrValid:
        temp_dict["MacAddr"] = utils.byte_array_to_mac_string(struInfo.byMacAddr)
    if struInfo.byLinkPortValid:
        temp_dict["LinkPort"] = struInfo.wLinkPort
    if struInfo.byDeviceIPValid:
        temp_dict["DeviceIP"] = struInfo.sDeviceIP.decode()
    if struInfo.bySocketIPValid:
        temp_dict["SocketIP"] = struInfo.sSocketIP.decode()
    temp_dict["IpProtocol"] = struInfo.byIpProtocol
    # IP_Protocol.get(struInfo.byIpProtocol, struInfo.byIpProtocol)
    list_info.append(temp_dict)


def _limit_list_append_Alarm_aiop(list_info, lcmd, struInfo):
    """
    把每次捕获的报警信息结构体添加到列表中
    参数:
        list_info:要添加的列表,一般均是传入all_alarm_info_list
        lcmd:报警的类型,一般是传入回调的lCommand
        struInfo:报警的NET_DVR_ALARMER结构体,一般是传入回调的pAlarmer中的数据
    """
    # print(list_info)
    # print(struInfo.dwChannel)
    # print(struInfo.pBufferAIOPData)
    print(f'----_limit_list_append_Alarm---lcmd={lcmd}')
    while len(list_info) >= alarm_info_list_limit:
        print(r"*WARN* The number of alarm reach the threshold!")
        list_info.pop(0)
    global received_alarm_info_count
    received_alarm_info_count += 1
    temp_dict = {
        "CountNo": received_alarm_info_count,
        "Time": time.strftime("%Y-%m-%d %H:%M:%S"),
        # 截去前6字节后的字符串作为类型描述，
        # 以场景变更报警为例，则为"DVR_SCENECHANGE_DETECTION_RESULT"
        "Type": command_alarminfo_map_1[lcmd][6:],
        "Info": {}
    }
    print(f'temp_dict={temp_dict}')
    if struInfo.byUserIDValid:
        temp_dict["UserID"] = struInfo.lUserID
    if struInfo.bySerialValid:
        temp_dict["SerialNumber"] = utils.gbk_cbytearray_to_unicode(struInfo.sSerialNumber)
    if struInfo.byVersionValid:
        main_version = str((struInfo.dwDeviceVersion >> 24) & 0xff)
        sub_version = str((struInfo.dwDeviceVersion >> 16) & 0xff)
        fix_version = str(struInfo.dwDeviceVersion & 0xffff)
        # V3.0以上版本支持的设备最高8位为主版本号，次高8位为次版本号，低16位为修复版本号
        # V3.0以下版本支持的设备高16位表示主版本，低16位表示次版本
        # 此处简单判断为：最高8位全0则认为是V3.0以下版本（一般V3.0以下版本的主版本号也不会超过256）
        temp_dict["DeviceVersion"] = ".".join(
            [main_version, sub_version, fix_version]) if main_version != "0" else ".".join([sub_version, fix_version])
    if struInfo.byDeviceNameValid:
        temp_dict["DeviceName"] = struInfo.sDeviceName.decode()
    if struInfo.byMacAddrValid:
        temp_dict["MacAddr"] = utils.byte_array_to_mac_string(struInfo.byMacAddr)
    if struInfo.byLinkPortValid:
        temp_dict["LinkPort"] = struInfo.wLinkPort
    if struInfo.byDeviceIPValid:
        temp_dict["DeviceIP"] = struInfo.sDeviceIP.decode()
    if struInfo.bySocketIPValid:
        temp_dict["SocketIP"] = struInfo.sSocketIP.decode()
    temp_dict["IpProtocol"] = struInfo.byIpProtocol
    # IP_Protocol.get(struInfo.byIpProtocol, struInfo.byIpProtocol)
    list_info.append(temp_dict)


def _limit_list_append_Alarm_ex(list_info, lcmd, struInfo):
    """
    把每次捕获的报警信息结构体添加到列表中
    参数:
        list_info:要添加的列表,一般均是传入all_alarm_info_list
        lcmd:报警的类型,一般是传入回调的lCommand
        struInfo:报警的NET_DVR_ALARMER结构体,一般是传入回调的pAlarmer中的数据
    """
    while len(list_info) >= alarm_info_list_limit:
        print(r"*WARN* The number of alarm reach the threshold!")
        list_info.pop(0)
    global received_alarm_info_count
    received_alarm_info_count += 1
    temp_dict = {
        "CountNo": received_alarm_info_count,
        "Time": time.strftime("%Y-%m-%d %H:%M:%S"),
        # 截去前6字节后的字符串作为类型描述，
        # 以场景变更报警为例，则为"DVR_SCENECHANGE_DETECTION_RESULT"
        "Type": 'COMM_VCA_ALARM',
        "Info": {}
    }
    if struInfo.byUserIDValid:
        temp_dict["UserID"] = struInfo.lUserID
    if struInfo.bySerialValid:
        temp_dict["SerialNumber"] = utils.gbk_cbytearray_to_unicode(struInfo.sSerialNumber)

    if struInfo.byVersionValid:
        main_version = str((struInfo.dwDeviceVersion >> 24) & 0xff)
        sub_version = str((struInfo.dwDeviceVersion >> 16) & 0xff)
        fix_version = str(struInfo.dwDeviceVersion & 0xffff)
        # V3.0以上版本支持的设备最高8位为主版本号，次高8位为次版本号，低16位为修复版本号
        # V3.0以下版本支持的设备高16位表示主版本，低16位表示次版本
        # 此处简单判断为：最高8位全0则认为是V3.0以下版本（一般V3.0以下版本的主版本号也不会超过256）
        temp_dict["DeviceVersion"] = ".".join(
            [main_version, sub_version, fix_version]) if main_version != "0" else ".".join([sub_version, fix_version])
    if struInfo.byDeviceNameValid:
        temp_dict["DeviceName"] = struInfo.sDeviceName.decode()
    if struInfo.byMacAddrValid:
        temp_dict["MacAddr"] = utils.byte_array_to_mac_string(struInfo.byMacAddr)
    if struInfo.byLinkPortValid:
        temp_dict["LinkPort"] = struInfo.wLinkPort
    if struInfo.byDeviceIPValid:
        temp_dict["DeviceIP"] = struInfo.sDeviceIP.decode()
    if struInfo.bySocketIPValid:
        temp_dict["SocketIP"] = struInfo.sSocketIP.decode()

    IP_Protocol = {
        0: "IPv4",
        1: "IPv6",
    }
    temp_dict["IpProtocol"] = IP_Protocol.get(struInfo.byIpProtocol, struInfo.byIpProtocol)
    list_info.append(temp_dict)


def _limit_list_append_Alarm_0(list_info, lcmd, struInfo):
    """
    把每次捕获的报警信息结构体添加到列表中
    参数:
        list_info:要添加的列表,一般均是传入all_alarm_info_list
        lcmd:报警的类型,一般是传入回调的lCommand
        struInfo:报警的NET_DVR_ALARMER结构体,一般是传入回调的pAlarmer中的数据
    """
    while len(list_info) >= alarm_info_list_limit:
        print(r"*WARN* The number of alarm reach the threshold!")
        list_info.pop(0)
    global received_alarm_info_count
    received_alarm_info_count += 1
    temp_dict = {
        "CountNo": received_alarm_info_count,
        "Time": time.strftime("%Y-%m-%d %H:%M:%S"),
        # 截去前6字节后的字符串作为类型描述，
        # 以场景变更报警为例，则为"DVR_SCENECHANGE_DETECTION_RESULT"
        "Type": 'Heatmap_RESULT',
        "Sub_type": lcmd,
        "Info": {}
    }
    if struInfo.byUserIDValid:
        temp_dict["UserID"] = struInfo.lUserID
    if struInfo.bySerialValid:
        temp_dict["SerialNumber"] = utils.gbk_cbytearray_to_unicode(struInfo.sSerialNumber)
    if struInfo.byVersionValid:
        main_version = str((struInfo.dwDeviceVersion >> 24) & 0xff)
        sub_version = str((struInfo.dwDeviceVersion >> 16) & 0xff)
        fix_version = str(struInfo.dwDeviceVersion & 0xffff)
        # V3.0以上版本支持的设备最高8位为主版本号，次高8位为次版本号，低16位为修复版本号
        # V3.0以下版本支持的设备高16位表示主版本，低16位表示次版本
        # 此处简单判断为：最高8位全0则认为是V3.0以下版本（一般V3.0以下版本的主版本号也不会超过256）
        temp_dict["DeviceVersion"] = ".".join(
            [main_version, sub_version, fix_version]) if main_version != "0" else ".".join([sub_version, fix_version])
    if struInfo.byDeviceNameValid:
        temp_dict["DeviceName"] = struInfo.sDeviceName.decode()

    if struInfo.byMacAddrValid:
        temp_dict["MacAddr"] = utils.byte_array_to_mac_string(struInfo.byMacAddr)
    if struInfo.byLinkPortValid:
        temp_dict["LinkPort"] = struInfo.wLinkPort
    if struInfo.byDeviceIPValid:
        temp_dict["DeviceIP"] = struInfo.sDeviceIP.decode()
    if struInfo.bySocketIPValid:
        temp_dict["SocketIP"] = struInfo.sSocketIP.decode()
    IP_Protocol = {
        0: "IPv4",
        1: "IPv6",
    }
    temp_dict["IpProtocol"] = IP_Protocol.get(struInfo.byIpProtocol, struInfo.byIpProtocol)

    list_info.append(temp_dict)


def _handle_type_to_string(handle_type=None) -> str:
    """
    将SDK中定义的dwHandleType数据转换成字符串
    参数:
        handle_type:dwHandleType数据
        return HandleType_list: str
    """
    HandleType_list = []
    if handle_type & 0x01:
        HandleType_list.append("Monitor")
    if (handle_type >> 1) & 0x01:
        HandleType_list.append("Audio")
    if (handle_type >> 2) & 0x01:
        HandleType_list.append("UploadCenter")
    if (handle_type >> 3) & 0x01:
        HandleType_list.append("Alarmout")
    if (handle_type >> 4) & 0x01:
        HandleType_list.append("Picture")
    if (handle_type >> 5) & 0x01:
        HandleType_list.append("WirelessLight")
    if (handle_type >> 6) & 0x01:
        HandleType_list.append("E-map")
    if (handle_type >> 9) & 0x01:
        HandleType_list.append("UploadFTP")
    return ",".join(HandleType_list)


def _abs_time_to_string(abs_time):
    """
    将SDK中定义的dwAbsTime数据转换成字符串
    参数:
        abs_time:dwAbsTime数据
    """
    # 测试发现有的报警主机该值全0,无法转换成正确的时间
    try:
        if abs_time:
            print(abs_time)
            abs_year = (abs_time >> 26) + 2000
            abs_month = (abs_time >> 22) & 0xf
            abs_day = (abs_time >> 17) & 0x1f
            abs_hour = (abs_time >> 12) & 0x1f
            abs_minute = (abs_time >> 6) & 0x3f
            abs_second = abs_time & 0x3f
            print(f'按sdk手册说明转换时间后{abs_year}-{abs_month}-{abs_day} {abs_hour}:{abs_minute}:{abs_second}')

            # 有些特殊的设备按照上面转换后时间还会有问题，如2031-15-31 31:63:63，需要再换算下
            if abs_second > 59:
                integer = int(abs_second / 60)
                abs_second = int(abs_second % 60)
                abs_minute = abs_minute + integer
            if abs_minute > 59:
                integer = int(abs_minute / 60)
                abs_minute = int(abs_minute % 60)
                abs_hour = abs_hour + integer
            if abs_hour > 23:
                integer = int(abs_hour / 24)
                abs_hour = int(abs_hour % 24)
                abs_day = abs_day + integer
            if abs_month > 12:
                integer = int(abs_month / 12)
                abs_month = int(abs_month % 12)
                abs_year = abs_year + integer
            max_day = 30
            if abs_month == 2:
                if abs_year % 4 == 0:  # 闰年，2月是29天
                    max_day = 29
                else:
                    max_day = 28
            elif abs_month in [1, 3, 5, 7, 8, 10, 12]:
                max_day = 31
            else:
                max_day = 30
            if abs_day > max_day:
                integer = int(abs_day / max_day)
                abs_day = int(abs_day % max_day)
                abs_month = abs_month + integer
            if abs_month > 12:
                integer = int(abs_month / 12)
                abs_month = int(abs_month % 12)
                abs_year = abs_year + integer

            print(f'二次转换后{abs_year}-{abs_month}-{abs_day} {abs_hour}:{abs_minute}:{abs_second}')
            abs_datetime = datetime.datetime(abs_year, abs_month, abs_day, abs_hour, abs_minute, abs_second)
            return abs_datetime.strftime('%Y-%m-%d %H:%M:%S')
        else:
            print('*WARN* The abs_time is invalid, it can not be converted to datetime format!')
            return abs_time
    except Exception as e:
        traceback.print_exc()
        print(f"将SDK中定义的dwAbsTime数据转换成字符串异常:{e}!")
        return abs_time



def _add_vca_dev_info_to_dict(src_stru, dst_dict, describe=""):
    """
    将类型为NET_VCA_DEV_INFO的结构体信息添加到指定的字典中
    参数:
        src_stru:类型为NET_VCA_DEV_INFO的结构体
        dst_dict:目标字典
        describe:描述前缀字符,主要是为了避免字典中已有同名Key的问题
    """
    dst_dict[describe + "DevIPv4"] = src_stru.struDevIP.sIpV4.decode()
    dst_dict[describe + "DevIPv6"] = utils.cbytearray_to_string(src_stru.struDevIP.byIPv6)
    dst_dict[describe + "Port"] = src_stru.wPort
    dst_dict[describe + "Channel"] = src_stru.byChannel & 0xff
    dst_dict[describe + "IvmsChannel"] = src_stru.byIvmsChannel & 0xff


def _add_dvr_AID_info_to_dict(src_stru, dst_dict, describe=""):
    """
    将类型为NET_DVR_AID_INFO的结构体信息添加到指定的字典中
    参数:
        src_stru:类型为NET_DVR_AID_INFO的结构体
        dst_dict:目标字典
        describe:描述前缀字符,主要是为了避免字典中已有同名Key的问题
        ADD BY yanghuanran
    """
    dst_dict[describe + "RuleID"] = src_stru.byRuleID & 0xff
    # dst_dict[describe + "Res1"] = src_stru.byRes1
    dst_dict[describe + "RuleName"] = src_stru.byRuleID & 0xff
    dst_dict[describe + "AIDType"] = HikSdkStruct.AIDType_map.get(src_stru.dwAIDType, src_stru.dwAIDType)
    dst_dict[describe + "SpeedLimit"] = src_stru.bySpeedLimit & 0xff
    dst_dict[describe + "CurrentSpeed"] = src_stru.byCurrentSpeed & 0xff
    dst_dict[describe + "VehicleEnterState"] = src_stru.byVehicleEnterState & 0xff
    # dst_dict[describe + "byRes2"] = src_stru.byRes2


def _picture_buffer_to_string(pic_point, pic_len, file_name=''):
    """
    将指定内存区域的数据存储为jpg图片,并返回图片的完整路径字符串
    参数:
        pic_point:指定内存区域的指针
        pic_len:指定内存区域的长度
    """
    # 以IP+时间+随机6位字符串为图片的名称
    global Picture_PATH
    try:
        print(f"---------------------_picture_buffer_to_string-------------------")
        print(f"pic_point={pic_point},pic_len={pic_len},file_name={file_name}")
        if pic_len == 0:  # 调试
            return
        if file_name == '':
            print('-----------------------------')
            print('all_alarm_info_list[-1]=', all_alarm_info_list[-1])
            if 'targetID' in str(all_alarm_info_list[-1]) or 'TargetID' in all_alarm_info_list[-1][
                'Info']:  # 若存在targetID，则用targetID命名
                if 'targetID' in str(all_alarm_info_list[-1]):
                    if 'CaptureResult' in all_alarm_info_list[-1]['Info']:
                        targetID = str(all_alarm_info_list[-1]['Info']['CaptureResult'][0]['targetID'])
                    elif 'ModelingResult' in all_alarm_info_list[-1]['Info']:
                        targetID = str(all_alarm_info_list[-1]['Info']['ModelingResult'][0]['targetID'])
                    elif 'FaceContrastResult' in all_alarm_info_list[-1]['Info']:
                        targetID = str(all_alarm_info_list[-1]['Info']['FaceContrastResult'][0]['targetID'])
                    else:
                        targetID = ''
                else:
                    targetID = str(all_alarm_info_list[-1]['Info']['TargetID'])
                temp_pic_name = "_".join([all_alarm_info_list[-1].get("DeviceIP", "unknown device"),
                                          'Target' + targetID,
                                          all_alarm_info_list[-1]["Time"].replace(":", "-").replace(" ", "-"),
                                          "".join(random.sample(['z', 'y', 'x', 'w', 'v', 'u', 't', 's',
                                                                 'r', 'q', 'p', 'o', 'n', 'm', 'l', 'k',
                                                                 'j', 'i', 'h', 'g', 'f', 'e', 'd', 'c',
                                                                 'b', 'a'], 6))]) + ".jpg"
                while os.path.isfile(os.path.join(Picture_PATH, temp_pic_name)):  # 若已存在则重新生成一个名称

                    temp_pic_name = "_".join([all_alarm_info_list[-1].get("DeviceIP", "unknown device"),
                                              'Target' + targetID,
                                              all_alarm_info_list[-1]["Time"].replace(":", "-").replace(" ", "-"),
                                              "".join(random.sample(['z', 'y', 'x', 'w', 'v', 'u', 't', 's',
                                                                     'r', 'q', 'p', 'o', 'n', 'm', 'l', 'k',
                                                                     'j', 'i', 'h', 'g', 'f', 'e', 'd', 'c',
                                                                     'b', 'a'], 6))]) + '-' + 'Target' + str(
                        all_alarm_info_list[-1]['Info']['CaptureResult'][0]['targetID']) + ".jpg"

            else:
                temp_pic_name = "_".join([all_alarm_info_list[-1].get("DeviceIP", "unknown device"),
                                          all_alarm_info_list[-1]["Time"].replace(":", "-"),
                                          "".join(random.sample(['z', 'y', 'x', 'w', 'v', 'u', 't', 's',
                                                                 'r', 'q', 'p', 'o', 'n', 'm', 'l', 'k',
                                                                 'j', 'i', 'h', 'g', 'f', 'e', 'd', 'c',
                                                                 'b', 'a'], 6))]) + ".jpg"
                while os.path.isfile(os.path.join(Picture_PATH, temp_pic_name)):  # 若已存在则重新生成一个名称
                    temp_pic_name = "_".join([all_alarm_info_list[-1].get("DeviceIP", "unknown device"),
                                              all_alarm_info_list[-1]["Time"].replace(":", "-").replace(" ", "-"),
                                              "".join(random.sample(['z', 'y', 'x', 'w', 'v', 'u', 't', 's',
                                                                     'r', 'q', 'p', 'o', 'n', 'm', 'l', 'k',
                                                                     'j', 'i', 'h', 'g', 'f', 'e', 'd', 'c',
                                                                     'b', 'a'], 6))]) + ".jpg"

        else:
            temp_pic_name = file_name
        temp_pic_full_name = os.path.join(Picture_PATH, temp_pic_name)
        f = open(temp_pic_full_name, 'wb+')

        print(f"sys.platform={sys.platform}")
        if sys.platform.startswith('win32'):
            class lpBuf(Structure):
                _fields_ = [("value", c_ubyte * pic_len)]

            lp_picture = lpBuf()

            # 使用types.c_void_p处理大指针指
            if isinstance(pic_point, int):
                pic_point = ctypes.c_void_p(pic_point)
            try:
                cdll.msvcrt.memcpy(byref(lp_picture), pic_point, pic_len)
            except OverflowError:
                # 如果仍然失败，尝试使用windll而不是cdll
                ctypes.windll.msvcrt.memcpy(byref(lp_picture), pic_point, pic_len)

            for i in range(3):
                if bytes(lp_picture.value)[0:2] == b'\r\n':  # 若前2个字节为回车换行符则删除
                    try:
                        print('remove 2 bytes')
                        cdll.msvcrt.memcpy(byref(lp_picture), pic_point + 2, pic_len)
                    except OverflowError:
                        # 如果仍然失败，尝试使用windll而不是cdll
                        ctypes.windll.msvcrt.memcpy(byref(lp_picture), pic_point + 2, pic_len)
                else:
                    print('not need remove')
                    break

            # cdll.msvcrt.memcpy(byref(lp_picture), pic_point, pic_len)
            # for i in range(3):
            #     if bytes(lp_picture.value)[0:2] == b'\r\n':  # 若前2个字节为回车换行符则删除
            #         print('remove 2 bytes')
            #         cdll.msvcrt.memcpy(byref(lp_picture), pic_point + 2, pic_len)
            #     else:
            #         print('not need remove')
            #         break

            f.write(lp_picture.value)
        elif sys.platform.startswith('linux'):
            print('pic_point=', pic_point)
            print('pic_len=', pic_len)

            # f = open(file_path, 'wb+')

            class lpBuf(Structure):
                _fields_ = [("value", c_ubyte * pic_len)]

            lp_data = lpBuf()
            # cdll.msvcrt.memcpy(byref(lp_data), data_point, data_len)
            # print(4444444444444)
            memcopy(byref(lp_data), pic_point, pic_len)
            # print(55555555555)
            text = lp_data.value

            # print 'lp_data

            # for i in range(1, pic_len+1):
            #     f.seek(0)
            #     print(i)
            #     print('pic_len=',pic_len)
            #     text = string_at(pic_point, i)
            # for i in range(pic_len-100, pic_len+1):
            #     # print(i+1)
            #     text = string_at(pic_point, i)

            # text = string_at(pic_point, pic_len)
            # print('string_at后')
            # print(text)
            if bytes(text)[0:4] == b'\r\n\r\n':  # 若前四个字节为回车换行符则删除
                print('remove 4 bytes')
                text = string_at(pic_point + 4, pic_len)
            elif bytes(text)[0:2] == b'\r\n':  # 若前2个字节为回车换行符则删除
                print('remove 2 bytes')
                text = string_at(pic_point + 2, pic_len)
            else:
                print('not need remove')
            f.write(text)

            f.close()
        return temp_pic_full_name
    except Exception as e:
        print(traceback.format_exc())
        print(e.args)
        message = 'file operation failed, %s' % e
        raise Exception(message)


MSGCallBack = HikSdkStruct.winfun_ctype(None, HikSdkStruct.LONG, HikSdkStruct.LPNET_DVR_ALARMER, c_void_p,
                                        HikSdkStruct.DWORD, c_void_p)
DECCBFUN = HikSdkStruct.winfun_ctype(c_void_p, c_long, POINTER(c_char), c_long, POINTER(PlayCtrlStruct.FRAME_INFO),
                                     c_long, c_long)
REALDATACALLBACK = HikSdkStruct.winfun_ctype(c_void_p, c_long, c_int, POINTER(c_ubyte), c_int, c_int)


def _point_stru_to_tuple(point_stru):
    """
    将类型为NET_VCA_POLYGON或NET_VCA_LINE的结构体信息转换成元组
    参数:
        point_stru:类型为NET_VCA_POLYGON或NET_VCA_LINE的结构体
    """
    if isinstance(point_stru, HikSdkStruct.NET_VCA_POLYGON):
        return tuple(",".join([str(point_stru.struPos[i].fX), str(point_stru.struPos[i].fY)]) for i in
                     range(point_stru.dwPointNum))
    elif isinstance(point_stru, HikSdkStruct.NET_VCA_LINE):
        return (",".join([str(point_stru.struStart.fX), str(point_stru.struStart.fY)]),
                ",".join([str(point_stru.struEnd.fX), str(point_stru.struEnd.fY)]))
    else:
        raise Exception("Invalid point struct!")


def _add_vca_target_info_to_dict(src_stru, dst_dict, describe="Target"):
    """
    将类型为NET_VCA_TARGET_INFO的结构体信息添加到指定的字典中
    参数:
        src_stru:类型为NET_VCA_TARGET_INFO的结构体
        dst_dict:目标字典
        describe:描述前缀字符,主要是为了避免字典中已有同名Key的问题
    """
    dst_dict[describe + "ID"] = src_stru.dwID
    _add_vca_rect_to_dict(src_stru.struRect, dst_dict, describe)


def _add_vca_rect_to_dict(src_stru, dst_dict, describe="Rect"):
    """
    将类型为NET_VCA_RECT的结构体信息添加到指定的字典中
    参数:
        src_stru:类型为NET_VCA_RECT的结构体
        dst_dict:目标字典
        describe:描述前缀字符,主要是为了避免字典中已有同名Key的问题
    """
    dst_dict[describe + "Origin"] = ",".join([str(src_stru.fX), str(src_stru.fY)])
    dst_dict[describe + "Width"] = src_stru.fWidth
    dst_dict[describe + "Height"] = src_stru.fHeight


command_alarminfo_map = {
    HikSdkStruct.COMM_ALARM: 'HikSdkStruct.LPNET_DVR_ALARMINFO',  # V3.0以下版本支持的设备的报警信息
    HikSdkStruct.COMM_ALARM_RULE: 'HikSdkStruct.LPNET_VCA_RULE_ALARM',  # 行为分析信息
    HikSdkStruct.COMM_ALARM_PDC: 'HikSdkStruct.LPNET_DVR_PDC_ALRAM_INFO',  # 人流量统计报警信息
    HikSdkStruct.COMM_UPLOAD_HEATMAP_RESULT: 'HikSdkStruct.LPNET_DVR_HEATMAP_RESULT',  # 热度图结果上传
    HikSdkStruct.COMM_UPLOAD_HEATMAP_RESULT_PDC: 'HikSdkStruct.LPNET_DVR_HEATMAP_RESULT_PDC',  # 热度图按人数统计数据上传事件
    HikSdkStruct.COMM_ALARM_STORAGE_DETECTION: 'HikSdkStruct.LPNET_DVR_STORAGE_DETECTION_ALARM',
    # HikSdkStruct.COMM_UPLOAD_HEATMAP_RESULT_DURATION: 'HikSdkStruct.NET_DVR_HEATMAP_RESULT',           # 热度图按人员停留时间统计数据上传事件
    # HikSdkStruct.COMM_UPLOAD_HEATMAP_RESULT_INTERSECTION: 'HikSdkStruct.NET_DVR_HEATMAP_RESULT',   # 路口分析热度值结果上传
    HikSdkStruct.COMM_ALARM_ALARMHOST: 'HikSdkStruct.LPNET_DVR_ALARMHOST_ALARMINFO',  # 网络报警主机报警信息
    HikSdkStruct.COMM_ALARM_FACE: 'HikSdkStruct.LPNET_DVR_FACEDETECT_ALARM',  # 人脸检测识别报警信息
    HikSdkStruct.COMM_RULE_INFO_UPLOAD: 'HikSdkStruct.LPNET_DVR_RULE_INFO_ALARM',  # 事件数据信息
    HikSdkStruct.COMM_ALARM_AID: 'HikSdkStruct.LPNET_DVR_AID_ALARM',  # 交通事件报警信息
    HikSdkStruct.COMM_ALARM_TPS: 'HikSdkStruct.LPNET_DVR_TPS_ALARM',  # 交通事件报警信息
    HikSdkStruct.COMM_ALARM_TFS: 'HikSdkStruct.LPNET_DVR_TFS_ALARM',  # 交通事件报警信息
    HikSdkStruct.COMM_ALARM_TPS_V41: 'HikSdkStruct.LPNET_DVR_TPS_ALARM_V41',  # 交通事件报警信息
    HikSdkStruct.COMM_ALARM_AID_V41: 'HikSdkStruct.LPNET_DVR_AID_ALARM_V41',  # 交通参数统计报警信息
    HikSdkStruct.COMM_UPLOAD_FACESNAP_RESULT: 'HikSdkStruct.LPNET_VCA_FACESNAP_RESULT',  # 人脸识别结果信息
    HikSdkStruct.COMM_SENSOR_VALUE_UPLOAD: 'HikSdkStruct.LPNET_DVR_SENSOR_ALARM',  # 模拟量数据实时信息
    HikSdkStruct.COMM_SENSOR_ALARM: 'HikSdkStruct.LPNET_DVR_SENSOR_ALARM',  # 模拟量报警信息
    HikSdkStruct.COMM_SWITCH_ALARM: 'HikSdkStruct.LPNET_DVR_SWITCH_ALARM',  # 开关量报警信息
    HikSdkStruct.COMM_ALARMHOST_EXCEPTION: 'HikSdkStruct.LPNET_DVR_ALARMHOST_EXCEPTION_ALARM',  # 故障报警信息
    HikSdkStruct.COMM_ALARMHOST_SAFETYCABINSTATE: 'HikSdkStruct.LPNET_DVR_ALARMHOST_SAFETYCABINSTATE',  # 防护舱状态信息
    HikSdkStruct.COMM_ALARMHOST_ALARMOUTSTATUS: 'HikSdkStruct.LPNET_DVR_ALARMHOST_ALARMOUTSTATUS',  # 报警输出口或警号状态信息
    HikSdkStruct.COMM_ALARMHOST_CID_ALARM: 'HikSdkStruct.LPNET_DVR_CID_ALARM',  # 报警主机CID报告报警上传
    HikSdkStruct.COMM_ALARMHOST_EXTERNAL_DEVICE_ALARM: 'HikSdkStruct.LPNET_DVR_485_EXTERNAL_DEVICE_ALARMINFO',
    # 报警主机外接设备报警信息
    HikSdkStruct.COMM_SCENECHANGE_DETECTION_UPLOAD: 'HikSdkStruct.LPNET_DVR_SCENECHANGE_DETECTION_RESULT',  # 场景变更报警信息
    HikSdkStruct.COMM_ALARM_AUDIOEXCEPTION: 'HikSdkStruct.LPNET_DVR_AUDIOEXCEPTION_ALARM',  # 声音报警信息
    HikSdkStruct.COMM_ALARM_DEFOCUS: 'HikSdkStruct.LPNET_DVR_DEFOCUS_ALARM',  # 虚焦报警信息
    HikSdkStruct.COMM_TRADEINFO: 'HikSdkStruct.LPNET_DVR_TRADEINFO',  # ATM DVR交易信息
    HikSdkStruct.COMM_UPLOAD_PLATE_RESULT: 'HikSdkStruct.LPNET_DVR_PLATE_RESULT',  # 交通抓拍结果信息
    HikSdkStruct.COMM_IPC_AUXALARM_RESULT: 'HikSdkStruct.LPNET_IPC_AUXALARM_RESULT',  # PIR报警、无线报警、呼救报警信息
    HikSdkStruct.COMM_SNAP_MATCH_ALARM: 'HikSdkStruct.LPNET_VCA_FACESNAP_MATCH_ALARM',  # 黑名单比对结果信息
    HikSdkStruct.COMM_ITS_PLATE_RESULT: 'HikSdkStruct.LPNET_ITS_PLATE_RESULT',  # 交通抓拍终端图片上传
    HikSdkStruct.COMM_ITS_TRAFFIC_COLLECT: 'HikSdkStruct.LPNET_ITS_TRAFFIC_COLLECT',  # 交通统计数据上传
    HikSdkStruct.COMM_ITS_BLACKLIST_ALARM: 'HikSdkStruct.LPNET_ITS_ECT_BLACKLIST',  # 黑名单报警上传
    HikSdkStruct.COMM_ALARM_V30: 'HikSdkStruct.LPNET_DVR_ALARMINFO_V30',
    HikSdkStruct.COMM_ALARM_V40: 'HikSdkStruct.LPNET_DVR_ALARMINFO_V40',  # V3.0以上版本支持的设备的报警信息
    HikSdkStruct.COMM_IPCCFG: 'HikSdkStruct.LPNET_DVR_IPALARMINFO',  # 混合型DVR在IPC接入配置改变时的报警信息
    HikSdkStruct.COMM_IPCCFG_V31: 'HikSdkStruct.LPNET_DVR_IPALARMINFO_V31',  # 混合型DVR在IPC接入配置改变时的报警信息（扩展）
    HikSdkStruct.COMM_ALARM_DEVICE: 'HikSdkStruct.LPNET_DVR_ALARMINFO_DEV',  # 设备报警信息，由于通道值大于256而扩展
    HikSdkStruct.COMM_ALARM_CVR: 'HikSdkStruct.LPNET_DVR_CVR_ALARM',  # CVR外部报警信息
    HikSdkStruct.COMM_ITS_ROAD_EXCEPTION: 'HikSdkStruct.LPNET_ITS_ROADINFO',  # 路口设备异常报警信息
    HikSdkStruct.COMM_ITS_EXTERNAL_CONTROL_ALARM: 'HikSdkStruct.LPNET_DVR_EXTERNAL_CONTROL_ALARM',  # 指示灯外控报警信息
    HikSdkStruct.COMM_SCREEN_ALARM: 'HikSdkStruct.LPNET_DVR_SCREENALARMCFG',  # 多屏控制器上传的报警信息
    HikSdkStruct.COMM_DVCS_STATE_ALARM: 'HikSdkStruct.LPNET_DVR_DVCS_STATE_ALARM',  # 分布式多屏控制器上传报警信息
    HikSdkStruct.COMM_ALARMHOST_DATA_UPLOAD: 'HikSdkStruct.LPNET_DVR_ALARMHOST_DATA_UPLOAD',  # 报警数据上传信息
    HikSdkStruct.COMM_ALARM_ACS: 'HikSdkStruct.LPNET_DVR_ACS_ALARM_INFO',  # 门禁主机报警信息
    # COMM_ID_INFO_ALARM: 'LPNET_DVR_ID_CARD_INFO_ALARM',
    0x5200: 'HikSdkStruct.LPNET_DVR_ID_CARD_INFO_ALARM',
    # COMM_PASSNUM_INFO_ALARM: 'NET_DVR_PASSNUM_INFO_ALARM',
    0x5201: 'HikSdkStruct.NET_DVR_PASSNUM_INFO_ALARM',
    HikSdkStruct.COMM_ALARM_VIDEO_INTERCOM: 'HikSdkStruct.LPNET_DVR_VIDEO_INTERCOM_ALARM',  # 可视对讲报警
    HikSdkStruct.COMM_UPLOAD_VIDEO_INTERCOM_EVENT: 'HikSdkStruct.HikSdkStruct.LPNET_DVR_VIDEO_INTERCOM_EVENT',
    # 可视对讲事件记录
    HikSdkStruct.COMM_CROSSLINE_ALARM: 'LPNET_DVR_CROSSLINE_ALARM',  # 压线报警信息
    HikSdkStruct.COMM_VEHICLE_RECOG_RESULT: 'LPNET_DVR_VEHICLE_RECOG_RESULT',
    HikSdkStruct.COMM_ITS_RADARINFO: 'LPNET_DVR_ALARM_RADARINFO',  # 雷达报警上传
    HikSdkStruct.COMM_ALARM_TPS_REAL_TIME: 'LPNET_DVR_TPS_REAL_TIME_INFO',  # TPS实时过车数据上传
    HikSdkStruct.COMM_ALARM_TPS_STATISTICS: 'HikSdkStruct.LPNET_DVR_TPS_STATISTICS_INFO',  # TPS统计过车数据上传
    # COMM_ALARM_DEVICE_V40:'LPNET_DVR_ALARMINFO_DEV_V40',
    HikSdkStruct.COMM_FIREDETECTION_ALARM: 'HikSdkStruct.LPNET_DVR_FIREDETECTION_ALARM',  # 火点检测报警
    HikSdkStruct.COMM_GISINFO_UPLOAD: 'HikSdkStruct.LPNET_DVR_GIS_UPLOADINFO',  # GIS信息上传功能
    HikSdkStruct.COMM_ALARM_FACE_DETECTION: 'HikSdkStruct.LPNET_DVR_FACE_DETECTION',  # 人脸侦测报警上传
}

command_alarminfo_map_0 = {
    HikSdkStruct.COMM_UPLOAD_HEATMAP_RESULT_INTERSECTION: 'HikSdkStruct.NET_DVR_HEATMAP_RESULT',  # 路口分析热度值结果上传
    HikSdkStruct.COMM_UPLOAD_HEATMAP_RESULT_DURATION: 'HikSdkStruct.NET_DVR_HEATMAP_RESULT',  # 热度图按人员停留时间统计数据上传事件
}

command_alarminfo_map_1 = {
    HikSdkStruct.COMM_UPLOAD_AIOP_VIDEO: "HikSdkStruct.LPNET_AIOP_VIDEO_HEAD",
    # HikSdkStruct.COMM_UPLOAD_AIOP_PICTURE: "HikSdkStruct.LPNET_AIOP_PICTURE_HEAD",
    HikSdkStruct.COMM_UPLOAD_AIOP_POLLING_SNAP: "HikSdkStruct.LPNET_AIOP_POLLING_SNAP_HEAD",
    HikSdkStruct.COMM_UPLOAD_AIOP_POLLING_VIDEO: "HikSdkStruct.LPNET_AIOP_POLLING_VIDEO_HEAD"
}

aiop_eventType_map = {
    HikSdkStruct.COMM_UPLOAD_AIOP_VIDEO: 'AIOP_Video',
    HikSdkStruct.COMM_UPLOAD_AIOP_POLLING_SNAP: 'AIOP_Polling_Snap',
}


def _point_buffer_to_string(point, point_len, file_name=''):
    """
    将指定内存区域的数据写入文件,并返回指定文件的大小
    参数:
        pic_point:指定内存区域的指针
        pic_len:指定内存区域的长度
    """
    # 以IP+时间+随机6位字符串为图片的名称
    try:
        # return '暂不支持';
        if point_len == 0:
            return ''
        if file_name == '':
            temp_file_name = "_".join([all_alarm_info_list[-1].get("DeviceIP", "unknown device"),
                                       all_alarm_info_list[-1]["Time"].replace(":", "-"),
                                       "".join(random.sample(['z', 'y', 'x', 'w', 'v', 'u', 't', 's',
                                                              'r', 'q', 'p', 'o', 'n', 'm', 'l', 'k',
                                                              'j', 'i', 'h', 'g', 'f', 'e', 'd', 'c',
                                                              'b', 'a'], 6))]) + ".txt"
            while os.path.isfile(os.path.join(File_PATH, temp_file_name)):
                temp_file_name = "_".join([all_alarm_info_list[-1].get("DeviceIP", "unknown device"),
                                           all_alarm_info_list[-1]["Time"].replace(":", "-"),
                                           "".join(random.sample(['z', 'y', 'x', 'w', 'v', 'u', 't',
                                                                  's', 'r', 'q', 'p', 'o', 'n', 'm',
                                                                  'l', 'k', 'j', 'i', 'h', 'g', 'f',
                                                                  'e', 'd', 'c', 'b', 'a'], 6))]) + ".txt"
        else:
            temp_file_name = file_name

        temp_file_name = os.path.join(File_PATH, temp_file_name)
        f = open(temp_file_name, 'wb')

        class lpLine(Structure):
            _fields_ = [("value", c_ubyte * point_len)]

        # lp_len = lpLine()

        # cdll.msvcrt.memcpy(byref(lp_len), point, point_len)
        text = string_at(point, point_len)
        # f.write(lp_len.value)
        f.write(text)
        f.close()
        return temp_file_name
    except Exception as e:
        message = 'file operation failed, %s' % e.args
        raise Exception(message)


def g_fMessageCallBack_Alarm(lCommand, pAlarmer, pAlarmInfo, dwBufLen, pUser):
    """
    将报警信息解析后转化为字典,添加到all_alarm_info_list
    """
    print("lCommand", lCommand)
    global CUSTOM_ALARM_TYPE, CUSTOM_ALARM_RULE
    print(f"CUSTOM_ALARM_TYPE={CUSTOM_ALARM_TYPE}, CUSTOM_ALARM_RULE={CUSTOM_ALARM_RULE}")
    if lCommand in command_alarminfo_map:
        struAlarmMsg = cast(pAlarmInfo, eval(command_alarminfo_map[lCommand])).contents
        _limit_list_append_Alarm(all_alarm_info_list, lCommand, pAlarmer.contents)
        alarm_msg = '[%s]Alarm from %s captured, the alarm type is' % (all_alarm_info_list[-1]["Time"],
                                                                       all_alarm_info_list[-1].get("DeviceIP",
                                                                                                   "unknown device"))
        target_dict = all_alarm_info_list[-1]["Info"]
        if lCommand == HikSdkStruct.COMM_SCENECHANGE_DETECTION_UPLOAD:  # 场景变更报警上传
            alarm_msg += ': Scence Change Alarm.'
            print(alarm_msg)
            _add_vca_dev_info_to_dict(struAlarmMsg.struDevInfo, target_dict)
        elif lCommand == HikSdkStruct.COMM_ITS_PLATE_RESULT:
            alarm_msg += ': ITS Alarm result.'  # 道路监控
            print(alarm_msg)
            target_dict["MatchNo"] = struAlarmMsg.dwMatchNo
            target_dict["DriveChan"] = struAlarmMsg.byDriveChan  # 触发车道号
            # 一般情况下车辆类型以NET_ITS_PLATE_RESULT结构体中的byVehicleType字段为准；若该字段为0时，则以NET_DVR_VEHICLE_INFO结构体中的byVehicleType字段为准，此时设备侧可以至少保证给出大车、小车类型。
            target_dict[
                "VehicleType"] = struAlarmMsg.byVehicleType  # 车型识别：0- 未知，1- 客车(大型)，2- 货车(大型)，3- 轿车(小型)，4- 面包车，5- 小货车，6- 行人，9- SUV/MPV，10- 中型客车，11- 机动车，12- 非机动车，13- 小型轿车，14- 微型轿车，15- 皮卡车 （7- 二轮车，8- 三轮车 这两个实际不识别，都识别为12-非机动车）
            print('target_dict["VehicleType"]=struAlarmMsg.byVehicleType=' + str(target_dict["VehicleType"]))
            target_dict["VehicleType_name"] = vehicle_type_dict.get(struAlarmMsg.byVehicleType,
                                                                    str(struAlarmMsg.byVehicleType))
            target_dict["DetSceneID"] = struAlarmMsg.byDetSceneID
            target_dict[
                "VehicleAttribute"] = struAlarmMsg.byVehicleAttribute  # 车辆属性，0表示无附加属性，其他取值按位表示，bit0- 黄标车(类似年检的标志)，bit1- 危险品车辆，值：0- 否，1- 是

            target_dict["AbsTime"] = '%04d-%02d-%02d %02d:%02d:%02d.%d' % (
                struAlarmMsg.struSnapFirstPicTime.wYear,
                struAlarmMsg.struSnapFirstPicTime.byMonth,
                struAlarmMsg.struSnapFirstPicTime.byDay,
                struAlarmMsg.struSnapFirstPicTime.byHour,
                struAlarmMsg.struSnapFirstPicTime.byMinute,
                struAlarmMsg.struSnapFirstPicTime.bySecond,
                struAlarmMsg.struSnapFirstPicTime.wMilliSec)
            target_dict["Channel"] = struAlarmMsg.byChanIndex
            target_dict["ChanIndexEx"] = struAlarmMsg.byChanIndexEx
            target_dict["MonitoringSiteID"] = utils.cbytearray_to_string(struAlarmMsg.byMonitoringSiteID)
            target_dict["DeviceID"] = utils.cbytearray_to_string(struAlarmMsg.byDeviceID)
            target_dict[
                "Direction"] = struAlarmMsg.byDir  # 监测方向：1-上行（反向），2-下行(正向)，3-双向，4-由东向西，5-由南向北，6-由西向东，7-由北向南，8-其它
            target_dict[
                "DetectType"] = struAlarmMsg.byDetectType  # 检测方式：0-车辆检测(不区分具体的车辆检测算法)，1-地感触发，2-视频触发，3-多帧识别，4-雷达触发，5-混行检测
            target_dict["eventType"] = ITS_DetectType_Dict.get(struAlarmMsg.byDetectType, struAlarmMsg.byDetectType)
            target_dict[
                "RelaLaneDirectionType"] = struAlarmMsg.byRelaLaneDirectionType  # 关联车道方向类型，定义详见ITC_RELA_LANE_DIRECTION_TYPE，与关联车道号对应，确保车道唯一性
            target_dict["CarDirectionType"] = struAlarmMsg.byCarDirectionType  # 车辆具体行驶的方向：0- 从上往下，1- 从下往上
            target_dict["YellowLabelCar"] = struAlarmMsg.byYellowLabelCar  #
            target_dict["DangerousVehicles "] = struAlarmMsg.byDangerousVehicles  #
            target_dict["DataType"] = struAlarmMsg.byAlarmDataType  # 报警数据类型：0- 实时数据，1- 历史数据

            # 交通抓拍结果车牌信息结构体NET_DVR_PLATE_INFO。
            target_dict["PlateInfo"] = {}
            target_dict["PlateInfo"][
                "PlateType"] = struAlarmMsg.struPlateInfo.byPlateType  # 车牌类型，取值详见枚举类型：VCA_PLATE_TYPE
            target_dict["PlateInfo"]["Color"] = struAlarmMsg.struPlateInfo.byColor  # 车牌颜色，取值详见枚举类型：VCA_PLATE_COLOR
            target_dict["PlateInfo"]["ColorName"] = plate_color_dict.get(struAlarmMsg.struPlateInfo.byColor,
                                                                         str(struAlarmMsg.struPlateInfo.byColor))
            target_dict["PlateInfo"]["Bright"] = struAlarmMsg.struPlateInfo.byBright
            target_dict["PlateInfo"]["LicenseLen"] = struAlarmMsg.struPlateInfo.byLicenseLen
            # target_dict["License"] = utils.gbk_cbytearray_to_unicode(struAlarmMsg.struPlateInfo.sLicense)    # 车牌号码
            target_dict["PlateInfo"]["License"] = struAlarmMsg.struPlateInfo.sLicense.decode('gbk')  # 车牌号码
            print(target_dict["PlateInfo"]["License"])
            # print(struAlarmMsg.struPlateInfo.sLicense.decode('gbk'))
            target_dict["PlateInfo"][
                "Region"] = struAlarmMsg.struPlateInfo.byRegion  # 区域索引值：0- 保留，1- 欧洲(Europe Region)，2- 俄罗斯(Russian Region)，3- 欧洲&俄罗斯(EU&CIS) ，0xff- 所有
            target_dict["PlateInfo"][
                "Country"] = struAlarmMsg.struPlateInfo.byCountry  # 国家和地区索引值，取值定义详见COUNTRY_INDEX，不支持0xff(全部)
            target_dict["PlateInfo"]["Area"] = struAlarmMsg.struPlateInfo.byArea  # 区域（省份），各国家和地区内部区域枚举，阿联酋参照EMI_AREA
            target_dict["PlateInfo"][
                "EntireBelieve"] = struAlarmMsg.struPlateInfo.byEntireBelieve  # 整个车牌的置信度，取值范围：0~100
            target_dict["PlateInfo"][
                "PlateSize"] = struAlarmMsg.struPlateInfo.byPlateSize  # 车牌尺寸：0- 未知，1- long，2- short(中东车牌使用)
            target_dict["PlateInfo"][
                "PlateCategory"] = struAlarmMsg.struPlateInfo.sPlateCategory  # 车牌附加信息, 即中东车牌中车牌号码旁边的小字信息，(目前只有中东地区支持)
            PlateInfo_XmlLen = struAlarmMsg.struPlateInfo.dwXmlLen
            if PlateInfo_XmlLen and PlateInfo_XmlLen != 0:
                file_name = '%s_%s_%s.txt' % (target_dict["eventType"], target_dict["PlateInfo"]["License"],
                                              datetime.datetime.now().strftime('%Y%m%d%H%M%S'))
                xml_path = _point_buffer_to_string(struAlarmMsg.struPlateInfo.pXmlBuf,
                                                   struAlarmMsg.struPlateInfo.dwXmlLen, file_name)
                target_dict["XmlPath"] = xml_path

            # 车辆信息参数结构体NET_DVR_VEHICLE_INFO
            target_dict["VehicleInfo"] = {}
            target_dict["VehicleInfo"]["Index"] = struAlarmMsg.struVehicleInfo.dwIndex  # 车辆序号
            target_dict["VehicleInfo"][
                "VehicleType"] = struAlarmMsg.struVehicleInfo.byVehicleType  # 车辆类型，0-其他车辆，1-小型车，2-大型车，3- 行人触发，4- 二轮车触发，5- 三轮车触发，6- 机动车触发
            target_dict["VehicleInfo"]["VehicleType_name"] = VehicleInfo_vehicle_type_dict.get(
                struAlarmMsg.struVehicleInfo.byVehicleType,
                str(struAlarmMsg.struVehicleInfo.byVehicleType))  # 车辆类型的英文描述
            print(f'target_dict["VehicleInfo"]["VehicleType"]={target_dict["VehicleInfo"]["VehicleType"]}')
            print(f'target_dict["VehicleInfo"]["VehicleType_name"]={target_dict["VehicleInfo"]["VehicleType_name"]}')
            target_dict["VehicleInfo"]["ColorDepth"] = struAlarmMsg.struVehicleInfo.byColorDepth  # 车身颜色深浅，0-深色，1-浅色
            target_dict["VehicleInfo"][
                "Color"] = struAlarmMsg.struVehicleInfo.byColor  # 车身颜色，0-其他色，1-白色，2-银色，3-灰色，4-黑色，5-红色，6-深蓝，7-蓝色，8-黄色，9-绿色，10-棕色，11-粉色，12-紫色，13-深灰，14-青色，0xff-未进行车身颜色识别
            target_dict["VehicleInfo"]["Speed"] = struAlarmMsg.struVehicleInfo.wSpeed  # 车辆速度，单位km/h
            target_dict["VehicleInfo"][
                "VehicleLogoRecog"] = struAlarmMsg.struVehicleInfo.byVehicleLogoRecog  # 车辆主品牌，定义详见VLR_VEHICLE_CLASS
            target_dict["VehicleInfo"][
                "VehicleSubLogoRecog"] = struAlarmMsg.struVehicleInfo.byVehicleSubLogoRecog  # 车辆子品牌，根据不同的主类型，子品牌取值定义不同
            target_dict["VehicleInfo"][
                "VehicleModel"] = struAlarmMsg.struVehicleInfo.byVehicleModel  # 车辆子品牌年款，根据不同的主类型，子品牌年款取值定义不同

            target_dict["PicNum"] = struAlarmMsg.dwPicNum  # 图片数量（与byGroupNum不同，代表本条信息附带的图片数量）
            print('PicNum=' + str(target_dict["PicNum"]))
            target_dict["ImagePath"] = []
            struPicInfo_num = struAlarmMsg.struPicInfo.__len__()
            print('struPicInfo_num=' + str(struPicInfo_num))

            # 抓拍图片信息结构体 NET_ITS_PICTURE_INFO
            target_dict["PicInfo"] = []
            for i in range(struPicInfo_num):
                # name = 'ImagePath%s' % (i+1)
                if struAlarmMsg.struPicInfo[i].dwDataLen:
                    print(f'struAlarmMsg.struPicInfo[i].byType={struAlarmMsg.struPicInfo[i].byType}')
                    pic_type = str(VehicleInfo_pic_type_dict.get(struAlarmMsg.struPicInfo[i].byType,
                                                                 struAlarmMsg.struPicInfo[i].byType))
                    if target_dict["PlateInfo"]["License"]:
                        file_name = '%s_type[%s]_%s_%s_%s_%s.jpg' % (
                        target_dict["eventType"], target_dict["VehicleInfo"]["VehicleType_name"],
                        target_dict["PlateInfo"]["License"], i + 1, pic_type,
                        datetime.datetime.now().strftime('%Y%m%d%H%M%S'))
                    else:
                        file_name = '%s_type[%s]_%s_%s_%s.jpg' % (
                        target_dict["eventType"], target_dict["VehicleInfo"]["VehicleType_name"], i + 1, pic_type,
                        datetime.datetime.now().strftime('%Y%m%d%H%M%S'))
                    file_name = file_name.replace('/', 'or')
                    # file_name = '%s_%s_%s.jpg' % (target_dict["eventType"],target_dict["PlateInfo"]["License"],datetime.datetime.now().strftime('%Y%m%d%H%M%S'))
                    pic_path = _picture_buffer_to_string(struAlarmMsg.struPicInfo[i].pBuffer,
                                                         struAlarmMsg.struPicInfo[i].dwDataLen, file_name)
                    target_dict["ImagePath"].append(pic_path)
                    PicInfo = {}
                    PicInfo['PicPath'] = pic_path
                    PicInfo['Type'] = struAlarmMsg.struPicInfo[
                        i].byType  # 数据类型：0-车牌图，1- 场景图，2- 合成图，3- 特写图，4- 二值图，5- 码流，6- 人脸子图(主驾驶)，7- 人脸子图(副驾驶)，8- 非机动车，9- 行人，10- 称重原始裸数据，11- 目标图，12- 主驾驶室图，13- 副驾驶室图，14- 人脸图抠小图
                    PicInfo['DataType'] = struAlarmMsg.struPicInfo[
                        i].byDataType  # 0-数据直接上传; 1-云存储服务器URL(3.7Ver)原先的图片数据变成URL数据，图片长度变成URL长度
                    PicInfo['CloseUpType'] = struAlarmMsg.struPicInfo[i].byCloseUpType  # 特写图类型：0- 保留，1- 非机动车，2- 行人
                    PicInfo['PicRecogMode'] = struAlarmMsg.struPicInfo[
                        i].byPicRecogMode  # 图片背向识别：0- 正向车牌识别，1- 背向识别(尾牌识别)
                    # 当byType为1-场景图时，该参数表示车牌位置，用户可根据位置自己截取车牌特写图；
                    # 当byType为8-非机动车，9-行人时，该参数表示人体坐标
                    PicInfo['PlateRect_X'] = struAlarmMsg.struPicInfo[i].struPlateRect.fX
                    PicInfo['PlateRect_Y'] = struAlarmMsg.struPicInfo[i].struPlateRect.fY
                    PicInfo['PlateRect_Width'] = struAlarmMsg.struPicInfo[i].struPlateRect.fWidth
                    PicInfo['PlateRect_Height'] = struAlarmMsg.struPicInfo[i].struPlateRect.fHeight
                    # 牌识区域坐标，当图片类型为12-主驾驶室图13-副驾驶室图是，该坐标为驾驶员坐标。参数中的边界宽fWidth和高fHeight若为0，fX和fY不为0，则(fX,fY)表示牌识的中心点坐标
                    PicInfo['PlateRecgRect_X'] = struAlarmMsg.struPicInfo[i].struPlateRecgRect.fX
                    PicInfo['PlateRecgRect_Y'] = struAlarmMsg.struPicInfo[i].struPlateRecgRect.fY
                    PicInfo['PlateRecgRect_Width'] = struAlarmMsg.struPicInfo[i].struPlateRecgRect.fWidth
                    PicInfo['PlateRecgRect_Height'] = struAlarmMsg.struPicInfo[i].struPlateRecgRect.fHeight
                    PicInfo['AbsTime'] = utils.cbytearray_to_string(struAlarmMsg.struPicInfo[i].byAbsTime)

                    target_dict["PicInfo"].append(PicInfo)

        elif lCommand == HikSdkStruct.COMM_ALARM_RULE:  # 行为分析信息上传(越界、区域入侵等)
            alarm_msg += ': Rule Alarm.'
            print(f"[alarm msg]:{alarm_msg}")
            print(f"[struAlarmMsg]:{struAlarmMsg}")
            print(f"[struAlarmMsg dwRelativeTime]:{struAlarmMsg.dwRelativeTime}")
            print(f"[struAlarmMsg dwAbsTime]:{struAlarmMsg.dwAbsTime}")
            target_dict["RelativeTime"] = struAlarmMsg.dwRelativeTime
            print(f"[HikSdkStruct.COMM_ALARM_RULE dwAbsTime]:{struAlarmMsg.dwAbsTime}")
            target_dict["AbsTime"] = _abs_time_to_string(struAlarmMsg.dwAbsTime)
            _add_vca_dev_info_to_dict(struAlarmMsg.struDevInfo, target_dict)
            target_dict["PicType"] = HikSdkStruct.Intelligent_Picture_Type.get(struAlarmMsg.byPicType,
                                                                               struAlarmMsg.byPicType)
            print('struAlarmMsg.dwAlarmID=%s' % struAlarmMsg.dwAlarmID)
            print('struAlarmMsg.wDevInfoIvmsChannelEx=%s' % struAlarmMsg.wDevInfoIvmsChannelEx)
            _add_vca_target_info_to_dict(struAlarmMsg.struTargetInfo, target_dict)
            # print('target_dict=%s' % str(target_dict))
            print(f'target_dict, struAlarmMsg.dwPicDataLen={struAlarmMsg.dwPicDataLen}')
            if struAlarmMsg.dwPicDataLen:
                print('struAlarmMsg.dwPicDataLen=%s' % struAlarmMsg.dwPicDataLen)
                print('struAlarmMsg.pImage=%s' % struAlarmMsg.pImage)
                target_dict["PicPath"] = _picture_buffer_to_string(struAlarmMsg.pImage, struAlarmMsg.dwPicDataLen)
            target_dict["RuleID"] = struAlarmMsg.struRuleInfo.byRuleID
            print(f'id:{target_dict["RuleID"]}')
            target_dict["RuleName"] = utils.gbk_cbytearray_to_unicode(struAlarmMsg.struRuleInfo.byRuleName)
            # 当两种类型wEventTypeEx和dwEventType均有合法值时，SDK并没有定义到底以哪种生效
            # 目前的做法是：优先以wEventTypeEx生效；如wEventTypeEx找不到定义，则以dwEventTyp生效；如dwEventTyp也找不到定义则为""
            print(f'struAlarmMsg.struRuleInfo.wEventTypeEx={struAlarmMsg.struRuleInfo.wEventTypeEx}')
            print(f'struAlarmMsg.struRuleInfo.dwEventType={struAlarmMsg.struRuleInfo.dwEventType}')
            target_dict["RuleType"] = HikSdkStruct.vca_event_type_map_ex.get(
                struAlarmMsg.struRuleInfo.wEventTypeEx,
                HikSdkStruct.vca_event_type_map.get(struAlarmMsg.struRuleInfo.dwEventType, ""))
            print(f'target_dict["RuleType"]=[{target_dict["RuleType"]}]')
            target_dict["RuleInfo"] = {}
            # 使用两个变量做引用，减少代码输入量...\(╯-╰)/
            short_dict = target_dict["RuleInfo"]
            short_stru = struAlarmMsg.struRuleInfo.uEventParam

            if target_dict["RuleType"] == 'VCA_TRAVERSE_PLANE':  # 穿越警戒面
                short_dict["CrossDirection"] = short_stru.struTraversePlane.dwCrossDirection
                short_dict["Sensitivity"] = short_stru.struTraversePlane.bySensitivity
                short_dict["PlaneHeight"] = short_stru.struTraversePlane.byPlaneHeight
                short_dict["Vertex"] = _point_stru_to_tuple(short_stru.struTraversePlane.struPlaneBottom)
                short_dict["DetectionTarget"] = short_stru.struTraversePlane.byDetectionTarget
                short_dict["DetectionTargetName"] = DetectionTarget.get(short_stru.struTraversePlane.byDetectionTarget,
                                                                        short_stru.struTraversePlane.byDetectionTarget)
            elif target_dict["RuleType"] in ('VCA_ENTER_AREA', 'VCA_EXIT_AREA'):  # 目标进入/离开区域,支持区域规则
                short_dict["Vertex"] = _point_stru_to_tuple(short_stru.struArea.struRegion)
                short_dict["Sensitivity"] = short_stru.struArea.bySensitivity
                short_dict["DetectionTarget"] = short_stru.struArea.byDetectionTarget
                short_dict["DetectionTargetName"] = DetectionTarget.get(short_stru.struArea.byDetectionTarget,
                                                                        short_stru.struArea.byDetectionTarget)

            elif target_dict["RuleType"] == 'VCA_INTRUSION':  # 周界入侵,支持区域规则
                short_dict["Vertex"] = _point_stru_to_tuple(short_stru.struIntrusion.struRegion)
                short_dict["Duration"] = short_stru.struIntrusion.wDuration
                short_dict["Sensitivity"] = short_stru.struIntrusion.bySensitivity
                short_dict["Rate"] = short_stru.struIntrusion.byRate
                short_dict["DetectionTarget"] = short_stru.struIntrusion.byDetectionTarget
                short_dict["DetectionTargetName"] = DetectionTarget.get(short_stru.struIntrusion.byDetectionTarget,
                                                                        short_stru.struIntrusion.byDetectionTarget)
                print(f'888888888888888888888888888888888888byDetectionTarget={short_dict["DetectionTarget"]}')
            elif target_dict["RuleType"] == 'VCA_LOITER':  # 徘徊,支持区域规则
                short_dict["Vertex"] = _point_stru_to_tuple(short_stru.struLoiter.struRegion)
                short_dict["Duration"] = short_stru.struLoiter.wDuration
            elif target_dict["RuleType"] == 'VCA_LEFT_TAKE':  # 物品遗留拿取,支持区域规则
                short_dict["Vertex"] = _point_stru_to_tuple(short_stru.struTakeTeft.struRegion)
                short_dict["Duration"] = short_stru.struTakeTeft.wDuration
            elif target_dict["RuleType"] == 'VCA_PARKING':  # 停车,支持区域规则
                short_dict["Vertex"] = _point_stru_to_tuple(short_stru.struParking.struRegion)
                short_dict["Duration"] = short_stru.struParking.wDuration
            elif target_dict["RuleType"] == 'VCA_RUN':  # 快速移动,支持区域规则
                short_dict["Vertex"] = _point_stru_to_tuple(short_stru.struRun.struRegion)
                short_dict["RunDistance"] = short_stru.struRun.fRunDistance
            elif target_dict["RuleType"] == 'VCA_HIGH_DENSITY':  # 区域内人员聚集,支持区域规则
                short_dict["Vertex"] = _point_stru_to_tuple(short_stru.struHighDensity.struRegion)
                short_dict["Density"] = short_stru.struHighDensity.fDensity
                short_dict["Duration"] = short_stru.struHighDensity.wDuration
            elif target_dict["RuleType"] == 'VCA_VIOLENT_MOTION':  # 剧烈运动检测
                short_dict["Vertex"] = _point_stru_to_tuple(short_stru.struViolentMotion.struRegion)
                short_dict["Sensitivity"] = short_stru.struViolentMotion.bySensitivity
                short_dict["Duration"] = short_stru.struViolentMotion.wDuration
                short_dict["Mode"] = vca_violent_motion_mode.get(short_stru.struViolentMotion.byMode,
                                                                 short_stru.struViolentMotion.byMode)
            elif target_dict["RuleType"] == 'VCA_REACH_HIGHT':  # 攀高检测
                short_dict["Vertex"] = _point_stru_to_tuple(short_stru.struReachHight.struRegion)
                short_dict["Duration"] = short_stru.struReachHight.wDuration
            elif target_dict["RuleType"] in ('VCA_GET_UP', 'VCA_KEY_PERSON_GET_UP'):  # 起身/重点人员起身检测
                short_dict["Vertex"] = _point_stru_to_tuple(short_stru.struGetUp.struRegion)
                short_dict["Duration"] = short_stru.struGetUp.wDuration
                short_dict["Sensitivity"] = short_stru.struGetUp.bySensitivity
                short_dict["Mode"] = vca_get_up_mode.get(short_dict.struGetUp.byMode, short_dict.struGetUp.byMode)
            elif target_dict["RuleType"] == 'VCA_LEFT':  # 物品遗留
                short_dict["Vertex"] = _point_stru_to_tuple(short_stru.struLeft.struRegion)
                short_dict["Duration"] = short_stru.struLeft.wDuration
                short_dict["Sensitivity"] = short_stru.struLeft.bySensitivity
            elif target_dict["RuleType"] == 'VCA_TAKE':  # 物品拿取
                short_dict["Vertex"] = _point_stru_to_tuple(short_stru.struTake.struRegion)
                short_dict["Duration"] = short_stru.struTake.wDuration
                short_dict["Sensitivity"] = short_stru.struTake.bySensitivity
            elif target_dict["RuleType"] == 'VCA_LEAVE_POSITION':  # 离岗
                short_dict["Vertex"] = _point_stru_to_tuple(short_stru.struLeavePos.struRegion)
                short_dict["LeaveDelay"] = short_stru.struLeavePos.wLeaveDelay
                short_dict["StaticDelay"] = short_stru.struLeavePos.wStaticDelay
                short_dict["Mode"] = vca_leave_position_mode.get(short_dict.struLeavePos.byMode,
                                                                 short_dict.struLeavePos.byMode)
                short_dict["PersonType"] = vca_leave_position_person.get(short_dict.struLeavePos.byPersonType,
                                                                         short_dict.struLeavePos.byPersonType)
            elif target_dict["RuleType"] == 'VCA_TRAIL':  # 尾随
                short_dict["Vertex"] = _point_stru_to_tuple(short_stru.struTrail.struRegion)
                short_dict["Sensitivity"] = short_stru.struTrail.bySensitivity
            elif target_dict["RuleType"] == 'VCA_FALL_DOWN':  # 倒地检测
                short_dict["Vertex"] = _point_stru_to_tuple(short_stru.struFallDown.struRegion)
                short_dict["Sensitivity"] = short_stru.struFallDown.bySensitivity
                short_dict["Duration"] = short_stru.struFallDown.wDuration
            elif target_dict["RuleType"] == 'VCA_AUDIO_ABNORMAL':  # 声强突变检测
                short_dict["Decibel"] = short_stru.struAudioAbnormal.wDecibel
                short_dict["Sensitivity"] = short_stru.struAudioAbnormal.bySensitivity
                short_dict["AudioMode"] = vca_audio_abnormal_mode.get(short_stru.struAudioAbnormal.byAudioMode,
                                                                      short_stru.struAudioAbnormal.byAudioMode)
                short_dict["Enable"] = Enable.get(short_stru.struAudioAbnormal.byEnable,
                                                  short_stru.struAudioAbnormal.byEnable)
                short_dict["Threshold"] = short_stru.struAudioAbnormal.byThreshold
            elif target_dict["RuleType"] == 'VCA_ADV_REACH_HEIGHT':  # 折线攀高
                short_dict["CrossDirection"] = vca_cross_direction.get(short_stru.struAdvReachHeight.dwCrossDirection,
                                                                       short_stru.struAdvReachHeight.dwCrossDirection)
                short_dict["Vertex"] = _point_stru_to_tuple(short_stru.struAdvReachHeight)
            elif target_dict["RuleType"] == 'VCA_TOILET_TARRY':  # 如厕超时
                short_dict["Delay"] = short_stru.struToiletTarry.wDelay
                short_dict["Vertex"] = _point_stru_to_tuple(short_stru.struToiletTarry)
            elif target_dict["RuleType"] == 'VCA_YARD_TARRY':  # 放风场滞留
                short_dict["Delay"] = short_stru.struYardTarry.wDelay
                short_dict["Vertex"] = _point_stru_to_tuple(short_stru.struYardTarry)
            elif target_dict["RuleType"] == 'VCA_ADV_TRAVERSE_PLANE':  # 折线警戒面
                short_dict["CrossDirection"] = vca_cross_direction.get(short_stru.struAdvTraversePlane.dwCrossDirection,
                                                                       short_stru.struAdvTraversePlane.dwCrossDirection)
                short_dict["Sensitivity"] = short_stru.struAdvTraversePlane.bySensitivity
                short_dict["Vertex"] = _point_stru_to_tuple(short_stru.struAdvTraversePlane)
            # elif target_dict["RuleType"] == 'VCA_HUMAN_ENTER':  # 人靠近ATM， 只在ATM_PANEL模式下支持
            # pass
            elif target_dict["RuleType"] == 'VCA_OVER_TIME':  # 操作超时， 只在ATM_PANEL模式下支持
                short_dict["Vertex"] = _point_stru_to_tuple(short_stru.struOvertime.struRegion)
                short_dict["Duration"] = short_stru.struOvertime.wDuration
            elif target_dict["RuleType"] == 'VCA_STICK_UP':  # 贴纸条,支持区域规则
                short_dict["Vertex"] = _point_stru_to_tuple(short_stru.struStickUp.struRegion)
                short_dict["Duration"] = short_stru.struStickUp.wDuration
                short_dict["Sensitivity"] = short_stru.struStickUp.bySensitivity
            elif target_dict["RuleType"] == 'VCA_INSTALL_SCANNER':  # 安装读卡器,支持区域规则
                short_dict["Vertex"] = _point_stru_to_tuple(short_stru.struStickUp.struScanner)
                short_dict["Duration"] = short_stru.struScanner.wDuration
                short_dict["Sensitivity"] = short_stru.struScanner.bySensitivity
            elif target_dict["RuleType"] == 'VCA_EVENT_DURATION':  # 持续报警
                # print('@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@')
                short_dict["RelationEventType"] = short_stru.struDruation.wRelationEventType
                short_dict["RelationEventTypeName"] = DetectionTarget.get(short_stru.struDruation.wRelationEventType,
                                                                          short_stru.struDruation.wRelationEventType)

            else:
                print("Is not support RuleType")
            # print(f'target_dict={target_dict}')
            print(f'all_alarm_info_list[-1]["Info"]={all_alarm_info_list[-1]["Info"]}')
            print('COMM_ALARM_RULE end')

        elif lCommand == HikSdkStruct.COMM_ALARM_PDC:  # 客流量统计报警上传
            alarm_msg += ': PDC Alarm.'
            print(alarm_msg)
            target_dict["eventType"] = 'counting'
            target_dict["Mode"] = Mode.get(struAlarmMsg.byMode, struAlarmMsg.byMode)
            target_dict["AlarmChannel"] = struAlarmMsg.byChannel
            target_dict["Smart"] = Smart.get(struAlarmMsg.bySmart, struAlarmMsg.bySmart)
            _add_vca_dev_info_to_dict(struAlarmMsg.struDevInfo, target_dict)
            target_dict["RelativeTime"] = struAlarmMsg.uStatModeParam.struStatFrame.dwRelativeTime
            target_dict["AbsTime"] = struAlarmMsg.uStatModeParam.struStatFrame.dwAbsTime
            target_dict["Start"] = "%d-%02d-%02d %02d:%02d:%02d" % (
            struAlarmMsg.uStatModeParam.struStatTime.tmStart.dwYear,
            struAlarmMsg.uStatModeParam.struStatTime.tmStart.dwMonth,
            struAlarmMsg.uStatModeParam.struStatTime.tmStart.dwDay,
            struAlarmMsg.uStatModeParam.struStatTime.tmStart.dwHour,
            struAlarmMsg.uStatModeParam.struStatTime.tmStart.dwMinute,
            struAlarmMsg.uStatModeParam.struStatTime.tmStart.dwSecond)
            target_dict["End"] = "%d-%02d-%02d %02d:%02d:%02d" % (struAlarmMsg.uStatModeParam.struStatTime.tmEnd.dwYear,
                                                                  struAlarmMsg.uStatModeParam.struStatTime.tmEnd.dwMonth,
                                                                  struAlarmMsg.uStatModeParam.struStatTime.tmEnd.dwDay,
                                                                  struAlarmMsg.uStatModeParam.struStatTime.tmEnd.dwHour,
                                                                  struAlarmMsg.uStatModeParam.struStatTime.tmEnd.dwMinute,
                                                                  struAlarmMsg.uStatModeParam.struStatTime.tmEnd.dwSecond)
            target_dict["LeaveNum"] = struAlarmMsg.dwLeaveNum
            target_dict["EnterNum"] = struAlarmMsg.dwEnterNum
            target_dict["DuplicatePeople"] = struAlarmMsg.dwDuplicatePeople

            target_dict["BrokenNetHttp"] = Enable.get(
                struAlarmMsg.byBrokenNetHttp, struAlarmMsg.byBrokenNetHttp)
            target_dict["PassingNum"] = int(struAlarmMsg.dwPassingNum)
        elif lCommand == HikSdkStruct.COMM_UPLOAD_FACESNAP_RESULT:  # 人脸识别结果上传
            alarm_msg += ': Face Snap Upload.'
            print(alarm_msg)
            # print('dwSize=',struAlarmMsg.dwSize)
            # print('dwSize2=',sizeof(HikSdkStruct.tagNET_VCA_FACESNAP_RESULT))

            target_dict["eventType"] = 'faceCapture'
            target_dict["AbsTime"] = _abs_time_to_string(struAlarmMsg.dwAbsTime)
            target_dict["RelativeTime"] = struAlarmMsg.dwRelativeTime
            target_dict["FacePicID"] = struAlarmMsg.dwFacePicID
            target_dict["FaceScore"] = struAlarmMsg.dwFaceScore
            _add_vca_target_info_to_dict(struAlarmMsg.struTargetInfo, target_dict)
            _add_vca_rect_to_dict(struAlarmMsg.struRect, target_dict)
            _add_vca_dev_info_to_dict(struAlarmMsg.struDevInfo, target_dict)
            print('struAlarmMsg.dwFacePicLen=' + str(struAlarmMsg.dwFacePicLen))
            if struAlarmMsg.dwFacePicLen:
                print('---------FacePicPath-----------', struAlarmMsg.dwFacePicLen)
                target_dict["FacePicPath"] = _picture_buffer_to_string(struAlarmMsg.pBuffer1, struAlarmMsg.dwFacePicLen,
                                                                       '%s_FacePic[%s].jpg' % (
                                                                       all_alarm_info_list[-1].get("DeviceIP",
                                                                                                   "unknown device"),
                                                                       datetime.datetime.now().strftime(
                                                                           '%Y%m%d%H%M%S%f')))
            print('struAlarmMsg.dwBackgroundPicLen=' + str(struAlarmMsg.dwBackgroundPicLen))
            if struAlarmMsg.dwBackgroundPicLen:
                print('---------BackgroundPicPath-----------', struAlarmMsg.dwBackgroundPicLen)
                target_dict["BackgroundPicPath"] = _picture_buffer_to_string(struAlarmMsg.pBuffer2,
                                                                             struAlarmMsg.dwBackgroundPicLen,
                                                                             '%s_BackgroundPic[%s].jpg' % (
                                                                             all_alarm_info_list[-1].get("DeviceIP",
                                                                                                         "unknown device"),
                                                                             datetime.datetime.now().strftime(
                                                                                 '%Y%m%d%H%M%S%f')))

            target_dict["Smart"] = Smart.get(struAlarmMsg.bySmart, struAlarmMsg.bySmart)
            target_dict["AlarmEndMark"] = AlarmEndMark.get(struAlarmMsg.byAlarmEndMark, struAlarmMsg.byAlarmEndMark)
            target_dict["Age"] = struAlarmMsg.struFeature.byAge
            target_dict["AgeGroup"] = AgeGroupDic.get(struAlarmMsg.struFeature.byAgeGroup,
                                                      struAlarmMsg.struFeature.byAgeGroup)
            target_dict["Sex"] = SexDic.get(struAlarmMsg.struFeature.bySex, struAlarmMsg.struFeature.bySex)
            target_dict["Glass"] = Glass.get(struAlarmMsg.struFeature.byEyeGlass, struAlarmMsg.struFeature.byEyeGlass)
            target_dict["FaceExpression"] = FaceExpression.get(struAlarmMsg.struFeature.byFaceExpression,
                                                               struAlarmMsg.struFeature.byFaceExpression)
            target_dict["Race"] = Race.get(struAlarmMsg.struFeature.byRace, struAlarmMsg.struFeature.byRace)
            target_dict["Beard"] = Beard.get(struAlarmMsg.struFeature.byBeard, struAlarmMsg.struFeature.byBeard)
            target_dict["Hat"] = Hat.get(struAlarmMsg.struFeature.byHat, struAlarmMsg.struFeature.byHat)
            target_dict["Smile"] = Smile.get(struAlarmMsg.struFeature.bySmile, struAlarmMsg.struFeature.bySmile)
            target_dict["Mask"] = FaceMask.get(struAlarmMsg.struFeature.byMask, struAlarmMsg.struFeature.byMask)
            target_dict["StayDuration"] = struAlarmMsg.fStayDuration
            print('断网续传的值=' + str(struAlarmMsg.byBrokenNetHttp))
            target_dict["BrokenNetHttp"] = Enable.get(struAlarmMsg.byBrokenNetHttp, struAlarmMsg.byBrokenNetHttp)
            print('断网续传的值=' + target_dict["BrokenNetHttp"])
            # print(('target_dict=',target_dict))
            if struAlarmMsg.pAddInfoBuffer.dwEventNotificationAlertLen > 0:
                target_dict["JsonPath"] = _picture_buffer_to_string(
                    struAlarmMsg.pAddInfoBuffer.pEventNotificationAlertBuf,
                    struAlarmMsg.pAddInfoBuffer.dwEventNotificationAlertLen, '%s_Json[%s].jpg' % (
                    all_alarm_info_list[-1].get("DeviceIP", "unknown device"),
                    datetime.datetime.now().strftime('%Y%m%d%H%M%S%f')))
            print('struAlarmMsg.dwBackgroundPicLen=' + str(struAlarmMsg.dwBackgroundPicLen))

        elif lCommand == HikSdkStruct.COMM_UPLOAD_HEATMAP_RESULT:  # 热度图结果上传
            _add_vca_dev_info_to_dict(struAlarmMsg.struDevInfo, target_dict)
            target_dict["StartTime"] = "%d-%02d-%02d %02d:%02d:%02d" % (struAlarmMsg.struStartTime.wYear,
                                                                        struAlarmMsg.struStartTime.byMonth,
                                                                        struAlarmMsg.struStartTime.byDay,
                                                                        struAlarmMsg.struStartTime.byHour,
                                                                        struAlarmMsg.struStartTime.byMinute,
                                                                        struAlarmMsg.struStartTime.bySecond)
            target_dict["EndTime"] = "%d-%02d-%02d %02d:%02d:%02d" % (struAlarmMsg.struEndTime.wYear,
                                                                      struAlarmMsg.struEndTime.byMonth,
                                                                      struAlarmMsg.struEndTime.byDay,
                                                                      struAlarmMsg.struEndTime.byHour,
                                                                      struAlarmMsg.struEndTime.byMinute,
                                                                      struAlarmMsg.struEndTime.bySecond)
            target_dict["MaxHeatMapValue"] = struAlarmMsg.dwMaxHeatMapValue
            target_dict["MinHeatMapValue"] = struAlarmMsg.dwMinHeatMapValue
            target_dict["TimeHeatMapValue"] = struAlarmMsg.dwTimeHeatMapValue

            # if struAlarmMsg.wArrayLine > 0:
            #     ilen = struAlarmMsg.wArrayLine * struAlarmMsg.wArrayColumn
            #     target_dict["ILen"] = _point_buffer_to_string(struAlarmMsg.pBuffer, ilen)

            target_dict["DetSceneID"] = struAlarmMsg.byDetSceneID
            alarm_msg += 'Upload Heatmap_RESULT.'
        elif lCommand == HikSdkStruct.COMM_UPLOAD_HEATMAP_RESULT_DURATION:  # 热度图按人员停留时间统计数据上传事件
            _add_vca_dev_info_to_dict(struAlarmMsg.struDevInfo, target_dict)
            target_dict["StartTime"] = "%d-%02d-%02d %02d:%02d:%02d" % (struAlarmMsg.struStartTime.wYear,
                                                                        struAlarmMsg.struStartTime.byMonth,
                                                                        struAlarmMsg.struStartTime.byDay,
                                                                        struAlarmMsg.struStartTime.byHour,
                                                                        struAlarmMsg.struStartTime.byMinute,
                                                                        struAlarmMsg.struStartTime.bySecond)
            target_dict["EndTime"] = "%d-%02d-%02d %02d:%02d:%02d" % (struAlarmMsg.struEndTime.wYear,
                                                                      struAlarmMsg.struEndTime.byMonth,
                                                                      struAlarmMsg.struEndTime.byDay,
                                                                      struAlarmMsg.struEndTime.byHour,
                                                                      struAlarmMsg.struEndTime.byMinute,
                                                                      struAlarmMsg.struEndTime.bySecond)
            target_dict["MaxHeatMapValue"] = struAlarmMsg.dwMaxHeatMapValue
            target_dict["MinHeatMapValue"] = struAlarmMsg.dwMinHeatMapValue
            target_dict["TimeHeatMapValue"] = struAlarmMsg.dwTimeHeatMapValue

            # if struAlarmMsg.wArrayLine > 0:
            #     ilen = struAlarmMsg.wArrayLine * struAlarmMsg.wArrayColumn
            #     target_dict["HeatMapPath"] = _point_buffer_to_string(struAlarmMsg.pBuffer, ilen)

            target_dict["DetSceneID"] = struAlarmMsg.byDetSceneID
            alarm_msg += 'Upload Heatmap_RESULT.'
        elif lCommand == HikSdkStruct.COMM_UPLOAD_HEATMAP_RESULT_INTERSECTION:  # 路口分析事件
            _add_vca_dev_info_to_dict(struAlarmMsg.struDevInfo, target_dict)
            target_dict["StartTime"] = "%d-%02d-%02d %02d:%02d:%02d" % (struAlarmMsg.struStartTime.wYear,
                                                                        struAlarmMsg.struStartTime.byMonth,
                                                                        struAlarmMsg.struStartTime.byDay,
                                                                        struAlarmMsg.struStartTime.byHour,
                                                                        struAlarmMsg.struStartTime.byMinute,
                                                                        struAlarmMsg.struStartTime.bySecond)
            target_dict["EndTime"] = "%d-%02d-%02d %02d:%02d:%02d" % (struAlarmMsg.struEndTime.wYear,
                                                                      struAlarmMsg.struEndTime.byMonth,
                                                                      struAlarmMsg.struEndTime.byDay,
                                                                      struAlarmMsg.struEndTime.byHour,
                                                                      struAlarmMsg.struEndTime.byMinute,
                                                                      struAlarmMsg.struEndTime.bySecond)
            target_dict["MaxHeatMapValue"] = struAlarmMsg.dwMaxHeatMapValue
            target_dict["MinHeatMapValue"] = struAlarmMsg.dwMinHeatMapValue
            target_dict["TimeHeatMapValue"] = struAlarmMsg.dwTimeHeatMapValue

            # if struAlarmMsg.wArrayLine > 0:
            #     ilen = struAlarmMsg.wArrayLine * struAlarmMsg.wArrayColumn
            #     target_dict["HeatMapPath"] = _point_buffer_to_string(struAlarmMsg.pBuffer, ilen)

            target_dict["DetSceneID"] = struAlarmMsg.byDetSceneID
            alarm_msg += 'Upload Heatmap_RESULT.'
        elif lCommand == HikSdkStruct.COMM_UPLOAD_HEATMAP_RESULT_PDC:  # 热度图按人数统计数据上传事件
            _add_vca_dev_info_to_dict(struAlarmMsg.struDevInfo, target_dict)
            target_dict["struStartTime"] = "%d-%02d-%02d %02d:%02d:%02d" % (struAlarmMsg.struStartTime.wYear,
                                                                            struAlarmMsg.struStartTime.byMonth,
                                                                            struAlarmMsg.struStartTime.byDay,
                                                                            struAlarmMsg.struStartTime.byHour,
                                                                            struAlarmMsg.struStartTime.byMinute,
                                                                            struAlarmMsg.struStartTime.bySecond)
            target_dict["struEndTime"] = "%d-%02d-%02d %02d:%02d:%02d" % (struAlarmMsg.struEndTime.wYear,
                                                                          struAlarmMsg.struEndTime.byMonth,
                                                                          struAlarmMsg.struEndTime.byDay,
                                                                          struAlarmMsg.struEndTime.byHour,
                                                                          struAlarmMsg.struEndTime.byMinute,
                                                                          struAlarmMsg.struEndTime.bySecond)
            target_dict["wCurNumber"] = struAlarmMsg.wCurNumber
            target_dict["wLeaveNumber"] = struAlarmMsg.wLeaveNumber
            # struSingleHeatMap[0]:表示按人数统计中的画面中停留人数的热度值
            target_dict["StayHeatMap"] = {}
            target_dict["StayHeatMap"]["MaxHeatMapValue"] = struAlarmMsg.struSingleHeatMap[0].dwMaxHeatMapValue
            target_dict["StayHeatMap"]["MinHeatMapValue"] = struAlarmMsg.struSingleHeatMap[0].dwMinHeatMapValue
            target_dict["StayHeatMap"]["TimeHeatMapValue"] = struAlarmMsg.struSingleHeatMap[0].dwTimeHeatMapValue
            if struAlarmMsg.struSingleHeatMap[0].wArrayLine > 0:
                ilen = struAlarmMsg.struSingleHeatMap[0].wArrayLine * struAlarmMsg.struSingleHeatMap[0].wArrayColumn
                target_dict["StayHeatMap"]["HeatMapPath"] = _point_buffer_to_string(
                    struAlarmMsg.struSingleHeatMap[0].pBuffer, ilen)
            # struSingleHeatMap[1]:表示按人数统计中的画面中离开人数的热度值；
            target_dict["LeaveHeatMap"] = {}
            target_dict["LeaveHeatMap"]["MaxHeatMapValue"] = struAlarmMsg.struSingleHeatMap[1].dwMaxHeatMapValue
            target_dict["LeaveHeatMap"]["MinHeatMapValue"] = struAlarmMsg.struSingleHeatMap[1].dwMinHeatMapValue
            target_dict["LeaveHeatMap"]["TimeHeatMapValue"] = struAlarmMsg.struSingleHeatMap[1].dwTimeHeatMapValue
            if struAlarmMsg.struSingleHeatMap[1].wArrayLine > 0:
                ilen = struAlarmMsg.struSingleHeatMap[1].wArrayLine * struAlarmMsg.struSingleHeatMap[1].wArrayColumn
                target_dict["LeaveHeatMap"]["HeatMapPath"] = _point_buffer_to_string(
                    struAlarmMsg.struSingleHeatMap[1].pBuffer, ilen)

            target_dict["type"] = "Heatmap_RESULT_PDC"
            alarm_msg += 'Upload Heatmap_RESULT_PDC.'
            print('Upload Heatmap_RESULT_PDC')
        elif lCommand == HikSdkStruct.COMM_ALARM_DEFOCUS:  # 虚焦报警上传
            alarm_msg += ': Defocus Alarm.'
            print(alarm_msg)
            _add_vca_dev_info_to_dict(struAlarmMsg.struDevInfo, target_dict)
        elif lCommand == HikSdkStruct.COMM_ALARM:  # V3.0以下版本支持的设备的报警信息上传
            alarm_msg += ': Normal Alarm.'
            print(alarm_msg)
            target_dict["AlarmType"] = HikSdkStruct.AlarmInfoType_map.get(struAlarmMsg.dwAlarmType,
                                                                          struAlarmMsg.dwAlarmType)
            target_dict[
                "AlarmInputNumber"] = struAlarmMsg.dwAlarmInputNumber if struAlarmMsg.dwAlarmInputNumber != 0xffffffff else "Invalid"
            target_dict["AlarmOutputNumber"] = ','.join(
                [str(idx + 1) for idx, val in enumerate(struAlarmMsg.dwAlarmOutputNumber) if val == 1])
            target_dict["AlarmRelateChannel"] = ','.join(
                [str(idx + 1) for idx, val in enumerate(struAlarmMsg.dwAlarmRelateChannel) if val == 1])
            if int(struAlarmMsg.dwAlarmType) in (2, 6, 9, 10, 11):  # 信号丢失、遮挡报警、视频信号异常、录像/抓图异常、智能场景变化的通道号有效
                target_dict["Channel"] = ','.join(
                    [str(idx + 1) for idx, val in enumerate(struAlarmMsg.dwChannel) if val == 1])
            if int(struAlarmMsg.dwAlarmType) in (1, 4, 5):  # 硬盘满、硬盘未格式化、硬盘错的硬盘号有效
                target_dict["DiskNumber"] = ','.join(
                    [str(idx + 1) for idx, val in enumerate(struAlarmMsg.dwDiskNumber) if val == 1])
        elif lCommand == HikSdkStruct.COMM_ALARM_V30:  # V3.0以上版本支持的设备的报警信息上传
            alarm_msg += ': Normal V30 Alarm.'
            print(alarm_msg)
            target_dict["AlarmType"] = HikSdkStruct.AlarmInfoType_map.get(struAlarmMsg.dwAlarmType,
                                                                          struAlarmMsg.dwAlarmType)
            target_dict[
                "AlarmInputNumber"] = struAlarmMsg.dwAlarmInputNumber if struAlarmMsg.dwAlarmInputNumber != 0xffffffff else "Invalid"
            target_dict["AlarmOutputNumber"] = ','.join(
                [str(idx + 1) for idx, val in enumerate(struAlarmMsg.byAlarmOutputNumber) if val == 1])
            target_dict["AlarmRelateChannel"] = ','.join(
                [str(idx + 1) for idx, val in enumerate(struAlarmMsg.byAlarmRelateChannel) if val == 1])
            # if int(struAlarmMsg.dwAlarmType) in (2、3、6、9、10、11、13、15、16):     # 信号丢失、遮挡报警、视频信号异常、录像/抓图异常、智能场景变化的通道号有效
            target_dict["Channel"] = ','.join(
                [str(idx + 1) for idx, val in enumerate(struAlarmMsg.byChannel) if val == 1])
            if int(struAlarmMsg.dwAlarmType) in (1, 4, 5):  # 硬盘满、硬盘未格式化、硬盘错的硬盘号有效
                target_dict["DiskNumber"] = ','.join(
                    [str(idx + 1) for idx, val in enumerate(struAlarmMsg.byDiskNumber) if val == 1])
        elif lCommand == HikSdkStruct.COMM_ALARM_V40:  # V4.0以上版本支持的设备的报警信息上传
            print('V40V40V40V40V40V40V40V40V40V40V40V40V40V40V40V40V40V40V40V40V40V40V40V40V40V40')

            alarm_msg += ': Normal V40 Alarm.'
            print(alarm_msg)

            target_dict["AlarmTime"] = "%04d-%02d-%02d %02d:%02d:%02d" % (
                int(struAlarmMsg.struAlarmFixedHeader.struAlarmTime.wYear),
                int(struAlarmMsg.struAlarmFixedHeader.struAlarmTime.byMonth),
                int(struAlarmMsg.struAlarmFixedHeader.struAlarmTime.byDay),
                int(struAlarmMsg.struAlarmFixedHeader.struAlarmTime.byHour),
                int(struAlarmMsg.struAlarmFixedHeader.struAlarmTime.byMinute),
                int(struAlarmMsg.struAlarmFixedHeader.struAlarmTime.bySecond),
            )

            target_dict["AlarmType"] = HikSdkStruct.AlarmInfoType_map.get(struAlarmMsg.struAlarmFixedHeader.dwAlarmType,
                                                                          struAlarmMsg.struAlarmFixedHeader.dwAlarmType)
            m_uStruAlarm = struAlarmMsg.struAlarmFixedHeader.uStruAlarm

            if struAlarmMsg.struAlarmFixedHeader.dwAlarmType == 3:  # 移动侦测
                print('333333333333333333333333333333333333333333333333333333333333333333333333333333333333333333')
                target_dict["AlarmChanNum"] = m_uStruAlarm.struAlarmChannel.dwAlarmChanNum
                # if m_uStruAlarm.struAlarmChannel.byTarget>0:
                target_dict["Target"] = m_uStruAlarm.struAlarmChannel.byTarget  # 0-不区分识别目标，1-识别目标为人，2-识别目标为车
                Target_dict = {
                    0: 'other',
                    1: 'human',
                    2: 'vehicle',
                }
                target_dict["TargetName"] = Target_dict.get(m_uStruAlarm.struAlarmChannel.byTarget,
                                                            m_uStruAlarm.struAlarmChannel.byTarget)
                target_dict["PicURL"] = m_uStruAlarm.struAlarmChannel.byPicURL
                if m_uStruAlarm.struAlarmChannel.dwPicLen > 0:
                    if 'TargetName' in target_dict:
                        pic_name = '%s_%s_Target[%s]_[%s].jpg' % (
                        all_alarm_info_list[-1].get("DeviceIP", "unknown device"), target_dict["AlarmType"],
                        target_dict["TargetName"], datetime.datetime.now().strftime('%Y%m%d%H%M%S%f'))
                    else:
                        pic_name = '%s_%s_[%s].jpg' % (
                        all_alarm_info_list[-1].get("DeviceIP", "unknown device"), target_dict["AlarmType"],
                        datetime.datetime.now().strftime('%Y%m%d%H%M%S%f'))

                    print(f'pic_name={pic_name}')

                    print(target_dict)
                    pic_name = pic_name.replace(' ', '')

                    target_dict["ImagePath"] = _picture_buffer_to_string(m_uStruAlarm.struAlarmChannel.pDataBuff,
                                                                         m_uStruAlarm.struAlarmChannel.dwPicLen,
                                                                         pic_name)

            # target_dict["AlarmInputNumber"] = struAlarmMsg.dwAlarmInputNumber if struAlarmMsg.dwAlarmInputNumber != 0xffffffff else "Invalid"
            # target_dict["AlarmOutputNumber"] = ','.join([str(idx + 1) for idx, val in enumerate(struAlarmMsg.byAlarmOutputNumber) if val == 1])
            # target_dict["AlarmRelateChannel"] = ','.join([str(idx + 1) for idx, val in enumerate(struAlarmMsg.byAlarmRelateChannel) if val == 1])
            # if int(struAlarmMsg.dwAlarmType) in (2, 6, 9, 10, 11):     # 信号丢失、遮挡报警、视频信号异常、录像/抓图异常、智能场景变化的通道号有效
            #     target_dict["Channel"] = ','.join([str(idx + 1) for idx, val in enumerate(struAlarmMsg.byChannel) if val == 1])
            # if int(struAlarmMsg.dwAlarmType) in (1, 4, 5):             # 硬盘满、硬盘未格式化、硬盘错的硬盘号有效
            #     target_dict["DiskNumber"] = ','.join([str(idx + 1) for idx, val in enumerate(struAlarmMsg.byDiskNumber) if val == 1])

        elif lCommand == HikSdkStruct.COMM_ALARM_ALARMHOST:  # 网络报警主机报警信息
            alarm_msg += ': AlarmHost Alarm.'
            print(alarm_msg)
            target_dict["AlarmInputNumber"] = ','.join(
                [str(idx + 1) for idx, val in enumerate(struAlarmMsg.byAlarmInputNumber) if val == 1])
        elif lCommand == HikSdkStruct.COMM_ALARM_FACE:  # 人脸报警上传
            alarm_msg += ': Face Alarm.'
            print(alarm_msg)
            target_dict["AbsTime"] = _abs_time_to_string(struAlarmMsg.dwAbsTime)
            target_dict["RelativeTime"] = struAlarmMsg.dwRelativeTime
            target_dict["RuleName"] = utils.gbk_cbytearray_to_unicode(struAlarmMsg.byRuleName)
            _add_vca_target_info_to_dict(struAlarmMsg.struTargetInfo, target_dict)
            _add_vca_dev_info_to_dict(struAlarmMsg.struDevInfo, target_dict)
            target_dict["AlarmPicType"] = face_detect_alarm_picture_type.get(struAlarmMsg.byAlarmPicType,
                                                                             struAlarmMsg.byAlarmPicType)
            if struAlarmMsg.dwPicDataLen:
                target_dict["ImagePath"] = _picture_buffer_to_string(struAlarmMsg.pImage, struAlarmMsg.dwPicDataLen)
            if struAlarmMsg.dwFacePicDataLen:
                target_dict["FaceImagePath"] = _picture_buffer_to_string(struAlarmMsg.pFaceImage,
                                                                         struAlarmMsg.dwFacePicDataLen)
        elif lCommand == HikSdkStruct.COMM_ALARM_AUDIOEXCEPTION:  # 音频异常报警信息上传
            alarm_msg += ': Audio Abnormal Alarm.'
            print(alarm_msg)
            target_dict["AlarmType"] = vca_audio_abnormal_type.get(struAlarmMsg.byAlarmType, struAlarmMsg.byAlarmType)
            target_dict["AudioDecibel"] = struAlarmMsg.wAudioDecibel
            _add_vca_dev_info_to_dict(struAlarmMsg.struDevInfo, target_dict)
        elif lCommand in (HikSdkStruct.COMM_SENSOR_VALUE_UPLOAD, HikSdkStruct.COMM_SENSOR_ALARM):  # 模拟量数据实时上传/模拟量报警上传
            alarm_msg += ': AlarmHost Sensor Value/Alarm Upload.'
            print(alarm_msg)
            target_dict["AbsTime"] = _abs_time_to_string(struAlarmMsg.dwAbsTime)
            target_dict["SensorName"] = utils.gbk_cbytearray_to_unicode(struAlarmMsg.byName)
            target_dict["SensorChannel"] = struAlarmMsg.bySensorChannel & 0xff
            target_dict["SensorType"] = vca_sensor_type.get(struAlarmMsg.byType & 0xff, struAlarmMsg.byType & 0xff)
            target_dict["AlarmMode"] = vca_sensor_alarm_mode.get(struAlarmMsg.byAlarmMode & 0xff,
                                                                 struAlarmMsg.byAlarmMode & 0xff)
            target_dict["AlarmType"] = vca_sensor_alarm_type.get(struAlarmMsg.byAlarmType & 0xff,
                                                                 struAlarmMsg.byAlarmType & 0xff)
            target_dict["Value"] = struAlarmMsg.fValue
        elif lCommand == HikSdkStruct.COMM_ALARMHOST_EXTERNAL_DEVICE_ALARM:  # 报警主机外接设备报警上传
            alarm_msg += ': AlarmHost External Device Alarm.'
            print(alarm_msg)
            target_dict["AlarmType"] = external_device_alarm_type.get(struAlarmMsg.byAlarmType,
                                                                      struAlarmMsg.byAlarmType)
            target_dict["AlarmInfo"] = {}
            short_dict = target_dict["AlarmInfo"]
            if target_dict["AlarmType"] == "UPS":
                short_dict["SubType"] = external_device_ups_alarm_type.get(
                    struAlarmMsg.struAlarmInfo.struUPSAlarm.byAlarmType,
                    struAlarmMsg.struAlarmInfo.struUPSAlarm.byAlarmType)
                short_dict["ChanNo"] = struAlarmMsg.struAlarmInfo.struUPSAlarm.byChanNo & 0xff
                short_dict["SlotNo"] = struAlarmMsg.struAlarmInfo.struUPSAlarm.bySlotNo & 0xff
                if struAlarmMsg.struAlarmInfo.struUPSAlarm.byAlarmType in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14):
                    short_dict["AlarmValue"] = float(struAlarmMsg.struAlarmInfo.struUPSAlarm.iAlarmValue) / 10
                elif struAlarmMsg.struAlarmInfo.struUPSAlarm.byAlarmType in (13,):
                    short_dict["AlarmValue"] = struAlarmMsg.struAlarmInfo.struUPSAlarm.iAlarmValue
                else:
                    print("Is not support AlarmType for UPS")
            elif target_dict["AlarmType"] == "SwitchPower":
                short_dict["SubType"] = external_device_switch_power_alarm_type.get(
                    struAlarmMsg.struAlarmInfo.struSwitchPowerAlarm.byAlarmType,
                    struAlarmMsg.struAlarmInfo.struSwitchPowerAlarm.byAlarmType)
                short_dict["ChanNo"] = struAlarmMsg.struAlarmInfo.struSwitchPowerAlarm.byChanNo & 0xff
                short_dict["SlotNo"] = struAlarmMsg.struAlarmInfo.struSwitchPowerAlarm.bySlotNo & 0xff
                if struAlarmMsg.struAlarmInfo.struSwitchPowerAlarm.byAlarmType in (3, 4, 5, 6, 7, 8, 11):
                    short_dict["AlarmValue"] = float(struAlarmMsg.struAlarmInfo.struSwitchPowerAlarm.iAlarmValue) / 10
                else:
                    print("Is not support AlarmType for SwitchPower")
            elif target_dict["AlarmType"] == "GasDetectSystem":
                short_dict["SubType"] = external_device_gas_detect_alarm_type.get(
                    struAlarmMsg.struAlarmInfo.struGasDetectSystemAlarm.byAlarmType,
                    struAlarmMsg.struAlarmInfo.struGasDetectSystemAlarm.byAlarmType)
                short_dict["ChanNo"] = struAlarmMsg.struAlarmInfo.struGasDetectSystemAlarm.byChanNo & 0xff
                short_dict["SlotNo"] = struAlarmMsg.struAlarmInfo.struGasDetectSystemAlarm.bySlotNo & 0xff
                if struAlarmMsg.struAlarmInfo.struGasDetectSystemAlarm.byAlarmType in (2, 3, 4):
                    short_dict["AlarmValue"] = float(
                        struAlarmMsg.struAlarmInfo.struGasDetectSystemAlarm.iAlarmValue) / 10
                elif struAlarmMsg.struAlarmInfo.struGasDetectSystemAlarm.byAlarmType in (1, 5):
                    short_dict["AlarmValue"] = struAlarmMsg.struAlarmInfo.struGasDetectSystemAlarm.iAlarmValue
                else:
                    print("Is not support AlarmType for GasDetectSystem")
            elif target_dict["AlarmType"] == "TemperatureHumiditySensor":
                short_dict["SubType"] = external_device_temp_humidity_sensor_alarm_type.get(
                    struAlarmMsg.struAlarmInfo.struTempHumiditySensorAlarm.byAlarmType,
                    struAlarmMsg.struAlarmInfo.struTempHumiditySensorAlarm.byAlarmType)
                short_dict["ChanNo"] = struAlarmMsg.struAlarmInfo.struTempHumiditySensorAlarm.byChanNo & 0xff
                short_dict["SlotNo"] = struAlarmMsg.struAlarmInfo.struTempHumiditySensorAlarm.bySlotNo & 0xff
                if struAlarmMsg.struAlarmInfo.struTempHumiditySensorAlarm.byAlarmType in (1, 2):
                    short_dict["AlarmValue"] = float(
                        struAlarmMsg.struAlarmInfo.struTempHumiditySensorAlarm.iAlarmValue) / 10
                else:
                    print("Is not support AlarmType for TemperatureHumiditySensor")
            else:
                print("Is not support AlarmType for COMM_ALARMHOST_EXTERNAL_DEVICE_ALARM")
        elif lCommand == HikSdkStruct.COMM_IPC_AUXALARM_RESULT:  # PIR报警、无线报警、呼救报警
            target_dict["Channel"] = struAlarmMsg.dwChannel
            target_dict["AlarmType"] = ipc_aux_alarm_type.get(struAlarmMsg.byAlarmType, struAlarmMsg.byAlarmType)
            target_dict["AlarmInfo"] = {}
            short_dict = target_dict["AlarmInfo"]
            if target_dict["AlarmType"] == "PIR":
                short_dict["AlarmName"] = utils.gbk_cbytearray_to_unicode(
                    struAlarmMsg.struAuxAlarm.struPIRAlarm.byAlarmName)
                short_dict["AlarmHandle"] = alarm_in_handle.get(struAlarmMsg.struAuxAlarm.struPIRAlarm.byAlarmHandle,
                                                                struAlarmMsg.struAuxAlarm.struPIRAlarm.byAlarmHandle)
                short_dict["HandleType"] = _handle_type_to_string(
                    struAlarmMsg.struAuxAlarm.struPIRAlarm.struAlarmHandleType.dwHandleType)
                short_dict["RelAlarmOut"] = ','.join([str(idx + 1) for idx, val in enumerate(
                    struAlarmMsg.struAuxAlarm.struPIRAlarm.struAlarmHandleType.byRelAlarmOut) if val == 1])
                short_dict["RelRecordChan"] = ','.join(
                    [str(idx + 1) for idx, val in enumerate(struAlarmMsg.struAuxAlarm.struPIRAlarm.byRelRecordChan) if
                     val == 1])
            elif target_dict["AlarmType"] == "Wireless":
                short_dict["AlarmName"] = utils.gbk_cbytearray_to_unicode(
                    struAlarmMsg.struAuxAlarm.struWirelessAlarm.byAlarmName)
                short_dict["AlarmHandle"] = alarm_in_handle.get(
                    struAlarmMsg.struAuxAlarm.struWirelessAlarm.byAlarmHandle,
                    struAlarmMsg.struAuxAlarm.struWirelessAlarm.byAlarmHandle)
                short_dict["ID"] = struAlarmMsg.struAuxAlarm.struWirelessAlarm.byID
                short_dict["HandleType"] = _handle_type_to_string(
                    struAlarmMsg.struAuxAlarm.struWirelessAlarm.struAlarmHandleType.dwHandleType)
                short_dict["RelAlarmOut"] = ','.join([str(idx + 1) for idx, val in enumerate(
                    struAlarmMsg.struAuxAlarm.struWirelessAlarm.struAlarmHandleType.byRelAlarmOut) if val == 1])
                short_dict["RelRecordChan"] = ','.join(
                    [str(idx + 1) for idx, val in enumerate(struAlarmMsg.struAuxAlarm.struWirelessAlarm.byRelRecordChan)
                     if val == 1])
            elif target_dict["AlarmType"] == "CallHelp":
                short_dict["AlarmHandle"] = alarm_in_handle.get(
                    struAlarmMsg.struAuxAlarm.struCallHelpAlarm.byAlarmHandle,
                    struAlarmMsg.struAuxAlarm.struCallHelpAlarm.byAlarmHandle)
                short_dict["HandleType"] = _handle_type_to_string(
                    struAlarmMsg.struAuxAlarm.struCallHelpAlarm.struAlarmHandleType.dwHandleType)
                short_dict["RelAlarmOut"] = ','.join([str(idx + 1) for idx, val in enumerate(
                    struAlarmMsg.struAuxAlarm.struCallHelpAlarm.struAlarmHandleType.byRelAlarmOut) if val == 1])
                short_dict["RelRecordChan"] = ','.join(
                    [str(idx + 1) for idx, val in enumerate(struAlarmMsg.struAuxAlarm.struCallHelpAlarm.byRelRecordChan)
                     if val == 1])
            else:
                print("Is not support AlarmType for COMM_IPC_AUXALARM_RESULT")
        elif lCommand == HikSdkStruct.COMM_SWITCH_ALARM:  # 开关量报警上传
            alarm_msg += ': AlarmHost Switch Alarm.'
            print(alarm_msg)
            target_dict["Name"] = utils.gbk_cbytearray_to_unicode(struAlarmMsg.byName)
            target_dict["SwitchChannel"] = struAlarmMsg.wSwitchChannel
            target_dict["AlarmType"] = switch_alarm_type.get(struAlarmMsg.byAlarmType, struAlarmMsg.byAlarmType)
            target_dict["EventType"] = switch_event_type.get(struAlarmMsg.byEventType, struAlarmMsg.byEventType)
            target_dict["RelativeTime"] = struAlarmMsg.dwRelativeTime
            target_dict["OperateTime"] = "%d-%02d-%02d %02d:%02d:%02d" % (struAlarmMsg.struOperateTime.wYear,
                                                                          struAlarmMsg.struOperateTime.byMonth,
                                                                          struAlarmMsg.struOperateTime.byDay,
                                                                          struAlarmMsg.struOperateTime.byHour,
                                                                          struAlarmMsg.struOperateTime.byMinute,
                                                                          struAlarmMsg.struOperateTime.bySecond)
        elif lCommand == HikSdkStruct.COMM_ALARMHOST_EXCEPTION:  # 故障报警信息
            alarm_msg += ': AlarmHost Exception Alarm.'
            print(alarm_msg)
            target_dict["ExceptionType"] = exception_alarm_type.get(struAlarmMsg.dwExceptionType,
                                                                    struAlarmMsg.dwExceptionType)
            target_dict["RelativeTime"] = struAlarmMsg.dwRelativeTime
            target_dict["OperateTime"] = "%d-%02d-%02d %02d:%02d:%02d" % (struAlarmMsg.struOperateTime.wYear,
                                                                          struAlarmMsg.struOperateTime.byMonth,
                                                                          struAlarmMsg.struOperateTime.byDay,
                                                                          struAlarmMsg.struOperateTime.byHour,
                                                                          struAlarmMsg.struOperateTime.byMinute,
                                                                          struAlarmMsg.struOperateTime.bySecond)
        elif lCommand == HikSdkStruct.COMM_ALARMHOST_SAFETYCABINSTATE:  # 防护舱状态上传
            alarm_msg += ': AlarmHost Safetycabin State Alarm.'
            print(alarm_msg)
            target_dict["EnterButton"] = safetycabin_button_type.get(struAlarmMsg.byEnterButton,
                                                                     struAlarmMsg.byEnterButton)
            target_dict["ExitButton"] = safetycabin_button_type.get(struAlarmMsg.byExitButton,
                                                                    struAlarmMsg.byExitButton)
            target_dict["DoorState"] = safetycabin_door_type.get(struAlarmMsg.byDoorState, struAlarmMsg.byDoorState)
            target_dict["LockState"] = safetycabin_lock_type.get(struAlarmMsg.byLockState, struAlarmMsg.byLockState)
            target_dict["UrgencyButton"] = safetycabin_button_type.get(struAlarmMsg.byUrgencyButton,
                                                                       struAlarmMsg.byUrgencyButton)
            target_dict["ManState"] = safetycabin_person_type.get(struAlarmMsg.byManState, struAlarmMsg.byManState)
            target_dict["Abnormal"] = safetycabin_abnormal_type.get(struAlarmMsg.byAbnormal, struAlarmMsg.byAbnormal)
            target_dict["LightState"] = safetycabin_switch_type.get(struAlarmMsg.byLightState,
                                                                    struAlarmMsg.byLightState)
            target_dict["FanState"] = safetycabin_switch_type.get(struAlarmMsg.byFanState, struAlarmMsg.byFanState)
        elif lCommand == HikSdkStruct.COMM_ALARMHOST_ALARMOUTSTATUS:  # 触发器或警号状态信息上传
            alarm_msg += ': AlarmHost Alarmout State Alarm.'
            print(alarm_msg)
            target_dict["Name"] = utils.gbk_cbytearray_to_unicode(struAlarmMsg.byName)
            target_dict["AlarmType"] = alarm_out_type.get(struAlarmMsg.byAlarmType, struAlarmMsg.byAlarmType)
            target_dict["Chan"] = struAlarmMsg.wChan
            target_dict["AlarmStatus"] = alarm_out_state.get(struAlarmMsg.byAlarmStatus, struAlarmMsg.byAlarmStatus)
        elif lCommand == HikSdkStruct.COMM_ALARMHOST_DATA_UPLOAD:  # 报警数据上传信息
            alarm_msg += ': AlarmHost Data Upload.'
            print(alarm_msg)
            if struAlarmMsg.byDataType == 1:
                # 目前SDK只定义了这一种类型，因此未作字典映射，后续SDK扩展了该类型则应该做字典映射
                target_dict["DataType"] = "MonitoringPointUpload"
                target_dict["ChanType"] = chan_type.get(struAlarmMsg.struAlarmData.struPointValue.byChanType,
                                                        struAlarmMsg.struAlarmData.struPointValue.byChanType)
                if target_dict["ChanType"] == "RS485":  # 仅类型为485通道时，槽位号才有意义
                    if struAlarmMsg.struAlarmData.struPointValue.dwSubChanNo != 0xffffffff:
                        target_dict["SubChanNo"] = struAlarmMsg.struAlarmData.struPointValue.dwSubChanNo
                    else:
                        target_dict["SubChanNo"] = "Invalid"
                target_dict["PointType"] = point_type.get(struAlarmMsg.struAlarmData.struPointValue.byPointType,
                                                          struAlarmMsg.struAlarmData.struPointValue.byPointType)
                if struAlarmMsg.struAlarmData.struPointValue.dwChanNo != 0xffffffff:
                    target_dict["ChanNo"] = struAlarmMsg.struAlarmData.struPointValue.dwChanNo
                else:
                    target_dict["ChanNo"] = "Invalid"
                if struAlarmMsg.struAlarmData.struPointValue.dwVariableNo != 0xffffffff:
                    target_dict["VariableNo"] = struAlarmMsg.struAlarmData.struPointValue.dwVariableNo
                else:
                    target_dict["VariableNo"] = "Invalid"
                if struAlarmMsg.struAlarmData.struPointValue.dwPointNo != 0xffffffff:
                    target_dict["PointNo"] = struAlarmMsg.struAlarmData.struPointValue.dwPointNo
                else:
                    target_dict["PointNo"] = "Invalid"
                target_dict["Value"] = float(struAlarmMsg.struAlarmData.struPointValue.iValue) / 1000
            else:
                print("Is not support AlarmType for COMM_ALARMHOST_DATA_UPLOAD")
        elif lCommand == HikSdkStruct.COMM_ALARMHOST_CID_ALARM:  # 报警主机CID报告报警上传
            alarm_msg += ': AlarmHost CID Alarm.'
            print(alarm_msg)
            target_dict["CIDCode"] = utils.gbk_cbytearray_to_unicode(struAlarmMsg.sCIDCode)  # CID事件号
            target_dict["CIDDescribe"] = utils.gbk_cbytearray_to_unicode(struAlarmMsg.sCIDDescribe)  # CID事件名
            target_dict["CenterAccount"] = utils.gbk_cbytearray_to_unicode(struAlarmMsg.sCenterAccount)  # 中心帐号
            target_dict["TriggerTime"] = "%d-%02d-%02d %02d:%02d:%02d" % (struAlarmMsg.struTriggerTime.wYear,
                                                                          struAlarmMsg.struTriggerTime.byMonth,
                                                                          struAlarmMsg.struTriggerTime.byDay,
                                                                          struAlarmMsg.struTriggerTime.byHour,
                                                                          struAlarmMsg.struTriggerTime.byMinute,
                                                                          struAlarmMsg.struTriggerTime.bySecond)
            target_dict["UploadTime"] = "%d-%02d-%02d %02d:%02d:%02d" % (struAlarmMsg.struUploadTime.wYear,
                                                                         struAlarmMsg.struUploadTime.byMonth,
                                                                         struAlarmMsg.struUploadTime.byDay,
                                                                         struAlarmMsg.struUploadTime.byHour,
                                                                         struAlarmMsg.struUploadTime.byMinute,
                                                                         struAlarmMsg.struUploadTime.bySecond)
            target_dict["ReportType"] = report_type.get(struAlarmMsg.byReportType, struAlarmMsg.byReportType)
            target_dict["UserType"] = user_type.get(struAlarmMsg.byUserType, struAlarmMsg.byUserType)
            target_dict["UserName"] = utils.gbk_cbytearray_to_unicode(struAlarmMsg.sUserName)
            target_dict["KeyUserNo"] = struAlarmMsg.wKeyUserNo if struAlarmMsg.wKeyUserNo != 0xffff else "Invalid"
            target_dict["KeypadNo"] = struAlarmMsg.byKeypadNo if struAlarmMsg.byKeypadNo & 0xff != 0xff else "Invalid"
            target_dict["SubSysNo"] = struAlarmMsg.bySubSysNo if struAlarmMsg.bySubSysNo & 0xff != 0xff else "Invalid"
            target_dict["DefenceNo"] = struAlarmMsg.wDefenceNo if struAlarmMsg.wDefenceNo != 0xffff else "Invalid"
            target_dict[
                "VideoChanNo"] = struAlarmMsg.byVideoChanNo if struAlarmMsg.byVideoChanNo & 0xff != 0xff else "Invalid"
            target_dict["DiskNo"] = struAlarmMsg.byDiskNo if struAlarmMsg.byDiskNo & 0xff != 0xff else "Invalid"
            target_dict["ModuleAddr"] = struAlarmMsg.wModuleAddr if struAlarmMsg.wModuleAddr != 0xffff else "Invalid"
        elif lCommand == HikSdkStruct.COMM_SCREEN_ALARM:  # 集中式大屏控制器报警信息上传
            alarm_msg += ': Screen Alarm.'
            print(alarm_msg)
            target_dict["AlarmType"] = screen_alarm_type.get(struAlarmMsg.byAlarmType, struAlarmMsg.byAlarmType)
            target_dict["BoardType"] = screen_board_type.get(struAlarmMsg.byBoardType, struAlarmMsg.byBoardType)
            target_dict["SubException"] = screen_subexception.get(struAlarmMsg.bySubException,
                                                                  struAlarmMsg.bySubException)
            target_dict["StartInputNum"] = struAlarmMsg.wStartInputNum
            target_dict["EndInputNum"] = struAlarmMsg.wEndInputNum
        elif lCommand == HikSdkStruct.COMM_ALARM_ACS:  # 门禁主机报警上传信息
            alarm_msg += ': ACS Alarm.'
            print(alarm_msg)
            if struAlarmMsg.dwMajor in ACS_Major:
                target_dict["Major"] = ACS_Major[struAlarmMsg.dwMajor]
            else:
                target_dict["Major"] = "0x" + "%0x" % (struAlarmMsg.dwMajor)
            if struAlarmMsg.dwMajor == 0x1:
                if struAlarmMsg.dwMinor in ACS_Minor_Alarm:
                    target_dict["Minor"] = ACS_Minor_Alarm[struAlarmMsg.dwMinor]
                else:
                    target_dict["Minor"] = "0x" + "%0x" % (struAlarmMsg.dwMinor)
            elif struAlarmMsg.dwMajor == 0x2:
                if struAlarmMsg.dwMinor in ACS_Minor_Exception:
                    target_dict["Minor"] = ACS_Minor_Exception[struAlarmMsg.dwMinor]
                else:
                    target_dict["Minor"] = "0x" + "%0x" % (struAlarmMsg.dwMinor)
            elif struAlarmMsg.dwMajor == 0x3:
                if struAlarmMsg.dwMinor in ACS_Minor_Operation:
                    target_dict["Minor"] = ACS_Minor_Operation[struAlarmMsg.dwMinor]
                else:
                    target_dict["Minor"] = "0x" + "%0x" % (struAlarmMsg.dwMinor)
            elif struAlarmMsg.dwMajor == 0x5:
                if struAlarmMsg.dwMinor in ACS_Minor_Event:
                    target_dict["Minor"] = ACS_Minor_Event[struAlarmMsg.dwMinor]
                else:
                    target_dict["Minor"] = "0x" + "%0x" % (struAlarmMsg.dwMinor)
            else:
                target_dict["Minor"] = "0x" + "%0x" % (struAlarmMsg.dwMinor)
            target_dict["Time"] = "%04d-%02d-%02d %02d:%02d:%02d" % (struAlarmMsg.struTime.dwYear,
                                                                     struAlarmMsg.struTime.dwMonth,
                                                                     struAlarmMsg.struTime.dwDay,
                                                                     struAlarmMsg.struTime.dwHour,
                                                                     struAlarmMsg.struTime.dwMinute,
                                                                     struAlarmMsg.struTime.dwSecond)
            target_dict["NetUser"] = utils.gbk_cbytearray_to_unicode(struAlarmMsg.sNetUser)
            if struAlarmMsg.dwPicDataLen:
                target_dict["PicData"] = _picture_buffer_to_string(struAlarmMsg.pPicData, struAlarmMsg.dwPicDataLen)
            target_dict["RemoteHostAddr"] = struAlarmMsg.struRemoteHostAddr.sIpV4
            target_dict["CardNo"] = utils.gbk_cbytearray_to_unicode(struAlarmMsg.struAcsEventInfo.byCardNo)
            if struAlarmMsg.struAcsEventInfo.byCardType in ACS_CardType:
                target_dict["CardType"] = ACS_CardType[struAlarmMsg.struAcsEventInfo.byCardType]
            else:
                target_dict["CardType"] = struAlarmMsg.struAcsEventInfo.byCardType
            target_dict["CardReaderNo"] = struAlarmMsg.struAcsEventInfo.dwCardReaderNo
            target_dict["DoorNo"] = struAlarmMsg.struAcsEventInfo.dwDoorNo
            target_dict["VerifyNo"] = struAlarmMsg.struAcsEventInfo.dwVerifyNo
            target_dict["AlarmInNo"] = struAlarmMsg.struAcsEventInfo.dwAlarmInNo
            target_dict["AlarmOutNo"] = struAlarmMsg.struAcsEventInfo.dwAlarmOutNo
            target_dict["CaseSensorNo"] = struAlarmMsg.struAcsEventInfo.dwCaseSensorNo
            target_dict["Rs485No"] = struAlarmMsg.struAcsEventInfo.dwRs485No
            target_dict["MultiCardGroupNo"] = struAlarmMsg.struAcsEventInfo.dwMultiCardGroupNo
        elif lCommand == HikSdkStruct.COMM_ALARM_VIDEO_INTERCOM:
            alarm_msg += ': Alarm video intercom.'
            print(alarm_msg)

            time_string = '%04d-%d-%d %d:%d:%d' % (
                struAlarmMsg.struTime.wYear,
                struAlarmMsg.struTime.byMonth,
                struAlarmMsg.struTime.byDay,
                struAlarmMsg.struTime.byHour,
                struAlarmMsg.struTime.byMinute,
                struAlarmMsg.struTime.bySecond)
            target_dict["Time"] = time_string
            target_dict["DevNumber"] = utils.cbytearray_to_string(struAlarmMsg.byDevNumber)
            if struAlarmMsg.byAlarmType in video_intercom_AlarmInfoType_map:
                AlarmType = video_intercom_AlarmInfoType_map[struAlarmMsg.byAlarmType]
            else:
                AlarmType = struAlarmMsg.byAlarmType
            target_dict["AlarmType"] = AlarmType

            if AlarmType == "defence area alarm":
                alarm_info = struAlarmMsg.uAlarmInfo.struZoneAlarm
                target_dict["ZoneName"] = utils.cbytearray_to_string(alarm_info.byZoneName)
                target_dict["ZoneIndex"] = alarm_info.dwZonendex
                if alarm_info.byZoneType in detector_type:
                    target_dict["ZoneType"] = detector_type[alarm_info.byZoneType]
                else:
                    target_dict["ZoneType"] = alarm_info.byZoneType
        elif lCommand == HikSdkStruct.COMM_UPLOAD_VIDEO_INTERCOM_EVENT:
            alarm_msg += ': Upload video intercom event.'
            print(alarm_msg)

            time_string = '%04d-%d-%d %d:%d:%d' % (
                struAlarmMsg.struTime.wYear,
                struAlarmMsg.struTime.byMonth,
                struAlarmMsg.struTime.byDay,
                struAlarmMsg.struTime.byHour,
                struAlarmMsg.struTime.byMinute,
                struAlarmMsg.struTime.bySecond)
            target_dict["Time"] = time_string
            target_dict["DevNumber"] = utils.cbytearray_to_string(struAlarmMsg.byDevNumber)
            if struAlarmMsg.byAlarmType in video_intercom_event_type:
                target_dict["AlarmType"] = video_intercom_event_type[struAlarmMsg.byAlarmType]
            else:
                target_dict["AlarmType"] = struAlarmMsg.byAlarmType

            event_info = struAlarmMsg.uEventInfo

            if target_dict["AlarmType"] == "unlock record":
                unlock_record = event_info.strUnlockRecord
                if unlock_record.byUnlockType in video_intercom_unlock_type:
                    target_dict["UnlockType"] = video_intercom_unlock_type[unlock_record.byUnlockType]
                else:
                    target_dict["UnlockType"] = unlock_record.byUnlockType
                target_dict["ControlSrc"] = utils.cbytearray_to_string(unlock_record.byControlSrc)
                target_dict["PicDataLen"] = unlock_record.dwPicDataLen
                target_dict["pImage"] = unlock_record.pImage

            elif target_dict["AlarmType"] == "notice return receipt":
                noticedata_receipt = event_info.struNoticedataReceipt
                target_dict["NoticeNumber"] = utils.cbytearray_to_string(noticedata_receipt.byNoticeNumber)
        elif lCommand == HikSdkStruct.COMM_CROSSLINE_ALARM:
            alarm_msg += ': Crossline alarm.'
            print(alarm_msg)
            _add_vca_dev_info_to_dict(struAlarmMsg.struDevInfo, target_dict)
            time_string = '%04d-%d-%d %d:%d:%d' % (
                struAlarmMsg.struTriggerTime.wYear,
                struAlarmMsg.struTriggerTime.byMonth,
                struAlarmMsg.struTriggerTime.byDay,
                struAlarmMsg.struTriggerTime.byHour,
                struAlarmMsg.struTriggerTime.byMinute,
                struAlarmMsg.struTriggerTime.bySecond)
            target_dict["CrosslineTime"] = time_string
            target_dict["CrosslinePlateNo"] = struAlarmMsg.struParkInfo.sPlateNo
            target_dict["CrosslineParkIndex"] = struAlarmMsg.struParkInfo.sParkIndex
        elif lCommand == HikSdkStruct.COMM_ITS_RADARINFO:
            alarm_msg += ': ITS Radarinfo.'
            print(alarm_msg)
            target_dict["RadarTriggerTimeSecond"] = struAlarmMsg.dwRadarTriggerTimeSecond
            target_dict["RadarTriggerTimeMSecond"] = struAlarmMsg.dwRadarTriggerTimeMSecond
            target_dict["RadarVedioTriggerTimeSecond"] = struAlarmMsg.dwVedioTriggerTimeSecond
            target_dict["RadarVedioTriggerTimeMSecond"] = struAlarmMsg.dwVedioTriggerTimeMSecond
            target_dict["RadarVedioRadarDiffTimeMSecond"] = struAlarmMsg.dwVedioRadarDiffTimeMSecond
            target_dict["RadarSpeed"] = struAlarmMsg.dwRadarSpeed
        elif lCommand == HikSdkStruct.COMM_ALARM_TPS_REAL_TIME:
            alarm_msg += ': Alarm TPS Real time.'
            print(alarm_msg)
            time_string = '%04d-%d-%d %d:%d:%d' % (
                struAlarmMsg.struTime.wYear,
                struAlarmMsg.struTime.byMonth,
                struAlarmMsg.struTime.byDay,
                struAlarmMsg.struTime.byHour,
                struAlarmMsg.struTime.byMinute,
                struAlarmMsg.struTime.bySecond)
            target_dict["TPSRealTime"] = time_string
            target_dict["TPSRealChannel"] = struAlarmMsg.dwChan
            target_dict["TPSRealStart"] = struAlarmMsg.struTPSRealTimeInfo.byStart
            target_dict["TPSRealCMD"] = TPSCMD.get(struAlarmMsg.struTPSRealTimeInfo.byCMD,
                                                   struAlarmMsg.struTPSRealTimeInfo.byCMD)
            target_dict["TPSRealDeviceID"] = struAlarmMsg.struTPSRealTimeInfo.wDeviceID
            target_dict["TPSRealDataLen"] = struAlarmMsg.struTPSRealTimeInfo.wDataLen
            target_dict["TPSRealLane"] = struAlarmMsg.struTPSRealTimeInfo.byLane
            target_dict["TPSRealSpeed"] = struAlarmMsg.struTPSRealTimeInfo.bySpeed
            target_dict["TPSRealLaneState"] = LaneState.get(struAlarmMsg.struTPSRealTimeInfo.byLaneState,
                                                            struAlarmMsg.struTPSRealTimeInfo.byLaneState)
            target_dict["TPSRealQueueLen"] = struAlarmMsg.struTPSRealTimeInfo.byQueueLen
        elif lCommand == HikSdkStruct.COMM_ALARM_TPS_STATISTICS:
            alarm_msg += ': Alarm TPS Statistics.'
            print(alarm_msg)
            target_dict["TPSStatisticsChannel"] = struAlarmMsg.dwChan
            struStatistics = struAlarmMsg.struTPSStatisticsInfo
            target_dict["TPSStatisticsStart"] = struStatistics.byStart
            target_dict["TPSStatisticsCMD"] = HikSdkStruct.TPSCMD.get(struStatistics.byCMD, struStatistics.byCMD)
            target_dict["TPSStatisticsDeviceID"] = struStatistics.wDeviceID
            target_dict["TPSStatisticsDataLen"] = struStatistics.wDataLen
            target_dict["TPSStatisticsTotalLaneNum"] = struStatistics.byTotalLaneNum
            target_dict["TPSStatisticsSamplePeriod"] = struStatistics.dwSamplePeriod
            time_string = '%04d-%d-%d %d:%d:%d' % (
                struStatistics.struStartTime.wYear,
                struStatistics.struStartTime.byMonth,
                struStatistics.struStartTime.byDay,
                struStatistics.struStartTime.byHour,
                struStatistics.struStartTime.byMinute,
                struStatistics.struStartTime.bySecond)
            target_dict["TPSStatisticsStartTime"] = time_string
            for i in range(HikSdkStruct.MAX_TPS_RULE):
                struLanecfg = struStatistics.struLaneParam[i]
                sigle_lane_data = {}
                sigle_lane_data["Lane"] = struLanecfg.byLane
                sigle_lane_data["Speed"] = struLanecfg.bySpeed
                sigle_lane_data["LightVehicle"] = struLanecfg.dwLightVehicle
                sigle_lane_data["MidVehicle"] = struLanecfg.dwMidVehicle
                sigle_lane_data["HeavyVehicle"] = struLanecfg.dwHeavyVehicle
                sigle_lane_data["TimeHeadway"] = struLanecfg.dwTimeHeadway
                sigle_lane_data["SpaceHeadway"] = struLanecfg.dwSpaceHeadway
                sigle_lane_data["SpaceOccupyRation"] = struLanecfg.fSpaceOccupyRation
                sigle_lane_data["TimeOccupyRation"] = struLanecfg.fTimeOccupyRation
                target_dict["TPSStatisticsLane_%d" % (i + 1)] = sigle_lane_data
        # elif lCommand == COMM_ID_INFO_ALARM:
        elif lCommand == 0x5200:
            alarm_msg += ': ID_INFO_ALARM.'
            print(alarm_msg)
            time_string = '%04d-%d-%d %d:%d:%d:%d' % (
                struAlarmMsg.struSwipeTime.wYear,
                struAlarmMsg.struSwipeTime.byMonth,
                struAlarmMsg.struSwipeTime.byDay,
                struAlarmMsg.struSwipeTime.byHour,
                struAlarmMsg.struSwipeTime.byMinute,
                struAlarmMsg.struSwipeTime.bySecond,
                struAlarmMsg.struSwipeTime.wMilliSec)
            target_dict['time'] = time_string
            target_dict['Major'] = struAlarmMsg.dwMajor
            target_dict['Minor'] = struAlarmMsg.dwMinor
            target_dict['CardReaderNo'] = struAlarmMsg.dwCardReaderNo
            target_dict['DoorNo'] = struAlarmMsg.dwDoorNo
            target_dict['NetUser'] = utils.gbk_cbytearray_to_unicode(struAlarmMsg.byNetUser)
            target_dict['IpV4'] = struAlarmMsg.struRemoteHostAddr.sIpV4
            target_dict['Name'] = utils.gbk_cbytearray_to_unicode(struAlarmMsg.struIDCardCfg.byName)
            target_dict['Addr'] = utils.gbk_cbytearray_to_unicode(struAlarmMsg.struIDCardCfg.byAddr)
            target_dict['IDNum'] = utils.gbk_cbytearray_to_unicode(struAlarmMsg.struIDCardCfg.byIDNum)
            target_dict['TermOfValidity'] = utils.gbk_cbytearray_to_unicode(struAlarmMsg.struIDCardCfg.byTermOfValidity)
            target_dict['IssuingAuthority'] = utils.gbk_cbytearray_to_unicode(
                struAlarmMsg.struIDCardCfg.byIssuingAuthority)
            birth_string = '%04d-%d-%d' % (
                struAlarmMsg.struIDCardCfg.struBirth.wYear,
                struAlarmMsg.struIDCardCfg.struBirth.byMonth,
                struAlarmMsg.struIDCardCfg.struBirth.byDay)
            target_dict['Birth'] = birth_string
            startdate_string = '%04d-%d-%d' % (
                struAlarmMsg.struIDCardCfg.struStartDate.wYear,
                struAlarmMsg.struIDCardCfg.struStartDate.byMonth,
                struAlarmMsg.struIDCardCfg.struStartDate.byDay)
            target_dict['StartDate'] = startdate_string
            enddate_string = '%04d-%d-%d' % (
                struAlarmMsg.struIDCardCfg.struEndDate.wYear,
                struAlarmMsg.struIDCardCfg.struEndDate.byMonth,
                struAlarmMsg.struIDCardCfg.struEndDate.byDay)
            target_dict['struEndDate'] = enddate_string
            target_dict['Sex'] = SEX[struAlarmMsg.struIDCardCfg.bySex]
            target_dict[
                'Nation'] = struAlarmMsg.struIDCardCfg.byNation  # 民族：1-"汉"，2-"蒙古"，3-"回",4-"藏",5-"维吾尔",6-"苗",7-"彝",8-"壮",9-"布依",10-"朝鲜",11-"满",12-"侗",13-"瑶",14-"白",15-"土家",16-"哈尼",17-"哈萨克",18-"傣",19-"黎",20-"傈僳",21-"佤",22-"畲",23-"高山",24-"拉祜",25-"水",26-"东乡",27-"纳西",28-"景颇",29-"柯尔克孜",30-"土",31-"达斡尔",32-"仫佬",33-"羌",34-"布朗",35-"撒拉",36-"毛南",37-"仡佬",38-"锡伯",39-"阿昌",40-"普米",41-"塔吉克",42-"怒",43-"乌孜别克",44-"俄罗斯",45-"鄂温克",46-"德昂",47-"保安",48-"裕固",49-"京",50-"塔塔尔",51-"独龙",52-"鄂伦春",53-"赫哲",54-"门巴",55-"珞巴",56-"基诺"

        # elif lCommand == COMM_PASSNUM_INFO_ALARM:
        elif lCommand == 0x5201:
            alarm_msg += ': PASSNUM_INFO_ALARM.'
            print(alarm_msg)
            time_string = '%04d-%d-%d %d:%d:%d:%d' % (
                struAlarmMsg.struSwipeTime.wYear,
                struAlarmMsg.struSwipeTime.byMonth,
                struAlarmMsg.struSwipeTime.byDay,
                struAlarmMsg.struSwipeTime.byHour,
                struAlarmMsg.struSwipeTime.byMinute,
                struAlarmMsg.struSwipeTime.bySecond,
                struAlarmMsg.struSwipeTime.wMilliSec)
            target_dict['time'] = time_string
            target_dict['IpV4'] = struAlarmMsg.struRemoteHostAddr.sIpV4
            target_dict['NetUser'] = utils.gbk_cbytearray_to_unicode(struAlarmMsg.byNetUser)
            target_dict['AccessChannel'] = struAlarmMsg.dwAccessChannel
            target_dict['EntryTimes'] = struAlarmMsg.dwEntryTimes
            target_dict['ExitTimes'] = struAlarmMsg.dwExitTimes
            target_dict['TotalTimes'] = struAlarmMsg.dwTotalTimes
        elif lCommand == HikSdkStruct.COMM_GISINFO_UPLOAD:
            alarm_msg += ': Upload GIS info.'
            print(alarm_msg)
            # target_dict['RelativeTime'] = struAlarmMsg.dwRelativeTime
            # target_dict['AbsTime'] = struAlarmMsg.dwAbsTime
            # target_dict['Azimuth'] = struAlarmMsg.fAzimuth
            # target_dict['LatitudeType'] = LatitudeTypes.get(struAlarmMsg.byLatitudeType, struAlarmMsg.byLatitudeType)
            # target_dict['LongitudeType'] = LongitudeTypes.get(struAlarmMsg.byLongitudeType, struAlarmMsg.byLongitudeType)
            # target_dict['HorizontalValue'] = struAlarmMsg.fHorizontalValue
            # target_dict['VerticalValue'] = struAlarmMsg.fVerticalValue
            # target_dict['VisibleRadius'] = struAlarmMsg.fVisibleRadius
            # target_dict['MaxViewRadius'] = struAlarmMsg.fMaxViewRadius
            # target_dict["Latitude"] = str(struAlarmMsg.struLatitude.byMinute) + "," + \
            #     str(struAlarmMsg.struLatitude.fSec) + "," + str(struAlarmMsg.struLatitude.byDegree)
            # target_dict["Longitude"] = str(struAlarmMsg.struLongitude.byMinute) + "," + \
            #     str(struAlarmMsg.struLongitude.fSec) + "," + str(struAlarmMsg.struLongitude.byDegree)
            # target_dict["PtzPosptz"] = str(struAlarmMsg.struPtzPos.wPanPos) + "," + \
            #     str(struAlarmMsg.struPtzPos.wTiltPos) + "," + str(struAlarmMsg.struPtzPos.wZoomPos)
            # target_dict['SensorType'] = SensorType.get(struAlarmMsg.struSensorParam.bySensorType, struAlarmMsg.struSensorParam.bySensorType)
            # target_dict["HorWidth"] = struAlarmMsg.struSensorParam.fHorWidth
            # target_dict["VerWidth"] = struAlarmMsg.struSensorParam.fVerWidth
            # target_dict["Fold"] = struAlarmMsg.struSensorParam.fFold
            # target_dict["DevPort"] = struAlarmMsg.struDevInfo.wPort
            # target_dict["DevChannel"] = struAlarmMsg.struDevInfo.byChannel
            # target_dict["DevIvmsChannel"] = struAlarmMsg.struDevInfo.byIvmsChannel
            # target_dict["DevIPv4"] = struAlarmMsg.struDevInfo.struDevIP.sIpV4
            # target_dict["DevIPv6"] = utils.cbytearray_to_string(struAlarmMsg.struDevInfo.struDevIP.byIPv6)
        elif lCommand == HikSdkStruct.COMM_ALARM_FACE_DETECTION:
            alarm_msg += ': Alarm Face Detection'
            print(alarm_msg)
            target_dict["RelativeTime"] = struAlarmMsg.dwRelativeTime
            target_dict["AbsTime"] = struAlarmMsg.dwAbsTime
            target_dict["BackgroundPicLen"] = struAlarmMsg.dwBackgroundPicLen
            target_dict["FacePicNum"] = struAlarmMsg.byFacePicNum
            _add_vca_dev_info_to_dict(struAlarmMsg.struDevInfo, target_dict)
            face_pic_list = []
            for i in range(struAlarmMsg.byFacePicNum):
                face_pic_list.append('(%s,%s,%s,%s)' % (struAlarmMsg.struFacePic[i].fX,
                                                        struAlarmMsg.struFacePic[i].fY,
                                                        struAlarmMsg.struFacePic[i].fWidth,
                                                        struAlarmMsg.struFacePic[i].fHeight,))
            target_dict["FacePic"] = ';'.join(face_pic_list)
            target_dict["BackgroundPic"] = _picture_buffer_to_string(struAlarmMsg.pBackgroundPicpBuffer,
                                                                     struAlarmMsg.dwBackgroundPicLen)
        elif lCommand == HikSdkStruct.COMM_SNAP_MATCH_ALARM:
            alarm_msg += ': Alarm Snap Match Alarm'
            print(alarm_msg)
            target_dict["eventType"] = 'faceContrast'
            target_dict["AbsTime"] = _abs_time_to_string(struAlarmMsg.struSnapInfo.dwAbsTime)
            print(f'target_dict["AbsTime"]={target_dict["AbsTime"]}')
            target_dict["Similarity"] = struAlarmMsg.fSimilarity
            target_dict["StoragePort"] = struAlarmMsg.wStoragePort
            target_dict["StorageIP"] = struAlarmMsg.sStorageIP.decode('utf-8', 'ignore')
            target_dict["PicTransType"] = struAlarmMsg.byPicTransType  # 图片数据传输方式: 0-二进制；1-url
            target_dict["MatchPicNum"] = struAlarmMsg.byMatchPicNum
            target_dict["BackgroundPicLen"] = struAlarmMsg.dwSnapPicLen
            target_dict["BackgroundPicPath"] = _picture_buffer_to_string(struAlarmMsg.pSnapPicBuffer,
                                                                         struAlarmMsg.dwSnapPicLen,
                                                                         '%s_MatchSnapBackgroundPic[%s].jpg' % (
                                                                         all_alarm_info_list[-1].get("DeviceIP",
                                                                                                     "unknown device"),
                                                                         datetime.datetime.now().strftime(
                                                                             '%Y%m%d%H%M%S%f')))
            _add_vca_rect_to_dict(struAlarmMsg.struRegion, target_dict)
            target_dict["ModelDataLen"] = struAlarmMsg.dwModelDataLen
            target_dict["ModelData"] = string_at(struAlarmMsg.pModelDataBuffer, struAlarmMsg.dwModelDataLen).decode(
                'utf-8', 'ignore')
            # _point_buffer_to_string(struAlarmMsg.pModelDataBuffer, struAlarmMsg.dwModelDataLen,'%s_MatchBlackLisModelData[%s].txt' % (all_alarm_info_list[-1].get("DeviceIP", "unknown device"),datetime.datetime.now().strftime('%Y%m%d%H%M%S%f')))
            target_dict["BrokenNetHttp"] = Enable.get(
                struAlarmMsg.byBrokenNetHttp, struAlarmMsg.byBrokenNetHttp)
            target_dict["ContrastStatus"] = ContrastStatusDic.get(struAlarmMsg.byContrastStatus,
                                                                  struAlarmMsg.byContrastStatus)

            target_dict["Smile"] = Smile.get(struAlarmMsg.bySmile, struAlarmMsg.bySmile)
            target_dict["Mask"] = ContrastMaskDic.get(struAlarmMsg.byMask, struAlarmMsg.byMask)
            # NET_VCA_FACESNAP_INFO_ALARM
            target_dict["RelativeTime"] = struAlarmMsg.struSnapInfo.dwRelativeTime

            target_dict["SnapFacePicID"] = struAlarmMsg.struSnapInfo.dwSnapFacePicID

            _add_vca_dev_info_to_dict(struAlarmMsg.struSnapInfo.struDevInfo, target_dict)
            target_dict["FaceScore"] = struAlarmMsg.struSnapInfo.byFaceScore
            target_dict["AgeGroupNo"] = struAlarmMsg.struSnapInfo.byAgeGroup
            target_dict["AgeGroup"] = AgeGroupDic.get(struAlarmMsg.struSnapInfo.byAgeGroup,
                                                      struAlarmMsg.struSnapInfo.byAgeGroup)
            target_dict["Sex"] = SexDic.get(struAlarmMsg.struSnapInfo.bySex, struAlarmMsg.struSnapInfo.bySex)
            target_dict["Glass"] = ContrastGlassDic.get(struAlarmMsg.struSnapInfo.byGlasses,
                                                        struAlarmMsg.struSnapInfo.byGlasses)
            # target_dict["Sex"] = struAlarmMsg.struSnapInfo.bySex
            # target_dict["Glass"] = struAlarmMsg.struSnapInfo.byGlasses
            target_dict["Age"] = struAlarmMsg.struSnapInfo.byAge
            # target_dict["AgeGroup"] = struAlarmMsg.struSnapInfo.byAgeGroup
            target_dict["FacePicQuality"] = struAlarmMsg.struSnapInfo.byFacePicQuality
            target_dict["UIDLen"] = struAlarmMsg.struSnapInfo.dwUIDLen
            # target_dict["UIDPath"] = _point_buffer_to_string(struAlarmMsg.struSnapInfo.pUIDBuffer , struAlarmMsg.struSnapInfo.dwUIDLen)

            target_dict["SnapFacePicLen"] = struAlarmMsg.struSnapInfo.dwSnapFacePicLen
            target_dict["SnapFacePicPath"] = _picture_buffer_to_string(struAlarmMsg.struSnapInfo.pBuffer1,
                                                                       struAlarmMsg.struSnapInfo.dwSnapFacePicLen,
                                                                       '%s_MatchSnapFacePic[%s].jpg' % (
                                                                       all_alarm_info_list[-1].get("DeviceIP",
                                                                                                   "unknown device"),
                                                                       datetime.datetime.now().strftime(
                                                                           '%Y%m%d%H%M%S%f')))
            # print(5555)
            # 人脸库信息
            target_dict["FD_ThresholdValue"] = struAlarmMsg.struBlackListInfo.wThresholdValue

            # target_dict["FD_FacePicPath"] = _point_buffer_to_string(struAlarmMsg.struBlackListInfo.pBuffer1 , struAlarmMsg.struBlackListInfo.dwBlackListPicLen,'%s_FDFacePic[%s].jpg' % (all_alarm_info_list[-1].get("DeviceIP", "unknown device"),datetime.datetime.now().strftime('%Y%m%d%H%M%S%f')))
            target_dict["RealTimeContrast"] = Enable.get(
                struAlarmMsg.struBlackListInfo.byRealTimeContrast, struAlarmMsg.struBlackListInfo.byRealTimeContrast)
            target_dict["FDPic_Sex"] = ContrastSexDic.get(
                struAlarmMsg.struBlackListInfo.struBlackListInfo.struAttribute.bySex,
                struAlarmMsg.struBlackListInfo.struBlackListInfo.struAttribute.bySex)
            target_dict[
                "FDPic_CertificateType"] = struAlarmMsg.struBlackListInfo.struBlackListInfo.struAttribute.byCertificateType
            target_dict[
                "FDPic_NationalityID"] = struAlarmMsg.struBlackListInfo.struBlackListInfo.struAttribute.struNativePlace.wNationalityID
            target_dict[
                "FDPic_ProvinceID"] = struAlarmMsg.struBlackListInfo.struBlackListInfo.struAttribute.struNativePlace.wProvinceID
            target_dict[
                "FDPic_CityID"] = struAlarmMsg.struBlackListInfo.struBlackListInfo.struAttribute.struNativePlace.wCityID
            target_dict[
                "FDPic_CountyID "] = struAlarmMsg.struBlackListInfo.struBlackListInfo.struAttribute.struNativePlace.wCountyID
            target_dict[
                "FDPic_NativePlaceCode"] = struAlarmMsg.struBlackListInfo.struBlackListInfo.struAttribute.struNativePlace.dwCode
            target_dict["FDPic_Name"] = utils.gbk_cbytearray_to_unicode(
                struAlarmMsg.struBlackListInfo.struBlackListInfo.struAttribute.byName)
            target_dict["FDPic_CertificateNumber"] = utils.gbk_cbytearray_to_unicode(
                struAlarmMsg.struBlackListInfo.struBlackListInfo.struAttribute.byCertificateNumber)
            target_dict["FDPic_BirthDate"] = utils.gbk_cbytearray_to_unicode(
                struAlarmMsg.struBlackListInfo.struBlackListInfo.struAttribute.byBirthDate)
            target_dict["BlackListPicLen"] = struAlarmMsg.struBlackListInfo.dwBlackListPicLen
            target_dict['FCAddition'] = string_at(
                struAlarmMsg.struBlackListInfo.struBlackListInfo.pFCAdditionInfoBuffer,
                struAlarmMsg.struBlackListInfo.struBlackListInfo.dwFCAdditionInfoLen).decode('utf-8',
                                                                                             'ignore')  # 抓拍库附加信息（包含人脸的属性）
            if struAlarmMsg.struBlackListInfo.struBlackListInfo.struAttribute.dwPersonInfoExtendLen > 0:
                # NET_VCA_BLACKLIST_INFO_ALARM
                dwPersonInfoExtendLen = struAlarmMsg.struBlackListInfo.struBlackListInfo.struAttribute.dwPersonInfoExtendLen
                pPersonInfoExtend = struAlarmMsg.struBlackListInfo.struBlackListInfo.struAttribute.pPersonInfoExtend
                target_dict["PersonInfoExtend"] = string_at(pPersonInfoExtend, dwPersonInfoExtendLen).decode('utf-8',
                                                                                                             'ignore')

            if struAlarmMsg.struBlackListInfo.struBlackListInfo.dwFDDescriptionLen > 0:
                # NET_VCA_BLACKLIST_INFO_ALARM
                class lpProgress(Structure):
                    _fields_ = [("info", c_char * 30000)]

                alarm_string = cast(struAlarmMsg.struBlackListInfo.struBlackListInfo.pFDDescriptionBuffer,
                                    POINTER(lpProgress)).contents.info.decode("utf8", "ignore")
                target_dict["FDDescription"] = alarm_string
            # print(6666)
            if struAlarmMsg.struBlackListInfo.dwPIDLen > 0:
                class Progress(Structure):
                    _fields_ = [("ID", HikSdkStruct.BYTE * struAlarmMsg.struBlackListInfo.dwPIDLen)]

                alarm_id = cast(struAlarmMsg.struBlackListInfo.pPID, POINTER(Progress)).contents.ID
                target_dict["face_pic_ID"] = string_at(struAlarmMsg.struBlackListInfo.pPID,
                                                       struAlarmMsg.struBlackListInfo.dwPIDLen).decode()

                target_dict["BlackListPicPath"] = _picture_buffer_to_string(struAlarmMsg.struBlackListInfo.pBuffer1,
                                                                            struAlarmMsg.struBlackListInfo.dwBlackListPicLen,
                                                                            '%s_BlackListPic[%s].jpg' % (
                                                                            all_alarm_info_list[-1].get("DeviceIP",
                                                                                                        "unknown device"),
                                                                            datetime.datetime.now().strftime(
                                                                                '%Y%m%d%H%M%S%f')))
            else:
                target_dict["face_pic_ID"] = 'no picture data'
            if struAlarmMsg.struBlackListInfo.dwFDIDLen > 0:
                class picid(Structure):
                    _fields_ = [("ID", HikSdkStruct.BYTE * struAlarmMsg.struBlackListInfo.dwFDIDLen)]

                resource_id = cast(struAlarmMsg.struBlackListInfo.pFDID, POINTER(picid)).contents.ID
                target_dict["face_resource_ID"] = string_at(struAlarmMsg.struBlackListInfo.pFDID,
                                                            struAlarmMsg.struBlackListInfo.dwFDIDLen).decode()
            else:
                target_dict["face_resource_ID"] = 'no picture resource data'
            target_dict["face_pic_length"] = struAlarmMsg.struBlackListInfo.dwFDIDLen
            # print(7777)


        elif lCommand == HikSdkStruct.COMM_FIREDETECTION_ALARM:
            alarm_msg += ': Alarm FireDetection Alarm'
            print(alarm_msg)
            target_dict["RelativeTime"] = struAlarmMsg.dwRelativeTime
            target_dict["AbsTime"] = struAlarmMsg.dwAbsTime
            # target_dict["struDevInfo"] = struAlarmMsg.struDevInfo
            _add_vca_dev_info_to_dict(struAlarmMsg.struDevInfo, target_dict)
            target_dict["wPanPos"] = struAlarmMsg.wPanPos * 100
            target_dict["wTiltPos"] = (struAlarmMsg.wTiltPos + 360) * 100
            target_dict["wZoomPos"] = struAlarmMsg.wZoomPos * 100
            # target_dict["pBuffer"] = struAlarmMsg.pBuffer
            # 转换成浮点类型
            target_dict["struRect_fX"] = struAlarmMsg.struRect.fX
            target_dict["struRect_fY"] = struAlarmMsg.struRect.fY
            target_dict["struRect_fWidth"] = struAlarmMsg.struRect.fWidth
            target_dict["struRect_fHeight"] = struAlarmMsg.struRect.fHeight
            
            # target_dict["struPoint"] = struAlarmMsg.struPoint
            target_dict['pointX'] = struAlarmMsg.struPoint.fX
            target_dict['pointY'] = struAlarmMsg.struPoint.fY
            
            target_dict["wFireMaxTemperature"] = struAlarmMsg.wFireMaxTemperature
            target_dict["wTargetDistance"] = struAlarmMsg.wTargetDistance
            target_dict["byStrategyType"] = StrategyTypeDic.get(struAlarmMsg.byStrategyType,
                                                                struAlarmMsg.byStrategyType)
            target_dict["byAlarmSubType"] = AlarmSubTypeDic.get(struAlarmMsg.byAlarmSubType)
            target_dict["byPTZPosExEnable"] = Enable.get(struAlarmMsg.byPTZPosExEnable)
            # target_dict["struPtzPosEx"] = struAlarmMsg.struPtzPosEx
            target_dict['struPtzPosEx_fPan'] = struAlarmMsg.struPtzPosEx.fPan
            target_dict['struPtzPosEx_fTilt'] = struAlarmMsg.struPtzPosEx.fTilt
            target_dict['struPtzPosEx_fZoom'] = struAlarmMsg.struPtzPosEx.fZoom
            target_dict['struPtzPosEx_dwFocus'] = struAlarmMsg.struPtzPosEx.dwFocus
            
            target_dict["dwVisiblePicLen"] = struAlarmMsg.dwVisiblePicLen
            # target_dict["pVisiblePicBuf"] = struAlarmMsg.pVisiblePicBuf
            # target_dict["pSmokeBuf"] = struAlarmMsg.pSmokeBuf
            target_dict["wDevInfoIvmsChannelEx"] = struAlarmMsg.wDevInfoIvmsChannelEx
            print(f"FireDetection Alarm:{target_dict}")
            if struAlarmMsg.dwVisiblePicLen:
                file_name = f'{datetime.datetime.now().strftime("%Y%m%d%H%M%S")}_FireDetection_Visible.jpg'
                target_dict["VisibleImagePath"] = _picture_buffer_to_string(
                    struAlarmMsg.pVisiblePicBuf,
                    struAlarmMsg.dwVisiblePicLen,
                    file_name
                )
            if struAlarmMsg.pBuffer:
                file_name = f'{datetime.datetime.now().strftime("%Y%m%d%H%M%S")}_FireDetection_Thermal.jpg'
                target_dict["ThermalImagePath"] = _picture_buffer_to_string(
                    struAlarmMsg.pBuffer,
                    struAlarmMsg.dwPicDataLen,
                    file_name
                )

        elif lCommand == HikSdkStruct.COMM_ALARM_AID_V41:
            alarm_msg += ': Traffic AID Alarm'
            print(alarm_msg)
            target_dict["AbsTime"] = _abs_time_to_string(struAlarmMsg.dwAbsTime)
            target_dict["RelativeTime"] = struAlarmMsg.dwRelativeTime
            _add_vca_dev_info_to_dict(struAlarmMsg.struDevInfo, target_dict)
            _add_dvr_AID_info_to_dict(struAlarmMsg.struAIDInfo, target_dict)
            if struAlarmMsg.dwPicDataLen:
                target_dict["ImagePath"] = _picture_buffer_to_string(struAlarmMsg.pImage, struAlarmMsg.dwPicDataLen)
        elif lCommand == HikSdkStruct.COMM_ALARM_TFS:
            alarm_msg += ': Traffic TFS Alarm'
            print(alarm_msg)
            target_dict["AbsTime"] = _abs_time_to_string(struAlarmMsg.dwAbsTime)
            target_dict["RelativeTime"] = struAlarmMsg.dwRelativeTime
            target_dict["dwIllegalType"] = struAlarmMsg.dwIllegalType
            target_dict["SceneName"] = struAlarmMsg.struSceneInfo.bySceneName
            target_dict["Direction"] = struAlarmMsg.struSceneInfo.byDirection
            _add_vca_dev_info_to_dict(struAlarmMsg.struDevInfo, target_dict)
            _add_dvr_AID_info_to_dict(struAlarmMsg.struAIDInfo, target_dict)
            for i in range(struAlarmMsg.dwPicNum):
                target_dict["ImagePath" + str(i)] = _picture_buffer_to_string(struAlarmMsg.struPicInfo[i].pBuffer,
                                                                              struAlarmMsg.struPicInfo[i].dwDataLen)
        else:
            alarm_msg += ': Unsupported alarm type(If you really need to use this alarm info, please contact us.)!'
    elif lCommand == HikSdkStruct.COMM_VCA_ALARM:
        alarm_string = cast(pAlarmInfo, POINTER(HikSdkStruct.lpProgress)).contents.info
        # print(f'alarm_string={alarm_string}')
        # print(f'alarm_string len ={len(alarm_string)}')

        _limit_list_append_Alarm_ex(all_alarm_info_list, lCommand, pAlarmer.contents)
        print(all_alarm_info_list[-1])
        alarm_msg = '[%s]Alarm from %s captured, the alarm type is %s' % (
            all_alarm_info_list[-1]["Time"], all_alarm_info_list[-1]["DeviceIP"],
            all_alarm_info_list[-1].get('DeviceIP', 'unknown device'))

        print(alarm_msg)

        if alarm_string.find(b"application/json") > -1:
            # 获取json数据
            alarm_string = alarm_string.decode("utf8", "ignore")
            json_start_pos = int(alarm_string.find("{"))
            json_end_pos = 0
            boundary_index = 0
            for i in re.finditer('--MIME_boundary', alarm_string):
                boundary_index += 1
                pos = i.start()
                if boundary_index == 2:
                    json_end_pos = pos - 2
                    print(json_end_pos)
                    break
            print(f'json_pos=[{json_start_pos},{json_end_pos}]')
            alarm_string = alarm_string[json_start_pos:json_end_pos]
            # print(f'alarm_string={alarm_string}')
            json_data = alarm_string.replace("\n", "").replace("\t", "").replace("\r", "")
            # json_data = "".join(re.findall(r"\{.*\}", alarm_string.replace("\n", "").replace("\t", "").replace("\r", "")))
            print(f'json_data={json_data}')
            target_dict = json.loads(json_data)

            all_alarm_info_list[-1]["Info"] = target_dict
            if 'CaptureResult' in target_dict:
                t = 'Target' + str(target_dict['CaptureResult'][0]['targetID']) + "-"
            elif 'ModelingResult' in target_dict:
                t = 'Target' + str(target_dict['ModelingResult'][0]['targetID']) + "-"
            elif 'FaceContrastResult' in target_dict:
                t = 'Target' + str(target_dict['FaceContrastResult'][0]['targetID']) + "-"
            else:
                t = ''
            json_file_name = all_alarm_info_list[-1]['DeviceIP'] + "-" + t + all_alarm_info_list[-1]["Time"].replace(
                ":", "").replace(" ", "").replace("-", "") + ".json"
            with open(os.path.join(Picture_PATH, json_file_name), "w") as f:
                json.dump(target_dict, f, indent=4)
            all_alarm_info_list[-1]['JsonPath'] = os.path.join(Picture_PATH, json_file_name)
            # 获取背景图,报警抓图1,报警抓图2,....
            all_alarm_info_list[-1]["ImagePath"] = []
            # test_path = os.path.join(Picture_PATH, 'test%s.txt' %  all_alarm_info_list[-1]["Info"]['CaptureResult'][0]['targetID'])
            # if not os.path.exists(test_path):
            #     with open(test_path, "w") as f:
            #         f.write(alarm_string)
            get_pic_data(pAlarmInfo, all_alarm_info_list[-1]["ImagePath"])
    elif lCommand in command_alarminfo_map_0:
        print('command_alarminfo_map_0[lCommand]', command_alarminfo_map_0[lCommand])
        print('pAlarmInfo', pAlarmInfo)
        # 路口分析
        _limit_list_append_Alarm_0(all_alarm_info_list, lCommand, pAlarmer.contents)
        try:
            struAlarmMsg = cast(pAlarmInfo, POINTER(eval(command_alarminfo_map_0[lCommand]))).contents
            target_dict = all_alarm_info_list[-1]["Info"]
            if lCommand == HikSdkStruct.COMM_UPLOAD_HEATMAP_RESULT or lCommand == HikSdkStruct.COMM_UPLOAD_HEATMAP_RESULT_INTERSECTION:  # 热度图结果上传
                _add_vca_dev_info_to_dict(struAlarmMsg.struDevInfo, target_dict)
                target_dict["StartTime"] = "%d-%02d-%02d %02d:%02d:%02d" % (struAlarmMsg.struStartTime.wYear,
                                                                            struAlarmMsg.struStartTime.byMonth,
                                                                            struAlarmMsg.struStartTime.byDay,
                                                                            struAlarmMsg.struStartTime.byHour,
                                                                            struAlarmMsg.struStartTime.byMinute,
                                                                            struAlarmMsg.struStartTime.bySecond)
                target_dict["EndTime"] = "%d-%02d-%02d %02d:%02d:%02d" % (struAlarmMsg.struEndTime.wYear,
                                                                          struAlarmMsg.struEndTime.byMonth,
                                                                          struAlarmMsg.struEndTime.byDay,
                                                                          struAlarmMsg.struEndTime.byHour,
                                                                          struAlarmMsg.struEndTime.byMinute,
                                                                          struAlarmMsg.struEndTime.bySecond)
                target_dict["MaxHeatMapValue"] = struAlarmMsg.dwMaxHeatMapValue
                target_dict["MinHeatMapValue"] = struAlarmMsg.dwMinHeatMapValue
                target_dict["TimeHeatMapValue"] = struAlarmMsg.dwTimeHeatMapValue

                if struAlarmMsg.wArrayLine > 0:
                    ilen = struAlarmMsg.wArrayLine * struAlarmMsg.wArrayColumn
                    target_dict["HeatMapPath"] = _point_buffer_to_string(struAlarmMsg.pBuffer, ilen)

                target_dict["DetSceneID"] = struAlarmMsg.byDetSceneID
                # alarm_msg += 'Upload Heatmap_RESULT.'
        except Exception as e:
            print((str(e)))
        alarm_msg = 'Upload Heatmap_RESULT.'
        print(alarm_msg)
    elif lCommand in command_alarminfo_map_1:
        struAlarmMsg = cast(pAlarmInfo, eval(command_alarminfo_map_1[lCommand])).contents
        _limit_list_append_Alarm_aiop(all_alarm_info_list, lCommand, pAlarmer.contents)
        alarm_msg = '[%s]Alarm from %s captured, the alarm type is' % (all_alarm_info_list[-1]["Time"],
                                                                       all_alarm_info_list[-1].get("DeviceIP",
                                                                                                   "unknown device"))
        # event = (all_alarm_info_list[-1]["Info"]['Type']).replace("Struct.","")
        # print(all_alarm_info_list[-1]["Info"])
        all_alarm_info_list[-1]["Info"]["eventType"] = aiop_eventType_map.get(lCommand, '')
        all_alarm_info_list[-1]["Info"]["Channel"] = struAlarmMsg.dwChannel
        all_alarm_info_list[-1]["Info"]["dateTime"] = "%04d-%02d-%02d %02d:%02d:%02d" % (struAlarmMsg.struTime.wYear,
                                                                                         struAlarmMsg.struTime.wMonth,
                                                                                         struAlarmMsg.struTime.wDay,
                                                                                         struAlarmMsg.struTime.wHour,
                                                                                         struAlarmMsg.struTime.wMinute,
                                                                                         struAlarmMsg.struTime.wSecond)
        all_alarm_info_list[-1]["Info"]["TaskID"] = struAlarmMsg.szTaskID
        all_alarm_info_list[-1]["Info"]["MPID"] = struAlarmMsg.szMPID
        all_alarm_info_list[-1]["Info"]["AIOPDataSize"] = struAlarmMsg.dwAIOPDataSize
        all_alarm_info_list[-1]["Info"]["PictureSize"] = struAlarmMsg.dwPictureSize
        all_alarm_info_list[-1]["Info"]["AIOPData"] = string_at(struAlarmMsg.pBufferAIOPData,
                                                                struAlarmMsg.dwAIOPDataSize)
        all_alarm_info_list[-1]["Info"]["PictureData"] = string_at(struAlarmMsg.pBufferPictureSize,
                                                                   struAlarmMsg.dwPictureSize)
        file_name = 'AIOpenPlatform_%s.jpg' % (datetime.datetime.now().strftime('%Y%m%d%H%M%S'))
        all_alarm_info_list[-1]["Info"]["ImagePath"] = _picture_buffer_to_string(struAlarmMsg.pBufferPictureSize,
                                                                                 struAlarmMsg.dwPictureSize, file_name)
        alarm_msg += f': AIOP {command_alarminfo_map_1[lCommand].split("_")[-2]} Alarm.'
        print(alarm_msg)
    else:
        alarm_msg = '%s :Unknown alarm type!' % (str(lCommand))
        print(alarm_msg)
    print('callback end')


def DecCallbackFUN(nPort, pBuf, nSize, pFrameInfo, pUser, nReserved2):
    # print(pUser)
    if not pUser:
        return
    print(f'pUser={pUser}')
    user = cast(pUser, POINTER(HikSdkStruct.NET_CAPTURE_USER)).contents
    print(f'user={user}')
    if not user:
        print('WARNING: user is NONE')
        return
    print(f'user.iSuccess={user.iSuccess}')
    if user.iSuccess:
        return

    if not user.sPath:
        return

    if pFrameInfo[0].nType == 3:
        cv2 = __import__("cv2")
        numpy = __import__("numpy")
        user.iSuccess = 1
        a = numpy.frombuffer(pBuf[0:nSize], numpy.uint8)
        a.resize((int(pFrameInfo[0].nHeight * 3 / 2), pFrameInfo[0].nWidth))
        img = cv2.cvtColor(a, cv2.COLOR_YUV2BGRA_YV12)
        print(user.sPath)
        cv2.imwrite(user.sPath.decode('ascii'), img)
        if os.path.exists(user.sPath):
            print("capture success")


deccbfunHandle = DECCBFUN(DecCallbackFUN)

PlayM4_Port = -1


def g_fMessageCallBack_Capture(lRealHandle, dwDataType, pBuffer, dwBufSize, pUser):
    if not pUser:
        return
    # user = cast(pUser, POINTER(HikSdkStruct.NET_CAPTURE_USER)).contents
    global deccbfunHandle
    global PlayM4_Port

    if dwDataType == PlayCtrlStruct.NET_DVR_SYSHEAD:
        if PlayM4_Port >= 0:
            return
        temp = c_int(-1)
        if not PlayCtrl.PlayM4_GetPort(byref(temp)):
            print("PlayM4_GetPort Error")
            return
        PlayM4_Port = temp.value
        if dwBufSize > 0:
            print(f'PlayM4_Port={PlayM4_Port}')
            if not PlayCtrl.PlayM4_SetStreamOpenMode(PlayM4_Port, 0):  # 设置实时流播放模式
                print("PlayM4_SetStreamOpenMode Error")
                return
            if not PlayCtrl.PlayM4_OpenStream(PlayM4_Port, pBuffer, dwBufSize, 1024 * 100000):  # 打开流接口
                print("PlayM4_OpenStream Error")
                return
            if not PlayCtrl.PlayM4_SetDisplayBuf(PlayM4_Port, 15):
                print("PlayM4_SetDisplayBuf Error")
                return
            if not PlayCtrl.PlayM4_SetDecCallBackExMend(PlayM4_Port, deccbfunHandle, None, 0, pUser):
                print("PlayM4_SetDecCallBackEx Error")
                return
            if not PlayCtrl.PlayM4_Play(PlayM4_Port, None):  # 播放开始
                print("PlayM4_Play Error")
                return
            print(f'pUser={pUser}')
            print("PlayM4_Play init complete")
    if dwDataType == PlayCtrlStruct.NET_DVR_STREAMDATA:
        if dwBufSize > 0 and PlayM4_Port != -1:
            while not PlayCtrl.PlayM4_InputData(PlayM4_Port, pBuffer, dwBufSize):
                time.sleep(0.01)
                print("PlayM4_InputData Error")


capture_callback_func = REALDATACALLBACK(g_fMessageCallBack_Capture)
setdvrmsg_callback_func = MSGCallBack(g_fMessageCallBack_Alarm)


def get_pic_data(start_addr, image_path_list):
    '''
    '''

    class lpProgress(Structure):
        _fields_ = [
            ('info', c_char * 10000)]

    print('*********----------------******get_pic_data******---------------******------')
    alarm_string_byte = cast(start_addr, POINTER(lpProgress)).contents.info
    # print(f'alarm_string_byte={alarm_string_byte}')
    alarm_string = alarm_string_byte.decode("utf-8", "ignore")
    print(f'alarm_string={alarm_string}')
    # print(len(alarm_string_byte),len(alarm_string))

    pic_len = ''.join(re.findall('Content-Length:(\\d*)Content-ID:',
                                 alarm_string.split('image/jpeg')[-1].replace(' ', '').replace('\n', '').replace('\t',
                                                                                                                 '').replace(
                                     '\r', '')))
    if pic_len:
        print('有图片')

        p = re.compile(b'Content-ID: [a-zA-z]+')
        # m_b = p.findall(alarm_string_byte)
        m = p.findall(alarm_string_byte)
        print(m)
        if len(m) > 0:
            Content_ID_byte = m[0]
            Content_ID_pos = alarm_string_byte.find(Content_ID_byte)
            # print(f'Content_ID_pos byte ={alarm_string_byte.find(Content_ID_str.encode())}')
            print(f'Content_ID_pos={Content_ID_pos}')
            Content_ID_str = Content_ID_byte.decode('utf-8', 'ignore')
            print(Content_ID_str)

        # print('all_alarm_info_list[-1]=',all_alarm_info_list[-1])

        targetID = ''
        if 'targetID' in str(all_alarm_info_list[-1]) or 'TargetID' in all_alarm_info_list[-1][
            'Info']:  # 若存在targetID，则用targetID命名
            if 'targetID' in str(all_alarm_info_list[-1]):
                if 'CaptureResult' in all_alarm_info_list[-1]['Info']:
                    targetID = str(all_alarm_info_list[-1]['Info']['CaptureResult'][0]['targetID'])
                elif 'ModelingResult' in all_alarm_info_list[-1]['Info']:
                    targetID = str(all_alarm_info_list[-1]['Info']['ModelingResult'][0]['targetID'])
                elif 'FaceContrastResult' in all_alarm_info_list[-1]['Info']:
                    targetID = str(all_alarm_info_list[-1]['Info']['FaceContrastResult'][0]['targetID'])
                else:
                    targetID = ''
            else:
                targetID = str(all_alarm_info_list[-1]['Info']['TargetID'])
        if targetID == '':
            pic_name = "_".join([all_alarm_info_list[-1].get("DeviceIP", "unknown device"),
                                 all_alarm_info_list[-1]["Time"].replace(":", "-").replace(" ", "-"),
                                 Content_ID_str.replace('Content-ID: ', '') + ".jpg"])
        else:
            targetID_str = f'targetID[{targetID}]'
            pic_name = "_".join([all_alarm_info_list[-1].get("DeviceIP", "unknown device"),
                                 targetID_str,
                                 all_alarm_info_list[-1]["Time"].replace(":", "-").replace(" ", "-"),
                                 Content_ID_str.replace('Content-ID: ', '') + ".jpg"])

        print('Content_ID_str=' + Content_ID_str)
        pic_content_start_pos = start_addr + Content_ID_pos + len(Content_ID_byte) + 4  # 图片开始的位置
        # print(string_at(pic_content_start_pos, 10))
        print(f'pic_name={pic_name}')
        pic_path = _picture_buffer_to_string(pic_content_start_pos, int(pic_len), pic_name)
        image_path_list.append(pic_path)
        get_pic_data(pic_content_start_pos + int(pic_len), image_path_list)

    else:
        return image_path_list


is_encode_stream = False
fRealDataCallBack_V30 = HikSdkStruct.winfun_ctype(HikSdkStruct.DWORD, HikSdkStruct.LONG, HikSdkStruct.DWORD, c_char_p,
                                                  HikSdkStruct.DWORD, HikSdkStruct.DWORD)


def g_fStdDataCallBack(lRealHandle, dwDataType, pBuffer, dwBufSize, dwUser):
    if dwDataType == 2:
        global is_encode_stream
        is_encode_stream = True
    return dwDataType


RealDataCallBack_func = fRealDataCallBack_V30(g_fStdDataCallBack)

passive_dec_handle = {}
passive_dec_stop_send_data_flag = {}  # 停止发送被动解码数据的标志位，设置为True表示停止发送。key对应各个解码通道
passive_dec_send_data_status = {}  # 用于标记被动解码发送数据的当前状态


class LIB_HIKSDK:
    # 被动解码句柄。key对应各个解码通道
    passive_dec_handle = {}
    # 停止发送被动解码数据的标志位，设置为True表示停止发送。key对应各个解码通道
    passive_dec_stop_send_data_flag = {}

    # 被动解码实时流时的取流句柄，key对应各个解码通道
    passive_dec_preview_handle = {}
    # 被动解码实时流的临时文件名称，key对应各个解码通道
    passive_dec_temp_file = {}

    alarm_handle = None

    def __init__(self, ip, username, password, port, b_use_https=False, ssh_enable_try=True, *args, **kwargs):
        # 被动解码句柄。key对应各个解码通道
        self.passive_dec_handle = {}
        # 停止发送被动解码数据的标志位，设置为True表示停止发送。key对应各个解码通道
        self.passive_dec_stop_send_data_flag = {}
        # 被动解码实时流时的取流句柄，key对应各个解码通道
        self.passive_dec_preview_handle = {}
        # 被动解码实时流的临时文件名称，key对应各个解码通道
        self.passive_dec_temp_file = {}

        self.ip = ip
        self.username = username
        self.password = password
        self.port = int(port)
        self.netcfgParam = None

        self.loginHandleList = []

        # save_cwd = os.getcwd()

        # os.chdir(save_cwd)
        # CHCNetSDK.NET_DVR_SetLogToFile(3, "./sdkLog");
        self.userInfo = HikSdkStruct.NET_DVR_DEVICEINFO_V30()
        self.b_use_https = b_use_https
        self.lastErr = 0
        print('SDK init...')
        self.loginInfo = HikSdkStruct.NET_DVR_USER_LOGIN_INFO()
        self.deviceInfo = HikSdkStruct.NET_DVR_DEVICEINFO_V40()
        self.loginInfo.sDeviceAddress = ip.encode('utf-8')
        self.loginInfo.byUseTransport = c_uint8(0)
        self.loginInfo.bUseAsynLogin = c_int32(0)
        self.loginInfo.byLoginMode = c_uint8(0)
        self.loginInfo.sUserName = username.encode('utf-8')
        self.loginInfo.wPort = c_ushort(port)

        self.loginInfo.sPassword = password.encode('utf-8')
        if b_use_https:
            # https, 8443端口
            self.loginInfo.byHttps = c_uint8(1)

            self.gUserId = CHCNetSDK.NET_DVR_Login_V40(ctypes.pointer(self.loginInfo), ctypes.pointer(self.deviceInfo))
            self.loginHandleList.append(self.gUserId)
        else:  # 2021-5-17登录接口从v30改成v40
            self.loginInfo.byHttps = c_uint8(0)
            self.gUserId = CHCNetSDK.NET_DVR_Login_V40(ctypes.pointer(self.loginInfo), ctypes.pointer(self.deviceInfo))
            self.loginHandleList.append(self.gUserId)
            # self.gUserId = CHCNetSDK.NET_DVR_Login_V30(ip.encode('utf-8'), int(port), username.encode('utf-8'), password.encode('utf-8'), ctypes.byref(self.userInfo))
        print(f'self.gUserId={self.gUserId}')
        if self.gUserId < 0:
            self.lastErr = CHCNetSDK.NET_DVR_GetLastError()
            print('login fail(ip=%s,username=%s,password=%s,port=%s), lastErr=' % (ip, username, password, port),
                  self._get_last_error_msg())
            if self.lastErr == 9:
                print("8443端口，老的SDK登录不了，需要更新为最新SDK")
            self.isInitOK = False
            print(f'isInitOK={self.isInitOK}')
        else:
            self.lastErr = 0
            print('%s login success, gUserId = %s ' % (self.ip, str(self.gUserId)))
            self.isInitOK = True
            print(f'isInitOK={self.isInitOK}')
            # 开启SSH/Telnet服务
            print('ssh_enable_try=', ssh_enable_try)
            if ssh_enable_try:  # 若不需要使能ssh（比如nvr不支持ssh的使能控制），则直接退出
                for i in range(10):
                    try:
                        self.netsdk_ssh_enable()
                        self.telnet_enable()
                        break
                    except Exception as e:
                        print('ssh_enable fail:', str(e))

                    print('try again...')
                    time.sleep(10)

            # 获取HTTP端口号
            command = HikSdkStruct.NET_DVR_GET_NETCFG_V50
            self.netcfgParam = HikSdkStruct.NET_DVR_NETCFG_V50()

            returned = HikSdkStruct.dwReturned()
            return_code = CHCNetSDK.NET_DVR_GetDVRConfig(self.gUserId, command, 0xFFFFFFFF,
                                                         byref(self.netcfgParam), sizeof(self.netcfgParam),
                                                         byref(returned))
            if not return_code:
                self.lastErr = CHCNetSDK.NET_DVR_GetLastError()

        if kwargs.get("alarmPicPath", None) is not None:
            if not os.path.exists(kwargs.get("alarmPicPath")):
                os.makedirs(kwargs.get("alarmPicPath"))
            global Picture_PATH
            Picture_PATH = kwargs.get("alarmPicPath")
            print("alarmPicPath is set to %s" % Picture_PATH)

        customAlarmType = kwargs.get("customAlarmType", None)
        customAlarmRulesList = kwargs.get("customAlarmRules", None)
        global CUSTOM_ALARM_TYPE, CUSTOM_ALARM_RULE
        if customAlarmType is not None:
            if customAlarmType in [2] and customAlarmRulesList is not None:
                CUSTOM_ALARM_TYPE = kwargs.get("customAlarmType")
                CUSTOM_ALARM_RULE = customAlarmRulesList
            else:
                CUSTOM_ALARM_TYPE = 0
                CUSTOM_ALARM_RULE = None
        print(f"报警解析规则为：customAlarmType={customAlarmType}; CUSTOM_ALARM_RULE:{CUSTOM_ALARM_RULE}")



    def _get_last_error_msg(self):
        """
            获取Hcnetsdk最后一个错误号及其错误描述
            参数：
                无
            返回值:
                错误号及描述
        """
        self.lastErr = CHCNetSDK.NET_DVR_GetLastError()
        return HikSdkStruct.ErrorCode.get(self.lastErr, self.lastErr)

    def _get_method_name(self):
        '''
        获取当前所在方法的名称。同时也进行设备是否已经登陆的验证
        返回值: 方法的名称
        作者: yuhouqiang
        '''
        if self.gUserId < 0:
            raise Exception("Device has not login! Please use 'Netsdk Login' to login device first!")
        return sys._getframe().f_back.f_code.co_name

    # 待测试-已通过
    def netsdk_ssh_enable(self):
        """
            启用ssh
            参数：
                无
            返回值:
                错误号及描述
        """
        print('ssh_enable---')
        command = HikSdkStruct.NET_DVR_GET_SECURITY_CFG
        securityParam = HikSdkStruct.NET_DVR_SECURITY_CFG()
        returned = HikSdkStruct.dwReturned()
        CHCNetSDK.NET_DVR_GetDVRConfig(self.gUserId, command, 1, byref(securityParam), sizeof(securityParam),
                                       byref(returned))

        print(f'securityParam.bySSHServer={securityParam.bySSHServer}')
        if securityParam.bySSHServer == 1:
            print('ssh is already enabled')
            return 1
        else:
            securityParam.byTelnetServer = 1
            securityParam.bySSHServer = 1
            command = HikSdkStruct.NET_DVR_SET_SECURITY_CFG
            for j in range(3):
                ret = CHCNetSDK.NET_DVR_SetDVRConfig(self.gUserId, command, 1, byref(securityParam),
                                                     sizeof(securityParam))
                if not ret:
                    ret = self._get_last_error_msg()
                    message = 'ssh_enable failed:%s' % ret
                    if CHCNetSDK.NET_DVR_GetLastError() != 23:  # 若返回的是设备不支持，则不报错，否则报错
                        if CHCNetSDK.NET_DVR_GetLastError() == 10:  # [10]从设备接收数据超时
                            if j < 2:
                                time.sleep(1)
                                continue
                        raise Exception(message)
                    else:
                        print(message)
                break
            time.sleep(1)  # 等待生效
        CHCNetSDK.NET_DVR_GetDVRConfig(self.gUserId, command, 1, byref(securityParam), sizeof(securityParam),
                                       byref(returned))
        if securityParam.bySSHServer == 1:
            print('ssh enabled success')
        else:
            message = 'ssh_enable failed: 设置无报错，但获取与设置不一致'
            raise Exception(message)
        return ret

    # 待测试-已通过
    def telnet_enable(self):
        """
            启用telnet
            参数：
                无
            返回值:
                错误号及描述
        """
        print('telnet_enable---')
        command = HikSdkStruct.NET_DVR_GET_SECURITY_CFG
        securityParam = HikSdkStruct.NET_DVR_SECURITY_CFG()
        returned = HikSdkStruct.dwReturned()
        CHCNetSDK.NET_DVR_GetDVRConfig(self.gUserId, command, 1, byref(securityParam), sizeof(securityParam),
                                       byref(returned))

        if securityParam.byTelnetServer == 1:
            print('telnet is already enabled')
            return 1
        else:
            securityParam.byTelnetServer = 1
            securityParam.bySSHServer = 1
            command = HikSdkStruct.NET_DVR_SET_SECURITY_CFG
            ret = CHCNetSDK.NET_DVR_SetDVRConfig(self.gUserId, command, 1, byref(securityParam), sizeof(securityParam))
            if not ret:
                ret = self._get_last_error_msg()
                message = 'telnet_enable failed:%s' % ret
                if CHCNetSDK.NET_DVR_GetLastError() != 23:  # 若返回的是设备不支持，则不报错，否则报错

                    raise Exception(message)
                else:
                    print(message)
            time.sleep(1)  # 等待生效
        CHCNetSDK.NET_DVR_GetDVRConfig(self.gUserId, command, 1, byref(securityParam), sizeof(securityParam),
                                       byref(returned))
        if securityParam.byTelnetServer == 1:
            print('telnet enabled success')
        else:
            message = 'telnet_enable failed: 设置无报错，但获取与设置不一致'
            raise Exception(message)
        return ret

    # 这个几乎没怎么用，可以先不管
    def ChangeDefCfg(self):
        """
        改变设备音视频、图像、网络参数为非默认参数
        """
        command = HikSdkStruct.NET_DVR_GET_COMPRESSCFG_V30
        compress_cfg = HikSdkStruct.NET_DVR_COMPRESSIONCFG_V30()
        returned = HikSdkStruct.dwReturned()

        ret = CHCNetSDK.NET_DVR_GetDVRConfig(self.gUserId, command, 1, byref(compress_cfg), sizeof(compress_cfg),
                                             byref(returned))
        print(("ret", ret))
        if ret < 1:
            self.lastErr = CHCNetSDK.NET_DVR_GetLastError()
            print((self.lastErr))
            return False, ()
        self.saved_dwVideoBitrate = compress_cfg.struNormHighRecordPara.dwVideoBitrate

        print(("dwVideoBitrate", compress_cfg.struNormHighRecordPara.dwVideoBitrate))

        command = HikSdkStruct.NET_DVR_SET_COMPRESSCFG_V30
        compress_cfg.struNormHighRecordPara.dwVideoBitrate = 7
        ret = CHCNetSDK.NET_DVR_SetDVRConfig(self.gUserId, command, 1, byref(compress_cfg), sizeof(compress_cfg))
        if ret < 1:
            self.lastErr = CHCNetSDK.NET_DVR_GetLastError()
            print((self.lastErr))
            return False, ()
        # 设置图像

        # 设置网络
        command = HikSdkStruct.NET_DVR_GET_NTPCFG
        ntp_cfg = HikSdkStruct.NET_DVR_NTPPARA()
        returned = HikSdkStruct.dwReturned()

        ret = CHCNetSDK.NET_DVR_GetDVRConfig(self.gUserId, command, 1, byref(ntp_cfg), sizeof(ntp_cfg),
                                             byref(returned))
        print(("ret", ret))
        if ret < 1:
            self.lastErr = CHCNetSDK.NET_DVR_GetLastError()
            print((self.lastErr))
            return False, ()
        print(("wInterval", ntp_cfg.wInterval))
        self.saved_ntp_interval = ntp_cfg.wInterval
        ntp_cfg.wInterval = 666
        command = HikSdkStruct.NET_DVR_SET_NTPCFG
        ret = CHCNetSDK.NET_DVR_SetDVRConfig(self.gUserId, command, 1, byref(ntp_cfg), sizeof(ntp_cfg))
        if ret < 1:
            self.lastErr = CHCNetSDK.NET_DVR_GetLastError()
            print((self.lastErr))
            return False, ()

        return True, (self.saved_dwVideoBitrate, self.saved_ntp_interval)

    # 这个几乎没怎么用，可以先不管
    def CheckChgCfg(self):
        """
        检查参数是否是被修改过的
        :return:
        """
        fail_times = 0
        command = HikSdkStruct.NET_DVR_GET_COMPRESSCFG_V30
        compress_cfg = HikSdkStruct.NET_DVR_COMPRESSIONCFG_V30()
        returned = HikSdkStruct.dwReturned()

        ret = CHCNetSDK.NET_DVR_GetDVRConfig(self.gUserId, command, 1, byref(compress_cfg), sizeof(compress_cfg),
                                             byref(returned))
        print(("ret", ret))
        if ret < 1:
            self.lastErr = CHCNetSDK.NET_DVR_GetLastError()
            print((self.lastErr))
            return False
        print(("dwVideoBitrate", compress_cfg.struNormHighRecordPara.dwVideoBitrate))
        if 7 != compress_cfg.struNormHighRecordPara.dwVideoBitrate:
            fail_times += 1

        command = HikSdkStruct.NET_DVR_GET_NTPCFG
        ntp_cfg = HikSdkStruct.NET_DVR_NTPPARA()
        returned = HikSdkStruct.dwReturned()

        ret = CHCNetSDK.NET_DVR_GetDVRConfig(self.gUserId, command, 1, byref(ntp_cfg), sizeof(ntp_cfg),
                                             byref(returned))
        print(("ret", ret))
        if ret < 1:
            self.lastErr = CHCNetSDK.NET_DVR_GetLastError()
            print((self.lastErr))
            return False
        print(("wInterval", ntp_cfg.wInterval))
        if 666 != ntp_cfg.wInterval:
            fail_times += 1

        if fail_times == 0:
            return True
        else:
            return False

    # 这个几乎没怎么用，可以先不管
    def RestoreDefCfg(self, saved_param):
        """
        改变设备音视频、图像、网络参数为非默认参数
        """
        command = HikSdkStruct.NET_DVR_GET_COMPRESSCFG_V30
        compress_cfg = HikSdkStruct.NET_DVR_COMPRESSIONCFG_V30()
        returned = HikSdkStruct.dwReturned()

        ret = CHCNetSDK.NET_DVR_GetDVRConfig(self.gUserId, command, 1, byref(compress_cfg), sizeof(compress_cfg),
                                             byref(returned))
        print(("ret", ret))
        if ret < 1:
            self.lastErr = CHCNetSDK.NET_DVR_GetLastError()
            print((self.lastErr))
            return False
        # self.saved_byBitrateType = compress_cfg.struNormHighRecordPara.byBitrateType

        print(("byBitrateType", compress_cfg.struNormHighRecordPara.byBitrateType))

        command = HikSdkStruct.NET_DVR_SET_COMPRESSCFG_V30
        compress_cfg.struNormHighRecordPara.dwVideoBitrate = saved_param[0]
        ret = CHCNetSDK.NET_DVR_SetDVRConfig(self.gUserId, command, 1, byref(compress_cfg), sizeof(compress_cfg))
        if ret < 1:
            self.lastErr = CHCNetSDK.NET_DVR_GetLastError()
            print((self.lastErr))
            return False
        # 设置图像

        # 设置网络
        command = HikSdkStruct.NET_DVR_GET_NTPCFG
        ntp_cfg = HikSdkStruct.NET_DVR_NTPPARA()
        returned = HikSdkStruct.dwReturned()

        ret = CHCNetSDK.NET_DVR_GetDVRConfig(self.gUserId, command, 1, byref(ntp_cfg), sizeof(ntp_cfg),
                                             byref(returned))
        print(("ret", ret))
        if ret < 1:
            self.lastErr = CHCNetSDK.NET_DVR_GetLastError()
            print((self.lastErr))
            return False
        print(("wInterval", ntp_cfg.wInterval))
        # self.saved_ntp_interval = ntp_cfg.wInterval
        ntp_cfg.wInterval = saved_param[1]
        command = HikSdkStruct.NET_DVR_SET_NTPCFG
        ret = CHCNetSDK.NET_DVR_SetDVRConfig(self.gUserId, command, 1, byref(ntp_cfg), sizeof(ntp_cfg))
        if ret < 1:
            self.lastErr = CHCNetSDK.NET_DVR_GetLastError()
            print((self.lastErr))
            return False

    # 不管，和 netsdk_device_capture_jpeg_picture接口重复
    def CaptureFile(self, channel: int, file_path: str) -> bool:
        '''
        单帧数据捕获并保存成JPEG图
        :param channel: 通道
        :param file_path: 保存JPEG图的文件路径（包括文件名）
        :return: TRUE表示成功，FALSE表示失败
        '''
        dir_name = os.path.dirname(file_path)
        if (not os.path.exists(dir_name)) and dir_name != '':
            os.makedirs(dir_name)

        jpgParam = HikSdkStruct.NET_DVR_JPEGPARA()
        jpgParam.wPicSize = 0xFF
        jpgParam.wPicQuality = 2

        for encode_type in ['utf-8', 'gbk']:
            file_path_tmp = file_path.encode(encode_type)
            ret = CHCNetSDK.NET_DVR_CaptureJPEGPicture(self.gUserId, int(channel), byref(jpgParam), file_path_tmp)
            if not ret:
                print(f'file_path.encode("{encode_type}")={file_path_tmp}')
                self.lastErr = CHCNetSDK.NET_DVR_GetLastError()
                print(('lastErr:', self.lastErr))
                print(self._get_last_error_msg())

        return ret

    # 没有使用，先不管
    def netsdk_get_channel_info(self) -> dict:
        '''
        获取设备通道信息（只获取启用的模拟通道，以及添加过的直接从设备取流的IP通道）
        参数：
        返回值:
              设备通道信息字典，格式为: {通道号: 通道信息字典}，其中，通道信息字典键值包括:
               1） 'ChanIdx': 模拟/IP通道序号（1～最大模拟/IP通道数）
               2）'LinkStat': 通道连接状态（仅IP通道有此键），包括: 'Online', 'Offline'
               3） 'IPDevIP': IP设备地址（仅IP通道有此键）
               4）'IPDevChan': IP设备通道号（仅IP通道有此键）
        备注：  可以通过字典的长度来获取通道的个数。
        SDK接口信息:
            SDK接口: 无
            结构体: 无
            命令码: 无
        作者: chenhuaguo
        '''
        channel_info = {}  # 设备通道信息字典
        start_chan = self.userInfo.byStartChan
        # 兼容高性能NVR(256路的情况)
        total_channel = (self.userInfo.byHighDChanNum <<
                         8) | self.userInfo.byIPChanNum  # 总的IP通道数
        #   if self.device_info.byIPChanNum > 0:  # 支持IP通道，需要进一步获取IPPARA信息
        if total_channel > 0:  # 支持IP通道，需要进一步获取IPPARA信息
            # 获取IPPARA结构体
            for i in range(int(math.ceil(total_channel / 64.0))):
                try:
                    ippara_struct = self._netsdk_get_ippara_cfg_v40(i)
                except Exception as e:
                    message = '%s failed, %s' % (self.ip, e.args)
                    raise Exception(message)

                # 记录启用的模拟通道信息
                for idx, analog_enable in enumerate(ippara_struct.byAnalogChanEnable):
                    channel_idx = idx + i * 64
                    if analog_enable:
                        channel_info[start_chan +
                                     idx] = {'ChanIdx': channel_idx + 1}

                start_Dchan = int(ippara_struct.dwStartDChan)

                for idx, stream_mode in enumerate(ippara_struct.struStreamMode):
                    channel_idx = idx + i * 64
                    # 直接从设备取流
                    if not stream_mode.byGetStreamType and stream_mode.uGetStream.struChanInfo.byIPID:
                        # 通道在线状态
                        if stream_mode.uGetStream.struChanInfo.byEnable:
                            link_stat = 'Online'
                        else:
                            link_stat = 'Offline'
                        # IP设备地址
                        dev_id = stream_mode.uGetStream.struChanInfo.byIPIDHigh * \
                                 256 + stream_mode.uGetStream.struChanInfo.byIPID
                        if i != 0:
                            dev_id = dev_id - 64 * i
                        dev_ip = ippara_struct.struIPDevInfo[
                            dev_id - 1].struIP.sIpV4
                        # IP设备通道号
                        dev_chan = stream_mode.uGetStream.struChanInfo.byChannel
                        channel_info[start_Dchan + channel_idx] = {
                            'ChanIdx': channel_idx + 1, 'LinkStat': link_stat, 'IPDevIP': dev_ip, 'IPDevChan': dev_chan}
        else:
            stop_chan = self.userInfo.byStartChan + self.userInfo.byChanNum
            for idx in range(start_chan, stop_chan):
                channel_info[idx] = {'ChanIdx': idx}
        return channel_info

    # 不管，和netsdk_get_workstatus_v40重复，只是接口版本不同
    def GetDeviceRecordStatus(self) -> dict:
        '''
        获取设备工作状态
        :params None
        :return dict 返回设备各个通道的状态信息，包括：是否在录像, 连接的信号状态，通道硬件状态，实际码率
        '''
        work_state = HikSdkStruct.NET_DVR_WORKSTATE_V30()           # 设备工作状态信息结构体
        ret = CHCNetSDK.NET_DVR_GetDVRWorkState_V30(self.gUserId, byref(work_state))    # 获取设备工作状态
        if not ret:
            message = 'netsdk_get_device_workstate failed, %s' % CHCNetSDK.NET_DVR_GetLastError()
            raise Exception(message)
        try:
            channel_info = self.netsdk_get_channel_info()
        except Exception as e:
            message = '%s failed, %s' % (self.ip, e.args)
            raise Exception(message)
        # 生成字典
        channel_work_state = {}
        state_string = '%s channel work state:\n' % self.ip
        state_string += '%-12s%-14s%-14s%-16s%-14s\n' \
                        % ('Channel', 'Record Stat.', 'Signal Stat.', 'Hardware Stat.', 'Bitrate(bps)')
        chan_list = list(channel_info.keys())
        chan_list.sort()
        for chan in chan_list:
            state_struct = work_state.struChanStatic[chan - 1]
            channel_state = {}
            if 'LinkStat' in channel_info[chan]:
                channel_state['Name'] = 'IPCamera%02d' % channel_info[
                    chan]['ChanIdx']
            else:
                channel_state['Name'] = 'Camera%02d' % channel_info[
                    chan]['ChanIdx']
            channel_state['RecordStat'] = state_struct.byRecordStatic
            channel_state['SignalStat'] = state_struct.bySignalStatic
            channel_state['HardwareStat'] = state_struct.byHardwareStatic
            channel_state['BitRate'] = state_struct.dwBitRate
            channel_work_state[chan] = channel_state
            state_string += '%-12s%-14s%-14s%-16s%-14s\n' % (channel_state['Name'],
                                                             channel_state[
                                                                 'RecordStat'],
                                                             channel_state[
                                                                 'SignalStat'],
                                                             channel_state[
                                                                 'HardwareStat'],
                                                             channel_state['BitRate'])
        if not channel_work_state:
            print(("*WARN* %s doesn't have any valid channel." % self.ip))
        return channel_work_state

    # 待测试-已通过
    def netsdk_preview_capture(self, file_path: str, channel: int=1, streamType: int=0,
                               LinkMode: int=0, ProtoType: int=0, sleep_time: int=0.5) -> int:
        '''
        预览抓图（无需开启预览窗口）
        参数：
            file_path: 抓图图片路径
            channel:通道号，从1开始
            streamType：第几码流，从0开始，0-主码流，1-子码流，2-码流3，3-虚拟码流，以此类推
            linkMode: 连接方式,0- TCP方式，1- UDP方式，2- 多播方式，3- RTP方式，4- RTP/RTSP，5- RTP/HTTP，6- HRUDP（可靠传输）
            ProtoType: 应用层取流协议：0- 私有协议，1- RTSP协议。
        返回值:
            预览句柄，<0则预览失败，若>0成功
        '''
        print(f'channel={channel},streamType={streamType},LinkMode={LinkMode},ProtoType={ProtoType}')
        for i in range(3):
            ret = self._netsdk_preview_capture_ex(file_path, channel, streamType, LinkMode, ProtoType,
                                                  sleep_time=sleep_time)
            if ret:
                break
            else:
                time.sleep(0.5)

        return ret

        # 通过回调的方式会导致进程奔溃，暂时不知道彻底解决的办法，故通过录像提取帧来代替
        # dir_path,file_name = os.path.split(file_path)
        # print(('dir_path,file_name', dir_path,file_name))
        # if not os.path.exists(dir_path):
        #     print((dir_path,'not exist,goto make dir:'+dir_path))
        #     os.makedirs(dir_path)

        # end = os.path.splitext(file_path)[1].lower()
        # if end=='bmp':
        #     ret = CHCNetSDK.NET_DVR_SetCapturePictureMode(0)
        # else:
        #     ret = CHCNetSDK.NET_DVR_SetCapturePictureMode(1)
        # print(ret)
        # previewParam = HikSdkStruct.NET_DVR_PREVIEWINFO()
        # previewParam.lChannel = int(channel)
        # previewParam.dwStreamType = int(streamType)
        # if sys.platform.startswith('linux'):
        #     previewParam.hPlayWnd = 0
        # else:
        #     previewParam.hPlayWnd = 1
        # previewParam.dwLinkMode = int(LinkMode)
        # previewParam.bBlocked = 1
        # previewParam.byPreviewMode = 0
        # previewParam.byProtoType = int(ProtoType)

        # capture_user = HikSdkStruct.NET_CAPTURE_USER()
        # capture_user.sPath = file_path.encode("gbk")
        # capture_user.iPort = -1
        # print(f'capture_user={capture_user}')
        # print(f'capture_user.iSuccess={capture_user.iSuccess}')

        # start_t = time.time()
        # realplay_handle = CHCNetSDK.NET_DVR_RealPlay_V40(self.gUserId, ctypes.byref(previewParam), capture_callback_func, byref(capture_user))
        # if realplay_handle == -1:
        #     print('NET_DVR_RealPlay_V40 fail')
        #     self.lastErr = CHCNetSDK.NET_DVR_GetLastError()
        #     return False
        # while (time.time()-start_t <= 60*2):    # 部分设备取流很慢，可能要一分钟以上，甚至更久
        #     print(time.time() - start_t)
        #     if capture_user.iSuccess:
        #         print("抓图成功！")
        #         break
        #     else:
        #         print("try again…")
        #         time.sleep(0.5)

        # self.StopPreview(realplay_handle)
        # capture_user = None
        # if not os.path.exists(file_path):
        #     self.lastErr = CHCNetSDK.NET_DVR_GetLastError()
        #     self.lastErr = str(self.lastErr) + ", can't found the captured picture on %s!" % file_path
        #     print((self.lastErr))
        #     return False
        # else:
        #     return True

    def _netsdk_preview_capture_ex(self, pic_path, channel=1, streamType=0, linkMode=0, ProtoType=0, sleep_time=0.5):
        '''
        预览取流的录像中提取帧生成预览抓图
        '''
        print(f'pic_path={pic_path}')
        pic_path_tmp = os.path.splitext(pic_path)
        video_file_path = pic_path_tmp[-2] + '.mp4'
        handle = self.StartClientRecord(video_file_path, channel, streamType, linkMode, ProtoType,
                                        sleep_time=sleep_time)
        if handle < 0:
            print("sdk预览失败,无法截图")
            return False

        try:
            for i in range(10):
                time.sleep(1)
                # vidcap = cv2.VideoCapture("C:\\Users\\sswc\\Desktop\\gai2\\public\\showPdf\\6f3db1f9-e247-4aa5-bca7-93bae62a0079.mp4")
                if os.path.exists(video_file_path):
                    print('录像成功', video_file_path)
                    vidcap = cv2.VideoCapture(video_file_path)
                    success = False
                    try_cnt = 2500
                    while not success:
                        success, image = vidcap.read()
                        try_cnt = try_cnt - 1
                        if try_cnt <= 0:
                            break
                    vidcap.release()
                    print(f'success:{success}')
                    if success:
                        # 如果文件名带有空格或英文会保存失败
                        imag = cv2.imwrite(pic_path, image)
                        print(f'imag:{imag}')

                        if imag:
                            if os.path.exists(pic_path):
                                print('预览截图成功')
                                return True
                            else:
                                print('图片读取成功，但找不到写的图片')
                        else:
                            # 如果失败尝试另一种方式保存图片
                            image = Image.fromarray(image)
                            image.save(pic_path)
                            if os.path.exists(pic_path):
                                print('预览截图成功')
                                return True

                    break
            print("sdk预览截图失败")
            return False
        finally:
            self.StopClientRecord(handle)

    # 待测试-已通过
    def StartPreview(self, channel: int=1, streamType: int=0, linkMode: int=0, ProtoType: int=0) -> int:
        '''
        预览
        参数：
            channel:通道号，从1开始
            streamType：第几码流，从0开始，0-主码流，1-子码流，2-码流3，3-虚拟码流，以此类推
            linkMode: 连接方式,0- TCP方式，1- UDP方式，2- MULTICAST多播方式，3- RTP方式，4- RTPoverRTSP，5- RTPoverHTTP，6- HRUDP（可靠传输）
            ProtoType: 应用层取流协议：0- 私有协议，1- RTSP协议。
        return int: 预览句柄，<0则预览失败，若>0为成功
        '''
        linkMode_dict = {'TCP': 0, 'UDP': 1, 'MULTICAST': 2, 'RTP': 3, 'RTPoverRTSP': 4, 'RTPoverHTTP': 5, 'HTTP': 5,
                         'HRUDP': 6, '0': 0, '1': 1, '2': 2, '3': 3, '4': 4, '5': 5, '6': 6}
        if linkMode not in list(linkMode_dict.keys()) and linkMode not in list(linkMode_dict.values()):
            raise Exception('StartPreview fail： 参数值linkMode错误')
        linkMode = linkMode_dict.get(linkMode, linkMode)
        previewParam = HikSdkStruct.NET_DVR_PREVIEWINFO()
        previewParam.lChannel = int(channel)
        previewParam.dwStreamType = int(streamType)
        previewParam.hPlayWnd = 0
        previewParam.dwLinkMode = int(linkMode)
        previewParam.bBlocked = 1
        previewParam.byPreviewMode = 0
        previewParam.byProtoType = int(ProtoType)
        realplay_handle = CHCNetSDK.NET_DVR_RealPlay_V40(self.gUserId, ctypes.byref(previewParam), None, None)
        if realplay_handle == -1:
            self.lastErr = CHCNetSDK.NET_DVR_GetLastError()
            print((self._get_last_error_msg()))

        return realplay_handle

    # 待测试-已通过
    def StartClientRecord(self, video_file_path: str, channel: int=1, streamType: int=0, linkMode: int=0,
                          ProtoType: int=0, raise_exception: bool=False, sleep_time: int=0.5) -> None:
        '''
        取流并保存录像
        参数：
            video_file_path: 要保存的录像文件路径
            channel:通道号，从1开始
            streamType：第几码流，从0开始，0-主码流，1-子码流，2-码流3，3-虚拟码流，以此类推
            linkMode: 连接方式,数字或英文皆可
                0- TCP，1- UDP，2- MULTICAST，3- RTP，4- RTPoverRTSP，5- RTPoverHTTP，6- HRUDP（可靠传输）
            ProtoType: 应用层取流协议：0- 私有协议，1- RTSP协议。
            raise_exception： 失败时是否报错
                True: 报错
                False: 只打印，不报错
            sleep_time: 开启预览后，等待几秒后开始保存录像,0为不等待,默认为1
            返回值:
                返回开启预览的句柄，<0时预览失败

        '''
        print('----StartClientRecord----')
        dir_path, file_name = os.path.split(video_file_path)
        print(f"dir_path={dir_path}, file_name={file_name}")
        if not os.path.exists(dir_path):
            print((dir_path, 'not exist,goto make dir'))
            os.makedirs(dir_path)
        realplay_handle = self.StartPreview(channel=int(channel), streamType=int(streamType), linkMode=linkMode,
                                            ProtoType=ProtoType)
        print(f'realplay_handle={realplay_handle}')
        if realplay_handle < 0:  # 句柄<0时预览失败
            if raise_exception:
                raise Exception(f'开启预览失败,{self._get_last_error_msg()}')
            else:
                return realplay_handle
        if int(sleep_time) > 0:
            time.sleep(int(sleep_time))

        system_encoding = locale.getpreferredencoding()  # 获取系统默认编码
        ret_value = CHCNetSDK.NET_DVR_SaveRealData(realplay_handle,
                                                   video_file_path.encode(system_encoding, 'ignore'))

        # # window系统使用utf-8容易出现创建文件失败
        # print(f"video_file_path(utf-8)={video_file_path.encode('utf-8', 'ignore')}")
        # ret_value = CHCNetSDK.NET_DVR_SaveRealData(realplay_handle,
        #                                            video_file_path.encode('utf-8', 'ignore'))
        # if not ret_value:
        #     ret_value = CHCNetSDK.NET_DVR_SaveRealData(realplay_handle,
        #                                                video_file_path.encode('gbk', 'ignore'))
        #     print(f"video_file_path(gbk)={video_file_path.encode('gbk', 'ignore')}")
        if not ret_value:
            self.lastErr = CHCNetSDK.NET_DVR_GetLastError()
            if raise_exception:
                raise Exception(f'保存预览录像失败,{self._get_last_error_msg()}')
            else:
                print((self._get_last_error_msg()))
        print(f'通道{channel} streamType={streamType}开始录像成功')
        return realplay_handle

    # 待测试-已通过
    def StopClientRecord(self, video_handle: int) -> None:
        '''
        停止录像
        :param video_handle: 预览句柄
        :return: None
        '''
        ret_value = CHCNetSDK.NET_DVR_StopSaveRealData(int(video_handle))
        print(f"StopClientRecord={ret_value}")
        if not ret_value:
            self.lastErr = CHCNetSDK.NET_DVR_GetLastError()
            print((self._get_last_error_msg()))
        else:
            print('停止录像成功')
        self.StopPreview(video_handle)

    # 待测试-已通过
    def StopPreview(self, realplay_handle=None) -> None:
        '''
        停止预览
        :param realplay_handle: 预览句柄
        :return: None
        '''
        ret = CHCNetSDK.NET_DVR_StopRealPlay(int(realplay_handle))
        if not ret:
            self.lastErr = CHCNetSDK.NET_DVR_GetLastError()
            print((self._get_last_error_msg()))
        global PlayM4_Port
        if PlayM4_Port != -1:
            print('free PlayM4_Port')
            PlayCtrl.PlayM4_Stop(PlayM4_Port)
            PlayCtrl.PlayM4_CloseStream(PlayM4_Port)
            PlayCtrl.PlayM4_FreePort(PlayM4_Port)
            PlayM4_Port = -1
        print("停止预览成功!")
        return

    # 这个几乎没怎么用，可以先不管
    def DP_RGB_Config(self, Type: int=6, SensorNo: int=1, iAdjustMentRange: int=-1,
                      int_R: int=0, int_G: int=0, int_B: int=0) -> (bool ,str):
        '''
        调节Sensor的参数
        参数：
            byType:调整模式：0- 上下，1- 左右，2- 旋转，3- 图像视场角，4- RGB调整 ，5- 亮度，6- RGB_EX调整
            bySensorNo:镜头号，从1开始，目前最多为8
            iAdjustMentRange：调整幅度，上下左右调整取值范围：[-100,100]，旋转调整取值范围：[-30,30]，图像视场角调整取值范围：[-10,10]
            byR,byG,byB:RGB参数，R（红色），G（绿色），B（蓝色），范围：0~255，byType为4时有效
        return [bool, str]: 是否执行成功，msg信息
        '''
        try:
            # 配置参数
            RGBParam = HikSdkStruct.NET_DVR_SENSOR_ADJUSTMENT()
            RGBParam.dwSize = sizeof(RGBParam)
            RGBParam.byType = int(Type)
            RGBParam.bySensorNo = int(SensorNo)
            RGBParam.iAdjustMentRange = int(iAdjustMentRange)
            RGBParam.byR = int_R
            RGBParam.byG = int_G
            RGBParam.byB = int_B

            RGBControlParam = HikSdkStruct.NET_DVR_STD_CONTROL()
            RGBControlParam.lpCondBuffer = cast(ctypes.addressof(RGBParam), ctypes.c_void_p)
            RGBControlParam.byDataType = 0
            RGBControlParam.dwCondSize = sizeof(RGBControlParam)
            # 给接口传参，当输出为1时表示成功，为0时表示失败
            RGB_handle = CHCNetSDK.NET_DVR_STDControl(self.gUserId, 3758, ctypes.byref(RGBControlParam))
            if not RGB_handle:
                self.lastErr = CHCNetSDK.NET_DVR_GetLastError()
                print((self._get_last_error_msg()))
            return True, ""

            # 接口暂未调通，不支持数据比对
            # RGBInfoParam = HikSdkStruct.NET_DVR_SENSOR_ADJUSTMENT_INFO()
            # RGBInfoParam.dwSize = sizeof(RGBInfoParam)

            # RGBConfiglParam = HikSdkStruct.NET_DVR_STD_CONFIG()
            # RGBConfiglParam.lpCondBuffer = ctypes.cast(SensorNo, ctypes.c_void_p)
            # RGBConfiglParam.dwCondSize = 8
            # RGBConfiglParam.lpOutBuffer = cast(ctypes.pointer(RGBInfoParam), ctypes.c_void_p)
            # RGBConfiglParam.dwOutSize = sizeof(RGBInfoParam)
            # RGBConfiglParam.byDataType = 0

            # # 获取镜头参数信息，比对是否与下发数据一致
            # RGB_Config_handle = CHCNetSDK.NET_DVR_GetSTDConfig(self.gUserId, 3763, ctypes.byref(RGBConfiglParam))
            # print(RGB_Config_handle)
            # if not RGB_Config_handle:
            #     self.lastErr = CHCNetSDK.NET_DVR_GetLastError()
            #     print((self._get_last_error_msg()))

        except Exception as e:
            print(traceback.print_exc())
            return False, f"{traceback.print_exc()}"

    # 这个几乎没怎么用，可以先不管
    def DP_GET_RGB_Config(self, ):
        '''
        预览
        参数：
            dwSize:结构体大小
            iPan:水平左右值
            iTilt:垂直上下值
            iRotation:旋转角度值
            iFieldAngle:图像视场角值
        '''

        previewParam = HikSdkStruct.tagNET_DVR_SENSOR_ADJUSTMENT_INFO()
        previewParam.dwSize = 512
        previewParam.iPan = 0
        previewParam.iTilt = 0
        previewParam.iRotation = 0
        previewParam.iFieldAngle = 0
        realplay_handle = CHCNetSDK.NET_DVR_STDControl(self.gUserId, None, ctypes.byref(previewParam))
        if not realplay_handle:
            self.lastErr = CHCNetSDK.NET_DVR_GetLastError()
            print((self._get_last_error_msg()))
        return realplay_handle

    # 待测试,使用频率不高, 优先级往后移
    def checkRecordContinuity(self, channel: int=1, start_time: str=None, stop_time: str=None, deviation: int=30):
        '''
        检查通道指定时间段内的录像连续性
        参数:
            channel: 通道号，缺省默认为1，即通道1
            start_time: 指定时间段的开始时间，输入时间格式字符串(str)，缺省为None, 默认为当天00:00:00
                字符串格式为: 'YYYY-MM-DD hh:mm:ss', 例如: '2013-09-17 09:30:30'
            stop_time: 指定时间段的结束时间，输入时间格式字符串(str)，缺省为None, 默认为当天23:59:59
                字符串格式为: 'YYYY-MM-DD hh:mm:ss', 例如: '2013-09-17 09:30:30'
            deviation: 录像文件时间间隔误差的上限值（不包含误差值），输入字符串(str)，缺省为0(单位：秒)，例如：0.12
        返回值:
              1.录像连续返回True
              2.录像不连续抛出异常信息，提示缺失录像的时间段，格式为：上一文件结束时间~下一文件开始时间
              3.找不到录像文件抛出异常信息
        SDK接口信息:
            SDK接口: NET_DVR_FindFile_V40、 NET_DVR_FindNextFile_V40
            结构体: NET_DVR_FILECOND_V40、NET_DVR_FINDDATA_V40
            命令码: 无
        作者：chenhuaguo
        '''
        lost_time = []
        if isinstance(channel, str) and channel.isdigit() and int(channel) > 0:
            channel = int(channel)
        elif isinstance(channel, int) and channel > 0:
            print('no action needed')
        else:
            message = '%s input parameter illegal: Wrong channel!' % self.ip
            raise Exception(message)
        if not start_time:
            start_time = time.strftime('%Y-%m-%d 00:00:00')
        if not stop_time:
            stop_time = time.strftime('%Y-%m-%d 23:59:59')
        stop_time_tmp = int(time.mktime(time.strptime(stop_time, "%Y-%m-%d %H:%M:%S")))
        start_time_tmp = int(time.mktime(time.strptime(start_time, "%Y-%m-%d %H:%M:%S")))
        if start_time_tmp > stop_time_tmp:
            raise Exception(
                'checkRecordContinuity input parameter illegal! start_time[%s] is later than stop_time[%s]' % (
                start_time, stop_time))

        # 按条件搜索指定通道指定时间段内所有的录像文件
        try:
            file_list = self.searchRecordByCondition(channel, 'All', start_time, stop_time, 0xff)
        except Exception as e:
            message = '%s, ch%s %s failed, %s' % (self.ip, channel, self._get_method_name(), e.args)
            # raise Exception(message)
            return message
        if len(file_list) < 1:  # 指定时间段找不到录像文件
            message = '%s 通道%d时间段: %s ~ %s 内找不到录像文件.' \
                      % (self.ip, channel, start_time, stop_time)
            # raise Exception(message)
            return message
        else:
            message = '%s 通道%d查询时间段: %s ~ %s:\r\n' % (self.ip, channel, start_time, stop_time)

            mk_end_time = time.mktime(time.strptime(file_list[-1]['FileEndTime'], '%Y-%m-%d %H:%M:%S'))
            mk_stop_time = time.mktime(time.strptime(stop_time, '%Y-%m-%d %H:%M:%S'))
            end_error = mk_stop_time - mk_end_time
            if end_error > 0 and end_error > int(deviation * 6):
                message = "录像不连续, 录像实际结束时间是 %s" % file_list[-1]['FileEndTime']
                # raise Exception(message)
                return message

            if len(file_list) > 1:  # 指定时间段内的文件不少于2个，逐个比较相邻两个文件
                for idx in range(1, len(file_list)):
                    last_end_time = time.mktime(time.strptime(file_list[idx - 1]['FileEndTime'], '%Y-%m-%d %H:%M:%S'))
                    next_start_time = time.mktime(time.strptime(file_list[idx]['FileBeginTime'], '%Y-%m-%d %H:%M:%S'))
                    error = next_start_time - last_end_time
                    # if last_end_time < next_start_time:
                    if error > 0:
                        lost_time.append(
                            '%s ~ %s' % (file_list[idx - 1]['FileEndTime'], file_list[idx]['FileBeginTime']))
                if lost_time:
                    message += '录像丢失时间段:%s' % ', '.join(lost_time)
                    # raise Exception(message)
                    return message

            message += '录像连续.'
            print(message)
            return True

    # 待测试-已通过
    def searchRecordByCondition(self, channel=1, record_type='All', start_time=None, stop_time=None, file_locked=0xff) -> dict:
        '''
        按条件搜索录像，获取文件信息字典列表
        参数:
            channel: 通道号，缺省默认为1，即通道1
            record_type: 录像类型, 输入字符串(str)，定义如下:
                All: 全部(缺省默认);
                Schedule: 定时录像;
                Motion Detect: 移动侦测;
                Alarm: 报警触发;
                Alarm|Motion: 报警触发或移动侦测;
                Alarm&Motion: 报警触发和移动侦测;
                Command: 命令触发;
                Manual: 手动录像;
                VCA Alarm: 智能报警录像;
                PIR Alarm: PIR报警;
                WIRELESS Alarm: 无线报警;
                CALLHELP Alarm: 呼救报警;
                PIR|WIRELESS|CALLHELP Alarm: PIR|无线报警|呼救报警;
                Intelligent Transportation: 智能交通事件
                Line Detection:越界侦测
                Field Detectuin:区域入侵
                Audio Exception:声音异常
                Scenechange Detection:场景变更侦测
                Intelligent Detection:智能侦测
                Face Detection:人脸侦测
                AlarmIO: 信号量
                ReturnBack: 回传
                ReturnBackRecord: 回迁录像
                Cover: 遮挡
                EneterArea: 进入区域侦测
                LeaveArea: 离开区域侦测
                Hover: 徘徊侦测
                HighDensity: 人员聚集侦测
                FastMove: 快速运动侦测
                Park: 停车侦测
                Left: 物品遗留侦测
                Take: 物品拿取侦测
                Fire: 火点检测
                Vandalproof: 防破坏检测
            start_time: 搜索开始时间，输入时间格式字符串(str)，缺省为None, 默认为当天00:00:00
                        字符串格式为: 'YYYY-MM-DD hh:mm:ss', 例如: '2013-09-17 09:30:30'
            stop_time: 搜索结束时间，输入时间格式字符串(str)，缺省为None, 默认为当天23:59:59
                       字符串格式为: 'YYYY-MM-DD hh:mm:ss', 例如: '2013-09-17 09:30:30'
            file_locked: 文件是否锁定，输入字符串(str)，定义如下:
                        All: 包括锁定和未锁定的所有文件(缺省默认);
                        Unlock: 未锁定的文件;
                        Lock: 锁定的文件
        返回值: 文件信息字典列表，字典键值包括:
                FileName: 文件名;
                FileBeginTime: 文件开始时间;
                FileEndTime: 文件结束时间;
                FileSize: 文件大小;
                RecordType: 录像类型
                Locked: 锁定标志
        用例编写示例:
            | Netsdk Search Record By Condition | channel=1 | record_type=All | start_time=None | stop_time=None | file_locked=All | DrawFrame=True |
            | Netsdk Search Record By Condition | 1 | All | None | None | All | DrawFrame=True |
        Python调用示例:
            netsdk_search_record_by_condition(channel=1, record_type='All', start_time=None, stop_time=None, file_locked='All', DrawFrame='True')
            netsdk_search_record_by_condition(channel=1, record_type='All', start_time=None, stop_time=None, file_locked='All', 'DrawFrame=True')
        SDK接口信息:
            SDK接口: NET_DVR_FindFile_V40、 NET_DVR_FindNextFile_V40
            结构体: NET_DVR_FILECOND_V40、NET_DVR_FINDDATA_V40
            命令码: 无
        作者:chenhuaguo
        '''
        print(
            f'searchRecordByCondition: channel={channel}, record_type={record_type}, start_time={start_time}, stop_time={stop_time}, file_locked={file_locked}')
        file_list = []
        file_condition = HikSdkStruct.NET_DVR_FILECOND_V40()
        find_data = HikSdkStruct.NET_DVR_FINDDATA_V40()
        message = ''

        # 搜索条件设置及参数有效性判断
        channel = int(channel)
        # 即时刷新通道录像索引(需设备支持)
        try:
            if not isinstance(channel, int) or channel <= 0:
                message = '%s input parameter illegal: Wrong channel!' % self.ip
                raise Exception(message)
            CHCNetSDK.NET_DVR_UpdateRecordIndex(self.gUserId, channel)
        except Exception as e:
            print(('*WARN* %s %s' % (self.ip, e.args)))
        file_condition.lChannel = channel
        # 录像类型

        if record_type not in record_type_map_for_search:
            message = '%s input parameter illegal: Wrong record_type!' % self.ip
            raise Exception(message)

        file_condition.dwFileType = record_type_map_for_search[record_type]
        # 文件是否锁定
        if file_locked != 0xff and file_locked != 0:
            message = '%s input parameter illegal: Wrong file_locked!' % self.ip
            raise Exception(message)
        file_condition.dwIsLocked = file_locked
        file_condition.dwUseCardNo = 0  # 不带卡号查找
        # 搜索起止时间
        if not start_time:
            start_time = time.strftime('%Y-%m-%d 00:00:00')
        if not stop_time:
            stop_time = time.strftime('%Y-%m-%d 23:59:59')
        stop_time_tmp = int(time.mktime(time.strptime(stop_time, "%Y-%m-%d %H:%M:%S")))
        start_time_tmp = int(time.mktime(time.strptime(start_time, "%Y-%m-%d %H:%M:%S")))
        if start_time_tmp > stop_time_tmp:
            raise Exception(
                'netsdk_search_record_by_condition input parameter illegal! start_time[%s] is later than stop_time[%s]' % (
                start_time, stop_time))
        try:
            print((f'search channel={channel} timesegment =%s~%s' % (start_time, stop_time)))
            file_condition.struStartTime = self._string_to_net_dvr_time(start_time)
            file_condition.struStopTime = self._string_to_net_dvr_time(stop_time)
        except Exception as e:
            raise Exception('netsdk_search_record_by_condition input parameter illegal! %s' % e.args)
        if time.strptime(start_time, '%Y-%m-%d %H:%M:%S') >= time.strptime(stop_time, '%Y-%m-%d %H:%M:%S'):
            raise Exception(
                'netsdk_search_record_by_condition input parameter illegal: start_time later than stop_time!')

        file_condition.byDrawFrame = 0  # 不抽帧
        file_condition.byFindType = 0  # 查询普通卷
        file_condition.byQuickSearch = 0  # 普通查询
        file_condition.dwVolumeNum = 0  # 卷号为0
        file_condition.bySpecialFindInfoType = 0  # 专有查询类型：0-无效

        # 按条件搜索录像
        time.sleep(2)
        file_handle = CHCNetSDK.NET_DVR_FindFile_V40(self.gUserId, byref(file_condition))
        if file_handle < 0:
            message = 'netsdk_search_record_by_condition failed, %s' % CHCNetSDK.NET_DVR_GetLastError()
            raise Exception(message)
        retry_times = 0  # 重试次数
        while retry_times <= 10:  # 重试不超过10次
            record_file = {}
            ret = CHCNetSDK.NET_DVR_FindNextFile_V40(file_handle, byref(find_data))
            status = find_file_status_map.get(ret, ret)

            if ret == HikSdkStruct.NET_DVR_FILE_SUCCESS:
                print('查找成功,获得文件信息')
                retry_times = 0
                record_file['FileName'] = find_data.sFileName.decode()
                record_file['FileBeginTime'] = self._net_dvr_time_to_string(find_data.struStartTime)
                record_file['FileEndTime'] = self._net_dvr_time_to_string(find_data.struStopTime)
                file_size = find_data.dwFileSize
                if file_size < 1024:
                    file_size = '%dB' % file_size
                elif file_size >= 1024 and file_size < 1024 * 1024:
                    file_size = '%dKB' % (file_size / 1024)
                else:
                    file_size = '%dMB' % (file_size / (1024 * 1024))
                record_file['FileSize'] = file_size
                record_file['Locked'] = find_data.byLocked
                record_file['RecordType'] = find_data.byFileType
                file_list.append(record_file)
            elif ret == HikSdkStruct.NET_DVR_ISFINDING:
                print('正在查找请等待。。。')
                time.sleep(3)
                retry_times += 1
            elif ret == HikSdkStruct.NET_DVR_NOMOREFILE or ret == HikSdkStruct.NET_DVR_FILE_NOFIND:
                if ret == HikSdkStruct.NET_DVR_NOMOREFILE:
                    print('没有更多的文件，查找结束')
                if ret == HikSdkStruct.NET_DVR_FILE_NOFIND:
                    print('未查找到文件')
                break
            else:
                print(f'NET_DVR_FindNextFile_V40 status={status}')
                message = 'netsdk_search_record_by_condition failed, %s\n' % CHCNetSDK.NET_DVR_GetLastError()
                print(message)
                break
        else:  # 重试超出限定次数
            message = 'netsdk_search_record_by_condition failed, retry times exceeded 10.\n'
            print(message)
        ret = CHCNetSDK.NET_DVR_FindClose_V30(file_handle)
        if not ret:
            message += 'netsdk_search_record_by_condition stop search failed, %s' % CHCNetSDK.NET_DVR_GetLastError()
            raise Exception(message)
        elif message:
            raise Exception(message.rstrip())
        if len(file_list) == 0:
            print(f'*WARN* There is no file match the query on channel {channel}.')
        elif len(file_list) >= 4000:
            print(f'*WARN* More than 4000 files match the query on channel {channel}.')
        print(f'file_list={file_list}')
        return file_list

    def _net_dvr_time_to_string(self, net_dvr_time):
        '''
        将NET_DVR_TIME结构体转换为字符串，格式为 'YYYY-MM-DD hh:mm:ss'
        参数:
            net_dvr_time: NET_DVR_TIME结构体
        返回值: 成功返回字符串，失败抛出错误信息
        SDK接口信息:
            SDK接口: 无
            结构体: NET_DVR_TIME
            命令码: 无
        '''
        try:
            time_string = '%04d-%02d-%02d %02d:%02d:%02d' % (
                net_dvr_time.dwYear,
                net_dvr_time.dwMonth,
                net_dvr_time.dwDay,
                net_dvr_time.dwHour,
                net_dvr_time.dwMinute,
                net_dvr_time.dwSecond)
        except Exception as e:
            message = "_net_dvr_time_to_string failed, %s" % e.args
            raise Exception(message)
        return time_string

    def _string_to_net_dvr_time(self, time_string):
        '''
        将格式为'YYYY-MM-DD hh:mm:ss'的字符串转换为NET_DVR_TIME结构体
        参数:
            time_string: 格式为'YYYY-MM-DD hh:mm:ss'的字符串
        返回值: 成功返回NET_DVR_TIME结构体，失败抛出错误信息
        SDK接口信息:
            SDK接口: 无
            结构体: NET_DVR_TIME
            命令码: 无
        '''
        try:
            print(f'time_string:{time_string}')
            struct_time = time.strptime(time_string, '%Y-%m-%d %H:%M:%S')
        except Exception as e:
            print(e)
            raise Exception('Error: Wrong time_string format')

        net_dvr_time = HikSdkStruct.NET_DVR_TIME()

        net_dvr_time.dwYear = struct_time.tm_year
        net_dvr_time.dwMonth = struct_time.tm_mon
        net_dvr_time.dwDay = struct_time.tm_mday
        net_dvr_time.dwHour = struct_time.tm_hour
        net_dvr_time.dwMinute = struct_time.tm_min
        net_dvr_time.dwSecond = struct_time.tm_sec

        return net_dvr_time

    def _string_to_net_dvr_time_v50(self, time_string):
        '''
        将格式为'YYYY-MM-DD hh:mm:ss'的字符串转换为NET_DVR_TIME结构体
        参数:
            time_string: 格式为'YYYY-MM-DD hh:mm:ss'的字符串
        返回值: 成功返回NET_DVR_TIME结构体，失败抛出错误信息
        SDK接口信息:
            SDK接口: 无
            结构体: NET_DVR_TIME
            命令码: 无
        '''
        try:
            struct_time = time.strptime(time_string, '%Y-%m-%d %H:%M:%S')
        except Exception as e:
            print(e)
            raise Exception('Error: Wrong time_string format')
        net_dvr_time = HikSdkStruct.NET_DVR_TIME_V50()
        net_dvr_time.wYear = struct_time.tm_year
        net_dvr_time.byMonth = struct_time.tm_mon
        net_dvr_time.byDay = struct_time.tm_mday
        net_dvr_time.byHour = struct_time.tm_hour
        net_dvr_time.byMinute = struct_time.tm_min
        net_dvr_time.bySecond = struct_time.tm_sec
        net_dvr_time.byISO8601 = 0
        # net_dvr_time.cTimeDifferenceH = 0
        # net_dvr_time.cTimeDifferenceM = 0
        return net_dvr_time

    # 待测试-已通过i
    def setupAlarmChan(self, level :int=0, alarm_info_type: str="new_alarm_type", deploy_type: str="realtime",
                       *string_para_set,  **keyword_para_set) -> int:
        '''
        启用布防
        参数:
            level:布防优先级:0- 一等级（高），1- 二等级（中），2- 三等级（低，保留）
            alarm_info_type: 上传报警信息类型(智能交通摄像机支持),默认old_alarm_type
                old_alarm_type: 老报警信息(NET_DVR_PLATE_RESULT)
                new_alarm_type: 新报警信息(NET_ITS_PLATE_RESULT)
            deploy_type: 布防类型，默认为realtime
                client: 客户端布防
                realtime: 实时布防
            string_para_set和keyword_para_set: 可变参数(0个或多个）传入待设置的参数及其参数值。
            支持设置的参数及值(传入的参数名称必须与之完全一致）如下:
                upload_way: 上传方式
                    normal: 普通方式上传(NET_DVR_ALARMINFO_V30),即demo上布防高级配置中的V30
                    variable_length: 以数据可变长方式上传(NET_DVR_ALARMINFO_V40)
                cvr: CVR上传报警信息回调结构体版本
                    V30:COMM_ALARM_DEVICE
                    V40:COMM_ALARM_DEVICE_V40
                vqd:VQD报警上传类型类型
                    normal: VQD诊断信息(NET_DVR_VQD_DIAGNOSE_INFO)
                    abnormal: VQD诊断异常信息(NET_DVR_VQD_ALARM)
                face: 人脸侦测报警信息类型
                    detect: 表示人脸侦测报警扩展(NET_DVR_FACE_DETECTION)
                    facesnap: 表示原先支持结构(NET_VCA_FACESNAP_RESULT)
                picture:是否上传图片
                    True:上传
                    False:不上传
                alarm_typeURL:报警图片数据类型，按位表示：
                    bit0-人脸抓拍(报警类型为COMM_UPLOAD_FACESNAP_RESULT)中图片数据上传类型：0-二进制传输，1-URL传输
                    bit1-EVENT_JSON(报警类型为COMM_VCA_ALARM)中图片数据上传类型：0-二进制传输，1-URL传输
                    bit2-人脸比对(报警类型为COMM_SNAP_MATCH_ALARM)中图片数据上传类型：0-二进制传输，1-URL传输
                    如果设备同时支持URL和二进制传输方式，可以布防的时候通过该参数指定上传的数据格式（二进制或者URL），选择URL传输方式时需要设备配置和启用云存储，否则仍默认以二进制数据格式传输。如果设备只支持URL方式，该参数赋值无效。
                    如：传入0就是000（bit0到bit2都是二进制），传入7就是111（bit0到bit2都是URL）
                brokenNetHttpEnable
                    表示是否启用断网续传数据确认机制，值：0-不开启，1-开启
                brokenNetHttp
                    断网续传类型（设备目前只支持一个断网续传布防连接），按位表示，值：0- 不续传，1- 续传
                    bit0- 车牌检测（IPC）
                    bit1- 客流统计（IPC）
                    bit2- 热度图统计（IPC）
                    bit3- 人脸抓拍（IPC）
                    bit4- 人脸对比（IPC）
                    bit5- JSON报警透传（IPC）
                    例如：byBrokenNetHttp&0x1==0 表示车牌检测结果不续传
                VMDPic: 移动侦测人车分类传图
                    True: 传图
                    False: 不传图
                NVRAlarmIPC: NVR全量布防IPC
                    True: 启用
                    False: 不启用
                taskno:任务处理号
        返回值: 设置成功返回True，设置失败抛出异常信息提示(1表示失败，其他值作为NET_DVR_CloseAlarmChan_V30函数的句柄参数)
        用例编写示例:
            | Netsdk Setup Alarm Chan | level=0 | alarm_info_type=old_alarm_type | upload_way=normal | cvr=V30 |
            | Netsdk Setup Alarm Chan | 0 | old_alarm_type | upload_way=normal | cvr=V30 |
        Python调用示例:
            netsdk_setup_alarm_chan(level=0, alarm_info_type="old_alarm_type", 'upload_way=normal', 'cvr=V30')
            netsdk_setup_alarm_chan(level=0, alarm_info_type="old_alarm_type", upload_way='normal', cvr='V30')
        SDK接口信息:
            SDK接口: NET_DVR_SetupAlarmChan_V41,NET_DVR_SetDVRMessageCallBack_V30
            结构体: NET_DVR_SETUPALARM_PARAM
            命令码: 无

        '''
        print('-------setupAlarmChan-------')
        print(f'self.ip={self.ip},self.gUserId={self.gUserId}')
        setupalarmCfg = HikSdkStruct.NET_DVR_SETUPALARM_PARAM_V50()
        setupalarmCfg.dwSize = sizeof(setupalarmCfg)
        setupalarmCfg.byLevel = int(level)
        if alarm_info_type in alarm_upload_type:
            setupalarmCfg.byAlarmInfoType = alarm_upload_type[alarm_info_type]
        else:
            setupalarmCfg.byAlarmInfoType = int(alarm_info_type)
        # 布防类型
        reverse_DeployType = {
            'client': 0,  # 客户端布防
            'realtime': 1,  # 实时布防
        }
        setupalarmCfg.byDeployType = reverse_DeployType[deploy_type]

        reverse_SubScription = {
            'client': 0,  # 客户端布防
            'realtime': 1,  # 实时布防
        }
        setupalarmCfg.byRetDevInfoVersion = 1
        setupalarmCfg.byRetVQDAlarmType = 1

        try:
            para_value_list = self._get_parameter_value_list(string_para_set, keyword_para_set)
        except Exception as e:
            message = '%s, %s failed, %s' % (self.ip, self._get_method_name(), str(e))
            raise Exception(message)

        for parameter, value in para_value_list:
            if parameter == "upload_way":
                print('setupalarmCfg.byRetAlarmTypeV40 =', setupalarmCfg.byRetAlarmTypeV40)
                if value in ALARM_UPLOAD_WAY:
                    setupalarmCfg.byRetAlarmTypeV40 = ALARM_UPLOAD_WAY[value]
                else:
                    setupalarmCfg.byRetAlarmTypeV40 = int(value)
            elif parameter == "cvr":
                if value in CVR_UPLOAD_STRU:
                    setupalarmCfg.byRetDevInfoVersion = CVR_UPLOAD_STRU[value]
                else:
                    setupalarmCfg.byRetDevInfoVersion = int(value)
            elif parameter == "vqd":
                if value in VQD_UPLAD_TYPE:
                    setupalarmCfg.byRetVQDAlarmType = VQD_UPLAD_TYPE[value]
                else:
                    setupalarmCfg.byRetVQDAlarmType = int(value)
            elif parameter == "face":
                if value in FACE_ALARM_INFO:
                    setupalarmCfg.byFaceAlarmDetection = FACE_ALARM_INFO[value]
                else:
                    setupalarmCfg.byFaceAlarmDetection = int(value)
            elif parameter == "picture":
                if value in reverse_Enable:
                    setupalarmCfg.bySupport = reverse_Enable[value]
                else:
                    setupalarmCfg.bySupport = int(value)
            elif parameter == "taskno":
                setupalarmCfg.wTaskNo = int(value)
            elif parameter == "alarm_typeURL":
                setupalarmCfg.byAlarmTypeURL = int(value)
            elif parameter == "brokenNetHttpEnable":
                setupalarmCfg.bySupport = 3
            elif parameter == "brokenNetHttp":
                setupalarmCfg.byBrokenNetHttp = 63
                # m_bChePaiBroken = 1
                # m_bKeLiuTongJiBroken = 1
                # m_bHotMapBroken = 1
                # m_bFaceSanpBroken = 1
                # m_bFaceMatchBroken = 1
                # m_bJsonBroken = 1
                # setupalarmCfg.byBrokenNetHttp = 0
                # setupalarmCfg.byBrokenNetHttp |= (m_bChePaiBroken << 0)
                # setupalarmCfg.byBrokenNetHttp |= (m_bKeLiuTongJiBroken << 1)
                # setupalarmCfg.byBrokenNetHttp |= (m_bHotMapBroken << 2)
                # setupalarmCfg.byBrokenNetHttp |= (m_bFaceSanpBroken << 3)
                # setupalarmCfg.byBrokenNetHttp |= (m_bFaceMatchBroken << 4)
                # setupalarmCfg.byBrokenNetHttp |= (m_bJsonBroken << 5)
                print('断网续传类型：' + str(setupalarmCfg.byBrokenNetHttp))
            elif parameter == "VMDPic":  # 移动侦测人车分类传图
                if value == 'True':
                    print(setupalarmCfg.bySubScription)
                    setupalarmCfg.bySubScription |= 0x80  # 移动侦测人车分类传图
                    print(setupalarmCfg.bySubScription)
            elif parameter == "NVRAlarmIPC":  # NVR全量布防IPC
                if value == 'True':
                    setupalarmCfg.bySupport |= 0x10  # NVR全量布防IPC

            else:
                raise Exception("Not support parameter " + parameter)
        # print('dddddddddd')
        # print(setupalarmCfg.dwSize)
        # print(setupalarmCfg.byLevel)
        # print(setupalarmCfg.byAlarmInfoType)
        # print(setupalarmCfg.byRetAlarmTypeV40)
        # print(setupalarmCfg.byRetDevInfoVersion)
        # print(setupalarmCfg.byRetVQDAlarmType)
        # setupalarmCfg.byFaceAlarmDetection = 1
        # print(setupalarmCfg.byFaceAlarmDetection)#1
        # setupalarmCfg.bySupport=4
        # print(setupalarmCfg.bySupport)#4
        # print(setupalarmCfg.byBrokenNetHttp)
        # print(setupalarmCfg.wTaskNo)
        # setupalarmCfg.byDeployType=0
        # print(setupalarmCfg.byDeployType)#0
        # print(setupalarmCfg.bySubScription)
        # print(setupalarmCfg.byBrokenNetHttpV60)
        # print(setupalarmCfg.byAlarmTypeURL)
        # print(setupalarmCfg.byCustomCtrl)
        # 启动布防前，需要调用注册回调函数的接口NET_DVR_SetDVRMessageCallBack_V30才能获取到上传的报警等信息
        # 同时,布防信息列表和计数需要清空
        global all_alarm_info_list, received_alarm_info_count
        del all_alarm_info_list[:]
        received_alarm_info_count = 0

        # CHCNetSDK.NET_DVR_SetDVRMessageCallBack_V30(setdvrmsg_callback_func, None)
        CHCNetSDK.NET_DVR_SetDVRMessageCallBack_V51(0, setdvrmsg_callback_func, None)
        data = '''<SubscribeEvent version="2.0" xmlns="http://www.isapi.org/ver20/XMLSchema"><eventMode>all</eventMode></SubscribeEvent>'''
        # m_pdata = c_char_p(data.encode())
        print(len(data))
        self.alarm_handle = CHCNetSDK.NET_DVR_SetupAlarmChan_V50(self.gUserId, byref(setupalarmCfg),
                                                                 data.encode('utf-8'), len(data))
        print('self.alarm_handle=', self.alarm_handle)
        # # 延时等待回调信息
        time.sleep(1)
        if self.alarm_handle == -1:
            raise Exception(self._get_last_error_msg())
        print('布防成功')
        return self.alarm_handle

    # 这个几乎没怎么用，可以先不管
    def netsdk_setup_alarm_chan(self, level=0, alarm_info_type="old_alarm_type", deploy_type="realtime",
                                *string_para_set, **keyword_para_set):
        '''
        启用布防
        参数:
            level:布防优先级:0- 一等级（高），1- 二等级（中），2- 三等级（低，保留）
            alarm_info_type: 上传报警信息类型(智能交通摄像机支持),默认old_alarm_type
                old_alarm_type: 老报警信息(NET_DVR_PLATE_RESULT)
                new_alarm_type: 新报警信息(NET_ITS_PLATE_RESULT)
            deploy_type: 布防类型，默认为realtime
                client: 客户端布防
                realtime: 实时布防
            string_para_set和keyword_para_set: 可变参数(0个或多个）传入待设置的参数及其参数值。
            支持设置的参数及值(传入的参数名称必须与之完全一致）如下:
                upload_way: 上传方式
                    normal: 普通方式上传(NET_DVR_ALARMINFO_V30),即demo上布防高级配置中的V30
                    variable_length: 以数据可变长方式上传(NET_DVR_ALARMINFO_V40)
                cvr: CVR上传报警信息回调结构体版本
                    V30:COMM_ALARM_DEVICE
                    V40:COMM_ALARM_DEVICE_V40
                vqd:VQD报警上传类型类型
                    normal: VQD诊断信息(NET_DVR_VQD_DIAGNOSE_INFO)
                    abnormal: VQD诊断异常信息(NET_DVR_VQD_ALARM)
                face: 人脸侦测报警信息类型
                    detect: 表示人脸侦测报警扩展(NET_DVR_FACE_DETECTION)
                    facesnap: 表示原先支持结构(NET_VCA_FACESNAP_RESULT)
                picture:是否上传图片
                    True:上传
                    False:不上传
                alarm_typeURL:报警图片数据类型，按位表示：
                    bit0-人脸抓拍(报警类型为COMM_UPLOAD_FACESNAP_RESULT)中图片数据上传类型：0-二进制传输，1-URL传输
                    bit1-EVENT_JSON(报警类型为COMM_VCA_ALARM)中图片数据上传类型：0-二进制传输，1-URL传输
                    bit2-人脸比对(报警类型为COMM_SNAP_MATCH_ALARM)中图片数据上传类型：0-二进制传输，1-URL传输
                    如果设备同时支持URL和二进制传输方式，可以布防的时候通过该参数指定上传的数据格式（二进制或者URL），选择URL传输方式时需要设备配置和启用云存储，否则仍默认以二进制数据格式传输。如果设备只支持URL方式，该参数赋值无效。
                uploadPic：按位表示，每一位取值表示不同的能力
                    表示二级布防是否上传图片，值：0-上传，1-不上传
                brokenNetHttpEnable：
                    表示是否启用断网续传数据确认机制，值：0-不开启，1-开启
                brokenNetHttp：断网续传类型（设备目前只支持一个断网续传布防连接），按位表示，值：0- 不续传，1- 续传
                    bit0- 车牌检测（IPC）
                    bit1- 客流统计（IPC）
                    bit2- 热度图统计（IPC）
                    bit3- 人脸抓拍（IPC）
                    bit4- 人脸对比（IPC）
                    bit5- JSON报警透传（IPC）
                    例如：byBrokenNetHttp&0x1==0 表示车牌检测结果不续传
                VMDPic: 移动侦测
                taskno:任务处理号
        返回值: 设置成功返回True，设置失败抛出异常信息提示
        用例编写示例:
            | Netsdk Setup Alarm Chan | level=0 | alarm_info_type=old_alarm_type | upload_way=normal | cvr=V30 |
            | Netsdk Setup Alarm Chan | 0 | old_alarm_type | upload_way=normal | cvr=V30 |
        Python调用示例:
            netsdk_setup_alarm_chan(level=0, alarm_info_type="old_alarm_type", 'upload_way=normal', 'cvr=V30')
            netsdk_setup_alarm_chan(level=0, alarm_info_type="old_alarm_type", upload_way='normal', cvr='V30')
        SDK接口信息:
            SDK接口: NET_DVR_SetupAlarmChan_V41,NET_DVR_SetDVRMessageCallBack_V30
            结构体: NET_DVR_SETUPALARM_PARAM
            命令码: 无

        '''
        setupalarmCfg = HikSdkStruct.NET_DVR_SETUPALARM_PARAM()
        setupalarmCfg.dwSize = sizeof(setupalarmCfg)
        setupalarmCfg.byLevel = int(level)
        if alarm_info_type in alarm_upload_type:
            setupalarmCfg.byAlarmInfoType = alarm_upload_type[alarm_info_type]
        else:
            setupalarmCfg.byAlarmInfoType = int(alarm_info_type)

        # 布防类型
        reverse_DeployType = {
            'client': 0,  # 客户端布防
            'realtime': 1,  # 实时布防
        }
        setupalarmCfg.byDeployType = reverse_DeployType['client']

        try:
            para_value_list = self._get_parameter_value_list(string_para_set, keyword_para_set)
        except Exception as e:
            message = '%s, %s failed, %s' % (self.ip, self._get_method_name(), e)
            raise Exception(message)

        for parameter, value in para_value_list:
            if parameter == "upload_way":
                if value in ALARM_UPLOAD_WAY:
                    setupalarmCfg.byRetAlarmTypeV40 = ALARM_UPLOAD_WAY[value]
                else:
                    setupalarmCfg.byRetAlarmTypeV40 = int(value)
            elif parameter == "cvr":
                if value in CVR_UPLOAD_STRU:
                    setupalarmCfg.byRetDevInfoVersion = CVR_UPLOAD_STRU[value]
                else:
                    setupalarmCfg.byRetDevInfoVersion = int(value)
            elif parameter == "vqd":
                if value in VQD_UPLAD_TYPE:
                    setupalarmCfg.byRetVQDAlarmType = VQD_UPLAD_TYPE[value]
                else:
                    setupalarmCfg.byRetVQDAlarmType = int(value)
            elif parameter == "face":
                if value in FACE_ALARM_INFO:
                    setupalarmCfg.byFaceAlarmDetection = FACE_ALARM_INFO[value]
                else:
                    setupalarmCfg.byFaceAlarmDetection = int(value)
            elif parameter == "picture":
                if value in reverse_Enable:
                    setupalarmCfg.bySupport = reverse_Enable[value]
                else:
                    setupalarmCfg.bySupport = int(value)
            elif parameter == "taskno":
                setupalarmCfg.wTaskNo = int(value)
            elif parameter == "alarm_typeURL":
                setupalarmCfg.byAlarmTypeURL = int(value)
            elif parameter == "brokenNetHttpEnable":
                setupalarmCfg.bySupport = 3
            elif parameter == "brokenNetHttp":
                setupalarmCfg.byBrokenNetHttp = 32
            else:
                raise Exception("Not support parameter " + parameter)
        # 启动布防前，需要调用注册回调函数的接口NET_DVR_SetDVRMessageCallBack_V30才能获取到上传的报警等信息
        # 同时,布防信息列表和计数需要清空
        global all_alarm_info_list, received_alarm_info_count
        del all_alarm_info_list[:]
        received_alarm_info_count = 0

        CHCNetSDK.NET_DVR_SetDVRMessageCallBack_V30(setdvrmsg_callback_func, None)
        self.alarm_handle = CHCNetSDK.NET_DVR_SetupAlarmChan_V41(self.gUserId, byref(setupalarmCfg))
        print('self.alarm_handle=', self.alarm_handle)
        # # 延时等待回调信息
        time.sleep(1)
        if self.alarm_handle == -1:
            raise Exception(self._get_last_error_msg())
        print('布防成功')
        return True

    # 这个几乎没怎么用，可以先不管
    def netsdk_get_alarm_info_result(self, type=None, start_time=None, stop_time=None):
        filter_list = [sub_dict for sub_dict in all_alarm_info_list]
        if type is not None:
            temp_tuple = type.split(",")
            filter_list = [sub_dict for sub_dict in all_alarm_info_list if sub_dict["Type"] in temp_tuple]

        if start_time is not None:
            try:
                start_time = datetime.datetime.strptime(start_time, "%Y-%m-%d %H:%M:%S")
            except Exception as e:
                print(e)
                raise Exception("Invalid start_time")
            filter_list = [sub_dict for sub_dict in filter_list if int((datetime.datetime.strptime(sub_dict["Time"],
                                                                                                   "%Y-%m-%d %H:%M:%S") - start_time).total_seconds()) >= 0]
        if stop_time is not None:
            try:
                stop_time = datetime.datetime.strptime(stop_time, "%Y-%m-%d %H:%M:%S")
            except Exception as e:
                print(e)
                raise Exception("Invalid stop_time")
            filter_list = [sub_dict for sub_dict in filter_list if int((datetime.datetime.strptime(sub_dict["Time"],
                                                                                                   "%Y-%m-%d %H:%M:%S") - stop_time).total_seconds()) <= 0]
        return filter_list

    # 待测试-已通过
    def closeAlarmChan(self, alarmHandle) -> int:
        """
        撤销布防上传通道
        :param alarmHandle: 报警布防句柄
        返回值：
            撤防成功True/失败False
        SDK接口信息:
            SDK接口: NET_DVR_CloseAlarmChan_V30
            结构体: 无
            命令码: 无
        """
        return_code = -1
        if alarmHandle is not None:
            return_code = CHCNetSDK.NET_DVR_CloseAlarmChan_V30(alarmHandle)
            if not return_code:
                print('撤防失败：return_code=' + str(return_code))
                raise Exception(self._get_last_error_msg())
        else:
            if self.alarm_handle is not None:
                return_code = CHCNetSDK.NET_DVR_CloseAlarmChan_V30(self.alarmHandle)
                if not return_code:
                    print('撤防失败：return_code=' + str(return_code))
                    raise Exception(self._get_last_error_msg())
            else:
                print('***WARN*** The Param "alarmHandle" is None')
        self.alarm_handle = None
        print('撤防成功')
        return return_code

    # 待测试-已通过
    def getAlarmInfoResult(self) -> list:
        """
        获取本次布防或监听接收到的报警信息列表(注意:每次开启布防或监听时会清空之前的报警信息列表)
        返回:
            报警信息列表
        SDK接口信息:
            SDK接口: 无
            结构体: 无
            命令码: 无
        """
        filter_list = [sub_dict for sub_dict in all_alarm_info_list]
        return filter_list

    # 待测试-已通过
    def logout(self) -> None:
        '''
        SDK退出登录
        :return: None
        '''
        print(f"logout:self.isInitOK={self.isInitOK}, self.loginHandleList={self.loginHandleList}")
        if self.isInitOK:
            print(('logout self.gUserId=', self.gUserId))
            ret = CHCNetSDK.NET_DVR_Logout(self.gUserId)
            self.isInitOK = False
            if not ret:
                message = 'logout failed:%s' % CHCNetSDK.NET_DVR_GetLastError()
                raise Exception(message)
            else:
                print('sdk logout success')

    def __del__(self):
        print(f'__del__ self.gUserId=={self.gUserId}')
        print(f"logout:self.isInitOK={self.isInitOK}, self.loginHandleList={self.loginHandleList}")
        self.logout()
        print("logout函数已执行结束!")

    def _netsdk_get_cound_security_cfg_file(self, password):
        """
        获取配置文件安全导出条件结构体
        参数:
            password: 加密密码
        返回值: 配置文件安全导出条件结构体
        """
        m_strucond = HikSdkStruct.NET_DVR_SECURITY_CFG_FILE_COND()
        m_strucond.dwSize = sizeof(HikSdkStruct.NET_DVR_SECURITY_CFG_FILE_COND)
        if len(password) > HikSdkStruct.NET_SDK_SECRETKEY_LEN:
            raise Exception("_netsdk_get_cound_security_cfg_file fail: Password length is out of range!")
        sys_encode = sys.getfilesystemencoding()  # 获取文件的系统编码
        m_strucond.szSecretKey = password.encode(sys_encode)
        # print(m_strucond.dwSize, m_strucond.szSecretKey)

        return m_strucond

    def _netsdk_upload_security_data(self, cmd, struCOND, input_path):
        """
            将加密数据文件通过密码解密后导入设备
            参数:
                cmd: 文件类型

                struCOND: 数据结构
                input_path: 导入的文件路径
            返回值: 无
            SDK接口信息:
                SDK接口: NET_DVR_UploadFile_V40
                结构体:  NET_DVR_SECURITY_CFG_FILE_COND
                命令码:  UPLOAD_SECURITY_CFG_FILE
        """
        if not os.path.exists(input_path):
            message = "_netsdk_upload_security_data fail, input_path '%s' is not exist !" \
                      % (input_path)
            raise Exception(message)
        sys_encode = sys.getfilesystemencoding()  # 获取文件的系统编码
        input_path = input_path.encode(sys_encode)
        inbuffSize = sizeof(struCOND)
        try:
            # print(self.gUserId, cmd, byref(struCOND), inbuffSize, input_path)
            return_code = CHCNetSDK.NET_DVR_UploadFile_V40(
                self.gUserId, cmd, byref(struCOND), inbuffSize, input_path, None, 0)
        except Exception as e:
            raise Exception("_netsdk_upload_security_data fail : %s" % str(e))
        if return_code < 0:
            raise Exception("_netsdk_upload_security_data fail : %s" % self._get_last_error_msg())
        Progress_dict = {1: 'upload success', 2: "updating", 3: "upload fail", 4: "network disconnection",
                         34: "secrityKey error"}
        progress = HikSdkStruct.DWORD()
        state = 0
        while True:

            time.sleep(3)
            try:
                state = CHCNetSDK.NET_DVR_GetUploadState(return_code, byref(progress))
            except Exception as e:
                print("***WARN*** NET_DVR_GetUploadState failed, %s  %s" % (type(e), str(e)))
                break

            print('NET_DVR_GetUploadState return=', state)

            state_str = Progress_dict.get(int(state), int(state))
            # print(state_str)

            if int(state) == 1:
                print("Upload Config File Success!")
                break
            elif int(state) == 2:
                print('updating...')
                continue
            else:
                raise Exception("_netsdk_upload_security_data failed, error: %s" % (state_str))

        return state

    def _netsdk_upload_AI_model(self, cmd, struCOND, input_path):
        """
            将加密数据文件通过密码解密后导入设备
            参数:
                cmd: 文件类型
                struCOND: 数据结构
                input_path: 导入的文件路径
            返回值: 无
            SDK接口信息:
                SDK接口: NET_DVR_UploadFile_V40
                结构体:  NET_DVR_AI_ALGORITHM_MODEL
                命令码:  UPLOAD_AI_ALGORITHM_MODEL
        """
        if not os.path.exists(input_path):
            message = "_netsdk_upload_ai_model fail, input_path '%s' is not exist !" \
                      % (input_path)
            raise Exception(message)
        sys_encode = sys.getfilesystemencoding()  # 获取文件的系统编码
        input_path = input_path.encode(sys_encode)
        inbuffSize = sizeof(struCOND)
        try:
            # print(self.gUserId, cmd, byref(struCOND), inbuffSize, input_path)
            return_code = CHCNetSDK.NET_DVR_UploadFile_V40(
                self.gUserId, cmd, byref(struCOND), inbuffSize, input_path, None, 0)
        except Exception as e:
            raise Exception("_netsdk_upload_ai_model fail : %s" % str(e))
        if return_code < 0:
            raise Exception("_netsdk_upload_ai_model fail : %s" % self._get_last_error_msg())
        Progress_dict = {1: 'upload success', 2: "updating", 3: "upload fail", 4: "network disconnection",
                         34: "secrityKey error"}
        progress = HikSdkStruct.DWORD()
        state = 0
        while True:

            time.sleep(3)
            try:
                state = CHCNetSDK.NET_DVR_GetUploadState(return_code, byref(progress))
            except Exception as e:
                print("***WARN*** NET_DVR_GetUploadState failed, %s  %s" % (type(e), str(e)))
                break

            print('NET_DVR_GetUploadState return=', state)

            state_str = Progress_dict.get(int(state), int(state))
            # print(state_str)

            if int(state) == 1:
                print("Upload Config File Success!")
                break
            elif int(state) == 2:
                print('updating...')
                continue
            else:
                raise Exception("_netsdk_upload_ai_model fail, error: %s" % (state_str))

        return state

    def _netsdk_download_security_data(self, cmd, struCOND, export_path=None):
        """
        导出指定加密数据
        参数:
            password: 加密的密码
            export_path: 配置文件本地保存路径
        返回值: 无
        SDK接口信息:
            SDK接口: NET_DVR_StartDownload
            结构体:
            命令码:
        """
        if export_path is None:
            raise Exception('_netsdk_download_security_data fail: export_path is none')
        # cmd = HikSdkStruct.NET_SDK_DOWNLOAD_SECURITY_CFG_FILE
        # struCOND = self._netsdk_get_cound_security_cfg_file(password)
        inbuffSize = sizeof(struCOND)
        print(('inbuffSize=', inbuffSize))

        # 参数有效性判断
        ill_char = set(r'\/:*?"<>|')  # 非法路径名字符集合
        if not isinstance(export_path, str) \
                or not os.path.isdir(os.path.split(str(export_path))[0]) \
                or len(set(os.path.split(str(export_path))[1]) & ill_char):
            message = '_netsdk_download_security_data fail : export_path is invalid!'
            raise Exception(message)
        sys_encode = sys.getfilesystemencoding()  # 获取文件的系统编码
        export_path = export_path.encode(sys_encode)
        # print('export_path=',export_path)
        # print(self.gUserId, cmd, byref(struCOND), inbuffSize, export_path)
        try:
            print((self.gUserId, cmd, byref(struCOND), inbuffSize, export_path))
            return_code = CHCNetSDK.NET_DVR_StartDownload(self.gUserId, cmd, byref(struCOND), inbuffSize, export_path)

        except Exception as e:
            raise Exception("NET_DVR_StartDownload fail : %s  %s" % (type(e), str(e)))
        if return_code < 0:
            raise Exception("NET_DVR_StartDownload fail : %s" % self._get_last_error_msg())

        progress = HikSdkStruct.DWORD()
        Progress_dict = {1: 'download success', 2: "downloading", 3: "download fail", 4: "network disconnection"}

        while True:

            time.sleep(5)
            try:
                state = CHCNetSDK.NET_DVR_GetDownloadState(return_code, byref(progress))
            except Exception as e:
                print(("***WARN*** NET_DVR_GetDownloadState failed, %s  %s" % (type(e), str(e))))
                break

            print(('NET_DVR_GetDownloadState return=', state))

            state_str = Progress_dict[int(state)]
            print(state_str)

            if int(state) == 1:
                try:
                    return_code = CHCNetSDK.NET_DVR_StopDownload(return_code)
                except Exception as e:
                    print(e)
                    print(('***WARN***NET_DVR_StopDownload fail,%s ' % self._get_last_error_msg()))
                break
            elif int(state) == 2:
                print(('progress=', progress))
                continue
            else:
                raise Exception("NET_DVR_StopDownload failed, %s" % (state_str))
                print(state_str)
                print(progress)

        return return_code

    # 待测试,使用频率不高, 优先级往后移
    def netsdk_download_security_cfg_file(self, password: str, export_path: str=None):
        """
        配置文件安全导出：将参数配置文件通过加密后导出至指定路径
        参数:
            password: 加密的密码
            export_path: 配置文件本地保存路径
        返回值: 无
        SDK接口信息:
            SDK接口: NET_DVR_StartDownload
            结构体:  NET_DVR_SECURITY_CFG_FILE_COND
            命令码:  NET_SDK_DOWNLOAD_SECURITY_CFG_FILE
        """

        cmd = HikSdkStruct.NET_SDK_DOWNLOAD_SECURITY_CFG_FILE
        struCOND = self._netsdk_get_cound_security_cfg_file(password)
        return_code = self._netsdk_download_security_data(cmd, struCOND, export_path)
        return return_code

    # 待测试,使用频率不高, 优先级往后移
    def netsdk_upload_security_cfg_file(self, file_password: str, input_path: str, reboot_dev: bool=True, **login_paras):
        """
            配置文件安全导入: 将参数配置文件通过密码解密后导入设备，导入完毕后设备默认重启
            参数:
                file_password: 加密的密码
                input_path:    要导入的配置文件路径
                reboot_dev:    是否重启设备, 默认为重启
                    True: 重启设备(默认)
                    False: 不重启设备
                login_paras:   以关键字参数(0个或多个）传入重启后登录设备的参数及其参数值，传入格式如下:
                            支持输入的参数如下(未输入的表示使用重启前的原值):
                    ip: 重启后登录设备所用的IP地址
                    port: 重启后登录设备所用的端口号
                    username: 重启后登录设备所用的用户名
                    password: 重启后登录设备所用的密码
            返回值: 无
            SDK接口信息:
                SDK接口: NET_DVR_UploadFile_V40
                结构体:  NET_DVR_SECURITY_CFG_FILE_COND
                命令码:  UPLOAD_SECURITY_CFG_FILE
        """

        struCOND = self._netsdk_get_cound_security_cfg_file(file_password)
        cmd = HikSdkStruct.UPLOAD_SECURITY_CFG_FILE

        self._netsdk_upload_security_data(cmd, struCOND, input_path)
        # 导入完毕后重启
        if str(reboot_dev) == "True":
            print(("Now Reboot Device: %s" % self.ip))
            try:
                self.netsdk_reboot_device()
            except Exception as e:
                print(('*WARN* %s' % e.args))

    # 待测试,使用频率不高, 优先级往后移
    def netsdk_export_config_file(self, export_path=None):
        '''
        不带密码导出参数配置文件至指定路径（绝对路径）
        参数:
            export_path: 保存参数配置文件的绝对路径(包含文件名)，字符串(str)格式。
                         缺省为None，表示使用默认路径'HITA_OUTPUT_PATH\\Data\\SaveRemoteCfgFile\\设备ip.cfg'
                         其中，'HITA_OUTPUT_PATH'从settings.py中获得
        返回值:
              export_path: 参数配置文件成功导出的绝对路径
        例子：
        | Netsdk login   |   ${IP}  |   ${Port}  |
        | Netsdk Export Config File |  export_path=d:\\\\${IP}.cfg     |   |
        SDK接口信息:
            SDK接口: NET_DVR_GetConfigFile
            结构体: 无
            命令码: 无
        作者: chenhuaguo
        '''
        # 参数处理及合法性判断
        if export_path is None:
            export_dir = 'c:\\SaveRemoteCfgFile'
            # 默认参数导出文件夹不存在时创建文件夹
            if not os.path.exists(export_dir):
                os.makedirs(export_dir)
            export_path = os.path.join(export_dir, '%s.cfg' % self.ip)
        ill_char = set(r'\/:*?"<>|')  # 非法路径名字符集合
        if not isinstance(export_path, str) \
                or not os.path.isdir(os.path.split(str(export_path))[0]) \
                or len(set(os.path.split(str(export_path))[1]) & ill_char):
            message = '%s, %s input parameter illegal: Wrong export_path!' % (
                self.ip, self._get_method_name())
            raise Exception(message)
        export_path = export_path.encode(sys_encode)
        # 导出参数配置文件
        ret = CHCNetSDK.NET_DVR_GetConfigFile(self.gUserId, export_path)
        if not ret:
            message = '%s export config file failed, %s' \
                      % (self.ip, self._get_last_error_msg())
            raise Exception(message)
        message = '%s export config file to %s successfully.' % (self.ip, export_path)
        print(message)
        return export_path

    # 待测试,使用频率不高, 优先级往后移
    def netsdk_import_config_file(self, import_path, reboot_dev=True, **login_paras):
        '''
        将指定路径（绝对路径）的参数配置文件不带密码导入至设备（默认自动重启）
        参数:
            import_path: 待导入的参数配置文件的绝对路径，输入字符串(str)
            reboot_dev: 是否重启设备，True-重启（缺省默认），False-不重启
                         对于会自动重启的设备，建议reboot_dev传入False
            login_paras: 以关键字参数(0个或多个）传入重启后登录设备的参数及其参数值，传入格式如下:
                        参数1=值1,参数2=值2, 参数3=值3, ...
                        例如: netsdk_import_config_file('e:/172.10.8.136.cfg', port=8000, username='admin')
                        支持输入的参数如下(未输入的表示使用重启前的原值):
                            ip: 重启后登录设备所用的IP地址
                            port: 重启后登录设备所用的端口号
                            username: 重启后登录设备所用的用户名
                            password: 重启后登录设备所用的密码
        返回值:
        SDK接口信息:
            SDK接口: NET_DVR_SetConfigFile
            结构体: 无
            命令码: 无
        作者: chenhuaguo
        '''
        # 参数处理及合法性判断
        if not isinstance(import_path, str) or not os.path.isfile(str(import_path)):
            message = '%s, %s input parameter illegal: Wrong import_path!' % (
                self.ip, self._get_method_name())
            raise Exception(message)
        import_path = import_path.encode(sys_encode)
        if reboot_dev in bool_map:
            reboot_dev = bool_map[reboot_dev]
        elif isinstance(reboot_dev, bool):
            print("reboot_dev is bool type, do nothing.")
        else:
            message = '%s, %s input parameter illegal: Wrong reboot_dev!' % (
                self.ip, self._get_method_name())
            raise Exception(message)
        # 导入参数配置文件
        ret = CHCNetSDK.NET_DVR_SetConfigFile(self.gUserId, import_path)
        if not ret:
            message = '%s import config file failed, %s' \
                      % (self.ip, self._get_last_error_msg())
            raise Exception(message)
        message = '%s import config file from %s successfully.' % (self.ip, import_path)
        print(message)
        if reboot_dev:
            try:
                self.netsdk_reboot_device(True, 600, **login_paras)
            except Exception as e:
                print(('*WARN* %s' % e.args))
        return ret

    # 这个几乎没怎么用，可以先不管
    def netsdk_download_fd_data(self, fdid, check_code, export_path=None):
        """
        导出指定人脸库的数据文件
        参数:
            check_code: 验证码
            export_path: 配置文件本地保存路径
        返回值: 无
        SDK接口信息:
            SDK接口: NET_DVR_StartDownload
            结构体:
            命令码:  NET_SDK_DOWNLOAD_FD_DATA
        """
        if len(check_code) > HikSdkStruct.NET_SDK_CHECK_CODE_LEN:
            raise Exception("netsdk_download_fd_data fail: check_code length is out of range!")
        if os.path.exists(export_path):  # 若重复导出到同名文件，可能会导致导入人脸数据失败
            raise Exception(f"netsdk_download_fd_data fail: {export_path} already exists,please change export_path!")
        cmd = HikSdkStruct.NET_SDK_DOWNLOAD_FD_DATA
        struCOND = HikSdkStruct.NET_DVR_FD_DATA_COND()
        struCOND.dwSize = sizeof(HikSdkStruct.NET_DVR_FD_DATA_COND)

        sys_encode = sys.getfilesystemencoding()  # 获取文件的系统编码
        struCOND.szFDID = str(fdid).encode(sys_encode)
        # tmp = create_string_buffer(str(check_code).encode(sys_encode),HikSdkStruct.NET_SDK_CHECK_CODE_LEN)

        struCOND.szCheckCode = b'Acdh111123'  # str(check_code).encode()
        struCOND.szLoginPassword = str(self.password).encode(sys_encode)

        return_code = self._netsdk_download_security_data(cmd, struCOND, export_path)
        return return_code

    # 这个几乎没怎么用，可以先不管
    def netsdk_upload_fd_data(self, fdid, check_code, input_path, cover=0):
        """
            导入人脸数据到人脸库
            参数:
                input_path:    要导入的配置文件路径
                fdid 人脸库ID(设备自动生成的FDID或者是自定义的customFaceLibID)，唯一标识
                check_code 校验码
                cover 是否覆盖式导入(人脸库存储满的情况下强制覆盖导入时间最久的图片数据)：0- 否，1- 是 ,默认0
            返回值: 无
            SDK接口信息:
                SDK接口: NET_DVR_UploadFile_V40
                结构体:  NET_DVR_FD_DATA_COND
                命令码:  UPLOAD_FD_DATA
        """
        cmd = HikSdkStruct.UPLOAD_FD_DATA

        struCOND = HikSdkStruct.NET_DVR_FD_DATA_COND()
        struCOND.dwSize = sizeof(HikSdkStruct.NET_DVR_FD_DATA_COND)
        if len(check_code) > HikSdkStruct.NET_SDK_CHECK_CODE_LEN:
            raise Exception("netsdk_upload_fd_data fail: check_code length is out of range!")
        sys_encode = sys.getfilesystemencoding()  # 获取文件的系统编码
        struCOND.szFDID = str(fdid).encode(sys_encode)
        struCOND.szCheckCode = str(check_code).encode(sys_encode)
        struCOND.byCover = int(cover)
        struCOND.szLoginPassword = str(self.password).encode(sys_encode)

        self._netsdk_upload_security_data(cmd, struCOND, input_path)

    # 这个几乎没怎么用，可以先不管
    def netsdk_upload_AI_model(self, input_path, label, pLicense=""):
        """
            导入人脸数据到人脸库
            参数:
                input_path:    要导入的配置文件路径
                label:         导入模型的Label
            返回值: 无
            SDK接口信息:
                SDK接口: NET_DVR_UploadFile_V40
                结构体:  NET_DVR_AI_ALGORITHM_MODEL
                命令码:  UPLOAD_AI_ALGORITHM_MODEL
        """
        try:
            cmd = HikSdkStruct.UPLOAD_AI_ALGORITHM_MODEL
            struCOND = HikSdkStruct.tagNET_DVR_AI_ALGORITHM_MODEL()
            struCOND.dwSize = sizeof(struCOND)
            label = json.dumps(label, ensure_ascii=False).replace('True', "true").encode("utf-8")
            struCOND.pDescribeBuffer = ctypes.create_string_buffer(label)
            struCOND.dwDescribeLength = len(label)
            pLicense = pLicense.encode("utf-8")
            struCOND.pLicenseKeyBuffer = ctypes.create_string_buffer(pLicense)
            struCOND.dwLicenseKeyLength = len(pLicense)
            if self._netsdk_upload_AI_model(cmd, struCOND, input_path) != -1:
                print("导入模型成功")
                return True
            print("导入ai模型失败")
        except Exception as e:
            print("导入ai模型异常" + str(e))
        return False

    # 待测试-已通过
    def netsdk_reboot_device(self, waiting_roboot_finish: bool=True, reconnect_timeout: int=600, **login_paras):
        '''
        通过SDK重启设备
        如果waiting_roboot_finish=True，并在reconnect_timeout时间范围内尝试重新登录
        参数:
            waiting_roboot_finish : 是否等待重启完成，默认等待； False即不等待。其他参数只在waiting_roboot_finish为True时有效。
            reconnect_timeout: 重启后重新登录设备的超时时间，单位: 秒，超出时间范围仍未登录成功的抛出异常
            login_paras: 以关键字参数(0个或多个）传入重启后登录设备的参数及其参数值，传入格式如下:
                        参数1=值1,参数2=值2, 参数3=值3, ...
                        例如: netsdk_reboot_device(port=8000, username='admin')
                        支持输入的参数如下(未输入的表示使用重启前的原值):
                            ip: 重启后登录设备所用的IP地址
                            port: 重启后登录设备所用的端口号
                            username: 重启后登录设备所用的用户名
                            password: 重启后登录设备所用的密码
        返回值:
        SDK接口信息:
            SDK接口: NET_DVR_RebootDVR
            结构体: 无
            命令码: 无
        '''
        if isinstance(reconnect_timeout, str) and reconnect_timeout.isdigit() and int(reconnect_timeout) > 0:
            reconnect_timeout = int(reconnect_timeout)
        elif isinstance(reconnect_timeout, int) and reconnect_timeout > 0:
            print("reconnect_timeout is valid int type , do nothing.")
        else:
            message = 'netsdk_reboot_device failed: Wrong reconnect_timeout!'
            raise Exception(message)
        # 重启设备
        ret = CHCNetSDK.NET_DVR_RebootDVR(self.gUserId)
        if not ret:
            raise Exception("netsdk_reboot_device failed, %s" % self._get_last_error_msg())
        print(('%s is rebooting.' % self.ip))

        if str(waiting_roboot_finish) == 'True':
            user_id_temp = self.gUserId
            begin = time.time()
            wait_time = 10  # 每次重连失败后的等待时间（单位：秒）
            time.sleep(40)  # 发送上述的那个重启接口后，可能会有延时，因此第一次登录多等待一会
            while time.time() - begin < reconnect_timeout:
                # print(time.time() - begin)
                time.sleep(wait_time)

                login_para_dict = {
                    'ip': self.ip,
                    'port': self.port,
                    'username': self.username,
                    'password': self.password
                }
                err_key = [key for key in login_paras if key not in login_para_dict]
                if err_key:
                    message = 'Not support parameter: %s' % ','.join(err_key)
                    raise Exception(message)

                login_para_dict.update(login_paras)
                ip = login_para_dict['ip']
                port = int(login_para_dict['port'])
                username = login_para_dict['username']
                password = login_para_dict['password']
                print(('relogin info =', ip, port, username, password))
                self.loginInfo = HikSdkStruct.NET_DVR_USER_LOGIN_INFO()
                self.deviceInfo = HikSdkStruct.NET_DVR_DEVICEINFO_V40()
                print(("sizeof(self.loginInfo)", ctypes.sizeof(self.loginInfo)))
                print(("sizeof(self.deviceInfo)", ctypes.sizeof(self.deviceInfo)))
                self.loginInfo.sDeviceAddress = ip.encode('utf-8')
                self.loginInfo.byUseTransport = c_uint8(0)
                self.loginInfo.bUseAsynLogin = c_int32(0)
                self.loginInfo.byLoginMode = c_uint8(0)
                self.loginInfo.sUserName = username.encode('utf-8')
                self.loginInfo.wPort = c_ushort(port)
                self.loginInfo.sPassword = password.encode('utf-8')
                # 登陆
                if self.b_use_https:
                    # https, 8443端口

                    self.loginInfo.byHttps = c_uint8(1)
                    self.gUserId = CHCNetSDK.NET_DVR_Login_V40(ctypes.pointer(self.loginInfo),
                                                               ctypes.pointer(self.deviceInfo))
                    self.loginHandleList.append(self.gUserId)
                else:
                    self.loginInfo.byHttps = c_uint8(0)
                    self.gUserId = CHCNetSDK.NET_DVR_Login_V40(ctypes.pointer(self.loginInfo),
                                                               ctypes.pointer(self.deviceInfo))
                    self.loginHandleList.append(self.gUserId)
                    # self.gUserId = CHCNetSDK.NET_DVR_Login_V30(ip, port, username, password, ctypes.byref(self.userInfo))
                if self.gUserId < 0:  # 登陆失败则继续循环
                    print(('*INFO* %s connect failed, retry.' % self.ip))
                    continue
                print(('%s reboot and login success, gUserId = %s ' % (self.ip, str(self.gUserId))))
                # 登陆成功后注销
                self.logout()
                break  # 连接成功退出循环
            else:
                error = self._get_last_error_msg()
                message = '%s login failed after reboot, %s' % (self.ip, error)
                raise Exception(message)

            self.gUserId = user_id_temp
            self.loginHandleList.append(self.gUserId)
        return True

    # 待测试-通过
    def netsdk_get_device_info_cfg(self, *parameters) -> dict:
        '''
        获取设备登陆时的设备参数
        参数:
            parameters: 设备参数元组, 输入字符串(str)，定义如下(多个字符串之间逗号隔开，如:'SerialNumber'，'AlarmInPortNum'):
                SerialNumber: 序列号
                AlarmInPortNum: 模拟报警输入个数
                AlarmOutPortNum: 模拟报警输出个数
                DiskNum: 硬盘个数
                DVRType: 设备类型
                ChanNum: 设备模拟通道个数
                StartChan: 模拟通道的起始通道号
                AudioChanNum: 设备语音通道数
                IPChanNum: 设备最大数字通道个数
                ZeroChanNum: 零通道编码个数
                MainProto: 主码流传输协议类型:0- private，1- rtsp，2- 同时支持私有协议和rtsp协议取流
                SubProto: 子码流传输协议类型:0- private，1- rtsp，2- 同时支持私有协议和rtsp协议取流
                DevType: 设备型号
                StartDChan: 起始数字通道号，0表示无数字通道
                StartDTalkChan: 起始数字对讲通道号，区别于模拟对讲通道号，0表示无数字对讲通道
                HighDChanNum: 数字通道个数
                LanguageType:
                    0:表示老设备，不支持该字段
                    1:中文
                    2:英文
                    3:中英文(都支持)
                MultiStreamProto: 是否支持多码流，按位表示，位与结果:0-不支持，1-支持
        返回值: 设备参数字典
        Python调用示例:
            return_dict = netsdk_get_device_info_cfg('SerialNumber', 'AlarmInPortNum', 'AlarmOutPortNum', 'DiskNum')
        SDK接口信息:
            SDK接口: 无
            结构体: NET_DVR_DEVICEINFO_V30
            命令码: 无
        '''
        deviceInfoV30 = self.deviceInfo.struDeviceV30
        parameter_value_dict = {}

        if not parameters:
            parameters = ['SerialNumber', 'AlarmInPortNum', 'AlarmOutPortNum', 'DiskNum', 'DVRType',
                          'ChanNum', 'StartChan', 'AudioChanNum', 'IPChanNum', 'ZeroChanNum', 'MainProto',
                          'SubProto', 'DevType', 'StartDChan', 'StartDTalkChan', 'HighDChanNum', 'LanguageType',
                          'MultiStreamProto']

        for parameter in parameters:
            if parameter == "SerialNumber":
                parameter_value_dict["SerialNumber"] = utils.gbk_cbytearray_to_unicode(deviceInfoV30.sSerialNumber)
            elif parameter == "AlarmInPortNum":
                parameter_value_dict["AlarmInPortNum"] = deviceInfoV30.byAlarmInPortNum
            elif parameter == "AlarmOutPortNum":
                parameter_value_dict["AlarmOutPortNum"] = deviceInfoV30.byAlarmOutPortNum
            elif parameter == "DiskNum":
                parameter_value_dict["DiskNum"] = deviceInfoV30.byDiskNum
            elif parameter == "DVRType":
                parameter_value_dict["DVRType"] = deviceInfoV30.byDVRType
            elif parameter == "ChanNum":
                parameter_value_dict["ChanNum"] = deviceInfoV30.byChanNum
            elif parameter == "StartChan":
                parameter_value_dict["StartChan"] = deviceInfoV30.byStartChan
            elif parameter == "AudioChanNum":
                parameter_value_dict["AudioChanNum"] = deviceInfoV30.byAudioChanNum
            elif parameter == "IPChanNum":
                parameter_value_dict["IPChanNum"] = deviceInfoV30.byIPChanNum
            elif parameter == "ZeroChanNum":
                parameter_value_dict["ZeroChanNum"] = deviceInfoV30.byZeroChanNum
            elif parameter == "MainProto":
                parameter_value_dict["MainProto"] = deviceInfoV30.byMainProto
            elif parameter == "SubProto":
                parameter_value_dict["SubProto"] = deviceInfoV30.bySubProto
            elif parameter == "DevType":
                parameter_value_dict["DevType"] = deviceInfoV30.wDevType
            elif parameter == "StartDChan":
                parameter_value_dict["StartDChan"] = deviceInfoV30.byStartDChan
            elif parameter == "StartDTalkChan":
                parameter_value_dict["StartDTalkChan"] = deviceInfoV30.byStartDTalkChan
            elif parameter == "HighDChanNum":
                parameter_value_dict["HighDChanNum"] = deviceInfoV30.byHighDChanNum
            elif parameter == "LanguageType":
                parameter_value_dict["LanguageType"] = deviceInfoV30.byLanguageType
            elif parameter == "MultiStreamProto":
                parameter_value_dict["MultiStreamProto"] = deviceInfoV30.byMultiStreamProto
            else:
                raise Exception("Not support parameter " + parameter)

        return parameter_value_dict

    # 待测试-通过
    def getUserId(self):
        """
        返回登陆的userID
        """
        return self.gUserId

    # 这个几乎没怎么用，可以先不管
    def set_upgrade_net_env(self, net_env=0):
        """
            设置远程升级时网络环境
            net_env:0-局域网环境
            net_env:1-广域网环境
            返回值:成功-True
        """
        ret = CHCNetSDK.NET_DVR_SetNetworkEnvironment(int(net_env))
        if not ret:
            message = 'set_upgrade_net_env failed:%s' % CHCNetSDK.NET_DVR_GetLastError()
            raise Exception(message)
        return True

    # 这个几乎没怎么用，可以先不管
    def set_upgrade_byFastUpgrade(self, byFastUpgrade=1):
        """
            设置升级是否为快速升级模式
            byFastUpgrade: 0:默认升级速度，1:快速升级模式
            以实测619M升级包为例，默认升级模式需要20分钟左右时间，快速升级模式需要7分钟左右
        """
        upDict = {0: "普通升级", 1: "快速升级"}
        try:
            setSDKLocalCfg = HikSdkStruct.NET_DVR_LOCAL_GENERAL_CFG()

            # flag = CHCNetSDK.NET_DVR_GetSDKLocalCfg(17, byref(setSDKLocalCfg))
            # print('flag=', flag)
            # print(setSDKLocalCfg)

            setSDKLocalCfg.byFastUpgrade = int(byFastUpgrade)

            flag = CHCNetSDK.NET_DVR_SetSDKLocalCfg(17, byref(setSDKLocalCfg))
            print('flag=', flag)

            if not flag:
                print(f"配置SDK升级模式为{upDict[int(byFastUpgrade)]}失败，{self._get_last_error_msg()}")
                return False
            print(f"配置SDK升级模式为{upDict[int(byFastUpgrade)]}成功!")
            return True
        except Exception as e:
            traceback.print_exc()
            print(f"配置SDK升级模式为{upDict[int(byFastUpgrade)]}，{str(e)}")
            return False

    # 这个几乎没怎么用，可以先不管
    def net_upgrade(self, file_name=None):
        """
        设备远程升级
        file_name:升级包所在路径
        返回值:成功-True
        """
        print("开始远程升级...")
        if not file_name:
            message = 'net_upgrade failed,upgrade file name : %s' % file_name
            raise Exception(message)
        upgradeHandle = CHCNetSDK.NET_DVR_Upgrade(self.gUserId, file_name.encode())
        if upgradeHandle == -1:
            # code = CHCNetSDK.NET_DVR_GetLastError()
            ret = self._get_last_error_msg()
            message = 'net upgrade failed:%s' % ret
            raise Exception(message)
        else:
            # 等待升级完成
            while True:
                upgradeState = CHCNetSDK.NET_DVR_GetUpgradeState(int(upgradeHandle))
                # 返回2表示正在升级，不为2时表示升级操作已结束
                if upgradeState != 2:
                    # 关闭远程升级句柄
                    ret = CHCNetSDK.NET_DVR_CloseUpgradeHandle(int(upgradeHandle))
                    if not ret:
                        message = 'NET_DVR_CloseUpgradeHandle failed:%s' % self._get_last_error_msg()
                        raise Exception(message)
                    if upgradeState == 1:
                        print("升级成功")
                        for i in range(3):
                            ret = CHCNetSDK.NET_DVR_RebootDVR(self.gUserId)
                            if not ret:
                                message = 'NET_DVR_RebootDVR failed:%s' % self._get_last_error_msg()
                                print(message)
                                if i == 2:
                                    raise Exception(message)
                                else:
                                    print('try again...')
                                    time.sleep(3)
                                    continue
                            else:
                                break
                    elif upgradeState == 3:
                        print("升级失败")
                    elif upgradeState == 4:
                        print("网络断开,状态未知")
                    elif upgradeState == 5:
                        print("升级文件语言版本不匹配")
                    elif upgradeState == 7:
                        print("升级包类型不匹配")
                    elif upgradeState == 8:
                        print("升级包版本不匹配")
                    break
                else:
                    ret = CHCNetSDK.NET_DVR_GetUpgradeProgress(int(upgradeHandle))
                    if ret == -1:
                        message = 'NET_DVR_GetUpgradeProgress failed:%s' % ret
                        raise Exception(message)
                    print(("正在升级...[%d/100]" % ret))
                    time.sleep(2)
            if upgradeState == 1:
                return True
            else:
                return False

    # 待测试-已通过
    def net_upgrade_return_state(self, file_name: str=None) -> int:
        """
        设备远程升级
        file_name:升级包所在路径, 升级文件(dav)而非压缩包路径
        返回值:升级状态
            1- 升级成功
            2- 正在升级
            3- 升级失败
            4- 网络断开，状态未知
            5- 升级文件语言版本不匹配
            6- 升级写flash失败
            7- 升级包类型不匹配
            8- 升级包版本不匹配

        """
        print("开始远程升级...")
        if not file_name:
            message = 'net_upgrade_return_state failed,upgrade file name : %s' % file_name
            raise Exception(message)
        upgradeHandle = CHCNetSDK.NET_DVR_Upgrade(self.gUserId, file_name.encode())

        if upgradeHandle == -1 and int(CHCNetSDK.NET_DVR_GetLastError()) != 1102:  # 1102 设备正在升级
            ret = self._get_last_error_msg()
            message = 'net_upgrade_return_state failed:%s' % ret
            raise Exception(message)
        else:
            # 等待升级完成
            while True:
                upgradeState = CHCNetSDK.NET_DVR_GetUpgradeState(int(upgradeHandle))
                if upgradeState == -1:
                    ret = self._get_last_error_msg()
                    message = 'get net upgrade state failed:%s' % ret
                    raise Exception(message)
                # 返回2表示正在升级，不为2时表示升级操作已结束
                if upgradeState != 2:
                    # 关闭远程升级句柄
                    ret = CHCNetSDK.NET_DVR_CloseUpgradeHandle(int(upgradeHandle))
                    if not ret:
                        message = 'NET_DVR_CloseUpgradeHandle failed:%s' % self._get_last_error_msg()
                        raise Exception(message)
                    if upgradeState == 1:
                        print("升级成功")
                        for i in range(5):
                            ret = CHCNetSDK.NET_DVR_RebootDVR(self.gUserId)
                            if not ret:
                                message = 'NET_DVR_RebootDVR failed:%s' % self._get_last_error_msg()
                                print(message)
                                if i == 2:
                                    raise Exception(message)
                                else:
                                    print('try again...')
                                    time.sleep(3)
                                    continue
                            else:
                                break

                    elif upgradeState == 3:
                        print("升级失败")
                    elif upgradeState == 4:
                        print("网络断开,状态未知")
                    elif upgradeState == 5:
                        print("升级文件语言版本不匹配")
                    elif upgradeState == 7:
                        print("升级包类型不匹配")
                    elif upgradeState == 8:
                        print("升级包版本不匹配")
                    break
                else:
                    ret = CHCNetSDK.NET_DVR_GetUpgradeProgress(int(upgradeHandle))
                    if ret == -1:
                        message = 'NET_DVR_GetUpgradeProgress failed:%s' % ret
                        raise Exception(message)
                    print("正在升级...[%d/100],升级的包为%s" % (ret, file_name))
                    time.sleep(2)
            return upgradeState

    # 没有使用，先不管
    def get_configFile(self):
        class outBuf(Structure):
            _fields_ = [("value", c_ubyte * 2048 * 1024)]

        cfgBuf = outBuf()
        pReturnSize = c_uint(0)
        print("get config file")
        ret = CHCNetSDK.NET_DVR_GetConfigFile_V30(self.gUserId, byref(cfgBuf), c_uint(2048), byref(pReturnSize))
        if not ret:
            ret = self._get_last_error_msg()
            message = 'NET_DVR_GetConfigFile_V30 failed:%s' % ret
            raise Exception(message)
        f = open('./devCfg', 'wb+')
        f.write(cfgBuf.value)
        f.close()

    # 待测试,使用频率不高, 优先级往后移
    def netsdk_set_activate_cfg(self, ip, port, password):
        """
        激活设备
        参数:
            ip: 设备ip地址
            port: 设备端口号
            password: 设备初始密码，密码长度和范围根据具体设备而定，支持中文
        返回值: 激活成功返回True，失败抛出异常
        SDK接口信息:
            结构体: NET_DVR_ACTIVATECFG
            命令码: 无
            SDK接口: NET_DVR_ActivateDevice
        """
        ip = str(ip)
        port = int(port)
        # password = password.encode()
        m_strudevcfg = HikSdkStruct.NET_DVR_ACTIVATECFG()
        m_strudevcfg.sPassword = utils.string_to_cbytearray(password, HikSdkStruct.PASSWD_LEN)
        print('m_strudevcfg.sPassword =', m_strudevcfg.sPassword)
        m_strudevcfg.dwSize = sizeof(HikSdkStruct.NET_DVR_ACTIVATECFG)
        try:
            return_code = CHCNetSDK.NET_DVR_ActivateDevice(ip.encode(), port, byref(m_strudevcfg))
            print(return_code)
        except Exception as e:
            message = '%s, %s failed, %s' % (
                self.ip, self._get_method_name(), e.args)
            raise Exception(message)
        if not return_code:
            message = '%s netsdk_set_activate_cfg failed: %s' % (ip, self._get_last_error_msg())
            raise Exception(message)
        return True

    # 待测试-已通过
    def netsdk_device_capture_jpeg_picture(self, file_path, channel=1, pic_quality=1, pic_size=0xff):
        '''
        单帧数据捕获并保存成JPEG图
        参数：
            file_name  ：保存的文件路径.
            channel    ：通道号, 默认为1
            pic_quality: 图片质量。
                         取值范围为：0-最好，1-较好，2-一般
            pic_size  ： 图片分辨率。
                         取值范围如下:
                         0-CIF(352*288/352*240)，1-QCIF(176*144/176*120)，2-4CIF(704*576/704*480)或D1(720*576/720*486)，3-UXGA(1600*1200)， 4-SVGA(800*600)，5-HD720P(1280*720)，6-VGA(640*480)，7-XVGA(1280*960)，8-HD900P(1600*900)，9-HD1080P(1920*1080)，10-2560*1920， 11-1600*304，12-2048*1536，13-2448*2048，14-2448*1200，15-2448*800，16-XGA(1024*768)，17-SXGA(1280*1024)，18-WD1(960*576/960*480), 19-1080I(1920*1080)，20-576*576，21-1536*1536，22-1920*1920，23-320*240，24-720*720，25-1024*768，26-1280*1280，27-1600*600， 28-2048*768，29-160*120，75-336*256，78-384*256，79-384*216，80-320*256，82-320*192，83-512*384，127-480*272，128-512*272， 161-288*320，162-144*176，163-480*640，164-240*320，165-120*160，166-576*720，167-720*1280，168-576*960，180-180*240, 181-360*480, 182-540*720, 183-720*960, 184-960*1280, 185-1080*1440, 500-384*288, 0xff-Auto(使用当前码流分辨率)
        返回值：
        SDK接口信息:
            SDK接口: NET_DVR_CaptureJPEGPicture
            结构体: NET_DVR_JPEGPARA
            命令码: 无
        作者:陈奕如
        '''
        print(("netsdk_device_capture_jpeg_picture to ", file_path))
        jpeg_para = HikSdkStruct.NET_DVR_JPEGPARA()
        jpeg_para.wPicSize = pic_size
        jpeg_para.wPicQuality = int(pic_quality)
        dir_name = os.path.dirname(file_path)
        if not os.path.exists(dir_name):
            os.makedirs(dir_name)
            print(("create the folder:%s" % dir_name))
        for encode_type in ['utf-8', 'gbk']:
            ret_value = CHCNetSDK.NET_DVR_CaptureJPEGPicture(self.gUserId, int(channel), byref(jpeg_para),
                                                             file_path.encode(encode_type))
            if not ret_value:
                ret_value = CHCNetSDK.NET_DVR_CaptureJPEGPicture(self.gUserId, int(channel), byref(jpeg_para),
                                                                 file_path.encode("gbk"))
            if not ret_value:
                error_message = "Capture jpeg picture failed, error message:" + str(self._get_last_error_msg())
                print(error_message)
                return ret_value
            for i in range(5):
                time.sleep(1)
                if os.path.exists(file_path):
                    break
            if os.path.exists(file_path):
                break
        if not os.path.exists(file_path):
            error_message = "Capture jpeg picture failed, error message: can't found the captured picture on disk!"
            print(error_message)
            return ret_value
        return True

    # 待测试-已通过
    def netsdk_device_capture_jpeg_picture_for_nvr(self, file_path, nvrUserId, channel=1, pic_quality=1, pic_size=0xff):
        '''
        从NVR单帧数据捕获并保存成JPEG图
        参数：
            file_name  ：保存的文件路径.
            channel    ：通道号, 默认为1
            pic_quality: 图片质量。
                         取值范围为：0-最好，1-较好，2-一般
            pic_size  ： 图片分辨率。
                         取值范围如下:
                         0-CIF(352*288/352*240)，1-QCIF(176*144/176*120)，2-4CIF(704*576/704*480)或D1(720*576/720*486)，3-UXGA(1600*1200)， 4-SVGA(800*600)，5-HD720P(1280*720)，6-VGA(640*480)，7-XVGA(1280*960)，8-HD900P(1600*900)，9-HD1080P(1920*1080)，10-2560*1920， 11-1600*304，12-2048*1536，13-2448*2048，14-2448*1200，15-2448*800，16-XGA(1024*768)，17-SXGA(1280*1024)，18-WD1(960*576/960*480), 19-1080I(1920*1080)，20-576*576，21-1536*1536，22-1920*1920，23-320*240，24-720*720，25-1024*768，26-1280*1280，27-1600*600， 28-2048*768，29-160*120，75-336*256，78-384*256，79-384*216，80-320*256，82-320*192，83-512*384，127-480*272，128-512*272， 161-288*320，162-144*176，163-480*640，164-240*320，165-120*160，166-576*720，167-720*1280，168-576*960，180-180*240, 181-360*480, 182-540*720, 183-720*960, 184-960*1280, 185-1080*1440, 500-384*288, 0xff-Auto(使用当前码流分辨率)
        返回值：
        SDK接口信息:
            SDK接口: NET_DVR_CaptureJPEGPicture
            结构体: NET_DVR_JPEGPARA
            命令码: 无
        作者:陈奕如，涂志兴
        '''
        print(("netsdk_device_capture_jpeg_picture to ", file_path))
        jpeg_para = HikSdkStruct.NET_DVR_JPEGPARA()
        jpeg_para.wPicSize = pic_size
        jpeg_para.wPicQuality = int(pic_quality)
        dir_name = os.path.dirname(file_path)
        if not os.path.exists(dir_name):
            os.makedirs(dir_name)
            print(("create the folder:%s" % dir_name))
        for encode_type in ['utf-8', 'gbk']:
            ret_value = CHCNetSDK.NET_DVR_CaptureJPEGPicture(nvrUserId, int(channel), byref(jpeg_para),
                                                             file_path.encode(encode_type))
            if not ret_value:
                ret_value = CHCNetSDK.NET_DVR_CaptureJPEGPicture(nvrUserId, int(channel), byref(jpeg_para),
                                                                 file_path.encode('gbk'))
            if not ret_value:
                error_message = "Capture jpeg picture failed, error message:" + str(self._get_last_error_msg())
                print(error_message)
                return ret_value
            for i in range(5):
                time.sleep(1)
                if os.path.exists(file_path):
                    break
            if os.path.exists(file_path):
                break
        if not os.path.exists(file_path):
            error_message = "Capture jpeg picture failed, error message: can't found the captured picture on disk!"
            print(error_message)
            return ret_value
        return True

    def _netsdk_client_set_capture_picture_mode(self, capture_mode):
        '''
        设置抓图模式
        参数：
            capture_mode : 抓图模式。支持的参数有： "bmp", "jpeg"
        例子：
            | _netsdk_client_set_capture_picture_mode | bmp |
        返回值：
        SDK接口信息:
            SDK接口: NET_DVR_SetCapturePictureMode
            结构体: 无
            命令码: 无
        作者:chenhuaguo
        '''
        capture_picture_mode_mapping = {
            "bmp": 0,
            "jpeg": 1,
        }
        if capture_mode.lower() in capture_picture_mode_mapping:
            capture_mode_code = capture_picture_mode_mapping[capture_mode.lower()]
        else:
            raise Exception(
                "keyword _netsdk_client_set_capture_picture_mode does not support parameter " + capture_mode)
        ret_value = self._hcnetsdk.NET_DVR_SetCapturePictureMode(capture_mode_code)
        if not ret_value:
            message = f"NET_DVR_SetCapturePictureMode failed, {self._get_last_error_msg()}"
            raise Exception(message)

    def _netsdk_client_capture_picture(self, realplay_handle, file_name):
        '''
        捕获并保存成图片。
        说明：
            调用此关键字，要求在netsdk_start_preview 关键字的参数show_windows=True
        参数：
            realplay_handle : 预览句柄
            file_name       : 文件名
        返回值：
        SDK接口信息:
            SDK接口: NET_DVR_CapturePicture
            结构体: 无
            命令码: 无
        作者:chenhuaguo
        '''
        ret_value = self._hcnetsdk.NET_DVR_CapturePicture(realplay_handle, file_name.encode("gbk"))
        if not ret_value:
            message = f"NET_DVR_CapturePicture failed, {self._get_last_error_msg()}"
            raise Exception(message)

        time.sleep(1)
        if not os.path.exists(file_name):
            message = "can't found the captured picture on disk!"
            raise Exception(message)

    # 没有使用，先不管
    def netsdk_client_capture_bmp_picture(self, realplay_handle, file_name):
        '''
        客户端抓图，并保存为bmp格式
        注意： 执行此关键字，要求启动预览，且显示预览窗口
        参数：
            realplay_handle : 预览句柄
            file_name       : 文件名
        返回值：
        SDK接口信息:
            SDK接口: NET_DVR_CapturePicture
            结构体: 无
            命令码: 无
        作者:chenhuaguo
        '''
        self._netsdk_client_set_capture_picture_mode("bmp")
        self._netsdk_client_capture_picture(realplay_handle, file_name)

    # 没有使用，先不管
    def netsdk_client_capture_jpeg_picture(self, realplay_handle, file_name):
        '''
        客户端抓图，并保存为jpeg格式
        注意： 执行此关键字，要求启动预览，且显示预览窗口
        参数：
        返回值：
        SDK接口信息:
            SDK接口: NET_DVR_CapturePicture
            结构体: 无
            命令码: 无
        作者:chenhuaguo
        '''
        self._netsdk_client_set_capture_picture_mode("jpeg")
        self._netsdk_client_capture_picture(realplay_handle, file_name)

    # 待测试
    def netsdk_get_ptz_pos(self, channel :int=1) -> dict:
        '''
        通过SDK获取设备的PTZ信息
        :param channel:
        :return dict: {'Pan':xx, 'Tile': xx, 'Zoom': xx}
        '''
        m_struPtzPos = HikSdkStruct.NET_DVR_PTZPOS()
        returned = HikSdkStruct.dwReturned()

        ret = CHCNetSDK.NET_DVR_GetDVRConfig(self.gUserId, HikSdkStruct.NET_DVR_GET_PTZPOS, int(channel),
                                             byref(m_struPtzPos), sizeof(m_struPtzPos), byref(returned))
        if not ret:
            self.lastErr = CHCNetSDK.NET_DVR_GetLastError()
        ptz_pos_dict = {'Pan': float(hex(m_struPtzPos.wPanPos)[2:]) / 10,
                        'Tilt': float(hex(m_struPtzPos.wTiltPos)[2:]) / 10,
                        'Zoom': float(hex(m_struPtzPos.wZoomPos)[2:]) / 10}
        return ptz_pos_dict

    # 待测试
    def netsdk_set_ptz_pos(self, channel: int=1, Pan: int=0, Tilt: int=0, Zoom: int=1) -> int:
        '''
        设置设备的PTZ
        :param channel: 通道信息
        :param Pan: P方向
        :param Tilt: T方向
        :param Zoom: Z方向
        :return: TRUE表示成功，FALSE表示失败
        '''
        m_struPtzPos = HikSdkStruct.NET_DVR_PTZPOS()
        m_struPtzPos.wAction = 1
        m_struPtzPos.wPanPos = eval('0x%d' % int(float(Pan) * 10))
        if float(Tilt) < 0:
            m_struPtzPos.wTiltPos = eval(hex(int(float(Tilt) * 10) & 0xFFFF))
        else:
            m_struPtzPos.wTiltPos = eval('0x%d' % int(float(Tilt) * 10))
        m_struPtzPos.wZoomPos = eval('0x%d' % int(float(Zoom) * 10))

        ret = CHCNetSDK.NET_DVR_SetDVRConfig(self.gUserId, HikSdkStruct.NET_DVR_SET_PTZPOS, int(channel),
                                             byref(m_struPtzPos), sizeof(m_struPtzPos))
        if not ret:
            self.lastErr = CHCNetSDK.NET_DVR_GetLastError()
        return ret

    # 待测试
    def netsdk_ptz_control_with_speed_without_preview(self, channel: int=1, command: str="PAN_LEFT", action_type: str='start',
                                                      speed=7) -> None:
        '''
        无预览的带速度的云台控制，调用本接口，设备收到控制命令后直接返回成功
        参数:
            channel: 通道号, 默认为通道1
            command: 云台控制命令, 输入字符串, 支持输入的值如下:
                     LIGHT_PWRON: 接通灯光电源
                     WIPER_PWRON: 接通雨刷开关
                     FAN_PWRON: 接通风扇开关
                     HEATER_PWRON: 接通加热器开关
                     AUX_PWRON1: 接通辅助设备开关
                     AUX_PWRON2: 接通辅助设备开关
                     ZOOM_IN: 焦距以速度SS变大(倍率变大)
                     ZOOM_OUT: 焦距以速度SS变小(倍率变小)
                     FOCUS_NEAR: 焦点以速度SS前调
                     FOCUS_FAR: 焦点以速度SS后调
                     IRIS_OPEN: 光圈以速度SS扩大
                     IRIS_CLOSE: 光圈以速度SS缩小
                     TILT_UP: 云台以SS的速度上仰
                     TILT_DOWN: 云台以SS的速度下俯
                     PAN_LEFT: 云台以SS的速度左转
                     PAN_RIGHT: 云台以SS的速度右转
                     UP_LEFT: 云台以SS的速度上仰和左转
                     UP_RIGHT: 云台以SS的速度上仰和右转
                     DOWN_LEFT: 云台以SS的速度下俯和左转
                     DOWN_RIGHT: 云台以SS的速度下俯和右转
                     PAN_AUTO: 云台以SS的速度左右自动扫描
                     PAN_CIRCLE: 云台以SS的速度自动圆周扫描
            action_type: 动作类型, 支持输入的值如下:
                         start: 开始
                         stop: 停止
            speed: 云台控制速度, 取值范围: [1,7]
        返回值:
        SDK接口信息:
            SDK接口: NET_DVR_PTZControlWithSpeed_Other
            结构体: 无
            命令码: 无
        作者: chenhuaguo
        '''
        action_map = {'start': 0, 'stop': 1}
        # 带速度（无需启动预览）的云台控制
        try:
            # print('HikSdkStruct.ptz_command_map[str(command).upper()]=',HikSdkStruct.ptz_command_map[str(command).upper()])
            return_code = CHCNetSDK.NET_DVR_PTZControlWithSpeed_Other(self.gUserId, int(channel),
                                                                      HikSdkStruct.ptz_command_map[
                                                                          str(command).upper()],
                                                                      action_map[action_type.lower()], int(speed))
        except Exception as e:
            message = '%s, %s input parameter illegal: %s!' % (self.ip, self._get_method_name(), e.args)
            raise Exception(message)
        if not return_code:
            message = '%s PTZ Control with speed without preview failed, %s' % (self.ip, self._get_last_error_msg())
            raise Exception(message)
        message = '%s PTZ Control %s %s with speed %s without preview successfull.' % (
        self.ip, action_type.lower(), str(command).upper(), speed)
        print(message)

    # 这个几乎没怎么用，可以先不管
    def netsdk_playback_by_time_without_windows(self, channel=1, start_time=None, stop_time=None):
        '''
        按时间回放（不显示图像窗口）
        参数:
            channel: 通道号，缺省默认为1，即通道1
            start_time: 回放开始时间，输入时间格式字符串(str)，缺省为None, 默认为当天00:00:00
                        字符串格式为: 'YYYY-MM-DD hh:mm:ss', 例如: '2013-09-17 09:30:30'
                        (只看录像当时的事件，不管时区，如2013-09-17 09:30:30+08:00和2013-09-17 09:30:30-08:00录像的时间都是2013-09-17 09:30:30)
            stop_time: 回放结束时间，输入时间格式字符串(str)，缺省为None, 默认为当天23:59:59
                       字符串格式为: 'YYYY-MM-DD hh:mm:ss', 例如: '2013-09-17 09:30:30'
        返回值:
            回放句柄
        SDK接口信息:
            SDK接口: NET_DVR_PlayBackByTime_V40, NET_DVR_PlayBackControl_V40
            结构体: NET_DVR_VOD_PARA
            命令码: NET_DVR_PLAYSTART
        '''
        try:
            channel = int(channel)
            if not start_time:
                start_time = time.strftime('%Y-%m-%d 00:00:00')
            if not stop_time:
                stop_time = time.strftime('%Y-%m-%d 23:59:59')
        except Exception as e:
            message = '%s, %s failed, %s' % (self.ip, self._get_method_name(), e.args)
            raise Exception(message)
        stop_time_tmp = int(time.mktime(time.strptime(stop_time, "%Y-%m-%d %H:%M:%S")))
        start_time_tmp = int(time.mktime(time.strptime(start_time, "%Y-%m-%d %H:%M:%S")))
        if start_time_tmp > stop_time_tmp:
            raise Exception(
                'netsdk_playback_by_time_without_windows input parameter illegal! start_time[%s] is later than stop_time[%s]' % (
                start_time, stop_time))

        vod_para = HikSdkStruct.NET_DVR_VOD_PARA()
        vod_para.dwSize = sizeof(vod_para)
        vod_para.struIDInfo.dwSize = sizeof(vod_para.struIDInfo)
        vod_para.struIDInfo.dwChannel = channel  # 通道号
        vod_para.struBeginTime = self._string_to_net_dvr_time(start_time)  # 开始时间
        vod_para.struEndTime = self._string_to_net_dvr_time(stop_time)  # 结束时间
        # if window_id != None:
        #     vod_para.hWnd = int(self.window_instance.get_windows_handle(int(window_id)))    # 播放窗口句柄
        vod_para.byDrawFrame = 0  # 不抽帧
        vod_para.byVolumeType = 0  # 查询普通卷
        vod_para.byVolumeNum = 0  # 卷号为0
        vod_para.dwFileIndex = 0

        play_handle = CHCNetSDK.NET_DVR_PlayBackByTime_V40(self.gUserId, byref(vod_para))
        print(f'play_handle={play_handle}')
        if play_handle == -1:
            message = 'netsdk_playback_by_time_without_windows NET_DVR_PlayBackByTime_V40 failed, %s' % self._get_last_error_msg()
            raise Exception(message)
        else:
            print('NET_DVR_PlayBackByTime_V40 success')

        try:
            # 开始回放
            ret = CHCNetSDK.NET_DVR_PlayBackControl_V40(play_handle, HikSdkStruct.NET_DVR_PLAYSTART,
                                                        None, None, None, None)
            print(f'ret={ret}')
            if not ret:
                message = 'netsdk_playback_by_time_without_windows NET_DVR_PlayBackControl_V40 failed, %s' % self._get_last_error_msg()
                raise Exception(message)
            else:
                print('NET_DVR_PlayBackControl_V40 success')

        except Exception as e:
            # message = 'netsdk_playback_by_time_without_windows failed, %s' % CHCNetSDK.NET_DVR_GetLastError()
            # raise Exception(message)
            if e.args.isdigit():
                message = 'netsdk_playback_by_time_without_windows failed, %s' % HikSdkStruct.ErrorCode.get(e.args,
                                                                                                            e.args)
            else:
                message = 'netsdk_playback_by_time_without_windows failed, %s' % e.args
            raise Exception(message)

        return play_handle


    # 这个几乎没怎么用，可以先不管
    def netsdk_playback_by_time_without_windows_v50(self, channel=1, start_time=None, stop_time=None,
                                                    SavedFileName=None, LinkMode=0):
        '''
        按时间回放（不显示图像窗口）
        参数:
            channel: 通道号，缺省默认为1，即通道1
            start_time: 回放开始时间，输入时间格式字符串(str)，缺省为None, 默认为当天00:00:00
                        字符串格式为: 'YYYY-MM-DD hh:mm:ss', 例如: '2013-09-17 09:30:30'
                        (只看录像当时的事件，不管时区，如2013-09-17 09:30:30+08:00和2013-09-17 09:30:30-08:00录像的时间都是2013-09-17 09:30:30)
            stop_time: 回放结束时间，输入时间格式字符串(str)，缺省为None, 默认为当天23:59:59
                       字符串格式为: 'YYYY-MM-DD hh:mm:ss', 例如: '2013-09-17 09:30:30'
                       (只看录像当时的事件，不管时区，如2013-09-17 09:30:30+08:00和2013-09-17 09:30:30-08:00录像的时间都是2013-09-17 09:30:30)
        返回值:
            回放句柄
        SDK接口信息:
            SDK接口: NET_DVR_PlayBackByTime_V40, NET_DVR_PlayBackControl_V40
            结构体: NET_DVR_VOD_PARA
            命令码: NET_DVR_PLAYSTART
        '''
        try:
            channel = int(channel)
            if not start_time:
                start_time = time.strftime('%Y-%m-%d 00:00:00')
            if not stop_time:
                stop_time = time.strftime('%Y-%m-%d 23:59:59')
        except Exception as e:
            message = '%s, %s failed, %s' % (self.ip, self._get_method_name(), e.args)
            raise Exception(message)
        stop_time_tmp = int(time.mktime(time.strptime(stop_time, "%Y-%m-%d %H:%M:%S")))
        start_time_tmp = int(time.mktime(time.strptime(start_time, "%Y-%m-%d %H:%M:%S")))
        if start_time_tmp > stop_time_tmp:
            raise Exception(
                'netsdk_playback_by_time_without_windows_v50 input parameter illegal! start_time[%s] is later than stop_time[%s]' % (
                start_time, stop_time))

        vod_para = HikSdkStruct.NET_DVR_VOD_PARA_V50()
        vod_para.dwSize = sizeof(vod_para)
        vod_para.struIDInfo.dwSize = sizeof(vod_para.struIDInfo)
        vod_para.struIDInfo.dwChannel = channel  # 通道号
        vod_para.struBeginTime = self._string_to_net_dvr_time_v50(start_time)  # 开始时间
        vod_para.struEndTime = self._string_to_net_dvr_time_v50(stop_time)  # 结束时间
        # if window_id != None:
        #     vod_para.hWnd = int(self.window_instance.get_windows_handle(int(window_id)))    # 播放窗口句柄
        vod_para.byDrawFrame = 0  # 不抽帧
        vod_para.byVolumeType = 0  # 查询普通卷
        vod_para.byVolumeNum = 0  # 卷号为0
        vod_para.dwFileIndex = 0
        vod_para.byDisplayBufNum = 0  # 设置播放缓冲帧数，当为0时，默认为3帧，hWnd不为空时有效
        vod_para.byStreamType = 0
        vod_para.byAudioFile = 0  # 回放音频文件：0- 不回放音频文件，1- 回放音频文件，该功能需要设备支持，启动音频回放后只回放音频文件
        vod_para.byPlayMode = 0  # 播放方式：0- 正放，1- 倒放
        vod_para.byLinkMode = int(LinkMode)  # 连接方式：0- TCP，1- NPQ
        # print((self.username.encode('utf-8'),self.password.encode('utf-8')))
        vod_para.sUserName = utils.unicode_to_gbk_cbytearray(self.username, 32)
        vod_para.sPassword = utils.unicode_to_gbk_cbytearray(self.password, 16)
        print((utils.cbytearray_to_string(vod_para.sUserName), utils.cbytearray_to_string(vod_para.sPassword)))
        # vod_para.byRemoteFile = 1

        if SavedFileName is not None:
            vod_para.byDownload = 1
            vod_para.pSavedFileName = SavedFileName.encode('utf-8')
        else:
            vod_para.byDownload = 0

        play_handle = CHCNetSDK.NET_DVR_PlayBackByTime_V50(self.gUserId, byref(vod_para))
        if play_handle == -1:
            message = 'netsdk_playback_by_time_without_windows_50 failed, %s' % self._get_last_error_msg()
            raise Exception(message)

        try:
            # 开始回放
            CHCNetSDK.NET_DVR_PlayBackControl_V40(play_handle, HikSdkStruct.NET_DVR_PLAYSTART,
                                                  None, None, None, None)
        except Exception as e:
            # message = 'netsdk_playback_by_time_without_windows failed, %s' % CHCNetSDK.NET_DVR_GetLastError()
            # raise Exception(message)
            if e.args.isdigit():
                message = 'netsdk_playback_by_time_without_windows_50 failed, %s' % HikSdkStruct.ErrorCode.get(e.args,
                                                                                                               e.args)
            else:
                message = 'netsdk_playback_by_time_without_windows failed, %s' % e.args
            raise Exception(message)

        return play_handle

    # 这个几乎没怎么用，可以先不管
    def netsdk_playback_save_data(self, lPlayHandle, sFileName):
        '''
        捕获回放的录像数据，并保存成文件
        参数:
            lPlayHandle: 回放句柄
            sFileName: 保存数据的文件路径（包括文件名）
        返回值:
            成功返回True，失败报异常
        SDK接口信息:
            SDK接口: NET_DVR_PlayBackControl_V40
            结构体: 无
            命令码: 无
        '''
        print("sFileName.encode()=", sFileName.encode())
        try:
            ret = CHCNetSDK.NET_DVR_PlayBackSaveData(lPlayHandle, sFileName.encode())
            print(ret)
            if not ret:
                message = 'netsdk_playback_save_data failed, %s' % CHCNetSDK.NET_DVR_GetLastError()
                raise Exception(message)
            else:
                print('NET_DVR_PlayBackSaveData success')
        except Exception as e:
            message = 'netsdk_playback_save_data failed, %s' % e.args
            raise Exception(message)

        return True

    # 这个几乎没怎么用，可以先不管
    def netsdk_playback_stop_without_windows(self, playback_handle):
        '''
        停止回放
        参数:
            playback_handle: 回放句柄
        返回值:
        SDK接口信息:
            SDK接口: NET_DVR_StopPlayBack
            结构体: 无
            命令码: 无
        '''
        try:
            ret = CHCNetSDK.NET_DVR_StopPlayBack(int(playback_handle))
            print(f'ret={ret}')
            if not ret:
                message = 'netsdk_playback_stop_without_windows NET_DVR_StopPlayBack failed, %s' % CHCNetSDK.NET_DVR_GetLastError()
                raise Exception(message)
            else:
                print('NET_DVR_StopPlayBack success')
        except Exception as e:
            message = 'netsdk_playback_stop_without_windows failed, %s' % e.args
            raise Exception(message)
        return True

    # 待测试,使用频率不高, 优先级往后移
    def netsdk_search_log(self, query_mode='All', major_type='All', minor_type='All', start_time=None, stop_time=None,
                          export_path=None):
        '''
        查找日志，可同时导出日志（仅支持txt和xls格式）
        参数:
            query_mode: 查询方式，输入字符串(str)，可输入:
                All: 全部（缺省默认）
                ByType: 按类型
                ByTime: 按时间
                ByTime&Type: 按时间和类型
            major_type: 日志主类型，输入字符串(str)，可输入:
                All: 全部类型（缺省默认）
                Alarm: 报警
                Exception: 异常
                Operation: 操作
                Information: 日志附加信息
                Event: 事件
            minor_type: 日志次类型，输入字符串(str)，可输入:
                All: 全部（缺省默认）
                次类型宏定义'MINOR_'之后的文字部分，可填值参考HCNetSDK.h或SDK说明书相应定义
                    例如: MINOR_ALARM_IN类型，填入minor_type为: ALARM_IN。
            start_time: 搜索开始时间，输入时间格式字符串(str)，缺省为None, 默认为当天00:00:00
                字符串格式为: 'YYYY-MM-DD hh:mm:ss', 例如: 2013-09-17 09:30:30
            stop_time: 搜索结束时间，输入时间格式字符串(str)，缺省为None, 默认为当前系统时间
                字符串格式为: 'YYYY-MM-DD hh:mm:ss', 例如: 2013-09-17 09:30:30
            export_path: 日志文件导出的绝对路径，输入字符串(str)，如: E:\\Log\\logInfo.xls
                导出文件可以是.txt（不含日志附加描述）或.xls（完整日志信息），缺省默认为None，表示不导出日志文件
        返回值: log_list日志信息列表，各条日志信息为字典，包含键值如下:
            Time: 日志时间，字符串，格式为: 2013-09-17 09:30:30
            MajorType: 日志主类型，字符串，如: Alarm
            MinorType: 日志次类型，字符串，如: ALARM_IN
            User: 操作用户，字符串，本地用户为'local:用户名'，远程用户为'远程主机IP:用户名'
            Para: 相关参数字符串描述，可以是如下几种，同时具有多种时，参数描述字符串以','相隔:
                 a）参数类型:
                    仅当主类型为操作，且次类型为本地配置参数、远程获取参数、远程配置参数时有效，
                    使用宏定义字符串，如: PARA_ENCODE
                 b）通道号: 格式为: Chan[通道号]
                 c）硬盘号: 格式为: Disk[硬盘号]
                 d）报警输入端口: 格式为: AlarmIn[端口号]
                 e）报警输出端口: 格式为: AlarmOut[端口号]
            Info: 日志附加描述
        用例编写示例:
            | ${return_dict}= | Netsdk Search Log | start_time=2016-09-17 09:30:30 | export_path=E:\\\\Log\\\\logInfo.xls |
        Python调用示例:
            return_dict = netsdk_search_log(start_time="2016-09-17 09:30:30", export_path="E:\\Log\\logInfo.xls")
        SDK接口信息:
            SDK接口: 无
            结构体: 无
            命令码: 无
        作者: chenhuaguo
        '''
        # 参数有效性判断
        if not start_time:
            start_time = time.strftime('%Y-%m-%d 00:00:00')
        if not stop_time:
            stop_time = time.strftime('%Y-%m-%d %H:%M:%S')
        stop_time_tmp = int(time.mktime(time.strptime(stop_time, "%Y-%m-%d %H:%M:%S")))
        start_time_tmp = int(time.mktime(time.strptime(start_time, "%Y-%m-%d %H:%M:%S")))
        if start_time_tmp > stop_time_tmp:
            raise Exception('netsdk_search_log input parameter illegal! start_time[%s] is later than stop_time[%s]' % (
            start_time, stop_time))

        ill_char = set(r'\/:*?"<>|')  # 非法路径名字符集合
        if export_path is None:
            print("export_path is valid, do nothing.")
        elif not isinstance(export_path, str) \
                or not os.path.isdir(os.path.split(str(export_path))[0]) \
                or len(set(os.path.split(str(export_path))[1]) & ill_char) \
                or not os.path.splitext(str(export_path))[1] in ('.txt', '.xls'):
            message = '%s, %s input parameter illegal: Wrong export_path!' % (
                self.ip, self._get_method_name())
            raise Exception(message)

        message = '%s search log by query_mode: %s, major_type: %s, minor_type: %s, start_time: %s, stop_time: %s' \
                  % (self.ip, query_mode, major_type, minor_type, start_time, stop_time)
        # 搜索日志
        try:
            log_list = self._netsdk_search_log_by_condition(query_mode, major_type, minor_type,
                                                            start_time, stop_time, False)
        except Exception as e:
            message = '%s, %s failed, %s' % (
                self.ip, self._get_method_name(), e.args)
            raise Exception(message)
        # 日志导出
        if export_path is None:
            print(('%s successfully.' % message))
        elif log_list and export_path[-3:] == 'txt':  # txt导出（不含附加描述）
            query_string = 'IP: %s\nQuery Mode: %s\nMajor Type: %s\nMinor Type: %s\nStart Time: %s\nEnd Time: %s\n\n' \
                           % (self.ip, query_mode, major_type, minor_type, start_time, stop_time)
            self._export_log_list_to_txt(log_list, query_string, export_path)
            print(('%s successfully, export log to %s.' %
                   (message, export_path)))
        elif log_list and export_path[-3:] == 'xls':
            query_string = 'Query Mode: %s    Major Type: %s    Minor Type: %s    Start Time: %s    End Time: %s' \
                           % (query_mode, major_type, minor_type, start_time, stop_time)
            self._export_log_list_to_xls(log_list, query_string, export_path)
            print(('%s successfully, export log to %s.' %
                   (message, export_path)))
        return log_list

    def _netsdk_search_log_by_condition(self, query_mode='All', major_type='All', minor_type='All', start_time=None,
                                        stop_time=None, only_smart=False):
        '''
        按条件查找日志信息（含带S.M.A.R.T信息的日志）
        参数:
            query_mode: 查询方式，输入字符串(str)，可输入:
                        1) 'All': 全部（缺省默认）
                        2) 'ByType': 按类型
                        3) 'ByTime': 按时间
                        4) 'ByTime&Type': 按时间和类型
            major_type: 日志主类型，输入字符串(str)，可输入:
                        1) 'All': 全部类型（缺省默认）
                        2）'Alarm': 报警
                        3）'Exception': 异常
                        4）'Operation': 操作
                        5）'Information': 日志附加信息
                        6）'Event': 事件
            minor_type: 日志次类型，输入字符串(str)，可输入:
                        1）'All': 全部（缺省默认）
                        2）次类型宏定义'MINOR_'之后的文字部分，可填值参考HCNetSDK.h或SDK说明书相应定义
                          例如: MINOR_ALARM_IN类型，填入minor_type为'ALARM_IN'。
            start_time: 搜索开始时间，输入时间格式字符串(str)，缺省为None, 默认为当天00:00:00
                        字符串格式为: 'YYYY-MM-DD hh:mm:ss', 例如: '2013-09-17 09:30:30'
            stop_time: 搜索结束时间，输入时间格式字符串(str)，缺省为None, 默认为当前系统时间
                       字符串格式为: 'YYYY-MM-DD hh:mm:ss', 例如: '2013-09-17 09:30:30'
            only_smart: 是否只搜索S.M.A.R.T信息，True-只搜S.M.A.R.T信息，False-搜普通日志（缺省默认）
        返回值: log_list日志信息列表，各条日志信息为字典，包含键值如下:
               1）'Time': 日志时间，字符串，格式为'2013-09-17 09:30:30'
               2）'MajorType': 日志主类型，字符串，如：'Alarm'
               3）'MinorType': 日志次类型，字符串，如：'ALARM_IN'
               4）'User': 操作用户，字符串，本地用户为'local:用户名'，远程用户为'远程主机IP:用户名'
               5）'Para': 相关参数字符串描述，可以是如下几种，同时具有多种时，参数描述字符串以一个空格相隔:
                         a）参数类型: 仅当主类型为操作，且次类型为本地配置参数、远程获取参数、远程配置参数时有效，
                                        使用宏定义字符串，如: 'PARA_ENCODE'
                         b）通道号: 格式为：'Chan[通道号]'
                         c）硬盘号: 格式为：'Disk[硬盘号]'
                         d）报警输入端口: 格式为：'AlarmIn[端口号]'
                         e）报警输出端口: 格式为：'AlarmOut[端口号]'
               6）'Info': 日志附加描述
        SDK接口信息:
            SDK接口:
                NET_DVR_FindDVRLog_V30
                NET_DVR_FindNextLog_V30
                NET_DVR_FindLogClose_V30
            结构体: 无
            命令码: 无
        作者: chenhuaguo
        '''
        # 参数有效性判断及参数处理
        if query_mode not in log_query_mode_map:
            message = '%s, %s input parameter illegal: Wrong query_mode!' % (
                self.ip, self._get_method_name())
            raise Exception(message)
        if major_type not in HikSdkStruct.log_major_type_map:
            message = '%s, %s input parameter illegal: Wrong major_type!' % (
                self.ip, self._get_method_name())
            raise Exception(message)
        if minor_type not in HikSdkStruct.log_minor_type_map[major_type]:
            message = '%s, %s input parameter illegal: Wrong minor_type!' % (
                self.ip, self._get_method_name())
            raise Exception(message)
        if not start_time:
            start_time = time.strftime('%Y-%m-%d 00:00:00')
        if not stop_time:
            stop_time = time.strftime('%Y-%m-%d %H:%M:%S')
        stop_time_tmp = int(time.mktime(time.strptime(stop_time, "%Y-%m-%d %H:%M:%S")))
        start_time_tmp = int(time.mktime(time.strptime(start_time, "%Y-%m-%d %H:%M:%S")))
        if start_time_tmp > stop_time_tmp:
            raise Exception(
                '_netsdk_search_log_by_condition input parameter illegal! start_time[%s] is later than stop_time[%s]' % (
                start_time, stop_time))

        try:
            lpStartTime = byref(self._string_to_net_dvr_time(start_time))
            lpStopTime = byref(self._string_to_net_dvr_time(stop_time))
        except Exception as e:
            raise Exception(
                '_netsdk_search_log_by_condition input parameter illegal! %s' % e.args)
        if only_smart in bool_map:
            only_smart = bool_map[only_smart]
        elif isinstance(only_smart, bool):
            print("only_smart is valid, do nothing.")
        else:
            message = '%s, %s input parameter illegal: Wrong only_smart!' % (
                self.ip, self._get_method_name())
            raise Exception(message)

        # 日志搜索
        log_handle = CHCNetSDK.NET_DVR_FindDVRLog_V30(self.gUserId, log_query_mode_map[query_mode],
                                                      HikSdkStruct.log_major_type_map[
                                                          major_type],
                                                      HikSdkStruct.log_minor_type_map[
                                                          major_type][minor_type],
                                                      lpStartTime, lpStopTime, only_smart)
        if log_handle < 0:
            message = '_netsdk_search_log_by_condition start search failed, %s' % self._get_last_error_msg()
            raise Exception(message)
        # 日志主类型反查表
        reverse_log_major_type_map = {HikSdkStruct.log_major_type_map[key]: key
                                      for key in HikSdkStruct.log_major_type_map if key != 'All'}
        # 日志次类型反查表
        reverse_log_minor_type_map = {major: {HikSdkStruct.log_minor_type_map[major][minor]: minor
                                              for minor in HikSdkStruct.log_minor_type_map[major] if minor != 'All'}
                                      for major in HikSdkStruct.log_minor_type_map if major != 'All'}
        # 日志搜索过程
        log_list = []
        message = ''
        retry_times = 0  # 重试次数
        while retry_times <= 10:  # 重试不超过10次
            log = {}
            log_data = HikSdkStruct.NET_DVR_LOG_V30()
            ret = CHCNetSDK.NET_DVR_FindNextLog_V30(
                log_handle, byref(log_data))
            if ret == HikSdkStruct.NET_DVR_FILE_SUCCESS:
                retry_times = 0
                log['Time'] = self._net_dvr_time_to_string(log_data.strLogTime)
                log['MajorType'] = reverse_log_major_type_map.get(
                    log_data.dwMajorType, '#%d' % log_data.dwMajorType)
                if log['MajorType'][0] != '#':
                    log['MinorType'] = reverse_log_minor_type_map[log['MajorType']].get(
                        log_data.dwMinorType, '#%d' % log_data.dwMinorType)
                else:
                    log['MinorType'] = '#%d' % log_data.dwMinorType
                # 操作用户
                local_user = ''.join([chr(i & 0xff)
                                      for i in log_data.sPanelUser]).split('\0')[0]
                net_user = ''.join([chr(i & 0xff)
                                    for i in log_data.sNetUser]).split('\0')[0]
                remote_host = log_data.struRemoteHostAddr.sIpV4.decode()
                if local_user:
                    log['User'] = 'local:%s' % local_user
                elif net_user:
                    log['User'] = '%s:%s' % (remote_host, net_user)
                else:
                    log['User'] = ''
                # 相关参数
                log['Para'] = HikSdkStruct.log_para_type_map.get(log_data.dwParaType, '')
                if log_data.dwChannel:
                    log['Para'] += ' Chan[%d]' % log_data.dwChannel
                if log_data.dwDiskNumber:
                    log['Para'] += ' Disk[%d]' % log_data.dwDiskNumber
                if log_data.dwAlarmInPort:
                    log['Para'] += ' AlarmIn[%d]' % log_data.dwAlarmInPort
                if log_data.dwAlarmOutPort:
                    log['Para'] += ' AlarmOut[%d]' % log_data.dwAlarmOutPort
                if log['Para'] and log['Para'][0] == ' ':
                    log['Para'] = log['Para'][1:]
                print(log)
                # log_data_list = log_data.sInfo[:log_data.dwInfoLen]
                # print(type(log_data.sInfo))
                # print(log_data.sInfo)
                # log['Info'] = ''.join(log_data_list)
                log_list.append(log)
            elif ret == HikSdkStruct.NET_DVR_ISFINDING:
                time.sleep(5)
                retry_times += 1
            elif ret == HikSdkStruct.NET_DVR_NOMOREFILE or ret == HikSdkStruct.NET_DVR_FILE_NOFIND:
                break
            else:
                message = '_netsdk_search_log_by_condition failed, %s\n' % self._get_last_error_msg()
                break
        else:  # 重试超出限定次数
            message = '_netsdk_search_log_by_condition failed, retry times exceeded 10.\n'
        ret = CHCNetSDK.NET_DVR_FindLogClose_V30(log_handle)
        if not ret:
            message += '_netsdk_search_log_by_condition stop search failed, %s' % self._get_last_error_msg()
            raise Exception(message)
        elif message:
            raise Exception(message.rstrip())
        if len(log_list) == 0:
            print('*WARN* There is no log match the query.')
        elif len(log_list) >= 2000:
            print('*WARN* More than 2000 files match the query.')
        # 结果返回
        return log_list

    def _export_log_list_to_txt(self, log_list, query_string, export_path):
        '''
        将日志信息列表导出为txt文件（不含日志附加描述）
        参数:
            log_list: 日志信息列表， 由netsdk_search_log或_netsdk_search_log_by_condition生成
            query_string: 日志查询条件信息的字符串，显示在日志文件开头
            export_path: 日志文件导出的绝对路径，输入字符串(str)，如: 'E:\\Log\\logInfo.txt'
        返回值：
        SDK接口信息:
            SDK接口: 无
            结构体: 无
            命令码: 无
        作者: chenhuaguo
        '''
        log_file = open(export_path, 'w')
        if query_string:
            log_file.write(query_string)
        log_file.write('%-6s%-21s%-13s%-34s%-19s%-35s\n'
                       % ('No.', 'Time', 'Major Type', 'Minor Type', 'Para', 'User'))
        for idx, log in enumerate(log_list):
            log_file.write('%-6s%-21s%-13s%-34s%-19s%-35s\n'
                           % (idx + 1, log['Time'], log['MajorType'], log['MinorType'], log['Para'], log['User']))
        log_file.close()

    def _export_log_list_to_xls(self, log_list, query_string, export_path, log_type='log', xlwt=None):
        '''
        将日志信息列表导出为xls文件（包含日志完整信息）
        参数:
            log_list: 日志信息列表， 由netsdk_search_log或_netsdk_search_log_by_condition生成
            query_string: 日志查询条件信息的字符串，显示在日志文件开头
            export_path: 日志文件导出的绝对路径，输入字符串(str)，如: 'E:\\Log\\logInfo.xls'
            log_type: 日志信息类型，可输入:
                      1) 'log': 普通日志查询结果（缺省默认）
                      2) 'smart': S.M.A.R.T信息查询结果
        返回值：
        SDK接口信息:
            SDK接口: 无
            结构体: 无
            命令码: 无
        作者: chenhuaguo
        '''
        from xlwt import Workbook, easyxf
        center_style = easyxf('align: wrap on, vert center, horz center; \
                                    border: left thin, right thin, top thin, bottom thin')
        left_style = easyxf(
            'align: wrap on, vert center; border: left thin, right thin, top thin, bottom thin')
        title_style = easyxf('font: bold on; align: wrap on, vert center, horz center; \
                                    border: left thin, right thin, top thin, bottom thin; \
                                    pattern: pattern solid, fore_color pale_blue')
        # 列标题及列宽
        if log_type == 'log':  # 普通日志文件
            title_list = [('No.', 1750), ('Time', 4800), ('Major Type', 3000),
                          ('Minor Type', 7000), ('Para', 4800), ('User', 4800), ('Info', 9000)]
        else:  # S.M.A.R.T日志文件(需要调整后4列的列宽，最后一列要尽量宽一些)
            title_list = [('No.', 1750), ('Time', 4800), ('Major Type', 3000),
                          ('Minor Type', 3500), ('Para', 2100), ('User', 1600), ('Info', 19000)]
        workbook = Workbook(encoding='utf-8', style_compression=1)
        worksheet = workbook.add_sheet(self.ip, True)
        worksheet.panes_frozen = True
        worksheet.horz_split_pos = 2
        worksheet.vert_split_pos = 1
        line = 0
        if query_string:
            worksheet.write_merge(line, line, 0, len(
                title_list) - 1, query_string, title_style)
            line += 1
        for idx, title in enumerate(title_list):
            worksheet.write(line, idx, title[0], title_style)
            worksheet.col(idx).width = title[1]
        line += 1
        for idx, log in enumerate(log_list):
            worksheet.write(line + idx, 0, idx + 1, center_style)
            worksheet.write(line + idx, 1, log['Time'], center_style)
            worksheet.write(line + idx, 2, log['MajorType'], center_style)
            worksheet.write(line + idx, 3, log['MinorType'], center_style)
            worksheet.write(line + idx, 4, log['Para'], center_style)
            # worksheet.write(line + idx, 5, log['User'], center_style)
            worksheet.write(line + idx, 6, log['Info'], left_style)
        workbook.save(export_path)

    # def _net_dvr_time_to_string(self, net_dvr_time):
    #     '''
    #     将NET_DVR_TIME结构体转换为字符串，格式为 'YYYY-MM-DD hh:mm:ss'
    #     参数:
    #         net_dvr_time: NET_DVR_TIME结构体
    #     返回值: 成功返回字符串，失败抛出错误信息
    #     SDK接口信息:
    #         SDK接口: 无
    #         结构体: NET_DVR_TIME
    #         命令码: 无
    #     作者: yuya
    #     '''
    #     # 时间结构体相关关键字暂时放在系统参数配置
    #     # 转换NET_DVR_TIME时间结构体为字符串的封装示例
    #     try:
    #         time_string = '%04d-%02d-%02d %02d:%02d:%02d' % (
    #             net_dvr_time.dwYear,
    #             net_dvr_time.dwMonth,
    #             net_dvr_time.dwDay,
    #             net_dvr_time.dwHour,
    #             net_dvr_time.dwMinute,
    #             net_dvr_time.dwSecond)
    #     except Exception as e:
    #         message = "_net_dvr_time_to_string failed, %s" % e.args
    #         raise Exception(message)
    #     return time_string

    def _netsdk_config_get(self, channel=1, command=None, structure=None):
        '''
        获取设备的配置信息
        参数:
            channel: 通道号，缺省默认为1，即通道1
            command: 命令号，定义举例:
                NET_DVR_GET_TIMECFG: 获取时间参数
            structure: 获取功能对应的结构体，定义举例:
                NET_DVR_TIME（）:时间参数结构体
        返回值: 获取功能对应的结构体
        SDK接口信息:
            SDK接口: NET_DVR_GetDVRConfig
            结构体: 无
            命令码: 无
        作者:huangzhangliang
        '''

        class dwReturned(Structure):
            _fields_ = [("length", HikSdkStruct.DWORD)]

        returned = HikSdkStruct.dwReturned()
        return_code = CHCNetSDK.NET_DVR_GetDVRConfig(self.gUserId, command, int(channel),
                                                     byref(structure), sizeof(structure),
                                                     byref(returned))
        if not return_code:
            message = self._get_last_error_msg()
            raise Exception(message)
        return structure

    def _netsdk_get_ptzscope_cfg(self, channel=1):
        '''
        获取IP快球PTZ范围参数结构体
        参数:
            channel: 通道号，缺省默认为1，即通道1
        返回值: IP快球PTZ范围参数结构体
        SDK接口信息:
            SDK接口: NET_DVR_GetDVRConfig
            结构体: NET_DVR_PTZSCOPE
            命令码: NET_DVR_GET_PTZSCOPE
        作者: chenhuaguo
        '''
        m_struPtzScope = HikSdkStruct.NET_DVR_PTZSCOPE()
        command = HikSdkStruct.NET_DVR_GET_PTZSCOPE
        try:
            m_struPtzScope = self._netsdk_config_get(channel, command, m_struPtzScope)
        except Exception as e:
            message = '%s failed, %s' % (self._get_method_name(), e.args)
            raise Exception(message)
        return m_struPtzScope

    # 待测试-已通过
    def netsdk_get_ptz_scope(self, channel: int=1) -> dict:
        '''
        获取IP快球PTZ范围参数
        参数:
            channel: 通道号, 默认为通道1
        返回值:
            ptz_scope_dict: PTZ范围参数字典，键包括:
                         1) Pan_Min: 水平参数最小值，单位: 度
                         2) Pan_Max: 水平参数最大值，单位: 度
                         3) Tilt_Min: 垂直参数最小值，单位: 度, 设备控件显示的为:Tilt_Min-360, 这里获取的为345，控件就为345-360=-15
                         4) Tilt_Max: 垂直参数最大值，单位: 度
                         5) Zoom_Min: 变倍参数最小值，单位: 倍
                         6) Zoom_Max: 变倍参数最大值，单位: 倍
        SDK接口信息:
            SDK接口: NET_DVR_GetDVRConfig
            结构体: NET_DVR_PTZPOS
            命令码: NET_DVR_GET_PTZPOS
        作者: chenhuaguo
        '''
        try:
            m_struPtzScope = self._netsdk_get_ptzscope_cfg(int(channel))
        except Exception as e:
            message = '%s, %s failed, %s' % (self.ip, self._get_method_name(), e.args)
            raise Exception(message)

        ptz_scope_dict = {'Pan_Min': float(hex(m_struPtzScope.wPanPosMin)[2:]) / 10,
                          'Pan_Max': float(hex(m_struPtzScope.wPanPosMax)[2:]) / 10,
                          'Tilt_Min': float(hex(m_struPtzScope.wTiltPosMin)[2:]) / 10,
                          'Tilt_Max': float(hex(m_struPtzScope.wTiltPosMax)[2:]) / 10,
                          'Zoom_Min': float(hex(m_struPtzScope.wZoomPosMin)[2:]) / 10,
                          'Zoom_Max': float(hex(m_struPtzScope.wZoomPosMax)[2:]) / 10}
        return ptz_scope_dict

    def _get_parameter_value_list(self, string_para_set, keyword_para_set):
        '''
        从基本格式为”参数名=参数值"的可变参数元组、字典中获取 （参数名，参数值）的列表并返回
        参数:
            string_para_set: 以'参数=值'的字符串（0个或多个）传递的可变参数的元组，一般为在function(*pargs)函数内部匹配并收集的pargs元组
            keyword_para_set: 以关键字参数(0个或多个）传递的可变参数的字典，一般为在function(**kargs)函数内部匹配并收集的kargs字典
        '''
        err_string_para = ['%s' % string for string in string_para_set if not isinstance(string, str)]
        if err_string_para:
            message = "Parameters format error: %s, you should seperate parameter from value with one '='." % ', '.join(
                err_string_para)
            raise Exception(message)
        string_para = [tuple([item.strip() for item in [string[:string.find('=')], string[1 + string.find('='):]]]) for
                       string in string_para_set]

        keyword_para = [(para, str(val)) for para, val in list(keyword_para_set.items())]
        para_value_list = string_para + keyword_para
        temp_list = []
        for var in para_value_list:
            if var[1] == 'noset':
                temp_list.append(var)
        for var in temp_list:
            para_value_list.remove(var)
        return para_value_list

    def _netsdk_config_set(self, channel=1, command=None, structure=None):
        '''
        设置设备的配置信息
        参数:
            channel: 通道号，缺省默认为1，即通道1
            command: 命令号，定义举例:
                NET_DVR_SET_TIMECFG: 设置时间参数
            structure: 设置功能对应的结构体，定义举例:
                NET_DVR_TIME（）:时间参数结构体
        返回值: 设置成功True，设置失败抛出异常信息提示
        SDK接口信息:
            SDK接口: NET_DVR_SetDVRConfig
            结构体: 无
            命令码: 无
        作者:huangzhangliang
        '''
        return_code = CHCNetSDK.NET_DVR_SetDVRConfig(
            self.gUserId, command, int(channel), byref(structure), sizeof(structure))
        if not return_code:
            message = self._get_last_error_msg()
            raise Exception(message)
        return return_code

    def _sdk_get_int_value(self, value, reverse_dict):
        '''
        获取sdk设置配置时的整型输入值。
        参数:
            value: 输入值。为字典的键值，或者sdk索引值
            reverse_dict: 字典
        返回值: 整形数
        作者: yuhouqiang
        '''
        if value in reverse_dict:
            int_value = reverse_dict[value]
        else:
            try:
                int_value = int(value)
            except Exception:
                raise Exception("%s doesn't support parameter value: %s" % (self._get_before_method_name(), value))
        return int_value

    def _netsdk_set_record_cfg_v40(self, channel=1, m_strurecordcfg=None):
        '''
        设置录像参数结构体
        参数:
            channel: 通道号，缺省默认为1，即通道1
            m_strurecordcfg: 录像参数结构体
        返回值: 设置成功True，设置失败抛出异常信息提示
        SDK接口信息:
            SDK接口: NET_DVR_SetDVRConfig
            结构体: 无
            命令码: NET_DVR_SET_RECORDCFG_V40
        作者: huangzhangliang
        '''
        command = HikSdkStruct.NET_DVR_SET_RECORDCFG_V40
        try:
            return_code = self._netsdk_config_set(channel, command, m_strurecordcfg)
        except Exception as e:
            message = '%s failed, %s' % (self._get_method_name(), e.args)
            raise Exception(message)
        return return_code

    # 待测试-已通过
    def netsdk_set_record_cfg_v40(self, channel=1, day=1, time_segment=1, *string_para_set, **keyword_para_set):
        '''
        设置录像参数, 用于[开启/关闭]定时录像
        参数:
            channel: 通道号，缺省默认为1，即通道1
            day: 表示星期几(范围：1-7)，获取全天录像布防参数和时间段录像布防参数有效
            time_segment: 表示时间段(范围：1-8)， 获取时间段录像布防参数有效
            string_para_set和keyword_para_set: 可变参数(0个或多个）传入待设置的参数及其参数值。
            支持设置的参数及值(传入的参数名称必须与之完全一致）如下:
                Record: 是否录像
                    True: 录像
                    False: 不录像
                AllDayRecord: 是否全天录像
                    True: 录像
                    False: 不录像
                AllDayRecordType: 录象类型
                    scheduled record: 定时录像
                    motion detection record: 移动侦测录像
                    alarm record: 报警录像
                    motion|alarm: 移动侦测或报警录像
                    motion & alarm: 移动侦测和报警录像
                    command trigger: 命令触发录像
                    intelligent alarm record: 智能报警录像
                    PIR alarm:PIR报警
                    wireless alarm: 无线报警
                    calling for help alarm: 呼救报警
                    PIR|wireless|calling for help alarm: PIR|无线报警|呼救报警
                    intelligent traffic event: 智能交通事件
                    line detection: 越界侦测
                    field detection: 区域入侵
                    audio exception: 声音异常
                    scenechange detection: 场景变更侦测
                    intelligent detection: 智能侦测(越界侦测|区域入侵|人脸侦测|声音异常|场景变更侦测)
                    face detection: 人脸侦测
                    pos record: POS录像
                    region entrance detection: 进入区域侦测
                    region exit detection: 离开区域侦测
                    loitering detection: 徘徊侦测
                    people gather detection: 人员聚集侦测
                    rapidmove detection: 快速运动侦测
                    parking detection: 停车侦测
                    unattended baggage detection: 物品遗留侦测
                    attended baggage detection: 物品拿取侦测
                    fire detection: 火点检测
                    vandalproof detection: 防破坏检测
                RecordType: 时间段录象类型
                    scheduled record: 定时录像
                    motion detection record: 移动侦测录像
                    alarm record: 报警录像
                    motion|alarm: 移动侦测或报警录像
                    motion & alarm: 移动侦测和报警录像
                    command trigger: 命令触发录像
                    intelligent alarm record: 智能报警录像
                    PIR alarm: PIR报警
                    wireless alarm: 无线报警
                    calling for help alarm: 呼救报警
                    PIR|wireless|calling for help alarm: PIR|无线报警|呼救报警
                    intelligent traffic event: 智能交通事件
                    line detection: 越界侦测
                    field detection: 区域入侵
                    audio exception: 声音异常
                    scenechange detection: 场景变更侦测
                    intelligent detection: 智能侦测(越界侦测|区域入侵|人脸侦测|声音异常|场景变更侦测)
                    face detection: 人脸侦测
                    pos record: POS录像
                    region entrance detection: 进入区域侦测
                    region exit detection: 离开区域侦测
                    loitering detection: 徘徊侦测
                    people gather detection: 人员聚集侦测
                    rapidmove detection: 快速运动侦测
                    parking detection: 停车侦测
                    unattended baggage detection: 物品遗留侦测
                    attended baggage detection: 物品拿取侦测
                    fire detection: 火点检测
                    vandalproof detection: 防破坏检测
                RecordSched: 时间段录像布防参数(时间段)，格式：12:00-14:30
                DelayRecordTime: 录象延时时间
                    5s: 5秒
                    10s: 10秒
                    30s: 30秒
                    1m: 1分钟
                    2m: 2分钟
                    5m: 5分钟
                    10m: 10分钟
                PreRecordTime: 预录时间
                    disable: 不预录
                    5s: 5秒
                    10s: 10秒
                    15s: 15秒
                    20s: 20秒
                    25s: 25秒
                    30s: 30秒
                    max time: 最大预录
                RecorderDuration: 录像保存的最长时间
                RedundancyRec: 是否冗余录像
                    True: 冗余录像
                    False: 不冗余录像
                AudioRec: 录像时复合流编码时是否记录音频数据
                    True: 记录音频
                    False: 不记录音频
                StreamType: 码流类型
                    Main: 主码流
                    Sub: 子码流
                    Third: 第三码流
                PassbackRecord: 是否回传录像
                    True: 回传录像
                    False: 不回传录像
                LockDuration: 录像锁定时长，单位小时,单位小时 0表示不锁定，录像段的时长大于锁定的持续时长的录像，将不会锁定
                RecordBackup: 是否存档录像
                    True: 存档录像
                    False: 不存档录像
                SVCLevel: SVC抽帧类型
                    False: 不抽
                    half: 抽二分之一
                    three_quarter: 抽四分之三
                RecordManage: 是否启用录像调度
                    True: 启用
                    False: 不启用
                ExtraSaveAudio: 是否启用单独存储音频录像
                    True: 启用
                    False: 不启用
        返回值: 设置成功True，设置失败抛出异常信息提示
        用例编写示例:
            | Netsdk Set Record Cfg V40 | channel=1 | day=1 | time_segment=1 | Record=True | DelayRecordTime=5s |
            | Netsdk Set Record Cfg V40 | 1 | 1 | 1 | Record=True | DelayRecordTime=5s |
        Python调用示例:
            netsdk_set_record_cfg_v40(channel=1, day=1, time_segment=1, 'Record=True', 'DelayRecordTime=5s')
            netsdk_set_record_cfg_v40(channel=1, day=1, time_segment=1, Record='True', DelayRecordTime='5s')
        SDK接口信息:
            SDK接口: NET_DVR_SetDVRConfig
            结构体: 无
            命令码: NET_DVR_SET_RECORDCFG_V40
        作者: huangzhangliang
        '''
        try:
            day = int(day)
            time_segment = int(time_segment)
        except Exception as e:
            raise Exception("%s day and time_segment must be integer: %s" % (self._get_method_name(), e.args))

        try:
            m_struRecordCfg = self._netsdk_get_record_cfg_v40(channel)
            para_value_list = self._get_parameter_value_list(string_para_set, keyword_para_set)
        except Exception as e:
            message = '%s failed, %s' % (self._get_method_name(), e.args)
            raise Exception(message)

        for parameter, value in para_value_list:
            if parameter == "Record":
                m_struRecordCfg.dwRecord = self._sdk_get_int_value(value, HikSdkStruct.reverse_Enable)
            elif parameter == "DelayRecordTime":
                m_struRecordCfg.dwRecordTime = self._sdk_get_int_value(value, HikSdkStruct.reverse_RecordTime)
            elif parameter == "PreRecordTime":
                m_struRecordCfg.dwPreRecordTime = self._sdk_get_int_value(value, HikSdkStruct.reverse_PreRecordTime)
            elif parameter == "RecorderDuration":
                m_struRecordCfg.dwRecorderDuration = int(value)
            elif parameter == "RedundancyRec":
                m_struRecordCfg.byRedundancyRec = self._sdk_get_int_value(value, HikSdkStruct.reverse_Enable)
            elif parameter == "AudioRec":
                m_struRecordCfg.byAudioRec = self._sdk_get_int_value(value, HikSdkStruct.reverse_Enable)
            elif parameter == "StreamType":
                m_struRecordCfg.byStreamType = self._sdk_get_int_value(value, HikSdkStruct.reverse_stream_type)
            elif parameter == "PassbackRecord":
                m_struRecordCfg.byPassbackRecord = self._sdk_get_int_value(value, HikSdkStruct.reverse_Enable)
            elif parameter == "ExtraSaveAudio":
                m_struRecordCfg.byExtraSaveAudio = self._sdk_get_int_value(value, HikSdkStruct.reverse_Enable)
            elif parameter == "RecordManage":
                m_struRecordCfg.byRecordManage = self._sdk_get_int_value(value, HikSdkStruct.reverse_Enable)
            elif parameter == "RecordBackup":
                m_struRecordCfg.byRecordBackup = self._sdk_get_int_value(value, HikSdkStruct.reverse_Enable)
            elif parameter == "LockDuration":
                m_struRecordCfg.wLockDuration = int(value)
            elif parameter == "SVCLevel":
                m_struRecordCfg.bySVCLevel = self._sdk_get_int_value(value, HikSdkStruct.reverse_SVCLevel)
            elif parameter == "AllDayRecord":
                m_struRecordCfg.struRecAllDay[day - 1].byAllDayRecord = self._sdk_get_int_value(value,
                                                                                                HikSdkStruct.reverse_Enable)
            elif parameter == "AllDayRecordType":
                m_struRecordCfg.struRecAllDay[day - 1].byRecordType = self._sdk_get_int_value(value,
                                                                                              HikSdkStruct.reverse_RecordType)
            elif parameter == "RecordType":
                m_struRecordCfg.struRecordSched[day - 1][time_segment - 1].byRecordType = self._sdk_get_int_value(value,
                                                                                                                  HikSdkStruct.reverse_RecordType)
            elif parameter == "RecordSched":
                if "-" in value:
                    timestart, timestop = value.split("-")
                    if ":" in timestart:
                        hour, minute = timestart.split(":")
                        if hour.isdigit() and minute.isdigit():
                            m_struRecordCfg.struRecordSched[
                                day - 1][time_segment - 1].struRecordTime.byStartHour = int(hour)
                            m_struRecordCfg.struRecordSched[
                                day - 1][time_segment - 1].struRecordTime.byStartMin = int(minute)
                        else:
                            print(('*WARN* %s input %s illegal: Wrong time!' % (self._get_method_name(), parameter)))
                    else:
                        print(('*WARN* %s input %s illegal: Wrong time!' % (self._get_method_name(), parameter)))

                    if ":" in timestop:
                        hour, minute = timestop.split(":")
                        if hour.isdigit() and minute.isdigit():
                            m_struRecordCfg.struRecordSched[
                                day - 1][time_segment - 1].struRecordTime.byStopHour = int(hour)
                            m_struRecordCfg.struRecordSched[
                                day - 1][time_segment - 1].struRecordTime.byStopMin = int(minute)
                        else:
                            print(('*WARN* %s input %s illegal: Wrong time!' % (self._get_method_name(), parameter)))
                    else:
                        print(('*WARN* %s input %s illegal: Wrong time!' % (self._get_method_name(), parameter)))
                else:
                    print(('*WARN* %s input %s illegal: Wrong time!' % (self._get_method_name(), parameter)))
            else:
                raise Exception("%s not Support parameter: %s" % (self._get_method_name(), parameter))

        try:
            return_code = self._netsdk_set_record_cfg_v40(channel, m_struRecordCfg)
        except Exception as e:
            message = '%s failed, %s' % (self._get_method_name(), e.args)
            raise Exception(message)

        return return_code

    def _netsdk_get_record_cfg_v40(self, channel=1):
        '''
        获取录像参数结构体
        参数:
            channel: 通道号，缺省默认为1，即通道1
        返回值: 录像参数结构体
        SDK接口信息:
            SDK接口: NET_DVR_GetDVRConfig
            结构体: NET_DVR_RECORD_V40
            命令码: NET_DVR_GET_RECORDCFG_V40
        作者: huangzhangliang
        '''
        m_struRecordCfg = HikSdkStruct.NET_DVR_RECORD_V40()
        command = HikSdkStruct.NET_DVR_GET_RECORDCFG_V40
        try:
            m_struRecordCfg = self._netsdk_config_get(channel, command, m_struRecordCfg)
        except Exception as e:
            message = '%s failed, %s' % (self._get_method_name(), e.args)
            raise Exception(message)
        return m_struRecordCfg

    def _netsdk_get_format_progress(self, lFormatHandle):
        '''
        获取格式化硬盘的进度。
        参数：
            lFormatHandle：格式化硬盘句柄,NET_DVR_FormatDisk()的返回值
        返回值：
            pCurrentFormatDisk：指向保存当前正在格式化的硬盘号的指针,硬盘号从0开始,-1为初始状态
            pCurrentDiskPos：指向保存当前正在格式化的硬盘的进度的指针,进度是0～100
            pFormatStatic：指向保存硬盘格式化状态的指针：
                0-正在格式化；
                1-硬盘全部格式化完成；
                2-格式化当前硬盘出错,不能继续格式化此硬盘,本地和网络硬盘都会出现此错误；
                3-由于网络异常造成网络硬盘丢失而不能开始格式化当前硬盘
        SDK接口信息:
            SDK接口: NET_DVR_GetFormatProgress
            结构体: 无
            命令码: 无
        作者: liangyuke
        '''
        pCurrentFormatDisk = c_long()
        pCurrentDiskPos = c_long()
        pFormatStatic = c_long()
        CHCNetSDK.NET_DVR_GetFormatProgress(lFormatHandle, byref(pCurrentFormatDisk), byref(pCurrentDiskPos),
                                            byref(pFormatStatic))
        return pCurrentFormatDisk.value, pCurrentDiskPos.value, pFormatStatic.value

    # 待测试-已通过
    def netsdk_format_disk(self, disk_number=0xFF):
        '''
        格式化硬盘
        参数：
            disk_number:硬盘号，从0开始，默认为0xFF,代表对所有硬盘有效（不包括只读硬盘）
        返回值：
            True：格式化成功
        SDK接口信息:
            SDK接口: NET_DVR_FormatDisk, NET_DVR_CloseFormatHandle
            结构体: 无
            命令码: 无
        作者: liangyuke
        '''
        if disk_number == 0xFF or disk_number == "0xFF":
            disk_number = 0xFF
            print("Formating all disk...")
        else:
            print(("Formatting, Disk number：" + str(disk_number)))
            disk_number = int(disk_number) - 1

        format_handle = CHCNetSDK.NET_DVR_FormatDisk(self.gUserId, disk_number)
        if format_handle == -1:
            errormsg = "Formatting error： " + self._get_last_error_msg()
            raise Exception(errormsg)
        FormatStatic = 0
        while not FormatStatic:
            time.sleep(2)
            (CurrentFormatDisk, CurrentDiskPos, FormatStatic) = self._netsdk_get_format_progress(format_handle)

        CHCNetSDK.NET_DVR_CloseFormatHandle(format_handle)
        if CurrentFormatDisk > -1 and CurrentDiskPos == 100 and FormatStatic == 1:
            return True
        elif FormatStatic == 2:
            raise Exception("Foramt disk error.")
        elif FormatStatic == 3:
            raise Exception("Foramt disk get network error.")
        else:
            raise Exception("Format disk get unknown error.")

    def _netsdk_device_config_get(self, command=None, structureIn=None, structureOut=None):
        '''
        使用NET_DVR_GetDeviceConfig接口获取设备的配置信息，每次只获取一个结构体
        参数:
            command: 命令号
            structureIn: 配置条件缓冲器指针
            structureOut:设备返回的内容参数
        返回值: 获取成功则返回功能对应的结构体列表，失败则抛出异常
        SDK接口信息:
            SDK接口: NET_DVR_GetDeviceConfig
            结构体: 无
            命令码: 无
        作者:huangzhangliang
        '''
        count = 1

        class lpStatusList(Structure):
            _fields_ = [("value", HikSdkStruct.DWORD)]

        statuslist = lpStatusList()
        return_code = CHCNetSDK.NET_DVR_GetDeviceConfig(self.gUserId, command, int(count),
                                                        byref(structureIn),
                                                        sizeof(structureIn),
                                                        byref(statuslist),
                                                        byref(structureOut),
                                                        sizeof(structureOut) * count)
        self._raise_exception_for_config_api(return_code, statuslist.value)
        return structureOut

    def _raise_exception_for_config_api(self, return_code=True, status_code=0, message=""):
        '''
        通过NET_DVR_GetDeviceConfig或NET_DVR_SetDeviceConfig返回的return_code及status_code来判断操作是否失败，如失败则抛出异常
        异常的内容格式： 设备IP , 执行的函数名称，错误码和错误消息。
        参数：
        return_code: NET_DVR_GetDeviceConfig和NET_DVR_SetDeviceConfig的返回值
        status_code: NET_DVR_GetDeviceConfig和NET_DVR_SetDeviceConfig操作的StatusList中的值
        备注：
        1）目前仅新接口（NET_DVR_GetDeviceConfig和NET_DVR_SetDeviceConfig）可以调用该方法
        对于老接口（NET_DVR_GetDVRConfig和NET_DVR_SetDVRConfig）以及内部封装的老接口
        （_netsdk_config_get和_netsdk_config_set）仍建议使用_raise_error_msg_if_false方法抛异常
        2）目前如果status_code中有错误，仅简单抛出status code，后续如果要抛出完整的SDK error描述信息，需要做完整的字典映射。
        3）仅限用于一次配置一个结构体参数的情况，批量多个配置不适用（func_name可能显示不正确）
        '''
        func_name = sys._getframe().f_back.f_code.co_name
        if status_code:
            message = '{0} {1} failed. status code = {2}. {3}'.format(self.ip, func_name, status_code, message)
            raise Exception(message)
        elif not return_code:
            message = self.ip + " " + func_name + " failed. " + self._get_last_error_msg() + message
            raise Exception(message)

    def _netsdk_get_workstatus_v40(self):
        '''
        获取设备状态
        参数：
        返回值：返回NET_DVR_WORKSTATE_V40结构体参数
        SDK接口信息:
            SDK接口: NET_DVR_GetDeviceConfig
            结构体: NET_DVR_GETWORKSTATE_COND, NET_DVR_WORKSTATE_V40
            命令码: NET_DVR_GET_WORK_STATUS
        作者: mashuangwei
        '''
        m_strincfg = HikSdkStruct.NET_DVR_GETWORKSTATE_COND()
        m_strincfg.dwSize = sizeof(m_strincfg)
        m_stroutcfg = HikSdkStruct.NET_DVR_WORKSTATE_V40()
        m_stroutcfg.dwSize = sizeof(m_stroutcfg)
        command = HikSdkStruct.NET_DVR_GET_WORK_STATUS
        self._netsdk_device_config_get(command, m_strincfg, m_stroutcfg)
        return m_stroutcfg

    # 待测试-已通过
    def netsdk_get_workstatus_v40(self) -> dict:
        '''
        获取设备状态,包括通道状态、硬盘状态
        参数：
        返回值：通道状态字典，如下
            {1L: {'SignalStatic': 'off line or video loss', 'LinkNum': 1L, 'IPLinkNum': 0L, 'ExceedMaxLink': 'not exceedmaxlink', 'HardwareStatic': 'exception', 'recordstatus': 'not recording', 'ClientIP': '10.8.8.8', 'BitRate': 2012576L, 'AllBitRate': 0L},'hddStatus': [{'HardDiskStatic': 'active', 'Volume': 953869L, 'FreeSpace': 808960L}]}
            SignalStatic: 连接的信号状态
            LinkNum: 连接该通道的客户端个数
            IPLinkNum: 如果该通道为IP接入，表示该IP接入当前的连接数
            ExceedMaxLink: 是否超出了单路6路连接数
            recordstatus: 通道是否在录像
            ClientIP: 连接该通道的客户端IP地址
            BitRate: 实际码率
            HardwareStatic: 通道硬件状态
            AllBitRate: 所有客户端和该通道连接的实际码率之和
            HardDiskStatic: 硬盘的状态
            Volume:硬盘容量，单位：MB
            FreeSpace: 硬盘剩余空间，单位：MB
            deviceStatus：设备状态
        SDK接口信息:
            SDK接口: NET_DVR_GetDeviceConfig
            结构体: NET_DVR_GETWORKSTATE_COND, NET_DVR_WORKSTATE_V40
            命令码: NET_DVR_GET_WORK_STATUS
        作者: mashuangwei
        '''

        try:
            m_workstatus = self._netsdk_get_workstatus_v40()
        except Exception as e:
            message = '%s, %s failed, %s' % (
                self.ip, self._get_method_name(), e.args)
            raise Exception(message)

        status_list = []
        all_status_dict = {}
        for i in range(HikSdkStruct.MAX_CHANNUM_V40):
            if m_workstatus.struChanStatic[i].dwChannelNo != 0xffffffff:
                status_dict = {}
                if m_workstatus.struChanStatic[i].byRecordStatic:
                    status_dict['recordstatus'] = 'recording'
                else:
                    status_dict['recordstatus'] = 'not recording'

                if m_workstatus.struChanStatic[i].bySignalStatic == 0:
                    status_dict['SignalStatic'] = 'normal'
                else:
                    status_dict['SignalStatic'] = 'off line or video loss'

                if m_workstatus.struChanStatic[i].byHardwareStatic:
                    status_dict['HardwareStatic'] = 'normal'
                else:
                    status_dict['HardwareStatic'] = 'exception'

                if m_workstatus.struChanStatic[i].byExceedMaxLink:
                    status_dict['ExceedMaxLink'] = 'exceedmaxlink'
                    for k in range(HikSdkStruct.MAX_LINK):
                        status_list.append(m_workstatus.struChanStatic[
                                               i].struClientIP[k].sIpV4.decode())
                else:
                    status_dict['ExceedMaxLink'] = 'not exceedmaxlink'
                    for k in range(m_workstatus.struChanStatic[i].dwLinkNum):
                        status_list.append(m_workstatus.struChanStatic[
                                               i].struClientIP[k].sIpV4.decode())
                status_dict['ClientIP'] = ','.join(status_list)
                status_dict['BitRate'] = m_workstatus.struChanStatic[
                    i].dwBitRate
                status_dict['LinkNum'] = m_workstatus.struChanStatic[
                    i].dwLinkNum
                status_dict['IPLinkNum'] = m_workstatus.struChanStatic[
                    i].dwIPLinkNum
                status_dict['AllBitRate'] = m_workstatus.struChanStatic[
                    i].dwAllBitRate
                all_status_dict[m_workstatus.struChanStatic[
                    i].dwChannelNo] = status_dict
            else:
                break
        temp_list = []
        for i in range(HikSdkStruct.MAX_DISKNUM_V30):
            status_dict = {}
            if m_workstatus.struHardDiskStatic[i].dwVolume == 0:
                continue
            if m_workstatus.struHardDiskStatic[i].dwHardDiskStatic == 0:
                status_dict['HardDiskStatic'] = 'active'
            elif m_workstatus.struHardDiskStatic[i].dwHardDiskStatic == 1:
                status_dict['HardDiskStatic'] = 'sleep'
            elif m_workstatus.struHardDiskStatic[i].dwHardDiskStatic == 2:
                status_dict['HardDiskStatic'] = 'exception'
            elif m_workstatus.struHardDiskStatic[i].dwHardDiskStatic == 3:
                status_dict['HardDiskStatic'] = 'sleep disk is err'
            elif m_workstatus.struHardDiskStatic[i].dwHardDiskStatic == 4:
                status_dict['HardDiskStatic'] = 'unformated'
            elif m_workstatus.struHardDiskStatic[i].dwHardDiskStatic == 5:
                status_dict['HardDiskStatic'] = 'off line'
            elif m_workstatus.struHardDiskStatic[i].dwHardDiskStatic == 6:
                status_dict['HardDiskStatic'] = 'formating'
            else:
                status_dict['HardDiskStatic'] = 'unknow err'
            status_dict['Volume'] = m_workstatus.struHardDiskStatic[i].dwVolume
            status_dict['FreeSpace'] = m_workstatus.struHardDiskStatic[
                i].dwFreeSpace
            temp_list.append(status_dict)
        all_status_dict['hddStatus'] = temp_list
        if m_workstatus.dwDeviceStatic == 0:
            all_status_dict['deviceStatus'] = 'normal'
        elif m_workstatus.dwDeviceStatic == 1:
            all_status_dict['deviceStatus'] = r'cpu used exceed 85%'
        elif m_workstatus.dwDeviceStatic == 2:
            all_status_dict['deviceStatus'] = 'hardware error'
        else:
            all_status_dict['deviceStatus'] = 'unknow error'
        return all_status_dict

    def netsdk_get_device_ability(self, ability_type=0x001, input_buffer=None):
        '''
        获取设备能力集
        参数:
            AbilityType: 能力类型
        返回值:
        SDK接口信息:
            SDK接口: NET_DVR_GetDeviceAbility
            结构体: 无
            命令码: 无
        '''
        # 输入缓存
        InPutLength = 2048
        OutPutLength = 20480

        class NET_DVR_ABILITYINPUT(Structure):
            _fields_ = [("cInput", c_char * InPutLength)]

        ability_type = int(ability_type, 16) if "0x" in str(ability_type) else ability_type
        if ability_type == 0x001 or ability_type == 0x002 or ability_type == 0x007 or ability_type == 0x200 or ability_type == 0x300:
            input_buffer = None
            input_length = 0
        else:
            ability_input = NET_DVR_ABILITYINPUT()
            ability_input.cInput = input_buffer.encode()
            input_length = len(input_buffer)
            input_buffer = byref(ability_input)

        # 输出缓存
        class NET_DVR_ABILITYOUTPUT(Structure):
            _fields_ = [("cOutput", c_char * OutPutLength)]

        ability_output = NET_DVR_ABILITYOUTPUT()
        output_length = sizeof(ability_output)

        ret = CHCNetSDK.NET_DVR_GetDeviceAbility(self.gUserId, ability_type, input_buffer, input_length,
                                                 byref(ability_output), output_length)
        print('ret=', ret)
        if not ret:
            self.lastErr = CHCNetSDK.NET_DVR_GetLastError()
            print(self._get_last_error_msg())
        # (ability_output.cOutput).decode('gbk')
        # print('ability_output.cOutput=',ability_output.cOutput)
        return ability_output.cOutput.decode('gbk')

    # 待测试,使用频率不高, 优先级往后移
    def netsdk_get_device_ability_info(self, channel=1, ability_info_node='VcaChanAbility'):
        '''
        获取设备能力集获取
        参数:
            channel: 通道号，从1开始
            ability_info_node: 指定节点，默认为ITDeviceAbility，支持以下能力集获取：
                EventAbility
                RecordAbility
                ChannelInputAbility
                PTZAbility
                HardDiskAbility
                GBT28181AccessAbility
                ITDeviceAbility
                IOAbility
                DynChannelAbility
                ROIAbility
                AccessProtocolAbility
                VcaDevAbility: 设备智能通道分析能力
                VcaCtrlAbility: 设备智能通道控制能力
                VcaChanAbility: 智能通道分析能力
                CameraMountAbility
                SecurityAbility
                BinocularAbility
                CameraParaDynamicAbility: 前端参数动态能力
                AlarmTriggerRecordAbility:设备报警触发录像能力,接口有问题,会获取到RecordAbility的能力
                SearchLogAbility :设备日志搜索能力
                CVRAbility: CVR设备能力
                ImageDisplayParamAbility:设备图像显示参数能力
        返回值:
            设备能力集xml
        SDK接口信息:
            SDK接口: NET_DVR_GetDeviceAbility
            结构体: NET_DVR_SNAP_ABILITYINPUT, NET_DVR_ABILITYOUTPUT
            命令码: 无
        作者:
        '''
        if ability_info_node == 'EventAbility':
            input_buffer = '''<EventAbility version="2.0"><channelNO>''' + str(
                channel) + '''</channelNO></EventAbility>'''
        elif ability_info_node == 'RecordAbility':
            input_buffer = '''<RecordAbility version="2.0"> '''
        elif ability_info_node == 'ChannelInputAbility':
            input_buffer = '''<ChannelInputAbility version="2.0"><channelNO>''' + str(
                channel) + '''</channelNO></ChannelInputAbility>'''
        elif ability_info_node == 'PTZAbility':
            input_buffer = '''<PTZAbility version="2.0"><channelNO>''' + str(channel) + '''</channelNO></PTZAbility>'''
        elif ability_info_node == 'HardDiskAbility':
            input_buffer = '''<HardDiskAbility version="2.0" />'''
        elif ability_info_node == 'GBT28181AccessAbility':
            input_buffer = '''<GBT28181AccessAbility version="2.0"><channelNO>1</channelNO></GBT28181AccessAbility>'''
        elif ability_info_node == 'ITDeviceAbility':
            input_buffer = '''<ITDeviceAbility version=”2.0”><channelNO>1</channelNO><ITCAbility/></ITDeviceAbility>'''
        elif ability_info_node == 'IOAbility':
            input_buffer = '''<IOAbility version="2.0"><channelNO>1</channelNO></IOAbility>'''
        elif ability_info_node == 'DynChannelAbility':
            input_buffer = '''<DynChannelAbility version="2.0"><channelNO>''' + str(
                channel) + '''</channelNO></DynChannelAbility>'''
        elif ability_info_node == 'ROIAbility':
            input_buffer = '''<ROIAbility version="2.0"><channelNO>1</channelNO></ROIAbility>'''
        elif ability_info_node == 'AccessProtocolAbility':
            input_buffer = '''<AccessProtocolAbility version="2.0"><channelNO>''' + str(
                channel) + '''</channelNO></AccessProtocolAbility>'''
        elif ability_info_node == 'VcaDevAbility':
            input_buffer = '''<VcaDevAbility version="2.0" />'''
        elif ability_info_node == 'VcaCtrlAbility':
            input_buffer = '''<VcaCtrlAbility version="2.0"><channelNO>''' + str(
                channel) + '''</channelNO></VcaCtrlAbility>'''
        elif ability_info_node == 'VcaChanAbility':
            input_buffer = '''<VcaChanAbility version="2.0"><channelNO>''' + str(
                channel) + '''</channelNO></VcaChanAbility>'''
        elif ability_info_node == 'CameraMountAbility':
            input_buffer = '''<CameraMountAbility version="2.0"><channelNO>''' + str(
                channel) + '''</channelNO></CameraMountAbility>'''
        elif ability_info_node == 'SecurityAbility':
            input_buffer = '''<SecurityAbility version="2.0"><channelNO>''' + str(
                channel) + '''</channelNO></SecurityAbility>'''
        elif ability_info_node == 'BinocularAbility':
            input_buffer = '''<BinocularAbility version="2.0"><channelNO>1</channelNO></BinocularAbility>'''
        elif ability_info_node == 'CameraParaDynamicAbility':
            input_buffer = '''<CameraParaDynamicAbility version="2.0"><channelNO>''' + str(
                channel) + '''</channelNO></CameraParaDynamicAbility>'''
        elif ability_info_node == 'AlarmTriggerRecordAbility':
            input_buffer = '''<AlarmTriggerRecordAbility version="2.0"><channelNO>''' + str(
                channel) + '''</channelNO></AlarmTriggerRecordAbility>'''
        elif ability_info_node == 'SearchLogAbility':
            input_buffer = '''<SearchLogAbility version="2.0"><channelNO>''' + str(
                channel) + '''</channelNO></SearchLogAbility>'''
        elif ability_info_node == 'ImageDisplayParamAbility':
            input_buffer = '''<ImageDisplayParamAbility version="2.0"><channelNO>''' + str(
                channel) + '''</channelNO></ImageDisplayParamAbility>'''
        elif ability_info_node == 'CVRAbility':
            input_buffer = '''<CVRAbility version="2.0" />'''
        else:
            raise Exception("Not support the type : %s" % ability_info_node)

        xml = self.netsdk_get_device_ability(0x011, input_buffer)
        print('xml=', xml)
        return xml

    # 这个几乎没怎么用，可以先不管
    def netsdk_check_stream_normal(self, channelNo, streamNo, delay=5):
        '''
        检查码流是否正常
        参数:
            channelNo: 通道号，起始值：1
            streamNo：码流号，起始值：0
        返回值:
        SDK接口信息:
            SDK接口: NET_DVR_SetRealDataCallBack
            结构体: 无
            命令码: 无
        '''
        global is_encode_stream
        is_encode_stream = False
        # global dataType
        # dataType = False

        handle = self.StartPreview(int(channelNo), int(streamNo))
        if handle >= 0:
            ret = CHCNetSDK.NET_DVR_SetRealDataCallBack(handle, RealDataCallBack_func, 0)
            if ret:
                time.sleep(float(delay))
                if is_encode_stream:
                    print("%s0%s 码流正常!" % (channelNo, int(streamNo) + 1))
                else:
                    self.StopPreview(handle)
                    error_message = "%s0%s 码流数据异常!" % (channelNo, int(streamNo) + 1)
                    raise Exception(error_message)
            else:
                self.StopPreview(handle)
                self.lastErr = CHCNetSDK.NET_DVR_GetLastError()
                error_message = "%s0%s 取流失败,原因:%s!" % (channelNo, int(streamNo) + 1, self._get_last_error_msg())
                raise Exception(error_message)
        else:
            self.StopPreview(handle)
            self.lastErr = CHCNetSDK.NET_DVR_GetLastError()
            error_message = "%s0%s 取流失败,原因:%s!" % (channelNo, int(streamNo) + 1, self._get_last_error_msg())
            raise Exception(error_message)

        self.StopPreview(handle)
        return True

    # 待测试,使用频率不高, 优先级往后移
    def netsdk_download_record_by_name(self, file_name, download_path):
        '''
        按文件名下载录像文件至指定路径（绝对路径）
        参数:
            file_name: 文件名，通过调用netsdk_search_record_to_get_file_name或_netsdk_search_record_by_condition获取
            download_path: 保存的录像文件绝对路径，输入字符串(str)，例如: 'C:\\DownLoad\\record1.mp4'
        返回值:
        SDK接口信息:
            SDK接口: NET_DVR_GetFileByName
            结构体: 无
            命令码: 无
        作者: chenhuaguo
        '''
        # 参数合法性判断
        ill_char = set(r'\/:*?"<>|')  # 非法路径名字符集合
        # 文件名
        # print(type(file_name))
        if not isinstance(file_name, str):
            message = '%s, %s input parameter illegal: Wrong file_name!' % (self.ip, self._get_method_name())
            raise Exception(message)
        # 保存路径名：保存文件夹存在，文件名无非法字符，且后缀为mp4
        if not isinstance(download_path, str) \
                or not os.path.isdir(os.path.split(str(download_path))[0]) \
                or len(set(os.path.split(str(download_path))[1]) & ill_char) \
                or os.path.splitext(str(download_path))[1] != '.mp4':
            message = '%s, %s input parameter illegal: Wrong download_path!' % (self.ip, self._get_method_name())
            raise Exception(message)
        saved_file_path = download_path.encode(sys_encode)
        file_name = file_name.encode(sys_encode)
        # 获取下载句柄
        self.download_handle = CHCNetSDK.NET_DVR_GetFileByName(self.gUserId, file_name, saved_file_path)
        if self.download_handle == -1:
            message = '%s download record by name %s failed, %s' \
                      % (self.ip, file_name, self._get_last_error_msg())
            raise Exception(message)
        # 下载文件
        try:
            self._netsdk_download_file()
        except Exception as e:
            message = '%s download record by name %s failed, %s' \
                      % (self.ip, file_name, e.args)
            raise Exception(message)
        message = '%s download record by name %s to %s successfully.' \
                  % (self.ip, file_name, saved_file_path)
        print(message)
        if os.path.getsize(saved_file_path) / 1024 / 1024 / 1024 >= 4:
            message = '*WARN* %s is larger than 4GB.' % saved_file_path
            print(message)

    def _netsdk_download_file(self):
        '''
        下载录像文件
        参数:
        返回值:
        SDK接口信息:
            SDK接口: NET_DVR_PlayBackControl_V40
            结构体: 无
            命令码: NET_DVR_PLAYGETPOS
        作者: chenhuaguo
        '''
        ret = CHCNetSDK.NET_DVR_PlayBackControl_V40(self.download_handle, HikSdkStruct.NET_DVR_PLAYSTART,
                                                    None, None, None, None)
        if not ret:
            message = 'download_start error, %s' % self._get_last_error_msg()
            raise Exception(message)
        else:
            message = '%s start download record.' % self.ip
            print(message)

        download_pos = 0
        message = ''
        # 下载进度判断
        while download_pos < 100:
            retry_times = 0
            while retry_times <= 10:  # 获取下载进度失败重试次数不超过10次
                download_pos = self._netsdk_download_get_position()
                if download_pos is None:
                    retry_times += 1
                    time.sleep(1)
                    continue
                else:
                    break
            else:
                break
            time.sleep(1)  # 等待1秒后再次获取下载进度
        ret = CHCNetSDK.NET_DVR_StopGetFile(self.download_handle)
        if not ret:
            message = 'NET_DVR_StopGetFile error, %s' % self._get_last_error_msg()
            raise Exception(message)
        else:
            message = '%s stop download record.' % self.ip
            print(message)
        if download_pos is None:
            message = '_netsdk_download_file error, get download postion retry times exceeded 10.'
            raise Exception(message)
        elif download_pos > 100:
            message = '_netsdk_download_file error, download abnormal.'
            raise Exception(message)

    def _netsdk_download_get_position(self):
        '''
        获取下载进度百分比，返回当前下载的进度百分比（正常：0～100，异常:>100)
        参数:
        返回值:
        SDK接口信息:
            SDK接口: NET_DVR_PlayBackControl_V40
            结构体: 无
            命令码: NET_DVR_PLAYGETPOS
        作者: chenhuaguo
        '''
        position = c_int32(0)
        print(position)
        ret = CHCNetSDK.NET_DVR_PlayBackControl_V40(self.download_handle, HikSdkStruct.NET_DVR_PLAYGETPOS, None, None,
                                                    byref(position), sizeof(position))
        if not ret:
            message = '_netsdk_download_get_position error, %s' % self._get_last_error_msg()
            print(('*WARN* %s %s' % (self.ip, message)))
            return
        else:
            if position.value > 100:
                print(('*WARN* %s download abnormal!' % self.ip))
            return position.value

    # 待测试,使用频率不高, 优先级往后移
    def netsdk_download_record_by_time(self, channel=1, start_time=None, stop_time=None, download_dir=None):
        '''
        按时间下载录像文件至指定文件夹
        参数:
            channel: 通道号，缺省默认为1，即通道1
            start_time: 下载时间段的开始时间，输入时间格式字符串(str)，缺省为None, 默认为当天00:00:00
                        字符串格式为: 'YYYY-MM-DD hh:mm:ss', 例如: '2013-09-17 09:30:30'
            stop_time: 下载时间段的结束时间，输入时间格式字符串(str)，缺省为None, 默认为当天23:59:59
                       字符串格式为: 'YYYY-MM-DD hh:mm:ss', 例如: '2013-09-17 09:30:30'
            download_dir: 下载录像保存到指定的文件夹的绝对路径，输入字符串(str)
                          缺省为None，表示使用默认路径'HITA_OUTPUT_PATH\\Data\\DownLoad'，其中HITA_OUTPUT_PATH可以在settings.py中修改
                          保存的录像文件名默认格式为: IP_通道号_指定时间段开始时间（全数字年月日时分秒)_指定时间段结束时间(全数字年月日时分秒)，
                          例如: 172.10.8.133_01_20130929132136_20130929141610.mp4
        返回值: 文件保存的绝对路径
        SDK接口信息:
            SDK接口: NET_DVR_GetFileByTime_V40
            结构体: 无
            命令码: 无
        作者: chenhuaguo
        '''
        # 参数合法性判断及查询结构体填充
        file_condition = HikSdkStruct.NET_DVR_PLAYCOND()
        # 通道号
        if isinstance(channel, str) and channel.isdigit() and int(channel) > 0:
            channel = int(channel)
        elif isinstance(channel, int) and channel > 0:
            print('no action needed!')
        else:
            message = '%s, %s input parameter illegal: Wrong channel!' % (self.ip, self._get_method_name())
            raise Exception(message)
        file_condition.dwChannel = channel
        # 搜索起止时间
        if not start_time:
            start_time = time.strftime('%Y-%m-%d 00:00:00')
        if not stop_time:
            stop_time = time.strftime('%Y-%m-%d 23:59:59')
        stop_time_tmp = int(time.mktime(time.strptime(stop_time, "%Y-%m-%d %H:%M:%S")))
        start_time_tmp = int(time.mktime(time.strptime(start_time, "%Y-%m-%d %H:%M:%S")))
        if start_time_tmp > stop_time_tmp:
            raise Exception(
                'netsdk_download_record_by_time input parameter illegal! start_time[%s] is later than stop_time[%s]' % (
                start_time, stop_time))

        try:
            file_condition.struStartTime = self._string_to_net_dvr_time(start_time)
            file_condition.struStopTime = self._string_to_net_dvr_time(stop_time)
        except Exception as e:
            raise Exception('netsdk_download_record_by_time input parameter illegal! %s' % e.args)
        if time.strptime(start_time, '%Y-%m-%d %H:%M:%S') >= time.strptime(stop_time, '%Y-%m-%d %H:%M:%S'):
            raise Exception('netsdk_download_record_by_time input parameter illegal: start_time later than stop_time!')
        file_condition.byDrawFrame = 0  # 不抽帧
        # 下载文件夹路径
        if download_dir is None:
            download_dir = os.path.join('C:\\DownLoad')
        # 默认录像下载文件夹不存在时创建文件夹
        if not os.path.exists(download_dir):
            os.makedirs(download_dir)
        if not isinstance(download_dir, str) or not os.path.isdir(download_dir):
            message = '%s, %s input parameter illegal: Wrong download_dir!' % (self.ip, self._get_method_name())
            raise Exception(message)
        # 下载文件保存路径
        begin_time = start_time.replace(':', '').replace('-', '').replace(' ', '')
        end_time = stop_time.replace(':', '').replace('-', '').replace(' ', '')
        saved_file_name = '%s_%02d_%s_%s.mp4' % (self.ip, channel, begin_time, end_time)

        saved_file_path = os.path.join(download_dir, saved_file_name)

        # 即时刷新通道录像索引(需设备支持)
        try:
            ret = CHCNetSDK.NET_DVR_UpdateRecordIndex(self.gUserId, channel)
            if not ret:
                message = '_netsdk_update_record_index failed, %s' % self._get_last_error_msg()
                raise Exception(message)
        except Exception as e:
            print(('*WARN* 即时刷新通道录像索引(需设备支持) %s %s' % (self.ip, e.args)))
        # 获取下载句柄
        self.download_handle = CHCNetSDK.NET_DVR_GetFileByTime_V40(self.gUserId, saved_file_path.encode(sys_encode),
                                                                   byref(file_condition))
        if self.download_handle == -1:
            message = '%s download channel %d record by time %s ~ %s failed, %s' \
                      % (self.ip, channel, start_time, stop_time, self._get_last_error_msg())
            raise Exception(message)
        # 下载文件
        try:
            self._netsdk_download_file()
        except Exception as e:
            message = '%s download channel %d record by time %s ~ %s failed, %s' \
                      % (self.ip, channel, start_time, stop_time, e.args)
            raise Exception(message)
        message = '%s download channel %d record by time %s ~ %s to %s successfully.' \
                  % (self.ip, channel, start_time, stop_time, saved_file_path)
        print(message)
        if os.path.getsize(saved_file_path) / 1024 / 1024 / 1024 >= 4:
            message = '*WARN* %s is larger than 4GB.' % saved_file_path
            print(message)
        return saved_file_path

    # 待测试,使用频率不高, 优先级往后移
    def netsdk_download_picture(self, file_name, save_path):
        '''
        图片下载，按文件名下载设备端的抓图
        参数：
            file_name ：保存的文件名.
            save_path ：下载的文件保存的路径
        返回值：
        SDK接口信息:
            SDK接口: NET_DVR_GetPicture
            结构体: 无
            命令码: 无
        作者:chenhuaguo
        '''
        print(file_name)
        ret_value = CHCNetSDK.NET_DVR_GetPicture(self.gUserId, file_name.encode("gbk"), save_path.encode("utf-8"))
        if not ret_value:
            raise Exception('lastErr:', self._get_last_error_msg())

    # 待测试,使用频率不高, 优先级往后移
    def netsdk_search_picture(self, channel=1, picture_type='All', start_time=None, stop_time=None, *string_para_set,
                              **keyword_para_set):
        '''
       根据类型和时间查找图片，返回图片信息字典的列表
        参数:
            channel: 通道号，缺省默认为1，即通道1
            picture_type: 图片类型, 输入字符串(str)，定义如下:
                All: 全部(缺省默认);
                Schedule: 定时抓图;
                Motion Detect: 移动侦测;
                Alarm: 报警触发;
                Alarm|Motion: 报警触发或移动侦测;
                Alarm&Motion: 报警触发和移动侦测;
                Manual Capture: 手动抓图;
                VCA Alarm: 智能报警;
                PIR Alarm: PIR报警;
                WIRELESS Alarm: 无线报警;
                CALLHELP Alarm: 呼救报警;
                Preview Capture: 预览时截图;
                Detect Face Alarm: 人脸检测报警;
                Traverse Plane Detection Alarm: 越界侦测报警;
                Field Detection Alarm: 区域入侵侦测
                Scene Detection: 场景变更侦测
                Local Playback Capture: 设备本地回放时截图
                Intelligent Detection: 智能侦测
                Region Entrance Detection: 进入区域侦测
                Region Exit Detection: 离开区域侦测
                Loitering Detection: 徘徊侦测
                People Gather Detection: 人员聚集侦测
                Rapidmove Detection: 快速运动侦测
                Parking Detection: 停车侦测
                Unattended Baggage Detection: 物品遗留侦测
                Attended Baggage Detection: 物品拿取侦测
                Fire Detection: 火点检测
                Vandalproof Detection: 防破坏检测
                Face Capture: 人脸抓拍
                Face Capture Modeling: 人脸抓拍建模
                MixedTargetDetection: 混合目标检测
                HVTVehicleDetection: 混行检测
                ANPR: 车牌侦测

            start_time: 搜索开始时间，输入时间格式字符串(str)，缺省为None, 默认为当天00:00:00
                        字符串格式为: 'YYYY-MM-DD hh:mm:ss', 例如: '2013-09-17 09:30:30'
            stop_time: 搜索结束时间，输入时间格式字符串(str)，缺省为None, 默认为当天23:59:59
                       字符串格式为: 'YYYY-MM-DD hh:mm:ss', 例如: '2013-09-17 09:30:30'
            string_para_set和keyword_para_set: 可变参数(0个或多个）传入待设置的参数及其参数值。
            支持设置的参数及值(传入的参数名称必须与之完全一致）如下:
                NeedCard:是否需要卡号
                    True:是
                    False:不需要
                CardNum:卡号
                Province:省份，输入为身份的全评(如:安徽省则输入ANHUI)，或者输入ALL表示查找所有省
                TrafficType:图片检索生效项(仅智能交通设备支持)，具体类型如下:
                    LICENSE:车牌号码
                    PLATECOLOR:车牌颜色
                    CARDNO:卡号
                    PLATETYPE:车牌类型
                    LISTTYPE:车辆名单类型
                    INDEX:数据流水号
                    OPERATE_INDEX:操作数
                VehicleType:车辆类型(仅智能交通设备支持)，具体类型如下:
                    OTHER:其它车型
                    SMALLCAR:小型车
                    BIGCAR:大型车
                    BUS:客车
                    TRUCK:货车
                    CAR:轿车
                    MINIBUS:面包车
                    SMALL_TRUCK:小货车
                IllegalType:违规检测类型(仅智能交通设备支持)，具体类型如下:
                    POSTPIC:卡口图片
                    LOWSPEED:低速
                    HIGHSPEED:高速
                    RETROGRADE:逆行
                    RUSH_REDLIGHT:闯红灯
                    PRESS_LANE:压车道线
                    VIOLATE_GUIDE:不按导向
                    ROAD_STRAND:路口滞留(设备不支持)
                    VEHICLE_ILLEGAL_LANE:机占非
                    ILLEGAL_LANE_CHANGE:违法变道
                    ILLEGAL_LANE_DRIVE:不按车道
                    VIOLATE_BAN:违法禁令
                    CROSS_PARKING:路口停车
                    GREEN_PARKING:绿灯停车
                SubHvtType:混行检测查找子类型
                    All:全部
                    MotorVehicle:机动车(机动车子类型中支持车牌检索、省份检索)
                    Non-MotorVehicle:非机动车
                    Pedestrian:行人
        返回值: 图片信息字典的列表，图片信息字典的键包括:
              Name: 图片名称，字符串
              Time: 图片时间，字符串，格式为: 'YYYY-MM-DD hh:mm:ss', 例如: '2013-09-17 09:30:30'
              Size: 图片大小 ，整数，单位: 字节(Byte)
        用例编写示例:
            | Netsdk Search Picture | channel=1 | picture_type=All | start_time=2013-10-17 09:30:30 | stop_time=2013-11-17 09:30:30 | NeedCard=True | Province=ANHUI |
            | Netsdk Search Picture | 1 | All | 2013-10-17 09:30:30 | 2013-12-17 09:30:30 | NeedCard=True | Province=ANHUI |
        Python调用示例:
            netsdk_search_picture(channel=1, picture_type='All', start_time=2013-10-17 09:30:30, stop_time=2013-12-17 09:30:30,  NeedCard='True', Province='ANHUI')
            netsdk_search_picture(channel=1, picture_type='All', start_time=2013-10-17 09:30:30, stop_time=2013-12-17 09:30:30, 'NeedCard=True', 'Province=ANHUI')
        SDK接口信息:
            SDK接口: NET_DVR_FindNextPicture, NET_DVR_CloseFindPicture
            结构体: NET_DVR_FIND_PICTURE_PARAM, NET_DVR_FIND_PICTURE
            命令码: 无
        作者: chenhuaguo
        '''
        print(f'netsdk_search_picture(channel={channel}, picture_type={picture_type}')
        pic_para = HikSdkStruct.NET_DVR_FIND_PICTURE_PARAM()
        find_data = HikSdkStruct.NET_DVR_FIND_PICTURE()
        picture_list = []
        try:
            pic_para.dwSize = sizeof(HikSdkStruct.NET_DVR_FIND_PICTURE_PARAM)
            pic_para.lChannel = int(channel)
            if picture_type in picture_type_map:
                pic_para.byFileType = picture_type_map[picture_type]
            else:
                pic_para.byFileType = int(picture_type)
            print(f'pic_para.byFileType={pic_para.byFileType}')
            print('start_time=', start_time)
            print('stop_time=', stop_time)
            if not start_time:
                start_time = time.strftime('%Y-%m-%d 00:00:00')
            if not stop_time:
                stop_time = time.strftime('%Y-%m-%d 23:59:59')
            print('start_time=', start_time)
            print('stop_time=', stop_time)
            stop_time_tmp = int(time.mktime(time.strptime(stop_time, "%Y-%m-%d %H:%M:%S")))
            start_time_tmp = int(time.mktime(time.strptime(start_time, "%Y-%m-%d %H:%M:%S")))
            if start_time_tmp > stop_time_tmp:
                raise Exception(
                    'netsdk_search_picture input parameter illegal! start_time[%s] is later than stop_time[%s]' % (
                    start_time, stop_time))

            pic_para.struStartTime = self._string_to_net_dvr_time(start_time)
            pic_para.struStopTime = self._string_to_net_dvr_time(stop_time)
            para_value_list = self._get_parameter_value_list(string_para_set, keyword_para_set)
            for parameter, value in para_value_list:
                print(parameter, value)
                if parameter == "NeedCard":
                    if value in Enable:
                        pic_para.byNeedCard = HikSdkStruct.Enable[value]
                    else:
                        pic_para.byNeedCard = int(value)
                elif parameter == "CardNum":
                    pic_para.sCardNum = utils.string_to_cbytearray(value, HikSdkStruct.CARDNUM_LEN_V30)
                elif parameter == "Province":
                    if value.upper() in HikSdkStruct.reverse_ProvinceMapping:
                        pic_para.byProvince = HikSdkStruct.reverse_ProvinceMapping[value.upper()]
                    else:
                        pic_para.byProvince = int(value)
                elif parameter == "TrafficType":
                    if value in HikSdkStruct.TrafficType:
                        pic_para.dwTrafficType = HikSdkStruct.TrafficType[value]
                    else:
                        pic_para.dwTrafficType = int(value)
                elif parameter == "VehicleType":
                    if value in HikSdkStruct.VehicleType:
                        pic_para.dwVehicleType = HikSdkStruct.VehicleType[value]
                    else:
                        pic_para.dwVehicleType = int(value)
                elif parameter == "IllegalType":
                    if value in HikSdkStruct.IllegalType:
                        pic_para.dwIllegalType = HikSdkStruct.IllegalType[value]
                    else:
                        pic_para.dwIllegalType = int(value)
                elif parameter == "LaneNo":
                    pic_para.byLaneNo = int(value)
                elif parameter == "SubHvtType":
                    if value in HikSdkStruct.SubHvtType:
                        pic_para.bySubHvtType = HikSdkStruct.SubHvtType[value]
                    else:
                        pic_para.bySubHvtType = int(value)
                elif parameter == "License":
                    pic_para.sLicense = utils.string_to_cchararray(value, HikSdkStruct.MAX_LICENSE_LEN)
                else:
                    message = 'Parameter %s not support' % parameter
                    raise Exception(message)
        except Exception as e:
            print(traceback.format_exc())
            message = '%s, %s input parameter illegal: %s!' % (self.ip, self._get_method_name(), e)
            raise Exception(message)
        # 按条件搜索图片
        find_handle = CHCNetSDK.NET_DVR_FindPicture(self.gUserId, byref(pic_para))
        print(f'find_handle:{find_handle}')
        if find_handle < 0:
            message = '%s search picture failed, %s' % (self.ip, self._get_last_error_msg())
            raise Exception(message)
        message = ''

        retry_times = 0  # 重试次数
        while retry_times <= 10:  # 重试不超过10次
            pic_info = {}
            ret = CHCNetSDK.NET_DVR_FindNextPicture(find_handle, byref(find_data))
            print('NET_DVR_FindNextPicture ret=' + str(ret))
            if ret == HikSdkStruct.NET_DVR_FILE_SUCCESS:
                retry_times = 0
                pic_info['Name'] = (find_data.sFileName).decode("gbk")
                pic_info['Time'] = self._net_dvr_time_to_string(find_data.struTime)
                pic_info['Size'] = int(find_data.dwFileSize)
                picture_list.append(pic_info)
            elif ret == HikSdkStruct.NET_DVR_ISFINDING:
                time.sleep(0.5)
                retry_times -= 1
            elif ret == HikSdkStruct.NET_DVR_NOMOREFILE or ret == HikSdkStruct.NET_DVR_FILE_NOFIND:
                break
            else:
                message = '%s search picture failed, %s' % (self.ip, self._get_last_error_msg())
                break
        else:  # 重试超出限定次数
            message = '%s search picture failed, retry times exceeded 10.\n' % self.ip

        ret = CHCNetSDK.NET_DVR_CloseFindPicture(find_handle)
        print('ret=', ret)
        if not ret:
            message += '%s search picture stop search failed, %s' % (self.ip, self._get_last_error_msg())
            raise Exception(message)
        elif message:
            raise Exception(message.rstrip())
        if len(picture_list) == 0:
            print('*WARN* There is no picture match the query.')
        return picture_list


    # 这个几乎没怎么用，可以先不管
    def netsdk_upload_logo(self, channel=1, logo_path='', X=0, Y=0):
        '''
        对指定通道上传LOGO
        参数:
            channel: 通道号，缺省默认为1，即通道1
            logo_path: 待叠加图片文件的绝对路径 ，图片宽、高必须是32的倍数
            X: 图片叠加位置的X坐标，输入整数
            Y: 图片叠加位置的Y坐标，输入整数
        返回值：
        SDK接口信息:
            SDK接口: NET_DVR_UploadLogo
            结构体: 无
            命令码: NET_DVR_GET_LOGO_OVERLAYCFG
        作者:chenhuaguo
        '''
        logo_cfg = HikSdkStruct.NET_DVR_DISP_LOGOCFG()
        try:
            pic = open(logo_path.encode(sys_encode), 'rb')
            logo_size = int(os.path.getsize(pic.name))
            pic_buff = os.read(pic.fileno(), logo_size)
            pic.close()
            logo_cfg.dwCorordinateX = int(X)
            logo_cfg.dwCorordinateY = int(Y)
            logo_cfg.dwLogoSize = logo_size
            ret = CHCNetSDK.NET_DVR_UploadLogo(self.gUserId, int(channel),
                                               byref(logo_cfg), pic_buff)
        except Exception as e:
            message = '%s, %s failed, %s' % (self.ip, self._get_method_name(), e.args)
            raise Exception(message)

        if not ret:
            message = '%s upload logo failed, %s' % (self.ip, self._get_last_error_msg())
            raise Exception(message)

    def _netsdk_get_dev_security_cfg(self):
        '''
        获取设备的安全使能
        参数：
        返回值: 设备的安全使能结构体
        SDK接口信息:
            SDK接口: NET_DVR_GetDVRConfig
            结构体: NET_DVR_SECURITY_CFG
            命令码: NET_DVR_GET_SECURITY_CFG
        作者:chenhuaguo
        '''
        m_struDevSecurityCfg = HikSdkStruct.NET_DVR_SECURITY_CFG()
        command = HikSdkStruct.NET_DVR_GET_SECURITY_CFG
        try:
            m_struDevSecurityCfg = self._netsdk_config_get(
                1, command, m_struDevSecurityCfg)
        except Exception as e:
            message = '%s failed, %s' % (self._get_method_name(), e.args)
            raise Exception(message)
        return m_struDevSecurityCfg

    #  这个几乎没怎么用，可以先不管
    def netsdk_get_dev_security_cfg(self, *parameters):
        '''
        获取设备的安全使能
        参数:
            parameters: 获取设备的安全使能元组, 输入字符串(str)，定义如下(多个字符串之间逗号隔开，如:'SSHServer'):
                CommuMode:私有协议通信模式
                    Compatibility:兼容
                    Security:安全
                SSHServer: SSH服务
                    True: 启用
                    False: 不启用
                WebAuthentication: web认证配置
                    digest
                    basic
                    digest/basic
                RtspAuthentication: rtsp认证配置
                    disable: 禁用
                    basic
                    digest
                    digest/basic
                TelnetServer: telnet设置
                    True: 启用
                    False: 不启用
                IllegalLoginLock: 开启登录锁定
                    True: 启用
                    False: 不启用
                StreamEncryption:码流加密
                    True: 加密
                    False: 不加密
                AntiAttack:开启防攻击功能
                    True: 启用(socket延时5s关闭)
                    False: 不启用
        返回值: 设备的安全使能字典
        用例编写示例:
            | ${return_dict}= | Netsdk Get Dev Security Cfg | SSHServer | WebAuthentication | RtspAuthentication |
        Python调用示例:
            return_dict = netsdk_get_dev_security_cfg('SSHServer', 'WebAuthentication', 'RtspAuthentication')
        SDK接口信息:
            SDK接口: NET_DVR_GetDVRConfig
            结构体: NET_DVR_SECURITY_CFG
            命令码: NET_DVR_GET_SECURITY_CFG
        作者: yuhouqiang
        '''
        try:
            m_struDevSecurityCfg = self._netsdk_get_dev_security_cfg()
        except Exception as e:
            message = '%s failed, %s' % (self._get_method_name(), e.args)
            raise Exception(message)

        parameter_value_dict = {}

        if not parameters:
            parameters = ['CommuMode', 'SSHServer', 'WebAuthentication', 'RtspAuthentication',
                          'TelnetServer', 'IllegalLoginLock', 'StreamEncryption', 'AntiAttack']

        for parameter in parameters:
            if parameter == "SSHServer":
                parameter_value_dict['SSHServer'] = Enable.get(
                    m_struDevSecurityCfg.bySSHServer, m_struDevSecurityCfg.bySSHServer)
            elif parameter == "CommuMode":
                parameter_value_dict['CommuMode'] = CommuMode.get(
                    m_struDevSecurityCfg.byCommuMode, m_struDevSecurityCfg.byCommuMode)
            elif parameter == "WebAuthentication":
                parameter_value_dict['WebAuthentication'] = WebAuthentication.get(
                    m_struDevSecurityCfg.byWebAuthentication, m_struDevSecurityCfg.byWebAuthentication)
            elif parameter == "RtspAuthentication":
                parameter_value_dict['RtspAuthentication'] = RtspAuthentication.get(
                    m_struDevSecurityCfg.byRtspAuthentication, m_struDevSecurityCfg.byRtspAuthentication)
            elif parameter == "TelnetServer":
                parameter_value_dict['TelnetServer'] = Enable.get(
                    m_struDevSecurityCfg.byTelnetServer, m_struDevSecurityCfg.byTelnetServer)
            elif parameter == "IllegalLoginLock":

                parameter_value_dict['IllegalLoginLock'] = IllegalLoginLock_Enable.get(
                    m_struDevSecurityCfg.byIllegalLoginLock, m_struDevSecurityCfg.byIllegalLoginLock)
                # print('m_struDevSecurityCfg.byIllegalLoginLock=',m_struDevSecurityCfg.byIllegalLoginLock,IllegalLoginLock_Enable)
            elif parameter == "StreamEncryption":
                parameter_value_dict['StreamEncryption'] = Enable.get(
                    m_struDevSecurityCfg.byStreamEncryption, m_struDevSecurityCfg.byStreamEncryption)
            elif parameter == "AntiAttack":
                parameter_value_dict['AntiAttack'] = IllegalLoginLock_Enable.get(
                    m_struDevSecurityCfg.byAntiAttack, m_struDevSecurityCfg.byAntiAttack)
            else:
                raise Exception("Not support parameter " + parameter)

        return parameter_value_dict

    def _netsdk_set_dev_security_cfg(self, m_struDevSecurityCfg=None):
        '''
        设置设备的安全使能结构体
        参数:
            m_struDevSecurityCfg: 设备的安全使能结构体(NET_DVR_SECURITY_CFG())
        返回值: 设置成功True，设置失败抛出异常信息提示
        SDK接口信息:
            SDK接口: NET_DVR_SetDVRConfig
            结构体: 无
            命令码: NET_DVR_SET_SECURITY_CFG
        作者: yuhouqiang
        '''
        command = HikSdkStruct.NET_DVR_SET_SECURITY_CFG
        try:
            return_code = self._netsdk_config_set(
                1, command, m_struDevSecurityCfg)
        except Exception as e:
            message = '%s failed, %s' % (self._get_method_name(), e.args)
            raise Exception(message)
        return return_code

    #  这个几乎没怎么用，可以先不管
    # add by yuhouqiang
    def netsdk_set_dev_security_cfg(self, *string_para_set, **keyword_para_set):
        '''
        设置设备的安全使能
        参数:
            string_para_set和keyword_para_set: 可变参数(0个或多个）传入待设置的参数及其参数值。
            支持设置的参数及值(传入的参数名称必须与之完全一致）如下:
                CommuMode:私有协议通信模式
                    Compatibility:兼容
                    Security:安全
                SSHServer: SSH服务
                    True: 启用
                    False: 不启用
                WebAuthentication: web认证配置
                    digest
                    basic
                    digest/basic
                RtspAuthentication: rtsp认证配置
                    disable: 禁用
                    basic
                    digest
                    digest/basic
                TelnetServer: telnet设置
                    True: 启用
                    False: 不启用
                IllegalLoginLock: 开启登录锁定
                    True: 启用
                    False: 不启用
                StreamEncryption:码流加密
                    True: 加密
                    False: 不加密
                AntiAttack:开启防攻击功能
                    True: 启用(socket延时5s关闭)
                    False: 不启用
        返回值: 设置成功返回True，设置失败抛出异常信息提示
        用例编写示例:
            | Netsdk Set Dev Security Cfg | SSHServer=True | WebAuthentication=Digest |
        Python调用示例:
            netsdk_set_dev_security_cfg('SSHServer=True', 'WebAuthentication=Digest')
            netsdk_set_dev_security_cfg(SSHServer='True', WebAuthentication='Digest')
        SDK接口信息:
            SDK接口: NET_DVR_SetDVRConfig
            结构体: NET_DVR_SECURITY_CFG
            命令码: NET_DVR_SET_SECURITY_CFG
        作者: yuhouqiang
        '''
        try:
            m_struDevSecurityCfg = self._netsdk_get_dev_security_cfg()
            para_value_list = self._get_parameter_value_list(
                string_para_set, keyword_para_set)
        except Exception as e:
            message = '%s failed, %s' % (self._get_method_name(), e.args)
            raise Exception(message)

        for parameter, value in para_value_list:
            if parameter == "WebAuthentication":
                m_struDevSecurityCfg.byWebAuthentication = self._sdk_get_int_value(
                    value, reverse_WebAuthentication)
            elif parameter == "SSHServer":
                m_struDevSecurityCfg.bySSHServer = self._sdk_get_int_value(
                    value, reverse_Enable)
            elif parameter == "RtspAuthentication":
                m_struDevSecurityCfg.byRtspAuthentication = self._sdk_get_int_value(
                    value, reverse_RtspAuthentication)
            elif parameter == "TelnetServer":
                m_struDevSecurityCfg.byTelnetServer = self._sdk_get_int_value(
                    value, reverse_Enable)
            elif parameter == "IllegalLoginLock":
                # print('value=',value,reverse_IllegalLoginLock_Enable)
                m_struDevSecurityCfg.byIllegalLoginLock = self._sdk_get_int_value(
                    value, reverse_IllegalLoginLock_Enable)
            elif parameter == "CommuMode":
                m_struDevSecurityCfg.byCommuMode = self._sdk_get_int_value(
                    value, reverse_CommuMode)
            elif parameter == "StreamEncryption":
                m_struDevSecurityCfg.byStreamEncryption = self._sdk_get_int_value(
                    value, reverse_Enable)
            elif parameter == "AntiAttack":
                m_struDevSecurityCfg.byAntiAttack = self._sdk_get_int_value(
                    value, reverse_Enable)
            else:
                raise Exception("Not support parameter: " + parameter)
        try:
            return_code = self._netsdk_set_dev_security_cfg(
                m_struDevSecurityCfg)
        except Exception as e:
            message = '%s failed, %s' % (self._get_method_name(), e.args)
            raise Exception(message)

        return return_code

    # 待测试-已通过
    def netsdk_start_listen(self, local_pc_ip='', local_pc_port=0) -> bool:
        '''
        启用侦听
        参数：
            local_pc_ip:PC本地IP
            local_pc_port: PC本地监听端口号,由用户设置,必须和设备端设置的一致
        返回值：
            操作成功返回True,操作失败抛出异常
        SDK接口信息:
            SDK接口: NET_DVR_SetDVRMessageCallBack_V30, NET_DVR_StartListen_V30
            结构体: 无
            命令码: 无
        作者: chenhuaguo
        '''
        print('---netsdk_start_listen---')
        local_pc_port = int(local_pc_port)
        # delay_time = int(delay_time)
        # 启动监听前，需要调用注册回调函数的接口NET_DVR_SetDVRMessageCallBack_V30才能获取到上传的报警等信息
        # 同时,布防信息列表和计数需要清空
        global all_alarm_info_list, received_alarm_info_count
        del all_alarm_info_list[:]
        received_alarm_info_count = 0
        CHCNetSDK.NET_DVR_SetDVRMessageCallBack_V30(setdvrmsg_callback_func, None)
        self.listen_handle = CHCNetSDK.NET_DVR_StartListen_V30(str(local_pc_ip).encode(), local_pc_port,
                                                               setdvrmsg_callback_func, None)
        print('self.listen_handle=', self.listen_handle)
        if self.listen_handle == -1:
            # self._get_last_error_msg()
            self._get_last_error_msg()
            return False
        print(333)
        return True

    # 待测试-已通过
    def netsdk_stop_listen(self) -> bool:
        '''
        停止侦听
        参数:
        返回值：
            取消侦听成功True/失败False
        SDK接口信息:
            SDK接口: NET_DVR_StopListen_V30
            结构体: 无
            命令码: 无
        作者: chenhuaguo
        '''
        print('netsdk_stop_listen:', self.listen_handle)
        return_code = CHCNetSDK.NET_DVR_StopListen_V30(self.listen_handle)
        print('return_code:', return_code)
        if return_code == -1:
            self._get_last_error_msg()
            # self._get_last_error_msg()
        return return_code

    def _netsdk_get_net_cfg(self):
        '''
        获取网络参数结构体
        返回值: 网络参数结构体
        SDK接口信息:
            SDK接口: NET_DVR_GetDVRConfig
            结构体: NET_DVR_NETCFG_V30
            命令码: NET_DVR_GET_NETCFG_V30
            备注：6.0版本V30的接口用不了，替换成V50
        作者: chenhuaguo
        '''
        m_struNetCfg = HikSdkStruct.NET_DVR_NETCFG_V50()
        command = HikSdkStruct.NET_DVR_GET_NETCFG_V50
        try:
            m_struNetCfg = self._netsdk_config_get(0, command, m_struNetCfg)
        except Exception as e:
            message = '_netsdk_get_net_cfg failed, %s' % (e)
            raise Exception(message)
        return m_struNetCfg

    def _netsdk_set_net_cfg(self, m_strunetcfg):
        '''
        设置网络参数结构体
        参数:
            m_strunetcfg: 网络参数结构体(NET_DVR_NETCFG_V30())
        返回值: 设置成功True，设置失败抛出异常信息提示
        SDK接口信息:
            SDK接口: NET_DVR_SetDVRConfig
            结构体: 无
            命令码: NET_DVR_SET_NETCFG_V30
        作者: chenhuaguo
        '''
        command = HikSdkStruct.NET_DVR_SET_NETCFG_V50
        try:
            return_code = self._netsdk_config_set(0, command, m_strunetcfg)
        except Exception as e:
            message = '_netsdk_set_net_cfg failed, %s' % (e)
            raise Exception(message)
        return return_code

    #  这个几乎没怎么用，可以先不管
    def netsdk_set_net_cfg(self, *string_para_set, **keyword_para_set):
        '''
        设置网络参数
        参数:
            string_para_set和keyword_para_set: 可变参数(0个或多个）传入待设置的参数及其参数值。
            支持设置的参数及值(传入的参数名称必须与之完全一致）如下:
                HttpPortNo: HTTP端口号

        返回值: 设置成功返回True，设置失败抛出异常信息提示
        Python调用示例:
            netsdk_set_net_cfg(HttpPortNo='80')
        SDK接口信息:
            SDK接口: NET_DVR_SetDVRConfig
            结构体: NET_DVR_NETCFG_V30
            命令码: NET_DVR_SET_NETCFG_V30
        作者: chenyiru
        '''
        try:
            m_struNetCfg = self._netsdk_get_net_cfg()

        except Exception as e:
            message = '%s, netsdk_get_net_cfg failed, %s' % (self.ip, e)
            raise Exception(message)

        try:
            para_value_list = self._get_parameter_value_list(string_para_set, keyword_para_set)
        except Exception as e:
            message = '%s, %s failed, %s' % (self.ip, self._get_method_name(), e)
            raise Exception(message)

        for parameter, value in para_value_list:
            if parameter == "HttpPortNo":
                m_struNetCfg.wHttpPortNo = int(value)

        try:
            return_code = self._netsdk_set_net_cfg(m_struNetCfg)
        except Exception as e:
            message = '%s, netsdk_set_net_cfg failed, %s' % (
                self.ip, e)
            raise Exception(message)

        return return_code

    # 待测试-已通过
    def netsdk_set_AlarmHostIp(self, AlarmHostIp, AlarmHostPort):
        '''
        设置告警主机参数
        参数:
                AlarmHostIp: 报警主机IP地址
                AlarmHostPort: 报警主机端口号
        返回值: 设置成功返回True，设置失败抛出异常信息提示
        Python调用示例:
            netsdk_set_AlarmHostIp(AlarmHostIp='10.88.66.6', AlarmHostPort=7200)
        SDK接口信息:
            SDK接口: NET_DVR_SetDVRConfig
            结构体: NET_DVR_NETCFG_V30
            命令码: NET_DVR_SET_NETCFG_V30
        作者: chenyiru
        '''
        try:
            m_struNetCfg = self._netsdk_get_net_cfg()

        except Exception as e:
            message = '%s, netsdk_set_AlarmHostIp failed, %s' % (self.ip, e)
            raise Exception(message)

        m_struNetCfg.struAlarmHostIpAddr.sIpV4 = AlarmHostIp.encode()
        m_struNetCfg.wAlarmHostIpPort = int(AlarmHostPort)

        try:
            return_code = self._netsdk_set_net_cfg(m_struNetCfg)
        except Exception as e:
            message = '%s, netsdk_set_AlarmHostIp failed, %s' % (
                self.ip, e)
            raise Exception(message)

        return return_code

    # 待测试-已通过
    def netsdk_get_AlarmHostInfo(self):
        '''
        获取告警主机参数
        参数:
                AlarmHostIp: 报警主机IP地址
                AlarmHostPort: 报警主机端口号
        返回值:
            设置成功返回ip地址和端口号的字典，如：{'AlarmHostIp':'10.5.6.7', 'AlarmHostPort':7200}
            设置失败抛出异常信息提示
        Python调用示例:
            ret = netsdk_get_AlarmHostInfo()
        SDK接口信息:
            SDK接口: NET_DVR_GetDVRConfig
            结构体: NET_DVR_NETCFG_V30
            命令码: NET_DVR_GET_NETCFG_V30
        作者: chenyiru
        '''
        try:
            m_struNetCfg = self._netsdk_get_net_cfg()
        except Exception as e:
            message = '%s, netsdk_get_AlarmHostInfo failed, %s' % (self.ip, e)
            raise Exception(message)

        AlarmHostIp = m_struNetCfg.struAlarmHostIpAddr.sIpV4.decode()
        AlarmHostPort = int(m_struNetCfg.wAlarmHostIpPort)
        ret_dict = {'AlarmHostIp': AlarmHostIp, 'AlarmHostPort': AlarmHostPort}
        print(ret_dict)

        return ret_dict

    # 待测试-已测试
    def netsdk_get_event_triggers_capabilities(self) -> str:
        '''
        获取事件触发能力集
        参数：
            无
        返回值：
            事件触发XML能力集
        SDK接口信息：
            SDK接口：NET_DVR_GetSTDAbility
            结构体: NET_DVR_STATUS_AND_OUT_BUFFER, NET_DVR_STATUS_AND_OUT_BUFFER
            命令码：NET_DVR_GET_EVENT_TRIGGERS_CAPABILITIES
        作者：huangzhangliang
        '''
        cond_buffer = None
        return self._netsdk_dvr_get_std_ability(HikSdkStruct.NET_DVR_GET_EVENT_TRIGGERS_CAPABILITIES, cond_buffer)

    #  这个几乎没怎么用，可以先不管
    def netsdk_get_region_clip_capabilities(self, channel=1, streamtype=0):
        '''
        获取事件触发能力集
        参数：
            无
        返回值：
            事件触发XML能力集
        SDK接口信息：
            SDK接口：NET_DVR_GetSTDAbility
            结构体: NET_DVR_STATUS_AND_OUT_BUFFER, NET_DVR_STATUS_AND_OUT_BUFFER
            命令码：NET_DVR_GET_REGIONCLIP_CAPABILITIES
        作者：mengrong
        '''
        cond_buffer = HikSdkStruct.LPNET_DVR_REGION_CLIP_COND()
        cond_buffer.size = sizeof(cond_buffer)
        cond_buffer.dwChannel = channel
        cond_buffer.dwStreamType = streamtype
        return self._netsdk_dvr_get_std_ability("3574", cond_buffer=cond_buffer)

    def _netsdk_dvr_get_std_ability(self, ability_type, cond_buffer=None):
        '''
        获取智能设备xml能力集内部关键字
        参数：
            ability_type：需要获取的能力集类型
            cond_buffer：条件参数
        返回值:
        SDK接口信息：
            SDK接口：NET_DVR_GetSTDAbility
            结构体: NET_DVR_STATUS_AND_OUT_BUFFER, NET_DVR_STATUS_AND_OUT_BUFFER
            命令码: 无
        作者：huangzhangliang
        '''
        if "0x" in str(ability_type):
            ability_type = int(ability_type, 16)

        # HCNetSDK.h 33951
        class tagNET_DVR_STD_ABILITY(Structure):
            pass

        tagNET_DVR_STD_ABILITY._fields_ = [
            # HCNetSDK.h 33951
            ('lpCondBuffer', c_void_p),
            ('dwCondSize', HikSdkStruct.DWORD),
            ('lpOutBuffer', c_void_p),
            ('dwOutSize', HikSdkStruct.DWORD),
            ('lpStatusBuffer', c_void_p),
            ('dwStatusSize', HikSdkStruct.DWORD),
            ('dwRetSize', HikSdkStruct.DWORD),
            ('byRes', HikSdkStruct.BYTE * 32),
        ]
        NET_DVR_STD_ABILITY = tagNET_DVR_STD_ABILITY

        XML_ABILITY_OUT_LEN = 3 * 1024 * 1024

        class NET_DVR_STATUS_AND_OUT_BUFFER(Structure):
            _fields_ = [("value", c_char * XML_ABILITY_OUT_LEN)]

        lpOutBuffer = NET_DVR_STATUS_AND_OUT_BUFFER()
        # lpOutBufferContent = NET_DVR_STATUS_AND_OUT_BUFFER()
        lpStatusBuffer = NET_DVR_STATUS_AND_OUT_BUFFER()
        if cond_buffer is None:
            condbuffer_Length = 0
            condbuffer = None
        elif ability_type == "3574":
            condbuffer_Length = sizeof(cond_buffer)
            condbuffer = cast(byref(cond_buffer), HikSdkStruct.LPCVOID)
        else:
            cond_buffer = int(cond_buffer)
            cond_buffer = c_int32(cond_buffer)
            condbuffer_Length = sizeof(cond_buffer)
            condbuffer = cast(byref(cond_buffer), HikSdkStruct.LPCVOID)

        stru_AbilityParam = NET_DVR_STD_ABILITY()
        stru_AbilityParam.lpCondBuffer = condbuffer
        stru_AbilityParam.dwCondSize = condbuffer_Length
        stru_AbilityParam.lpOutBuffer = cast(byref(lpOutBuffer), HikSdkStruct.LPCVOID)
        # OutSize = stru_AbilityParam.dwOutSize
        stru_AbilityParam.dwOutSize = XML_ABILITY_OUT_LEN
        stru_AbilityParam.lpStatusBuffer = cast(byref(lpStatusBuffer), HikSdkStruct.LPCVOID)
        stru_AbilityParam.dwStatusSize = XML_ABILITY_OUT_LEN
        ret = CHCNetSDK.NET_DVR_GetSTDAbility(self.gUserId, ability_type, byref(stru_AbilityParam))
        if ret:
            # cdll.msvcrt.memcpy(byref(lpOutBufferContent), stru_AbilityParam.lpOutBuffer, XML_ABILITY_OUT_LEN)
            # text = lpOutBufferContent.value
            text = string_at(stru_AbilityParam.lpOutBuffer, stru_AbilityParam.dwRetSize).decode()
            return text
        else:
            text = string_at(stru_AbilityParam.lpStatusBuffer, stru_AbilityParam.dwRetSize).decode()
            print(self._get_last_error_msg())
            return text

    #  这个几乎没怎么用，可以先不管
    def netsdk_device_start_manual_record(self, channel=1):
        '''
        远程开启设备手动录像（录在设备端）
        参数:
            channel: 通道号，缺省默认为1，即通道1，除可以输入整数外，还可以输入特定字符：
                     'Analog': 表示所有模拟通道(0x00ff)
                     'Digital': 表示所有数字通道(0xff00)
                     'All': 表示所有模拟和数字通道(0xffff)
        返回值:
        SDK接口信息:
            SDK接口: NET_DVR_StartDVRRecord
            结构体: 无
            命令码: 无
        作者: chenhuaguo
        '''
        print('----------------netsdk_device_start_manual_record-----------')
        # 参数合法性判断
        if channel in manual_record_channel_map:
            channel = manual_record_channel_map[channel]
        else:
            channel = int(channel)

        # 开启手动录像
        ret = CHCNetSDK.NET_DVR_StartDVRRecord(self.gUserId, channel, 0)
        if not ret:
            message = '%s start manual record failed, %s' % (self.ip, self._get_last_error_msg())
            raise Exception(message)
        else:
            if channel == 0x00ff:
                chan_str = 'all analog channels'
            elif channel == 0xff00:
                chan_str = 'all digital channels'
            elif channel == 0xffff:
                chan_str = 'all channels'
            else:
                chan_str = 'channel %d' % channel
            print('%s %s start manual record successful.' % (self.ip, chan_str))

    #  这个几乎没怎么用，可以先不管
    def netsdk_device_stop_manual_record(self, channel=1):
        '''
        远程停止设备手动录像（录在设备端）
        参数:
            channel: 通道号，缺省默认为1，即通道1，除可以输入整数外，还可以输入特定字符：
                     'Analog': 表示所有模拟通道(0x00ff)
                     'Digital': 表示所有数字通道(0xff00)
                     'All': 表示所有模拟和数字通道(0xffff)
        返回值:
        SDK接口信息:
            SDK接口: NET_DVR_StopDVRRecord
            结构体: 无
            命令码: 无
        作者: chenhuaguo
        '''
        # 参数合法性判断
        if channel in manual_record_channel_map:
            channel = manual_record_channel_map[channel]
        else:
            channel = int(channel)
        # 开启手动录像
        ret = CHCNetSDK.NET_DVR_StopDVRRecord(self.gUserId, channel)
        if not ret:
            message = '%s stop manual record failed, %s' % (self.ip, self._get_last_error_msg())
            raise Exception(message)
        else:
            if channel == 0x00ff:
                chan_str = 'all analog channels'
            elif channel == 0xff00:
                chan_str = 'all digital channels'
            elif channel == 0xffff:
                chan_str = 'all channels'
            else:
                chan_str = 'channel %d' % channel
            print('%s %s stop manual record successful.' % (self.ip, chan_str))

    # 待测试-已通过
    def netsdk_get_device_softhardware_ability(self) -> None:
        '''
        获取设备软硬件能力XML描述
        需要把能力描述存储为xml文件的话，可以使用关键字"create file"来实现，
        例子:
             1. 获取设备软硬件能力XML描述,存储为xml文件
             | ${xml_stream}= | netsdk_get_device_softhardware_ability |
             | create file | ${xml_path} | ${xml_stream} |
        参数: 无
        返回值:XML格式的文本
        SDK接口信息:
            SDK接口: NET_DVR_GetDeviceAbility
            结构体: NET_DVR_SNAP_ABILITYINPUT, NET_DVR_ABILITYOUTPUT
            命令码: 无
        作者: chenhuaguo
        '''
        return self._netsdk_get_device_ability_by_type(0x001)

    def _netsdk_get_device_ability_by_type(self, ability_type, input_buffer=b''):
        InPutLength = 2048

        OutPutLength = 20480
        return_code = False  # NET_DVR_GetDeviceAbility接口返回值

        # Inbuf
        class NET_DVR_SNAP_ABILITYINPUT(Structure):
            _fields_ = []

        class NET_DVR_ABILITYINPUT(Structure):
            _fields_ = [("cInput", c_char * InPutLength)]

        if ability_type == 0x300:
            ability_input = NET_DVR_SNAP_ABILITYINPUT()
        else:
            ability_input = NET_DVR_ABILITYINPUT()
            ability_input.cInput = input_buffer

        # 如果input_buffer输入为None，length取值为0
        if input_buffer == b'':
            InPut_Length = 0
            inputbuffer = None
        else:
            inputbuffer = byref(ability_input)
            InPut_Length = len(input_buffer)

        # Outbuf
        class NET_DVR_ABILITYOUTPUT(Structure):
            _fields_ = [("cOutput", c_char * OutPutLength)]

        if ability_type == 0x402:  # 0x402的output是结构体
            ability_output = HikSdkStruct.NET_DVR_COMPRESSIONCFG_ABILITY()
            OutPutLength = sizeof(ability_output)
        elif ability_type == 0x200:  # 0x200的output是结构体
            ability_output = HikSdkStruct.NET_DVR_MATRIX_ABILITY()
            OutPutLength = sizeof(ability_output)
        elif ability_type == 0x260:  # 0x260的output是结构体
            ability_output = HikSdkStruct.NET_DVR_MATRIX_ABILITY_V41()
            OutPutLength = sizeof(ability_output)
        elif ability_type == 0x300:  # 0x300的output是结构体
            ability_output = HikSdkStruct.NET_DVR_SNAP_ABILITY()
            OutPutLength = sizeof(ability_output)
        else:
            ability_output = NET_DVR_ABILITYOUTPUT()

        while not return_code:
            # tips by shaoan
            # 直接固定dwInLength参数为InPutLength是不安全的，可能导致某些设备读取Inbuf数据出错
            return_code = CHCNetSDK.NET_DVR_GetDeviceAbility(self.gUserId, ability_type, inputbuffer, InPut_Length,
                                                             byref(ability_output), OutPutLength)

            if return_code:
                # if ability_type == 0x402:
                #     ability_output.cOutput = self._netsdk_stru_compressioncfgability_to_xml(ability_output)
                # elif ability_type == 0x260:
                #     ability_output.cOutput = ability_output
                # elif ability_type == 0x200:
                #     ability_output.cOutput = self._netsdk_stru_matrix_to_xml(ability_output)
                # elif ability_type == 0x300:
                #     ability_output.cOutput = self._netsdk_stru_snapability_to_xml(ability_output)
                # elif ability_type == 0x011:
                #     (ability_output.cOutput).decode('gbk')
                return ability_output.cOutput.decode()
            else:
                error_code = CHCNetSDK.NET_DVR_GetLastError()
                if error_code == 43:
                    OutPutLength = OutPutLength * 2
                elif error_code != 43 or error_code != 0:
                    # 其他error_code抛异常
                    errormsg = u"*WARN* %s Get ability failed, code=%s, %s" % (
                    self.ip, hex(eval(str(ability_type))), self._get_last_error_msg())
                    raise Exception(errormsg)

    def _td_netsdk_start_send_data_thread(self, DecChanNum=1, file_path="", send_block_size=100, cycle_flag=False):
        '''
        向被动解码通道发送数据。注意:该函数不要直接调用，而应使用线程调用
        参数:
            dec_chan_num: 解码通道号。
            file_path: 被动解码文件路径
            send_block_size: 每次发送的数据限值，单位为KB（缺省默认100）
            cycle_flag: 文件发送完成是否从头循环，对于文件流应置为True，对于实时流应置为False（缺省默认False）
        返回值: 正常返回TRUE，否则抛出异常
        SDK接口信息:
            SDK接口: NET_DVR_MatrixSendData
            结构体: 无
            命令码: 无
        作者: chenyiru
        '''
        self.td_passive_decode_send_stop = False
        dec_chan_num = int(DecChanNum)
        passive_dec_stop_send_data_flag[int(dec_chan_num)] = False
        blocksize = int(send_block_size) * 1024
        passive_dec_send_data_status[int(dec_chan_num)] = 'not_start'
        try:
            f = open(file_path, 'rb')
            # class lpBuf(Structure):
            #     _fields_ = [("value", c_char * blocksize)]
            # lp_stream = lpBuf()

            while True:
                print(f'blocksize={blocksize}')
                buff = f.read(blocksize)
                if buff:
                    # # print(buff)
                    # # 方式1
                    char_buff = create_string_buffer(buff, len(buff))
                    # print(char_buff.value)
                    buff_size = sizeof(char_buff)
                    # buff_size = sizeof(char_buff)
                    print(len(buff), buff_size, len(char_buff.value))
                    ret = CHCNetSDK.NET_DVR_MatrixSendData(passive_dec_handle[int(dec_chan_num)], char_buff,
                                                           sizeof(char_buff))

                    # 方式2
                    # memcopy(byref(lp_stream), buff, len(buff))
                    # print(lp_stream.value)
                    # ret = CHCNetSDK.NET_DVR_MatrixSendData(passive_dec_handle[int(dec_chan_num)], byref(lp_stream), sizeof(lp_stream))

                    # 方式3
                    # char_buff = c_char_p(buff)
                    # print(char_buff.value)
                    # buff_size = len(char_buff.value)
                    # print(len(buff),buff_size)
                    # # 发送失败通常是设备缓冲区不够造成的，需要重新再发送，因此不抛异常
                    # ret = CHCNetSDK.NET_DVR_MatrixSendData(passive_dec_handle[int(dec_chan_num)], char_buff, buff_size)
                    # print(len(buff))
                    # print(type(buff))
                    # m=cast(buff, c_void_p)
                    # CHCNetSDK.NET_DVR_MatrixSendData.argtypes = [ctypes.c_int, ctypes.c_void_p, ctypes.c_int]
                    # CHCNetSDK.NET_DVR_MatrixSendData.restype = ctypes.c_int32
                    # ret = CHCNetSDK.NET_DVR_MatrixSendData(passive_dec_handle[int(dec_chan_num)], buff, len(buff))
                    print(ret)
                    if not ret:
                        f.seek(-len(buff), 1)
                        print('发送失败:', self._get_last_error_msg())
                        passive_dec_send_data_status[int(dec_chan_num)] = 'fail'
                    else:
                        print('发送数据成功')
                        passive_dec_send_data_status[int(dec_chan_num)] = 'going'
                else:
                    print('文件发送完成')
                    if cycle_flag:
                        print('从头开始循环发送')
                        f.seek(0)
                    else:
                        print('结束发送')
                        passive_dec_stop_send_data_flag[int(dec_chan_num)] = True
                time.sleep(0.1)
                if passive_dec_stop_send_data_flag[int(dec_chan_num)]:
                    passive_dec_send_data_status[int(dec_chan_num)] = 'finished'
                    f.close()
                    break
            self.td_passive_decode_send_stop = True
        except Exception as e:
            message = '%s failed, %s' % (self._get_method_name(), e)
            raise Exception(message)

    # 这个未用到，可以先不管
    def netsdk_td_get_send_data_status(self, WallNo=1, WinNo=1, SubWinNo=0):
        dec_chan_num = int(WinNo) + ((SubWinNo & 0xff) << 16) + (WallNo << 24)
        try:
            return passive_dec_send_data_status[int(dec_chan_num)]
        except Exception as e:
            print('Exception %s' % str(e))
            return 'not_start'

    # 这个未用到，可以先不管
    # def netsdk_td_passive_decode_control(self, WallNo=1, WinNo=1, SubWinNo=0, PlayCmd="NORMAL"):
    #     '''
    #     被动解码播放控制
    #     参数:
    #         DecChanNum: 解码通道号 （缺省默认1）
    #         PlayCmd: 解码器播放控制状态命令
    #             PAUSE: 被动解码暂停（仅对文件流有效）
    #             RESUME: 恢复被动解码（仅对文件流有效）
    #             FAST: 快速被动解码（仅对文件流有效）
    #             SLOW: 慢速被动解码（仅对文件流有效）
    #             NORMAL: 正常被动解码（仅对文件流有效）
    #             ONE_BY_ONE: 被动解码单帧播放（保留）
    #             AUDIO_ON: 音频开启
    #             AUDIO_OFF: 音频关闭
    #             RESET_BUFFER: 清空缓冲区
    #     返回值:
    #         操作成功返回True，操作失败抛出异常
    #     Python调用示例:
    #         netsdk_td_passive_decode_control(DecChanNum=1, PlayCmd="NORMAL")
    #     SDK接口信息:
    #         SDK接口: NET_DVR_MatrixPassiveDecodeControl
    #         结构体: NET_DVR_PASSIVEDECODE_CONTROL
    #         命令码: 无
    #     作者: chenyiru
    #     '''
    #     dec_chan_num = int(WinNo) + ((SubWinNo & 0xff) << 16) + (WallNo << 24)
    #     decode_control_cfg = NET_DVR_PASSIVEDECODE_CONTROL()
    #     decode_control_cfg.dwSize = sizeof(NET_DVR_PASSIVEDECODE_CONTROL)
    #     if PlayCmd in reverse_dec_control_command:
    #         decode_control_cfg.dwPlayCmd = reverse_dec_control_command[PlayCmd]
    #     else:
    #         decode_control_cfg.dwPlayCmd = int(PlayCmd)
    #     return_code = CHCNetSDK.NET_DVR_MatrixPassiveDecodeControl(
    #         self.gUserId, dec_chan_num, byref(decode_control_cfg))
    #
    #     if not return_code:
    #         raise Exception("netsdk_td_passive_decode_control fail : %s" % self._get_last_error_msg())
    #     return return_code

    # 这个未用到，可以先不管
    def netsdk_td_start_passive_decode(self, WallNo=1, WinNo=1, SubWinNo=0, TransProtol="TCP", PassivePort=9000,
                                       McastIP="237.0.0.1", StreamType="File"):
        '''
            多路解码器启动被动解码
            参数:
                DecChanNum: 码通道（缺省默认1）
                TransProtol: 协议类型，可选范围为:
                        "TCP",（缺省默认）
                        "UDP",
                        "Multicast",
                PassivePort: TCP或UDP端口,当为UDP时,不同的解码通道UDP端口号需设置为不同的值（缺省默认8000）
                McastIP: TCP或UDP时无效,MCAST时为多播地址(暂时不支持多播，保留。缺省默认"237.0.0.1")
                StreamType: 数据类型
                        RealTime: 实时流
                        File: 文件流
            返回值:
                操作成功返回成功，操作失败抛出异常
            Python调用示例:
                netsdk_td_start_passive_decode(DecChanNum=1, TransProtol="TCP", PassivePort=8000, StreamType="File")
            SDK接口信息:
                SDK接口: NET_DVR_MatrixStartPassiveDecode
                结构体: NET_DVR_MATRIX_PASSIVEMODE
                命令码: 无
            作者: chenyiru
        '''
        dec_chan_num = int(WinNo) + ((SubWinNo & 0xff) << 16) + (WallNo << 24)
        startpassive_decode_cfg = HikSdkStruct.NET_DVR_MATRIX_PASSIVEMODE()
        if TransProtol in reverse_transmit_type:
            startpassive_decode_cfg.wTransProtol = reverse_transmit_type[TransProtol]
        else:
            startpassive_decode_cfg.wTransProtol = int(TransProtol)
        startpassive_decode_cfg.wPassivePort = int(PassivePort)
        startpassive_decode_cfg.struMcastIP.sIpV4 = McastIP[0:16].encode()
        if StreamType in reverse_dec_stream_type:
            startpassive_decode_cfg.byStreamType = reverse_dec_stream_type[StreamType]
        else:
            startpassive_decode_cfg.byStreamType = int(stream_type)
        return_code = CHCNetSDK.NET_DVR_MatrixStartPassiveDecode(
            self.gUserId, dec_chan_num, byref(startpassive_decode_cfg))
        if return_code < 0:
            raise Exception("netsdk_td_start_passive_decode fail : %s" % self._get_last_error_msg())
        else:
            print('NET_DVR_MatrixStartPassiveDecode success')

        passive_dec_handle[dec_chan_num] = return_code
        return True

    # 这个未用到，可以先不管
    def netsdk_td_start_send_file(self, WallNo=1, WinNo=1, SubWinNo=0, File_Path="", Send_Block_Size=100,
                                  cycle_flag=False):
        '''
            向被动解码通道发送文件数据
            参数:
                DecChanNum: 解码通道号
                File_Path: 被动解码文件路径
                Send_Block_Size: 每次发送的数据限值，单位为KB（缺省默认100）
                cycle_flag: 文件发送完成是否从头循环，对于文件流应置为True，对于实时流应置为False（缺省默认False）
            返回值: 待发送数据进程成功后正常返回TRUE，否则抛出异常
            Python调用示例:
                netsdk_td_start_send_file(DecChanNum=1, Send_Block_Size=100 , DecChanNum=1, File_Path=u'E:\\2017-1ns\\环境模式倒地2.mp4')
            SDK接口信息:
                SDK接口: NET_DVR_MatrixSendData
                结构体: 无
                命令码: 无
            作者: chenyiru
        '''
        dec_chan_num = int(WinNo) + ((SubWinNo & 0xff) << 16) + (WallNo << 24)
        print(passive_dec_handle.get(dec_chan_num))
        if passive_dec_handle.get(dec_chan_num) is not None:
            if not os.path.isfile(File_Path):
                raise Exception("[" + File_Path + "] is not a valid file path!")
            if not os.path.exists(File_Path):
                raise Exception("[" + File_Path + "] is not existed!")
            if not os.path.getsize(File_Path):
                raise Exception("The file size of [" + File_Path + "] is 0!")
            # 避免该通道前一次发送数据没有关闭而造成问题
            self.netsdk_td_stop_send_file(dec_chan_num)
            try:
                # self._td_netsdk_start_send_data_thread(dec_chan_num, File_Path, Send_Block_Size, cycle_flag)
                t = threading.Thread(
                    target=self._td_netsdk_start_send_data_thread,
                    args=(dec_chan_num, File_Path, Send_Block_Size, cycle_flag))
                t.start()
            except Exception as e:
                message = 'netsdk_td_start_send_file failed, %s' % (e)
                raise Exception(message)

    # 这个未用到，可以先不管
    def netsdk_td_stop_passive_decode(self, WallNo=1, WinNo=1, SubWinNo=0):
        '''
            停止被动解码
            参数:
                DecChanNum: 解码通道号(默认1)
            返回值:
                操作成功返回True，操作失败抛出异常
            Python调用示例:
                netsdk_td_stop_passive_decode(DecChanNum=1)
            SDK接口信息:
                SDK接口: NET_DVR_MatrixStopPassiveDecode
                结构体: 无
                命令码: 无
            作者: chenyiru
        '''
        dec_chan_num = int(WinNo) + ((SubWinNo & 0xff) << 16) + (WallNo << 24)
        passive_dec_handle[dec_chan_num] = self.netsdk_td_start_passive_decode(dec_chan_num)
        if passive_dec_handle.get(dec_chan_num):
            # 避免用户忘记关闭发送文件而造成问题
            self.netsdk_td_stop_send_file(dec_chan_num)
            return_code = CHCNetSDK.NET_DVR_MatrixStopPassiveDecode(passive_dec_handle[dec_chan_num])
            if return_code < 0:
                self._raise_error_msg_if_negative_one(return_code)
            return return_code
        else:
            raise Exception("netsdk_td_start_passive_decode keyword must be called first!")

    # 这个未用到，可以先不管
    def netsdk_td_stop_send_file(self, WallNo=1, WinNo=1, SubWinNo=0):
        '''
            停止向被动解码通道发送文件数据
            参数:
                DecChanNum: 解码通道号(默认1)
            返回值: 无
            Python调用示例:
                netsdk_td_stop_send_file(DecChanNum=1)
            SDK接口信息:
                SDK接口: 无
                结构体: 无
                命令码: 无
            作者: chenyiru
        '''
        dec_chan_num = int(WinNo) + ((SubWinNo & 0xff) << 16) + (WallNo << 24)
        passive_dec_stop_send_data_flag[dec_chan_num] = True
        time.sleep(0.2)

    # 这个未用到，可以先不管
    def netsdk_serial_directly_send_data(self, serial_type='rs485', port_no=1, send_data='', send_hex=False):
        '''
        直接向串口发送数据（使用NET_DVR_SendToSerialPort）
        参数:
            serial_type: 串口类型，输入字符串，目前支持: 'rs232', 'rs485'(默认值)
            port_no: 串口号，从1开始
            send_data: 需要发送到串口的数据，输入字符串，选择以十六进制发送时，要求每两个字符间有一个空格，例如: 'B5 00 09'
            send_hex: 是否以十六进制的方式发送， True: 以十六进制发送字符串，False: 以普通字符串形式发送（缺省默认）
        返回值:
        SDK接口信息:
            SDK接口: NET_DVR_SendToSerialPort
            结构体: 无
            命令码: 无
        作者: chenhuaguo
        '''

        enable_dict = {
            False: 0,
            True: 1
        }

        send_hex = enable_dict[send_hex]
        if not send_hex:
            send_buff = c_char_p(str(send_data).encode())
            data_size = len(send_buff.value)
        else:
            hex_code_list = [eval('0x' + code_str) for code_str in send_data.split()]
            data_size = len(hex_code_list)
            code_buff = c_ubyte * data_size
            send_buff = code_buff()
            for idx, code in enumerate(hex_code_list):
                send_buff[idx] = code & 0xff
        if data_size > 1016:  # 缓冲区大小最大为1016
            buff_size = 1016
        else:
            buff_size = data_size
        ret = CHCNetSDK.NET_DVR_SendToSerialPort(
            self.gUserId, reverse_serial_type_map[serial_type.lower()],
            int(port_no), send_buff, buff_size)

        if not ret:
            message = '%s serial port %s directly send data failed, %s' % (
                serial_type.upper(), port_no,
                self._get_last_error_msg())
            raise Exception(message)

    # 待测试-已通过
    def netsdk_get_device_updateflag_ability(self) -> str:
        '''
        获取设备升级参数能力XML描述
        参数: 无
        返回值:XML格式的文本
        SDK接口信息:
            SDK接口: NET_DVR_GetDeviceAbility
            结构体: NET_DVR_SNAP_ABILITYINPUT, NET_DVR_ABILITYOUTPUT
            命令码: 无
        作者: chenhuaguo
        '''
        return self._netsdk_get_device_ability_by_type(0x006)


    # 这个几乎没怎么用，可以先不管
    def netsdk_get_upgrade_files_by_dirpath(self, dir_path, upgrade_type):
        '''
        找到指定文件夹下所有符合设备升级的升级包(若为压缩包则解压后判断是否匹配)，返回dav升级包的绝对路径列表
        参数：
            dir_path：文件夹路径，如：'D:\\testdev'
            upgrade_type:升级类型:
                Normal: 普通升级
                UBoot: UBoot升级
        返回值：
            返回匹配的升级文件路径列表
        SDK接口信息:
            SDK接口: NET_DVR_GetDeviceAbility
            结构体: NET_DVR_FUZZY_UPGRADE
            命令码: NET_DVR_GET_FUZZY_UPGRADE
        作者: chenyiru
        '''

        dir_path = dir_path.encode(sys_encode)
        command = HikSdkStruct.NET_DVR_GET_FUZZY_UPGRADE
        struct = HikSdkStruct.NET_DVR_FUZZY_UPGRADE()
        struct = self._netsdk_config_get(1, command, struct)
        updateflag_ability = self.netsdk_get_device_updateflag_ability()

        # Language = self.netsdk_get_single_node_text(
        #     updateflag_ability, "Language")
        root = etree.XML(updateflag_ability)
        Language_nodes = root.xpath('//*[local-name()="Language"]')
        if Language_nodes.__len__() == 0:
            raise Exception(u'Device:%s, No node named:Language')
        Language = Language_nodes[0].text
        upgrade_file_list = []
        # 新版本设备分离了语言，获取到只有15位
        if len(struct.sUpgradeInfo) == 15:
            upgrade_file_list = self._find_target_file(dir_path, "%s%s" % (
                struct.sUpgradeInfo.decode(), Language), upgrade_type)
        elif len(struct.sUpgradeInfo) == 18:
            upgrade_file_list = self._find_target_file(dir_path, struct.sUpgradeInfo.decode(), upgrade_type)
        else:
            raise Exception(
                "NET_DVR_FUZZY_UPGRADE get UpgradeInfo=%s, we need a 15 or 18 length code！" % struct.sUpgradeInfo)
        return upgrade_file_list

    def _extract_upgrate_zip_file(self, softUpgradeFile_path, upgrade_dav_dir_path):
        """
        解压升级压缩包
        参数:
            softUpgradeFile_path: 压缩文件路径
            upgrade_dav_dir_path: 要解压到的目录路径
        返回值:
            dav文件路径
        作者：chenyiru
        """
        upgrade_dav_path = ''
        msg = ''
        extract_status = False
        if not os.path.exists(upgrade_dav_dir_path):
            os.makedirs(upgrade_dav_dir_path)

        for i in range(3):  # 解压可能会失败，若失败则重试，最多尝试3次
            try:

                zipf = zipfile.ZipFile(softUpgradeFile_path)
                # 获取压缩包中dav文件名称
                name_list = zipf.namelist()
                dav_name = ''
                for name in name_list:
                    if '.dav' in name:
                        dav_name = name
                        break
                if dav_name == '':
                    msg = "warning: zip升级包中无.dav文件，请确认正确升级包后再测试！"
                    print(msg)
                    return upgrade_dav_path
                else:  # 获取解压后的文件路径
                    upgrade_dav_path = os.path.join(upgrade_dav_dir_path, dav_name)

                # 解压
                print(('softUpgradeFile_path=', softUpgradeFile_path))
                print(('upgrade_dav_dir_path=', upgrade_dav_dir_path))
                zipf.extractall(upgrade_dav_dir_path)
                extract_status = True
                break
            except Exception as e:
                print(traceback.format_exc())
                msg = "warning: zip升级包解压失败(%s)，可能压缩包被损坏，请确认后再测试！" % str(e)
                print(msg)
        if not extract_status:  # 解压出现异常
            print(msg)
            return upgrade_dav_path
        else:
            if not os.path.exists(upgrade_dav_path):
                msg = 'warning: zip升级包解压后，未找到.dav文件！'
                print(msg)

            else:
                print('解压成功')

        return upgrade_dav_path

    def _find_target_file(self, dir_path, file_flag, upgrade_type):
        '''
        查找文件目录下符合设备升级的升级包，返回符合条件的升级包列表
        参数：
            dir_path：文件夹路径，如：'D:\\testdev'
            file_flag：设备标识（由设备获取）
        返回值:
            dir_path:符合升级条件的第一个升级包
        SDK接口信息:
            SDK接口: 无
            结构体: 无
            命令码: 无
        作者: chenhuaguo
        '''
        normal_upgrate_list = []
        uboot_upgrate_list = []
        if upgrade_type != "UBoot" and upgrade_type != "Normal":
            raise Exception(
                "upgrade_type input error, expect Normal/UBoot , get %s ." % upgrade_type)
        for root, dirs, files in os.walk(dir_path):
            for name in files:
                print(name)
                file_path = os.path.join(root, name).decode()  # 文件的绝对路径
                file_size = os.path.getsize(os.path.join(root, name))  # 文件的大小
                # 若为压缩包则先解压
                name_suffix = os.path.splitext(file_path)[-1]
                if '.zip' == name_suffix:  # 若为压缩包，则先解压
                    # dir_path,file_name = os.path.split(file_path)
                    dav_dir_path = file_path.replace(name_suffix, '')
                    # 获取压缩包中dav文件名称
                    file_path_tmp = self._extract_upgrate_zip_file(file_path, dav_dir_path)
                    if file_path_tmp != '':
                        file_path = file_path_tmp

                if upgrade_type == "UBoot" and file_size <= (1024 * 1024):
                    file_path = self._convert_data(file_path, file_flag)
                    if file_path and file_path not in normal_upgrate_list:
                        uboot_upgrate_list.append(file_path)
                elif upgrade_type == "Normal" and file_size > (1024 * 1024):
                    file_path = self._convert_data(file_path, file_flag)
                    if file_path and file_path not in normal_upgrate_list:
                        normal_upgrate_list.append(file_path)
        print(normal_upgrate_list)
        # 一个包都没有找到，抛出异常
        if len(normal_upgrate_list) == 0:
            raise Exception("Can not find any upgrate file match your device %s in package %s!" % (
                self.ip, str(dir_path)))
        self.file_path_list = normal_upgrate_list
        return normal_upgrate_list

    def _convert_data(self, file_path, file_flag):
        '''
        头文件解密算法
        备注：
        算法解释，读取64位文件头，依次与幻数列表进行异或运算，第一轮从0~15，第二轮从1~15，第三轮2~15，依次类推，最终取44~62位设备标识符
        参数：
        返回值：
        SDK接口信息:
            SDK接口: 无
            结构体: 无
            命令码: 无
        作者: chenhuaguo
        '''
        UPDATE_FILE_FLAG_SIZE = 18  # 18位标识符
        UPDATE_FILE_HEAD_SIZE = 64  # 头文件长度为64位
        magic_list = [0xba, 0xcd, 0xbc, 0xfe, 0xd6, 0xca, 0xdd,
                      0xd3, 0xba, 0xb9, 0xa3, 0xab, 0xbf, 0xcb, 0xb5, 0xbe]
        with open(file_path, 'rb') as update_file:
            update_file.seek(0)
            update_flag = update_file.read(UPDATE_FILE_HEAD_SIZE)
        j = 0
        i = 0
        index = []
        while i < len(update_flag):
            k = 0
            while k < len(magic_list):
                k = k + 1
                index.append(chr(int(update_flag[i]) ^ magic_list[j]))
                i = i + 1
                j = (j + 1) % len(magic_list)
            j = (j + 1) % len(magic_list)
        print(str(''.join(index[44:44 + UPDATE_FILE_FLAG_SIZE])))
        if type(file_flag) == type(b''):
            file_flag = file_flag.decode()
        # print([''.join(index[44:44 + UPDATE_FILE_FLAG_SIZE]), file_flag])
        if ''.join(index[44:44 + UPDATE_FILE_FLAG_SIZE]) == file_flag:
            print(("FILE_NAME =", file_path))
            print(("FILE_FLAG =", ''.join(index[44:44 + UPDATE_FILE_FLAG_SIZE])))
            print(("SDK_FLAG =", file_flag))
            print('\n')
            print(f'{file_path} 为匹配的升级文件')
            return file_path
        else:
            print(f'{file_path} 非匹配的升级文件')

    # 这个几乎没怎么用，可以先不管
    def netsdk_remote_upgrade(self, file_path, reboot_dev=True, network_env='LAN', upgrade_type="Normal",
                              **login_paras):
        '''
        远程升级（默认自动重启）
        参数:
            file_path: 支持文件和文件夹输入，若输入的为升级文件的绝对路径字符串则按照该路径升级；若输入的为文件夹路径则找到该目录以及其子目录下的第一个符合当前设备的升级包进行升级
                    eg1.按照文件夹升级
                     netsdk_remote_upgrade('D:\\testdev')
                    eg2.按照文件升级
                     netsdk_remote_upgrade('D:\\testdev\\c\\digicap.dav')
            reboot_dev: 是否重启设备，
                True: 重启（缺省默认），
                False: 不重启
            network_env: 网络环境级别，
                'LAN': 局域网(缺省默认)，
                'WAN': 广域网
            upgrade_type:升级类型
                Normal: 普通升级
                UBoot: UBoot升级(只针对按照文件夹升级区分，按照文件升级此参数无效)
            login_paras: 以关键字参数(0个或多个）传入重启后登录设备的参数及其参数值，传入格式如下:
                        参数1=值1,参数2=值2, 参数3=值3, ...
                        例如: netsdk_remote_upgrade('e:/digicap.dav', port=8000, username='admin')
                        支持输入的参数如下(未输入的表示使用重启前的原值):
                            ip: 重启后登录设备所用的IP地址
                            port: 重启后登录设备所用的端口号
                            username: 重启后登录设备所用的用户名
                            password: 重启后登录设备所用的密码
        备注:
            这里重启成功与否，是采用sdk登录上设备为准的
        返回值:
        SDK接口信息:
            SDK接口:
                NET_DVR_SetNetworkEnvironment
                NET_DVR_Upgrade
                NET_DVR_GetUpgradeState
                NET_DVR_CloseUpgradeHandle
            结构体: 无
            命令码: 无
        作者: chenhuaguo
        '''
        # 远程升级状态映射表
        upgrade_err_status_map = {
            3: 'Upgrade failed',
            4: 'Network disconnected, status unknown',
            5: 'Upgrade file language mismatch',
            6: 'Write flash failed',
            7: 'Upgrade file type mismatch',
            8: 'Upgrade file version mismatch',
        }
        # 远程升级阶段信息映射表
        upgrade_step_map = {
            HikSdkStruct.STEP_READY: 'Ready to upgrade',
            HikSdkStruct.STEP_RECV_DATA: 'Receiving upgrade package data...',
            HikSdkStruct.STEP_UPGRADE: 'Upgrading system...',
            HikSdkStruct.STEP_BACKUP: 'Backuping system...',
            HikSdkStruct.STEP_SEARCH: 'Searching upgrade file...'
        }
        # # 参数处理及合法性判断
        # if not isinstance(file_path, basestring):
        #     message = '%s, %s input parameter illegal: Wrong file_path!' % (
        #         self.ip, self._get_method_name())
        #     raise Exception(message)
        if os.path.isdir(file_path):

            # 按照文件夹升级时，获取文件夹中匹配的升级包信息
            upgrade_files = self.netsdk_get_upgrade_files_by_dirpath(file_path, upgrade_type)
            print('Ready to update : %s ' % upgrade_files[0])
            file_path = upgrade_files[0]
        elif os.path.isfile(file_path):
            # 按照文件升级
            file_path = file_path.encode(sys_encode)
        else:
            raise Exception(
                u'netsdk_remote_upgrade input parameter illegal: Wrong file_path!')
        # 是否重启
        if reboot_dev in bool_map:
            reboot_dev = bool_map[reboot_dev]
        elif isinstance(reboot_dev, bool):
            print("reboot_dev is valid, do nothing.")
        else:
            message = '%s, %s input parameter illegal: Wrong reboot_dev!' % (
                self.ip, self._get_method_name())
            raise Exception(message)
        if network_env == 'LAN':
            env_level = HikSdkStruct.LOCAL_AREA_NETWORK
        elif network_env == 'WAN':
            env_level = HikSdkStruct.WIDE_AREA_NETWORK
        else:
            message = '%s, %s input parameter illegal: Wrong network_env!' % (
                self.ip, self._get_method_name())
            raise Exception(message)

        # 设置远程升级时的网络环境
        ret = CHCNetSDK.NET_DVR_SetNetworkEnvironment(env_level)
        if not ret:
            message = '%s set network environment to %s failed, %s' \
                      % (self.ip, network_env, self._get_last_error_msg())
            print('*WARN* %s' % message)
        if type(file_path) == type(''):
            file_path = file_path.encode()
        print(file_path)
        # 获取升级句柄
        upgrade_handle = CHCNetSDK.NET_DVR_Upgrade(
            self.gUserId, file_path)
        if upgrade_handle == -1:
            message = '%s start upgrade failed, %s' % (
                self.ip, self._get_last_error_msg())
            raise Exception(message)
        # 升级过程
        progress = 0
        err_msg = ''
        while progress < 100:
            status = CHCNetSDK.NET_DVR_GetUpgradeState(upgrade_handle)
            progress = CHCNetSDK.NET_DVR_GetUpgradeProgress(
                upgrade_handle)
            step_progress = c_long(-1)  # 升级阶段子进度
            step = CHCNetSDK.NET_DVR_GetUpgradeStep(
                upgrade_handle, byref(step_progress))
            if status == -1:
                print('*WARN* %s get upgrade status failed, %s'
                      % (self.ip, self._get_last_error_msg()))
            elif status == 2:  # 升级中， 等待升级完成
                message = '%s is upgrading...' % self.ip
                if progress == -1:
                    print('*WARN* %s get upgrade progress failed, %s'
                          % (self.ip, self._get_last_error_msg()))
                else:
                    message = '%s total_progress: %d' % (message, progress)
                if step == -1:
                    print('*WARN* %s get upgrade step failed, %s'
                          % (self.ip, self._get_last_error_msg()))
                else:
                    if step in upgrade_step_map:
                        message = '%s upgrade step: %s step_progress: %d' \
                                  % (message, upgrade_step_map[step], step_progress.value)
                    else:
                        message = '%s upgrade step: Unknown step step_progress: %d' \
                                  % (message, step_progress.value)
                print(message)
                time.sleep(5)
                continue
            elif status == 1:  # 升级完成
                break
            else:
                if status in upgrade_err_status_map:  # 升级异常
                    err_msg = '%s %s' % (
                        self.ip, upgrade_err_status_map[status])
                else:
                    err_msg = '%s Unknown upgrade status' % self.ip
                break
        # 升级结束
        ret = CHCNetSDK.NET_DVR_CloseUpgradeHandle(upgrade_handle)
        if not ret:
            message = '%s close upgrade handle failed, %s' % (
                self.ip, self._get_last_error_msg())
            raise Exception(message)
        if err_msg:
            raise Exception(err_msg)
        print('%s upgrade successfully.' % self.ip)
        if reboot_dev:
            try:
                self.netsdk_reboot_device(reconnect_timeout=600, **login_paras)
            except Exception as e:
                print('*WARN* %s' % str(e))
        else:
            print('Please reboot the device.')
        return True

    # 待测试-已通过
    def netsdk_set_posinfo_overlay(self, channel: int=1, is_open: int=1) -> bool:
        '''
        设置POS叠加信息
            channel: 通道
            is_open：1开启 0关闭
        return bool: 是否执行成功
        SDK接口信息:
            SDK接口: NET_DVR_SetSTDConfig
            结构体: NET_DVR_STD_CONFIG
            命令码: 无
        '''
        channel = c_int(channel)
        pos_para = HikSdkStruct.NET_DVR_POSINFO_OVERLAY()
        pos_para.dwSize = sizeof(pos_para)
        pos_para.byEnable = int(is_open)
        std_para = HikSdkStruct.NET_DVR_STD_CONFIG()
        std_para.lpInBuffer = addressof(pos_para)
        std_para.dwInSize = sizeof(pos_para)
        std_para.lpCondBuffer = addressof(channel)
        std_para.dwCondSize = sizeof(channel)
        if CHCNetSDK.NET_DVR_SetSTDConfig(self.gUserId, 3960, byref(std_para)):
            return True
        else:
            print(f"netsdk_set_posinfo_overlay{self._get_last_error_msg()}")
            return False

    # 这个几乎没怎么用，可以先不管
    def netsdk_std_xml_config(self, method, url, xml_input='', timeout=30):
        '''
            使用NET_DVR_STDXMLConfig接口进行XML参数配置透传ISAPI
                method: GET/PUT/DELETE/POST
                url: 请求信令，字符串格式
                        url参考设备的《xxxx SDK概要设计说明书》或《xxxx ISAPI协议概要设计说明书》填写
                        比如：url='/ISAPI/System/deviceInfo'
                xml_input: 输入参数，XML格式
                        xml_input='<DeviceInfo xmlns="http://www.hikvision.com/ver20/XMLSchema" version="2.0"><deviceName>IP CAMERA</deviceName></DeviceInfo>'
                timeout: 数据接收超时时间，单位毫秒，输入0时则超时自动设置为5秒，缺省参数默认为10000毫秒(10秒)
            返回值:
                成功则设备回复的ISAPI报文（xml/json）
                失败则报错
            SDK接口信息:
                SDK接口:NET_DVR_STDXMLConfig
                结构体: NET_DVR_XML_CONFIG_INPUT,NET_DVR_XML_CONFIG_OUTPUT
                命令码: 无
            作者: chenyiru
        '''
        print(url)
        RequestUrl = method + ' ' + url
        ISAPI_DATA_LEN = 10 * 1024 * 1024
        stru_in = HikSdkStruct.NET_DVR_XML_CONFIG_INPUT()
        stru_out = HikSdkStruct.NET_DVR_XML_CONFIG_OUTPUT()

        memset(byref(stru_in), 0, sizeof(stru_in))
        memset(byref(stru_out), 0, sizeof(stru_out))

        stru_in.dwSize = sizeof(HikSdkStruct.NET_DVR_XML_CONFIG_INPUT)
        stru_in.lpRequestUrl = cast(c_char_p(RequestUrl.encode()), HikSdkStruct.LPCVOID)
        stru_in.dwRequestUrlLen = len(RequestUrl)
        if xml_input:
            stru_in.lpInBuffer = cast(c_char_p(xml_input.encode()), HikSdkStruct.LPCVOID)
            stru_in.dwInBufferSize = len(xml_input)
            stru_in.dwRecvTimeOut = int(timeout) * 1000

        class OutputXML(Structure):
            _fields_ = [('xml', c_char * ISAPI_DATA_LEN), ]

        class StatusBuff(Structure):
            _fields_ = [('status', c_char * 512), ]

        m_pOutputXml = OutputXML()
        stru_out.dwSize = sizeof(HikSdkStruct.NET_DVR_XML_CONFIG_OUTPUT)
        stru_out.lpOutBuffer = cast(byref(m_pOutputXml), HikSdkStruct.LPCVOID)
        stru_out.dwOutBufferSize = ISAPI_DATA_LEN
        status_buff = StatusBuff()
        stru_out.lpStatusBuffer = cast(byref(status_buff), HikSdkStruct.LPCVOID)
        stru_out.dwStatusSize = 512

        try:
            return_code = CHCNetSDK.NET_DVR_STDXMLConfig(self.gUserId, byref(stru_in), byref(stru_out))
        except Exception as e:
            print(traceback.format_exc())
            msg = f"{self._get_method_name()} [{RequestUrl}] failed: {e}"
            raise Exception(msg)

        if not return_code:
            msg = f"{self._get_method_name()} [{RequestUrl}] failed, error code: {self._get_last_error_msg()}"
            raise Exception(msg)

        response_status = string_at(stru_out.lpStatusBuffer, stru_out.dwStatusSize).decode()
        response_content = string_at(stru_out.lpOutBuffer, stru_out.dwOutBufferSize).decode()

        print('response_content:', response_content)
        print('response_status:', response_status)

        return response_content

    # 这个几乎没怎么用，可以先不管
    # def netsdk_upload_facelibpic(self, PicPath, XmlContent, FDID, CustomFaceLibID, Concurrent=0, Cover=0,
    #                              IdentityKey=0):
    #     '''
    #     上传人脸数据到视图库，路径仅识别到文件夹，例如:E:\dist，识别的图片格式包括".bmp",".jpg",".png"三种，本功能仅实现一次开始上传和停止上传，反复上传操作可在自动化用例层实现。
    #     参数:
    #         PicPath: 图片上传路径
    #         XmlContent: 人脸附加信息(xml格式字符串)
    #         FDID : 人脸库ID(设备自动生成的FDID或者是自定义的customFaceLibID)，唯一标识
    #         Concurrent:设备并发处理
    #             0- 不开启(设备自动会建模)，
    #             1- 开始(设备不会自动进行建模)
    #         Cover:是否覆盖式导入(人脸库存储满的情况下强制覆盖导入时间最久的图片数据)
    #             0- 否，
    #             1- 是
    #         CustomFaceLibID:人脸库ID是否是自定义
    #             0- 不是，
    #             1- 是
    #         IdentityKey:交互操作口令
    #
    #     返回值:
    #         成功返回True，失败抛出异常
    #     SDK接口信息:
    #         SDK接口: NET_DVR_UploadFile_V40
    #                  NET_DVR_UploadSend
    #                  NET_DVR_GetUploadState
    #                  NET_DVR_GetUploadResult
    #         结构体: NET_DVR_FACELIB_COND
    #                 NET_DVR_SEND_PARAM_IN
    #                 NET_DVR_UPLOAD_FILE_RET
    #         命令码: UPLOAD_PICTURE_TO_CLOUD
    #
    #     '''
    #     # 1、调用NET_DVR_UploadFile_V40开始上传数据
    #     struPictureParam = HikSdkStruct.NET_DVR_FACELIB_COND()
    #     struPictureParam.dwSize = sizeof(HikSdkStruct.NET_DVR_FACELIB_COND)
    #     struPictureParam.szFDID = str(FDID).encode()
    #     struPictureParam.byCustomFaceLibID = int(CustomFaceLibID)
    #     struPictureParam.byConcurrent = int(Concurrent)
    #     struPictureParam.byCover = int(Cover)
    #     struPictureParam.byIdentityKey = utils.string_to_cbytearray(str(IdentityKey),
    #                                                                 HikSdkStruct.NET_SDK_MAX_INDENTITY_KEY_LEN)
    #
    #     # 图片上传句柄
    #     try:
    #         m_lUploadPicHandle = CHCNetSDK.NET_DVR_UploadFile_V40(self.gUserId, HikSdkStruct.IMPORT_DATA_TO_FACELIB,
    #                                                               byref(struPictureParam),
    #                                                               sizeof(HikSdkStruct.NET_DVR_FACELIB_COND), None, None,
    #                                                               0)
    #     except Exception as e:
    #         message = '%s, %s failed, %s' % (self.ip, self._get_method_name(), e)
    #         raise Exception(message)
    #     # 图片上传句柄判断
    #     if m_lUploadPicHandle < 0:
    #         print("upload picture to facelib, failed!")
    #         message = '%s, %s NET_DVR_UploadFile_V40 failed, %s' % (
    #         self.ip, self._get_method_name(), self._get_last_error_msg())
    #         raise Exception(message)
    #     else:
    #         print("upload picture to facelib, successfully!")
    #
    #     # 2、调用NET_DVR_UploadSend发送一张人脸图片数据和附加信息
    #     m_bStopUploadPic = False
    #     # 图片上传路径判断
    #     if not os.path.exists(PicPath):
    #         message = '%s, %s failed, PicPath not exist' % (self.ip, self._get_method_name())
    #         raise Exception(message)
    #
    #     if PicPath.endswith(".jpg") or PicPath.endswith(".jpeg"):
    #         byPicType = 1
    #
    #     elif PicRoute[i].endswith(".bmp"):
    #         byPicType = 2
    #     elif PicRoute[i].endswith(".png"):
    #         byPicType = 3
    #     else:
    #         message = '%s, %s failed, picture type invalid' % (self.ip, self._get_method_name())
    #         raise Exception(message)
    #
    #     struParamIn = HikSdkStruct.NET_DVR_SEND_PARAM_IN()
    #     struParamIn.byPicType = byPicType
    #     sysTime = HikSdkStruct.NET_DVR_SYSTEM_TIME()
    #     struParamIn.struTime.wYear = sysTime.wYear
    #     struParamIn.struTime.byMonth = sysTime.wMonth
    #     struParamIn.struTime.byDay = sysTime.wDay
    #     struParamIn.struTime.byHour = sysTime.wHour
    #     struParamIn.struTime.byMinute = sysTime.wMinute
    #     struParamIn.struTime.bySecond = sysTime.wSecond
    #     struParamIn.struTime.wMilliSec = sysTime.wMilliSec
    #     # 读取图片
    #     pic_f = open(PicPath, 'rb')
    #     pic_buff = pic_f.read()
    #     pic_f.close()
    #     struParamIn.dwSendDataLen = len(pic_buff)
    #     struParamIn.pSendData = cast(c_char_p(pic_buff), POINTER(HikSdkStruct.BYTE))
    #
    #     # xml_f = open(XmlPath, 'rb')
    #     # xml_buff = xml_f.read()
    #     xml_buff = XmlContent.encode()
    #     struParamIn.pSendAppendData = cast(c_char_p(xml_buff), POINTER(HikSdkStruct.BYTE))
    #     print(string_at(struParamIn.pSendAppendData, len(xml_buff)))
    #     struParamIn.dwSendAppendDataLen = len(xml_buff)
    #
    #     # 发送图片
    #     try:
    #         return_code = CHCNetSDK.NET_DVR_UploadSend(m_lUploadPicHandle, byref(struParamIn), None)
    #         print("Start to upload send!")
    #     except Exception as e:
    #         message = '%s, %s NET_DVR_UploadSend failed, %s' % (self.ip, self._get_method_name(), e)
    #         raise Exception(message)
    #     # 确认发送返回值
    #     if return_code < 0:
    #         print("%s uploadsend failed!" % PicPath)
    #         message = '%s, %s NET_DVR_UploadSend failed, %s' % (
    #         self.ip, self._get_method_name(), self._get_last_error_msg())
    #         print(message)
    #         raise Exception(message)
    #     else:
    #         try:
    #             # 图片上传进度确认
    #             class dwProgre(Structure):
    #                 _fields_ = [("dwProgress", HikSdkStruct.DWORD)]
    #
    #             Progress = dwProgre()
    #             iStatus = -1
    #             bRet = False
    #             while 1:
    #                 if m_bStopUploadPic:
    #                     break
    #                 iStatus = CHCNetSDK.NET_DVR_GetUploadState(m_lUploadPicHandle, byref(Progress))
    #                 if iStatus == -1:  # 即入口返回失败
    #                     print("%s uploads fail at the entry!" % PicPath)
    #                     break
    #                 elif iStatus == 2:  # 正在上传
    #                     print("%s is Uploading..." % PicPath)
    #                     time.sleep(5)
    #                     continue
    #                 elif iStatus == 1:  # 上传成功
    #                     m_struPicRet = HikSdkStruct.NET_DVR_UPLOAD_FILE_RET()
    #                     CHCNetSDK.NET_DVR_GetUploadResult(m_lUploadPicHandle, byref(m_struPicRet), sizeof(m_struPicRet))
    #                     print("%s uploads successfully!" % PicPath)
    #                     print(utils.cbytearray_to_string(m_struPicRet.sUrl))
    #                     bRet = True
    #                     return True
    #                 else:
    #                     message = '%s, %s upload failed: iStatus=%s' % (
    #                     self.ip, self._get_method_name(), UploadState_map.get(iStatus, iStatus))
    #                     print(message)
    #                     raise Exception(message)
    #
    #         finally:
    #             CHCNetSDK.NET_DVR_UploadClose(m_lUploadPicHandle)


if __name__ == '__main__':
    # ip = '10.65.152.130'
    # ip = '10.65.75.50'
    ip = '10.41.203.65'
    ip == '10.40.230.54'

    sdk = LIB_HIKSDK(ip, 'admin', 'abcd1234', 8000, False, False)
    # sdk = LIB_HIKSDK(ip,'admin','abcd1234',8443,True,False)
    file_password = 'abcd1234'
    file_path = '/home/chenyiru/intelligenteventtest/pyExe/Data/chenyiru/test/10.65.70.130_20230713_114527.txt'
    file_path = '/home/chenyiru/intelligenteventtest/pyExe/Data/chenyiru/test/10.67.54.48_20230713_144304.txt'
    file_path = '/home/chenyiru/intelligenteventtest/pyExe/Data/chenyiru/test/10.67.54.48_facedata2.txt'
    file_path = f'/home/chenyiru/intelligenteventtest/pyExe/Data/chenyiru/test/{ip}_{datetime.datetime.now().strftime("%Y%m%d%H%M%S")}.txt'
    print(file_path)
    # sdk.netsdk_download_fd_data(1,file_password, file_path)
    # sdk.netsdk_upload_fd_data(2,file_password, file_path)

    # sdk.netsdk_std_xml_config('GET', '/ISAPI/Event/capabilities')
    # sdk.netsdk_std_xml_config('POST', '/ISAPI/Intelligent/FDLib','<CreateFDLibList><CreateFDLib><id>1</id><name>ddd</name><thresholdValue>10</thresholdValue><customInfo>12333111</customInfo></CreateFDLib></CreateFDLibList>')
    # sdk.netsdk_std_xml_config('PUT', '/ISAPI/System/deviceInfo','''<?xml version: "1.0" encoding="UTF-8"?><DeviceInfo xmlns="http://www.hikvision.com/ver20/XMLSchema" version="2.0"><deviceName>IP CAMERA</deviceName></DeviceInfo>''')
    PicPath = '/home/chenyiru/intelligenteventtest/pyExe/Data/chenyiru/test/face.jpeg'
    XmlPath = '/home/chenyiru/intelligenteventtest/pyExe/Data/chenyiru/test/inputxml.xml'
    XmlContent = '''<FaceAppendData version="2.0" xmlns= "http://www.isapi.org/ver20/XMLSchema">
<bornTime>2022-01-01</bornTime>
<name>a</name>
<sex>male</sex>
<province>33</province>
<city>01</city>
<certificateType>officerID</certificateType>
<certificateNumber>12345678</certificateNumber>
<customHumanID>1234561</customHumanID>
</FaceAppendData>'''
    XmlContent = '''<FaceAppendData version="2.0" xmlns= "http://www.isapi.org/ver20/XMLSchema">
    <name>abc</name>
    <customHumanID>12345612</customHumanID>
    </FaceAppendData>'''
    # sdk.netsdk_upload_facelibpic(PicPath,XmlContent, FDID='123456',CustomFaceLibID=1,Cover=0)
    # for i in range(10):
    #     print(f'try {i}.........')
    #     record_type='Field Detectuin'
    #     record_type='All'
    #     start_time='2022-02-09 14:57:56'
    #     stop_time='2022-02-09 14:59:34'
    #     stop_time='2022-02-11 14:59:34'
    #     record_info = sdk.searchRecordByCondition(channel=1,record_type=record_type, start_time=start_time, stop_time=stop_time)
    #     print(record_info)
    #     if record_info:
    #         break
    # sdk.netsdk_set_posinfo_overlay()
    # file_path = '/home/chenyiru/intelligenteventtest/pyExe/Data/chenyiru/10.65.75.48/20210914/data/upgrade/std'
    # # file_path = '/home/chenyiru/intelligenteventtest/pyExe/Data/chenyiru/10.65.75.48/20210914/data/upgrade/std/digicap.dav'
    # sdk.netsdk_remote_upgrade(file_path)
    # sdk.net_upgrade(file_path)
    # print(os.path.abspath(os.path.dirname(__file__)))
    # DecChanNum = 16777217
    # WinNo = 3
    # print(sdk.netsdk_td_start_passive_decode(WallNo=1, WinNo=WinNo, SubWinNo=0))
    # # print(sdk.netsdk_td_start_passive_decode(DecChanNum))
    # File_Path=u'/home/chenyiru/intelligenteventtest/pyExe/Data/chenyiru/单个人员穿过或进入.mp4'
    # File_Path=u'/home/chenyiru/intelligenteventtest/valid/resource/移动侦测_人体.mp4'
    # print(sdk.netsdk_td_start_send_file(WallNo=1, WinNo=WinNo, SubWinNo=0, Send_Block_Size=150 , File_Path=File_Path,cycle_flag=True))
    # download_dir = f'/home/chenyiru/IntelligentEventTest/pyExe/Data/SdkOut/{int(time.time())}.mp4'
    # file_path = sdk.netsdk_download_record_by_time(channel=1, start_time='2021-02-23 10:41:36', stop_time='2021-02-23 10:42:36', download_dir=download_dir)
    # print(sdk.netsdk_set_net_cfg(HttpPortNo='80'))
    # capture_path = '/home/chenyiru/intelligenteventtest/pyExe/Data/chenyiru/10.65.75.48/exeid-2021-04-26/data/func_setup/initpos-ch1--111.jpg'
    # sdk.netsdk_device_capture_jpeg_picture(capture_path)
    # if os.path.exists(capture_path):
    #     print('exists')
    # chan = 36
    # picFile=f'/home/qianjin6/intelligenteventtest/pyExe/Data/{int(time.time())}.jpeg'
    # sdk = LIB_HIKSDK(ip,'admin','abcd1234',8000,False,False)
    # ret = sdk.CaptureFile(chan, picFile)
    # msg = ''
    # if not ret:
    #     msg += "通道%s抓图失败:%s!" % (chan, sdk._get_last_error_msg())
    # elif not os.path.exists(picFile):
    #     msg += '抓图保存失败！'
    # elif os.path.getsize(picFile) == 0:
    #     msg += '抓图大小为0！'
    # else:
    #     print("通道%s抓图成功!" % chan)
    # print(msg)
    # chans_num = sdk.netsdk_get_device_info_cfg('ChanNum')['ChanNum']
    # print("chans num is ",chans_num)
    # picFile = f'/home/chenyiru/intelligenteventtest/pyExe/Data/{int(time.time())}.jpg'
    # videoPath=f"d:/{int(time.time())}.mp4"
    # # # 开启取流
    # for streamid in range(1,3):
    #     # sdk = LIB_HIKSDK(ip,'admin','abcd1234',8000,False,False)
    #     time.sleep(2)
    #     videoPath=f"/home/chenyiru/intelligenteventtest/pyExe/Data/{str(int(time.time()))}"+"_"+str(streamid)+".mp4"
    #     # videoPath="d:/{}{}{}.mp4".format(int(time.time()),"-",streamid)
    #     realplay_handle = sdk.StartClientRecord(videoPath,1,streamid)
    #     # 取流一段时间
    #     time.sleep(8)
    #     # 结束取流
    #     sdk.StopClientRecord(realplay_handle)
    #     # 判断录像是否成功
    #     if os.path.exists(videoPath):
    #         print('录像存在')
    #     else:
    #         print('录像不存在')
    #     print("streamID ",streamid)
    #     # sdk.logout()
    #     # time.sleep(2)
    # ret = sdk.sdk_preview_pic(picFile)
    # vidcap = cv2.VideoCapture(video_file_path)
    # imag = False
    # while not imag:
    #     success, image = vidcap.read()
    #     if success and os.path.exists(pic_path):
    # ret = sdk.netsdk_preview_capture(picFile,1)

    # sdk.StartClientRecord(videoPath,1,1)
    # ret = sdk.CaptureFile(chan, picFile)
    # msg = ''
    # if not ret:
    #     msg += "通道%s抓图失败:%s!" % (chan, sdk._get_last_error_msg())
    # elif not os.path.exists(picFile):
    #     msg += '抓图保存失败！'
    # elif os.path.getsize(picFile) == 0:
    #     msg += '抓图大小为0！'
    # else:
    #     print("通道%s抓图成功!" % chan)
    # print(msg)
    # playHandle = sdk.StartClientRecord(picFile, 1, 0)
    # ret = sdk.StartPreview(linkMode=3, ProtoType=1)

    # if ret <= 0:
    #     print('失败!')
    # sdk.StopClientRecord(playHandle)

    # sdk.netsdk_device_capture_jpeg_picture('/home/chenyiru/IntelligentEventTest/pyExe/Data/chenyiru/10.65.75.54/915ab882846411ea877cfcaa14c54b29/data/ET_P_50679152/ch1_初始化聚焦前_2-1.jpeg')
    # sdk.netsdk_device_start_manual_record(1)
    # time.sleep(5)
    # sdk.netsdk_device_stop_manual_record(1)
    # sdk.netsdk_start_listen(local_pc_ip='10.41.249.252', local_pc_port=7200)
    # sdk.setupAlarmChan(VMDPic=True,upload_way='variable_length')
    sdk.setupAlarmChan()
    # alarmHandle = sdk.setupAlarmChan(alarm_info_type="new_alarm_type", alarm_typeURL=0, brokenNetHttpEnable=1, brokenNetHttp=1)
    # sdk.setupAlarmChan(level=0, alarm_info_type="new_alarm_type", deploy_type="realtime",VMDPic=True,upload_way='variable_length')
    # sdk.netsdk_setup_alarm_chan()
    # # event_type = 'personArmingTrack'
    # event_type = 'mixedTargetDetection_faceContrast'
    # # ret,msg = lib.alarm_dfx_send_data(1,event_type,is_eda='Y',name_suffix='',trackStatus='started')
    while True:
        time.sleep(1)
        alarmInfo = sdk.getAlarmInfoResult()
        print(11111111111111111111111111111111111111)
        print(alarmInfo)
        flag = False
        if alarmInfo:
            print(alarmInfo)
            break
        # for alarm in alarmInfo:
        # print(f"BrokenNetHttp={alarm['Info']['BrokenNetHttp']}")
        # if alarm['Info']['BrokenNetHttp']=='True':
        #     print('有断网续传')
        #     flag = True
        #     break
        # else:
        #     print('无断网续传信息')
        # if 'Struct.LPNET_ITS_PLATE_RESULT' in str(alarmInfo):
        #     print('车辆检测')
        #     break
        # if 'VCA_EVENT_DURATION' in str(alarmInfo):
        #     print('有持续报警')
        #     break
        # if flag:
        #     break
        # if 'mixedTargetDetection' in str(alarmInfo):
        #     break
        # if 'VCA_INTRUSION' in str(alarmInfo):
        #     break
        # if 'face' in str(alarmInfo):
        #     break
        # if 'NET_DVR_ALARMINFO_V40' in str(alarmInfo) and 'human' in str(alarmInfo):
        #     break
        # print('没报警')
    # print(1111111)
    print(alarmInfo)
    sdk.netsdk_stop_listen()
    # sdk.netsdk_set_AlarmHostIp('10.65.75.155',12222)
    # print(sdk.netsdk_get_event_triggers_capabilities())

    # StartDChan = sdk.netsdk_get_device_info_cfg('StartDChan')['StartDChan']
    # preview_channel = int(StartDChan) + int(23) - 1

    # # a = sdk.netsdk_search_picture(preview_channel, start_time="2020-05-11 00:00:00", stop_time=(
    # #         datetime.datetime.now() + datetime.timedelta(minutes=10)).strftime('%Y-%m-%d %H:%M:%S'))
    # a = sdk.netsdk_search_picture(1, start_time="2020-06-09 10:26:04", stop_time='2020-06-09 10:36:47',picture_type='FaceCapture')
    # print(a)

    # handle = sdk.netsdk_playback_by_time_without_windows(7, '2021-02-04 10:12:42', '2021-02-04 10:13:02')
    # sdk.netsdk_playback_save_data(handle, '/home/chenyiru/IntelligentEventTest/pyExe/Data/chenyiru/10.42.5.3/debug-exe_id/data/ET_S_39383699/[ET_S_39383699]_1-1.mp4')

    # # 取流一段时间
    # time.sleep(10)
    # # 结束取流
    # sdk.netsdk_playback_stop_without_windows(handle)

    # video_file_path = '/home/chenyiru/intelligenteventtest/pyExe/Data/20210408162815.mp4'
    # # # video_file_path = '/home/chenyiru/intelligenteventtest/pyExe/Data/chenyiru/10.65.73.158/exeid-2021-04-01/data/moduleAtt/encode/ET_P_88363109_client_ch1_Main_H.264_V_32001800_25_4096K.mp4'

    # video_file_path = '/home/chenyiru/intelligenteventtest/pyExe/Data/chenyiru/aaa.jpg'
    # ret = sdk.netsdk_preview_capture(video_file_path,1,sleep_time=0.9)
    # print(ret)
    # sdk.netsdk_serial_directly_send_data(serial_type='rs485', port_no=1, send_data='FF00004B1388E6')
