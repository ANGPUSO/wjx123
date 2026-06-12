# -*- coding: utf-8 -*-
"""
@Auth ： Fanghe.Lin
@File ：PY_RUN_DEF.py
@IDE ：PyCharm
@Time ： 2024/2/23 15:59
@Institution: Hikvision, China
"""

# -*- coding: utf-8 -*-
import sys
import traceback
import os
# import xlrd
import time
import datetime
import re
import copy
import shutil
# from Crypto.Cipher import AES
import Cryptodome.Cipher.AES as AES
from binascii import b2a_hex, a2b_hex
import socket
import hashlib
import base64
import importlib

# 导入系统依赖库

# 定义脚本运行参数
PY_RUN_CORRECT = 1  # 执行成功
PY_RUN_WRONG = 2  # 执行失败
PY_RUN_NT = 3  # 未执行(因相关的一些操作或前置条件无法用自动化满足等原因，而无法执行)
PY_RUN_CHECK = 4  # 半自动，需确认
PY_RUN_NA = 5  # 计划不执行(因能力不支持所测功能点或不支持测试数据，而无需执行)
PY_RUN_BLOCK = 6  # 稳定性A类中检查智能事件需要在检查失败时返回block
PY_RUN_EXCEPTION = 41  # 脚本运行异常

# 定义脚本运行参数
ET_RESULT_DICT = {PY_RUN_CORRECT: 'P', PY_RUN_WRONG: 'F', PY_RUN_NA: 'NA', PY_RUN_CHECK: 'P',
                  PY_RUN_EXCEPTION: 'F', PY_RUN_NT: 'UNSUPPORT', PY_RUN_BLOCK: 'BLOCK'}
INTEG_RESULT_DICT = {PY_RUN_CORRECT: 'P', PY_RUN_WRONG: 'F', PY_RUN_NA: 'NA', PY_RUN_CHECK: 'CHECK',
                     PY_RUN_EXCEPTION: 'F', PY_RUN_NT: 'UNSUPPORT', PY_RUN_BLOCK: 'BLOCK'}
RESULT_DICT = {
    PY_RUN_CORRECT: 'P',
    PY_RUN_WRONG: 'F',
    PY_RUN_NA: 'NA',
    PY_RUN_CHECK: 'CHECK',
    PY_RUN_EXCEPTION: 'ERROR',
    PY_RUN_NT: 'NT',
    PY_RUN_BLOCK: 'BLOCK'
}
# 萤石过视频pc   备用，10.65.75.200  用户名 pub.cpyfzx058  密码 Dll700+1234  接口人：朱思聪
EZVIZSDK_PC_IP = '10.65.75.201'
WIN_SERVER = '10.41.249.237'  # windows服务器
PUBLIC_OA_USER = 'pubyfcs055'
PUBLIC_OA_PWD = 'DFp03yg7]'
PUBLIC_OA_PWD_CI = 'abcd12345!'

# mysql数据库信息
DB_IP = '10.41.249.231'
DB_USER = 'pyer'
DB_PWD = 'py_mysql_2021'  # 数据库登录密码
if os.environ.get('__at_debug__'):
    DB_NAME = 'atdb_test'
else:
    DB_NAME = 'atdb'

# 云存储服务器地址
CLOULD_V1_DICT = {}  # 目前没有可用的1.0的云存储服务器202304
# CLOULD_V1_DICT = {'ip':'10.65.152.81','port':'6001','username':'cloud','password':'123','pool_id':'1','login_user':'admin','login_pwd':'admin12345'}
# 10.65.140.251 的云存储服务器暂时不能用了，现在用10.41.248.252，对应负责人：林建平
# CLOULD_V2_DICT = {'ip':'10.65.140.251','port':'6011','accessKey':'R01130448536z30882HXm16or2J7g1HdQ8o6Uhgko5f8ai3i12r08e067389rz7','secretKey':'m623l114cSM024t61XyY0Xu7ppu86Bsc1fM9N64hoR16zWf18756fT7447a9qx8','pool_id':'640840177','login_user':'admin','login_pwd':'admin123'}
CLOULD_V2_DICT = {'ip': '10.41.248.252', 'port': '6011', 'accessKey': 'HCSb707c83k12O5pJx5UHUU6Ldvm8X75',
                  'secretKey': 'HCS3t3Qq31B156622788Yes1rIC54qg8', 'pool_id': '20220215', 'login_user': 'admin',
                  'login_pwd': 'Abcd1234'}

KING_URL = "king.hiktest.com"  # 正式环境
# KING_URL = "10.65.145.67:8103"    # 测试环境

NVR_INFO_URL = 'http://nbapi.hiktest.com/pyms/rgate/v1/center/resources?module=management&page=1&size=20&group_id=8971&_username=chenweili'  # 全链路自动化中nvr资源信息
DECORDER_INFO_URL = 'http://nbapi.hiktest.com/pyms/rgate/v1/center/resources?module=management&page=1&size=20&group_id=6053&_username=chenweili'  # 全链路自动化中解码器资源信息
WIFI_INFO_URL = 'http://nbapi.hiktest.com/pyms/rgate/v1/center/resources?module=management&page=1&size=20&group_id=8974&_username=chenweili'  # 全链路自动化中WIFI资源信息{"data":{"data":[{"id":3901698,"cate_id":411,"name":"SMB_TEST","owner":"chenweili","res_type":"centerbase","resource_group_id":8974,"parent_id":null,"ip":null,"username":"admin","password":"abcd1234","position":null,"extra":{"WIFI密码":"abcd1234","SSID":"SMB_TEST"},"role_src":"ais-centerbase","ip_status_map":{},"resource_group":{"id":8974,"is_subscribed":false,"display":"WiFi"},"sub_resources":[],"managers":{"user":[],"group":[],"user_map":{}},"endusers":{"user":[],"group":[],"user_map":{}},"public_detail":{"user":[],"group":[],"user_map":{},"start_date":null,"end_date":null},"owner_display":"陈伟丽","is_public":false,"network_status":"offline","operation_status":{"action":"idle","operator":"","action_display":"空闲","operator_display":""},"loan_status":{"available":true,"submitter":null,"submitter_display":null,"id":null},"category_functions":[],"auto_update_enabled":true,"current_role":"enduser","can_subscribe":true}],"page_total":1,"page_current":1,"count":1,"success":true,"msg":"请求成功"},"success":true,"msg":"请求成功"}

HTTP_SEARCH_URL = 'http://xmen.hiktest.com/protocol/alarm-service/v2/search'  # HTTP报警查询接口
HTTP_DEFENCE_START_URL = 'http://xmen.hiktest.com/protocol/alarm-service/v1/denfense/connect'  # HTTP布防订阅报警开启接口
HTTP_DEFENCE_STOP_URL = 'http://xmen.hiktest.com/protocol/alarm-service/v1/response/close'  # HTTP布防、订阅报警关闭接口
HTTP_MONITOR_START_URL = 'http://xmen.hiktest.com/protocol/alarm-service/v1/listen?username='  # HTTP监听报警开启接口
HTTP_SUBSCRIBE_START_URL = 'http://xmen.hiktest.com/protocol/alarm-service/v1/subscribe/connect'  # HTTP布防报警开启接口
HTTP_SUBSCRIBE_STOP_URL = 'http://xmen.hiktest.com/protocol/alarm-service/v1/response/close'  # HTTP布防报警关闭接口

# ET_TOKEN_URL = "http://10.66.194.42:8000/api/oauth/v1/token"    # ET认证接口
ET_TOKEN_URL = "http://nbapi.hiktest.com/api/oauth/v1/token"  # ET\xmen认证接口
ET_CLIENT_ID = "ekqn60tzoi0Zf8d5Tpm8PC3p3Kkmj4rS"
ET_CLIENT_SECRET = "6isD1jX1sgPfFY1dM2Y03ZLf90xZrO4G"
ET_CLIENT_PATH = "/et/api"
# XMEN_TOKEN_URL = "http://xmen.hiktest.com/api/oauth/v1/token"
XMEN_CLIENT_ID = "1u2g2QV8rOCGngTVUbIP54lTfGzbKo9L"
XMEN_CLIENT_SECRET = "YuZGcNqXF8gllqXYmx105BH8oa05z3bo"
ET_CLIENT_PATH = "/protocol/**"

# 表示将所有图片保存
PICPATHLIST = []


# 集成测试全局变量
class global_variable():
    # 该设备是否支持SSH
    SUPPORT_SSH_FLAG = True
    # 每个用例的执行log文件路径
    LOGRESFILEPATH = []
    # 是否支持无预览判断命令，默认支持
    LOST_PREVIEW_FLAG = True
    # 重大问题报错信息
    SERIOUS_ERROR_MSG = ""
    # 是否为多SOC设备
    IS_MULTI_SOC = False
    # 主芯片通道号(当值为100时表示设备所有的预览通道都是从通道)
    MAIN_SOC_CHANNEL = 1
    # 多SOC设备各通道对应的芯片平台
    CHAN_PLATFORM = {}
    # 是否支持JPEG抓图: -1代表未判断能力，0代表不支持，1代表支持
    IS_SUPPORT_JPEG = -1
    # 智能用例有效性校验类型 False-未对屏幕 True-对屏幕
    VCA_FLAG = False
    # VCA_FLAG = True
    # 设备的网卡速率 -1代表未获取过设备的速率
    NET_SPEED = -1


# if os.environ.get('__at_debug__'):
#     SERVER_IP = '10.41.249.252'    # 本服务器IP


# else:
#     SERVER_IP = '10.41.249.251'
def get_pc_ip():
    try:
        csock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        csock.connect(('8.8.8.8', 80))
        (addr, port) = csock.getsockname()
        csock.close()
        print(addr)
        return addr
    except socket.error:
        if os.environ.get('__at_debug__'):
            addr = '10.41.249.252'  # 本服务器IP
        else:
            addr = '10.41.249.251'
        return addr


SERVER_IP = get_pc_ip()
# SERVER_IP = '10.41.249.251'
print(f'SERVER_IP={SERVER_IP}')

SAME_NET_DEV_NUM = 300  # 一台同网段pc的最大并发数 （同网段服务那边目前设置是50，主服务器这边需要设置的比同网段服务的限制数小）空闲4G时30，空闲12G时85
PUBLIC_SAME_NET_PC = '10.65.67.251'  # 办公室公共的同网段pc，该pc集合了前端办公室所有网段hik\pub.cpyfzx042 Sdk@9528
PUBLIC_SAME_NET_PC = ''  # 电脑有问题，先不用
EZVIZ_ADD_DEV_PC = '10.41.249.80'  # 专门用来在萤石工作室上用普通账号添加删除设备的pc的ip 电脑10.41.249.80   Administrator  a2+b2=C2 负责人wangjianxi6,linjianping 工作室账号17706527613
EZVIZ_APPKEY = '86f760b4fe5345d1b69814f37ee2a91d'
EZVIZ_APPSECRET = 'c2109e72dd768fbdc371352c17d2f3a6'

# 202108新的测试邮箱配置imap
EMAIL_SERVER = '10.66.198.155'  # 浏览器访问地址 http://10.66.193.90:8081/
EMAIL_SENDER_ADDR = 'qdtest1@hiktest.com'
EMAIL_SERVER_PORT = '465'
EMAIL_ENCRYPTION = 'TLS'  # 邮件加密类型
EMAIL_StartTLS = 'false'  # 启用STARTTLS
EMAIL_ACCOUNT = 'qdtest1@hiktest.com'
EMAIL_PWD = 'abcd1234'
EMAIL_ACCOUNT_INFOS = [
    {'account': 'qdtest1@hiktest.com', 'sender': 'qdtest1@hiktest.com', 'pwd': 'abcd1234'},
    {'account': 'qdtest2@hiktest.com', 'sender': 'qdtest2@hiktest.com', 'pwd': 'abcd1234'},
    {'account': 'qdtest3@hiktest.com', 'sender': 'qdtest3@hiktest.com', 'pwd': 'abcd1234'},
    {'account': 'qdtest4@hiktest.com', 'sender': 'qdtest4@hiktest.com', 'pwd': 'abcd1234'},
    {'account': 'qdtest5@hiktest.com', 'sender': 'qdtest5@hiktest.com', 'pwd': 'abcd1234'},
]

# 旧的测试邮箱配置pop3
EMAIL_SERVER_NAME = 'mail.hiktest.com'
EMAIL_SERVER = '10.1.14.92'
EMAIL_SENDER_ADDR = 'autotest@hiktest.com'
EMAIL_SERVER_PORT = '25'
EMAIL_ENCRYPTION = ''  # 邮件加密类型
EMAIL_StartTLS = 'false'  # 启用STARTTLS
EMAIL_ACCOUNT = 'autotest'
EMAIL_PWD = '12345'
EMAIL_ACCOUNT_INFOS = [
    {'account': 'autotest', 'sender': 'autotest@hiktest.com', 'pwd': '12345'},
    {'account': 'autotest1', 'sender': 'autotest1@hiktest.com', 'pwd': '12345'},
    {'account': 'autotest2', 'sender': 'autotest21@hiktest.com', 'pwd': '123456'},
    {'account': 'autotest3', 'sender': 'autotest3@hiktest.com', 'pwd': '123456'},
    {'account': 'autotest4', 'sender': 'autotest4@hiktest.com', 'pwd': '123456'},
    {'account': 'autotest5', 'sender': 'autotest5@hiktest.com', 'pwd': '123456'},
    # {'account':'chenyiru','sender':'chenyiru@hiktest.com','pwd':'12345'},
]

# 可以设为NT的报错信息列表
NT_list = {
    u'二者差值大于切换后',
    u'通道不在线，原因：errorUserNameOrPasswd',
    u'SADP_NPF_INSTALL_FAILED',
    u'手动虚焦后清晰度',
    u'无法加载页面或加载页面超时',
    u'控件未卸载成功',
    u'设备SDK登录失败',
    # u'接入萤石后，注册状态始终不在线',  #若为接入用例，则WRONG否则NT
    u'接入萤石失败,设备已被别人添加',
    u'接入萤石失败,accessToken过期或异常',
    # u'接入萤石失败,设备不存在':[u'偶现',u'暂不解决',u'设备卡或网络卡导致'],  #若为接入用例，则WRONG否则NT
    u'画面仍是',
    u'无法获取拨号状态',
    u'抓图失败，详细信息：Capture jpeg picture failed',
    u'Connection aborted',
    u'timed out',  # 放到最后
}

# 数据库参数
# DB_IP = "10.41.249.231"  # 数据库地址
# DB_USER = "root"  # 数据库登录用户名
# DB_PWD = "abcd1234"  # 数据库登录密码
# DB_NAME = "atdb"  # 数据库名称
# DB_NAME = "testdb1"    # 测试用的数据库名称

# 事件触发超时时间(单位：s)
if os.environ.get('__at_debug__'):
    ALARM_TIMEOUT = 30
    print(f'调试环境下报警超时时间为{ALARM_TIMEOUT}')
else:
    ALARM_TIMEOUT = 180

# 设备最大重启时间
REBOOT_TIME = 900

# IPC一代电动镜头列表
FIRST_LENSTYPES = [112, 113, 114, 115, 116, 117, 125, 129, 135, 137, 133, 139, 200, 201, 152, 124, 132, 133, 142, 141,
                   151, 207]

# IPC二代电动镜头（即ZF电动镜头）列表
SECEND_LENSTYPES = [105, 106, 107, 108, 109, 110, 120, 122, 123, 127, 128, 144, 126, 134, 143, 146, 157, 192, 169, 195,
                    196, 197, 176]

# IPC其他镜头（非一代非二代）其中0为定焦镜头
OTHER_LENSTYPES = [155, 0]

# 萤石个人账号
EZVIZ_APPKEY_PRIVATE = '43e26de1ae4c47a3a2d2c2a483017f0d'  # 个人账户
EZVIZ_APPSECRET_PRIVATE = '53fd183497cf167280dd67eef00fe5aa'  # 个人账户

# 萤石账号信息
EZVIZ_APPKEY = '43e26de1ae4c47a3a2d2c2a483017f0d'
EZVIZ_APPSECRET = '53fd183497cf167280dd67eef00fe5aa'

# pppoe服务器信息
PPPOE_SERVERS = {'10.65.66.': ['66', 'abcd1234', '192.168.66.'],
                 '10.65.67.': ['67', 'abcd1234', '192.168.67.'],
                 '10.65.68.': ['68', 'abcd1234', '192.168.68.'],
                 '10.65.69.': ['69', 'abcd1234', '192.168.69.'],
                 '10.65.70.': ['70', 'abcd1234', '192.168.70.'],
                 '10.65.71.': ['71', 'abcd1234', '192.168.71.'],
                 '10.65.72.': ['72', 'abcd1234', '192.168.72.'],
                 '10.65.73.': ['73', 'abcd1234', '192.168.73.'],
                 '10.65.74.': ['74', 'abcd1234', '192.168.74.'],
                 '10.65.75.': ['75', 'abcd1234', '192.168.75.'],
                 '10.65.76.': ['76', 'abcd1234', '192.168.76.'],
                 '10.65.77.': ['77', 'abcd1234', '192.168.77.'], }

# FTP账户
FTP_IP = "10.65.75.252"
FTP_USER = "AItest"
FTP_PWD = "abcd1234"
FTP_PATH = "\\\\10.65.75.252\\AItest\\"

# NAS服务器信息----设备由陈伟丽维护
NAS_SERVER = '10.65.213.250'  # https://10.65.213.250:2004/web/main.php
NAS_USER = 'web_admin'
NAS_PWD = 'Abcd1234'
NAS_PORT = 55555
NAS_CIFS_USER = 'auto_test'
NAS_CIFS_PWD = '123'

# sdk上传路径
proj_root_dir = os.path.dirname(os.path.dirname(__file__))  # 项目的根目录
proj_father_dir = os.path.dirname(proj_root_dir)  # 项目的上一级目录
if os.environ.get('__at_debug__'):
    File_PATH = os.path.join(proj_root_dir, 'pyExe', 'SdkOut')
else:
    File_PATH = os.path.join(proj_father_dir, 'pyExe', 'SdkOut')

# 附件URL地址
DataURL = {"10.41.249.252": "http://qd.hiktest.com/ubuntu_1"}

FDID = ''  # 人脸库ID,为空字符串则表示还未在脚本中配置过人脸库

# 过视频库的字典
THROUGH_VIDEO_LIB_MAP = {
    'FaceCapture_400W': 'MTc0MDUzN3xjb2ZlMTI0NTNxd2Vy',
    'MixTarget_400W': 'MTY4MDYzMnxjb2ZlMTI0NTNxd2Vy',
    'RoadDetection_400W': 'MTc0MDgyMXxjb2ZlMTI0NTNxd2Vy',
    'AutoTest_400W': 'MTcxMTA0NHxjb2ZlMTI0NTNxd2Vy',  # 自动化专用400w样本集
}

# 对接NVR返回状态
NVR_CHAN_DETECT_MAP = {
    'netUnreachable': '网络异常',
    'notExist': 'IP通道未接入',
    'badLanguage': '语言不匹配',
    'connect': '在线',
    'ipcResolutionNotSupport': 'IPC分辨率不支持',
    'chanNoError': '设备通道号错误',
    'ipcUnregistered': 'IP通道未注册',
}

# 触发文件前缀字典
ALARMDFX_FILE_PREFIX_MAP = {
    'faceSnap': 'facesnap_facesnap_Face',
    'faceSnap_faceContrast': 'faceSnap_faceComparison_faceComparison',
    'faceSnap_faceSnapModeling': 'faceSnap_faceModel_faceModel',
    'mixedTargetDetection_faceContrast': 'mixTargetDetect_faceComparison_faceComparison',
    'mixedTargetDetection_faceSnapModeling': 'mixTargetDetect_faceModel_faceModel',
    'mixedTargetDetection': 'mixTargetDetect_mixTargetDetect',
    'mixedTargetAll': 'mixTargetDetect_mixTargetDetect',
    'ANPR': 'roadTraffic_vehicleDetect',
    'vehicleDetection': 'roadTraffic_vehicleDetect',
    'HVTVehicleDetection': 'roadTraffic_mixedTrafficDetect',
    'fieldDetection': 'smartEvent_intrusion',
    'lineDetection': 'smartEvent_lineCross',
    'loitering': 'smartEvent_loitering',
    'unattendedBaggage': 'smartEvent_objectLeave',
    'attendedBaggage': 'smartEvent_objectRemove',
    'parking': 'smartEvent_Parking',
    'group': 'smartEvent_peopleGather',
    'regionEntrance': 'smartEvent_regionEnter',
    'regionExiting': 'smartEvent_regionExit',
    'rapidMove': 'smartEvent_fastMove',
    'dailyVehicleMonitor': 'vehicleMonitor_usual_mode',
    'manualVehicleMonitor': 'vehicleMonitor_manual_mode',
    'platVehicleMonitor': 'vehicleMonitor_plat_mode',
    'personArmingTrack': 'personMonitor_personMonitor',
    'manualPersonArmingTrack': 'personMonitor_manualPersonMonitor',
    'VMD': 'MotionDetection',
    'motionDetection': 'MotionDetection',
    'audioexception': 'AudioDetection',
    'AudioDetection': 'AudioDetection',
    'audioAbnormal': 'AudioAbnormal',
    'cityManagement': 'CityManagement',
    'ReID': 'ReID_ReID',
    'PeopleCounting': 'PassengerCounting_heelRealTimePdc',
    'Heatmap': 'heatMap',
    'objectsThrownDetection': 'objectsThrownDetection',
    'laneChange_aid': 'laneChangeAid',
    'turnRound_aid': 'turnRoundAid',
    'vehicleexist_aid': 'vehicleexistAid',
    'wrongDirection_aid': 'wrongDirectionAid',
    'illegalParking_aid': 'illegalParkingAid',
    'crossLane_aid': 'crossLaneAid',
    'laneChange_tfs': 'laneChangeTfs',
    'turnRound_tfs': 'turnRoundTfs',
    'vehicleexist_tfs': 'vehicleexistTfs',
    'wrongDirection_tfs': 'wrongDirectionTfs',
    'illegalParking_tfs': 'illegalParkingTfs',
    'crossLane_tfs': 'crossLaneTfs',
    'personDensityDetection_csa': 'csa_csa',
    'personDensityDetection_CrowdDensity': 'csa_CrowdDensity',
    'personDensityDetection': 'csa_CrowdDensity',
    'personQueueRealTime': 'queueDetection_QueueRealTime',
    'personQueueTimingStatistics': 'queueDetection_QueueRealTime',
    'personQueueCounting': 'queueDetection_QueueNum',
    'personQueueTime': 'queueDetection_QueueTime',
    'abandonedObject': 'intellTraffic_abandonedObject',
    'pedestrian': 'intellTraffic_pedestrian',
    'congestion': 'intellTraffic_congestion',
    'roadBlock': 'intellTraffic_roadBlock',
    'construction': 'intellTraffic_construction',
    'trafficAccident': 'intellTraffic_trafficAccident',
}

# ISAPI报警信息类型字典(event_type:ISAPI中eventType)
ISAPI_ALARM_TYPE_MAP = {
    'audioDetection': 'audioexception',
    'defocusDetection': 'defocus',
    'IO_input': 'IO',
    'motionDetection': 'VMD',
    'faceSnap': 'faceCapture',
    'faceContrast': 'alarmResult',
    'faceSnap_faceContrast': 'alarmResult',
    'faceSnap_faceSnapModeling': 'faceSnapModeling',
    'mixedTargetDetection_faceContrast': 'mixedTargetDetection',
    'mixedTargetDetection_faceSnapModeling': 'mixedTargetDetection',
    'vehicleDetection': 'ANPR',
    'HVTVehicleDetection': 'ANPR',
    'facePeopleCounting': 'PeopleCounting',
}

# 事件的中文命名
EVENT_NAME_MAP = {
    'vehicleDetection': '车辆检测',
    'HVTVehicleDetection': '混行检测',
    'audioDetection': '音频异常',
    'IO_input': '报警输入',
    'motionDetection': '移动侦测',
    'faceSnap': '人脸抓拍',
    'faceContrast': '人脸比对',
    'faceSnap_faceContrast': '人脸抓拍下的人脸比对',
    'faceSnap_faceSnapModeling': '人脸抓拍下的人脸建模',
    'mixedTargetDetection': '混合目标检测',
    'mixedTargetDetection_faceContrast': '混合目标检测下的人脸比对',
    'mixedTargetDetection_faceSnapModeling': '混合目标检测的人脸建模',
}


# 如果text不足16位的倍数就用空格补足为16位
def add_to_16(text):
    if len(text.encode('utf-8')) % 16:
        add = 16 - (len(text.encode('utf-8')) % 16)
    else:
        add = 0
    text = text + ('\x10' * add)
    return text.encode('utf-8')


# 加密函数
def encrypt(iv, key, text):
    try:
        mode = AES.MODE_CBC

        text = add_to_16(text.decode())
        # text = text + '\x10'*16    # 不足16位补足16位
        # print("iv:", b2a_hex(iv))
        # print("key:", b2a_hex(key))
        # print("text: ", text)

        cryptos = AES.new(key, mode, iv)
        cipher_text = cryptos.encrypt(text)
        # 因为AES加密后的字符串不一定是ascii字符集的，输出保存可能存在问题，所以这里转为16进制字符串
        return b2a_hex(cipher_text)
    except Exception as e:
        # python 3.10以上版本不兼容Crytos中存在的问题且停止维护
        traceback.print_exc()
        print('AES.new加密出错')
        try:
            mode = AES.MODE_CBC
            text = add_to_16(text.decode())
            cryptos = AES.new(key, mode, iv)
            cipher_text = cryptos.encrypt(text)
            return b2a_hex(cipher_text)
        except Exception as e:
            return '执行ASE.new加密函数异常!'


# 解密后，去掉补足的空格用strip() 去掉
def decrypt(text):
    try:
        key = '9999999999999999'.encode('utf-8')
        iv = b'qqqqqqqqqqqqqqqq'
        mode = AES.MODE_CBC
        cryptos = AES.new(key, mode, iv)
        plain_text = cryptos.decrypt(a2b_hex(text))
        return bytes.decode(plain_text).rstrip('\0')
    except Exception as e:
        # python 3.10以上版本不兼容Crytos中存在的问题且停止维护
        traceback.print_exc()
        print('AES.new加密出错')
        try:
            key = '9999999999999999'.encode('utf-8')
            iv = b'qqqqqqqqqqqqqqqq'
            mode = AES.MODE_CBC
            cryptos = AES.new(key, mode, iv)
            plain_text = cryptos.decrypt(a2b_hex(text))
            return bytes.decode(plain_text).rstrip('\0')
        except Exception as e:
            return '执行ASE.new加密函数异常!'


def sha256hex(data):
    sha256 = hashlib.sha256()
    sha256.update(data.encode())
    res1 = sha256.hexdigest()
    res2 = sha256.digest()
    # print("sha256加密结果:", res)
    return res1, res2


def aes_encrypt(passwd, iv, text):
    """

    :param passwd:用户的密码
    :param iv: "7fc72fddc2b137f42b8d92dcb970ac90"
    :param text:要加密的字符串
    :return:
    """
    print(passwd, iv, text)
    sha_result, digist_result = sha256hex(passwd + "AaBbCcDd1234!@#$")
    print(u"sha_result 1st: ", sha_result)
    # print(u"digist_result 1st: ", digist_result)
    for i in range(0, 99):
        sha_result, digist_result = sha256hex(sha_result)
        # print(i,u"sha_result: ", sha_result)
    print(u"sha_result: ", sha_result)
    print(u"digist_result:", digist_result)
    # base64加密

    # iv = b"7fc72fddc2b137f42b8d92dcb970ac90"
    # iv = iv.decode("hex")
    iv = a2b_hex(iv)
    print(iv)
    b1 = base64.b64encode(text.encode())
    print(b1)
    b2 = encrypt(iv, digist_result[:16], b1)  # 加密
    # d = decrypt(e)  # 解密
    # print("解密:", d)
    print(b2)
    return b2.decode()
