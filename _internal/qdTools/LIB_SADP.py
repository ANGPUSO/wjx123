# -*- coding: utf-8 -*-
"""
@Auth ： Fanghe.Lin
@File ：LIB_SADP.py
@IDE ：PyCharm
@Time ： 2024/5/28 14:04
@Institution: Hikvision, China
"""

import os
import sys
import time
from ctypes import *

# 直接在本文件中运行时，需要把LIB_PACKAGES的上级目录加到环境变量中，否则找不到LIB_PACKAGES
PyDepend_path = os.path.dirname(os.path.dirname(__file__))
sys.path.insert(0, PyDepend_path)
import qdTools.utils.HikSdkStruct as HikSdkStruct
# import LIB_PACKAGES.HikSdkStruct

# from settings import LIBS_PATH

# LIBS_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "libs")
if sys.platform == 'win32':
    from ctypes import WinDLL
    from ctypes import WINFUNCTYPE

    dll = WinDLL
    winfun_ctype = WINFUNCTYPE

    PyDepend_path = os.path.dirname(os.path.dirname(__file__))
    print(PyDepend_path)
    sys.path.insert(0, PyDepend_path)
    # win32的包可能有问题，先用64的
    LIBS_PATH = os.path.join(PyDepend_path, 'qdTools', 'libs', 'HCSadpSDK', 'win64', "lib")
    sys.path.insert(0, LIBS_PATH)
if sys.platform == 'win64':
    from ctypes import WinDLL
    from ctypes import WINFUNCTYPE

    dll = WinDLL
    winfun_ctype = WINFUNCTYPE

    PyDepend_path = os.path.dirname(os.path.dirname(__file__))
    print(PyDepend_path)
    sys.path.insert(0, PyDepend_path)
    # win32的包可能有问题，先用64的
    LIBS_PATH = os.path.join(PyDepend_path, 'qdTools', 'libs', 'HCSadpSDK', 'win64', "lib")
    sys.path.insert(0, LIBS_PATH)
elif 'linux' in sys.platform:
    from ctypes import cdll
    from ctypes import CFUNCTYPE

    dll = cdll.LoadLibrary
    winfun_ctype = CFUNCTYPE

    PyDepend_path = os.path.dirname(os.path.dirname(__file__))
    print(PyDepend_path)
    sys.path.insert(0, PyDepend_path)
    LIBS_PATH = os.path.join(PyDepend_path, 'qdTools', 'libs', 'HCSadpSDK', 'linux64', "lib")
    sys.path.insert(0, LIBS_PATH)

__version__ = '0.1'

error_code_msg_mapping = {
    0: u'SADP_NOERROR:没有错误',
    2001: u'SADP_ALLOC_RESOURCE_ERROR:资源分配错误',
    2002: u'SADP_NOT_START_ERROR:SADP未启动',
    2003: u'SADP_NO_ADAPTER_ERROR:无网卡',
    2004: u'SADP_GET_ADAPTER_FAIL_ERROR:获取网卡信息失败',
    2005: u'SADP_PARAMETER_ERROR:参数错误',
    2006: u'SADP_OPEN_ADAPTER_FAIL_ERROR:打开网卡失败',
    2007: u'SADP_SEND_PACKET_FAIL_ERROR:发送数据失败',
    2008: u'SADP_SYSTEM_CALL_ERROR:系统接口调用失败',
    2009: u'SADP_DENY_OR_TIMEOUT_ERROR:设备拒绝处理或超时',
    2010: u'SADP_NPF_INSTALL_FAILED:安装NPF服务失败，可尝试重装SADP软件',
    2011: u'SADP_TIMEOUT:设备响应超时',
    2012: u'SADP_CREATE_SOCKET_ERROR:创建socket失败',
    2013: u'SADP_BIND_SOCKET_ERROR:绑定socket失败',
    2014: u'SADP_JOIN_MULTI_CAST_ERROR:加入多播组失败',
    2015: u'SADP_NETWORK_SEND_ERROR:发送出错',
    2016: u'SADP_NETWORK_RECV_ERROR:接收出错',
    2017: u'SADP_XML_PARSE_ERROR:多播XML解析出错',
    2018: u'SADP_LOCKED:设备锁定',
    2019: u'SADP_NOT_ACTIVATED:设备未激活',
    2020: u'SADP_RISK_PASSWORD:风险高的密码',
    2021: u'SADP_HAS_ACTIVATED:设备已激活',
    2022: u'加密串为空',
2023: u'导出文件超期',
2024: u'密码错误',
2025: u'安全问题答案太长',
2026: u'无效的 GUID',
2027: u'答案错误',
2028: u'安全问题个数配置错误',
2029: u'加载 Wpcap 失败',
2033: u'非法验证码',
2034: u'绑定错误的设备',
2035: u'超过最大绑定个数',
2036: u'邮箱不存在',
2038: u'邮箱重置密码未设置邮箱',
2039: u'重置密码（重置口令）错误。',
2040: u'没有权限： 1.Win&Linux 下没有管理员权限操作网卡；2.Android IOS 没有多播权限',
2041: u'获取加密用的交换码失败',
2042: u'生成 RSA 公私钥失败',
2043: u'BASE64 编码错误',
2044: u'BASE64 解码错误',
2045: u'AES 加密失败',
2046: u'手机扫码重置密码未设置安全手机',
2047: u'缓冲区长度不足',
2048: u'无效的网段范围，起始 IP 地址大于终止 IP 地址或者超过 4096 个 IP 地址',


}


class SADP_DEVICE_INFO(Structure):
    '''
    设备参数结构体。
    typedef struct tagSADP_DEVICE_INFO
    {
        char            szSeries[12];
        char            szSerialNO[48];
        char            szMAC[20];
        char            szIPv4Address[16];
        char            szIPv4SubnetMask[16];
        unsigned int    dwDeviceType;
        unsigned int    dwPort;
        unsigned int    dwNumberOfEncoders;
        unsigned int    dwNumberOfHardDisk;
        char            szDeviceSoftwareVersion[48];
        char            szDSPVersion[48];
        char            szBootTime[48];
        int                iResult;
        char            szDevDesc[24];       //设备类型描述
        char            szOEMinfo[24];       //OEM产商信息
        char            szIPv4Gateway[16];   //IPv4网关
        char            szIPv6Address[46];     //IPv6地址
        char            szIPv6Gateway[46];   //IPv6网关
        unsigned char   byIPv6MaskLen;       //IPv6子网前缀长度
        unsigned char   bySupport;           //按位表示,对应为为1表示支持,0x01:是否支持Ipv6,0x02:是否支持修改Ipv6参数,0x04:是否支持Dhcp
        unsigned char   byDhcpEnabled;       //Dhcp状态, 0 不启用 1 启用
        unsigned char   byDeviceAbility;    //0：设备不支持“‘设备类型描述’ 'OEM厂商' 'IPv4网关' ‘IPv6地址’ 'IPv6网关' ‘IPv6子网前缀’‘DHCP’”  1：支持上诉功能
        unsigned short    wHttpPort;            // Http 端口
        unsigned char   byActivated; //设备是否激活;0-激活，1-未激活（老的设备都是已激活状态）
        unsigned short    wDigitalChannelNum;
        char            szCmsIPv4[16];
        unsigned short    wCmsPort;
        unsigned char    byOEMCode;  //0-基线设备 1-OEM设备
        unsigned char   byRes[41];
    }SADP_DEVICE_INFO, *LPSADP_DEVICE_INFO;
    '''
    _fields_ = [
        ('szSeries', c_char * 12),
        ('szSerialNO', c_char * 48),
        ('szMAC', c_char * 20),
        ('szIPv4Address', c_char * 16),
        ('szIPv4SubnetMask', c_char * 16),
        ('dwDeviceType', c_uint),
        ('dwPort', c_uint),
        ('dwNumberOfEncoders', c_uint),
        ('dwNumberOfHardDisk', c_uint),
        ('szDeviceSoftwareVersion', c_char * 48),
        ('szDSPVersion', c_char * 48),
        ('szBootTime', c_char * 48),
        ('iResult', c_int),
        ('szDevDesc', c_char * 24),
        ('szOEMinfo', c_char * 24),
        ('szIPv4Gateway', c_char * 16),
        ('szIPv6Address', c_char * 46),
        ('szIPv6Gateway', c_char * 46),
        ('byIPv6MaskLen', c_ubyte),
        ('bySupport', c_ubyte),
        ('byDhcpEnabled', c_ubyte),
        ('byDeviceAbility', c_ubyte),
        ('wHttpPort', c_ushort),
        ('wDigitalChannelNum', c_ushort),
        ('szCmsIPv4', c_char * 16),
        ('wCmsPort', c_ushort),
        ('byOEMCode', c_ubyte),
        ('byActivated', c_ubyte),
        ('szBaseDesc', c_char * 24),
        ('byRes', c_ubyte * 16),
    ]


class SADP_DEVICE_INFO_V40(Structure):
    _fields_ = [
        ('struSadpDeviceInfo', SADP_DEVICE_INFO),
        ('byLicensed', c_ubyte),
        ('bySystemMode', c_ubyte),
        ('byControllerType', c_ubyte),
        ('szEhmoeVersion', c_char * 16),
        ('bySpecificDeviceType', c_ubyte),
        ('dwSDKOverTLSPort', c_uint),
        ('bySecurityMode', c_ubyte),
        ('bySDKServerStatus', c_ubyte),
        ('bySDKOverTLSServerStatus', c_ubyte),
        ('szUserName', c_char * 33),
        ('szWifiMAC', c_char * 20),
        ('byDataFromMulticast', c_ubyte),
        ('bySupportEzvizUnbind', c_ubyte),
        ('bySupportCodeEncrypt', c_ubyte),
        ('byRes', c_char * 429)
    ]


class SADP_DEV_NET_PARAM(Structure):
    '''
    设备网络参数结构体.
    typedef struct tagSADP_DEV_NET_PARAM
    {
        char            szIPv4Address[16];        // IPv4地址
        char            szIPv4SubNetMask[16];    // IPv4子网掩码
        char            szIPv4Gateway[16];        // IPv4网关
        char            szIPv6Address[128];        // IPv6地址
        char            szIPv6Gateway[128];        // IPv6网关
        unsigned short    wPort;                    // 设备监听端口
        unsigned char    byIPv6MaskLen;            // IPv6掩码长度
        unsigned char    byDhcpEnable;            // DHCP使能
        unsigned short    wHttpPort;                //HTTP端口
        unsigned char    byRes[126];
    }SADP_DEV_NET_PARAM, *LPSADP_DEV_NET_PARAM;
    '''
    _fields_ = [
        ('szIPv4Address', c_char * 16),
        ('szIPv4SubNetMask', c_char * 16),
        ('szIPv4Gateway', c_char * 16),
        ('szIPv6Address', c_char * 128),
        ('szIPv6Gateway', c_char * 128),
        ('wPort', c_ushort),
        ('byIPv6MaskLen', c_ubyte),
        ('byDhcpEnable', c_ubyte),
        ('wHttpPort', c_ushort),
        ('dwSDKOverTLSPort', c_uint),
        ('byRes', c_ubyte * 122),
    ]


class SADP_CMS_PARAM(Structure):
    '''
    设备CMS参数结构体.
    typedef struct tagSADP_CMS_PARAM
    {
        char                szPUID[32];
        char                szPassword[16];
        char                szCmsIPv4[16];
        char                szCmsIPv6[128];
        unsigned short    wCmsPort;
        unsigned char       byRes[30];
    }SADP_CMS_PARAM, *LPSADP_CMS_PARAM;
    '''
    _fields_ = [
        ("szPUID", c_char * 32),
        ("szPassword", c_char * 16),
        ("szCmsIPv4", c_char * 16),
        ("szCmsIPv6", c_char * 128),
        ("wCmsPort", c_ushort),
        ("byRes", c_ubyte * 30),
    ]


def get_sadplib():
    if sys.platform == 'win32':
        try:
            sadpsdk_path = os.path.join(LIBS_PATH, "Sadp.dll")
            print('Sadp.dll path=', sadpsdk_path)
            if os.path.exists(sadpsdk_path):
                sadplib = dll(sadpsdk_path)
            else:
                sadplib = dll("Sadp.dll")
        except WindowsError:
            raise Exception(
                "Unable to load the Sadp.dll component from windows")
    elif sys.platform == 'win64':
        try:
            sadpsdk_path = os.path.join(LIBS_PATH, "Sadp.dll")
            print('Sadp.dll path=', sadpsdk_path)
            if os.path.exists(sadpsdk_path):
                sadplib = dll(sadpsdk_path)
            else:
                sadplib = dll("Sadp.dll")
        except WindowsError:
            raise Exception(
                "Unable to load the Sadp.dll component from windows")
    elif 'linux' in sys.platform:
        try:
            from ctypes import cdll
            sadpsdk_path = os.path.join(LIBS_PATH, "libsadp.so")
            print('Sadp.dll path=', sadpsdk_path)
            sadplib = cdll.LoadLibrary(sadpsdk_path)
        except Exception as e:
            raise Exception(
                "Unable to load the libsadp.so from Linux: %s" % e.message)
    else:
        raise Exception("The library does not support your operation system.")
    return sadplib


class LIB_SADP(object):
    '''
    SADP库:通过SDAP协议获取设备在线信息
    '''
    ROBOT_LIBRARY_SCOPE = 'TEST SUITE'

    def __init__(self):
        self.online_devices_info = {}
        self._sadplib = get_sadplib()
        try:
            DEVICEFINDCALLBACK = winfun_ctype(
                c_int, POINTER(SADP_DEVICE_INFO_V40), c_void_p)
        except WindowsError:
            raise Exception(
                "Unable to load the Sadp.dll component from windows")

        def py_device_find_callback_func(lpDeviceInfo, pUserData):
            '''
            设备查找回调函数。
            '''
            sadp = {}
            sadp['IP'] = lpDeviceInfo[0].struSadpDeviceInfo.szIPv4Address
            sadp['MAC'] = lpDeviceInfo[0].struSadpDeviceInfo.szMAC
            sadp['SubNetMask'] = lpDeviceInfo[0].struSadpDeviceInfo.szIPv4SubnetMask
            sadp['GateWay'] = lpDeviceInfo[0].struSadpDeviceInfo.szIPv4Gateway
            sadp['SerialNO'] = lpDeviceInfo[0].struSadpDeviceInfo.szSerialNO
            sadp['BootTime'] = lpDeviceInfo[0].struSadpDeviceInfo.szBootTime
            sadp['Port'] = lpDeviceInfo[0].struSadpDeviceInfo.dwPort
            sadp['SoftwareVersion'] = lpDeviceInfo[0].struSadpDeviceInfo.szDeviceSoftwareVersion
            sadp['IP6'] = lpDeviceInfo[0].struSadpDeviceInfo.szIPv6Address
            sadp['IP6GateWay'] = lpDeviceInfo[0].struSadpDeviceInfo.szIPv6Gateway
            sadp['IP6MaskLen'] = lpDeviceInfo[0].struSadpDeviceInfo.byIPv6MaskLen
            sadp['HttpPort'] = lpDeviceInfo[0].struSadpDeviceInfo.wHttpPort
            sadp['DhcpEnable'] = lpDeviceInfo[0].struSadpDeviceInfo.byDhcpEnabled
            sadp['DSPVersion'] = lpDeviceInfo[0].struSadpDeviceInfo.szDSPVersion
            sadp['DeviceType'] = lpDeviceInfo[0].struSadpDeviceInfo.szDevDesc
            sadp['Activated'] = lpDeviceInfo[0].struSadpDeviceInfo.byActivated
            sadp['DigitalChannelNum'] = lpDeviceInfo[0].struSadpDeviceInfo.wDigitalChannelNum
            sadp['NumberOfEncoders'] = lpDeviceInfo[0].struSadpDeviceInfo.dwNumberOfEncoders
            sadp['SDKOverTLSPort'] = lpDeviceInfo[0].dwSDKOverTLSPort
            self.online_devices_info['%s' % lpDeviceInfo[0].struSadpDeviceInfo.szMAC] = sadp
            return len(self.online_devices_info)

        self.device_find_callback = DEVICEFINDCALLBACK(
            py_device_find_callback_func)

    # 测试通过
    def sadp_start(self):
        '''
        启动SADP。
        '''
        self.online_devices_info = {}
        if self._sadplib.SADP_Start_V30(self.device_find_callback, 0, 0):
            return True
        else:
            raise Exception(
                "SADP lib: SADP Start Failed with Error: " + self._get_last_error_msg())

    # 测试通过
    def sadp_stop(self):
        '''
        停止SADP。
        '''
        if self._sadplib.SADP_Stop():
            return True
        else:
            raise Exception(
                "SADP lib: SADP Stop Failed with Error: " + self._get_last_error_msg())

    def reset_password(self, dev_serial_no, key, key_path, new_passwd):
        """
        重置密码，传入oa上获取的秘钥
        :param
        key: oa上获取的秘钥
        key_path: 内容为key值的txt文件路径
        :return:
        """

        self.sadp_encrypt_string = HikSdkStruct.SADP_ENCRYPT_STRING()

        out_buff_size = sizeof(self.sadp_encrypt_string)
        print("out_buff_size", out_buff_size)
        time.sleep(10)  # 等待sadp搜索到设备，不然会报参数错误

        self.reset_param = HikSdkStruct.SADP_RESET_PARAM()
        self.reset_param.szAuthFile = key_path.encode('utf-8')
        self.reset_param.byEnableSyncIPCPW = 0
        self.reset_param.szPassword = new_passwd.encode('utf-8')
        self.reset_param.szCode = key.encode('utf-8')

        # self.reset_param_v40 = HikSdkStruct.SADP_RESET_RESET_PARAM_V40()
        # self.ret_param_v40 = HikSdkStruct.SADP_RET_RESET_PARAM_V40()
        # self._sadplib.SADP_ResetPassword_V40(self.serial_no, pointer(self.reset_param_v40), pointer(self.ret_param_v40))
        ret = self._sadplib.SADP_ResetPasswd(dev_serial_no.encode('utf-8'), pointer(self.reset_param))

        if ret == 0:
            print("error no", self._sadplib.SADP_GetLastError(), self._get_last_error_msg())
            return False

        # ret = self._sadplib.SADP_Stop()
        print("stop sadp ret", ret)
        if ret == 0:
            print("error no", self._sadplib.SADP_GetLastError())
            return False

        return True

    # 测试通过
    def get_qr_string(self, dev_serial_no) -> str:
        """
        忘记密码，获取二维码数据
        :param dev_serial_no:
        :return: 获取成功：加密串内容/获取不到：None
        """
        # dev_serial_no = "iDS-2DF8832IX-A/T220190617CCCHC97872432"
        self.sadp_encrypt_string = HikSdkStruct.SADP_ENCRYPT_STRING()

        # ret = self._sadplib.SADP_Start_V30(None, 0, None)
        # print "start sadp ret", ret
        # if ret==0:
        #     print "error no", self._sadplib.SADP_GetLastError()
        #     return None
        out_buff_size = sizeof(self.sadp_encrypt_string)
        print("out_buff_size", out_buff_size)
        time.sleep(10)  # 等待sadp搜索到设备，不然会报参数错误
        ret = self._sadplib.SADP_GetDeviceConfig(dev_serial_no.encode('utf-8'), 2, None, 0,
                                                 pointer(self.sadp_encrypt_string), out_buff_size)
        # print "get encrypt string ", ret, type(self.sadp_encrypt_string.szDeviceCode), self.sadp_encrypt_string.szDeviceCode
        if ret == 0:
            last_error = self._sadplib.SADP_GetLastError()
            print("error no", last_error)
            if last_error == 2005:
                print("SADP没有搜索到这个设备，无法获取信息，请确保设备与服务器再同一个局域网内")
                return None

        return self.sadp_encrypt_string.szEncryptString

    # 测试通过
    def sadp_get_sadp_version(self) -> str:
        '''
        获取sadp库的版本号
        返回值：版本号，格式为V3.1.1.3。
        '''
        sdk_version = self._sadplib.SADP_GetSadpVersion()
        return 'V%s.%s.%s.%s' % ((sdk_version >> 24) & 0X000F, (sdk_version >> 16) & 0X000F, (
                sdk_version >> 8) & 0X000F, (sdk_version >> 0) & 0X000F)

    # 测试通过
    def sadp_get_online_devices(self, delay: int=3) -> list:
        '''
        获取所有在线设备的IPV4。(需先用SADP start来启动SADP)
        参数:
            delay:等待所有设备上线的时间，默认为3秒。
        调用步骤：
        | sadp start |                         |   |
        | ${devices} | sadp get online devices | 3 |
        | sadp stop  |
        备注：采用了以MAC地址作为识别设备唯一性的标志
        '''
        time.sleep(int(delay))
        # 返回设备信息
        ip_list = []
        for key in self.online_devices_info.keys():
            ip_list.append(self.online_devices_info[key]['IP'])
        return ip_list

    # 测试通过
    def sadp_get_online_devices_info(self, condition=None, condition_value=None, delay=3) -> dict:
        '''
        从SADP查找在线设备详细信息,必需先用SADP start来启动SADP
        参数：
            condition：查找条件，默认为None，为None的时候condition_value也必须为None，None代表查找全部在线设备的详细信息
            当查询条件为None时：
        返回值：
            一个以设备mac为键，以设备信息字典为值的一个大字典，形如：{MAC1:{设备1信息字典}，MAC2:{设备2信息字典},...}

            当查询条件不为None时：
            支持如下查找条件：
                1. SubNetMask：子网掩码
                2. MAC：物理地址
                3. GateWay：网关
                4. SerialNO：设备序列号
                5. IP: IP地址
            condition_value：查找条件condition的值
            delay： 延时等待获取设备列表，默认为3秒(若获取不到则再延迟delay秒,查询3次直到获取到设备列表,若3次获取不到认为设备不在线)
        返回值：
            符合条件的设备信息列表，形如:[{设备1信息字典},{设备2信息字典},...]
            列表内字典键值包括：
                IP:IPV4
                MAC：物理地址
                SubNetMask：子网掩码
                GateWay：网关
                SerialNO：设备序列号
                BootTime：设备启动时间
                Port:端口号
                SoftwareVersion：软件版本
                DSPVersion:DSP版本
                IP6：IPV6
                IP6GateWay：IPV6网关
                IP6MaskLen：IPv6子网前缀长度
                HttpPort：Http 端口
                DhcpEnable：Dhcp状态, 0 不启用 1 启用
                Activated： 设备是否激活;0-激活，1-未激活（老的设备都是已激活状态）
                DeviceType:
                DigitalChannelNum:
                NumberOfEncoders:
                SDKOverTLSPort

        备注：
            | SADP start                     |
            | # 1.查找全部在线的设备详细信息        |
            | SADP Get Online Devices Info   |
            | # 2.查找序列号为DS-2CD4032FWD20130424CCCH417544771的设备信息 |
            | SADP Get Online Devices Info | SerialNO | DS-2CD4032FWD20130424CCCH417544771 | 3 |
            | # 3. 查找MAX地址为44-19-b7-1f-e4-4d的设备信息 |
            | SADP Get Online Devices Info | MAC | 44-19-b7-1f-e4-4d | 3 |
            | # 停止SADP |
            | SADP stop |
        '''
        time.sleep(int(delay))
        if condition == "None" or condition_value == "None":
            condition = None
            condition_value = None
        for index in range(3):
            devices_info = self.online_devices_info
            devices_list = self._sadp_get_online_devices_info(
                condition, condition_value, devices_info)
            if len(devices_list) == 0:
                time.sleep(int(delay) + 2)
                print(('Have not find devices by %s=%s, finding the %sth!' %
                       (condition, condition_value, index + 1)))
                devices_list = self._sadp_get_online_devices_info(
                    condition, condition_value, devices_info)
            else:
                print('Find %s=%s success!' % (condition, condition_value))
                break
        if len(devices_list) == 0:
            print(u"*WARN* Can not find any devices by %s=%s for 3 times, device maybe offline!" %
                  (condition, condition_value))
        return devices_list

    # 测试通过
    def sadp_modify_device_net_parameters(self, condition='ip', condition_value='', Password='12345',
                                          *string_para_set, **keyword_para_set):
        '''
        修改设备网络参数,如果SADP查找到符合条件的设备大于1个则抛出异常，(若查询不到设备可多sleep几秒,或者调用sadp_send_inquiry以及sadp_clearup关键字解决)
        参  数：
            condition: 需要修改的设备的条件，默认为before_ip，按照此条件来定位需要修改的设备，支持以下三种：
                1) IP 以IP定位设备，对应的condition_value可填写如：172.10.2.2
                2) SerialNo 以序列号定位设备，对应的condition_value可填写如：DS-2CD855F-E0120121018CCRR408735609
                3) MAC 以物理地址定位设备，对应的condition_value可填写如：8c-e7-48-f1-d3-fa
            condition_value：条件的值
            Password：设备admin用户的密码，默认12345
            string_para_set: 以'参数=值'的字符串（0个或多个）传入待设置参数及其参数值
            keyword_para_set: 以关键字参数(0个或多个）传入待设置参数及其参数值
        返回值： 修改成功返回True，失败抛异常
        备注：目前支持修改的参数如下：
            IP: 将原IP修改成此IP
            Port:端口号修改
            SubNetMask：子网掩码修改（IP4）
            GateWay：网关修改（IP4）
            IP6：IPV6
            IP6GateWay：IPV6网关
            HttpPort：Http 端口
            DhcpEnable: Dhcp状态, 0 不启用 1 启用
            SDKOverTLSPort: SDK增强型端口号
        SADP 主要流程为：
        | SADP Start     |
        | SADP的其他关键字   |                  |               |
        | SADP Stop      |
        eg.一些例子
        1.修改IP：172.10.2.71的IP为192.168.0.1
        | sadp_modify_device_net_parameters | IP | 172.10.2.71 | 12345 | IP=192.168.0.1 |
        2.修改指定序列号设备的端口号为8001
        | sadp_modify_device_net_parameters | SerialNo | DS-2CD855F-E0120121018CCRR408735609 | 12345 | Port=8001 |
        '''
        lpNetParam = SADP_DEV_NET_PARAM()
        memset(byref(lpNetParam), 0, sizeof(SADP_DEV_NET_PARAM))
        # 获取到满足条件的设备列表
        device_info = self.sadp_get_online_devices_info(
            condition, condition_value, 3)

        if len(device_info) > 1:
            raise Exception('We have found more than 1 device match condition=%s, condition_value=%s' % (
                condition, condition_value))
        elif len(device_info) <= 0:
            raise Exception('Can not find any devices by condition=%s, condition_value=%s, device maybe offline!' % (
                condition, condition_value))
        # 结构体赋值
        lpNetParam.szIPv4Address = device_info[0]['IP']
        lpNetParam.szIPv4SubNetMask = device_info[0]['SubNetMask']
        lpNetParam.szIPv4Gateway = device_info[0]['GateWay']
        lpNetParam.szIPv6Address = device_info[0]['IP6']
        lpNetParam.szIPv6Gateway = device_info[0]['IP6GateWay']
        lpNetParam.wPort = device_info[0]['Port']
        lpNetParam.byIPv6MaskLen = device_info[0]['IP6MaskLen']
        lpNetParam.byDhcpEnable = device_info[0]['DhcpEnable']
        lpNetParam.wHttpPort = device_info[0]['HttpPort']
        lpNetParam.dwSDKOverTLSPort = device_info[0]['SDKOverTLSPort']
        lpNetParam.dwSDKOverTLSPort = lpNetParam.dwSDKOverTLSPort if lpNetParam.dwSDKOverTLSPort >= 2000 else 8443

        # 设置修改
        para_value_list = self._get_parameter_value_list(
            string_para_set, keyword_para_set)
        for parameter, value in para_value_list:
            if parameter == "IP":
                lpNetParam.szIPv4Address = value
            elif parameter == "Port":
                lpNetParam.wPort = int(value)
            elif parameter == "SubNetMask":
                lpNetParam.szIPv4SubNetMask = value
            elif parameter == "GateWay":
                lpNetParam.szIPv4Gateway = value
            elif parameter == "IP6":
                lpNetParam.szIPv6Address = value
            elif parameter == "IP6GateWay":
                lpNetParam.szIPv6Gateway = value
            elif parameter == "IP6MaskLen":
                lpNetParam.byIPv6MaskLen = int(value)
            elif parameter == "HttpPort":
                lpNetParam.wHttpPort = int(value)
            elif parameter == "DhcpEnable":
                lpNetParam.byDhcpEnable = int(value)
            elif parameter == "SDKOverTLSPort":
                lpNetParam.dwSDKOverTLSPort = int(value)
            else:
                raise Exception("Not support parameter " + parameter)

        ret = self._sadplib.SADP_ModifyDeviceNetParam(
            device_info[0]['MAC'], str(Password).encode(), byref(lpNetParam))
        # # 如果返回SADP_TIMEOUT，再尝试5次设置
        # for i in range(5):
        #     print ("%s time ModifyDeviceNetParam" %str(i+1))
        #     if ret:
        #         print ('Modify success!')
        #         return True
        #     elif "SADP_TIMEOUT" in self._get_last_error_msg():
        #         print (self._get_last_error_msg())
        #         time.sleep(5)
        #         ret = self._sadplib.SADP_ModifyDeviceNetParam(device_info[0]['MAC'], str(Password), byref(lpNetParam))

        if not ret:
            raise Exception(
                "SADP lib: modify_device_net_parameters Failed with Error: " + self._get_last_error_msg())
        return True

    def _sadp_get_online_devices_info(self, condition=None, condition_value=None, devices_info=None):
        '''
        从SADP查找在线设备详细信息,必需先用SADP start来启动SADP(若查询不到设备可多sleep几秒,或者调用sadp_send_inquiry以及sadp_clearup关键字解决)
        参数：
            condition：查找条件，默认为None，为None的时候condition_value也必须为None，None代表查找全部在线设备的详细信息，
            当查询条件为None时：
        返回值：
            一个以设备mac为键，以设备信息字典为值的一个大字典，形如：{MAC1:{设备1信息字典}，MAC2:{设备2信息字典},...}

            当查询条件不为None时：
            支持如下查找条件：
                1. SubNetMask：子网掩码
                2. MAC：物理地址
                3. GateWay：网关
                4. SerialNO：设备序列号
                5. IP: IP地址
            condition_value：查找条件condition的值
            devices_info： 设备信息字典
        返回值：
            符合条件的设备信息列表，形如:[{设备1信息字典},{设备2信息字典},...]
            列表内字典键值包括：
                IP:IPV4
                MAC：物理地址
                SubNetMask：子网掩码
                GateWay：网关
                SerialNO：设备序列号
                BootTime：设备启动时间
                Port:端口号
                SoftwareVersion：软件版本
                DSPVersion:DSP版本
                IP6：IPV6
                IP6GateWay：IPV6网关
                IP6MaskLen：IPv6子网前缀长度
                HttpPort：Http 端口
                DhcpEnable：Dhcp状态, 0 不启用 1 启用
                sdkOvertlsPort: SDK增强型端口
        备注：
            | SADP start                     |
            | # 1.查找全部在线的设备详细信息        |
            | SADP Get Online Devices Info   |
            | # 2.查找序列号为DS-2CD4032FWD20130424CCCH417544771的设备信息 |
            | SADP Get Online Devices Info | SerialNO | DS-2CD4032FWD20130424CCCH417544771 | 3 |
            | # 3. 查找MAX地址为44-19-b7-1f-e4-4d的设备信息 |
            | SADP Get Online Devices Info | MAC | 44-19-b7-1f-e4-4d | 3 |
            | # 停止SADP |
            | SADP stop |
        '''

        # Python 2 中默认编码时ASCII，Python 3中字符串（str 类型）默认就是 Unicode
        # 所以将下面代码进行注释

        # if type(condition) is unicode:
        #     condition = condition.encode()
        # if type(condition_value) is unicode:
        #     condition_value = condition_value.encode()

        # if condition is not None:
        #     condition = condition.encode()
        if condition_value is not None and not isinstance(condition_value, bytes):
            condition_value = condition_value.encode()

        if condition and condition_value:
            # 返回条件指定的
            devices_list = []
            for key in devices_info:
                if condition.strip().lower() == 'ip' and devices_info[key]['IP'] == condition_value:
                    devices_list.append(devices_info[key])
                    print('ip info')
                elif condition.strip().lower() == 'gateway' and devices_info[key]['GateWay'] == condition_value:
                    devices_list.append(devices_info[key])
                    print('gateway info')
                elif condition.strip().lower() == 'mac' and devices_info[key]['MAC'] == condition_value:
                    devices_list.append(devices_info[key])
                    print('mac info')
                elif condition.strip().lower() == 'serialno' and devices_info[key]['SerialNO'] == condition_value:
                    devices_list.append(devices_info[key])
                    print('serialno info')
                elif condition.strip().lower() == 'subnetmask' and devices_info[key]['SubNetMask'] == condition_value:
                    devices_list.append(devices_info[key])
                    print('subnetmask info')
                elif condition.strip().lower() == 'sdkOvertlsPort' and devices_info[key][
                    'SDKOverTLSPort'] == condition_value:
                    devices_list.append(devices_info[key])
                    print('subnetmask info')
            return devices_list
        elif (not condition) and (not condition_value):
            # 返回所有
            return devices_info
        else:
            raise Exception(
                'condition and condition_value must be (or not be) assignment at the same time.')

    def _sadp_send_inquiry(self):
        '''
        手动刷新搜索.
        默认15s自动刷新搜索在线设备，调用该接口可以进行手动刷新。
        '''
        if self._sadplib.SADP_SendInquiry():
            return True
        else:
            raise Exception(
                "SADP lib: SendInquiry Failed with Error: " + self._get_last_error_msg())

    def _sadp_clearup(self):
        '''
        清理搜索到的设备，为了及时的更新上下线设备，防止下线需要等待30s的情况
        '''
        if self._sadplib.SADP_Clearup():
            return True
        else:
            raise Exception(
                "SADP lib: SADP_Clearup Failed with Error: " + self._get_last_error_msg())

    def _sadp_save_log(self, Log_Level, Target_DIR, AutoDelete):
        '''
        启用写日志文件
        参  数：
            LogLevel：日志的等级（默认为CloseLog）：
                        CloseLog:表示关闭日志，
                        Error:表示只输出ERROR错误日志，
                        ErrorDebug:输出ERROR错误信息和DEBUG调试信息，
                        ErrorDebugInfo:输出ERROR错误信息、DEBUG调试信息和INFO普通信息等所有信息
            Target_DIR：目录路径字符串, 小于256个字符。为NULL时，Windows默认路径"C:/SadpLog/"
            AutoDelete：是否删除超出的文件，默认值为True
        '''
        LogLevelMap = {
            'CloseLog': 0,
            'Error': 1,
            'ErrorDebug': 2,
            'ErrorDebugInfo': 3
        }
        AutoDel = {
            'True': True,
            'False': False,
            True: True,
            False: False
        }
        save_log_operation = self._sadplib.SADP_SetLogToFile(
            LogLevelMap[Log_Level], Target_DIR, AutoDel[AutoDelete])
        if save_log_operation:
            return True
        else:
            raise Exception("Save Log Failed with Error: " +
                            self._get_last_error_msg())

    def _sadp_set_cms_info(self, sMAC, sPassword, lpNetParam):
        '''
        设置设备的CMS信息，需要设备支持，当前仅推模式设备（如单兵、车载）支持。
        SADP_SetCMSInfo
        函  数：   int SADP_SetCMSInfo(const char* sMac, const SADP_CMS_PARAM *lpCmsParam)
        参  数：   [in] sMac
        [in] lpCmsParam 设备物理地址
        需要设置的CMS参数，详见：SADP_CMS_PARAM
        返回值：    1表示成功，0表示失败。函数返回失败请调用接口SADP_GetLastError获取错误码。
        '''
        if self._sadplib.SADP_SetCMSInfo(sMAC, lpNetParam):
            return True
        else:
            raise Exception(
                "SADP lib: sadp_set_cms_info Failed with Error: " + self._get_last_error_msg())

    def _get_last_error_msg(self):
        '''
        获取错误消息
        把Error Code作为key，从error code msg mapping得到 消息内容
        '''
        print('LastError=', self._sadplib.SADP_GetLastError())
        return error_code_msg_mapping[self._sadplib.SADP_GetLastError()]

    def _get_parameter_value_list(self, string_para_set, keyword_para_set):
        '''
        从基本格式为”参数名=参数值"的可变参数元组、字典中获取 （参数名，参数值）的列表并返回
        参数:
            string_para_set: 以'参数=值'的字符串（0个或多个）传递的可变参数的元组，一般为在function(*pargs)函数内部匹配并收集的pargs元组
            keyword_para_set: 以关键字参数(0个或多个）传递的可变参数的字典，一般为在function(**kargs)函数内部匹配并收集的kargs字典
        '''

        # Python2中，basestring是一个基类，它包括str和unicode类型
        # Python3中，basestring 类型已经被移除，字符串类型统一为 str
        # 故将下面字符串注释
        # err_string_para = ['%s' % string for string in string_para_set if not isinstance(
        #     string, basestring) or string.count('=') != 1]

        # python3版本
        err_string_para = ['%s' % string for string in string_para_set if not isinstance(
            string, str) or string.count('=') != 1]
        if err_string_para:
            message = "Parameters format error: %s, you should seperate parameter from value with one '='." % ', '.join(
                err_string_para)
            raise Exception(message)
        string_para = [tuple([item.strip().encode() for item in string.split('=')])
                       for string in string_para_set]
        keyword_para = [(para, str(val).encode())
                        for para, val in keyword_para_set.items()]
        para_value_list = string_para + keyword_para
        return para_value_list


    # 测试通过
    def sadp_activate_device_by_serial_no(self, serial_no="", password=""):
        '''
        通过序列号激活设备
        参数：
            serial_no: 序列号
            password: 要设置的密码，密码等级弱或者以上
                出厂设备需要先激活，然后再使用激活使用的初始密码访问设备。将密码输入分为数字(0~9)、小写字母(a~z)、大写字母(A~Z)、特殊符号（:\"除外）4类，等级分为4个等级，如下所示：
                等级0（风险密码）：密码长度小于8位，或者只包含4类字符中的任意一类，或者密码与用户名一样，或者密码是用户名的倒写。例如：12345、abcdef。
                等级1（弱密码）：包含两类字符，且组合为（数字+小写字母）或（数字+大写字母），且长度大于等于8位。例如：abc12345、123ABCDEF。
                等级2（中密码）：包含两类字符，且组合不能为（数字+小写字母）和（数字+大写字母），且长度大于等于8位。例如：12345***++、ABCDabcd。
                等级3（强密码）：包含三类字符及以上，且长度大于等于8位。例如：Abc12345、abc12345++。
        返回值：
            激活成功返回True，失败则抛出异常信息
        备注:
            需要先调用Sadp Start开启SADP
        SDK信息：
            接口：SADP_ActivateDevice
        作者：liangyuke
        '''

        # Python 2 中默认编码时ASCII，Python 3中字符串（str 类型）默认就是 Unicode
        # 所以将下面代码进行注释
        # if type(serial_no) is unicode:
        #     serial_no = serial_no.encode()
        # if type(password) is unicode:
        #     password = password.encode()

        if not isinstance(serial_no, bytes):
            serial_no = serial_no.encode()
        if not isinstance(password, bytes):
            password = password.encode()

        device_info = self.sadp_get_online_devices_info(
            'SerialNO', serial_no, 20)

        if len(device_info) > 1:
            raise Exception(
                'We have found more than 1 device match SerialNO: %s' % serial_no)
        elif len(device_info) <= 0:
            raise Exception(
                'Can not find any devices by SerialNO: %s, device maybe offline!' % serial_no)

        return_code = self._sadplib.SADP_ActivateDevice(
            serial_no, password)

        if return_code == 1:
            print("Activate success")
        else:
            raise Exception(
                "SADP lib: sadp_activate_device Failed with Error %s" % self._get_last_error_msg())
        return return_code

    # 未通过测试
    def reload_sadp(self):
        """
        重新加载SADP库
        """
        self._sadplib.SADP_Stop()
        self._sadplib = get_sadplib()

    # 未通过测试
    def get_unbind_status(self, serial_no=""):

        # Python 2 中默认编码时ASCII，Python 3中字符串（str 类型）默认就是 Unicode
        # 所以将下面代码进行注释
        # if type(serial_no) is unicode:
        #     serial_no = serial_no.encode()
        if not isinstance(serial_no, bytes) :
            serial_no = serial_no.encode()

        self.struEzvizUnbindStatus = HikSdkStruct.SADP_EZVIZ_UNBIND_STATUS()

        # ret = self._sadplib.SADP_Start_V30(None, 0, None)
        # print "start sadp ret", ret
        # if ret==0:
        #     print "error no", self._sadplib.SADP_GetLastError()
        #     return None
        out_buff_size = sizeof(self.struEzvizUnbindStatus)
        print("out_buff_size", out_buff_size)
        for i in range(5):
            return_code = self._sadplib.SADP_GetDeviceConfig(serial_no.encode('utf-8'), 24, None, 0,
                                                             byref(self.struEzvizUnbindStatus), out_buff_size)
            print('print return_code', return_code)
            if return_code == 1:
                return return_code
            elif return_code == 0 and i == 4:
                raise Exception(
                    "SADP lib: get_unbind_status Failed with Error %s" % self._get_last_error_msg())
            else:
                time.sleep(2)
        return return_code

    # 未通过测试
    def unbind(self, serial_no=""):
        # Python 2 中默认编码时ASCII，Python 3中字符串（str 类型）默认就是 Unicode
        # 所以将下面代码进行注释
        # if type(serial_no) is unicode:
        #     serial_no = serial_no.encode()

        if not isinstance(serial_no, bytes):
            serial_no = serial_no.encode()

        struEzvizUnbindParam = HikSdkStruct.SADP_EZVIZ_UNBIND_PARAM()
        struEzvizUnbindParam.szPassword = 'abcd1234'

        struLockInfo = HikSdkStruct.SADP_DEV_LOCK_INFO()

        for i in range(5):
            return_code = self._sadplib.SADP_SetDeviceConfig(serial_no.encode('utf-8'), 25, byref(struEzvizUnbindParam),
                                                             sizeof(struEzvizUnbindParam), byref(struLockInfo),
                                                             sizeof(struLockInfo))
            print('print return_code', return_code)
            if return_code == 1:
                return return_code
            elif return_code == 0 and i == 4:
                raise Exception(
                    "SADP lib: get_unbind_status Failed with Error %s" % self._get_last_error_msg())
            else:
                time.sleep(2)
        return return_code


if __name__ == "__main__":
    sadp = LIB_SADP()
    sadp.sadp_start()
