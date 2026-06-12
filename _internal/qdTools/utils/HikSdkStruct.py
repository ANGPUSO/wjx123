# -*- coding: utf-8 -*-
import sys
from ctypes import *
if sys.platform == 'win32':
    from ctypes.wintypes import DWORD
    from ctypes.wintypes import WORD
    from ctypes.wintypes import USHORT
    from ctypes.wintypes import SHORT
    from ctypes.wintypes import LONG
    from ctypes.wintypes import BYTE
    from ctypes.wintypes import UINT
    from ctypes.wintypes import LPVOID
    from ctypes.wintypes import HANDLE
    from ctypes.wintypes import COLORREF
    from ctypes.wintypes import HWND
    from ctypes.wintypes import HDC
    from ctypes.wintypes import LPCVOID
elif sys.platform.startswith('linux'):
    from ctypes import c_uint as DWORD
    from ctypes import c_ushort as WORD
    from ctypes import c_ushort as USHORT
    from ctypes import c_short as SHORT
    from ctypes import c_int as LONG
    from ctypes import c_ubyte as BYTE
    from ctypes import c_uint as UINT
    from ctypes import c_ulonglong as UINT64
    from ctypes import c_void_p as LPVOID
    from ctypes import c_void_p as HANDLE
    from ctypes import c_ulong as COLORREF
    from ctypes import c_int as HWND
    from ctypes import c_void_p as HDC
    from ctypes import c_void_p as LPCVOID
if 'win' in sys.platform:
    from ctypes import WINFUNCTYPE
    winfun_ctype = WINFUNCTYPE
elif 'linux' in sys.platform:
    from ctypes import CFUNCTYPE
    winfun_ctype = CFUNCTYPE

from ctypes import WINFUNCTYPE

LPDWORD = POINTER(c_uint)
UINT64 = c_ulonglong
INT64 = c_longlong
COLORKEY = c_uint
winfun_ctype = WINFUNCTYPE

STRING = c_char_p


def reverse(d):
    result = {}
    for key, val in list(d.items()):
        result[val] = key
    return result

IMPORT_DATA_TO_FACELIB = 39    # 导入人脸数据(人脸图片+图片附加信息)到人脸库
NET_SDK_MAX_FDID_LEN                         = 256
NET_SDK_MAX_INDENTITY_KEY_LEN                = 64
MAX_LINK                                     = 6  # 8000设备单通道最大视频流连接数
NAME_LEN = 32  # 用户名长度
NET_DVR_PLAYSTART                            = 1  # 开始播放
NET_DVR_PLAYSTOP                             = 2  # 停止播放
PASSWD_LEN = 16    # 密码长度
NET_SDK_SECRETKEY_LEN = 128  # 配置文件密钥长度
NET_SDK_DOWNLOAD_SECURITY_CFG_FILE = 22  # 配置文件安全导出
MAX_LICENSE_LEN                              = 16  # 车牌号最大长度
CARDNUM_LEN_V30                              = 40
NET_DVR_FILE_SUCCESS                         = 1000  # 获得文件信息
NET_DVR_FILE_NOFIND                          = 1001  # 没有文件
NET_DVR_ISFINDING                            = 1002  # 正在查找文件
NET_DVR_NOMOREFILE                           = 1003  # 查找文件时没有更多的文件
NET_DVR_FILE_EXCEPTION                       = 1004  # 查找文件时异常
UPLOAD_SECURITY_CFG_FILE = 41  # 配置文件安全导入
STREAM_ID_LEN = 32  # 流ID标识长度
NET_DVR_GET_STREAM_RECORD_STATUS = 6021  # 获取：流录像状态
NET_DVR_FILE_SUCCESS = 1000  # 获取文件信息成功
NET_DVR_FILE_NOFIND = 1001  # 未查找到文件
NET_DVR_ISFINDING = 1002  # 正在查找请等待
NET_DVR_NOMOREFILE = 1003  # 没有更多的文件，查找结束
NET_DVR_FILE_EXCEPTION = 1004  # 查找文件时异常
NET_DVR_GET_SECURITY_CFG = 147  # 获取安全认证配置
NET_DVR_GET_COMPRESSCFG_V30 = 1040  # 获取码流参数
NET_DVR_SET_COMPRESSCFG_V30 = 1041  # 设置码流参数
NET_DVR_GET_NTPCFG = 224
NET_DVR_SET_NTPCFG = 225
NET_DVR_GET_NETCFG_V30 = 1000  # 获取网络参数
NET_DVR_SET_NETCFG_V30 = 1001  # 设置网络参数
NET_DVR_SET_NETCFG_V50 = 1016  # 设置网络参数
NET_DVR_SET_SECURITY_CFG = 148  # 设置安全认证配置
MAX_ANALOG_CHANNUM = 32  # 最大32个模拟通道
MAX_IP_CHANNEL = 32  # 允许加入的最多IP通道数
MAX_CHANNUM_V30 = MAX_ANALOG_CHANNUM + MAX_IP_CHANNEL  # 64
NET_DVR_GET_AEMODECFG = 3309
NET_DVR_SET_AEMODECFG = 3310
NET_DVR_GET_NETCFG_V50 = 1015  # 获取网络参数
COMM_ALARM                                   = 0x1100  # 8000报警信息主动上传
COMM_ALARM_RULE                              = 0x1102  # 行为分析报警信息
COMM_ALARM_PDC                               = 0x1103  # 人数统计报警信息
COMM_ALARM_VIDEOPLATFORM                     = 0x1104  # 视频综合平台报警
COMM_ALARM_ALARMHOST                         = 0x1105  # 网络报警主机报警
COMM_ALARM_FACE                              = 0x1106  # 人脸检测识别报警信息
COMM_RULE_INFO_UPLOAD                        = 0x1107  # 事件数据信息上传
COMM_ALARM_AID                               = 0x1110  # 交通事件报警信息
COMM_ALARM_TPS                               = 0x1111  # 交通参数统计报警信息
COMM_UPLOAD_FACESNAP_RESULT                  = 0x1112  # 人脸识别结果上传
COMM_ALARM_TFS                               = 0x1113  # 交通取证报警信息
COMM_ALARM_TPS_V41                           = 0x1114  # 交通参数统计报警信息扩展
COMM_ALARM_AID_V41                           = 0x1115  # 交通事件报警信息扩展
COMM_ALARM_VQD_EX                            = 0x1116  # 视频质量诊断报警
COMM_ALARM_NOTIFICATION_REPORT               = 0x1117  # 通知事件上报
COMM_SENSOR_VALUE_UPLOAD                     = 0x1120  # 模拟量数据实时上传
COMM_SENSOR_ALARM                            = 0x1121  # 模拟量报警上传
COMM_SWITCH_ALARM                            = 0x1122  # 开关量报警
COMM_ALARMHOST_EXCEPTION                     = 0x1123  # 报警主机故障报警
COMM_ALARMHOST_OPERATEEVENT_ALARM            = 0x1124  # 操作事件报警上传
COMM_ALARMHOST_SAFETYCABINSTATE              = 0x1125  # 防护舱状态
COMM_ALARMHOST_ALARMOUTSTATUS                = 0x1126  # 报警输出口/警号状态
COMM_ALARMHOST_CID_ALARM                     = 0x1127  # 报告报警上传
COMM_ALARMHOST_EXTERNAL_DEVICE_ALARM         = 0x1128  # 报警主机外接设备报警上传
COMM_ALARMHOST_DATA_UPLOAD                   = 0x1129  # 报警数据上传
COMM_FACECAPTURE_STATISTICS_RESULT           = 0x112a  # 人脸抓拍统计上传
COMM_ALARM_WIRELESS_INFO                     = 0x122b  # 无线网络信息上传
COMM_SCENECHANGE_DETECTION_UPLOAD            = 0x1130  # 场景变更报警上传(布防)2013-7-16
COMM_CROSSLINE_ALARM                         = 0x1131  # 压线报警(监听) 2013-09-27
COMM_UPLOAD_VIDEO_INTERCOM_EVENT             = 0x1132  # 可视对讲事件记录上传
COMM_ALARM_VIDEO_INTERCOM                    = 0x1133  # 可视对讲报警上传
COMM_UPLOAD_NOTICE_DATA                      = 0x1134  # 可视对讲公告信息上传
COMM_ALARM_AUDIOEXCEPTION                    = 0x1150  # 声音报警信息
COMM_ALARM_DEFOCUS                           = 0x1151  # 虚焦报警信息
COMM_ALARM_BUTTON_DOWN_EXCEPTION             = 0x1152  # 按钮按下报警信息
COMM_ALARM_ALARMGPS                          = 0x1202  # GPS报警信息上传
COMM_TRADEINFO                               = 0x1500  # ATMDVR主动上传交易信息
COMM_UPLOAD_PLATE_RESULT                     = 0x2800  # 上传车牌信息
COMM_ITC_STATUS_DETECT_RESULT                = 0x2810  # 实时状态检测结果上传(智能高清IPC)
COMM_IPC_AUXALARM_RESULT                     = 0x2820  # PIR报警、无线报警、呼救报警上传
COMM_UPLOAD_PICTUREINFO                      = 0x2900  # 上传图片信息
COMM_SNAP_MATCH_ALARM                        = 0x2902  # 黑名单比对结果上传
COMM_ITS_PLATE_RESULT                        = 0x3050  # 终端图片上传
COMM_ITS_TRAFFIC_COLLECT                     = 0x3051  # 终端统计数据上传
COMM_ITS_GATE_VEHICLE                        = 0x3052  # 出入口车辆抓拍数据上传
COMM_ITS_GATE_FACE                           = 0x3053  # 出入口人脸抓拍数据上传
COMM_ITS_GATE_COSTITEM                       = 0x3054  # 出入口过车收费明细 2013-11-19
COMM_ITS_GATE_HANDOVER                       = 0x3055  # 出入口交接班数据 2013-11-19
COMM_ITS_PARK_VEHICLE                        = 0x3056  # 停车场数据上传
COMM_ITS_BLACKLIST_ALARM                     = 0x3057  # 黑名单报警上传
COMM_VEHICLE_CONTROL_LIST_DSALARM            = 0x3058  # 黑白名单数据需要同步报警2013-11-04
COMM_VEHICLE_CONTROL_ALARM                   = 0x3059  # 车辆报警2013-11-04
COMM_FIRE_ALARM                              = 0x3060  # 消防报警2013-11-04
COMM_ITS_GATE_ALARMINFO                      = 0x3061  # 出入口控制机数据上传
COMM_VEHICLE_RECOG_RESULT                    = 0x3062  # 车辆二次识别结果上传 2014-11-12
COMM_PLATE_RESULT_V50                        = 0x3063  # 车牌上传 V50
COMM_GATE_CHARGEINFO_UPLOAD                  = 0x3064  # 出入口付费信息上传
COMM_TME_VEHICLE_INDENTIFICATION             = 0x3065  # TME车辆抓图上传
COMM_GATE_CARDINFO_UPLOAD                    = 0x3066  # 出入口卡片信息上传
COMM_ALARM_SENSORINFO_UPLOAD                 = 0x3077  # 传感器上传信息
COMM_ALARM_CAPTURE_UPLOAD                    = 0x3078  # 抓拍图片上传
COMM_ITS_RADARINFO                           = 0x3079  # 雷达报警上传
COMM_SIGNAL_LAMP_ABNORMAL                    = 0x3080  # 信号灯异常检测上传
COMM_ALARM_TPS_REAL_TIME                     = 0x3081  # TPS实时过车数据上传
COMM_ALARM_TPS_STATISTICS                    = 0x3082  # TPS统计过车数据上传
COMM_ALARM_V30                               = 0x4000  # 9000报警信息主动上传
COMM_IPCCFG                                  = 0x4001  # 9000设备IPC接入配置改变报警信息主动上传
COMM_IPCCFG_V31                              = 0x4002  # 9000设备IPC接入配置改变报警信息主动上传扩展 9000_1.1
COMM_IPCCFG_V40                              = 0x4003  # IVMS 2000 编码服务器 NVR IPC接入配置改变时报警信息上传
COMM_ALARM_DEVICE                            = 0x4004  # 设备报警内容，由于通道值大于256而扩展
COMM_ALARM_CVR                               = 0x4005  # CVR 2.0.X外部报警类型
COMM_ALARM_HOT_SPARE                         = 0x4006  # 热备异常报警（N+1模式异常报警）
COMM_ALARM_V40                               = 0x4007  # 移动侦测，视频丢失，遮挡，IO信号量等报警信息主动上传，报警数据为可变长
COMM_UPLOAD_HEATMAP_RESULT                   = 0x4008  # 热度图报警上传 2014-03-21
COMM_ALARM_DEVICE_V40                        = 0x4009  # 设备报警内容扩展
COMM_ALARM_FACE_DETECTION                    = 0x4010  # 人脸侦测报警
COMM_ALARM_TARGET_LEFT_REGION                = 0x4011  # 检测目标离开检测区域报警(教师走向学生报警(用于联动切换录播主机控制检测学生的球机))
COMM_GISINFO_UPLOAD                          = 0x4012  # GIS信息上传
COMM_VANDALPROOF_ALARM                       = 0x4013  # 上传防破坏报警信息
COMM_PEOPLE_DETECTION_UPLOAD                 = 0x4014  # 人员侦测信息上传
COMM_ALARM_STORAGE_DETECTION                 = 0x4015  # 存储智能检测报警上传
COMM_MVM_REGISTER                            = 0x4016  # 地磁管理器（Magnetic Vehicle Manager）注册
COMM_MVM_STATUS_INFO                         = 0x4017  # 地磁管理器（Magnetic Vehicle Manager）状态上报
COMM_UPLOAD_HEATMAP_RESULT_PDC               = 0x4018  # 热度图按人数统计数据上传事件
COMM_UPLOAD_HEATMAP_RESULT_DURATION          = 0x4019  # 热度图按人员停留时间统计数据上传事件
COMM_UPLOAD_HEATMAP_RESULT_INTERSECTION      = 0x4020  # 路口分析热度值结果上传
COMM_ITS_ROAD_EXCEPTION                      = 0x4500  # 路口设备异常报警
COMM_ITS_EXTERNAL_CONTROL_ALARM              = 0x4520  # 外控报警
COMM_ALARM_SHIPSDETECTION                    = 0x4521  # 船只检测报警信息
COMM_FIREDETECTION_ALARM                     = 0x4991  # 火点检测报警
COMM_ALARM_DENSEFOGDETECTION                 = 0x4992  # 大雾检测报警信息
COMM_VCA_ALARM                               = 0x4993  # 智能检测报警
COMM_FACE_THERMOMETRY_ALARM                  = 0x4994  # 人脸测温报警
COMM_TAPE_ARCHIVE_ALARM                      = 0x4996  # 磁带库归档报警
COMM_SCREEN_ALARM                            = 0x5000  # 多屏控制器报警类型
COMM_DVCS_STATE_ALARM                        = 0x5001  # 分布式大屏控制器报警上传
COMM_ALARM_ACS                               = 0x5002  # 门禁主机报警
COMM_ALARM_FIBER_CONVERT                     = 0x5003  # 光纤收发器报警
COMM_ALARM_SWITCH_CONVERT                    = 0x5004  # 交换机报警
COMM_ALARM_DEC_VCA                           = 0x5010  # 智能解码报警
COMM_ALARM_LCD                               = 0x5011  # 屏幕报警
COMM_CONFERENCE_CALL_ALARM                   = 0x5012  # 会议呼叫告警
COMM_ALARM_WALL_CONFERNECE                   = 0x5015  # MCU单个已开会的会议信息报警
COMM_DIAGNOSIS_UPLOAD                        = 0x5100  # 诊断服务器VQD报警上传
COMM_HIGH_DENSITY_UPLOAD                     = 0x5101  # 人员聚集密度输出报警上传
COMM_ID_INFO_ALARM                           = 0x5200  # 身份证信息上传
COMM_PASSNUM_INFO_ALARM                      = 0x5201  # 通行人数上报
COMM_THERMOMETRY_DIFF_ALARM                  = 0x5211  # 温差报警上传
COMM_THERMOMETRY_ALARM                       = 0x5212  # 温度报警上传
COMM_PANORAMIC_LINKAGE_ALARM                 = 0x5213  # 全景联动到位上传
COMM_TAG_INFO_ALARM                          = 0x5215  # 标签信息上传
COMM_ALARM_VQD                               = 0x6000  # VQD主动报警上传
COMM_PUSH_UPDATE_RECORD_INFO                 = 0x6001  # 推模式录像信息上传
COMM_SWITCH_LAMP_ALARM                       = 0x6002  # 开关灯检测
COMM_INQUEST_ALARM                           = 0x6005  # 审讯主机报警上传
COMM_VIDEO_PARKING_POLE_ALARM                = 0x6006  # 视频桩报警
COMM_GPS_STATUS_ALARM                        = 0x6010  # GPS状态上传
COMM_BASE_STATION_INFO_ALARM                 = 0x6011  # 基站信息上传
COMM_FACESNAP_RAWDATA_ALARM                  = 0x6015  # 人脸比对报警（数据透传方式）
COMM_CLUSTER_ALARM                           = 0x6020  # 集群报警上传
COMM_ISAPI_ALARM                             = 0x6009
COMM_FRAMES_PEOPLE_COUNTING_ALARM            = 0x6069  # 单帧画面人数统计结果上传
COMM_SIGN_ABNORMAL_ALARM                     = 0x6120  # 体征异常报警
COMM_HFPD_ALARM                              = 0x6121  # 高频人员检测报警
COMM_HCU_ALARM                               = 0x6150  # 车载智能盒子报警（本报警SDK库不实现，用作设备和DVR通信协议，占位防止冲突）
COMM_DEV_STATUS_CHANGED                      = 0x7000  # 设备状态改变报警上传
COMM_UPLOAD_AIOP_VIDEO                       = 0x4021  # AI开放平台接入视频检测报警信息 NET_AIOP_VIDEO_HEAD 
COMM_UPLOAD_AIOP_PICTURE                     = 0x4022  # AI开放平台接入图片检测报警信息 NET_AIOP_PICTURE_HEAD 
COMM_UPLOAD_AIOP_POLLING_SNAP                = 0x4023  # AI开放平台接入轮询抓图检测报警信息 NET_AIOP_POLLING_SNAP_HEAD 
COMM_UPLOAD_AIOP_POLLING_VIDEO               = 0x4024  # AI开放平台接入轮询视频检测报警信息 

NET_DVR_GET_PTZPOS = 293  # 获取IP快球PTZ参数
NET_DVR_SET_PTZPOS = 292  # 设置IP快球PTZ参数
NET_DVR_GET_PTZSCOPE = 294 
NET_DVR_GET_RECORDCFG_V40                    = 1008  # 获取录像参数(扩展)
NET_DVR_SET_RECORDCFG_V40                    = 1009  # 设置录像参数(扩展)
NET_DVR_GET_WORK_STATUS                      = 6189  # 获取设备工作状态
MAX_CHANNUM_V40                              = 512
NET_DVR_FILE_SUCCESS                         = 1000  # 获得文件信息
NET_DVR_FILE_NOFIND                          = 1001  # 没有文件
NET_DVR_ISFINDING                            = 1002  # 正在查找文件
NET_DVR_NOMOREFILE                           = 1003  # 查找文件时没有更多的文件
NET_DVR_FILE_EXCEPTION                       = 1004  # 查找文件时异常
MAX_DISKNUM_V30                              = 33  # 9000设备最大硬盘数/* 最多33个硬盘(包括16个内置SATA硬盘、1个eSATA硬盘和16个NFS盘) */
NET_DVR_PLAYSTART                            = 1  # 开始播放
NET_DVR_PLAYSTOP                             = 2  # 停止播放
NET_DVR_PLAYPAUSE                            = 3  # 暂停播放
NET_DVR_PLAYRESTART                          = 4  # 恢复播放
NET_DVR_PLAYFAST                             = 5  # 快放
NET_DVR_PLAYSLOW                             = 6  # 慢放
NET_DVR_PLAYNORMAL                           = 7  # 正常速度
NET_DVR_PLAYFRAME                            = 8  # 单帧放
NET_DVR_PLAYSTARTAUDIO                       = 9  # 打开声音
NET_DVR_PLAYSTOPAUDIO                        = 10  # 关闭声音
NET_DVR_PLAYAUDIOVOLUME                      = 11  # 调节音量
NET_DVR_PLAYSETPOS                           = 12  # 改变文件回放的进度
NET_DVR_PLAYGETPOS                           = 13  # 获取文件回放的进度
NET_DVR_PLAYGETTIME                          = 14  # 获取当前已经播放的时间(按文件回放的时候有效)
NET_DVR_PLAYGETFRAME                         = 15  # 获取当前已经播放的帧数(按文件回放的时候有效)
NET_DVR_GETTOTALFRAMES                       = 16  # 获取当前播放文件总的帧数(按文件回放的时候有效)
NET_DVR_GETTOTALTIME                         = 17  # 获取当前播放文件总的时间(按文件回放的时候有效)
NET_DVR_GET_EVENT_TRIGGERS_CAPABILITIES      = 3501  # 获取事件触发能力
STEP_READY                                   = 0  # 准备升级
STEP_RECV_DATA                               = 1  # 接收升级包数据
STEP_UPGRADE                                 = 2  # 升级系统
STEP_BACKUP                                  = 3  # 备份系统
STEP_SEARCH                                  = 255  # 搜索升级文件
NET_DVR_GET_FUZZY_UPGRADE                    = 3239  # 获取模糊升级匹配信息
LOCAL_AREA_NETWORK = 0
WIDE_AREA_NETWORK = 1
UPLOAD_FD_DATA = 35    # 导入人脸数据到人脸库
UPLOAD_FACE_DATA = 36    # 导入人脸图片数据到人脸库
UPLOAD_FACE_ANALYSIS_DATA = 37    # 导入图片数据到设备识别图片目标
NET_SDK_DOWNLOAD_FD_DATA = 21    # 导出指定人脸库的数据
NET_SDK_CHECK_CODE_LEN = 128    # 校验码长度
UPLOAD_AI_ALGORITHM_MODEL = 52


login_callback = CFUNCTYPE(c_int, POINTER(c_int), POINTER(c_int))
class tagNET_DVR_FUZZY_UPGRADE(Structure):
    pass
tagNET_DVR_FUZZY_UPGRADE._fields_ = [
    # HCNetSDK.h 37063
    ('dwSize', DWORD),
    ('sUpgradeInfo', c_char * 48),
    ('byRes', BYTE * 64),
]
LPNET_DVR_FUZZY_UPGRADE = POINTER(tagNET_DVR_FUZZY_UPGRADE)
NET_DVR_FUZZY_UPGRADE = tagNET_DVR_FUZZY_UPGRADE


class NET_DVR_USER_LOGIN_INFO(Structure):
    _fields_ = [\
    ("sDeviceAddress", c_char * 129),
    ("byUseTransport", c_uint8),
    ("wPort", c_ushort),
    ("sUserName", c_char * 64),
    ("sPassword", c_char * 64),
    ("cbLoginResult", LPVOID),
    ("pUser", LPVOID),
    ("bUseAsynLogin", c_int),
    ("byProxyType", c_uint8),
    ("byUseUTCTime", c_uint8),
    ("byLoginMode", c_uint8),
    ("byHttps", c_uint8),
    ("iProxyID", c_long),
    ("byVerifyMode", c_uint8),
    ("byRes3", c_char*119)
    ]
######### sdk错误码表 ############
ErrorCode = {
    0: '[0]没有错误',
    1: '[1]用户名密码错误',
    2: '[2]权限不足',
    3: '[3]SDK未初始化',
    4: '[4]通道号错误',
    5: '[5]设备总的连接数超过最大',
    6: '[6]SDK版本不匹配',
    7: '[7]连接设备失败,设备不在线或网络原因引起的连接超时等',
    8: '[8]向设备发送失败',
    9: '[9]从设备接收数据失败',
    10: '[10]从设备接收数据超时',
    11: '[11]传送的数据有误',
    12: '[12]调用次序错误',
    13: '[13]无此权限',
    14: '[14]设备命令执行超时',
    15: '[15]串口号错误',
    16: '[16]报警端口错误',
    17: '[17]参数错误',
    18: '[18]设备通道处于错误状态',
    19: '[19]设备无硬盘',
    20: '[20]硬盘号错误',
    21: '[21]设备硬盘满',
    22: '[22]设备硬盘出错',
    23: '[23]设备不支持',
    24: '[2]设备忙',
    25: '[25]设备修改不成功',
    26: '[26]密码输入格式不正确',
    27: '[27]硬盘正在格式化，不能启动操作',
    28: '[28]设备资源不足',
    29: '[29]设备操作失败',
    30: '[30]语音对讲、语音广播操作中采集本地音频或打开音频输出失败',
    31: '[31]设备语音对讲被占用',
    32: '[32]时间输入不正确',
    33: '[33]回放时设备没有指定的文件',
    34: '[34]创建文件出错',
    35: '[35]打开文件出错',
    36: '[36]上次的操作还没有完成',
    37: '[37]获取当前播放的时间出错',
    38: '[38]播放出错',
    39: '[39]文件格式不正确',
    40: '[40]路径错误',
    41: '[41]SDK资源分配错误',
    42: '[42]声卡模式错误',
    43: '[43]缓冲区太小',
    44: '[44]创建SOCKET出错',
    45: '[45]设置SOCKET出错',
    46: '[46]个数达到最大',
    47: '[47]用户不存在',
    48: '[48]写FLASH出错',
    49: '[49]设备升级失败',
    50: '[50]解码卡已经初始化过',
    51: '[51]调用播放库中某个函数失败',
    52: '[52]登录设备的用户数达到最大',
    53: '[53]获得本地PC的IP地址或物理地址失败',
    54: '[54]设备该通道没有启动编码',
    55: '[55]IP地址不匹配',
    56: '[56]MAC地址不匹配',
    57: '[57]升级文件语言不匹配',
    58: '[58]播放器路数达到最大',
    59: '[59]备份设备中没有足够空间进行备份',
    60: '[60]没有找到指定的备份设备',
    61: '[61]图像素位数不符，限24色',
    62: '[62]图片高*宽超限，限128*256',
    63: '[63]图片大小超限，限100K',
    64: '[64]载入当前目录下播放库(PlayCtrl.dll、SuperRender.dll、AudioRender.dll)出错',
    65: '[65]找不到Player Sdk中某个函数入口',
    66: '[66]载入当前目录下DSsdk出错',
    67: '[67]找不到DsSdk中某个函数入口',
    68: '[68]调用硬解码库DsSdk中某个函数失败',
    69: '[69]声卡被独占',
    70: '[70]加入多播组失败',
    71: '[71]建立日志文件目录失败',
    72: '[72]绑定套接字失败',
    73: '[73]socket连接中断',
    74: '[74]注销时用户ID正在进行某操作',
    75: '[75]监听失败',
    76: '[76]程序异常',
    77: '[77]写文件失败',
    78: '[78]禁止格式化只读硬盘',
    79: '[79]远程用户配置结构中存在相同的用户名',
    80: '[80]导入参数时设备型号不匹配',
    81: '[81]导入参数时语言不匹配',
    82: '[82]导入参数时软件版本不匹配',
    83: '[83]预览时外接IP通道不在线',
    84: '[84]加载标准协议通讯库(StreamTransClient.dll)失败',
    85: '[85]加载转封装库(SystemTransform.dll)失败',
    86: '[86]超出最大的IP接入通道数',
    87: '[87]添加录像标签或者其他操作超出最多支持的个数',
    88: '[88]图像增强仪，参数模式错误',
    89: '[89]码分器不在线',
    90: '[90]设备正在备份',
    91: '[91]通道不支持该操作',
    92: '[92]高度线位置太集中或长度线不够倾斜',
    93: '[93]取消标定冲突',
    94: '[94]标定点超出范围',
    95: '[95]尺寸过滤器不符合要求',
    96: '[96]设备没有注册到ddns上',
    97: '[97]DDNS 服务器内部错误',
    98: '[98]此功能不支持该操作系统',
    99: '[99]解码通道绑定显示输出次数受限',
    100: '[100]加载当前目录下的语音对讲库失败',
    101: '[101]没有正确的升级包',
    102: '[102]用户还没登录成功',
    103: '[103]正在使用日志开关文件',
    104: '[104]端口池中用于绑定的端口已耗尽',
    105: '[105]码流封装格式错误',
    106: '[106]IP接入配置时IPID有误',
    107: '[107]预览组件加载失败',
    108: '[108]语音组件加载失败',
    109: '[109]报警组件加载失败',
    110: '[110]回放组件加载失败',
    111: '[111]显示组件加载失败',
    112: '[112]行业应用组件加载失败',
    113: '[113]通用配置管理组件加载失败',
    114: '[114]设备配置核心组件加载失败',
    121: '[121]单独加载组件时，组件与core版本不匹配',
    122: '[122]预览组件与core版本不匹配',
    123: '[123]语音组件与core版本不匹配',
    124: '[124]报警组件与core版本不匹配',
    125: '[125]回放组件与core版本不匹配',
    126: '[126]显示组件与core版本不匹配',
    127: '[127]行业应用组件与core版本不匹配',
    128: '[128]通用配置管理组件与core版本不匹配',
    136: '[136]预览组件与HCNetSDK版本不匹配',
    137: '[137]语音组件与HCNetSDK版本不匹配',
    138: '[138]报警组件与HCNetSDK版本不匹配',
    139: '[139]回放组件与HCNetSDK版本不匹配',
    140: '[140]显示组件与HCNetSDK版本不匹配',
    141: '[141]行业应用组件与HCNetSDK版本不匹配',
    142: '[142]通用配置管理组件与HCNetSDK版本不匹配',
    150: '[150]别名重复（HiDDNS的配置）',
    152: '[152]用户名不存在（V5.1.7~V5.3.1版本的IPC、IPD的错误码）',
    153: '[153]用户名被锁定',
    154: '[154]无效用户ID',
    155: '[155]登录版本低',
    156: '[156]加载libeay32.dll库失败',
    157: '[157]加载ssleay32.dll库失败',
    158: '[158]加载libiconv.dll库失败',
    165: '[165]连接测试服务器失败',
    166: '[166]NAS服务器挂载目录失败，目录无效或者用户名密码错误',
    167: '[167]NAS服务器挂载目录失败，没有权限',
    168: '[168]服务器使用域名，但是没有配置DNS，可能造成域名无效',
    169: '[169]没有配置网关，可能造成发送邮件失败',
    170: '[170]用户名密码不正确，测试服务器的用户名或密码错误',
    171: '[171]设备和smtp服务器交互异常',
    172: '[172]FTP服务器创建目录失败',
    173: '[173]FTP服务器没有写入权限',
    174: '[174]IP冲突',
    175: '[175]存储池空间已满',
    176: '[176]云服务器存储池无效，没有配置存储池或者存储池ID错误',
    177: '[177]生效需要重启',
    178: '[178]断网续传布防连接已经存在',
    179: '[179]断网续传上传连接已经存在',
    180: '[180]导入文件格式不正确',
    181: '[181]导入文件内容不正确',
    182: '[182]HRUDP连接数超过设备限制',
    200: '[200]名称已存在',
    201: '[201]阵列达到上限',
    202: '[202]虚拟磁盘达到上限',
    203: '[203]虚拟磁盘槽位已满',
    204: '[204]重建阵列所需物理磁盘状态错误',
    205: '[205]重建阵列所需物理磁盘为指定热备',
    206: '[206]重建阵列所需物理磁盘非空闲',
    207: '[207]不能从当前的阵列类型迁移到新的阵列类型',
    208: '[208]迁移操作已暂停',
    209: '[209]正在执行的迁移操作已取消',
    210: '[210]阵列上存在虚拟磁盘，无法删除阵列',
    211: '[211]对象物理磁盘为虚拟磁盘组成部分且工作正常',
    212: '[212]指定的物理磁盘被分配为虚拟磁盘',
    213: '[213]物理磁盘数量与指定的RAID等级不匹配',
    214: '[214]阵列正常，无法重建',
    215: '[215]存在正在执行的后台任务',
    216: '[216]无法用ATAPI盘创建虚拟磁盘',
    217: '[217]阵列无需迁移',
    218: '[218]物理磁盘不属于同意类型',
    219: '[219]无虚拟磁盘，无法进行此项操作',
    220: '[220]磁盘空间过小，无法被指定为热备盘',
    221: '[221]磁盘已被分配为某阵列热备盘',
    222: '[222]阵列缺少盘',
    223: '[223]名称为空',
    224: '[224]输入参数有误',
    225: '[225]物理磁盘不可用',
    226: '[226]阵列不可用',
    227: '[227]物理磁盘数不正确',
    228: '[228]虚拟磁盘太小',
    229: '[229]不存在',
    230: '[230]不支持该操作',
    231: '[231]阵列状态不是正常状态',
    232: '[232]虚拟磁盘设备节点不存在',
    233: '[233]槽位达到上限',
    234: '[234]阵列上不存在虚拟磁盘',
    235: '[235]虚拟磁盘槽位无效',
    236: '[236]所需物理磁盘空间不足',
    237: '[237]只有处于正常状态的阵列才能进行迁移',
    238: '[238]阵列空间不足',
    239: '[239]正在执行安全拔盘或重新扫描',
    240: '[240]不支持创建大于16T的阵列',
    250: '[250]设备未激活',
    251: '[251]有风险的密码',
    252: '[252]设备已激活（已激活的设备，再次激活时返回错误）',
    300: '[300]配置ID不合理',
    301: '[301]多边形不符合要求',
    302: '[302]规则参数不合理',
    303: '[303]配置信息冲突',
    304: '[304]当前没有标定信息',
    305: '[305]摄像机参数不合理',
    306: '[306]长度不够倾斜，不利于标定',
    307: '[307]标定出错，以为所有点共线或者位置太集中',
    308: '[308]摄像机标定参数值计算失败',
    309: '[309]输入的样本标定线超出了样本外接矩形框',
    310: '[310]没有设置进入区域',
    311: '[311]交通事件规则中没有包括车道（特值拥堵和逆行）',
    312: '[312]当前没有设置车道',
    313: '[313]事件规则中包含2种不同方向',
    314: '[314]车道和数据规则冲突',
    315: '[315]不支持的事件类型',
    316: '[316]车道没有方向',
    317: '[317]尺寸过滤框不合理',
    318: '[318]特征点定位时输入的图像没有人脸',
    319: '[319]特征点定位时输入的图像太小',
    320: '[320]单张图像人脸检测时输入的图像没有人脸',
    321: '[321]建模时人脸太小',
    322: '[322]建模时人脸图像质量太差',
    323: '[323]高级参数设置错误',
    324: '[324]标定样本数目错误，或数据值错误，或样本点超出地平线',
    325: '[325]所配置规则不允许取消标定',
    326: '[326]最大过滤框的宽高最小值超过最小过滤框的宽高最大值两倍以上',
    327: '[327]当前检测区域范围过大检测区最大为图像的2/3',
    328: '[328]试用版评估期已结束',
    329: '[329]设备类型与配置文件冲突（加密狗类型与现有分析仪配置不符错误码提示）',
    330: '[330]人脸特征点定位失败',
    331: '[331]人脸评分失败',
    332: '[332]人脸特征提取失败',
    333: '[333]特征点定位时人脸检测置信度过低',
    334: '[334]特征点定位置信度过低',
    335: '[335]数据长度不匹配',
    336: '[336]人脸模型数据中的模型版本错误',
    337: '[337]识别库中人脸检测失败',
    338: '[338]人脸归一化出错',
    339: '[339]加密狗与前端取流设备类型不匹配',
    340: '[340]前端取流设备版本不匹配',
    341: '[341]设备的其他通道已经添加过该前端设备',
    342: '[342]连接检索服务器失败',
    343: '[343]可存储的硬盘空间不足',
    344: '[344]数据库连接失败',
    345: '[345]数据库用户名、密码错误',
    346: '[346]解码失败',
    347: '[347]图片分辨率不合理',
    348: '[348]通道工作模式错误',
    401: '[401]认证失败(没有权限)：服务器返回401时，转成这个错误码',
    402: '[402]分配资源失败',
    403: '[403]参数错误',
    404: '[404]指定的URL地址不存在',
    406: '[406]用户中途强行退出',
    407: '[407]获取RTSP端口错误',
    410: '[410]RTSP DESCRIBE交互错误',
    411: '[411]RTSP DESCRIBE发送超时',
    412: '[412]RTSP DESCRIBE发送失败',
    413: '[413]RTSP DESCRIBE接收超时',
    414: '[414]RTSP DESCRIBE接收数据错误',
    415: '[415]RTSP DESCRIBE接收失败',
    416: '[416]RTSP DESCRIBE 服务器返回错误状态例如服务器返回400，可能是不支持子码流',
    420: '[420]RTSP SETUP交互错误',
    421: '[421]RTSP SETUP发送超时',
    422: '[422]RTSP SETUP发送错误',
    423: '[423]RTSP SETUP接收超时',
    424: '[424]RTSP SETUP接收数据错误',
    425: '[425]RTSP SETUP接收失败',
    426: '[426]超过服务器最大连接数，或者服务器资源不足，服务器返回453时，转成这个错误码',
    427: '[427]RTSP SETUP 服务器返回错误状态',
    430: '[430]RTSP PLAY交互错误',
    431: '[431]RTSP PLAY发送超时',
    432: '[432]RTSP PLAY发送错误',
    433: '[433]RTSP PLAY接收超时',
    434: '[434]RTSP PLAY接收数据错误',
    435: '[435]RTSP PLAY接收失败',
    436: '[436]RTSP PLAY 服务器返回错误状态',
    440: '[440]RTSP TEARDOWN交互错误',
    441: '[441]RTSP TEARDOWN发送超时',
    442: '[442]RTSP TEARDOWN发送错误',
    443: '[443]RTSP TEARDOWN接收超时',
    444: '[444]RTSP TEARDOWN接收数据错误',
    445: '[445]RTSP TEARDOWN接收失败',
    500: '[500]没有错误',
    501: '[501]输入参数非法',
    502: '[502]调用顺序不对',
    503: '[503]多媒体时钟设置失败',
    504: '[504]视频解码失败',
    505: '[505]音频解码失败',
    506: '[506]分配内存失败',
    507: '[507]文件操作失败',
    508: '[508]创建线程事件等失败',
    509: '[509]创建directDraw失败',
    510: '[510]创建后端缓存失败',
    511: '[511]缓冲区满，输入流失败',
    512: '[512]创建音频设备失败',
    513: '[513]设置音量失败',
    514: '[514]只能在播放文件时才能使用此接口',
    515: '[515]只能在播放流时才能使用此接口',
    516: '[516]系统不支持，解码器只能工作在Pentium 3以上',
    517: '[517]没有文件头',
    518: '[518]解码器和编码器版本不对应',
    519: '[519]初始化解码器失败',
    520: '[520]文件太短或码流无法识别',
    521: '[521]初始化多媒体时钟失败',
    522: '[522]位拷贝失败',
    523: '[523]显示overlay失败',
    524: '[524]打开混合流文件失败',
    525: '[525]打开视频流文件失败',
    526: '[526]JPEG压缩错误',
    527: '[527]不支持该文件版本.',
    528: '[528]提取文件数据失败',
    581: '[581]类型不支持',
    600: '[600]没有错误',
    601: '[601]不支持',
    602: '[602]内存申请错误',
    603: '[603]参数错误',
    604: '[604]调用次序错误',
    605: '[605]未发现设备',
    606: '[606]不能打开设备',
    607: '[607]设备上下文出错',
    608: '[608]WAV文件出错',
    609: '[609]无效的WAV参数类型',
    610: '[610]编码失败',
    611: '[611]解码失败',
    612: '[612]播放失败',
    613: '[613]降噪失败',
    619: '[619]未知错误',
    678: '[678]预设的最小间隔错误.',
    679: '[679]预设分数错误',
    680: '[680]预设的带宽值无效',
    687: '[687]数据包太大',
    688: '[688]数据包长度错误',
    689: '[689]数据包版本错误',
    690: '[690]未知数据包',
    695: '[695]内存不足',
    696: '[696]Lib库没有初始化',
    697: '[697]没有找到会话',
    698: '[698]参数无效',
    699: '[699]Qos 错误',
    700: '[700]没有错误',
    834: '[834]校验密码错误',
    835: '[835]校验密码不能为空',
    836: '[836]当前无法标定',
    837: '[837]请先完成标定',
    838: '[838]Flash中全景标定为空',
    839: '[839]标定失败，请重新标定',
    840: '[840]规则线配置错误，请重新配置规则线，确保规则线位于红色区域内',
    843: '[843]超过人脸图片最大张数',
    844: '[844]图片数据识别失败',
    845: '[845]A<-1报警号已用于触发车辆抓拍',
    846: '[846]人脸库中数据库版本不匹配',
    847: '[847]人脸库数据错误',
    848: '[848]人脸数据PID无效',
    849: '[849]人脸库ID无效',
    850: '[850]超过人脸库最大个数',
    851: '[851]图片未识别到目标',
    852: '[852]子图建模失败',
    853: '[853]无对应智能分析引擎支持图片二次识别',
    854: '[854]无分析引擎资源',
    855: '[855]引擎使用率超负荷，已达100%',
    856: '[856]超过开启人体去误报最大通道个数',
    857: '[857]名称错误',
    858: '[858]名称已存在',
    859: '[859]人脸库导入图片中',
    864: '[864]图片格式错误',
    865: '[865]图片分辨率无效错误',
    866: '[866]图片过大',
    867: '[867]图片目标个数超过上限',
    920: '[920]输入信号源个数达到上限',
    921: '[921]输入通道正在使用',
    922: '[922]管理员已经登陆，操作失败',
    923: '[923]该用户已经登陆，操作失败',
    924: '[924]场景正在初始化，操作失败',
    925: '[925]底图大小不符',
    926: '[926]窗口正在执行其他操作，本次操作失败',
    927: '[927]信号源开窗个数达到上限',
    943: '[943]窗口大小超限',
    951: '[951]达到最大窗口重叠数',
    952: '[952]stream ID和通道号同时有效',
    953: '[953]设备无零通道',
    955: '[955]需要重定向（转码子系统使用）',
    956: '[956]流ID不存在',
    957: '[957]转码未启动',
    958: '[958]流ID数达到上限',
    959: '[959]工作模式不匹配',
    960: '[960]已工作在当前模式',
    961: '[961]设备正在处理中',
    962: '[962]正在被动转码',
    975: '[975]窗口位置错误',
    976: '[976]屏幕距离超限',
    984: '[984]操作失败，请先关闭窗口',
    985: '[985]超出轮巡解码能力限制',
    986: '[986]轮巡解码时间不支持',
    987: '[987]联动通道数超过上限',
    1000: '[1000]不支持能力节点获取',
    1001: '[1001]输出内存不足',
    1002: '[1002]无法找到对应的本地xml',
    1003: '[1003]加载本地xml出错',
    1004: '[1004]设备能力数据格式错误',
    1005: '[1005]能力集类型错误',
    1006: '[1006]XML能力节点格式错误',
    1007: '[1007]输入的能力XML节点值错误',
    1008: '[1008]XML版本不匹配',
    1101: '[1101]透明通道已打开，当前操作无法完成',
    1102: '[1102]设备正在升级',
    1103: '[1103]升级包类型不匹配',
    1104: '[1104]设备正在格式化',
    1105: '[1105]升级包版本不匹配',
    1106: '[1106]PT已被锁定',
    1111: '[1111]验证码不合法，请修改验证码',
    1112: '[1112]缺少验证码，请输入验证码',
    1113: '[1113]该IP地址已被禁止，不允许配置(设备支持的IP地址过滤功能)',
    1201: '[1201]正在搜索外接模块',
    1202: '[1202]正在注册外接模块',
    1203: '[1203]正在获取防区参数',
    1204: '[1204]正在获取触发器',
    1205: '[1205]系统处于布防状态',
    1206: '[1206]系统处于编程模式',
    1207: '[1207]系统处于步测模式',
    1208: '[1208]旁路状态',
    1209: '[1209]功能未使能',
    1210: '[1210]防区不支持该操作',
    1211: '[1211]模块地址不能被修改',
    1212: '[1212]模块未注册',
    1213: '[1213]公共子系统关联自身',
    1214: '[1214]超过公共子系统最大关联个数',
    1215: '[1215]子系统被其他公共子系统关联',
    1216: '[1216]防区处于故障状态',
    1217: '[1217]事件触发报警输出开启和事件触发报警输出关闭中有相同事件类型',
    1218: '[1218]防区处于报警状态',
    1219: '[1219]扩展总线短路',
    1220: '[1220]密码冲突，比如开锁密码和防劫持密码相同',
    1221: '[1221]探测器已被其他防区注册',
    1222: '[1222]探测器已被其他主机注册',
    1223: '[1223]探测器不在线',
    1224: '[1224]设备正在通话中',
    1225: '[1225]防区处于防拆状态',
    1226: '[1226]无线外设已被其他主机注册',
    1227: '[1227]无线外设已被添加',
    1228: '[1228]无线外设不在线',
    1229: '[1229]无线外设处于防拆状态',
    1357: '[1357]文件名称错误，为空或不合法',
    1358: '[1358]设备正在广播中',
    1400: '[1400]车道数超出能力',
    1401: '[1401]牌识区域过大',
    1402: '[1402]信号灯接入参数错误',
    1403: '[1403]车道线配置错误',
    1404: '[1404]停止线配置错误',
    1405: '[1405]左/右转分界线配置错误',
    1406: '[1406]叠加车道号重复',
    1407: '[1407]牌识多边形不符合要求',
    1408: '[1408]视频检测交通灯信号灯数目超出最大值',
    1409: '[1409]视频检测交通灯信号灯子灯数目不合法',
    1410: '[1410]视频检测交通灯输入信号灯框大小不合法',
    1411: '[1411]视频检测交通灯输入信号灯颜色不合法',
    1412: '[1412]视频检测交通灯输入灯方向属性不合法',
    1413: '[1413]IO口实际支持的能力不足',
    1414: '[1414]FTP端口号非法（端口号重复或者异常）',
    1415: '[1415]FTP目录名非法（启用多级目录，多级目录传值为空）',
    1416: '[1416]FTP上传类型非法（单ftp只支持全部/双ftp只支持卡口和违章）',
    1417: '[1417]配置参数时写FLASH失败',
    1418: '[1418]配置参数时读FLASH失败',
    1419: '[1419]FTP图片命名分隔符非法',
    1420: '[1420]FTP图片命名项非法（例如 分隔符）',
    1421: '[1421]牌识区域类型非法（矩形和多边形有效性校验）',
    1422: '[1422]抓拍次数非法（有效值是0～5）',
    1423: '[1423]线圈距离非法（有效值是0～2000ms）',
    1424: '[1424]线圈输入状态非法 （有效值）',
    1425: '[1425]测速组IO关联冲突',
    1426: '[1426]连拍间隔时间非法（0～6000ms）',
    1427: '[1427]标志限速值非法（大车标志限速不能大于小车标志限速）',
    1428: '[1428]图像配置翻转（配置交互影响）',
    1429: '[1429]关联车道数错误(重复 有效值校验1～99)',
    1430: '[1430]配置抓拍机触发模式非法',
    1431: '[1431]触发延时时间错误(2000ms)',
    1432: '[1432]超过最大485个数限制',
    1433: '[1433]雷达类型错误',
    1434: '[1434]雷达角度错误',
    1435: '[1435]雷达有效时间错误',
    1436: '[1436]雷达线性矫正参数错误',
    1437: '[1437]雷达常量矫正参数错误',
    1438: '[1438]录像参数无效（预录时间不超过10s）',
    1439: '[1439]视频检测信号灯配置信号灯个数，但是没有勾选信号灯方向和颜色的',
    1440: '[1440]视频检测信号灯配置信号灯个数，但是没有画检测区域',
    1441: '[1441]牌识参数省份参数的合法性',
    1442: '[1442]IO测速超时时间非法（有效值大于0）',
    1443: '[1443]ntp时区参数错误',
    1444: '[1444]ntp校时间隔错误',
    1445: '[1445]可配置网卡数目错误',
    1446: '[1446]默认路由错误',
    1447: '[1447]bonding网卡工作模式错误',
    1448: '[1448]slave网卡错误',
    1449: '[1449]Primary网卡错误',
    1450: '[1450]dhcp和pppoE不能同时启动',
    1451: '[1451]网络接口错误',
    1452: '[1452]MTU错误',
    1453: '[1453]子网掩码错误',
    1454: '[1454]IP地址不合法',
    1455: '[1455]多播地址不合法',
    1456: '[1456]网关不合法',
    1457: '[1457]DNS不合法',
    1458: '[1458]告警主机地址不合法',
    1459: '[1459]IP冲突',
    1460: '[1460]IP不支持同网段',
    1461: '[1461]端口错误',
    1462: '[1462]PPPOE不支持',
    1463: '[1463]域名不支持',
    1464: '[1464]未启用测速功能',
    1465: '[1465]IO状态错误',
    1466: '[1466]连拍间隔非法',
    1467: '[1467]备用模式错误',
    1468: '[1468]叠加车道号错误',
    1469: '[1469]线圈区域类型错误',
    1470: '[1470]触发区域参数错误',
    1471: '[1471]违章限速参数错误',
    1472: '[1472]车道关联协议类型错误',
    1473: '[1473]连拍间隔类型非法',
    1474: '[1474]连拍间隔距离非法',
    1475: '[1475]RS485关联类型非法',
    1476: '[1476]RS485关联车道号非法',
    1477: '[1477]车道号关联多个RS485口',
    1478: '[1478]视频检测信号灯配置信号灯个数，但是检测区域宽或高为0',
    1479: '[1479]不支持抓拍帧2D降噪',
    1480: '[1480]不支持的镜头类型',
    1481: '[1481]不支持的白平衡模式',
    1482: '[1482]IO口的有效性',
    1483: '[1483]信号灯检测器接入红/黄灯超限(16)',
    1484: '[1484]信号灯检测器接入红/黄灯冲突',
    1485: '[1485]直行触发线',
    1486: '[1486]待行区停止线',
    1487: '[1487]闯红灯触发线',
    1488: '[1488]IO输出口编号越界',
    1489: '[1489]IO输出口提前时间超限',
    1490: '[1490]IO输出口有效持续时间超限',
    1491: '[1491]IO输出口脉冲模式下倍频出错',
    1492: '[1492]IO输出口脉冲模式下占空比出错',
    1493: '[1493]以曝闪起效，工作方式不支持视频',
    1494: '[1494]车牌亮度自动使能闪光灯仅在车牌亮度补偿模式下起效',
    1495: '[1495]识别类型非法 车牌识别参数（如大车、小车、背向、正向、车标识别等）',
    1496: '[1496]牌识参数非法 牌识区域配置时判断出错',
    1497: '[1497]端口有冲突',
    1498: '[1498]IP不能设置为回环地址',
    1499: '[1499]压线灵敏度出错(视频电警模式下)',
    1500: '[1500]VQD诊断时间段冲突',
    1501: '[1501]VQD诊断计划不存在',
    1502: '[1502]VQD监控点不存在',
    1503: '[1503]VQD计划数已达上限',
    1504: '[1504]VQD任务数已达上限',
    1600: '[1600]抓拍模式为频闪时最大抓拍张数为2张(IVT模式下)',
    1601: '[1601]相同485口关联雷达类型冲突',
    1602: '[1602]车牌号为空',
    1603: '[1603]写入数据库失败',
    1604: '[1604]车牌有效时间错误',
    1605: '[1605]预录开始时间大于违法抓拍张数',
    1606: '[1606]触发规则线错误',
    1607: '[1607]左/右触发线不垂直',
    1608: '[1608]闪光灯闪烁模式错误',
    1609: '[1609]违章抓拍张数错误',
    1610: '[1610]违章检测类型错误',
    1611: '[1611]正背向触发线高度错误',
    1612: '[1612]混合模式下只支持机非人抓拍类型',
    1613: '[1613]小车标志限速大于限速值',
    1614: '[1614]大车标志限速大于限速值',
    1615: '[1615]大车标志限速大于小车标志限速值',
    1616: '[1616]大车限速值大于小车限速值',
    1617: '[1617]大车低速限速值大于小车低速限速值',
    1618: '[1618]小车限速大于异常高速值',
    1619: '[1619]大车限速大于异常高速值',
    1620: '[1620]停止线超过直行触发线',
    1900: '[1900]时间段重叠',
    1901: '[1901]假日计划重叠',
    1902: '[1902]卡号未排序',
    1903: '[1903]卡号不存在',
    1904: '[1904]卡号错误',
    1905: '[1905]防区处于布防状态(参数修改不允许)',
    1906: '[1906]防区不支持该操作',
    1907: '[1907]多门互锁和反潜回同时配置错误',
    1908: '[1908]卡已满（卡达到10W后返回）',
    1909: '[1909]假日组下载失败',
    1910: '[1910]就地控制器离线',
    1911: '[1911]就地控制器未添加',
    1912: '[1912]就地控制器已添加',
    1913: '[1913]与已添加的就地控制器门编号冲突',
    1914: '[1914]就地控制器通信失败',
    1915: '[1915]操作对象不存在',
    1916: '[1916]就地控制器超出设备最大能力（主控对就地数量有限制）',
    1917: '[1917]门超出设备最大能力',
    1918: '[1918]报警输入输出超出设备最大能力',
    1919: '[1919]就地控制器地址与类型不符',
    1920: '[1920]不支持一人多卡',
    1921: '[1921]删除的人脸不存在',
    1922: '[1922]与设备门特殊密码重复',
    1923: '[1923]与设备认证码重复',
    1924: '[1924]布防超过最大连接数',
    1925: '[1925]读卡器不支持按手指ID删除指纹',
    1926: '[1926]有效期参数配置范围有误',
    1950: '[1950]与门口机通信异常',
    1951: '[1951]未设置房间号',
    1952: '[1952]无呼叫',
    1953: '[1953]响铃',
    1954: '[1954]正在通话',
    1955: '[1955]智能锁密码错误',
    1956: '[1956]开关锁失败',
    1957: '[1957]开关锁超时',
    1958: '[1958]智能锁设备繁忙',
    1959: '[1959]远程开锁功能未打开',
    2100: '[2100]下载的文件不完整',
    2101: '[2101]该IPC已经存在',
    2102: '[2102]该通道已添加IPC',
    2103: '[2103]网络带宽能力不足',
    2104: '[2104]IPC的ip地址跟DVR的IP地址冲突',
    2105: '[2105]非法IP地址',
    2106: '[2106]非法的端口号',
    2107: '[2107]不在同一个局域网，无法设置安全问题或导出GUID文件',
    2108: '[2108]功能互斥',
    2109: '[2109]安全问题配置数量错误',
    2110: '[2110]人脸智能通道资源已用完',
    2111: '[2111]正在数据回迁',
    2116: '[2116]SMD编码资源不足',
    2117: '[2117]SMD解码资源不足',
    2118: '[2118]人脸库数据正在处理',
    2119: '[2119]设备和服务器之间的时间差异太大',
    2120: '[2120]已开启回放，不支持本功能',
    2121: '[2121]通道已开启SMD，不支持本功能',
    2122: '[2122]通道已开启人脸抓拍，不支持本功能',
    2123: '[2123]非法的电话号码',
    2124: '[2124]非法的证件号码',
    2125: '[2125]通道分辨率不支持',
    2126: '[2126]通道编码格式不支持',
    2127: '[2127]设备数少，不允许删除',
    2128: '[2128]该设备是集群主机，不允许删除',
    2129: '[2129]设备数达到上限，不允许增加',
    2130: '[2130]设备类型不一致',
    2131: '[2131]设备版本不一致',
    2132: '[2132]集群系统IP地址冲突：ipv4地址冲突、ipv6地址冲突',
    2133: '[2133]集群系统IP地址无效：ipv4非法、ipv6非法',
    2134: '[2134]集群系统端口冲突',
    2135: '[2135]集群系统端口非法',
    2136: '[2136]用户名或密码非法',
    2137: '[2137]存在相同设备',
    2138: '[2138]设备不存在',
    2139: '[2139]设备处于非集群模式',
    2140: '[2140]IP地址不在同一局域网，不同区域网不允许组网/扩容',
    2141: '[2141]抓包失败',
    2142: '[2142]正在抓包',
    2143: '[2143]安全帽检测资源不足',
    2144: '[2144]已开启视频摘要，不支持本功能',
    2146: '[2146]深度学习资源超限',
    2147: '[2147]交互口令错误',
    2148: '[2148]交互口令缺失',
    2149: '[2149]已开启人员密度检测，不支持本功能',
    2150: '[2150]IPC分辨率超限',
    2151: '[2151]IPC码率超限',
    2152: '[2152]无效的taskID',
    2153: '[2153]没有配置面板路智能',
    2181: '[2181]检测区域范围非法',
    2182: '[2182]通道抓图失败',
    3001: '[3001]设备当前状态不支持除冰功能（只在POE+、AC24V、DC12V供电下支持除冰功能）',
    3002: '[3002]测温功能总使能未开启(即NET_DVR_THERMOMETRY_BASICPARAM使能未开启)',
    3004: '[3004]全景地图和限位不可同时操作',
    3005: '[3005]SmartH264和ROI不可同时操作',
    3006: '[3006]规则数达到上限',
    3007: '[3007]激光以及除冰功能不可同时操作',
    3008: '[3008]请先关闭数据变倍功能或变倍限制设置为最小值',
}
class SADP_SAFE_CODE(Structure):
    _fields_ = [ \
        ("dwCodeSize", DWORD),
        ("szDeviceCode", c_char * 128),
        ("byRes", c_char*128),
    ]

######### sdk结构体 ############


class NET_DVR_IPADDR(Structure):
    pass
LPNET_DVR_IPADDR = POINTER(NET_DVR_IPADDR)
NET_DVR_IPADDR._fields_ = [
    # HCNetSDK.h 8351
    ('sIpV4', c_char * 16),
    ('byIPv6', BYTE * 128),
]

class NET_DVR_ANR_ARMING_HOST(Structure):
    pass
LPNET_DVR_ANR_ARMING_HOST = POINTER(NET_DVR_ANR_ARMING_HOST)
NET_DVR_ANR_ARMING_HOST._fields_ = [
    # HCNetSDK.h 8351
    ('sIpV4', c_char * 16),
    ('byIPv6', BYTE * 128),
]

class NET_DVR_CHANNELSTATE_V30(Structure):
    pass
LPNET_DVR_CHANNELSTATE_V30 = POINTER(NET_DVR_CHANNELSTATE_V30)
NET_DVR_CHANNELSTATE_V30._fields_ = [
    # HCNetSDK.h 10538
    ('byRecordStatic', BYTE),
    ('bySignalStatic', BYTE),
    ('byHardwareStatic', BYTE),
    ('byRes1', BYTE),
    ('dwBitRate', DWORD),
    ('dwLinkNum', DWORD),
    ('struClientIP', NET_DVR_IPADDR * 6),
    ('dwIPLinkNum', DWORD),
    ('byExceedMaxLink', BYTE),
    ('byRes', BYTE * 3),
    ('dwAllBitRate', DWORD),
    ('dwChannelNo', DWORD),
]

class NET_DVR_DISKSTATE(Structure):
    pass
NET_DVR_DISKSTATE._fields_ = [
    # HCNetSDK.h 10558
    ('dwVolume', DWORD),
    ('dwFreeSpace', DWORD),
    ('dwHardDiskStatic', DWORD),
]
LPNET_DVR_DISKSTATE = POINTER(NET_DVR_DISKSTATE)

class tagNET_DVR_WORKSTATE_V40(Structure):
    pass
tagNET_DVR_WORKSTATE_V40._fields_ = [
    # HCNetSDK.h 10561
    ('dwSize', DWORD),
    ('dwDeviceStatic', DWORD),
    ('struHardDiskStatic', NET_DVR_DISKSTATE * 33),
    ('struChanStatic', NET_DVR_CHANNELSTATE_V30 * 512),
    ('dwHasAlarmInStatic', DWORD * 4128),
    ('dwHasAlarmOutStatic', DWORD * 4128),
    ('dwLocalDisplay', DWORD),
    ('byAudioInChanStatus', BYTE * 2),
    ('byRes1', BYTE * 2),
    ('fHumidity', c_float),
    ('fTemperature', c_float),
    ('byRes', BYTE * 116),
]
NET_DVR_WORKSTATE_V40 = tagNET_DVR_WORKSTATE_V40
LPNET_DVR_WORKSTATE_V40 = POINTER(tagNET_DVR_WORKSTATE_V40)

class tagNET_DVR_GETWORKSTATE_COND(Structure):
    pass
tagNET_DVR_GETWORKSTATE_COND._fields_ = [
    # HCNetSDK.h 10577
    ('dwSize', DWORD),
    ('byFindHardByCond', BYTE),
    ('byFindChanByCond', BYTE),
    ('byRes1', BYTE * 2),
    ('dwFindHardStatus', DWORD * 33),
    ('dwFindChanNo', DWORD * 512),
    ('byRes', BYTE * 64),
]
NET_DVR_GETWORKSTATE_COND = tagNET_DVR_GETWORKSTATE_COND
LPNET_DVR_GETWORKSTATE_COND = POINTER(tagNET_DVR_GETWORKSTATE_COND)

class NET_DVR_DEVICEINFO_V30(Structure):
    _fields_ = [\
    ("sSerialNumber", BYTE * 48),
    ("byAlarmInPortNum", BYTE),
    ("byAlarmOutPortNum", BYTE),
    ("byDiskNum", BYTE),
    ("byDVRType", BYTE),
    ("byChanNum", BYTE),
    ("byStartChan", BYTE),
    ("byAudioChanNum", BYTE),
    ("byIPChanNum", BYTE),
    ("byZeroChanNum", BYTE),
    ("byMainProto", BYTE),
    ("bySubProto", BYTE),
    ("bySupport", BYTE),
    ("bySupport1", BYTE),
    ("bySupport2", BYTE),
    ("wDevType", WORD),
    ("bySupport3", BYTE),
    ("byMultiStreamProto", BYTE),
    ("byStartDChan", BYTE),
    ("byStartDTalkChan", BYTE),
    ("byHighDChanNum", BYTE),
    ("bySupport4", BYTE),
    ("byLanguageType", BYTE),
    ("byVoiceInChanNum", BYTE),
    ("byStartVoiceInChanNo", BYTE),
    ("byRes3[2]", BYTE),
    ("byMirrorChanNum", BYTE),
    ("wStartMirrorChanNo", WORD),
    ("byRes2", BYTE * 2)
    ]

class NET_DVR_DEVICEINFO_V40(Structure):
    _fields_ = [\
    ("struDeviceV30", NET_DVR_DEVICEINFO_V30),
    ("bySupportLock", BYTE),
    ("byRetryLoginTime", BYTE),
    ("byPasswordLevel", BYTE),
    ("byProxyType", BYTE),
    ("dwSurplusLockTime", DWORD),
    ("byCharEncodeType", BYTE),
    ("bySupportDev5", BYTE),
    ("bySupport", BYTE),
    ("byRes2", BYTE*253)
    ]

class NET_DVR_AEMODECFG(Structure):
    _fields_ = [\
    ("dwSize", DWORD),
    ("iIrisSet", c_int),
    ("iGainSet", c_int),
    ("iGainLimit", c_int),
    ("iExposureCompensate", c_int),
    ("byExposureModeSet", BYTE),
    ("byShutterSet", BYTE),
    ("byImageStabilizeLevel", BYTE),
    ("byCameraIrCorrect", BYTE),
    ("byHighSensitivity", BYTE),
    ("byInitializeLens", BYTE),
    ("byChromaSuppress", BYTE),
    ("byMaxShutterSet", BYTE),
    ("byMinShutterSet", BYTE),
    ("byMaxIrisSet", BYTE),
    ("byMinIrisSet", BYTE),
    ("byRes2", BYTE * 61)
    ]

class NET_DVR_LOCAL_SDK_PATH(Structure):
    _fields_ = [\
    ('sPath', c_char * 256),
    ("byRes", BYTE * 128)
    ]
    
class NET_CAPTURE_USER(Structure):
    _fields_ = [\
        ('iSuccess', c_int),
        ('sPath', c_char * 256),
        ("sMsg", c_char * 256),
        ("iPort", c_int),
        ("byRes", BYTE * 128)
    ]

class NET_DVR_PREVIEWINFO(Structure):
    _fields_ = [\
    ("lChannel", LONG),
    ("dwStreamType", DWORD),
    ("dwLinkMode", DWORD),
    ("hPlayWnd", HWND),
    ("bBlocked", c_int),
    ("bPassbackRecord", c_int),
    ("byPreviewMode", BYTE),
    ("byStreamID", BYTE * 32),
    ("byProtoType", BYTE),
    ("byRes1", BYTE),
    ("byVideoCodingType", BYTE),
    ("dwDisplayBufNum", DWORD),
    ("byNPQMode", BYTE),
    ("byRes", BYTE * 215)
    ]

class NET_DVR_JPEGPARA(Structure):
    _fields_ = [\
    ("wPicSize", WORD),
    ("wPicQuality", WORD),
    ]

class tagNET_DVR_STREAM_RECORD_STATUS(Structure):
    _fields_ = [\
    ('dwSize', DWORD),
    ('byRecord', BYTE),
    ('byOffLineRecord', BYTE),
    ('byRes1', BYTE * 2),
    ('dwRelatedHD', DWORD),
    ('byRes2', BYTE * 8),
    ]
NET_DVR_STREAM_RECORD_STATUS = tagNET_DVR_STREAM_RECORD_STATUS

class tagNET_DVR_STREAM_INFO(Structure):
    _fields_ = [\
    # HCNetSDK.h 8989
    ('dwSize', DWORD),
    ('byID', BYTE * 32),
    ('dwChannel', DWORD),
    ('byRes', BYTE * 32),
    ]
NET_DVR_STREAM_INFO = tagNET_DVR_STREAM_INFO
"""
stream_record_status = {
    0: u"not recording",
    1: u"recording",
    2: u"idle",
    3: u"no link",
    4: u"no video",
    5: u"no load",
    6: u"saving",
    7: u"backing",
    8: u"user or password error",
    9: u"no validation",
    10: u"saving and recording",
    11: u"backing and recording",
}
"""
#reverse_stream_record_status = reverse(stream_record_status)

audioTypeDic = {
    'G.711alaw': "G711_A",
    'G.711ulaw': 'G711_U',
    'AAC': 'AAC',
    'MP2L2': 'MP2L2',
    'G.726': 'G726_2',
    'G.722.1': 'G722_1',
    'PCM': 'PCM'
}
class NET_DVR_ATMFINDINFO(Structure):
    _fields_ = [\
    # HCNetSDK.h 19798
    ('byTransactionType', BYTE),
    ('byRes', BYTE * 3),
    ('dwTransationAmount', DWORD),
    ]
"""
LPNET_DVR_ATMFINDINFO = POINTER(tagNET_DVR_ATMFINDINFO)
NET_DVR_ATMFINDINFO = tagNET_DVR_ATMFINDINFO
"""

class NET_DVR_SPECIAL_FINDINFO_UNION(Union):
    _fields_ = [\
    # HCNetSDK.h 19805
    ('byLenth', BYTE * 8),
    ('struATMFindInfo', NET_DVR_ATMFINDINFO),
    ]
"""
NET_DVR_SPECIAL_FINDINFO_UNION = tagNET_DVR_SPECIAL_FINDINFO_UNION
"""
class NET_DVR_TIME(Structure):
    _fields_ = [\
    # HCNetSDK.h 4442
    ('dwYear', DWORD),
    ('dwMonth', DWORD),
    ('dwDay', DWORD),
    ('dwHour', DWORD),
    ('dwMinute', DWORD),
    ('dwSecond', DWORD),
    ]
"""
LPNET_DVR_TIME = POINTER(NET_DVR_TIME)
"""
class NET_DVR_FILECOND_V40(Structure):
    _fields_ = [\
    # HCNetSDK.h 19812
    ('lChannel', LONG),
    ('dwFileType', DWORD),
    ('dwIsLocked', DWORD),
    ('dwUseCardNo', DWORD),
    ('sCardNumber', BYTE * 32),
    ('struStartTime', NET_DVR_TIME),
    ('struStopTime', NET_DVR_TIME),
    ('byDrawFrame', BYTE),
    ('byFindType', BYTE),
    ('byQuickSearch', BYTE),
    ('bySpecialFindInfoType', BYTE),
    ('dwVolumeNum', DWORD),
    ('byWorkingDeviceGUID', BYTE * 16),
    ('uSpecialFindInfo', NET_DVR_SPECIAL_FINDINFO_UNION),
    ('byStreamType', BYTE),
    ('byAudioFile', BYTE),
    ('byRes2', BYTE * 30),
    ]
"""
NET_DVR_FILECOND_V40 = tagNET_DVR_FILECOND_V40
"""
class NET_DVR_FINDDATA_V40(Structure):
    _fields_ = [\
    # HCNetSDK.h 8087
    ('sFileName', c_char * 100),
    ('struStartTime', NET_DVR_TIME),
    ('struStopTime', NET_DVR_TIME),
    ('dwFileSize', DWORD),
    ('sCardNum', c_char * 32),
    ('byLocked', BYTE),
    ('byFileType', BYTE),
    ('byQuickSearch', BYTE),
    ('byRes', BYTE),
    ('dwFileIndex', DWORD),
    ('byStreamType', BYTE),
    ('byRes1', BYTE * 127),
    ]
"""
LPNET_DVR_FINDDATA_V40 = POINTER(NET_DVR_FINDDATA_V40)
"""
class tagNET_DVR_SECURITY_CFG(Structure):
    _fields_ = [\
    ("dwSize", DWORD),
    ("byCommuMode", BYTE),
    ("byRes1", BYTE * 2),
    ("byWebAuthentication", BYTE),
    ("byRtspAuthentication", BYTE),
    ("byTelnetServer", BYTE),
    ("bySSHServer", BYTE),
    ("byIllegalLoginLock", BYTE),
    ("byStreamEncryption", BYTE),
    ("byAntiAttack", BYTE),
    ("byRes", BYTE * 26),
    ]
NET_DVR_SECURITY_CFG = tagNET_DVR_SECURITY_CFG
LPNET_DVR_SECURITY_CFG = POINTER(tagNET_DVR_SECURITY_CFG)

class NET_DVR_COMPRESSION_INFO_V30(Structure):
    _fields_ = [\
    ("byStreamType", BYTE),
    ("byResolution", BYTE),
    ("byBitrateType", BYTE),
    ("byPicQuality", BYTE),
    ("dwVideoBitrate", DWORD),
    ("dwVideoFrameRate", DWORD),
    ("wIntervalFrameI", WORD),
    ("byIntervalBPFrame", BYTE),
    ("byres1", BYTE),
    ("byVideoEncType", BYTE),
    ("byAudioEncType", BYTE),
    ("byVideoEncComplexity", BYTE),
    ("byEnableSvc", BYTE),
    ("byFormatType", BYTE),
    ("byAudioBitRate", BYTE),
    ("bySteamSmooth", BYTE),
    ("byAudioSamplingRate", BYTE),
    ("bySmartCodec", BYTE),
    ("byDepthMapEnable", BYTE),
    ("wAverageVideoBitrate", WORD),
    ]

class NET_DVR_COMPRESSIONCFG_V30(Structure):
    _fields_ = [\
    ("dwSize", DWORD),
    ("struNormHighRecordPara", NET_DVR_COMPRESSION_INFO_V30),
    ("struRes", NET_DVR_COMPRESSION_INFO_V30),
    ("struEventRecordPara", NET_DVR_COMPRESSION_INFO_V30),
    ("struNetPara", NET_DVR_COMPRESSION_INFO_V30),
    ]

class NET_DVR_NTPPARA(Structure):
    _fields_ = [\
    ("sNTPServer", BYTE*64),
    ("wInterval", WORD),
    ("byEnableNTP", BYTE),
    ("cTimeDifferenceH", c_char),
    ("cTimeDifferenceM", c_char),
    ("res1", BYTE),
    ("wNtpPort", WORD),
    ("res2", BYTE*8),
    ]

class NET_DVR_DISKSTATE(Structure):
    _fields_ = [\
    ('dwVolume', DWORD),
    ('dwFreeSpace', DWORD),
    ('dwHardDiskStatic', DWORD),
    ]
class tagNET_DVR_IPADDR(Structure):
    _fields_ = [\
    ('sIpV4', c_char * 16),
    ('byIPv6', BYTE * 128),
    ]
LPNET_DVR_IPADDR = POINTER(tagNET_DVR_IPADDR)
NET_DVR_IPADDR = tagNET_DVR_IPADDR
class NET_DVR_CHANNELSTATE_V30(Structure):
    _fields_ = [\
    ('byRecordStatic', BYTE),
    ('bySignalStatic', BYTE),
    ('byHardwareStatic', BYTE),
    ('byRes1', BYTE),
    ('dwBitRate', DWORD),
    ('dwLinkNum', DWORD),
    ('struClientIP', NET_DVR_IPADDR * 6),
    ('dwIPLinkNum', DWORD),
    ('byExceedMaxLink', BYTE),
    ('byRes', BYTE * 3),
    ('dwAllBitRate', DWORD),
    ('dwChannelNo', DWORD),
    ]

class NET_DVR_WORKSTATE_V30(Structure):
    _fields_ = [\
    # HCNetSDK.h 6464
    ('dwDeviceStatic', DWORD),
    ('struHardDiskStatic', NET_DVR_DISKSTATE * 33),
    ('struChanStatic', NET_DVR_CHANNELSTATE_V30 * 64),
    ('byAlarmInStatic', BYTE * 160),
    ('byAlarmOutStatic', BYTE * 96),
    ('dwLocalDisplay', DWORD),
    ('byAudioChanStatus', BYTE * 2),
    ('byRes', BYTE * 10),
    ]


class tagNET_DVR_SETUPALARM_PARAM(Structure):
    pass
tagNET_DVR_SETUPALARM_PARAM._fields_ = [
    # HCNetSDK.h 30661
    ('dwSize', DWORD),
    ('byLevel', BYTE),
    ('byAlarmInfoType', BYTE),
    ('byRetAlarmTypeV40', BYTE),
    ('byRetDevInfoVersion', BYTE),
    ('byRetVQDAlarmType', BYTE),
    ('byFaceAlarmDetection', BYTE),
    ('bySupport', BYTE),
    ('byBrokenNetHttp', BYTE),
    ('wTaskNo', WORD),
    ('byDeployType', BYTE),
    ('bySubScription', BYTE),    # 移动侦测人车分类传图
    ('byRes1', BYTE * 2),
    ('byAlarmTypeURL', BYTE),
    ('byCustomCtrl', BYTE),
]
LPNET_DVR_SETUPALARM_PARAM = POINTER(tagNET_DVR_SETUPALARM_PARAM)
NET_DVR_SETUPALARM_PARAM = tagNET_DVR_SETUPALARM_PARAM
# HCNetSDK.h 30694
class tagNET_DVR_SETUPALARM_PARAM_V50(Structure):
    pass
tagNET_DVR_SETUPALARM_PARAM_V50._fields_ = [
    # HCNetSDK.h 30694
    ('dwSize', DWORD),
    ('byLevel', BYTE),
    ('byAlarmInfoType', BYTE),
    ('byRetAlarmTypeV40', BYTE),
    ('byRetDevInfoVersion', BYTE),
    ('byRetVQDAlarmType', BYTE),
    ('byFaceAlarmDetection', BYTE),
    ('bySupport', BYTE),
    ('byBrokenNetHttp', BYTE),
    ('wTaskNo', WORD),
    ('byDeployType', BYTE),
    ('bySubScription', BYTE),
    ('byBrokenNetHttpV60', BYTE),
    ('byRes1', BYTE),
    ('byAlarmTypeURL', BYTE),
    ('byCustomCtrl', BYTE),
    ('byRes4', BYTE * 128),
]
NET_DVR_SETUPALARM_PARAM_V50 = tagNET_DVR_SETUPALARM_PARAM_V50
LPNET_DVR_SETUPALARM_PARAM_V50 = POINTER(tagNET_DVR_SETUPALARM_PARAM_V50)

class tagNET_DVR_LOCAL_GENERAL_CFG(Structure):
    pass
tagNET_DVR_LOCAL_GENERAL_CFG._fields_ = [
    ('byExceptionCbDirectly', BYTE),
    ('byNotSplitRecordFile', BYTE),
    ('byResumeUpgradeEnable', BYTE),
    ('byAlarmJsonPictureSeparate', BYTE),
    ('byRes', BYTE * 4),
    ('i64FileSize', UINT64),
    ('dwResumeUpgradeTimeout', DWORD),
    ('byAlarmReconnectMode', BYTE),
    ('byStdXmlBufferSize', BYTE),
    ('byMultiplexing', BYTE),
    ('byFastUpgrade', BYTE),
    ('byRes1', BYTE * 232),
]
NET_DVR_LOCAL_GENERAL_CFG = tagNET_DVR_LOCAL_GENERAL_CFG
LPNET_DVR_LOCAL_GENERAL_CFG = POINTER(tagNET_DVR_LOCAL_GENERAL_CFG)

class NET_DVR_ALARMER(Structure):
    pass
LPNET_DVR_ALARMER = POINTER(NET_DVR_ALARMER)
NET_DVR_ALARMER._fields_ = [
    # HCNetSDK.h 12310
    ('byUserIDValid', BYTE),
    ('bySerialValid', BYTE),
    ('byVersionValid', BYTE),
    ('byDeviceNameValid', BYTE),
    ('byMacAddrValid', BYTE),
    ('byLinkPortValid', BYTE),
    ('byDeviceIPValid', BYTE),
    ('bySocketIPValid', BYTE),
    ('lUserID', LONG),
    ('sSerialNumber', BYTE * 48),
    ('dwDeviceVersion', DWORD),
    ('sDeviceName', c_char * 32),
    ('byMacAddr', BYTE * 6),
    ('wLinkPort', WORD),
    ('sDeviceIP', c_char * 128),
    ('sSocketIP', c_char * 128),
    ('byIpProtocol', BYTE),
    ('byRes1', BYTE * 2),
    ('bJSONBroken', BYTE),
    ('wSocketPort', WORD),
    ('byRes2', BYTE * 6),
]

class tagNET_DVR_DATE_(Structure):
    _fields_ = [\
    # HCNetSDK.h 34405
    ('wYear', WORD),
    ('byMonth', BYTE),
    ('byDay', BYTE),
    ]
NET_DVR_DATE = tagNET_DVR_DATE_
class tagNET_DVR_ID_CARD_INFO(Structure):
    _fields_ = [\
    # HCNetSDK.h 41880
    ('dwSize', DWORD),
    ('byName', BYTE * 128),
    ('struBirth', NET_DVR_DATE),
    ('byAddr', BYTE * 280),
    ('byIDNum', BYTE * 32),
    ('byIssuingAuthority', BYTE * 128),
    ('struStartDate', NET_DVR_DATE),
    ('struEndDate', NET_DVR_DATE),
    ('byTermOfValidity', BYTE),
    ('bySex', BYTE),
    ('byNation', BYTE),
    ('byRes', BYTE * 101),
    ]
NET_DVR_ID_CARD_INFO = tagNET_DVR_ID_CARD_INFO
class tagNET_DVR_TIME_V30(Structure):
    pass
tagNET_DVR_TIME_V30._fields_ = [
    # HCNetSDK.h 8904
    ('wYear', WORD),
    ('byMonth', BYTE),
    ('byDay', BYTE),
    ('byHour', BYTE),
    ('byMinute', BYTE),
    ('bySecond', BYTE),
    ('byISO8601', BYTE),
    ('wMilliSec', WORD),
    ('cTimeDifferenceH', c_char),
    ('cTimeDifferenceM', c_char),
]
NET_DVR_TIME_V30 = tagNET_DVR_TIME_V30
LPNET_DVR_TIME_V30 = POINTER(tagNET_DVR_TIME_V30)
class tagNET_DVR_ID_CARD_INFO_ALARM(Structure):
    pass
tagNET_DVR_ID_CARD_INFO_ALARM._fields_ = [
    # HCNetSDK.h 45207
    ('dwSize', DWORD),
    ('struIDCardCfg', NET_DVR_ID_CARD_INFO),
    ('dwMajor', DWORD),
    ('dwMinor', DWORD),
    ('struSwipeTime', NET_DVR_TIME_V30),
    ('byNetUser', BYTE * 16),
    ('struRemoteHostAddr', NET_DVR_IPADDR),
    ('dwCardReaderNo', DWORD),
    ('dwDoorNo', DWORD),
    ('dwPicDataLen', DWORD),
    ('pPicData', STRING),
    ('byCardType', BYTE),
    ('byDeviceNo', BYTE),
    ('byRes2', BYTE * 2),
    ('dwFingerPrintDataLen', DWORD),
    ('pFingerPrintData', STRING),
    ('dwCapturePicDataLen', DWORD),
    ('pCapturePicData', STRING),
    ('byRes', BYTE * 188),
]
NET_DVR_ID_CARD_INFO_ALARM = tagNET_DVR_ID_CARD_INFO_ALARM
LPNET_DVR_ID_CARD_INFO_ALARM = POINTER(tagNET_DVR_ID_CARD_INFO_ALARM)
class NET_DVR_ALARMINFO_V30(Structure):
    _fields_ = [\
    # HCNetSDK.h 5594
    ('dwAlarmType', DWORD),
    ('dwAlarmInputNumber', DWORD),
    ('byAlarmOutputNumber', BYTE * 96),
    ('byAlarmRelateChannel', BYTE * 64),
    ('byChannel', BYTE * 64),
    ('byDiskNumber', BYTE * 33),
    ]
LPNET_DVR_ALARMINFO_V30 = POINTER(NET_DVR_ALARMINFO_V30)
#报警类型
AlarmInfoType_map = {
    0: 'Signal Alarm',                              # 信号量报警
    1: 'Hard Disk Full',                            # 硬盘满
    2: 'Video Signal Loss',                         # 信号丢失
    3: 'Motion Detection',                          # 移动侦测
    4: 'Hard Disk Unformatted',                     # 硬盘未格式化
    5: 'Hard Disk Error',                           # 读写硬盘出错
    6: 'Video Tampering',                           # 遮挡报警
    7: 'Video I/O Standard Mismatch',               # 制式不匹配
    8: 'Illegal Access',                            # 非法访问
    9: 'Video Signal Abnormal',                     # 视频信号异常
    10: 'Recording Abnormal',                       # 录像/抓图异常
    11: 'Intelligent Scene Changed',                # 智能场景变化
    12: 'Raid Abnormal',                            # 阵列异常
    13: 'Camera/Recording Resolution mismatch',     # 前端/录像分辨率不匹配
    15: 'Intelligent Detection',                    # 智能侦测
}
# 智能图片类型
Intelligent_Picture_Type = {
    0: "NormalPicture",
    1: "ContrastPicture",
}
# 行为分析事件类型映射
vca_event_type_map = {
    0x1: 'VCA_TRAVERSE_PLANE',  # 穿越警戒面
    0x2: 'VCA_ENTER_AREA',  # 目标进入区域,支持区域规则
    0x4: 'VCA_EXIT_AREA',  # 目标离开区域,支持区域规则
    0x8: 'VCA_INTRUSION',  # 周界入侵,支持区域规则
    0x10: 'VCA_LOITER',  # 徘徊,支持区域规则
    0x20: 'VCA_LEFT_TAKE',  # 物品遗留拿取,支持区域规则
    0x40: 'VCA_PARKING',  # 停车,支持区域规则
    0x80: 'VCA_RUN',  # 快速移动,支持区域规则
    0x100: 'VCA_HIGH_DENSITY',  # 区域内人员聚集,支持区域规则
    0x200: 'VCA_VIOLENT_MOTION',  # 剧烈运动检测
    0x400: 'VCA_REACH_HIGHT',  # 攀高检测
    0x800: 'VCA_GET_UP',  # 起身检测
    0x1000: 'VCA_LEFT',  # 物品遗留
    0x2000: 'VCA_TAKE',  # 物品拿取
    0x4000: 'VCA_LEAVE_POSITION',  # 离岗
    0x8000: 'VCA_TRAIL',  # 尾随
    0x80000: 'VCA_FALL_DOWN',  # 倒地检测
    0x100000: 'VCA_AUDIO_ABNORMAL',  # 声强突变检测
    0x200000: 'VCA_ADV_REACH_HEIGHT',  # 折线攀高
    0x400000: 'VCA_TOILET_TARRY',  # 如厕超时
    0x800000: 'VCA_YARD_TARRY',  # 放风场滞留
    0x10000000: 'VCA_HUMAN_ENTER',  # 人靠近ATM， 只在ATM_PANEL模式下支持
    0x20000000: 'VCA_OVER_TIME',  # 操作超时， 只在ATM_PANEL模式下支持
    0x40000000: 'VCA_STICK_UP',  # 贴纸条,支持区域规则
    0x80000000: 'VCA_INSTALL_SCANNER',  # 安装读卡器,支持区域规则
}
# 行为分析事件类型扩展映射
vca_event_type_map_ex = {
    0: 'Undefined',
    1: 'VCA_TRAVERSE_PLANE',  # 穿越警戒面
    2: 'VCA_ENTER_AREA',  # 目标进入区域,支持区域规则
    3: 'VCA_EXIT_AREA',  # 目标离开区域,支持区域规则
    4: 'VCA_INTRUSION',  # 周界入侵,支持区域规则
    5: 'VCA_LOITER',  # 徘徊,支持区域规则
    6: 'VCA_LEFT_TAKE',  # 物品遗留拿取,支持区域规则
    7: 'VCA_PARKING',  # 停车,支持区域规则
    8: 'VCA_RUN',  # 快速移动,支持区域规则
    9: 'VCA_HIGH_DENSITY',  # 区域内人员聚集,支持区域规则
    10: 'VCA_VIOLENT_MOTION',  # 剧烈运动检测
    11: 'VCA_REACH_HIGHT',  # 攀高检测
    12: 'VCA_GET_UP',  # 起身检测
    13: 'VCA_LEFT',  # 物品遗留
    14: 'VCA_TAKE',  # 物品拿取
    15: 'VCA_LEAVE_POSITION',  # 离岗
    16: 'VCA_TRAIL',  # 尾随
    17: 'VCA_KEY_PERSON_GET_UP',  # 重点人员起身检测
    18: 'VCA_EVENT_STANDUP',  # 起立检测
    20: 'VCA_FALL_DOWN',  # 倒地检测
    21: 'VCA_AUDIO_ABNORMAL',  # 声强突变检测
    22: 'VCA_ADV_REACH_HEIGHT',  # 折线攀高
    23: 'VCA_TOILET_TARRY',  # 如厕超时
    24: 'VCA_YARD_TARRY',  # 放风场滞留
    25: 'VCA_ADV_TRAVERSE_PLANE',  # 折线警戒面
    29: 'VCA_HUMAN_ENTER',  # 人靠近ATM， 只在ATM_PANEL模式下支持
    30: 'VCA_OVER_TIME',  # 操作超时， 只在ATM_PANEL模式下支持
    31: 'VCA_STICK_UP',  # 贴纸条,支持区域规则
    32: 'VCA_INSTALL_SCANNER',  # 安装读卡器,支持区域规则
    35: 'VCA_EVENT_PEOPLENUM_CHANGE',  # 人数变化事件
    36: 'VCA_EVENT_SPACING_CHANGE',  # 间距变化事件
    37: 'VCA_EVENT_COMBINED_RULE',   # 组合规则事件
    45: 'VCA_EVENT_DURATION',    # 持续报警
}

class NET_DVR_ETHERNET_V30(Structure):
    pass
LPNET_DVR_ETHERNET_V30 = POINTER(NET_DVR_ETHERNET_V30)
NET_DVR_ETHERNET_V30._fields_ = [
    # HCNetSDK.h 8373
    ('struDVRIP', NET_DVR_IPADDR),
    ('struDVRIPMask', NET_DVR_IPADDR),
    ('dwNetInterface', DWORD),
    ('wDVRPort', WORD),
    ('wMTU', WORD),
    ('byMACAddr', BYTE * 6),
    ('byEthernetPortNo', BYTE),
    ('byRes', BYTE * 1),
]

class NET_DVR_PPPOECFG(Structure):
    pass
NET_DVR_PPPOECFG._fields_ = [
    # HCNetSDK.h 8394
    ('dwPPPOE', DWORD),
    ('sPPPoEUser', BYTE * 32),
    ('sPPPoEPassword', c_char * 16),
    ('struPPPoEIP', NET_DVR_IPADDR),
]
LPNET_DVR_PPPOECFG = POINTER(NET_DVR_PPPOECFG)

class NET_DVR_NETCFG_V30(Structure):
    pass
NET_DVR_NETCFG_V30._fields_ = [
    # HCNetSDK.h 8419
    ('dwSize', DWORD),
    ('struEtherNet', NET_DVR_ETHERNET_V30 * 2),
    ('struRes1', NET_DVR_IPADDR * 2),
    ('struAlarmHostIpAddr', NET_DVR_IPADDR),
    ('byRes2', BYTE * 4),
    ('wAlarmHostIpPort', WORD),
    ('byUseDhcp', BYTE),
    ('byIPv6Mode', BYTE),
    ('struDnsServer1IpAddr', NET_DVR_IPADDR),
    ('struDnsServer2IpAddr', NET_DVR_IPADDR),
    ('byIpResolver', BYTE * 64),
    ('wIpResolverPort', WORD),
    ('wHttpPortNo', WORD),
    ('struMulticastIpAddr', NET_DVR_IPADDR),
    ('struGatewayIpAddr', NET_DVR_IPADDR),
    ('struPPPoE', NET_DVR_PPPOECFG),
    ('byEnablePrivateMulticastDiscovery', BYTE),
    ('byEnableOnvifMulticastDiscovery', BYTE),
    ('byEnableDNS', BYTE),
    ('byRes', BYTE * 61),
]
LPNET_DVR_NETCFG_V30 = POINTER(NET_DVR_NETCFG_V30)

_VCA_EVENT_TYPE_ = c_int # enum
VCA_EVENT_TYPE = _VCA_EVENT_TYPE_
class tagNET_VCA_POINT(Structure):
    _fields_ = [
    # HCNetSDK.h 8457
    ('fX', c_float),
    ('fY', c_float),
    ]
LPNET_VCA_POINT = POINTER(tagNET_VCA_POINT)
NET_VCA_POINT = tagNET_VCA_POINT
class tagNET_VCA_LINE(Structure):
    _fields_ = [
    # HCNetSDK.h 8554
    ('struStart', NET_VCA_POINT),
    ('struEnd', NET_VCA_POINT),
    ]
LPNET_VCA_LINE = POINTER(tagNET_VCA_LINE)
NET_VCA_LINE = tagNET_VCA_LINE
_VCA_CROSS_DIRECTION_ = c_int # enum
VCA_CROSS_DIRECTION = _VCA_CROSS_DIRECTION_
class tagNET_VCA_TRAVERSE_PLANE(Structure):
    _fields_ = [
    # HCNetSDK.h 8568
    ('struPlaneBottom', NET_VCA_LINE),
    ('dwCrossDirection', VCA_CROSS_DIRECTION),
    ('bySensitivity', BYTE),
    ('byPlaneHeight', BYTE),
    ('byDetectionTarget', BYTE),
    ('byRes2', BYTE * 37),
    ]
NET_VCA_TRAVERSE_PLANE = tagNET_VCA_TRAVERSE_PLANE
LPNET_VCA_TRAVERSE_PLANE = POINTER(tagNET_VCA_TRAVERSE_PLANE)
class tagNET_VCA_POLYGON(Structure):
    _fields_ = [
    # HCNetSDK.h 8561
    ('dwPointNum', DWORD),
    ('struPos', NET_VCA_POINT * 10),
    ]
NET_VCA_POLYGON = tagNET_VCA_POLYGON
LPNET_VCA_POLYGON = POINTER(tagNET_VCA_POLYGON)
class tagNET_VCA_AREA(Structure):
    _fields_ = [
    # HCNetSDK.h 8579
    ('struRegion', NET_VCA_POLYGON),
    ('bySensitivity', BYTE),
    ('byDetectionTarget', BYTE),
    ('byRes', BYTE * 6),
    ]
NET_VCA_AREA = tagNET_VCA_AREA
LPNET_VCA_AREA = POINTER(tagNET_VCA_AREA)
class tagNET_VCA_INTRUSION(Structure):
    _fields_ = [
    # HCNetSDK.h 8589
    ('struRegion', NET_VCA_POLYGON),
    ('wDuration', WORD),
    ('bySensitivity', BYTE),
    ('byRate', BYTE),
    ('byDetectionTarget', BYTE),
    ('byRes', BYTE * 3),
    ]
LPNET_VCA_INTRUSION = POINTER(tagNET_VCA_INTRUSION)
NET_VCA_INTRUSION = tagNET_VCA_INTRUSION
class tagNET_VCA_LOITER(Structure):
    _fields_ = [
    # HCNetSDK.h 8600
    ('struRegion', NET_VCA_POLYGON),
    ('wDuration', WORD),
    ('bySensitivity', BYTE),
    ('byRes', BYTE * 5),
    ]
NET_VCA_LOITER = tagNET_VCA_LOITER
LPNET_VCA_LOITER = POINTER(tagNET_VCA_LOITER)
class tagNET_VCA_TAKE_LEFT(Structure):
    _fields_ = [
    # HCNetSDK.h 8609
    ('struRegion', NET_VCA_POLYGON),
    ('wDuration', WORD),
    ('bySensitivity', BYTE),
    ('byRes', BYTE * 5),
    ]
NET_VCA_TAKE_LEFT = tagNET_VCA_TAKE_LEFT
LPNET_VCA_TAKE_LEFT = POINTER(tagNET_VCA_TAKE_LEFT)
class tagNET_VCA_PARKING(Structure):
    _fields_ = [
    # HCNetSDK.h 8618
    ('struRegion', NET_VCA_POLYGON),
    ('wDuration', WORD),
    ('bySensitivity', BYTE),
    ('byRes', BYTE * 5),
    ]
LPNET_VCA_PARKING = POINTER(tagNET_VCA_PARKING)
NET_VCA_PARKING = tagNET_VCA_PARKING
class tagNET_VCA_RUN(Structure):
    _fields_ = [
    # HCNetSDK.h 8627
    ('struRegion', NET_VCA_POLYGON),
    ('fRunDistance', c_float),
    ('bySensitivity', BYTE),
    ('byMode', BYTE),
    ('byDetectionTarget', BYTE),
    ('byRes', BYTE),
    ]
LPNET_VCA_RUN = POINTER(tagNET_VCA_RUN)
NET_VCA_RUN = tagNET_VCA_RUN
class tagNET_VCA_HIGH_DENSITY(Structure):
    _fields_ = [
    # HCNetSDK.h 8638
    ('struRegion', NET_VCA_POLYGON),
    ('fDensity', c_float),
    ('bySensitivity', BYTE),
    ('byRes', BYTE),
    ('wDuration', WORD),
    ]
LPNET_VCA_HIGH_DENSITY = POINTER(tagNET_VCA_HIGH_DENSITY)
NET_VCA_HIGH_DENSITY = tagNET_VCA_HIGH_DENSITY
class tagNET_VCA_VIOLENT_MOTION(Structure):
    _fields_ = [
    # HCNetSDK.h 8648
    ('struRegion', NET_VCA_POLYGON),
    ('wDuration', WORD),
    ('bySensitivity', BYTE),
    ('byMode', BYTE),
    ('byRes', BYTE * 4),
    ]
LPNET_VCA_VIOLENT_MOTION = POINTER(tagNET_VCA_VIOLENT_MOTION)
NET_VCA_VIOLENT_MOTION = tagNET_VCA_VIOLENT_MOTION
class tagNET_VCA_REACH_HIGHT(Structure):
    _fields_ = [
    # HCNetSDK.h 8658
    ('struVcaLine', NET_VCA_LINE),
    ('wDuration', WORD),
    ('byRes', BYTE * 6),
    ]
NET_VCA_REACH_HIGHT = tagNET_VCA_REACH_HIGHT
LPNET_VCA_REACH_HIGHT = POINTER(tagNET_VCA_REACH_HIGHT)
class tagNET_VCA_GET_UP(Structure):
    _fields_ = [
    # HCNetSDK.h 8666
    ('struRegion', NET_VCA_POLYGON),
    ('wDuration', WORD),
    ('byMode', BYTE),
    ('bySensitivity', BYTE),
    ('byRes', BYTE * 4),
    ]
NET_VCA_GET_UP = tagNET_VCA_GET_UP
LPNET_VCA_GET_UP = POINTER(tagNET_VCA_GET_UP)
# HCNetSDK.h 8676
class tagNET_VCA_LEFT(Structure):
    _fields_ = [
    # HCNetSDK.h 8676
    ('struRegion', NET_VCA_POLYGON),
    ('wDuration', WORD),
    ('bySensitivity', BYTE),
    ('byRes', BYTE * 5),
    ]
LPNET_VCA_LEFT = POINTER(tagNET_VCA_LEFT)
NET_VCA_LEFT = tagNET_VCA_LEFT
# HCNetSDK.h 8685
class tagNET_VCA_TAKE(Structure):
    _fields_ = [
    # HCNetSDK.h 8685
    ('struRegion', NET_VCA_POLYGON),
    ('wDuration', WORD),
    ('bySensitivity', BYTE),
    ('byRes', BYTE * 5),
    ]
NET_VCA_TAKE = tagNET_VCA_TAKE
LPNET_VCA_TAKE = POINTER(tagNET_VCA_TAKE)
# HCNetSDK.h 8693
class tagNET_VCA_OVER_TIME(Structure):
    _fields_ = [
    # HCNetSDK.h 8693
    ('struRegion', NET_VCA_POLYGON),
    ('wDuration', WORD),
    ('byRes', BYTE * 6),
    ]
NET_VCA_OVER_TIME = tagNET_VCA_OVER_TIME
LPNET_VCA_OVER_TIME = POINTER(tagNET_VCA_OVER_TIME)
# HCNetSDK.h 8700
class tagNET_VCA_HUMAN_ENTER(Structure):
    _fields_ = [
    # HCNetSDK.h 8700
    ('dwRes', DWORD * 23),
    ]
NET_VCA_HUMAN_ENTER = tagNET_VCA_HUMAN_ENTER
LPNET_VCA_HUMAN_ENTER = POINTER(tagNET_VCA_HUMAN_ENTER)
# HCNetSDK.h 8706
class tagNET_VCA_STICK_UP(Structure):
    _fields_ = [
    # HCNetSDK.h 8706
    ('struRegion', NET_VCA_POLYGON),
    ('wDuration', WORD),
    ('bySensitivity', BYTE),
    ('byRes', BYTE * 5),
    ]
NET_VCA_STICK_UP = tagNET_VCA_STICK_UP
LPNET_VCA_STICK_UP = POINTER(tagNET_VCA_STICK_UP)
# HCNetSDK.h 8715
class tagNET_VCA_SCANNER(Structure):
    _fields_ = [
    # HCNetSDK.h 8715
    ('struRegion', NET_VCA_POLYGON),
    ('wDuration', WORD),
    ('bySensitivity', BYTE),
    ('byRes', BYTE * 5),
    ]
NET_VCA_SCANNER = tagNET_VCA_SCANNER
LPNET_VCA_SCANNER = POINTER(tagNET_VCA_SCANNER)
# HCNetSDK.h 8724
class tagNET_VCA_LEAVE_POSITION(Structure):
    _fields_ = [
    # HCNetSDK.h 8724
    ('struRegion', NET_VCA_POLYGON),
    ('wLeaveDelay', WORD),
    ('wStaticDelay', WORD),
    ('byMode', BYTE),
    ('byPersonType', BYTE),
    ('byRes', BYTE * 2),
    ]
LPNET_VCA_LEAVE_POSITION = POINTER(tagNET_VCA_LEAVE_POSITION)
NET_VCA_LEAVE_POSITION = tagNET_VCA_LEAVE_POSITION
# HCNetSDK.h 8735
class tagNET_VCA_TRAIL(Structure):
    _fields_ = [
    # HCNetSDK.h 8735
    ('struRegion', NET_VCA_POLYGON),
    ('wRes', WORD),
    ('bySensitivity', BYTE),
    ('byRes', BYTE * 5),
    ]
LPNET_VCA_TRAIL = POINTER(tagNET_VCA_TRAIL)
NET_VCA_TRAIL = tagNET_VCA_TRAIL
# HCNetSDK.h 8744
class tagNET_VCA_FALL_DOWN(Structure):
    _fields_ = [
    # HCNetSDK.h 8744
    ('struRegion', NET_VCA_POLYGON),
    ('wDuration', WORD),
    ('bySensitivity', BYTE),
    ('byHeightThreshold', BYTE),
    ('byRes', BYTE * 4),
    ]
LPNET_VCA_FALL_DOWN = POINTER(tagNET_VCA_FALL_DOWN)
NET_VCA_FALL_DOWN = tagNET_VCA_FALL_DOWN
class tagNET_VCA_PEOPLENUM_CHANGE(Structure):
    _fields_ = [
    # HCNetSDK.h 8765
    ('struRegion', NET_VCA_POLYGON),
    ('bySensitivity', BYTE),
    ('byPeopleNumThreshold', BYTE),
    ('byDetectMode', BYTE),
    ('byNoneStateEffective', BYTE),
    ('wDuration', WORD),
    ('byRes', BYTE * 2),
    ]
LPNET_VCA_PEOPLENUM_CHANGE = POINTER(tagNET_VCA_PEOPLENUM_CHANGE)
NET_VCA_PEOPLENUM_CHANGE = tagNET_VCA_PEOPLENUM_CHANGE
# HCNetSDK.h 8777
class tagNET_VCA_SPACING_CHANGE(Structure):
    _fields_ = [
    # HCNetSDK.h 8777
    ('struRegion', NET_VCA_POLYGON),
    ('fSpacingThreshold', c_float),
    ('bySensitivity', BYTE),
    ('byDetectMode', BYTE),
    ('wDuration', WORD),
    ]
NET_VCA_SPACING_CHANGE = tagNET_VCA_SPACING_CHANGE
LPNET_VCA_SPACING_CHANGE = POINTER(tagNET_VCA_SPACING_CHANGE)
# HCNetSDK.h 8788
class tagNET_VCA_AUDIO_ABNORMAL(Structure):
    _fields_ = [
    # HCNetSDK.h 8788
    ('wDecibel', WORD),
    ('bySensitivity', BYTE),
    ('byAudioMode', BYTE),
    ('byEnable', BYTE),
    ('byThreshold', BYTE),
    ('byRes', BYTE * 54),
    ]
LPNET_VCA_AUDIO_ABNORMAL = POINTER(tagNET_VCA_AUDIO_ABNORMAL)
NET_VCA_AUDIO_ABNORMAL = tagNET_VCA_AUDIO_ABNORMAL
# HCNetSDK.h 8799
class tagNET_DVR_AUDIO_STEEP_DROP(Structure):
    _fields_ = [
    # HCNetSDK.h 8799
    ('bySensitivity', BYTE),
    ('byEnable', BYTE),
    ('byRes', BYTE * 6),
    ]
LPNET_DVR_AUDIO_STEEP_DROP = POINTER(tagNET_DVR_AUDIO_STEEP_DROP)
NET_DVR_AUDIO_STEEP_DROP = tagNET_DVR_AUDIO_STEEP_DROP
class NET_DVR_SCHEDTIME(Structure):
    _fields_ = [
    # HCNetSDK.h 4494
    ('byStartHour', BYTE),
    ('byStartMin', BYTE),
    ('byStopHour', BYTE),
    ('byStopMin', BYTE),
    ]
LPNET_DVR_SCHEDTIME = POINTER(NET_DVR_SCHEDTIME)
class tagNET_DVR_HANDLEEXCEPTION_V40(Structure):
    _fields_ = [
    # HCNetSDK.h 4531
    ('dwHandleType', DWORD),
    ('dwMaxRelAlarmOutChanNum', DWORD),
    ('dwRelAlarmOutChanNum', DWORD),
    ('dwRelAlarmOut', DWORD * 64),
    ('byRes', BYTE * 64),
    ]
LPNET_DVR_HANDLEEXCEPTION_V40 = POINTER(tagNET_DVR_HANDLEEXCEPTION_V40)
NET_DVR_HANDLEEXCEPTION_V40 = tagNET_DVR_HANDLEEXCEPTION_V40
# HCNetSDK.h 8807
class tagNET_DVR_AUDIO_EXCEPTION(Structure):
    _fields_ = [
    # HCNetSDK.h 8807
    ('dwSize', DWORD),
    ('byEnableAudioInException', BYTE),
    ('byRes1', BYTE * 3),
    ('struAudioAbnormal', NET_VCA_AUDIO_ABNORMAL),
    ('struAlarmSched', NET_DVR_SCHEDTIME * 8 * 7),
    ('struHandleException', NET_DVR_HANDLEEXCEPTION_V40),
    ('dwMaxRelRecordChanNum', DWORD),
    ('dwRelRecordChanNum', DWORD),
    ('byRelRecordChan', DWORD * 64),
    ('struAudioSteepDrop', NET_DVR_AUDIO_STEEP_DROP),
    ('byRes2', BYTE * 24),
    ]
NET_DVR_AUDIO_EXCEPTION = tagNET_DVR_AUDIO_EXCEPTION
LPNET_DVR_AUDIO_EXCEPTION = POINTER(tagNET_DVR_AUDIO_EXCEPTION)
# HCNetSDK.h 8822
class tagNET_VCA_TOILET_TARRY(Structure):
    _fields_ = [
    # HCNetSDK.h 8822
    ('struRegion', NET_VCA_POLYGON),
    ('wDelay', WORD),
    ('byRes', BYTE * 6),
    ]
NET_VCA_TOILET_TARRY = tagNET_VCA_TOILET_TARRY
LPNET_VCA_TOILET_TARRY = POINTER(tagNET_VCA_TOILET_TARRY)
class tagNET_VCA_YARD_TARRY(Structure):
    _fields_ = [
    # HCNetSDK.h 8829
    ('struRegion', NET_VCA_POLYGON),
    ('wDelay', WORD),
    ('byRes', BYTE * 6),
    ]
NET_VCA_YARD_TARRY = tagNET_VCA_YARD_TARRY
LPNET_VCA_YARD_TARRY = POINTER(tagNET_VCA_YARD_TARRY)
# HCNetSDK.h 8836
class tagNET_VCA_ADV_REACH_HEIGHT(Structure):
    _fields_ = [
    # HCNetSDK.h 8836
    ('struRegion', NET_VCA_POLYGON),
    ('dwCrossDirection', DWORD),
    ('byRes', BYTE * 4),
    ]
LPNET_VCA_ADV_REACH_HEIGHT = POINTER(tagNET_VCA_ADV_REACH_HEIGHT)
NET_VCA_ADV_REACH_HEIGHT = tagNET_VCA_ADV_REACH_HEIGHT
# HCNetSDK.h 8843
class tagNET_VCA_ADV_TRAVERSE_PLANE(Structure):
    _fields_ = [
    # HCNetSDK.h 8843
    ('struRegion', NET_VCA_POLYGON),
    ('dwCrossDirection', DWORD),
    ('bySensitivity', BYTE),
    ('byRes', BYTE * 3),
    ]
NET_VCA_ADV_TRAVERSE_PLANE = tagNET_VCA_ADV_TRAVERSE_PLANE
LPNET_VCA_ADV_TRAVERSE_PLANE = POINTER(tagNET_VCA_ADV_TRAVERSE_PLANE)
# HCNetSDK.h 8851
class tagNET_VCA_LECTURE(Structure):
    _fields_ = [
    # HCNetSDK.h 8851
    ('struRegion', NET_VCA_POLYGON),
    ('wDuration', WORD),
    ('bySensitivity', BYTE),
    ('byAlarmState', BYTE),
    ('byTrackingMode', BYTE),
    ('byZoomMode', BYTE),
    ('byZoomOver', BYTE),
    ('byRes', BYTE),
    ]
LPNET_VCA_LECTURE = POINTER(tagNET_VCA_LECTURE)
NET_VCA_LECTURE = tagNET_VCA_LECTURE
# HCNetSDK.h 8863
class tagNET_VCA_ANSWER(Structure):
    _fields_ = [
    # HCNetSDK.h 8863
    ('struRegion', NET_VCA_POLYGON),
    ('bySensitivity', BYTE),
    ('byAlarmState', BYTE),
    ('byZoomOver', BYTE),
    ('byRes', BYTE * 5),
    ]
NET_VCA_ANSWER = tagNET_VCA_ANSWER
LPNET_VCA_ANSWER = POINTER(tagNET_VCA_ANSWER)
class tagNET_VCA_RELATE_RULE_PARAM(Structure):
    _fields_ = [
    # HCNetSDK.h 8873
    ('byRuleID', BYTE),
    ('byRes', BYTE * 3),
    ]
LPNET_VCA_RELATE_RULE_PARAM = POINTER(tagNET_VCA_RELATE_RULE_PARAM)
NET_VCA_RELATE_RULE_PARAM = tagNET_VCA_RELATE_RULE_PARAM
class tagNET_VCA_COMBINED_RULE_(Structure):
    _fields_ = [
    # HCNetSDK.h 8879
    ('byRuleSequence', BYTE),
    ('byRes', BYTE * 7),
    ('dwMinInterval', DWORD),
    ('dwMaxInterval', DWORD),
    ('struRule1Raram', NET_VCA_RELATE_RULE_PARAM),
    ('struRule2Raram', NET_VCA_RELATE_RULE_PARAM),
    ('byRes1', BYTE * 36),
    ]
LPNET_VCA_COMBINED_RULE = POINTER(tagNET_VCA_COMBINED_RULE_)
NET_VCA_COMBINED_RULE = tagNET_VCA_COMBINED_RULE_
class tagNET_VCA_STANDUP(Structure):
    _fields_ = [
    # HCNetSDK.h 8754
    ('struRegion', NET_VCA_POLYGON),
    ('bySensitivity', BYTE),
    ('byHeightThreshold', BYTE),
    ('wDuration', WORD),
    ('byRes', BYTE * 4),
    ]
NET_VCA_STANDUP = tagNET_VCA_STANDUP
LPNET_VCA_STANDUP = POINTER(tagNET_VCA_STANDUP)
class tagNET_VCA_RECT(Structure):
    _fields_ = [
    # HCNetSDK.h 8464
    ('fX', c_float),
    ('fY', c_float),
    ('fWidth', c_float),
    ('fHeight', c_float),
    ]
LPNET_VCA_RECT = POINTER(tagNET_VCA_RECT)
NET_VCA_RECT = tagNET_VCA_RECT


class tagNET_VCA_SIT_QUIETLY(Structure):
    pass
tagNET_VCA_SIT_QUIETLY._fields_ = [
    # HCNetSDK.h 14244
    ('struRegion', NET_VCA_POLYGON),
    ('dwDuration', DWORD),
    ('byRes', BYTE * 4),
]
LPNET_VCA_SIT_QUIETLY = POINTER(tagNET_VCA_SIT_QUIETLY)
NET_VCA_SIT_QUIETLY = tagNET_VCA_SIT_QUIETLY

class tagNET_VCA_HIGH_DENSITY_STATUS(Structure):
    pass
tagNET_VCA_HIGH_DENSITY_STATUS._fields_ = [
    # HCNetSDK.h 14615
    ('struRegion', NET_VCA_POLYGON),
    ('fDensity', c_float),
    ('bySensitivity', BYTE),
    ('byRes', BYTE * 3),
]
LPNET_VCA_HIGH_DENSITY_STATUS = POINTER(tagNET_VCA_HIGH_DENSITY_STATUS)
NET_VCA_HIGH_DENSITY_STATUS = tagNET_VCA_HIGH_DENSITY_STATUS

class _NET_VCA_RUNNING_(Structure):
    pass
_NET_VCA_RUNNING_._fields_ = [
    # HCNetSDK.h 14624
    ('struRegion', NET_VCA_POLYGON),
    ('dwSpeed', DWORD),
    ('wDuration', WORD),
    ('byRunMode', BYTE),
    ('byRes', BYTE),
]
NET_VCA_RUNNING = _NET_VCA_RUNNING_
LPNET_VCA_RUNNING = POINTER(_NET_VCA_RUNNING_)

class tagNET_VCA_RETENTION(Structure):
    pass
tagNET_VCA_RETENTION._fields_ = [
    # HCNetSDK.h 14634
    ('struRegion', NET_VCA_POLYGON),
    ('wDuration', WORD),
    ('byRes', BYTE * 6),
]
NET_VCA_RETENTION = tagNET_VCA_RETENTION
LPNET_VCA_RETENTION = POINTER(tagNET_VCA_RETENTION)
# HCNetSDK.h 14642
class tagNET_VCA_SITUATION_ANALYSIS(Structure):
    pass
tagNET_VCA_SITUATION_ANALYSIS._fields_ = [
    # HCNetSDK.h 14642
    ('struRegion', NET_VCA_POLYGON),
    ('wPeopleNum', WORD),
    ('byRes', BYTE * 6),
]
NET_VCA_SITUATION_ANALYSIS = tagNET_VCA_SITUATION_ANALYSIS
LPNET_VCA_SITUATION_ANALYSIS = POINTER(tagNET_VCA_SITUATION_ANALYSIS)
# HCNetSDK.h 14650
class _NET_VCA_DURATION_(Structure):
    pass
_NET_VCA_DURATION_._fields_ = [
    # HCNetSDK.h 14650
    ('wRelationEventType', WORD),
    ('byRes', BYTE * 90),
]
NET_VCA_DURATION = _NET_VCA_DURATION_
LPNET_VCA_DURATION = POINTER(_NET_VCA_DURATION_)
# HCNetSDK.h 14657
class tagNET_VCA_FAKECARD(Structure):
    pass
tagNET_VCA_FAKECARD._fields_ = [
    # HCNetSDK.h 14657
    ('struRegion', NET_VCA_POLYGON),
    ('bySensitivity', BYTE),
    ('byRes', BYTE * 7),
]
LPNET_VCA_FAKECARD = POINTER(tagNET_VCA_FAKECARD)
NET_VCA_FAKECARD = tagNET_VCA_FAKECARD

class tagNET_VCA_BLACKBOARD_WRITE(Structure):
    pass
tagNET_VCA_BLACKBOARD_WRITE._fields_ = [
    # HCNetSDK.h 14605
    ('struRegion', NET_VCA_POLYGON),
    ('byTeacherState', BYTE),
    ('byWritingState', BYTE),
    ('byWritingArea', BYTE),
    ('byRes', BYTE * 5),
]
LPNET_VCA_BLACKBOARD_WRITE = POINTER(tagNET_VCA_BLACKBOARD_WRITE)
NET_VCA_BLACKBOARD_WRITE = tagNET_VCA_BLACKBOARD_WRITE

class tagNET_VCA_PLAY_CELLPHONE(Structure):
    pass
tagNET_VCA_PLAY_CELLPHONE._fields_ = [
    # HCNetSDK.h 14555
    ('struRegion', NET_VCA_POLYGON),
    ('wDuration', WORD),
    ('byRes', BYTE * 6),
]
LPNET_VCA_PLAY_CELLPHONE = POINTER(tagNET_VCA_PLAY_CELLPHONE)
NET_VCA_PLAY_CELLPHONE = tagNET_VCA_PLAY_CELLPHONE

class tagNET_VCA_EVENT_UNION(Union):
    _fields_ = [
    # HCNetSDK.h 8893
    ('uLen', DWORD * 23),
    ('struTraversePlane', NET_VCA_TRAVERSE_PLANE),
    ('struArea', NET_VCA_AREA),
    ('struIntrusion', NET_VCA_INTRUSION),
    ('struLoiter', NET_VCA_LOITER),
    ('struTakeTeft', NET_VCA_TAKE_LEFT),
    ('struParking', NET_VCA_PARKING),
    ('struRun', NET_VCA_RUN),
    ('struHighDensity', NET_VCA_HIGH_DENSITY),
    ('struViolentMotion', NET_VCA_VIOLENT_MOTION),
    ('struReachHight', NET_VCA_REACH_HIGHT),
    ('struGetUp', NET_VCA_GET_UP),
    ('struLeft', NET_VCA_LEFT),
    ('struTake', NET_VCA_TAKE),
    ('struHumanEnter', NET_VCA_HUMAN_ENTER),
    ('struOvertime', NET_VCA_OVER_TIME),
    ('struStickUp', NET_VCA_STICK_UP),
    ('struScanner', NET_VCA_SCANNER),
    ('struLeavePos', NET_VCA_LEAVE_POSITION),
    ('struTrail', NET_VCA_TRAIL),
    ('struFallDown', NET_VCA_FALL_DOWN),
    ('struAudioAbnormal', NET_VCA_AUDIO_ABNORMAL),
    ('struReachHeight', NET_VCA_ADV_REACH_HEIGHT),
    ('struToiletTarry', NET_VCA_TOILET_TARRY),
    ('struYardTarry', NET_VCA_YARD_TARRY),
    ('struAdvTraversePlane', NET_VCA_ADV_TRAVERSE_PLANE),
    ('struLecture', NET_VCA_LECTURE),
    ('struAnswer', NET_VCA_ANSWER),
    ('struStandUp', NET_VCA_STANDUP),
    ('struPeopleNumChange', NET_VCA_PEOPLENUM_CHANGE),
    ('struSpacingChange', NET_VCA_SPACING_CHANGE),
    ('struCombinedRule', NET_VCA_COMBINED_RULE),
    ('struSitQuietly', NET_VCA_SIT_QUIETLY),
    ('struHighDensityStatus', NET_VCA_HIGH_DENSITY_STATUS),
    ('struRunning', NET_VCA_RUNNING),
    ('struRetention', NET_VCA_RETENTION),
    ('struBlackboardWrite', NET_VCA_BLACKBOARD_WRITE),
    ('struSituationAnalysis', NET_VCA_SITUATION_ANALYSIS),
    ('struPlayCellphone', NET_VCA_PLAY_CELLPHONE),
    ('struDruation', NET_VCA_DURATION),
    ('struFakeCard', NET_VCA_FAKECARD),
    ]
NET_VCA_EVENT_UNION = tagNET_VCA_EVENT_UNION
LPNET_VCA_EVENT_UNION = POINTER(tagNET_VCA_EVENT_UNION)




class tagNET_VCA_RULE_INFO(Structure):
    _fields_ = [
    # HCNetSDK.h 9120
    ('byRuleID', BYTE),
    ('byRes', BYTE),
    ('wEventTypeEx', WORD),
    ('byRuleName', BYTE * 32),
    ('dwEventType', VCA_EVENT_TYPE),
    ('uEventParam', NET_VCA_EVENT_UNION),
    ]
NET_VCA_RULE_INFO = tagNET_VCA_RULE_INFO
LPNET_VCA_RULE_INFO = POINTER(tagNET_VCA_RULE_INFO)
class tagNET_VCA_TARGET_INFO(Structure):
    _fields_ = [\
    # HCNetSDK.h 9112
    ('dwID', DWORD),
    ('struRect', NET_VCA_RECT),
    ('byRes', BYTE * 4),
    ]
NET_VCA_TARGET_INFO = tagNET_VCA_TARGET_INFO
LPNET_VCA_TARGET_INFO = POINTER(tagNET_VCA_TARGET_INFO)
class tagNET_VCA_DEV_INFO(Structure):
    _fields_ = [\
    # HCNetSDK.h 8988
    ('struDevIP', NET_DVR_IPADDR),
    ('wPort', WORD),
    ('byChannel', BYTE),
    ('byIvmsChannel', BYTE),
    ]
LPNET_VCA_DEV_INFO = POINTER(tagNET_VCA_DEV_INFO)
NET_VCA_DEV_INFO = tagNET_VCA_DEV_INFO
class tagNET_VCA_RULE_ALARM(Structure):
    _fields_ = [\
    # HCNetSDK.h 12780
    ('dwSize', DWORD),
    ('dwRelativeTime', DWORD),
    ('dwAbsTime', DWORD),
    ('struRuleInfo', NET_VCA_RULE_INFO),
    ('struTargetInfo', NET_VCA_TARGET_INFO),
    ('struDevInfo', NET_VCA_DEV_INFO),
    ('dwPicDataLen', DWORD),
    ('byPicType', BYTE),
    ('byRelAlarmPicNum', BYTE),
    ('bySmart', BYTE),
    ('byPicTransType', BYTE),
    ('dwAlarmID', DWORD),
    ('wDevInfoIvmsChannelEx', WORD),
    ('byRelativeTimeFlag', BYTE),
    ('byAppendInfoUploadEnabled', BYTE),
    ('pAppendInfo', POINTER(BYTE)),
    ('pImage', POINTER(BYTE)),
    ]
LPNET_VCA_RULE_ALARM = POINTER(tagNET_VCA_RULE_ALARM)
NET_VCA_RULE_ALARM = tagNET_VCA_RULE_ALARM
class tagNET_DVR_LLI_PARAM(Structure):
    _fields_ = [\
    # HCNetSDK.h 36639
    ('fSec', c_float),
    ('byDegree', BYTE),
    ('byMinute', BYTE),
    ('byRes', BYTE * 6),
    ]
NET_DVR_LLI_PARAM = tagNET_DVR_LLI_PARAM
LPNET_DVR_LLI_PARAM = POINTER(tagNET_DVR_LLI_PARAM)
class tagNET_DVR_SENSOR_PARAM(Structure):
    _fields_ = [\
    # HCNetSDK.h 36630
    ('bySensorType', BYTE),
    ('byRes', BYTE * 3),
    ('fHorWidth', c_float),
    ('fVerWidth', c_float),
    ('fFold', c_float),
    ]
LPNET_DVR_SENSOR_PARAM = POINTER(tagNET_DVR_SENSOR_PARAM)
NET_DVR_SENSOR_PARAM = tagNET_DVR_SENSOR_PARAM
class tagNET_DVR_PTZPOS_PARAM(Structure):
    _fields_ = [\
    # HCNetSDK.h 36673
    ('fPanPos', c_float),
    ('fTiltPos', c_float),
    ('fZoomPos', c_float),
    ('byRes', BYTE * 16),
    ]
LPNET_DVR_PTZPOS_PARAM = POINTER(tagNET_DVR_PTZPOS_PARAM)
NET_DVR_PTZPOS_PARAM = tagNET_DVR_PTZPOS_PARAM
class tagNET_DVR_GIS_UPLOADINFO(Structure):
        pass
tagNET_DVR_GIS_UPLOADINFO._fields_ = [
#    _fields_ = [\
    # HCNetSDK.h 40370
    ('dwSize', DWORD),
    ('dwRelativeTime', DWORD),
    ('dwAbsTime', DWORD),
    ('struDevInfo', NET_VCA_DEV_INFO),
    ('fAzimuth', c_float),
    ('byLatitudeType', BYTE),
    ('byLongitudeType', BYTE),
    ('byRes1', BYTE * 2),
    ('struLatitude', NET_DVR_LLI_PARAM),
    ('struLongitude', NET_DVR_LLI_PARAM),
    ('fHorizontalValue', c_float),
    ('fVerticalValue', c_float),
    ('fVisibleRadius', c_float),
    ('fMaxViewRadius', c_float),
    ('struSensorParam', NET_DVR_SENSOR_PARAM),
    ('struPtzPos', NET_DVR_PTZPOS_PARAM),
    ('byRes', BYTE * 256)
]
LPNET_DVR_GIS_UPLOADINFO = POINTER(tagNET_DVR_GIS_UPLOADINFO)
NET_DVR_GIS_UPLOADINFO = tagNET_DVR_GIS_UPLOADINFO
class tagNET_PTZ_INFO(Structure):
    _fields_ = [\
    ('fPan', c_float),
    ('fTilt', c_float),
    ('fZoom', c_float),
    ('dwFocus', DWORD),
    ('byRes', BYTE * 4)
    ]
LPNET_PTZ_INFO = POINTER(tagNET_PTZ_INFO)
NET_PTZ_INFO = tagNET_PTZ_INFO
class tagNET_DVR_FIREDETECTION_ALARM(Structure):
    _fields_ = [\
    ('dwSize', DWORD),
    ('dwRelativeTime', DWORD),
    ('dwAbsTime', DWORD),
    ('struDevInfo', NET_VCA_DEV_INFO),
    ('wPanPos', WORD),
    ('wTiltPos', WORD),
    ('wZoomPos', WORD),
    ('byRes1', BYTE * 2),
    ('dwPicDataLen', DWORD),
    ('pBuffer', POINTER(BYTE)),
    ('struRect', NET_VCA_RECT),
    ('struPoint', NET_VCA_POINT),
    ('wFireMaxTemperature', WORD),
    ('wTargetDistance', WORD),
    ('byStrategyType', BYTE),
    ('byAlarmSubType', BYTE),
    ('byPTZPosExEnable', BYTE),
    ('byRes2', BYTE),
    ('struPtzPosEx', NET_PTZ_INFO),
    ('dwVisiblePicLen', DWORD),
    ('pVisiblePicBuf', POINTER(BYTE)),
    ('pSmokeBuf', POINTER(BYTE)),
    ('wDevInfoIvmsChannelEx', WORD),
    ('byRes', BYTE * 58)
    ]
LPNET_DVR_FIREDETECTION_ALARM = POINTER(tagNET_DVR_FIREDETECTION_ALARM)
NET_DVR_FIREDETECTION_ALARM = tagNET_DVR_FIREDETECTION_ALARM
class dwReturned(Structure):
    _fields_ = [("length", DWORD)]

class NET_DVR_SECURITY_CFG_FILE_COND(Structure):
    pass
NET_DVR_SECURITY_CFG_FILE_COND._fields_ = [
    # HCNetSDK.h 24349
    ('dwSize', DWORD),
    ('szSecretKey', c_char * 128),
    ('byRes', BYTE * 128),
]
LPNET_DVR_SECURITY_CFG_FILE_COND = POINTER(NET_DVR_SECURITY_CFG_FILE_COND)


class NET_DVR_FD_DATA_COND(Structure):
    pass
NET_DVR_FD_DATA_COND._fields_ = [
    # HCNetSDK.h 24349
    ('dwSize', DWORD),
    ('szFDID', c_char * 256),
    ('szCheckCode', c_char * 128),
    ('byCover', BYTE),
    ('szLoginPassword', c_char * 16),
    ('byRes', BYTE * 111),
]
LPNET_DVR_FD_DATA_COND = POINTER(NET_DVR_FD_DATA_COND)

class tagNET_DVR_AI_ALGORITHM_MODEL(Structure):
    pass
tagNET_DVR_AI_ALGORITHM_MODEL._fields_ = [
    # HCNetSDK.h 24349
    ('dwSize', DWORD),
    ('dwDescribeLength', DWORD),
    ('pDescribeBuffer', POINTER(c_char)),
    ('byRes1', BYTE * 4),
    ('dwLicenseKeyLength', DWORD),
    ('pLicenseKeyBuffer', POINTER(c_char)),
    ('byRes', BYTE * 120),
]
LPtagNET_DVR_AI_ALGORITHM_MODEL = POINTER(tagNET_DVR_AI_ALGORITHM_MODEL)

class tagNET_DVR_ACTIVATECFG(Structure):
    pass
tagNET_DVR_ACTIVATECFG._fields_ = [
    # HCNetSDK.h 41667
    ('dwSize', DWORD),
    ('sPassword', BYTE * 16),
    ('byRes', BYTE * 108),
]
LPNET_DVR_ACTIVATECFG = POINTER(tagNET_DVR_ACTIVATECFG)
NET_DVR_ACTIVATECFG = tagNET_DVR_ACTIVATECFG


class NET_DVR_PTZSCOPE(Structure):
    pass
LPNET_DVR_PTZSCOPE = POINTER(NET_DVR_PTZSCOPE)
NET_DVR_PTZSCOPE._fields_ = [
    # HCNetSDK.h 12041
    ('wPanPosMin', WORD),
    ('wPanPosMax', WORD),
    ('wTiltPosMin', WORD),
    ('wTiltPosMax', WORD),
    ('wZoomPosMin', WORD),
    ('wZoomPosMax', WORD),
]

####################AID_ALARM_V41####################
AIDType_map = {
    0x1 : 'CONGESTION',
    0x2 : 'PARKING',
    0x4 : 'INVERSE',
    0x8 : 'PEDESTRIAN',
    0x10 : 'DEBRIS',
    0x20 : 'SMOKE',
    0x40 : 'OVERLINE',
    0x80 : 'VEHICLE_CONTROL_LIST',
    0x100 : 'SPEED',
    0x200 : 'LANECHANGE',
    0x400 : 'TURNAROUND',
    0x800 : 'VEHICLE_OCCUPANCY_NONVEHICLE',
    0x1000 : 'GASSER',
    0x2000 : 'ROADBLOCK',
    0x4000 : 'CONSTRUCTION',
    0x8000 : 'TRAFFIC_ACCIDENT',
    0x10000 : 'PARALLEL_PARKING',
    0x20000 : 'FOG_DETECTION'
}

class tagNET_DVR_DIRECTION(Structure):
    _fields_ = [
        ('struStartPoint', NET_VCA_POINT),
        ('struEndPoint', NET_VCA_POINT)
    ]
tagLPNET_DVR_DIRECTION = POINTER(tagNET_DVR_DIRECTION)
NET_DVR_DIRECTION = tagNET_DVR_DIRECTION

class tagNET_DVR_AID_INFO(Structure):
    _fields_ = [\
	('byRuleID', BYTE),
	('byRes1', BYTE * 3),
	('byRuleName', BYTE * 32),
	('dwAIDType', DWORD),
	('struDirect', NET_DVR_DIRECTION),
	('bySpeedLimit', BYTE),
	('byCurrentSpeed', BYTE),
	('byVehicleEnterState', BYTE),
	('byRes2', BYTE * 37)
    ]
tagLPNET_DVR_AID_INFO = POINTER(tagNET_DVR_AID_INFO)
NET_DVR_AID_INFO = tagNET_DVR_AID_INFO

class tagNET_DVR_PTZPOS(Structure):
    _fields_ = [\
	('wAction', WORD),
	('wPanPos', WORD),
	('wTiltPos', WORD),
	('wZoomPos', WORD)
    ]
tagLPNET_DVR_PTZPOS = POINTER(tagNET_DVR_PTZPOS)
NET_DVR_PTZPOS = tagNET_DVR_PTZPOS

class tagNET_DVR_SCENE_INFO(Structure):
    _fields_ = [\
	('dwSceneID', DWORD),
	('bySceneName', BYTE * 32),
	('byDirection', BYTE),
	('byRes1', BYTE * 3),
	('struPtzPos', NET_DVR_PTZPOS),
	('byRes2', BYTE * 64)
    ]
tagLPNET_DVR_SCENE_INFO = POINTER(tagNET_DVR_SCENE_INFO)
NET_DVR_SCENE_INFO = tagNET_DVR_SCENE_INFO

class tagNET_DVR_AID_ALARM_V41(Structure):
    _fields_ = [\
	('dwSize', DWORD),
	('dwRelativeTime', DWORD),
	('dwAbsTime', DWORD),
	('struDevInfo', NET_VCA_DEV_INFO),
	('struAIDInfo', NET_DVR_AID_INFO),
	('struSceneInfo', NET_DVR_SCENE_INFO),
	('dwPicDataLen', DWORD),
	('pImage', POINTER(BYTE)),
	('byDataType' , BYTE),
	('byLaneNo', BYTE),
	('wMilliSecond', WORD),
	('byMonitoringSiteID', BYTE),
	('byDeviceID', BYTE),
	('dwXmlLen', DWORD),
	('pXmlBuf', POINTER(c_char)),
	('byRes', BYTE * 20)
    ]
NET_DVR_AID_ALARM_V41 = tagNET_DVR_AID_ALARM_V41
LPNET_DVR_AID_ALARM_V41 = POINTER(tagNET_DVR_AID_ALARM_V41)


####################TPS_ALARM_V41_####################
class tagNET_DVR_LANE_QUEUE(Structure):
    _fields_ = [\
	('struHead', NET_VCA_POINT),
	('struTail', NET_VCA_POINT),
	('dwLength', DWORD)
    ]
tagLPNET_DVR_LANE_QUEUE = POINTER(tagNET_DVR_LANE_QUEUE)
NET_DVR_LANE_QUEUE = tagNET_DVR_LANE_QUEUE

class tagNET_DVR_LANE_PARAM(Structure):
    pass
tagNET_DVR_LANE_PARAM._fields_ = [
    # HCNetSDK.h 15744
    ('byRuleName', BYTE * 32),
    ('byRuleID', BYTE),
    ('byVaryType', BYTE),
    ('byLaneType', BYTE),
    ('byRes1', BYTE),
    ('dwLaneVolume', DWORD),
    ('dwLaneVelocity', DWORD),
    ('dwTimeHeadway', DWORD),
    ('dwSpaceHeadway', DWORD),
    ('fSpaceOccupyRation', c_float),
    ('struLaneQueue', NET_DVR_LANE_QUEUE),
    ('struRuleLocation', NET_VCA_POINT),
    ('byRes2', BYTE * 32),
]
NET_DVR_LANE_PARAM = tagNET_DVR_LANE_PARAM
LPNET_DVR_LANE_PARAM = POINTER(tagNET_DVR_LANE_PARAM)

class tagNET_DVR_LANE_PARAM_V41(Structure):
    _fields_ = [\
	('byRuleName', BYTE * 32),
	('byRuleID', BYTE),
	('byLaneType', BYTE),
	('byTrafficState', BYTE),
	('byLaneNo', BYTE),
	('dwVaryType', DWORD),
	('dwTpsType', DWORD),
	('dwLaneVolume', DWORD),
	('dwLaneVelocity', DWORD),
	('dwTimeHeadway', DWORD),
	('dwSpaceHeadway', DWORD),
	('fSpaceOccupyRation', c_float),
	('fTimeOccupyRation', c_float),
	('dwLightVehicle', DWORD),
	('dwMidVehicle', DWORD),
	('dwHeavyVehicle', DWORD),
	('struLaneQueue', NET_DVR_LANE_QUEUE),
	('struRuleLocation', NET_VCA_POINT),
	('dwOversizeVehicle', DWORD),
	('byRes2', BYTE * 60)
    ]
tagLPNET_DVR_LANE_PARAM_V41 = POINTER(tagNET_DVR_LANE_PARAM_V41)
NET_DVR_LANE_PARAM_V41 = tagNET_DVR_LANE_PARAM_V41


class tagNET_DVR_TPS_INFO(Structure):
    pass
tagNET_DVR_TPS_INFO._fields_ = [
    # HCNetSDK.h 15762
    ('dwLanNum', DWORD),
    ('struLaneParam', NET_DVR_LANE_PARAM * 8),
]
LPNET_DVR_TPS_INFO = POINTER(tagNET_DVR_TPS_INFO)
NET_DVR_TPS_INFO = tagNET_DVR_TPS_INFO

class tagNET_DVR_TPS_INFO_V41(Structure):
    _fields_ = [\
	('dwLanNum', DWORD),
	('struLaneParam', NET_DVR_LANE_PARAM_V41 * 8),
	('dwSceneID', DWORD),
	('byRes', BYTE * 28)
    ]
tagLPNET_DVR_TPS_INFO_V41 = POINTER(tagNET_DVR_TPS_INFO_V41)
NET_DVR_TPS_INFO_V41 = tagNET_DVR_TPS_INFO_V41

class NET_DVR_TPS_ALARM_V41(Structure):
    _fields_ = [\
	('dwSize', DWORD),
	('dwRelativeTime', DWORD),
	('dwAbsTime', DWORD),
	('struDevInfo', NET_VCA_DEV_INFO),
	('struTPSInfo', NET_DVR_TPS_INFO_V41),
	('byMonitoringSiteID', BYTE * 48),
	('byDeviceID', BYTE * 48),
	('dwStartTime', DWORD),
	('dwStopTime', DWORD),
	('byRes', BYTE * 24)
    ]
LPNET_DVR_TPS_ALARM_V41 = POINTER(NET_DVR_TPS_ALARM_V41)

class tagNET_DVR_TIME_EX(Structure):
    _fields_ = [
    ('wYear', WORD),
    ('byMonth', BYTE),
    ('byDay', BYTE),
    ('byHour', BYTE),
    ('byMinute', BYTE),
    ('bySecond', BYTE),
    ('byRes', BYTE),
    ]
NET_DVR_TIME_EX = tagNET_DVR_TIME_EX
LPNET_DVR_TIME_EX = POINTER(tagNET_DVR_TIME_EX)

class tagNET_DVR_PLATE_INFO(Structure):
    pass
tagNET_DVR_PLATE_INFO._fields_ = [
    # HCNetSDK.h 17430
    ('byPlateType', BYTE),
    ('byColor', BYTE),
    ('byBright', BYTE),
    ('byLicenseLen', BYTE),
    ('byEntireBelieve', BYTE),
    ('byRegion', BYTE),
    ('byCountry', BYTE),
    ('byArea', BYTE),
    ('byPlateSize', BYTE),
    ('byAddInfoFlag', BYTE),
    ('wCRIndex', WORD),
    ('byRes', BYTE * 4),
    ('pAddInfoBuffer', POINTER(BYTE)),
    ('sPlateCategory', c_char * 8),
    ('dwXmlLen', DWORD),
    ('pXmlBuf', STRING),
    ('struPlateRect', NET_VCA_RECT),
    ('sLicense', c_char * 16),
    ('byBelieve', BYTE * 16),
]
NET_DVR_PLATE_INFO = tagNET_DVR_PLATE_INFO
LPNET_DVR_PLATE_INFO = POINTER(tagNET_DVR_PLATE_INFO)

class tagNET_DVR_VEHICLE_INFO_(Structure):
    pass
tagNET_DVR_VEHICLE_INFO_._fields_ = [
    # HCNetSDK.h 20753
    ('dwIndex', DWORD),
    ('byVehicleType', BYTE),
    ('byColorDepth', BYTE),
    ('byColor', BYTE),
    ('byRadarState', BYTE),
    ('wSpeed', WORD),
    ('wLength', WORD),
    ('byIllegalType', BYTE),
    ('byVehicleLogoRecog', BYTE),
    ('byVehicleSubLogoRecog', BYTE),
    ('byVehicleModel', BYTE),
    ('byCustomInfo', BYTE * 16),
    ('wVehicleLogoRecog', WORD),
    ('byIsParking', BYTE),
    ('byRes', BYTE),
    ('dwParkingTime', DWORD),
    ('byBelieve', BYTE),
    ('byCurrentWorkerNumber', BYTE),
    ('byCurrentGoodsLoadingRate', BYTE),
    ('byDoorsStatus', BYTE),
    ('byRes3', BYTE * 4),
]
LPNET_DVR_VEHICLE_INFO = POINTER(tagNET_DVR_VEHICLE_INFO_)
NET_DVR_VEHICLE_INFO = tagNET_DVR_VEHICLE_INFO_

class tagNET_ITS_PICTURE_INFO(Structure):
    pass
tagNET_ITS_PICTURE_INFO._fields_ = [
    # HCNetSDK.h 31692
    ('dwDataLen', DWORD),
    ('byType', BYTE),
    ('byDataType', BYTE),
    ('byCloseUpType', BYTE),
    ('byPicRecogMode', BYTE),
    ('dwRedLightTime', DWORD),
    ('byAbsTime', BYTE * 32),
    ('struPlateRect', NET_VCA_RECT),
    ('struPlateRecgRect', NET_VCA_RECT),
    ('pBuffer', POINTER(BYTE)),
    ('dwUTCTime', DWORD),
    ('byCompatibleAblity', BYTE),
    ('byTimeDiffFlag', BYTE),
    ('cTimeDifferenceH', c_char),
    ('cTimeDifferenceM', c_char),
    ('byRes2', BYTE * 4),
]
NET_ITS_PICTURE_INFO = tagNET_ITS_PICTURE_INFO
LPNET_ITS_PICTURE_INFO = POINTER(tagNET_ITS_PICTURE_INFO)

class tagNET_DVR_TFS_ALARM(Structure):
    _fields_ = [\
	('dwSize', DWORD),
	('dwRelativeTime', DWORD),
	('dwAbsTime', DWORD),
	('dwIllegalType', DWORD),
	('dwIllegalDuration', DWORD),
	('byMonitoringSiteID', BYTE * 48),
	('byDeviceID', BYTE * 48),
	('struDevInfo', NET_VCA_DEV_INFO),
	('struSceneInfo', NET_DVR_SCENE_INFO),
	('struBeginRecTime', NET_DVR_TIME_EX),
	('struEndRecTime', NET_DVR_TIME_EX),
	('struAIDInfo', NET_DVR_AID_INFO),
	('struPlateInfo', NET_DVR_PLATE_INFO),
	('struVehicleInfo', NET_DVR_VEHICLE_INFO),
	('dwPicNum', DWORD),
	('struPicInfo', NET_ITS_PICTURE_INFO * 8),
	('bySpecificVehicleType', BYTE),
	('byLaneNo', BYTE),
	('byRes1', BYTE * 2),
	('struTime', NET_DVR_TIME_V30),
	('dwSerialNo', DWORD),
	('byRes', BYTE * 108),
    ]
NET_DVR_TFS_ALARM = tagNET_DVR_TFS_ALARM
LPNET_DVR_TFS_ALARM = POINTER(tagNET_DVR_TFS_ALARM)

####################TPS_STATISTICS_####################
MAX_TPS_RULE = 8
TPSCMD = {
    0x01 : 'enter',
    0x02 : 'exit',
    0x03 : 'crowd'
}
class tagNET_DVR_TPS_LANE_PARAM(Structure):
    _fields_ = [\
	('byLane', BYTE),
	('bySpeed', BYTE),
	('byRes', BYTE * 2),
	('dwLightVehicle', DWORD),
	('dwMidVehicle', DWORD),
	('dwHeavyVehicle', DWORD),
	('dwTimeHeadway', DWORD),
	('dwSpaceHeadway', DWORD),
	('fSpaceOccupyRation', c_float),
	('fTimeOccupyRation', c_float),
	('byRes1', BYTE * 16),
    ]
tagLPNET_DVR_TPS_LANE_PARAM = POINTER(tagNET_DVR_TPS_LANE_PARAM)
NET_DVR_TPS_LANE_PARAM = tagNET_DVR_TPS_LANE_PARAM

class tagNET_DVR_TPS_STATISTICS_PARAM(Structure):
    _fields_ = [\
	('byStart', BYTE),
	('byCMD', BYTE),
	('byRes', BYTE * 2),
	('wDeviceID', WORD),
	('wDataLen', WORD),
	('byTotalLaneNum', BYTE),
	('byRes1', BYTE * 15),
	('struStartTime', NET_DVR_TIME_V30),
	('dwSamplePeriod', DWORD),
	('struLaneParam', NET_DVR_TPS_LANE_PARAM * 8)
    ]
tagLPNET_DVR_TPS_STATISTICS_PARAM = POINTER(tagNET_DVR_TPS_STATISTICS_PARAM)
NET_DVR_TPS_STATISTICS_PARAM = tagNET_DVR_TPS_STATISTICS_PARAM

class NET_DVR_TPS_STATISTICS_INFO(Structure):
    _fields_ = [\
	('dwSize', DWORD),
	('dwChan', DWORD),
	('struTPSStatisticsInfo', NET_DVR_TPS_STATISTICS_PARAM),
	('byRes', BYTE * 128),
    ]
LPNET_DVR_TPS_STATISTICS_INFO = POINTER(NET_DVR_TPS_STATISTICS_INFO)

####################TPS_STATISTICS_####################

class NET_DVR_FACEDETECT_ALARM(Structure):
    _fields_ = [\
	('dwSize', DWORD),
	('dwRelativeTime', DWORD),
	('dwAbsTime', DWORD),
	('byRuleName', BYTE * 32),
	('struTargetInfo', NET_VCA_TARGET_INFO),
	('struDevInfo', NET_VCA_DEV_INFO),
	('dwPicDataLen', DWORD),
	('byAlarmPicType', BYTE),
	('byPanelChan', BYTE),
	('byRelAlarmPicNum', BYTE),
	('byRes1', BYTE),
	('dwFacePicDataLen', DWORD),
	('dwAlarmID', DWORD),
	('byRes2', BYTE * 44),
	('pFaceImage', POINTER(BYTE)),
	('pImage', POINTER(BYTE))
    ]
LPNET_DVR_FACEDETECT_ALARM = POINTER(NET_DVR_FACEDETECT_ALARM)


class tagNET_DVR_ETHERNET_V30(Structure):
    _fields_ = [\
    # HCNetSDK.h 7165
    ('struDVRIP', NET_DVR_IPADDR),
    ('struDVRIPMask', NET_DVR_IPADDR),
    ('dwNetInterface', DWORD),
    ('wDVRPort', WORD),
    ('wMTU', WORD),
    ('byMACAddr', BYTE * 6),
    ('byEthernetPortNo', BYTE),
    ('byRes', BYTE * 1),
    ]
LPNET_DVR_ETHERNET_V30 = POINTER(tagNET_DVR_ETHERNET_V30)
NET_DVR_ETHERNET_V30 = tagNET_DVR_ETHERNET_V30
class tagNET_DVR_PPPOECFG(Structure):
    _fields_ = [\
    # HCNetSDK.h 7186
    ('dwPPPOE', DWORD),
    ('sPPPoEUser', BYTE * 32),
    ('sPPPoEPassword', c_char * 16),
    ('struPPPoEIP', NET_DVR_IPADDR),
    ]
LPNET_DVR_PPPOECFG = POINTER(tagNET_DVR_PPPOECFG)
NET_DVR_PPPOECFG = tagNET_DVR_PPPOECFG
class tagNET_DVR_NETCFG_V50(Structure):
    _fields_ = [\
    # HCNetSDK.h 7211
    ('dwSize', DWORD),
    ('struEtherNet', NET_DVR_ETHERNET_V30 * 2),
    ('struRes1', NET_DVR_IPADDR * 2),
    ('struAlarmHostIpAddr', NET_DVR_IPADDR),
    ('byRes2', BYTE * 4),
    ('wAlarmHostIpPort', WORD),
    ('byUseDhcp', BYTE),
    ('byIPv6Mode', BYTE),
    ('struDnsServer1IpAddr', NET_DVR_IPADDR),
    ('struDnsServer2IpAddr', NET_DVR_IPADDR),
    ('byIpResolver', BYTE * 64),
    ('wIpResolverPort', WORD),
    ('wHttpPortNo', WORD),
    ('struMulticastIpAddr', NET_DVR_IPADDR),
    ('struGatewayIpAddr', NET_DVR_IPADDR),
    ('struPPPoE', NET_DVR_PPPOECFG),
    ('byEnablePrivateMulticastDiscovery', BYTE),
    ('byEnableOnvifMulticastDiscovery', BYTE),
    ('wAlarmHost2IpPort', WORD),
    ('struAlarmHost2IpAddr', NET_DVR_IPADDR),
    ('byEnableDNS', BYTE),
    ('byRes', BYTE * 599),
    ]
LPNET_DVR_NETCFG_V50 = POINTER(tagNET_DVR_NETCFG_V50)
NET_DVR_NETCFG_V50 = tagNET_DVR_NETCFG_V50
class tagNET_DVR_FACE_DETECTION(Structure):
    _fields_ = [\
    # HCNetSDK.h 18549
    ('dwSize', DWORD),
    ('dwRelativeTime', DWORD),
    ('dwAbsTime', DWORD),
    ('dwBackgroundPicLen', DWORD),
    ('struDevInfo', NET_VCA_DEV_INFO),
    ('struFacePic', NET_VCA_RECT * 30),
    ('byFacePicNum', BYTE),
    ('byUploadEventDataType', BYTE),
    ('byRes1', BYTE),
    ('wDevInfoIvmsChannelEx', WORD),
    ('byRes', BYTE * 252),
    ('pBackgroundPicpBuffer', POINTER(BYTE)),
]
NET_DVR_FACE_DETECTION = tagNET_DVR_FACE_DETECTION
LPNET_DVR_FACE_DETECTION = POINTER(tagNET_DVR_FACE_DETECTION)
class tagNET_VCA_HUMAN_FEATURE(Structure):
    _fields_ = [\
    # HCNetSDK.h 14790
    ('byAgeGroup', BYTE),    #年龄段,参见 HUMAN_AGE_GROUP_ENUM
    ('bySex', BYTE),    #性别, 0-表示“未知”（算法不支持）,1 – 男 , 2 – 女, 0xff-算法支持，但是没有识别出来
    ('byEyeGlass', BYTE),    #是否戴眼镜 0-表示“未知”（算法不支持）,1 – 不戴, 2 – 戴,0xff-算法支持，但是没有识别出来
    ('byAge', BYTE),    #年龄 0-表示“未知”（算法不支持）,0xff-算法支持，但是没有识别出来,抓拍图片人脸年龄的使用方式，如byAge为15,byAgeDeviation为1,表示，实际人脸图片年龄的为14-16之间
    ('byAgeDeviation', BYTE),    # 年龄误差值
    ('byEthnic', BYTE),     #//字段预留,暂不开放
    ('byMask', BYTE),    #是否戴口罩 0-表示“未知”（算法不支持）,1 – 不戴, 2 –戴普通眼镜, 3 –戴墨镜,0xff-算法支持，但是没有识别出来
    ('bySmile', BYTE),     # 是否微笑 0-表示“未知”（算法不支持）,1 – 不微笑, 2 – 微笑, 0xff-算法支持，但是没有识别出来
    ('byFaceExpression', BYTE),    #表情,参见FACE_EXPRESSION_GROUP_ENUM*/
    ('byBeard', BYTE),    # 胡子, 0-不支持，1-没有胡子，2-有胡子，0xff-unknow表示未知,算法支持未检出
    ('byRace', BYTE),    #人种, 0-不支持，1-亚洲人，2-黑人，3-白人,0xff-unknow表示未知,算法支持未检出
    ('byHat', BYTE),    #帽子, 0-不支持,1-不戴帽子,2-戴帽子,0xff-unknow表示未知,算法支持未检出
    ('byRes', BYTE * 4),
]
NET_VCA_HUMAN_FEATURE = tagNET_VCA_HUMAN_FEATURE
LPNET_VCA_HUMAN_FEATURE = POINTER(tagNET_VCA_HUMAN_FEATURE)

class tagNET_DVR_LLI_PARAM(Structure):
    pass
tagNET_DVR_LLI_PARAM._fields_ = [
    # HCNetSDK.h 26784
    ('fSec', c_float),
    ('byDegree', BYTE),
    ('byMinute', BYTE),
    ('byRes', BYTE*6),
]
LPNET_DVR_LLI_PARAM = POINTER(tagNET_DVR_LLI_PARAM)
NET_DVR_LLI_PARAM = tagNET_DVR_LLI_PARAM

class tagNET_DVR_LLPOS_PARAM(Structure):
    pass
tagNET_DVR_LLPOS_PARAM._fields_ = [
    # HCNetSDK.h 26784
    ('byLatitudeType', BYTE),
    ('byLongitudeType', BYTE),
    ('byRes1', BYTE*2),
    ('struLatitude', NET_DVR_LLI_PARAM),
    ('struLatitude', NET_DVR_LLI_PARAM),
    ('byRes', BYTE*16),
]
LPNET_DVR_LLPOS_PARAM = POINTER(tagNET_DVR_LLPOS_PARAM)
NET_DVR_LLPOS_PARAM = tagNET_DVR_LLPOS_PARAM


class tagNET_VCA_FACESNAP_ADDINFO(Structure):
    pass
tagNET_VCA_FACESNAP_ADDINFO._fields_ = [
    # HCNetSDK.h 26784
    ('struFacePicRect', NET_VCA_RECT),
    ('iSwingAngle', c_int),
    ('iTiltAngle', c_int),
    ('dwPupilDistance', WORD),
    ('byBlockingState', BYTE),
    ('byFaceSnapThermometryEnabled', BYTE),
    ('byIsAbnomalTemperature', BYTE),
    ('byThermometryUnit', BYTE),
    ('struEnterTime', NET_DVR_TIME_EX),
    ('struExitTime', NET_DVR_TIME_EX),
    ('fFaceTemperature', c_float),
    ('fAlarmTemperature', c_float),
    ('dwThermalPicLen', DWORD),
    ('pThermalPicBuff', BYTE),
    ('szCustomChanID', BYTE*65),
    ('byRes1', BYTE*3),
    ('struLLPos', NET_DVR_LLPOS_PARAM),
    ('pEventNotificationAlertBuff', c_char_p),
    ('dwEventNotificationAlertLen', DWORD),
    ('byRes', BYTE*340),
]
LPNET_VCA_FACESNAP_ADDINFO = POINTER(tagNET_VCA_FACESNAP_ADDINFO)
NET_VCA_FACESNAP_ADDINFO = tagNET_VCA_FACESNAP_ADDINFO


class tagNET_VCA_FACESNAP_RESULT(Structure):
    _fields_ = [\
    # HCNetSDK.h 18527
    ('dwSize', DWORD),
    ('dwRelativeTime', DWORD),
    ('dwAbsTime', DWORD),
    ('dwFacePicID', DWORD),
    ('dwFaceScore', DWORD),
    ('struTargetInfo', NET_VCA_TARGET_INFO),
    ('struRect', NET_VCA_RECT),
    ('struDevInfo', NET_VCA_DEV_INFO),
    ('dwFacePicLen', DWORD),
    ('dwBackgroundPicLen', DWORD),
    ('bySmart', BYTE),
    ('byAlarmEndMark', BYTE),
    ('byRepeatTimes', BYTE),
    ('byUploadEventDataType', BYTE),
    ('struFeature', NET_VCA_HUMAN_FEATURE),
    ('fStayDuration', c_float),
    ('sStorageIP', c_char * 16),
    ('wStoragePort', WORD),
    ('wDevInfoIvmsChannelEx', WORD),
    #('byRes1', BYTE*15),
    ('byFacePicQuality', BYTE),
    ('byUIDLen', BYTE),
    ('byLivenessDetectionStatus', BYTE),
    ('byAddInfo', BYTE),
    ('pUIDBuffer', POINTER(BYTE)),
    ('pAddInfoBuffer', POINTER(BYTE)),
    ('byTimeDiffFlag', BYTE),
    ('cTimeDifferenceH', c_char),
    ('cTimeDifferenceM', c_char),
    ('byBrokenNetHttp', BYTE),
    ('pBuffer1', POINTER(BYTE)),
    ('pBuffer2', POINTER(BYTE)),
]
LPNET_VCA_FACESNAP_RESULT = POINTER(tagNET_VCA_FACESNAP_RESULT)
NET_VCA_FACESNAP_RESULT = tagNET_VCA_FACESNAP_RESULT
class tagNET_DVR_AREAINFOCFG(Structure):
    pass
tagNET_DVR_AREAINFOCFG._fields_ = [
    # HCNetSDK.h 26784
    ('wNationalityID', WORD),
    ('wProvinceID', WORD),
    ('wCityID', WORD),
    ('wCountyID', WORD),
    ('dwCode', DWORD),
]
LPNET_DVR_AREAINFOCFG = POINTER(tagNET_DVR_AREAINFOCFG)
NET_DVR_AREAINFOCFG = tagNET_DVR_AREAINFOCFG
class tagNET_VCA_HUMAN_ATTRIBUTE(Structure):
    pass
tagNET_VCA_HUMAN_ATTRIBUTE._fields_ = [
    # HCNetSDK.h 26797
    ('bySex', BYTE),
    ('byCertificateType', BYTE),
    ('byBirthDate', BYTE * 10),
    ('byName', BYTE * 32),
    ('struNativePlace', NET_DVR_AREAINFOCFG),
    ('byCertificateNumber', BYTE * 32),
    ('dwPersonInfoExtendLen', DWORD),
    ('pPersonInfoExtend', POINTER(BYTE)),
    ('byAgeGroup', BYTE),
    ('byRes2', BYTE * 11),
]
LPNET_VCA_HUMAN_ATTRIBUTE = POINTER(tagNET_VCA_HUMAN_ATTRIBUTE)
NET_VCA_HUMAN_ATTRIBUTE = tagNET_VCA_HUMAN_ATTRIBUTE
class tagNET_VCA_BLACKLIST_INFO(Structure):
    pass
tagNET_VCA_BLACKLIST_INFO._fields_ = [
    # HCNetSDK.h 26828
    ('dwSize', DWORD),
    ('dwRegisterID', DWORD),
    ('dwGroupNo', DWORD),
    ('byType', BYTE),
    ('byLevel', BYTE),
    ('byRes1', BYTE * 2),
    ('struAttribute', NET_VCA_HUMAN_ATTRIBUTE),
    ('byRemark', BYTE * 32),
    ('dwFDDescriptionLen', DWORD),
    ('pFDDescriptionBuffer', POINTER(BYTE)),
    ('dwFCAdditionInfoLen', DWORD),
    ('pFCAdditionInfoBuffer', POINTER(BYTE)),
    ('byRes2', BYTE * 4),
]
LPNET_VCA_BLACKLIST_INFO = POINTER(tagNET_VCA_BLACKLIST_INFO)
NET_VCA_BLACKLIST_INFO = tagNET_VCA_BLACKLIST_INFO
class tagNET_VCA_BLACKLIST_INFO_ALARM(Structure):
    pass
tagNET_VCA_BLACKLIST_INFO_ALARM._fields_ = [
    # HCNetSDK.h 26955
    ('struBlackListInfo', NET_VCA_BLACKLIST_INFO),
    ('dwBlackListPicLen', DWORD),
    ('dwFDIDLen', DWORD),
    ('pFDID', POINTER(BYTE)),
    ('dwPIDLen', DWORD),
    ('pPID', POINTER(BYTE)),
    ('wThresholdValue', WORD),
    ('byIsNoSaveFDPicture', BYTE),
    ('byRealTimeContrast', BYTE),
    ('pBuffer1', POINTER(BYTE)),
]
LPNET_VCA_BLACKLIST_INFO_ALARM = POINTER(tagNET_VCA_BLACKLIST_INFO_ALARM)
NET_VCA_BLACKLIST_INFO_ALARM = tagNET_VCA_BLACKLIST_INFO_ALARM
class tagNET_VCA_FACESNAP_INFO_ALARM(Structure):
    pass
tagNET_VCA_FACESNAP_INFO_ALARM._fields_ = [
    # HCNetSDK.h 26929
    ('dwRelativeTime', DWORD),
    ('dwAbsTime', DWORD),
    ('dwSnapFacePicID', DWORD),
    ('dwSnapFacePicLen', DWORD),
    ('struDevInfo', NET_VCA_DEV_INFO),
    ('byFaceScore', BYTE),
    ('bySex', BYTE),
    ('byGlasses', BYTE),
    ('byAge', BYTE),
    ('byAgeDeviation', BYTE),
    ('byAgeGroup', BYTE),
    ('byFacePicQuality', BYTE),
    ('byEthnic', BYTE),
    ('dwUIDLen', DWORD),
    ('pUIDBuffer', POINTER(BYTE)),
    ('fStayDuration', c_float),
    ('pBuffer1', POINTER(BYTE)),
]
LPNET_VCA_FACESNAP_INFO_ALARM = POINTER(tagNET_VCA_FACESNAP_INFO_ALARM)
NET_VCA_FACESNAP_INFO_ALARM = tagNET_VCA_FACESNAP_INFO_ALARM
class tagNET_VCA_FACESNAP_MATCH_ALARM(Structure):
    pass
tagNET_VCA_FACESNAP_MATCH_ALARM._fields_ = [
    # HCNetSDK.h 26969
    ('dwSize', DWORD),
    ('fSimilarity', c_float),
    ('struSnapInfo', NET_VCA_FACESNAP_INFO_ALARM),
    ('struBlackListInfo', NET_VCA_BLACKLIST_INFO_ALARM),
    ('sStorageIP', c_char * 16),
    ('wStoragePort', WORD),
    ('byMatchPicNum', BYTE),
    ('byPicTransType', BYTE),
    ('dwSnapPicLen', DWORD),
    ('pSnapPicBuffer', POINTER(BYTE)),
    ('struRegion', NET_VCA_RECT),
    ('dwModelDataLen', DWORD),
    ('pModelDataBuffer', POINTER(BYTE)),
    ('byModelingStatus', BYTE),
    ('byLivenessDetectionStatus', BYTE),
    ('cTimeDifferenceH', c_char),
    ('cTimeDifferenceM', c_char),
    ('byMask', BYTE),
    ('bySmile', BYTE),
    ('byContrastStatus', BYTE),
    ('byBrokenNetHttp', BYTE),
]
LPNET_VCA_FACESNAP_MATCH_ALARM = POINTER(tagNET_VCA_FACESNAP_MATCH_ALARM)
NET_VCA_FACESNAP_MATCH_ALARM = tagNET_VCA_FACESNAP_MATCH_ALARM
class Progress(Structure):
    _fields_ = [("ID", BYTE)]
class picid(Structure):
    _fields_ = [("ID", BYTE)]
class lpProgress(Structure):
    _fields_ = [("info", c_char * 10000), ("pic", BYTE * 50000)]

class dwReturned(Structure):
    _fields_ = [("length", DWORD)]
class tagNET_DVR_CLIENTINFO(Structure):
    _fields_ = [\
    # HCNetSDK.h 7964
    ('lChannel', LONG),
    ('lLinkMode', LONG),
    ('hPlayWnd', HWND),
    ('sMultiCastIP', POINTER(c_char)),
    ]
NET_DVR_CLIENTINFO = tagNET_DVR_CLIENTINFO
LPNET_DVR_CLIENTINFO = POINTER(tagNET_DVR_CLIENTINFO)

####################HEATMAP_RESULT####################
class tagNET_DVR_HEATMAP_RESULT(Structure):
    _fields_ = [
        ('dwSize', DWORD),
        ('struDevInfo',NET_VCA_DEV_INFO),
        ('struStartTime',NET_DVR_TIME_EX),
        ('struEndTime',NET_DVR_TIME_EX),
        ('dwMaxHeatMapValue',DWORD),
        ('dwMinHeatMapValue',DWORD),
        ('dwTimeHeatMapValue',DWORD),
        ('wArrayLine',WORD),
        ('wArrayColumn',WORD),
        ('pBuffer',POINTER(BYTE)),
        ('byDetSceneID',BYTE),
        ('byBrokenNetHttp',BYTE),
        ('wDevInfoIvmsChannelEx',WORD),
        ('byTimeDiffFlag', BYTE),
        ('cStartTimeDifferenceH', c_char),
        ('cStartTimeDifferenceM', c_char),
        ('cStopTimeDifferenceH', c_char),
        ('cStopTimeDifferenceM', c_char),
        ('byArrayUnitType', BYTE),
        ('byRes1', BYTE * 2),
        ('dwTotalTime', DWORD),
        ('byRes',BYTE * 112)
    ]
LPNET_DVR_HEATMAP_RESULT = POINTER(tagNET_DVR_HEATMAP_RESULT)
NET_DVR_HEATMAP_RESULT = tagNET_DVR_HEATMAP_RESULT

class tagNET_DVR_SINGLE_HEATMAP_RESULT_PDC(Structure):
    _fields_ = [
        ('dwMaxHeatMapValue',DWORD),
        ('dwMinHeatMapValue',DWORD),
        ('dwTimeHeatMapValue',DWORD),
        ('wArrayLine',WORD),
        ('wArrayColumn',WORD),
        ('pBuffer',POINTER(BYTE)),
        ('byRes',BYTE * 32)
    ]
LPNET_DVR_SINGLE_HEATMAP_RESULT_PDC = POINTER(tagNET_DVR_SINGLE_HEATMAP_RESULT_PDC)
NET_DVR_SINGLE_HEATMAP_RESULT_PDC = tagNET_DVR_SINGLE_HEATMAP_RESULT_PDC

class tagNET_DVR_HEATMAP_RESULT_PDC(Structure):
    _fields_ = [
        ('dwSize',DWORD),
        ('struStartTime',NET_DVR_TIME_EX),
        ('struEndTime',NET_DVR_TIME_EX),
        ('struDevInfo',NET_VCA_DEV_INFO),
        ('wDevInfoIvmsChannelEx',WORD),
        ('byBrokenNetHttp',BYTE),
        ('byArrayUnitType',BYTE),
        ('struSingleHeatMap',NET_DVR_SINGLE_HEATMAP_RESULT_PDC * 2),
        ('wCurNumber',WORD),
        ('wLeaveNumber',WORD),
        ('byRes1',BYTE * 60)
    ]
LPNET_DVR_HEATMAP_RESULT_PDC = POINTER(tagNET_DVR_HEATMAP_RESULT_PDC)
NET_DVR_HEATMAP_RESULT_PDC = tagNET_DVR_HEATMAP_RESULT_PDC

class tagNET_DVR_STORAGE_DETECTION_ALARM(Structure):
    _fields_ = [
        ('dwSize',DWORD),
        ('dwRelativeTime',DWORD),
        ('dwAbsTime',DWORD),
        ('struDevInfo',NET_VCA_DEV_INFO),
        ('dwCardID',DWORD),
        ('wAbnormalPowerLoss',WORD),
        ('wBadBlocks',WORD),
        ('byHealthState',BYTE),
        ('byRes1',BYTE*3),
        ('fResidualLife',c_float),
        ('byRes',BYTE*118)
    ]
LPNET_DVR_STORAGE_DETECTION_ALARM = POINTER(tagNET_DVR_STORAGE_DETECTION_ALARM)
NET_DVR_STORAGE_DETECTION_ALARM = tagNET_DVR_STORAGE_DETECTION_ALARM

class tagNET_DVR_VOD_PARA(Structure):
    pass
tagNET_DVR_VOD_PARA._fields_ = [
    # HCNetSDK.h 27305
    ('dwSize', DWORD),
    ('struIDInfo', NET_DVR_STREAM_INFO),
    ('struBeginTime', NET_DVR_TIME),
    ('struEndTime', NET_DVR_TIME),
    ('hWnd', HWND),
    ('byDrawFrame', BYTE),
    ('byVolumeType', BYTE),
    ('byVolumeNum', BYTE),
    ('byStreamType', BYTE),
    ('dwFileIndex', DWORD),
    ('byAudioFile', BYTE),
    ('byCourseFile', BYTE),
    ('byDownload', BYTE),
    ('byOptimalStreamType', BYTE),
    ('byRes2', BYTE * 20),
]
LPNET_DVR_VOD_PARA = POINTER(tagNET_DVR_VOD_PARA)
NET_DVR_VOD_PARA = tagNET_DVR_VOD_PARA

class tagNET_DVR_TIME_V50(Structure):
    pass
tagNET_DVR_TIME_V50._fields_ = [
    # HCNetSDK.h 8161
    ('wYear', WORD),
    ('byMonth', BYTE),
    ('byDay', BYTE),
    ('byHour', BYTE),
    ('byMinute', BYTE),
    ('bySecond', BYTE),
    ('byISO8601', BYTE),
    ('wMillisecond', WORD),
    ('cTimeDifferenceH', c_char),
    ('cTimeDifferenceM', c_char),
]
NET_DVR_TIME_V50 = tagNET_DVR_TIME_V50
LPNET_DVR_TIME_V50 = POINTER(tagNET_DVR_TIME_V50)

class tagNET_DVR_VOD_PARA_V50(Structure):
    pass
tagNET_DVR_VOD_PARA_V50._fields_ = [
    # HCNetSDK.h 27609
    ('dwSize', DWORD),
    ('struIDInfo', NET_DVR_STREAM_INFO),
    ('struBeginTime', NET_DVR_TIME_V50),
    ('struEndTime', NET_DVR_TIME_V50),
    ('hWnd', HWND),
    ('byDrawFrame', BYTE),
    ('byVolumeType', BYTE),
    ('byVolumeNum', BYTE),
    ('byStreamType', BYTE),
    ('dwFileIndex', DWORD),
    ('byAudioFile', BYTE),
    ('byCourseFile', BYTE),
    ('byPlayMode', BYTE),
    ('byLinkMode', BYTE),
    ('byDownload', BYTE),
    ('byOptimalStreamType', BYTE),
    ('byDisplayBufNum', BYTE),
    ('byNPQMode', BYTE),
    ('sUserName', BYTE * 32),
    ('sPassword', BYTE * 16),
    ('byRes2', BYTE * 204),
    ('pSavedFileName', POINTER(c_char)),
]
LPNET_DVR_VOD_PARA_V50 = POINTER(tagNET_DVR_VOD_PARA_V50)
NET_DVR_VOD_PARA_V50 = tagNET_DVR_VOD_PARA_V50


MAX_ENCRYPT_CODE = 256
class tagSADP_ENCRYPT_STRING(Structure):
    _fields_ = [
    ('dwEncryptStringSize', c_int32),
    ('szEncryptString', c_char*MAX_ENCRYPT_CODE),
    ('byRes', c_char * 128),
    ]
LPSADP_ENCRYPT_STRING = POINTER(tagSADP_ENCRYPT_STRING)
SADP_ENCRYPT_STRING = tagSADP_ENCRYPT_STRING

MAX_FILE_PATH_LEN = 260
MAX_PASS_LEN = 16
class tagSADP_RESET_PARAM(Structure):
    _fields_ = [
    ('szCode', c_char * MAX_ENCRYPT_CODE),
    ('szAuthFile', c_char*MAX_FILE_PATH_LEN),
    ('szPassword', c_char * MAX_PASS_LEN),
    ('byEnableSyncIPCPW', c_uint8),
    ('byRes', c_uint8 * 511),
    ]
LPSADP_RESET_PARAM = POINTER(tagSADP_RESET_PARAM)
SADP_RESET_PARAM = tagSADP_RESET_PARAM

class NET_DVR_LOG_V30(Structure):
    pass
LPNET_DVR_LOG_V30 = POINTER(NET_DVR_LOG_V30)
NET_DVR_LOG_V30._fields_ = [
    # HCNetSDK.h 10629
    ('strLogTime', NET_DVR_TIME),
    ('dwMajorType', DWORD),
    ('dwMinorType', DWORD),
    ('sPanelUser', BYTE * 16),
    ('sNetUser', BYTE * 16),
    ('struRemoteHostAddr', NET_DVR_IPADDR),
    ('dwParaType', DWORD),
    ('dwChannel', DWORD),
    ('dwDiskNumber', DWORD),
    ('dwAlarmInPort', DWORD),
    ('dwAlarmOutPort', DWORD),
    ('dwInfoLen', DWORD),
    ('sInfo', c_char * 11840),
]



class NET_DVR_RECORDSCHED_V40(Structure):
    pass
NET_DVR_RECORDSCHED_V40._fields_ = [
    # HCNetSDK.h 9084
    ('struRecordTime', NET_DVR_SCHEDTIME),
    ('byRecordType', BYTE),
    ('byRes', BYTE * 31),
]
LPNET_DVR_RECORDSCHED_V40 = POINTER(NET_DVR_RECORDSCHED_V40)
# HCNetSDK.h 9100
class NET_DVR_RECORDDAY_V40(Structure):
    pass
NET_DVR_RECORDDAY_V40._fields_ = [
    # HCNetSDK.h 9100
    ('byAllDayRecord', BYTE),
    ('byRecordType', BYTE),
    ('byRes', BYTE * 62),
]
LPNET_DVR_RECORDDAY_V40 = POINTER(NET_DVR_RECORDDAY_V40)

class NET_DVR_RECORD_V40(Structure):
    pass
NET_DVR_RECORD_V40._fields_ = [
    # HCNetSDK.h 9123
    ('dwSize', DWORD),
    ('dwRecord', DWORD),
    ('struRecAllDay', NET_DVR_RECORDDAY_V40 * 7),
    ('struRecordSched', NET_DVR_RECORDSCHED_V40 * 8 * 7),
    ('dwRecordTime', DWORD),
    ('dwPreRecordTime', DWORD),
    ('dwRecorderDuration', DWORD),
    ('byRedundancyRec', BYTE),
    ('byAudioRec', BYTE),
    ('byStreamType', BYTE),
    ('byPassbackRecord', BYTE),
    ('wLockDuration', WORD),
    ('byRecordBackup', BYTE),
    ('bySVCLevel', BYTE),
    ('byRecordManage', BYTE),
    ('byExtraSaveAudio', BYTE),
    ('byIntelligentRecord', BYTE),
    ('byRes', BYTE * 125),
]
LPNET_DVR_RECORD_V40 = POINTER(NET_DVR_RECORD_V40)

class tagNET_DVR_PLAYCOND(Structure):
    pass
tagNET_DVR_PLAYCOND._fields_ = [
    # HCNetSDK.h 26246
    ('dwChannel', DWORD),
    ('struStartTime', NET_DVR_TIME),
    ('struStopTime', NET_DVR_TIME),
    ('byDrawFrame', BYTE),
    ('byStreamType', BYTE),
    ('byStreamID', BYTE * 32),
    ('byCourseFile', BYTE),
    ('byDownload', BYTE),
    ('byOptimalStreamType', BYTE),
    ('byRes', BYTE * 27),
]
NET_DVR_PLAYCOND = tagNET_DVR_PLAYCOND
LPNET_DVR_PLAYCOND = POINTER(tagNET_DVR_PLAYCOND)


class tagNET_DVR_DISP_LOGOCFG(Structure):
    pass
tagNET_DVR_DISP_LOGOCFG._fields_ = [
    # HCNetSDK.h 11689
    ('dwCorordinateX', DWORD),
    ('dwCorordinateY', DWORD),
    ('wPicWidth', WORD),
    ('wPicHeight', WORD),
    ('byRes1', BYTE * 4),
    ('byFlash', BYTE),
    ('byTranslucent', BYTE),
    ('byRes2', BYTE * 6),
    ('dwLogoSize', DWORD),
]
NET_DVR_DISP_LOGOCFG = tagNET_DVR_DISP_LOGOCFG
LPNET_DVR_DISP_LOGOCFG = POINTER(tagNET_DVR_DISP_LOGOCFG)


class NET_DVR_ALARMINFO(Structure):
    pass
NET_DVR_ALARMINFO._fields_ = [
    # HCNetSDK.h 9578
    ('dwAlarmType', DWORD),
    ('dwAlarmInputNumber', DWORD),
    ('dwAlarmOutputNumber', DWORD * 4),
    ('dwAlarmRelateChannel', DWORD * 16),
    ('dwChannel', DWORD * 16),
    ('dwDiskNumber', DWORD * 16),
]
LPNET_DVR_ALARMINFO = POINTER(NET_DVR_ALARMINFO)
class tagNET_ITS_PLATE_RESULT(Structure):
    pass
tagNET_ITS_PLATE_RESULT._fields_ = [
    # HCNetSDK.h 29897
    ('dwSize', DWORD),
    ('dwMatchNo', DWORD),
    ('byGroupNum', BYTE),
    ('byPicNo', BYTE),
    ('bySecondCam', BYTE),
    ('byFeaturePicNo', BYTE),
    ('byDriveChan', BYTE),
    ('byVehicleType', BYTE),
    ('byDetSceneID', BYTE),
    ('byVehicleAttribute', BYTE),
    ('wIllegalType', WORD),
    ('byIllegalSubType', BYTE * 8),
    ('byPostPicNo', BYTE),
    ('byChanIndex', BYTE),
    ('wSpeedLimit', WORD),
    ('byChanIndexEx', BYTE),
    ('byRes2', BYTE),
    ('struPlateInfo', NET_DVR_PLATE_INFO),
    ('struVehicleInfo', NET_DVR_VEHICLE_INFO),
    ('byMonitoringSiteID', BYTE * 48),
    ('byDeviceID', BYTE * 48),
    ('byDir', BYTE),
    ('byDetectType', BYTE),
    ('byRelaLaneDirectionType', BYTE),
    ('byCarDirectionType', BYTE),
    ('dwCustomIllegalType', DWORD),
    ('pIllegalInfoBuf', POINTER(BYTE)),
    ('byIllegalFromatType', BYTE),
    ('byPendant', BYTE),
    ('byDataAnalysis', BYTE),
    ('byYellowLabelCar', BYTE),
    ('byDangerousVehicles', BYTE),
    ('byPilotSafebelt', BYTE),
    ('byCopilotSafebelt', BYTE),
    ('byPilotSunVisor', BYTE),
    ('byCopilotSunVisor', BYTE),
    ('byPilotCall', BYTE),
    ('byBarrierGateCtrlType', BYTE),
    ('byAlarmDataType', BYTE),
    ('struSnapFirstPicTime', NET_DVR_TIME_V30),
    ('dwIllegalTime', DWORD),
    ('dwPicNum', DWORD),
    ('struPicInfo', NET_ITS_PICTURE_INFO * 6),
]
LPNET_ITS_PLATE_RESULT = POINTER(tagNET_ITS_PLATE_RESULT)
NET_ITS_PLATE_RESULT = tagNET_ITS_PLATE_RESULT



# HCNetSDK.h 15340
class N25tagNET_DVR_PDC_ALRAM_INFO5DOT_263E(Union):
    pass
# HCNetSDK.h 15342
class N25tagNET_DVR_PDC_ALRAM_INFO5DOT_2635DOT_264E(Structure):
    pass
N25tagNET_DVR_PDC_ALRAM_INFO5DOT_2635DOT_264E._fields_ = [
    # HCNetSDK.h 15342
    ('dwRelativeTime', DWORD),
    ('dwAbsTime', DWORD),
    ('byTimeDiffFlag', BYTE),
    ('cTimeDifferenceH', c_char),
    ('cTimeDifferenceM', c_char),
    ('byRes', BYTE * 89),
]
# HCNetSDK.h 15351
class N25tagNET_DVR_PDC_ALRAM_INFO5DOT_2635DOT_265E(Structure):
    pass
N25tagNET_DVR_PDC_ALRAM_INFO5DOT_2635DOT_265E._fields_ = [
    # HCNetSDK.h 15351
    ('tmStart', NET_DVR_TIME),
    ('tmEnd', NET_DVR_TIME),
    ('byTimeDifferenceFlag', BYTE),
    ('cStartTimeDifferenceH', c_char),
    ('cStartTimeDifferenceM', c_char),
    ('cStopTimeDifferenceH', c_char),
    ('cStopTimeDifferenceM', c_char),
    ('byRes', BYTE * 87),
]
N25tagNET_DVR_PDC_ALRAM_INFO5DOT_263E._fields_ = [
    # HCNetSDK.h 15340
    ('struStatFrame', N25tagNET_DVR_PDC_ALRAM_INFO5DOT_2635DOT_264E),
    ('struStatTime', N25tagNET_DVR_PDC_ALRAM_INFO5DOT_2635DOT_265E),
]
class tagNET_DVR_PDC_ALRAM_INFO(Structure):
    pass

class N25tagNET_DVR_PDC_ALRAM_INFO5DOT_279E(Union):
    pass
# HCNetSDK.h 16591
class N25tagNET_DVR_PDC_ALRAM_INFO5DOT_2795DOT_280E(Structure):
    pass
N25tagNET_DVR_PDC_ALRAM_INFO5DOT_2795DOT_280E._fields_ = [
    # HCNetSDK.h 16591
    ('dwRelativeTime', DWORD),
    ('dwAbsTime', DWORD),
    ('byTimeDiffFlag', BYTE),
    ('cTimeDifferenceH', c_char),
    ('cTimeDifferenceM', c_char),
    ('byRes', BYTE * 89),
]
# HCNetSDK.h 16600
class N25tagNET_DVR_PDC_ALRAM_INFO5DOT_2795DOT_281E(Structure):
    pass
N25tagNET_DVR_PDC_ALRAM_INFO5DOT_2795DOT_281E._fields_ = [
    # HCNetSDK.h 16600
    ('tmStart', NET_DVR_TIME),
    ('tmEnd', NET_DVR_TIME),
    ('byTimeDifferenceFlag', BYTE),
    ('cStartTimeDifferenceH', c_char),
    ('cStartTimeDifferenceM', c_char),
    ('cStopTimeDifferenceH', c_char),
    ('cStopTimeDifferenceM', c_char),
    ('byRes', BYTE * 87),
]
N25tagNET_DVR_PDC_ALRAM_INFO5DOT_279E._fields_ = [
    # HCNetSDK.h 16589
    ('struStatFrame', N25tagNET_DVR_PDC_ALRAM_INFO5DOT_2795DOT_280E),
    ('struStatTime', N25tagNET_DVR_PDC_ALRAM_INFO5DOT_2795DOT_281E),
]
tagNET_DVR_PDC_ALRAM_INFO._fields_ = [
    # HCNetSDK.h 16579
    ('dwSize', DWORD),
    ('byMode', BYTE),
    ('byChannel', BYTE),
    ('bySmart', BYTE),
    ('byRes1', BYTE),
    ('struDevInfo', NET_VCA_DEV_INFO),
    ('uStatModeParam', N25tagNET_DVR_PDC_ALRAM_INFO5DOT_279E),
    ('dwLeaveNum', DWORD),
    ('dwEnterNum', DWORD),
    ('byBrokenNetHttp', BYTE),
    ('byRes3', BYTE),
    ('wDevInfoIvmsChannelEx', WORD),
    ('dwPassingNum', DWORD),
    ('dwChildLeaveNum', DWORD),
    ('dwChildEnterNum', DWORD),
    ('dwDuplicatePeople', DWORD),
    ('dwXmlLen', DWORD),
    ('pXmlBuf', STRING),
    ('byRes2', BYTE * 8),
]
LPNET_DVR_PDC_ALRAM_INFO = POINTER(tagNET_DVR_PDC_ALRAM_INFO)
NET_DVR_PDC_ALRAM_INFO = tagNET_DVR_PDC_ALRAM_INFO









class NET_DVR_ALARMHOST_ALARMINFO(Structure):
    pass
LPNET_DVR_ALARMHOST_ALARMINFO = POINTER(NET_DVR_ALARMHOST_ALARMINFO)
NET_DVR_ALARMHOST_ALARMINFO._fields_ = [
    # HCNetSDK.h 22416
    ('dwAlarmType', DWORD),
    ('byAlarmInputNumber', BYTE * 512),
    ('byRes', BYTE * 160),
]

class tagNET_DVR_FACEDETECT_ALARM(Structure):
    pass
tagNET_DVR_FACEDETECT_ALARM._fields_ = [
    # HCNetSDK.h 15898
    ('dwSize', DWORD),
    ('dwRelativeTime', DWORD),
    ('dwAbsTime', DWORD),
    ('byRuleName', BYTE * 32),
    ('struTargetInfo', NET_VCA_TARGET_INFO),
    ('struDevInfo', NET_VCA_DEV_INFO),
    ('dwPicDataLen', DWORD),
    ('byAlarmPicType', BYTE),
    ('byPanelChan', BYTE),
    ('byRelAlarmPicNum', BYTE),
    ('byRes1', BYTE),
    ('dwFacePicDataLen', DWORD),
    ('dwAlarmID', DWORD),
    ('wDevInfoIvmsChannelEx', WORD),
    ('byRes2', BYTE * 42),
    ('pFaceImage', POINTER(BYTE)),
    ('pImage', POINTER(BYTE)),
]
LPNET_DVR_FACEDETECT_ALARM = POINTER(tagNET_DVR_FACEDETECT_ALARM)
NET_DVR_FACEDETECT_ALARM = tagNET_DVR_FACEDETECT_ALARM



class tagNET_DVR_TPS_ALARM(Structure):
    pass
tagNET_DVR_TPS_ALARM._fields_ = [
    # HCNetSDK.h 15768
    ('dwSize', DWORD),
    ('dwRelativeTime', DWORD),
    ('dwAbsTime', DWORD),
    ('struDevInfo', NET_VCA_DEV_INFO),
    ('struTPSInfo', NET_DVR_TPS_INFO),
    ('byRes1', BYTE * 32),
]
NET_DVR_TPS_ALARM = tagNET_DVR_TPS_ALARM
LPNET_DVR_TPS_ALARM = POINTER(tagNET_DVR_TPS_ALARM)

class tagNET_DVR_TPS_ALARM_V41(Structure):
    pass
tagNET_DVR_TPS_ALARM_V41._fields_ = [
    # HCNetSDK.h 16045
    ('dwSize', DWORD),
    ('dwRelativeTime', DWORD),
    ('dwAbsTime', DWORD),
    ('struDevInfo', NET_VCA_DEV_INFO),
    ('struTPSInfo', NET_DVR_TPS_INFO_V41),
    ('byMonitoringSiteID', BYTE * 48),
    ('byDeviceID', BYTE * 48),
    ('dwStartTime', DWORD),
    ('dwStopTime', DWORD),
    ('byRes', BYTE * 24),
]
NET_DVR_TPS_ALARM_V41 = tagNET_DVR_TPS_ALARM_V41
LPNET_DVR_TPS_ALARM_V41 = POINTER(tagNET_DVR_TPS_ALARM_V41)




class tagNET_DVR_SENSOR_ALARM(Structure):
    pass
tagNET_DVR_SENSOR_ALARM._fields_ = [
    # HCNetSDK.h 22385
    ('dwSize', DWORD),
    ('dwAbsTime', DWORD),
    ('byName', BYTE * 32),
    ('bySensorChannel', BYTE),
    ('byType', BYTE),
    ('byAlarmType', BYTE),
    ('byAlarmMode', BYTE),
    ('fValue', c_float),
    ('fOriginalValue', c_float),
    ('byRes2', BYTE * 28),
]
LPNET_DVR_SENSOR_ALARM = POINTER(tagNET_DVR_SENSOR_ALARM)
NET_DVR_SENSOR_ALARM = tagNET_DVR_SENSOR_ALARM



class tagNET_DVR_SWITCH_ALARM(Structure):
    pass
tagNET_DVR_SWITCH_ALARM._fields_ = [
    # HCNetSDK.h 22419
    ('dwSize', DWORD),
    ('byName', BYTE * 32),
    ('wSwitchChannel', WORD),
    ('byAlarmType', BYTE),
    ('byRes', BYTE * 41),
]
LPNET_DVR_SWITCH_ALARM = POINTER(tagNET_DVR_SWITCH_ALARM)
NET_DVR_SWITCH_ALARM = tagNET_DVR_SWITCH_ALARM

class tagNET_DVR_ALARMHOST_EXCEPTION_ALARM(Structure):
    pass
tagNET_DVR_ALARMHOST_EXCEPTION_ALARM._fields_ = [
    # HCNetSDK.h 22433
    ('dwSize', DWORD),
    ('dwExceptionType', DWORD),
    ('byRes', BYTE * 36),
]
LPNET_DVR_ALARMHOST_EXCEPTION_ALARM = POINTER(tagNET_DVR_ALARMHOST_EXCEPTION_ALARM)
NET_DVR_ALARMHOST_EXCEPTION_ALARM = tagNET_DVR_ALARMHOST_EXCEPTION_ALARM

class tagNET_DVR_ALARMHOST_SAFETYCABINSTATE(Structure):
    pass
tagNET_DVR_ALARMHOST_SAFETYCABINSTATE._fields_ = [
    # HCNetSDK.h 26611
    ('dwSize', DWORD),
    ('byEnterButton', BYTE),
    ('byExitButton', BYTE),
    ('byDoorState', BYTE),
    ('byLockState', BYTE),
    ('byUrgencyButton', BYTE),
    ('byManState', BYTE),
    ('byAbnormal', BYTE),
    ('byLightState', BYTE),
    ('byFanState', BYTE),
    ('byFollow', BYTE),
    ('byFighting', BYTE),
    ('byFaint', BYTE),
    ('byManyPerson', BYTE),
    ('byRes', BYTE * 59),
]
LPNET_DVR_ALARMHOST_SAFETYCABINSTATE = POINTER(tagNET_DVR_ALARMHOST_SAFETYCABINSTATE)
NET_DVR_ALARMHOST_SAFETYCABINSTATE = tagNET_DVR_ALARMHOST_SAFETYCABINSTATE

class tagNET_DVR_ALARMHOST_ALARMOUTSTATUS(Structure):
    pass
tagNET_DVR_ALARMHOST_ALARMOUTSTATUS._fields_ = [
    # HCNetSDK.h 26631
    ('dwSize', DWORD),
    ('byName', BYTE * 32),
    ('byAlarmType', BYTE),
    ('wChan', WORD),
    ('byAlarmStatus', BYTE),
    ('byRes', BYTE * 32),
]
NET_DVR_ALARMHOST_ALARMOUTSTATUS = tagNET_DVR_ALARMHOST_ALARMOUTSTATUS
LPNET_DVR_ALARMHOST_ALARMOUTSTATUS = POINTER(tagNET_DVR_ALARMHOST_ALARMOUTSTATUS)

class tagNET_DVR_SCENECHANGE_DETECTION_RESULT(Structure):
    pass
tagNET_DVR_SCENECHANGE_DETECTION_RESULT._fields_ = [
    # HCNetSDK.h 35089
    ('dwSize', DWORD),
    ('struDevInfo', NET_VCA_DEV_INFO),
    ('wDevInfoIvmsChannelEx', WORD),
    ('byRes', BYTE * 126),
]
NET_DVR_SCENECHANGE_DETECTION_RESULT = tagNET_DVR_SCENECHANGE_DETECTION_RESULT
LPNET_DVR_SCENECHANGE_DETECTION_RESULT = POINTER(tagNET_DVR_SCENECHANGE_DETECTION_RESULT)

class tagNET_DVR_DEFOCUS_ALARM(Structure):
    pass
tagNET_DVR_DEFOCUS_ALARM._fields_ = [
    # HCNetSDK.h 24890
    ('dwSize', DWORD),
    ('struDevInfo', NET_VCA_DEV_INFO),
    ('wDevInfoIvmsChannelEx', WORD),
    ('byRes1', BYTE * 2),
    ('dwRelativeTime', DWORD),
    ('dwAbsTime', DWORD),
    ('byTimeDiffFlag', BYTE),
    ('cTimeDifferenceH', c_char),
    ('cTimeDifferenceM', c_char),
    ('byRes', BYTE * 49),
]
NET_DVR_DEFOCUS_ALARM = tagNET_DVR_DEFOCUS_ALARM
LPNET_DVR_DEFOCUS_ALARM = POINTER(tagNET_DVR_DEFOCUS_ALARM)

class NET_DVR_TRADEINFO(Structure):
    pass
LPNET_DVR_TRADEINFO = POINTER(NET_DVR_TRADEINFO)
NET_DVR_TRADEINFO._fields_ = [
    # HCNetSDK.h 10732
    ('m_Year', USHORT),
    ('m_Month', USHORT),
    ('m_Day', USHORT),
    ('m_Hour', USHORT),
    ('m_Minute', USHORT),
    ('m_Second', USHORT),
    ('DeviceName', BYTE * 24),
    ('dwChannelNumer', DWORD),
    ('CardNumber', BYTE * 32),
    ('cTradeType', c_char * 12),
    ('dwCash', DWORD),
]

class tagNET_DVR_PLATE_RESULT(Structure):
    pass
tagNET_DVR_PLATE_RESULT._fields_ = [
    # HCNetSDK.h 19433
    ('dwSize', DWORD),
    ('byResultType', BYTE),
    ('byChanIndex', BYTE),
    ('wAlarmRecordID', WORD),
    ('dwRelativeTime', DWORD),
    ('byAbsTime', BYTE * 32),
    ('dwPicLen', DWORD),
    ('dwPicPlateLen', DWORD),
    ('dwVideoLen', DWORD),
    ('byTrafficLight', BYTE),
    ('byPicNum', BYTE),
    ('byDriveChan', BYTE),
    ('byVehicleType', BYTE),
    ('dwBinPicLen', DWORD),
    ('dwCarPicLen', DWORD),
    ('dwFarCarPicLen', DWORD),
    ('pBuffer3', POINTER(BYTE)),
    ('pBuffer4', POINTER(BYTE)),
    ('pBuffer5', POINTER(BYTE)),
    ('byRelaLaneDirectionType', BYTE),
    ('byCarDirectionType', BYTE),
    ('byRes3', BYTE * 6),
    ('struPlateInfo', NET_DVR_PLATE_INFO),
    ('struVehicleInfo', NET_DVR_VEHICLE_INFO),
    ('pBuffer1', POINTER(BYTE)),
    ('pBuffer2', POINTER(BYTE)),
]
NET_DVR_PLATE_RESULT = tagNET_DVR_PLATE_RESULT
LPNET_DVR_PLATE_RESULT = POINTER(tagNET_DVR_PLATE_RESULT)

class NET_DVR_HANDLEEXCEPTION_V30(Structure):
    pass
NET_DVR_HANDLEEXCEPTION_V30._fields_ = [
    # HCNetSDK.h 8296
    ('dwHandleType', DWORD),
    ('byRelAlarmOut', BYTE * 96),
]
LPNET_DVR_HANDLEEXCEPTION_V30 = POINTER(NET_DVR_HANDLEEXCEPTION_V30)

class tagNET_IPC_PIR_ALARMCFG(Structure):
    pass
tagNET_IPC_PIR_ALARMCFG._fields_ = [
    # HCNetSDK.h 29155
    ('byAlarmName', BYTE * 32),
    ('byAlarmHandle', BYTE),
    ('byRes1', BYTE * 3),
    ('struAlarmHandleType', NET_DVR_HANDLEEXCEPTION_V30),
    ('byRelRecordChan', BYTE * 64),
    ('byRes', BYTE * 64),
]
NET_IPC_PIR_ALARMCFG = tagNET_IPC_PIR_ALARMCFG
LPNET_IPC_PIR_ALARMCFG = POINTER(tagNET_IPC_PIR_ALARMCFG)
# HCNetSDK.h 29165

class tagNET_IPC_SINGLE_WIRELESS_ALARMCFG(Structure):
    pass
tagNET_IPC_SINGLE_WIRELESS_ALARMCFG._fields_ = [
    # HCNetSDK.h 29186
    ('byAlarmName', BYTE * 32),
    ('byAlarmHandle', BYTE),
    ('byID', BYTE),
    ('byRes1', BYTE * 2),
    ('struAlarmHandleType', NET_DVR_HANDLEEXCEPTION_V30),
    ('byRelRecordChan', BYTE * 64),
    ('byRes', BYTE * 32),
]
NET_IPC_SINGLE_WIRELESS_ALARMCFG = tagNET_IPC_SINGLE_WIRELESS_ALARMCFG
LPNET_IPC_SINGLE_WIRELESS_ALARMCFG = POINTER(tagNET_IPC_SINGLE_WIRELESS_ALARMCFG)


class tagNET_IPC_CALLHELP_ALARMCFG(Structure):
    pass
tagNET_IPC_CALLHELP_ALARMCFG._fields_ = [
    # HCNetSDK.h 29177
    ('byAlarmHandle', BYTE),
    ('byRes1', BYTE * 3),
    ('struAlarmHandleType', NET_DVR_HANDLEEXCEPTION_V30),
    ('byRelRecordChan', BYTE * 64),
    ('byRes', BYTE * 64),
]
NET_IPC_CALLHELP_ALARMCFG = tagNET_IPC_CALLHELP_ALARMCFG
LPNET_IPC_CALLHELP_ALARMCFG = POINTER(tagNET_IPC_CALLHELP_ALARMCFG)

class tagNET_IPC_AUXALARM_UPLOAD_UNION(Union):
    pass
tagNET_IPC_AUXALARM_UPLOAD_UNION._fields_ = [
    # HCNetSDK.h 29226
    ('uLen', DWORD * 66),
    ('struPIRAlarm', NET_IPC_PIR_ALARMCFG),
    ('struWirelessAlarm', NET_IPC_SINGLE_WIRELESS_ALARMCFG),
    ('struCallHelpAlarm', NET_IPC_CALLHELP_ALARMCFG),
]
NET_IPC_AUXALARM_UPLOAD_UNION = tagNET_IPC_AUXALARM_UPLOAD_UNION
LPNET_IPC_AUXALARM_UPLOAD_UNION = POINTER(tagNET_IPC_AUXALARM_UPLOAD_UNION)

class tagNET_IPC_AUXALARM_RESULT(Structure):
    pass
tagNET_IPC_AUXALARM_RESULT._fields_ = [
    # HCNetSDK.h 29234
    ('dwSize', DWORD),
    ('dwChannel', DWORD),
    ('byAlarmType', BYTE),
    ('byRes1', BYTE * 3),
    ('struAuxAlarm', NET_IPC_AUXALARM_UPLOAD_UNION),
    ('byDeviceID', BYTE * 32),
    ('byRes', BYTE * 32),
]
LPNET_IPC_AUXALARM_RESULT = POINTER(tagNET_IPC_AUXALARM_RESULT)
NET_IPC_AUXALARM_RESULT = tagNET_IPC_AUXALARM_RESULT

class tagNET_VCA_FACESNAP_INFO_ALARM_LOG(Structure):
    pass
tagNET_VCA_FACESNAP_INFO_ALARM_LOG._fields_ = [
    # HCNetSDK.h 25209
    ('dwRelativeTime', DWORD),
    ('dwAbsTime', DWORD),
    ('dwSnapFacePicID', DWORD),
    ('struDevInfo', NET_VCA_DEV_INFO),
    ('byRes', BYTE * 20),
]
NET_VCA_FACESNAP_INFO_ALARM_LOG = tagNET_VCA_FACESNAP_INFO_ALARM_LOG
LPNET_VCA_FACESNAP_INFO_ALARM_LOG = POINTER(tagNET_VCA_FACESNAP_INFO_ALARM_LOG)


class tagNET_VCA_BLACKLIST_INFO_ALARM_LOG(Structure):
    pass
tagNET_VCA_BLACKLIST_INFO_ALARM_LOG._fields_ = [
    # HCNetSDK.h 25202
    ('struBlackListInfo', NET_VCA_BLACKLIST_INFO),
    ('dwBlackListPicID', DWORD),
    ('byRes', BYTE * 20),
]
NET_VCA_BLACKLIST_INFO_ALARM_LOG = tagNET_VCA_BLACKLIST_INFO_ALARM_LOG
LPNET_VCA_BLACKLIST_INFO_ALARM_LOG = POINTER(tagNET_VCA_BLACKLIST_INFO_ALARM_LOG)

class tagNET_DVR_STD_CONFIG(Structure):
    pass
tagNET_DVR_STD_CONFIG._fields_ = [\
    ("lpCondBuffer", LPVOID),
    ("dwCondSize", DWORD),
    ("lpInBuffer", LPVOID),
    ("dwInSize", DWORD),
    ("lpOutBuffer", LPVOID),
    ("dwOutSize", DWORD),
    ("lpStatusBuffer", LPVOID),
    ("dwStatusSize", DWORD),
    ("lpXmlBuffer", LPVOID),
    ("dwXmlSize", DWORD),
    ("byDataType", BYTE),
    ("byRes", BYTE * 23),
    ]
NET_DVR_STD_CONFIG = tagNET_DVR_STD_CONFIG
LPNET_DVR_STD_CONFIG = POINTER(tagNET_DVR_STD_CONFIG)

class tagNET_DVR_POSINFO_OVERLAY(Structure):
    pass
tagNET_DVR_POSINFO_OVERLAY._fields_ = [\
    ("dwSize", DWORD),
    ("byEnable", BYTE),
    ("byBackpackEnanble", BYTE),
    ("bySexEnanble", BYTE),
    ("byCarryEnanble", BYTE),
    ("byRideEnanble", BYTE),
    ("byMaskEnanble", BYTE),
    ("byHatEnanble", BYTE),
    ("bySleeveEnanble", BYTE),
    ("byPantsTypeEnanble", BYTE),
    ("byHairEnanble", BYTE),
    ("byGlassesEnanble", BYTE),
    ("byAgeEnanble", BYTE),
    ("byHeightEnanble", BYTE),
    ("byRes", BYTE * 511),
    ]
NET_DVR_POSINFO_OVERLAY = tagNET_DVR_POSINFO_OVERLAY
LPNET_DVR_POSINFO_OVERLAY = POINTER(tagNET_DVR_POSINFO_OVERLAY)

class tagNET_VCA_FACESNAP_MATCH_ALARM_LOG(Structure):
    pass
tagNET_VCA_FACESNAP_MATCH_ALARM_LOG._fields_ = [
    # HCNetSDK.h 25218
    ('dwSize', DWORD),
    ('fSimilarity', c_float),
    ('struSnapInfoLog', NET_VCA_FACESNAP_INFO_ALARM_LOG),
    ('struBlackListInfoLog', NET_VCA_BLACKLIST_INFO_ALARM_LOG),
    ('byRes', BYTE * 60),
]
LPNET_VCA_FACESNAP_MATCH_ALARM_LOG = POINTER(tagNET_VCA_FACESNAP_MATCH_ALARM_LOG)
NET_VCA_FACESNAP_MATCH_ALARM_LOG = tagNET_VCA_FACESNAP_MATCH_ALARM_LOG


class tagNET_ITS_PLATE_RESULT(Structure):
    pass
tagNET_ITS_PLATE_RESULT._fields_ = [
    # HCNetSDK.h 29897
    ('dwSize', DWORD),
    ('dwMatchNo', DWORD),
    ('byGroupNum', BYTE),
    ('byPicNo', BYTE),
    ('bySecondCam', BYTE),
    ('byFeaturePicNo', BYTE),
    ('byDriveChan', BYTE),
    ('byVehicleType', BYTE),
    ('byDetSceneID', BYTE),
    ('byVehicleAttribute', BYTE),
    ('wIllegalType', WORD),
    ('byIllegalSubType', BYTE * 8),
    ('byPostPicNo', BYTE),
    ('byChanIndex', BYTE),
    ('wSpeedLimit', WORD),
    ('byChanIndexEx', BYTE),
    ('byVehiclePositionControl', BYTE),
    ('struPlateInfo', NET_DVR_PLATE_INFO),
    ('struVehicleInfo', NET_DVR_VEHICLE_INFO),
    ('byMonitoringSiteID', BYTE * 48),
    ('byDeviceID', BYTE * 48),
    ('byDir', BYTE),
    ('byDetectType', BYTE),
    ('byRelaLaneDirectionType', BYTE),
    ('byCarDirectionType', BYTE),
    ('dwCustomIllegalType', DWORD),
    ('pIllegalInfoBuf', POINTER(BYTE)),
    ('byIllegalFromatType', BYTE),
    ('byPendant', BYTE),
    ('byDataAnalysis', BYTE),
    ('byYellowLabelCar', BYTE),
    ('byDangerousVehicles', BYTE),
    ('byPilotSafebelt', BYTE),
    ('byCopilotSafebelt', BYTE),
    ('byPilotSunVisor', BYTE),
    ('byCopilotSunVisor', BYTE),
    ('byPilotCall', BYTE),
    ('byBarrierGateCtrlType', BYTE),
    ('byAlarmDataType', BYTE),
    ('struSnapFirstPicTime', NET_DVR_TIME_V30),
    ('dwIllegalTime', DWORD),
    ('dwPicNum', DWORD),
    ('struPicInfo', NET_ITS_PICTURE_INFO * 6),
]
LPNET_ITS_PLATE_RESULT = POINTER(tagNET_ITS_PLATE_RESULT)
NET_ITS_PLATE_RESULT = tagNET_ITS_PLATE_RESULT



class _tagNET_ITS_ECT_BLACKLIST_(Structure):
    pass
_tagNET_ITS_ECT_BLACKLIST_._fields_ = [
    # HCNetSDK.h 30080
    ('dwSize', DWORD),
    ('dwChannel', DWORD),
    ('bylogicalLaneNo', BYTE),
    ('byRes1', BYTE * 3),
    ('byLaneName', BYTE * 32),
    ('struPlateInfo', NET_DVR_PLATE_INFO),
    ('byRes2', BYTE * 256),
]
LPNET_ITS_ECT_BLACKLIST = POINTER(_tagNET_ITS_ECT_BLACKLIST_)
NET_ITS_ECT_BLACKLIST = _tagNET_ITS_ECT_BLACKLIST_

class NET_DVR_IPDEVINFO(Structure):
    pass
LPNET_DVR_IPDEVINFO = POINTER(NET_DVR_IPDEVINFO)
NET_DVR_IPDEVINFO._fields_ = [
    # HCNetSDK.h 9591
    ('dwEnable', DWORD),
    ('sUserName', BYTE * 32),
    ('sPassword', BYTE * 16),
    ('struIP', NET_DVR_IPADDR),
    ('wDVRPort', WORD),
    ('byRes', BYTE * 34),
]
class NET_DVR_IPCHANINFO(Structure):
    pass
LPNET_DVR_IPCHANINFO = POINTER(NET_DVR_IPCHANINFO)
NET_DVR_IPCHANINFO._fields_ = [
    # HCNetSDK.h 9624
    ('byEnable', BYTE),
    ('byIPID', BYTE),
    ('byChannel', BYTE),
    ('byIPIDHigh', BYTE),
    ('byTransProtocol', BYTE),
    ('byres', BYTE * 31),
]

class NET_DVR_IPALARMININFO(Structure):
    pass
LPNET_DVR_IPALARMININFO = POINTER(NET_DVR_IPALARMININFO)
NET_DVR_IPALARMININFO._fields_ = [
    # HCNetSDK.h 9895
    ('byIPID', BYTE),
    ('byAlarmIn', BYTE),
    ('byRes', BYTE * 18),
]

class NET_DVR_IPALARMOUTINFO(Structure):
    pass
NET_DVR_IPALARMOUTINFO._fields_ = [
    # HCNetSDK.h 9864
    ('byIPID', BYTE),
    ('byAlarmOut', BYTE),
    ('byRes', BYTE * 18),
]
LPNET_DVR_IPALARMOUTINFO = POINTER(NET_DVR_IPALARMOUTINFO)

class tagNET_DVR_IPALARMINFO(Structure):
    pass
tagNET_DVR_IPALARMINFO._fields_ = [
    # HCNetSDK.h 9922
    ('struIPDevInfo', NET_DVR_IPDEVINFO * 32),
    ('byAnalogChanEnable', BYTE * 32),
    ('struIPChanInfo', NET_DVR_IPCHANINFO * 32),
    ('struIPAlarmInInfo', NET_DVR_IPALARMININFO * 128),
    ('struIPAlarmOutInfo', NET_DVR_IPALARMOUTINFO * 64),
]
LPNET_DVR_IPALARMINFO = POINTER(tagNET_DVR_IPALARMINFO)
NET_DVR_IPALARMINFO = tagNET_DVR_IPALARMINFO


class tagNET_DVR_IPDEVINFO_V31(Structure):
    pass
tagNET_DVR_IPDEVINFO_V31._fields_ = [
    # HCNetSDK.h 9597
    ('byEnable', BYTE),
    ('byProType', BYTE),
    ('byEnableQuickAdd', BYTE),
    ('byCameraType', BYTE),
    ('sUserName', BYTE * 32),
    ('sPassword', BYTE * 16),
    ('byDomain', BYTE * 64),
    ('struIP', NET_DVR_IPADDR),
    ('wDVRPort', WORD),
    ('szDeviceID', BYTE * 32),
    ('byEnableTiming', BYTE),
    ('byCertificateValidation', BYTE),
]
LPNET_DVR_IPDEVINFO_V31 = POINTER(tagNET_DVR_IPDEVINFO_V31)
NET_DVR_IPDEVINFO_V31 = tagNET_DVR_IPDEVINFO_V31

class tagNET_DVR_IPALARMINFO_V31(Structure):
    pass
tagNET_DVR_IPALARMINFO_V31._fields_ = [
    # HCNetSDK.h 9932
    ('struIPDevInfo', NET_DVR_IPDEVINFO_V31 * 32),
    ('byAnalogChanEnable', BYTE * 32),
    ('struIPChanInfo', NET_DVR_IPCHANINFO * 32),
    ('struIPAlarmInInfo', NET_DVR_IPALARMININFO * 128),
    ('struIPAlarmOutInfo', NET_DVR_IPALARMOUTINFO * 64),
]
LPNET_DVR_IPALARMINFO_V31 = POINTER(tagNET_DVR_IPALARMINFO_V31)
NET_DVR_IPALARMINFO_V31 = tagNET_DVR_IPALARMINFO_V31

class tagNET_ALARM_RECORDFILE_LOSS(Structure):
    pass
tagNET_ALARM_RECORDFILE_LOSS._fields_ = [
    # HCNetSDK.h 36889
    ('struInspectStart', NET_DVR_TIME_EX),
    ('struInspectEnd', NET_DVR_TIME_EX),
    ('struIP', NET_DVR_IPADDR),
    ('dwChanNo', DWORD),
    ('dwIDIndex', DWORD),
    ('sName', BYTE * 32),
    ('struLossStartTime', NET_DVR_TIME_EX),
    ('struLossEndTime', NET_DVR_TIME_EX),
    ('dwLostNum', DWORD),
    ('byRes', BYTE * 240),
]
LPNET_ALARM_RECORDFILE_LOSS = POINTER(tagNET_ALARM_RECORDFILE_LOSS)
NET_ALARM_RECORDFILE_LOSS = tagNET_ALARM_RECORDFILE_LOSS


class tagNET_ALARM_STREAM_EXCEPTION(Structure):
    pass
tagNET_ALARM_STREAM_EXCEPTION._fields_ = [
    # HCNetSDK.h 36903
    ('struIP', NET_DVR_IPADDR),
    ('dwChanNo', DWORD),
    ('dwIDIndex', DWORD),
    ('sName', BYTE * 32),
    ('byExceptionCase', BYTE),
    ('byRes', BYTE * 307),
]
NET_ALARM_STREAM_EXCEPTION = tagNET_ALARM_STREAM_EXCEPTION
LPNET_ALARM_STREAM_EXCEPTION = POINTER(tagNET_ALARM_STREAM_EXCEPTION)

class tagNET_ALARM_RESOURCE_USAGE(Structure):
    pass
tagNET_ALARM_RESOURCE_USAGE._fields_ = [
    # HCNetSDK.h 36914
    ('byLevel', BYTE),
    ('byRes', BYTE * 491),
]
NET_ALARM_RESOURCE_USAGE = tagNET_ALARM_RESOURCE_USAGE
LPNET_ALARM_RESOURCE_USAGE = POINTER(tagNET_ALARM_RESOURCE_USAGE)
# HCNetSDK.h 36920
class tagNET_ALARM_RECORD_EXCEPTION(Structure):
    pass
tagNET_ALARM_RECORD_EXCEPTION._fields_ = [
    # HCNetSDK.h 36920
    ('byReason', BYTE),
    ('byRes1', BYTE * 3),
    ('sVolumeName', BYTE * 32),
    ('dwVolumeID', DWORD),
    ('byRes', BYTE * 452),
]
NET_ALARM_RECORD_EXCEPTION = tagNET_ALARM_RECORD_EXCEPTION
LPNET_ALARM_RECORD_EXCEPTION = POINTER(tagNET_ALARM_RECORD_EXCEPTION)
class tagNET_ALARM_CVR_SUBINFO_UNION(Union):
    pass
tagNET_ALARM_CVR_SUBINFO_UNION._fields_ = [
    # HCNetSDK.h 36929
    ('byLen', BYTE * 492),
    ('struRecordLost', NET_ALARM_RECORDFILE_LOSS),
    ('struStreamException', NET_ALARM_STREAM_EXCEPTION),
    ('struResourceUsage', NET_ALARM_RESOURCE_USAGE),
    ('struRecordException', NET_ALARM_RECORD_EXCEPTION),
]
NET_ALARM_CVR_SUBINFO_UNION = tagNET_ALARM_CVR_SUBINFO_UNION
LPNET_ALARM_CVR_SUBINFO_UNION = POINTER(tagNET_ALARM_CVR_SUBINFO_UNION)

# HCNetSDK.h 10356
class NET_DVR_PRESETCHAN_INFO(Structure):
    pass
NET_DVR_PRESETCHAN_INFO._fields_ = [
    # HCNetSDK.h 10356
    ('dwEnablePresetChan', DWORD),
    ('dwPresetPointNo', DWORD),
]
LPNET_DVR_PRESETCHAN_INFO = NET_DVR_PRESETCHAN_INFO
# HCNetSDK.h 10362
class NET_DVR_CRUISECHAN_INFO(Structure):
    pass
LPNET_DVR_CRUISECHAN_INFO = NET_DVR_CRUISECHAN_INFO
NET_DVR_CRUISECHAN_INFO._fields_ = [
    # HCNetSDK.h 10362
    ('dwEnableCruiseChan', DWORD),
    ('dwCruiseNo', DWORD),
]
# HCNetSDK.h 10368
class NET_DVR_PTZTRACKCHAN_INFO(Structure):
    pass
NET_DVR_PTZTRACKCHAN_INFO._fields_ = [
    # HCNetSDK.h 10368
    ('dwEnablePtzTrackChan', DWORD),
    ('dwPtzTrackNo', DWORD),
]
LPNET_DVR_PTZTRACKCHAN_INFO = NET_DVR_PTZTRACKCHAN_INFO
# HCNetSDK.h 10371
class tagNET_DVR_PTZ_NOTIFICATION_COND(Structure):
    pass
tagNET_DVR_PTZ_NOTIFICATION_COND._fields_ = [
    # HCNetSDK.h 10371
    ('dwSize', DWORD),
    ('byEventType', WORD),
    ('byRes', BYTE * 2),
    ('dwChannel', DWORD),
    ('byRes1', BYTE * 128),
]
NET_DVR_PTZ_NOTIFICATION_COND = tagNET_DVR_PTZ_NOTIFICATION_COND
LPNET_DVR_PTZ_NOTIFICATION_COND = POINTER(tagNET_DVR_PTZ_NOTIFICATION_COND)
# HCNetSDK.h 10406
class tagNET_DVR_PTZ_NOTIFICATION_CFG(Structure):
    pass
tagNET_DVR_PTZ_NOTIFICATION_CFG._fields_ = [
    # HCNetSDK.h 10406
    ('dwSize', DWORD),
    ('dwEnablePresetChanNum', DWORD),
    ('struPresetChanInfo', NET_DVR_PRESETCHAN_INFO * 512),
    ('dwEnableCruiseChanNum', DWORD),
    ('struCruiseChanInfo', NET_DVR_CRUISECHAN_INFO * 512),
    ('dwEnablePtzTrackChanNum', DWORD),
    ('struPtzTrackInfo', NET_DVR_PTZTRACKCHAN_INFO * 512),
    ('byRes1', BYTE * 1024),
]
NET_DVR_PTZ_NOTIFICATION_CFG = tagNET_DVR_PTZ_NOTIFICATION_CFG
LPNET_DVR_PTZ_NOTIFICATION_CFG = POINTER(tagNET_DVR_PTZ_NOTIFICATION_CFG)
# HCNetSDK.h 10419
class tagNET_DVR_PTZ_NOTIFICATION(Structure):
    pass
tagNET_DVR_PTZ_NOTIFICATION._fields_ = [
    # HCNetSDK.h 10419
    ('dwSize', DWORD),
    ('byEventType', WORD),
    ('byRes', BYTE * 62),
    ('dwEnablePresetChanNum', DWORD),
    ('struPresetChanInfo', NET_DVR_PRESETCHAN_INFO * 512),
    ('dwEnableCruiseChanNum', DWORD),
    ('struCruiseChanInfo', NET_DVR_CRUISECHAN_INFO * 512),
    ('dwEnablePtzTrackChanNum', DWORD),
    ('struPtzTrackInfo', NET_DVR_PTZTRACKCHAN_INFO * 512),
    ('byRes1', BYTE * 1024),
]
LPNET_DVR_PTZ_NOTIFICATION = POINTER(tagNET_DVR_PTZ_NOTIFICATION)
NET_DVR_PTZ_NOTIFICATION = tagNET_DVR_PTZ_NOTIFICATION
class tagNET_DVR_ALARMINFO_DEV_V40(Structure):
    pass
tagNET_DVR_ALARMINFO_DEV_V40._fields_ = [
    # HCNetSDK.h 36940
    ('dwAlarmType', DWORD),
    ('struTime', NET_DVR_TIME),
    ('uSubAlarmInfo', NET_ALARM_CVR_SUBINFO_UNION),
    ('byRes', BYTE * 256),
    ('dwNumber', DWORD),
    ('pNO', POINTER(WORD)),
]
LPNET_DVR_ALARMINFO_DEV_V40 = POINTER(tagNET_DVR_ALARMINFO_DEV_V40)
NET_DVR_ALARMINFO_DEV_V40 = tagNET_DVR_ALARMINFO_DEV_V40

class tagNET_DVR_ALARMINCFG_V40(Structure):
    pass
tagNET_DVR_ALARMINCFG_V40._fields_ = [
    # HCNetSDK.h 10461
    ('dwSize', DWORD),
    ('sAlarmInName', BYTE * 32),
    ('byAlarmType', BYTE),
    ('byAlarmInHandle', BYTE),
    ('byChannel', BYTE),
    ('byInputType', BYTE),
    ('dwHandleType', DWORD),
    ('dwMaxRelAlarmOutChanNum', DWORD),
    ('dwRelAlarmOutChanNum', DWORD),
    ('dwRelAlarmOut', DWORD * 4128),
    ('struAlarmTime', NET_DVR_SCHEDTIME * 8 * 7),
    ('dwMaxRecordChanNum', DWORD),
    ('dwCurRecordChanNum', DWORD),
    ('dwRelRecordChan', DWORD * 512),
    ('dwMaxEnablePtzCtrlNun', DWORD),
    ('dwEnablePresetChanNum', DWORD),
    ('struPresetChanInfo', NET_DVR_PRESETCHAN_INFO * 512),
    ('byPresetDurationTime', BYTE * 512),
    ('byRes2', BYTE * 4),
    ('dwEnableCruiseChanNum', DWORD),
    ('struCruiseChanInfo', NET_DVR_CRUISECHAN_INFO * 512),
    ('dwEnablePtzTrackChanNum', DWORD),
    ('struPtzTrackInfo', NET_DVR_PTZTRACKCHAN_INFO * 512),
    ('wEventType', WORD * 64),
    ('byRes', BYTE * 128),
]
NET_DVR_ALARMINCFG_V40 = tagNET_DVR_ALARMINCFG_V40
LPNET_DVR_ALARMINCFG_V40 = POINTER(tagNET_DVR_ALARMINCFG_V40)
class NET_DVR_ALARMINCFG_V30(Structure):
    pass
LPNET_DVR_ALARMINCFG_V30 = POINTER(NET_DVR_ALARMINCFG_V30)
NET_DVR_ALARMINCFG_V30._fields_ = [
    # HCNetSDK.h 10521
    ('dwSize', DWORD),
    ('sAlarmInName', BYTE * 32),
    ('byAlarmType', BYTE),
    ('byAlarmInHandle', BYTE),
    ('byChannel', BYTE),
    ('byInputType', BYTE),
    ('struAlarmHandleType', NET_DVR_HANDLEEXCEPTION_V30),
    ('struAlarmTime', NET_DVR_SCHEDTIME * 8 * 7),
    ('byRelRecordChan', BYTE * 64),
    ('byEnablePreset', BYTE * 64),
    ('byPresetNo', BYTE * 64),
    ('byRes2', BYTE * 192),
    ('byEnableCruise', BYTE * 64),
    ('byCruiseNo', BYTE * 64),
    ('byEnablePtzTrack', BYTE * 64),
    ('byPTZTrack', BYTE * 64),
    ('byRes3', BYTE * 16),
]
# HCNetSDK.h 10525
class tagNET_DVR_ALARMINFO_FIXED_HEADER(Structure):
    pass
# HCNetSDK.h 10534
class N33tagNET_DVR_ALARMINFO_FIXED_HEADER4DOT_52E(Union):
    pass
# HCNetSDK.h 10537
class N33tagNET_DVR_ALARMINFO_FIXED_HEADER4DOT_524DOT_53E(Structure):
    pass
N33tagNET_DVR_ALARMINFO_FIXED_HEADER4DOT_524DOT_53E._fields_ = [
    # HCNetSDK.h 10537
    ('dwAlarmInputNo', DWORD),
    ('dwTrigerAlarmOutNum', DWORD),
    ('dwTrigerRecordChanNum', DWORD),
]
# HCNetSDK.h 10543
class N33tagNET_DVR_ALARMINFO_FIXED_HEADER4DOT_524DOT_54E(Structure):
    pass
N33tagNET_DVR_ALARMINFO_FIXED_HEADER4DOT_524DOT_54E._fields_ = [
    # HCNetSDK.h 10543
    ('dwAlarmChanNum', DWORD),
    ('dwPicLen', DWORD),
    ('byPicURL', BYTE),    #图片数据采用URL方式 0-二进制图片数据，1-图片数据走URL方式
    ('byTarget', BYTE),
    ('byRes1', BYTE * 2),
    ('pDataBuff', POINTER(c_char)),
]
# HCNetSDK.h 10557
class N33tagNET_DVR_ALARMINFO_FIXED_HEADER4DOT_524DOT_55E(Structure):
    pass
N33tagNET_DVR_ALARMINFO_FIXED_HEADER4DOT_524DOT_55E._fields_ = [
    # HCNetSDK.h 10557
    ('dwAlarmHardDiskNum', DWORD),
]
# HCNetSDK.h 10561
class N33tagNET_DVR_ALARMINFO_FIXED_HEADER4DOT_524DOT_56E(Structure):
    pass
N33tagNET_DVR_ALARMINFO_FIXED_HEADER4DOT_524DOT_56E._fields_ = [
    # HCNetSDK.h 10561
    ('bySubAlarmType', BYTE),
    ('byRes1', BYTE * 3),
    ('struRecordEndTime', NET_DVR_TIME_EX),
]
# HCNetSDK.h 10567
class N33tagNET_DVR_ALARMINFO_FIXED_HEADER4DOT_524DOT_57E(Structure):
    pass
N33tagNET_DVR_ALARMINFO_FIXED_HEADER4DOT_524DOT_57E._fields_ = [
    # HCNetSDK.h 10567
    ('fVoltageValue', c_float),
    ('byVoltageAlarmType', BYTE),
    ('byRes1', BYTE * 3),
]
# HCNetSDK.h 10574
class N33tagNET_DVR_ALARMINFO_FIXED_HEADER4DOT_524DOT_58E(Structure):
    pass
N33tagNET_DVR_ALARMINFO_FIXED_HEADER4DOT_524DOT_58E._fields_ = [
    # HCNetSDK.h 10574
    ('fTemperature', c_float),
    ('dwCustomInfoLength', DWORD),
    ('pCustomInfo', POINTER(BYTE)),
    ('byType', BYTE),
    ('byDeicingEnabled', BYTE),
    ('byRes2', BYTE * 2),
    ('dwChannel', DWORD),
]
# HCNetSDK.h 10585
class N33tagNET_DVR_ALARMINFO_FIXED_HEADER4DOT_524DOT_59E(Structure):
    pass
N33tagNET_DVR_ALARMINFO_FIXED_HEADER4DOT_524DOT_59E._fields_ = [
    # HCNetSDK.h 10585
    ('byExceptionType', BYTE),
]
# HCNetSDK.h 10590
class N33tagNET_DVR_ALARMINFO_FIXED_HEADER4DOT_524DOT_60E(Structure):
    pass
N33tagNET_DVR_ALARMINFO_FIXED_HEADER4DOT_524DOT_60E._fields_ = [
    # HCNetSDK.h 10590
    ('struAlarmTime', NET_DVR_TIME_EX),
    ('byExceptionType', BYTE),
    ('byRes1', BYTE * 3),
]
N33tagNET_DVR_ALARMINFO_FIXED_HEADER4DOT_52E._fields_ = [
    # HCNetSDK.h 10534
    ('byUnionLen', BYTE * 116),
    ('struIOAlarm', N33tagNET_DVR_ALARMINFO_FIXED_HEADER4DOT_524DOT_53E),
    ('struAlarmChannel', N33tagNET_DVR_ALARMINFO_FIXED_HEADER4DOT_524DOT_54E),
    ('struAlarmHardDisk', N33tagNET_DVR_ALARMINFO_FIXED_HEADER4DOT_524DOT_55E),
    ('struRecordingHost', N33tagNET_DVR_ALARMINFO_FIXED_HEADER4DOT_524DOT_56E),
    ('struVoltageInstable', N33tagNET_DVR_ALARMINFO_FIXED_HEADER4DOT_524DOT_57E),
    ('struPTLocking', N33tagNET_DVR_ALARMINFO_FIXED_HEADER4DOT_524DOT_58E),
    ('struLogException', N33tagNET_DVR_ALARMINFO_FIXED_HEADER4DOT_524DOT_59E),
    ('struAbnormalReboot', N33tagNET_DVR_ALARMINFO_FIXED_HEADER4DOT_524DOT_60E),
]
tagNET_DVR_ALARMINFO_FIXED_HEADER._fields_ = [
    # HCNetSDK.h 10525
    ('dwAlarmType', DWORD),
    ('struAlarmTime', NET_DVR_TIME_EX),
    ('uStruAlarm', N33tagNET_DVR_ALARMINFO_FIXED_HEADER4DOT_52E),
    ('pRes', POINTER(DWORD)),
    ('byTimeDiffFlag', BYTE),
    ('cTimeDifferenceH', c_char),
    ('cTimeDifferenceM', c_char),
    ('byRes', BYTE),
    ('wDevInfoIvmsChannel', WORD),
    ('byRes2', BYTE * 2),
]
LPNET_DVR_ALARM_FIXED_HEADER = POINTER(tagNET_DVR_ALARMINFO_FIXED_HEADER)
NET_DVR_ALRAM_FIXED_HEADER = tagNET_DVR_ALARMINFO_FIXED_HEADER
# HCNetSDK.h 10608
class NET_DVR_ALARMINFO_V40(Structure):
    pass
NET_DVR_ALARMINFO_V40._fields_ = [
    # HCNetSDK.h 10608
    ('struAlarmFixedHeader', NET_DVR_ALRAM_FIXED_HEADER),
    ('pAlarmData', POINTER(DWORD)),
]
LPNET_DVR_ALARMINFO_V40 = POINTER(NET_DVR_ALARMINFO_V40)
class tagNET_DVR_CVR_ALARM(Structure):
    pass
tagNET_DVR_CVR_ALARM._fields_ = [
    # HCNetSDK.h 34373
    ('szFirstType', c_char * 32),
    ('szFirstIndex', c_char * 32),
    ('szSecondType', c_char * 32),
    ('struTime', NET_DVR_TIME),
    ('byStatus', BYTE),
    ('byAlarmLevel', BYTE),
    ('byRes1', BYTE * 2),
    ('szSecondIndex', c_char * 32),
    ('szThirdType', c_char * 32),
    ('szThirdIndex', c_char * 32),
    ('szFourthType', c_char * 32),
    ('szFourthIndex', c_char * 32),
    ('byRes2', BYTE * 92),
]
LPNET_DVR_CVR_ALARM = POINTER(tagNET_DVR_CVR_ALARM)
NET_DVR_CVR_ALARM = tagNET_DVR_CVR_ALARM


class tagNET_ITS_SINGLE_DEVICE_INFO(Structure):
    pass
tagNET_ITS_SINGLE_DEVICE_INFO._fields_ = [
    # HCNetSDK.h 30105
    ('dwDeviceType', DWORD),
    ('dwDirID', DWORD),
    ('dwLaneID', DWORD),
    ('dwDeviceState', DWORD),
    ('byDeviceName', BYTE * 32),
    ('byDeviceID', BYTE * 48),
    ('struTriggerTime', NET_DVR_TIME_V30),
    ('byRelateChan', BYTE),
    ('byRes', BYTE * 3),
]
LPNET_ITS_SINGLE_DEVICE_INFO = POINTER(tagNET_ITS_SINGLE_DEVICE_INFO)
NET_ITS_SINGLE_DEVICE_INFO = tagNET_ITS_SINGLE_DEVICE_INFO

class tagNET_ITS_ROADINFO(Structure):
    pass
tagNET_ITS_ROADINFO._fields_ = [
    # HCNetSDK.h 30121
    ('dwSize', DWORD),
    ('dwChannel', DWORD),
    ('byTriggerMode', BYTE),
    ('byRes1', BYTE * 3),
    ('dwDeviceNum', DWORD),
    ('byMonitoringSiteID', BYTE * 48),
    ('byRoadInfo', BYTE * 48),
    ('struSingleDevice', NET_ITS_SINGLE_DEVICE_INFO * 32),
    ('byRes', BYTE * 16),
]
LPNET_ITS_ROADINFO = POINTER(tagNET_ITS_ROADINFO)
NET_ITS_ROADINFO = tagNET_ITS_ROADINFO

class tagNET_DVR_LAMP_STATE(Structure):
    pass
tagNET_DVR_LAMP_STATE._fields_ = [
    # HCNetSDK.h 32759
    ('byFlicker', BYTE),
    ('byParkingIndex', BYTE),
    ('byRes1', BYTE * 2),
    ('dwIONo', DWORD),
    ('byRes2', BYTE * 8),
]
NET_DVR_LAMP_STATE = tagNET_DVR_LAMP_STATE
LPNET_DVR_LAMP_STATE = POINTER(tagNET_DVR_LAMP_STATE)

class tagNET_DVR_EXTERNAL_CONTROL_ALARM(Structure):
    pass
tagNET_DVR_EXTERNAL_CONTROL_ALARM._fields_ = [
    # HCNetSDK.h 32786
    ('dwSize', DWORD),
    ('dwChannelNo', DWORD),
    ('struLampStateCtrl', NET_DVR_LAMP_STATE),
    ('struExternalBeginTime', NET_DVR_TIME),
    ('byRes1', BYTE * 64),
]
LPNET_DVR_EXTERNAL_CONTROL_ALARM = POINTER(tagNET_DVR_EXTERNAL_CONTROL_ALARM)
NET_DVR_EXTERNAL_CONTROL_ALARM = tagNET_DVR_EXTERNAL_CONTROL_ALARM

class tagNET_DVR_SCREENALARMCFG(Structure):
    pass
tagNET_DVR_SCREENALARMCFG._fields_ = [
    # HCNetSDK.h 25852
    ('dwSize', DWORD),
    ('byAlarmType', BYTE),
    ('byBoardType', BYTE),
    ('bySubException', BYTE),
    ('byRes1', BYTE),
    ('wStartInputNum', WORD),
    ('wEndInputNum', WORD),
    ('byRes2', BYTE * 16),
]
LPNET_DVR_SCREENALARMCFG = POINTER(tagNET_DVR_SCREENALARMCFG)
NET_DVR_SCREENALARMCFG = tagNET_DVR_SCREENALARMCFG

class tagNET_DVR_DVCS_STATE_ALARM(Structure):
    pass
tagNET_DVR_DVCS_STATE_ALARM._fields_ = [
    # HCNetSDK.h 29579
    ('dwSize', DWORD),
    ('byAlarmType', BYTE),
    ('byDeviceType', BYTE),
    ('byWallNo', BYTE),
    ('byDeviceChanIndex', BYTE),
    ('dwDeviceIndex', DWORD),
    ('wResolutionX', WORD),
    ('wResolutionY', WORD),
    ('wTemperature', WORD),
    ('byRes', BYTE * 86),
]
NET_DVR_DVCS_STATE_ALARM = tagNET_DVR_DVCS_STATE_ALARM
LPNET_DVR_DVCS_STATE_ALARM = POINTER(tagNET_DVR_DVCS_STATE_ALARM)


class tagNET_DVR_ALARMHOST_POINT_VALUE(Structure):
    pass
tagNET_DVR_ALARMHOST_POINT_VALUE._fields_ = [
    # HCNetSDK.h 34745
    ('byChanType', BYTE),
    ('byPointType', BYTE),
    ('byRes1', BYTE * 2),
    ('dwChanNo', DWORD),
    ('dwSubChanNo', DWORD),
    ('dwVariableNo', DWORD),
    ('dwPointNo', DWORD),
    ('iValue', c_int),
    ('byRes', BYTE * 16),
]
NET_DVR_ALARMHOST_POINT_VALUE = tagNET_DVR_ALARMHOST_POINT_VALUE
LPNET_DVR_ALARMHOST_POINT_VALUE = POINTER(tagNET_DVR_ALARMHOST_POINT_VALUE)

class tagNET_DVR_ALARMHOST_DATA_UNION(Union):
    pass
tagNET_DVR_ALARMHOST_DATA_UNION._fields_ = [
    # HCNetSDK.h 34758
    ('byLength', BYTE * 40),
    ('struPointValue', NET_DVR_ALARMHOST_POINT_VALUE),
]
LPNET_DVR_ALARMHOST_DATA_UNION = POINTER(tagNET_DVR_ALARMHOST_DATA_UNION)
NET_DVR_ALARMHOST_DATA_UNION = tagNET_DVR_ALARMHOST_DATA_UNION

class tagNET_DVR_ALARMHOST_DATA_UPLOAD(Structure):
    pass
tagNET_DVR_ALARMHOST_DATA_UPLOAD._fields_ = [
    # HCNetSDK.h 34764
    ('dwSize', DWORD),
    ('byDataType', BYTE),
    ('byRes1', BYTE * 3),
    ('struAlarmData', NET_DVR_ALARMHOST_DATA_UNION),
    ('byRes2', BYTE * 32),
]
NET_DVR_ALARMHOST_DATA_UPLOAD = tagNET_DVR_ALARMHOST_DATA_UPLOAD
LPNET_DVR_ALARMHOST_DATA_UPLOAD = POINTER(tagNET_DVR_ALARMHOST_DATA_UPLOAD)

class tagNET_DVR_I_FRAME(Structure):
    pass
tagNET_DVR_I_FRAME._fields_ = [
    ('dwSize', DWORD),
    ('sStreamID', BYTE * 32),
    ('dwChan', DWORD),
    ('byStreamType', BYTE),
    ('byRes', BYTE * 63),
]
NET_DVR_I_FRAME = tagNET_DVR_I_FRAME
LPNET_DVR_I_FRAME = POINTER(tagNET_DVR_I_FRAME)

class tagNET_DVR_ACS_EVENT_INFO(Structure):
    pass
tagNET_DVR_ACS_EVENT_INFO._fields_ = [
    # HCNetSDK.h 39531
    ('dwSize', DWORD),
    ('byCardNo', BYTE * 32),
    ('byCardType', BYTE),
    ('byWhiteListNo', BYTE),
    ('byReportChannel', BYTE),
    ('byCardReaderKind', BYTE),
    ('dwCardReaderNo', DWORD),
    ('dwDoorNo', DWORD),
    ('dwVerifyNo', DWORD),
    ('dwAlarmInNo', DWORD),
    ('dwAlarmOutNo', DWORD),
    ('dwCaseSensorNo', DWORD),
    ('dwRs485No', DWORD),
    ('dwMultiCardGroupNo', DWORD),
    ('wAccessChannel', WORD),
    ('byDeviceNo', BYTE),
    ('byDistractControlNo', BYTE),
    ('dwEmployeeNo', DWORD),
    ('wLocalControllerID', WORD),
    ('byInternetAccess', BYTE),
    ('byType', BYTE),
    ('byMACAddr', BYTE * 6),
    ('bySwipeCardType', BYTE),
    ('byRes2', BYTE),
    ('dwSerialNo', DWORD),
    ('byChannelControllerID', BYTE),
    ('byChannelControllerLampID', BYTE),
    ('byChannelControllerIRAdaptorID', BYTE),
    ('byChannelControllerIREmitterID', BYTE),
    ('byRes', BYTE * 4),
]
NET_DVR_ACS_EVENT_INFO = tagNET_DVR_ACS_EVENT_INFO
LPNET_DVR_ACS_EVENT_INFO = POINTER(tagNET_DVR_ACS_EVENT_INFO)

class tagNET_DVR_ACS_ALARM_INFO(Structure):
    pass
tagNET_DVR_ACS_ALARM_INFO._fields_ = [
    # HCNetSDK.h 39576
    ('dwSize', DWORD),
    ('dwMajor', DWORD),
    ('dwMinor', DWORD),
    ('struTime', NET_DVR_TIME),
    ('sNetUser', BYTE * 16),
    ('struRemoteHostAddr', NET_DVR_IPADDR),
    ('struAcsEventInfo', NET_DVR_ACS_EVENT_INFO),
    ('dwPicDataLen', DWORD),
    ('pPicData', STRING),
    ('wInductiveEventType', WORD),
    ('byPicTransType', BYTE),
    ('byRes1', BYTE),
    ('dwIOTChannelNo', DWORD),
    ('pAcsEventInfoExtend', STRING),
    ('byAcsEventInfoExtend', BYTE),
    ('byTimeType', BYTE),
    ('byRes', BYTE * 10),
]
NET_DVR_ACS_ALARM_INFO = tagNET_DVR_ACS_ALARM_INFO
LPNET_DVR_ACS_ALARM_INFO = POINTER(tagNET_DVR_ACS_ALARM_INFO)


class tagNET_DVR_PARK_INFO(Structure):
    pass
tagNET_DVR_PARK_INFO._fields_ = [
    # HCNetSDK.h 35106
    ('sPlateNo', c_char * 32),
    ('sParkIndex', c_char * 32),
    ('byRes', BYTE * 64),
]
LPNET_DVR_PARK_INFO = POINTER(tagNET_DVR_PARK_INFO)
NET_DVR_PARK_INFO = tagNET_DVR_PARK_INFO

class tagNET_DVR_CROSSLINE_ALARM(Structure):
    pass
tagNET_DVR_CROSSLINE_ALARM._fields_ = [
    # HCNetSDK.h 35114
    ('dwSize', DWORD),
    ('struDevInfo', NET_VCA_DEV_INFO),
    ('struTriggerTime', NET_DVR_TIME_EX),
    ('struParkInfo', NET_DVR_PARK_INFO),
    ('byRes1', BYTE * 128),
]
LPNET_DVR_CROSSLINE_ALARM = POINTER(tagNET_DVR_CROSSLINE_ALARM)
NET_DVR_CROSSLINE_ALARM = tagNET_DVR_CROSSLINE_ALARM

class tagNET_DVR_VEHICLE_RECOG_RESULT(Structure):
    pass
tagNET_DVR_VEHICLE_RECOG_RESULT._fields_ = [
    # HCNetSDK.h 41102
    ('dwSize', DWORD),
    ('sDataIndex', c_char * 64),
    ('wTaskNo', WORD),
    ('byRes', BYTE * 2),
    ('struPlateRect', NET_VCA_RECT),
    ('sLicense', c_char * 16),
    ('byVehicleType', BYTE),
    ('byColorDepth', BYTE),
    ('byColor', BYTE),
    ('byVehicleLogoRecog', BYTE),
    ('byVehicleSubLogoRecog', BYTE),
    ('byPilotSafebelt', BYTE),
    ('byCopilotSafebelt', BYTE),
    ('byPilotSunVisor', BYTE),
    ('byCopilotSunVisor', BYTE),
    ('byVehicleModel', BYTE),
    ('wVehicleLogoRecog', WORD),
    ('byRes1', BYTE * 251),
    ('byDataType', BYTE),
    ('dwPicType', DWORD),
    ('pVehicleBuffer', POINTER(BYTE)),
    ('dwVehicleBufferLen', DWORD),
    ('pPlateBuffer', POINTER(BYTE)),
    ('dwPlateBufferLen', DWORD),
    ('pPilotFaceBuffer', POINTER(BYTE)),
    ('dwPilotFaceBufferLen', DWORD),
    ('pCopilotFaceBuffer', POINTER(BYTE)),
    ('dwCopilotFaceBufferLen', DWORD),
    ('pPilotSafebeltBuffer', POINTER(BYTE)),
    ('dwPilotSafebeltBufferLen', DWORD),
    ('pCopilotSafebeltBuffer', POINTER(BYTE)),
    ('dwCopilotSafebeltBufferLen', DWORD),
    ('struVehicleRect', NET_VCA_RECT),
    ('struPilotRect', NET_VCA_RECT),
    ('struCopilotRect', NET_VCA_RECT),
    ('pJsonBuffer', POINTER(BYTE)),
    ('dwJsonBufferLen', DWORD),
    ('dwPostID', DWORD),
    ('struPostTime', NET_DVR_TIME_V30),
    ('Res2', BYTE * 56),
]
LPNET_DVR_VEHICLE_RECOG_RESULT = POINTER(tagNET_DVR_VEHICLE_RECOG_RESULT)
NET_DVR_VEHICLE_RECOG_RESULT = tagNET_DVR_VEHICLE_RECOG_RESULT

class tagNET_DVR_ALARM_RADARINFO(Structure):
    pass
tagNET_DVR_ALARM_RADARINFO._fields_ = [
    # HCNetSDK.h 40371
    ('dwSize', DWORD),
    ('dwRadarTriggerTimeSecond', DWORD),
    ('dwRadarTriggerTimeMSecond', DWORD),
    ('dwVedioTriggerTimeSecond', DWORD),
    ('dwVedioTriggerTimeMSecond', DWORD),
    ('dwVedioRadarDiffTimeMSecond', DWORD),
    ('dwRadarSpeed', DWORD),
    ('byRes', BYTE * 16),
]
LPNET_DVR_ALARM_RADARINFO = POINTER(tagNET_DVR_ALARM_RADARINFO)
NET_DVR_ALARM_RADARINFO = tagNET_DVR_ALARM_RADARINFO
# HCNetSDK.h 40384

class tagNET_DVR_TPS_PARAM(Structure):
    pass
tagNET_DVR_TPS_PARAM._fields_ = [
    # HCNetSDK.h 39769
    ('byStart', BYTE),
    ('byCMD', BYTE),
    ('byRes', BYTE * 2),
    ('wDeviceID', WORD),
    ('wDataLen', WORD),
    ('byLane', BYTE),
    ('bySpeed', BYTE),
    ('byLaneState', BYTE),
    ('byQueueLen', BYTE),
    ('wLoopState', WORD),
    ('wStateMask', WORD),
    ('dwDownwardFlow', DWORD),
    ('dwUpwardFlow', DWORD),
    ('byJamLevel', BYTE),
    ('byRes1', BYTE * 11),
]
NET_DVR_TPS_PARAM = tagNET_DVR_TPS_PARAM
LPNET_DVR_TPS_PARAM = POINTER(tagNET_DVR_TPS_PARAM)

class tagNET_DVR_TPS_REAL_TIME_INFO(Structure):
    pass
tagNET_DVR_TPS_REAL_TIME_INFO._fields_ = [
    # HCNetSDK.h 39789
    ('dwSize', DWORD),
    ('dwChan', DWORD),
    ('struTime', NET_DVR_TIME_V30),
    ('struTPSRealTimeInfo', NET_DVR_TPS_PARAM),
    ('byRes', BYTE * 24),
]
LPNET_DVR_TPS_REAL_TIME_INFO = POINTER(tagNET_DVR_TPS_REAL_TIME_INFO)
NET_DVR_TPS_REAL_TIME_INFO = tagNET_DVR_TPS_REAL_TIME_INFO

class tagNET_DVR_TPS_STATISTICS_INFO(Structure):
    pass
tagNET_DVR_TPS_STATISTICS_INFO._fields_ = [
    # HCNetSDK.h 39837
    ('dwSize', DWORD),
    ('dwChan', DWORD),
    ('struTPSStatisticsInfo', NET_DVR_TPS_STATISTICS_PARAM),
    ('byRes', BYTE * 128),
]
NET_DVR_TPS_STATISTICS_INFO = tagNET_DVR_TPS_STATISTICS_INFO
LPNET_DVR_TPS_STATISTICS_INFO = POINTER(tagNET_DVR_TPS_STATISTICS_INFO)


# HCNetSDK.h 15340
class N25tagNET_DVR_PDC_ALRAM_INFO5DOT_263E(Union):
    pass
# HCNetSDK.h 15342
class N25tagNET_DVR_PDC_ALRAM_INFO5DOT_2635DOT_264E(Structure):
    pass
N25tagNET_DVR_PDC_ALRAM_INFO5DOT_2635DOT_264E._fields_ = [
    # HCNetSDK.h 15342
    ('dwRelativeTime', DWORD),
    ('dwAbsTime', DWORD),
    ('byTimeDiffFlag', BYTE),
    ('cTimeDifferenceH', c_char),
    ('cTimeDifferenceM', c_char),
    ('byRes', BYTE * 89),
]
# HCNetSDK.h 15351
class N25tagNET_DVR_PDC_ALRAM_INFO5DOT_2635DOT_265E(Structure):
    pass
N25tagNET_DVR_PDC_ALRAM_INFO5DOT_2635DOT_265E._fields_ = [
    # HCNetSDK.h 15351
    ('tmStart', NET_DVR_TIME),
    ('tmEnd', NET_DVR_TIME),
    ('byTimeDifferenceFlag', BYTE),
    ('cStartTimeDifferenceH', c_char),
    ('cStartTimeDifferenceM', c_char),
    ('cStopTimeDifferenceH', c_char),
    ('cStopTimeDifferenceM', c_char),
    ('byRes', BYTE * 87),
]
N25tagNET_DVR_PDC_ALRAM_INFO5DOT_263E._fields_ = [
    # HCNetSDK.h 15340
    ('struStatFrame', N25tagNET_DVR_PDC_ALRAM_INFO5DOT_2635DOT_264E),
    ('struStatTime', N25tagNET_DVR_PDC_ALRAM_INFO5DOT_2635DOT_265E),
]


class tagNET_DVR_AUDIOEXCEPTION_ALARM(Structure):
    pass
tagNET_DVR_AUDIOEXCEPTION_ALARM._fields_ = [
    # HCNetSDK.h 18570
    ('dwSize', DWORD),
    ('byAlarmType', BYTE),
    ('byRes1', BYTE),
    ('wAudioDecibel', WORD),
    ('struDevInfo', NET_VCA_DEV_INFO),
    ('byRes', BYTE * 64),
]
NET_DVR_AUDIOEXCEPTION_ALARM = tagNET_DVR_AUDIOEXCEPTION_ALARM
LPNET_DVR_AUDIOEXCEPTION_ALARM = POINTER(tagNET_DVR_AUDIOEXCEPTION_ALARM)

class tagNET_DVR_FIND_PICTURE_PARAM(Structure):
    pass
tagNET_DVR_FIND_PICTURE_PARAM._fields_ = [
    # HCNetSDK.h 23762
    ('dwSize', DWORD),
    ('lChannel', LONG),
    ('byFileType', BYTE),
    ('byNeedCard', BYTE),
    ('byProvince', BYTE),
    ('byRes', BYTE),
    ('sCardNum', BYTE * 40),
    ('struStartTime', NET_DVR_TIME),
    ('struStopTime', NET_DVR_TIME),
    ('dwTrafficType', DWORD),
    ('dwVehicleType', DWORD),
    ('dwIllegalType', DWORD),
    ('byLaneNo', BYTE),
    ('bySubHvtType', BYTE),
    ('byRes2', BYTE * 2),
    ('sLicense', c_char * 16),
    ('byRegion', BYTE),
    ('byCountry', BYTE),
    ('byArea', BYTE),
    ('byISO8601', BYTE),
    ('cStartTimeDifferenceH', c_char),
    ('cStartTimeDifferenceM', c_char),
    ('cStopTimeDifferenceH', c_char),
    ('cStopTimeDifferenceM', c_char),
]
NET_DVR_FIND_PICTURE_PARAM = tagNET_DVR_FIND_PICTURE_PARAM
LPNET_DVR_FIND_PICTURE_PARAM = POINTER(tagNET_DVR_FIND_PICTURE_PARAM)

class NET_DVR_FIND_PICTURE(Structure):
    pass
LPNET_DVR_FIND_PICTURE = POINTER(NET_DVR_FIND_PICTURE)
NET_DVR_FIND_PICTURE._fields_ = [
    # HCNetSDK.h 23829
    ('sFileName', c_char * 64),
    ('struTime', NET_DVR_TIME),
    ('dwFileSize', DWORD),
    ('sCardNum', c_char * 40),
    ('byPlateColor', BYTE),
    ('byVehicleLogo', BYTE),
    ('byEventSearchStatus', BYTE),
    ('byRecogResult', BYTE),
    ('sLicense', c_char * 16),
    ('byRes', BYTE * 12),
]

# HCNetSDK.h 12686
class tagNET_MATRIX_PASSIVEMODE(Structure):
    pass
tagNET_MATRIX_PASSIVEMODE._fields_ = [
    # HCNetSDK.h 12686
    ('wTransProtol', WORD),
    ('wPassivePort', WORD),
    ('struMcastIP', NET_DVR_IPADDR),
    ('byStreamType', BYTE),
    ('byRes', BYTE * 7),
]
NET_DVR_MATRIX_PASSIVEMODE = tagNET_MATRIX_PASSIVEMODE
LPNET_DVR_MATRIX_PASSIVEMODE = POINTER(tagNET_MATRIX_PASSIVEMODE)

#########公共字典####################
# 人体属性参数
HumanAgeGroupEnum = {
    1: "ENUM_AGE_GROUP_INFANT",
    2: "ENUM_AGE_GROUP_CHILD",
    3: "ENUM_AGE_GROUP_YOUNGSTER",
    4: "ENUM_AGE_GROUP_ADOLESCENT",
    5: "ENUM_AGE_GROUP_YOUTH",
    6: "ENUM_AGE_GROUP_PRIME",
    7: "ENUM_AGE_GROUP_MIDLIFE",
    8: "ENUM_AGE_GROUP_MIDAGE",
    9: "ENUM_AGE_GROUP_OLD",
    0xffffffff: "all",
}

reverse_HumanAgeGroupEnum = reverse(HumanAgeGroupEnum)

# 客流量统计结果
Mode = {
    0: "SingleFrame",
    1: "MinimumTime",
}

# 设备返回
Smart = {
    0: "iDS",
    1: "Smart",
}

# 是否戴眼镜
Glass = {
    'False': 1,
    'True': 2
}

# 图片命名规则
PicRuleNameDict = {
    0: "nothing",
    1: "PICNAME_ITEM_PARK_DEV_IP",
    2: "PICNAME_ITEM_PARK_PLATE_NO",
    3: "PICNAME_ITEM_PARK_TIME",
    4: "PICNAME_ITEM_PARK_INDEX",
    5: "PICNAME_ITEM_PARK_STATUS",
    6: "PICNAME_ITEM_BUILDING_NUMBER",
    7: "PICNAME_ITEM_OUTDOOR_UNIT_ID",
    8: "PICNAME_ITEM_UNLOCK_TYPE",
    9: "PICNAME_ITEM_DEVICE_NAME",
    10: "PICNAME_ITEM_PERIOD_NO",
    11: "PICNAME_ITEM_DEV_INDEX",
}

reverse_PicRuleNameDict = reverse(PicRuleNameDict)

ptz_command_map = {
    'LIGHT_PWRON': 2,          # 接通灯光电源
    'WIPER_PWRON': 3,          # 接通雨刷开关
    'FAN_PWRON': 4,            # 接通风扇开关
    'HEATER_PWRON': 5,         # 接通加热器开关
    'AUX_PWRON1': 6,           # 接通辅助设备开关
    'AUX_PWRON2': 7,           # 接通辅助设备开关
    'ZOOM_IN': 11,             # 焦距以速度SS变大(倍率变大)
    'ZOOM_OUT': 12,            # 焦距以速度SS变小(倍率变小)
    'FOCUS_NEAR': 13,          # 焦点以速度SS前调
    'FOCUS_FAR': 14,           # 焦点以速度SS后调
    'IRIS_OPEN': 15,           # 光圈以速度SS扩大
    'IRIS_CLOSE': 16,          # 光圈以速度SS缩小
    'TILT_UP': 21,             # 云台以SS的速度上仰
    'TILT_DOWN': 22,           # 云台以SS的速度下俯
    'PAN_LEFT': 23,            # 云台以SS的速度左转
    'PAN_RIGHT': 24,           # 云台以SS的速度右转
    'UP_LEFT': 25,             # 云台以SS的速度上仰和左转
    'UP_RIGHT': 26,            # 云台以SS的速度上仰和右转
    'DOWN_LEFT': 27,           # 云台以SS的速度下俯和左转
    'DOWN_RIGHT': 28,          # 云台以SS的速度下俯和右转
    'PAN_AUTO': 29,            # 云台以SS的速度左右自动扫描
}

log_minor_type_map = {
    'All': {'All': 0x0},
    'Alarm': {
        'All': 0x0,
        'ALARM_IN': 0x1,                             # 报警输入 */
        'ALARM_OUT': 0x2,                            # 报警输出 */
        'MOTDET_START': 0x3,                         # 移动侦测报警开始 */
        'MOTDET_STOP': 0x4,                          # 移动侦测报警结束 */
        'HIDE_ALARM_START': 0x5,                     # 遮挡报警开始 */
        'HIDE_ALARM_STOP': 0x6,                      # 遮挡报警结束 */
        'VCA_ALARM_START': 0x7,                      # 智能报警开始*/
        'VCA_ALARM_STOP': 0x8,                       # 智能报警停止*/
        'ITS_ALARM_START': 0x09,                     # 交通事件报警开始
        'ITS_ALARM_STOP': 0x0A,                      # 交通事件报警结束
        'NETALARM_START': 0x0b,                      # 网络报警开始*/
        'NETALARM_STOP': 0x0c,                       # 网络报警结束*/
        'NETALARM_RESUME': 0x0d,                     # 网络报警恢复*/
        'WIRELESS_ALARM_START': 0x0e,                # 无线报警开始 */
        'WIRELESS_ALARM_STOP': 0x0f,                 # 无线报警结束 */
        'PIR_ALARM_START': 0x10,                     # 人体感应报警开始 */
        'PIR_ALARM_STOP': 0x11,                      # 人体感应报警结束 */
        'CALLHELP_ALARM_START': 0x12,                # 呼救报警开始 */
        'CALLHELP_ALARM_STOP': 0x13,                 # 呼救报警结束 */
        'IPCHANNEL_ALARMIN_START': 0x14,             # 数字通道报警输入开始：PCNVR在接收到数字通道的MINOR_ALARM_IN产生“数字通道报警输入开始”，10s，再收不到MINOR_ALARM_IN，产生“数字通道报警输入结束”
        'IPCHANNEL_ALARMIN_STOP': 0x15,              # 数字通道报警输入开始：同上
        'DETECTFACE_ALARM_START': 0x16,              # 人脸侦测报警开始 */
        'DETECTFACE_ALARM_STOP': 0x17,               # 人脸侦测报警结束 */
        'VQD_ALARM_START': 0x18,                     # VQD报警
        'VQD_ALARM_STOP': 0x19,                      # VQD报警结束 
        'VCA_SECNECHANGE_DETECTION': 0x1a,           # 场景侦测报警 2013-07-16
        'SMART_REGION_EXITING_BEGIN': 0x1b,          # 离开区域侦测开始
        'SMART_REGION_EXITING_END': 0x1c,            # 离开区域侦测结束
        'SMART_LOITERING_BEGIN': 0x1d,               # 徘徊侦测开始
        'SMART_LOITERING_END': 0x1e,                 # 徘徊侦测结束
        'VCA_ALARM_LINE_DETECTION_BEGIN': 0x20,      # 
        'VCA_ALARM_LINE_DETECTION_END': 0x21,        # 
        'VCA_ALARM_INTRUDE_BEGIN': 0x22,             # 区域侦测开始    
        'VCA_ALARM_INTRUDE_END': 0x23,               # 区域侦测结束    
        'VCA_ALARM_AUDIOINPUT': 0x24,                # 音频异常输入
        'VCA_ALARM_AUDIOABNORMAL': 0x25,             # 声强突变
        'VCA_DEFOCUS_DETECTION_BEGIN': 0x26,         # 虚焦侦测开始
        'VCA_DEFOCUS_DETECTION_END': 0x27,           # 虚焦侦测结束
        'EXT_ALARM': 0x28,                           # IPC外部报警*/
        'VCA_FACE_ALARM_BEGIN': 0x29,                # 人脸侦测开始*/
        'SMART_REGION_ENTRANCE_BEGIN': 0x2a,         # 进入区域侦测开始
        'SMART_REGION_ENTRANCE_END': 0x2b,           # 进入区域侦测结束
        'SMART_PEOPLE_GATHERING_BEGIN': 0x2c,        # 人员聚集侦测开始
        'SMART_PEOPLE_GATHERING_END': 0x2d,          # 人员聚集侦测结束
        'SMART_FAST_MOVING_BEGIN': 0x2e,             # 快速运动侦测开始
        'SMART_FAST_MOVING_END': 0x2f,               # 快速运动侦测结束
        'VCA_FACE_ALARM_END': 0x30,                  # 人脸侦测结束*/
        'VCA_SCENE_CHANGE_ALARM_BEGIN': 0x31,        # 场景变更侦测开始*/
        'VCA_SCENE_CHANGE_ALARM_END': 0x32,          # 场景变更侦测结束*/
        'VCA_ALARM_AUDIOINPUT_BEGIN': 0x33,          # 音频异常输入开始*/
        'VCA_ALARM_AUDIOINPUT_END': 0x34,            # 音频异常输入结束*/
        'VCA_ALARM_AUDIOABNORMAL_BEGIN': 0x35,       # 声强突变侦测开始*/
        'VCA_ALARM_AUDIOABNORMAL_END': 0x36,         # 声强突变侦测结束*/
        'VCA_LECTURE_DETECTION_BEGIN': 0x37,         # 授课侦测开始报警
        'VCA_LECTURE_DETECTION_END': 0x38,           # 授课侦测结束报警
        'VCA_ALARM_AUDIOSTEEPDROP': 0x39,            # 声强陡降 2014-03-21
        'VCA_ANSWER_DETECTION_BEGIN': 0x3a,          # 回答问题侦测开始报警
        'VCA_ANSWER_DETECTION_END': 0x3b,            # 回答问题侦测结束报警
        'SMART_PARKING_BEGIN': 0x3c,                 # 停车侦测开始
        'SMART_PARKING_END': 0x3d,                   # 停车侦测结束
        'SMART_UNATTENDED_BAGGAGE_BEGIN': 0x3e,      # 物品遗留侦测开始
        'SMART_UNATTENDED_BAGGAGE_END': 0x3f,        # 物品遗留侦测结束
        'SMART_OBJECT_REMOVAL_BEGIN': 0x40,          # 物品拿取侦测开始
        'SMART_OBJECT_REMOVAL_END': 0x41,            # 物品拿取侦测结束
        'SMART_VEHICLE_ALARM_START': 0x46,           # 车牌检测开始
        'SMART_VEHICLE_ALARM_STOP': 0x47,            # 车牌检测结束
        'THERMAL_FIREDETECTION': 0x48,               # 热成像火点检测侦测开始
        'THERMAL_FIREDETECTION_END': 0x49,           # 热成像火点检测侦测结束
        'SMART_VANDALPROOF_BEGIN': 0x50,             # 防破坏检测开始
        'SMART_VANDALPROOF_END': 0x51,               # 防破坏检测结束
        'FACESNAP_MATCH_ALARM_START': 0x55,          # 人脸比对报警开始*/
        'FACESNAP_MATCH_ALARM_STOP': 0x56,           # 人脸比对报警结束*/
        'WHITELIST_FACESNAP_MATCH_ALARM_START': 0x57,# 白名单人脸比对（陌生人）报警开始*/
        'WHITELIST_FACESNAP_MATCH_ALARM_STOP': 0x58, # 白名单人脸比对（陌生人）报警结束*/
        'THERMAL_SHIPSDETECTION': 0x5a,              # 热成像船只检测侦测
        'THERMAL_THERMOMETRY_EARLYWARNING_BEGIN': 0x5b,# 热成像测温预警开始
        'THERMAL_THERMOMETRY_EARLYWARNING_END': 0x5c,# 热成像测温预警结束
        'THERMAL_THERMOMETRY_ALARM_BEGIN': 0x5d,     # 热成像测温报警开始
        'THERMAL_THERMOMETRY_ALARM_END': 0x5e,       # 热成像测温报警结束
        'THERMAL_THERMOMETRY_DIFF_ALARM_BEGIN': 0x5f,# 热成像温差报警开始
        'THERMAL_THERMOMETRY_DIFF_ALARM_END': 0x60,  # 热成像温差报警结束
        'FACE_THERMOMETRY_ALARM': 0x63,              # 人脸测温报警
        'SMART_DENSEFOGDETECTION_BEGIN': 0x6e,       # 大雾侦测开始
        'SMART_DENSEFOGDETECTION_END': 0x6f,         # 大雾侦测结束
        'RUNNING_ALARM': 0x70,                       # 奔跑检测
        'RETENTION_ALARM': 0x71,                     # 滞留检测
        'SAFETY_HELMET_ALARM_START': 0x72,           # 未佩戴安全帽检测报警开始*/
        'SAFETY_HELMET_ALARM_STOP': 0x73,            # 未佩戴安全帽检测报警结束*/
        'HFPD_ALARM_START': 0x74,                    # 高频人员检测报警开始*/
        'HFPD_ALARM_STOP': 0x75,                     # 高频人员检测报警结束*/
        'VCA_GET_UP_ALARM_BEGIN': 0x80,              # 起床检测报警开始
        'VCA_GET_UP_ALARM_END': 0x81,                # 起床检测报警结束
        'VCA_ADV_REACH_HEIGHT_ALARM_BEGIN': 0x82,    # 折线攀高报警开始
        'VCA_ADV_REACH_HEIGHT_ALARM_END': 0x83,      # 折线攀高报警结束
        'VCA_TOILET_TARRY_ALARM_BEGIN': 0x84,        # 如厕超时报警开始
        'VCA_TOILET_TARRY_ALARM_END': 0x85,          # 如厕超时报警结束
        'HUMAN_RECOGNITION_ALARM_BEGIN': 0x86,       # 人体识别报警开始
        'HUMAN_RECOGNITION_ALARM_END': 0x87,         # 人体识别报警结束
        'STUDENTS_STOODUP_ALARM_BEGIN': 0x88,        # 学生起立报警开始
        'STUDENTS_STOODUP_ALARM_END': 0x89,          # 学生起立报警结束
        'FRAMES_PEOPLE_COUNTING_ALARM': 0x8a,        # 区域人数统计报警
        'FACE_SNAP_ALARM_BEGIN': 0x8b,               # 人脸抓拍报警开始
        'FACE_SNAP_ALARM_END': 0x8c,                 # 人脸抓拍报警结束
        'TEACHER_BEHAVIOR_DETECT_ALARM_BEGIN': 0x8d, # 教师行为检测报警开始
        'TEACHER_BEHAVIOR_DETECT_ALARM_END': 0x8e,   # 教师行为检测报警结束
        'PERIMETER_CAPTURE_ALARM_BEGIN': 0x8f,       # 周界抓拍报警开始
        'PERIMETER_CAPTURE_ALARM_END': 0x90,         # 周界抓拍报警结束
        'ALARMIN_SHORT_CIRCUIT': 0x400,              # 防区短路报警
        'ALARMIN_BROKEN_CIRCUIT': 0x401,             # 防区断路报警
        'ALARMIN_EXCEPTION': 0x402,                  # 防区异常报警
        'ALARMIN_RESUME': 0x403,                     # 防区报警恢复
        'HOST_DESMANTLE_ALARM': 0x404,               # 设备防拆报警
        'HOST_DESMANTLE_RESUME': 0x405,              # 设备防拆恢复
        'CARD_READER_DESMANTLE_ALARM': 0x406,        # 读卡器防拆报警
        'CARD_READER_DESMANTLE_RESUME': 0x407,       # 读卡器防拆恢复
        'CASE_SENSOR_ALARM': 0x408,                  # 事件输入报警
        'CASE_SENSOR_RESUME': 0x409,                 # 事件输入恢复
        'STRESS_ALARM': 0x40a,                       # 胁迫报警
        'OFFLINE_ECENT_NEARLY_FULL': 0x40b,          # 离线事件满90%报警
        'CARD_MAX_AUTHENTICATE_FAIL': 0x40c,         # 卡号认证失败超次报警
        'SD_CARD_FULL': 0x40d,                       # SD卡存储满报警
        'LINKAGE_CAPTURE_PIC': 0x40e,                # 联动抓拍事件报警
        'SECURITY_MODULE_DESMANTLE_ALARM': 0x40f,    # 门控安全模块防拆报警
        'SECURITY_MODULE_DESMANTLE_RESUME': 0x410,   # 门控安全模块防拆恢复
        'POS_START_ALARM': 0x411,                    # POS开启
        'POS_END_ALARM': 0x412,                      # POS结束
        'FACE_IMAGE_QUALITY_LOW': 0x413,             # 人脸图像画质低
        'FINGE_RPRINT_QUALITY_LOW': 0x414,           # 指纹图像画质低
        'FIRE_IMPORT_SHORT_CIRCUIT': 0x415,          # 消防输入短路报警
        'FIRE_IMPORT_BROKEN_CIRCUIT': 0x416,         # 消防输入断路报警
        'FIRE_IMPORT_RESUME': 0x417,                 # 消防输入恢复
        'FIRE_BUTTON_TRIGGER': 0x418,                # 消防按钮触发
        'FIRE_BUTTON_RESUME': 0x419,                 # 消防按钮恢复
        'MAINTENANCE_BUTTON_TRIGGER': 0x41a,         # 维护按钮触发
        'MAINTENANCE_BUTTON_RESUME': 0x41b,          # 维护按钮恢复
        'EMERGENCY_BUTTON_TRIGGER': 0x41c,           # 紧急按钮触发
        'EMERGENCY_BUTTON_RESUME': 0x41d,            # 紧急按钮恢复
        'DISTRACT_CONTROLLER_ALARM': 0x41e,          # 分控器防拆报警
        'DISTRACT_CONTROLLER_RESUME': 0x41f,         # 分控器防拆报警恢复
        'PERSON_DENSITY_DETECTION_START': 0x420,     # 人员密度超阈值报警开始
        'PERSON_DENSITY_DETECTION_END': 0x421,       # 人员密度超阈值报警结束
        'CHANNEL_CONTROLLER_DESMANTLE_ALARM': 0x422, # 通道控制器防拆报警
        'CHANNEL_CONTROLLER_DESMANTLE_RESUME': 0x423,# 通道控制器防拆报警恢复
        'CHANNEL_CONTROLLER_FIRE_IMPORT_ALARM': 0x424,# 通道控制器消防输入报警
        'CHANNEL_CONTROLLER_FIRE_IMPORT_RESUME': 0x425,# 通道控制器消防输入报警恢复
        'HEART_RATE_ABNORMAL_BEGIN': 0x426,          # 心率异常报警开始
        'HEART_RATE_ABNORMAL_END': 0x427,            # 心率异常报警结束
        'BLOOD_OXYGEN_ABNORMAL_BEGIN': 0x428,        # 血氧异常报警开始
        'BLOOD_OXYGEN_ABNORMAL_END': 0x429,          # 血氧异常报警结束
        'SYSTOLIC_BLOOD_PRESSURE_ABNORMAL_BEGIN': 0x42a,# 血压收缩压异常报警开始
        'SYSTOLIC_BLOOD_PRESSURE_ABNORMAL_END': 0x42b,# 血压收缩压异常报警结束
        'DIASTOLIC_BLOOD_PRESSURE_ABNORMAL_BEGIN': 0x42c,# 血压舒张压异常报警开始
        'DIASTOLIC_BLOOD_PRESSURE_ABNORMAL_END': 0x42d,# 血压舒张压异常报警结束
        'ALARM_CUSTOM1': 0x900,                      # 门禁自定义报警1
        'ALARM_CUSTOM2': 0x901,                      # 门禁自定义报警2
        'ALARM_CUSTOM3': 0x902,                      # 门禁自定义报警3
        'ALARM_CUSTOM4': 0x903,                      # 门禁自定义报警4
        'ALARM_CUSTOM5': 0x904,                      # 门禁自定义报警5
        'ALARM_CUSTOM6': 0x905,                      # 门禁自定义报警6
        'ALARM_CUSTOM7': 0x906,                      # 门禁自定义报警7
        'ALARM_CUSTOM8': 0x907,                      # 门禁自定义报警8
        'ALARM_CUSTOM9': 0x908,                      # 门禁自定义报警9
        'ALARM_CUSTOM10': 0x909,                     # 门禁自定义报警10
        'ALARM_CUSTOM11': 0x90a,                     # 门禁自定义报警11
        'ALARM_CUSTOM12': 0x90b,                     # 门禁自定义报警12
        'ALARM_CUSTOM13': 0x90c,                     # 门禁自定义报警13
        'ALARM_CUSTOM14': 0x90d,                     # 门禁自定义报警14
        'ALARM_CUSTOM15': 0x90e,                     # 门禁自定义报警15
        'ALARM_CUSTOM16': 0x90f,                     # 门禁自定义报警16
        'ALARM_CUSTOM17': 0x910,                     # 门禁自定义报警17
        'ALARM_CUSTOM18': 0x911,                     # 门禁自定义报警18
        'ALARM_CUSTOM19': 0x912,                     # 门禁自定义报警19
        'ALARM_CUSTOM20': 0x913,                     # 门禁自定义报警20
        'ALARM_CUSTOM21': 0x914,                     # 门禁自定义报警21
        'ALARM_CUSTOM22': 0x915,                     # 门禁自定义报警22
        'ALARM_CUSTOM23': 0x916,                     # 门禁自定义报警23
        'ALARM_CUSTOM24': 0x917,                     # 门禁自定义报警24
        'ALARM_CUSTOM25': 0x918,                     # 门禁自定义报警25
        'ALARM_CUSTOM26': 0x919,                     # 门禁自定义报警26
        'ALARM_CUSTOM27': 0x91a,                     # 门禁自定义报警27
        'ALARM_CUSTOM28': 0x91b,                     # 门禁自定义报警28
        'ALARM_CUSTOM29': 0x91c,                     # 门禁自定义报警29
        'ALARM_CUSTOM30': 0x91d,                     # 门禁自定义报警30
        'ALARM_CUSTOM31': 0x91e,                     # 门禁自定义报警31
        'ALARM_CUSTOM32': 0x91f,                     # 门禁自定义报警32
        'ALARM_CUSTOM33': 0x920,                     # 门禁自定义报警33
        'ALARM_CUSTOM34': 0x921,                     # 门禁自定义报警34
        'ALARM_CUSTOM35': 0x922,                     # 门禁自定义报警35
        'ALARM_CUSTOM36': 0x923,                     # 门禁自定义报警36
        'ALARM_CUSTOM37': 0x924,                     # 门禁自定义报警37
        'ALARM_CUSTOM38': 0x925,                     # 门禁自定义报警38
        'ALARM_CUSTOM39': 0x926,                     # 门禁自定义报警39
        'ALARM_CUSTOM40': 0x927,                     # 门禁自定义报警40
        'ALARM_CUSTOM41': 0x928,                     # 门禁自定义报警41
        'ALARM_CUSTOM42': 0x929,                     # 门禁自定义报警42
        'ALARM_CUSTOM43': 0x92a,                     # 门禁自定义报警43
        'ALARM_CUSTOM44': 0x92b,                     # 门禁自定义报警44
        'ALARM_CUSTOM45': 0x92c,                     # 门禁自定义报警45
        'ALARM_CUSTOM46': 0x92d,                     # 门禁自定义报警46
        'ALARM_CUSTOM47': 0x92e,                     # 门禁自定义报警47
        'ALARM_CUSTOM48': 0x92f,                     # 门禁自定义报警48
        'ALARM_CUSTOM49': 0x930,                     # 门禁自定义报警49
        'ALARM_CUSTOM50': 0x931,                     # 门禁自定义报警50
        'ALARM_CUSTOM51': 0x932,                     # 门禁自定义报警51
        'ALARM_CUSTOM52': 0x933,                     # 门禁自定义报警52
        'ALARM_CUSTOM53': 0x934,                     # 门禁自定义报警53
        'ALARM_CUSTOM54': 0x935,                     # 门禁自定义报警54
        'ALARM_CUSTOM55': 0x936,                     # 门禁自定义报警55
        'ALARM_CUSTOM56': 0x937,                     # 门禁自定义报警56
        'ALARM_CUSTOM57': 0x938,                     # 门禁自定义报警57
        'ALARM_CUSTOM58': 0x939,                     # 门禁自定义报警58
        'ALARM_CUSTOM59': 0x93a,                     # 门禁自定义报警59
        'ALARM_CUSTOM60': 0x93b,                     # 门禁自定义报警60
        'ALARM_CUSTOM61': 0x93c,                     # 门禁自定义报警61
        'ALARM_CUSTOM62': 0x93d,                     # 门禁自定义报警62
        'ALARM_CUSTOM63': 0x93e,                     # 门禁自定义报警63
        'ALARM_CUSTOM64': 0x93f,                     # 门禁自定义报警64
    },
    'Exception': {
        'All': 0x0,
        'SUBSYSTEM_ERROR': 0x0a,                     # 子系统异常 */
        'RAID_ERROR': 0x20,                          # 阵列异常 */
        'VI_LOST': 0x21,                             # 视频信号丢失 */
        'ILLEGAL_ACCESS': 0x22,                      # 非法访问 */
        'HD_FULL': 0x23,                             # 硬盘满 */
        'HD_ERROR': 0x24,                            # 硬盘错误 */
        'DCD_LOST': 0x25,                            # MODEM 掉线(保留不使用) */
        'IP_CONFLICT': 0x26,                         # IP地址冲突 */
        'NET_BROKEN': 0x27,                          # 网络断开*/
        'REC_ERROR': 0x28,                           # 录像出错 */
        'IPC_NO_LINK': 0x29,                         # IPC连接异常 */
        'VI_EXCEPTION': 0x2a,                        # 视频输入异常(只针对模拟通道) */
        'IPC_IP_CONFLICT': 0x2b,                     # ipc ip 地址 冲突*/
        'SENCE_EXCEPTION': 0x2c,                     # 场景异常
        'PIC_REC_ERROR': 0x2d,                       # 抓图出错--获取图片文件失败*/
        'VI_MISMATCH': 0x2e,                         # 视频制式不匹配*/
        'RESOLUTION_MISMATCH': 0x2f,                 # 前端/录像分辨率不匹配  */
        'FANABNORMAL': 0x31,                         # 视频综合平台：风扇状态异常 */
        'FANRESUME': 0x32,                           # 视频综合平台：风扇状态恢复正常 */
        'SUBSYSTEM_ABNORMALREBOOT': 0x33,            # 视频综合平台：6467异常重启 */
        'MATRIX_STARTBUZZER': 0x34,                  # 视频综合平台：dm6467异常，启动蜂鸣器 */
        'NET_ABNORMAL': 0x35,                        # 网络状态异常*/
        'MEM_ABNORMAL': 0x36,                        # 内存状态异常*/
        'FILE_ABNORMAL': 0x37,                       # 文件状态异常*/
        'PANEL_ABNORMAL': 0x38,                      # 前面板连接异常*/
        'PANEL_RESUME': 0x39,                        # 前面板恢复正常*/    
        'RS485_DEVICE_ABNORMAL': 0x3a,               # RS485连接状态异常*/
        'RS485_DEVICE_REVERT': 0x3b,                 # RS485连接状态异常恢复*/
        'SCREEN_SUBSYSTEM_ABNORMALREBOOT': 0x3c,     # 子板异常启动
        'HIGH_TEMPERATURE_PROTECT': 0x40,            # 子板过热保护
        'RECORD_OVERFLOW': 0x41,                     # 缓冲区溢出*/  
        'DSP_ABNORMAL': 0x42,                        # DSP异常 
        'ANR_RECORD_FAIED': 0x43,                    # ANR录像失败*/ 
        'SPARE_WORK_DEVICE_EXCEPT': 0x44,            # 热备设备工作机异常*/
        'START_IPC_MAS_FAILED': 0x45,                # 开启IPC MAS失败*/ 
        'IPCM_CRASH': 0x46,                          # IPCM异常重启*/
        'POE_POWER_EXCEPTION': 0x47,                 # POE 供电异常*/
        'UPLOAD_DATA_CS_EXCEPTION': 0x48,            # 云存储数据上传失败/
        'DIAL_EXCEPTION': 0x49,                      # 拨号异常*/
        'DEV_EXCEPTION_OFFLINE': 0x50,               # 设备异常下线
        'UPGRADEFAIL': 0x51,                         # 远程升级设备失败
        'AI_LOST': 0x52,                             # 音频信号丢失 */
        'SYNC_IPC_PASSWD': 0x53,                     # 同步IPC密码异常 */
        'EZVIZ_OFFLINE': 0x54,                       # 萤石下线异常*/
        'VQD_ABNORMAL': 0x55,                        # VQD异常
        'ACCESSORIES_PLATE': 0x57,                   # 配件板异常
        'KMS_EXPAMSION_DISK_LOST': 0x58,             # KMS扩容盘丢失
        'ABNORMAL_PORT': 0x59,                       # 端口异常
        'CAMERA_ANGLE_ANOMALY': 0x60,                # 相机视角异常
        'DATA_DISK_ERROE': 0x61,                     # 数据盘错误  
        'INTELLIGENT_SYSTEM_RUNNING_ERROR': 0x62,    # 智能系统运行异常
        'FACESNAP_RESOLUTION_OVERFLOW': 0x63,        # 人脸抓拍码流分辨率超限
        'SMD_RESOLUTION_OVERFLOW': 0x64,             # SMD码流分辨率超限
        'AUDIO_LOSS_EXCEPTION': 0x65,                # 音频丢失异常
        'SAFETY_HELMET_EXCEPTION': 0x66,             # 未佩戴安全帽检测异常
        'CLUSTER_DEVICE_OFFLINE': 0x70,              # 集群内设备下线
        'CLUSTER_CONFIG_FAILED': 0x71,               # 集群内设备配置失败
        'CLUSTER_DISASTER_TOLERANCE_EXCEPT': 0x72,   # 集群容灾异常:集群CM选举失败,集群存储周期不足,集群带宽不足,集群通道资源不足,集群设备不足等
        'CLUSTER_STORFULL_EXCEPTION': 0x73,          # 集群硬盘满
        'CLUSTER_VERSION_EXCEPTION': 0x74,           # 集群版本异常
        'CLUSTER_OFFLINENODE_EXCEPTION': 0x75,       # 集群掉线数超限
        'CLUSTER_RECORDCYCLE_EXCEPTION': 0x76,       # 集群录像周期不足
        'CLUSTER_IPCTRANSFER_EXCEPTION': 0x77,       # 集群IPC迁移失败
        'CLUSTER_IPCONFLICT_EXCEPTION': 0x78,        # 集群IP冲突，记录CM的IP地址
        'DEV_POWER_ON': 0x400,                       # 设备上电启动
        'DEV_POWER_OFF': 0x401,                      # 设备掉电关闭
        'WATCH_DOG_RESET': 0x402,                    # 看门狗复位
        'LOW_BATTERY': 0x403,                        # 蓄电池电压低
        'BATTERY_RESUME': 0x404,                     # 蓄电池电压恢复正常
        'AC_OFF': 0x405,                             # 交流电断电
        'AC_RESUME': 0x406,                          # 交流电恢复
        'NET_RESUME': 0x407,                         # 网络恢复
        'FLASH_ABNORMAL': 0x408,                     # FLASH读写异常
        'CARD_READER_OFFLINE': 0x409,                # 读卡器掉线
        'CARD_READER_RESUME': 0x40a,                 # 读卡器掉线恢复                   
        'INDICATOR_LIGHT_OFF': 0x40b,                # 指示灯关闭
        'INDICATOR_LIGHT_RESUME': 0x40c,             # 指示灯恢复
        'CHANNEL_CONTROLLER_OFF': 0x40d,             # 通道控制器掉线
        'CHANNEL_CONTROLLER_RESUME': 0x40e,          # 通道控制器恢复
        'SECURITY_MODULE_OFF': 0x40f,                # 门控安全模块掉线
        'SECURITY_MODULE_RESUME': 0x410,             # 门控安全模块在线
        'BATTERY_ELECTRIC_LOW': 0x411,               # 电池电压低(仅人脸设备使用)
        'BATTERY_ELECTRIC_RESUME': 0x412,            # 电池电压恢复正常(仅人脸设备使用)
        'LOCAL_CONTROL_NET_BROKEN': 0x413,           # 就地控制器网络断开
        'LOCAL_CONTROL_NET_RSUME': 0x414,            # 就地控制器网络恢复
        'MASTER_RS485_LOOPNODE_BROKEN': 0x415,       # 主控RS485环路节点断开
        'MASTER_RS485_LOOPNODE_RESUME': 0x416,       # 主控RS485环路节点恢复
        'LOCAL_CONTROL_OFFLINE': 0x417,              # 就地控制器掉线
        'LOCAL_CONTROL_RESUME': 0x418,               # 就地控制器掉线恢复
        'LOCAL_DOWNSIDE_RS485_LOOPNODE_BROKEN': 0x419,# 就地下行RS485环路断开
        'LOCAL_DOWNSIDE_RS485_LOOPNODE_RESUME': 0x41a,# 就地下行RS485环路恢复
        'DISTRACT_CONTROLLER_ONLINE': 0x41b,         # 分控器在线
        'DISTRACT_CONTROLLER_OFFLINE': 0x41c,        # 分控器离线
        'ID_CARD_READER_NOT_CONNECT': 0x41d,         # 身份证阅读器未连接（智能专用）
        'ID_CARD_READER_RESUME': 0x41e,              # 身份证阅读器连接恢复（智能专用）
        'FINGER_PRINT_MODULE_NOT_CONNECT': 0x41f,    # 指纹模组未连接（智能专用）
        'FINGER_PRINT_MODULE_RESUME': 0x420,         # 指纹模组连接恢复（智能专用）
        'CAMERA_NOT_CONNECT': 0x421,                 # 摄像头未连接
        'CAMERA_RESUME': 0x422,                      # 摄像头连接恢复
        'COM_NOT_CONNECT': 0x423,                    # COM口未连接
        'COM_RESUME': 0x424,                         # COM口连接恢复
        'DEVICE_NOT_AUTHORIZE': 0x425,               # 设备未授权
        'PEOPLE_AND_ID_CARD_DEVICE_ONLINE': 0x426,   # 人证设备在线
        'PEOPLE_AND_ID_CARD_DEVICE_OFFLINE': 0x427,  # 人证设备离线
        'LOCAL_LOGIN_LOCK': 0x428,                   # 本地登录锁定
        'LOCAL_LOGIN_UNLOCK': 0x429,                 # 本地登录解锁
        'SUBMARINEBACK_COMM_BREAK': 0x42a,           # 与反潜回服务器通信断开
        'SUBMARINEBACK_COMM_RESUME': 0x42b,          # 与反潜回服务器通信恢复
        'MOTOR_SENSOR_EXCEPTION': 0x42c,             # 电机或传感器异常
        'CAN_BUS_EXCEPTION': 0x42d,                  # CAN总线异常
        'CAN_BUS_RESUME': 0x42e,                     # CAN总线恢复
        'GATE_TEMPERATURE_OVERRUN': 0x42f,           # 闸机腔体温度超限
        'IR_EMITTER_EXCEPTION': 0x430,               # 红外对射异常
        'IR_EMITTER_RESUME': 0x431,                  # 红外对射恢复
        'LAMP_BOARD_COMM_EXCEPTION': 0x432,          # 灯板通信异常
        'LAMP_BOARD_COMM_RESUME': 0x433,             # 灯板通信恢复
        'IR_ADAPTOR_COMM_EXCEPTION': 0x434,          # 红外转接板通信异常
        'IR_ADAPTOR_COMM_RESUME': 0x435,             # 红外转接板通信恢复
        'EXCEPTION_CUSTOM1': 0x900,                  # 门禁自定义异常1
        'EXCEPTION_CUSTOM2': 0x901,                  # 门禁自定义异常2
        'EXCEPTION_CUSTOM3': 0x902,                  # 门禁自定义异常3
        'EXCEPTION_CUSTOM4': 0x903,                  # 门禁自定义异常4
        'EXCEPTION_CUSTOM5': 0x904,                  # 门禁自定义异常5
        'EXCEPTION_CUSTOM6': 0x905,                  # 门禁自定义异常6
        'EXCEPTION_CUSTOM7': 0x906,                  # 门禁自定义异常7
        'EXCEPTION_CUSTOM8': 0x907,                  # 门禁自定义异常8
        'EXCEPTION_CUSTOM9': 0x908,                  # 门禁自定义异常9
        'EXCEPTION_CUSTOM10': 0x909,                 # 门禁自定义异常10
        'EXCEPTION_CUSTOM11': 0x90a,                 # 门禁自定义异常11
        'EXCEPTION_CUSTOM12': 0x90b,                 # 门禁自定义异常12
        'EXCEPTION_CUSTOM13': 0x90c,                 # 门禁自定义异常13
        'EXCEPTION_CUSTOM14': 0x90d,                 # 门禁自定义异常14
        'EXCEPTION_CUSTOM15': 0x90e,                 # 门禁自定义异常15
        'EXCEPTION_CUSTOM16': 0x90f,                 # 门禁自定义异常16
        'EXCEPTION_CUSTOM17': 0x910,                 # 门禁自定义异常17
        'EXCEPTION_CUSTOM18': 0x911,                 # 门禁自定义异常18
        'EXCEPTION_CUSTOM19': 0x912,                 # 门禁自定义异常19
        'EXCEPTION_CUSTOM20': 0x913,                 # 门禁自定义异常20
        'EXCEPTION_CUSTOM21': 0x914,                 # 门禁自定义异常21
        'EXCEPTION_CUSTOM22': 0x915,                 # 门禁自定义异常22
        'EXCEPTION_CUSTOM23': 0x916,                 # 门禁自定义异常23
        'EXCEPTION_CUSTOM24': 0x917,                 # 门禁自定义异常24
        'EXCEPTION_CUSTOM25': 0x918,                 # 门禁自定义异常25
        'EXCEPTION_CUSTOM26': 0x919,                 # 门禁自定义异常26
        'EXCEPTION_CUSTOM27': 0x91a,                 # 门禁自定义异常27
        'EXCEPTION_CUSTOM28': 0x91b,                 # 门禁自定义异常28
        'EXCEPTION_CUSTOM29': 0x91c,                 # 门禁自定义异常29
        'EXCEPTION_CUSTOM30': 0x91d,                 # 门禁自定义异常30
        'EXCEPTION_CUSTOM31': 0x91e,                 # 门禁自定义异常31
        'EXCEPTION_CUSTOM32': 0x91f,                 # 门禁自定义异常32
        'EXCEPTION_CUSTOM33': 0x920,                 # 门禁自定义异常33
        'EXCEPTION_CUSTOM34': 0x921,                 # 门禁自定义异常34
        'EXCEPTION_CUSTOM35': 0x922,                 # 门禁自定义异常35
        'EXCEPTION_CUSTOM36': 0x923,                 # 门禁自定义异常36
        'EXCEPTION_CUSTOM37': 0x924,                 # 门禁自定义异常37
        'EXCEPTION_CUSTOM38': 0x925,                 # 门禁自定义异常38
        'EXCEPTION_CUSTOM39': 0x926,                 # 门禁自定义异常39
        'EXCEPTION_CUSTOM40': 0x927,                 # 门禁自定义异常40
        'EXCEPTION_CUSTOM41': 0x928,                 # 门禁自定义异常41
        'EXCEPTION_CUSTOM42': 0x929,                 # 门禁自定义异常42
        'EXCEPTION_CUSTOM43': 0x92a,                 # 门禁自定义异常43
        'EXCEPTION_CUSTOM44': 0x92b,                 # 门禁自定义异常44
        'EXCEPTION_CUSTOM45': 0x92c,                 # 门禁自定义异常45
        'EXCEPTION_CUSTOM46': 0x92d,                 # 门禁自定义异常46
        'EXCEPTION_CUSTOM47': 0x92e,                 # 门禁自定义异常47
        'EXCEPTION_CUSTOM48': 0x92f,                 # 门禁自定义异常48
        'EXCEPTION_CUSTOM49': 0x930,                 # 门禁自定义异常49
        'EXCEPTION_CUSTOM50': 0x931,                 # 门禁自定义异常50
        'EXCEPTION_CUSTOM51': 0x932,                 # 门禁自定义异常51
        'EXCEPTION_CUSTOM52': 0x933,                 # 门禁自定义异常52
        'EXCEPTION_CUSTOM53': 0x934,                 # 门禁自定义异常53
        'EXCEPTION_CUSTOM54': 0x935,                 # 门禁自定义异常54
        'EXCEPTION_CUSTOM55': 0x936,                 # 门禁自定义异常55
        'EXCEPTION_CUSTOM56': 0x937,                 # 门禁自定义异常56
        'EXCEPTION_CUSTOM57': 0x938,                 # 门禁自定义异常57
        'EXCEPTION_CUSTOM58': 0x939,                 # 门禁自定义异常58
        'EXCEPTION_CUSTOM59': 0x93a,                 # 门禁自定义异常59
        'EXCEPTION_CUSTOM60': 0x93b,                 # 门禁自定义异常60
        'EXCEPTION_CUSTOM61': 0x93c,                 # 门禁自定义异常61
        'EXCEPTION_CUSTOM62': 0x93d,                 # 门禁自定义异常62
        'EXCEPTION_CUSTOM63': 0x93e,                 # 门禁自定义异常63
        'EXCEPTION_CUSTOM64': 0x93f,                 # 门禁自定义异常64
        'SUBSYSTEM_IP_CONFLICT': 0x4000,             # 子板IP冲突
        'SUBSYSTEM_NET_BROKEN': 0x4001,              # 子板断网
    },
    'Operation': {
        'All': 0x0,
        'VCA_MOTIONEXCEPTION': 0x29,                 # 智能侦测异常
        'START_DVR': 0x41,                           # 开机 */
        'STOP_DVR': 0x42,                            # 关机 */
        'STOP_ABNORMAL': 0x43,                       # 异常关机 */
        'REBOOT_DVR': 0x44,                          # 本地重启设备*/
        'LOCAL_LOGIN': 0x50,                         # 本地登陆 */
        'LOCAL_LOGOUT': 0x51,                        # 本地注销登陆 */
        'LOCAL_CFG_PARM': 0x52,                      # 本地配置参数 */
        'LOCAL_PLAYBYFILE': 0x53,                    # 本地按文件回放或下载 */
        'LOCAL_PLAYBYTIME': 0x54,                    # 本地按时间回放或下载*/
        'LOCAL_START_REC': 0x55,                     # 本地开始录像 */
        'LOCAL_STOP_REC': 0x56,                      # 本地停止录像 */
        'LOCAL_PTZCTRL': 0x57,                       # 本地云台控制 */
        'LOCAL_PREVIEW': 0x58,                       # 本地预览 (保留不使用)*/
        'LOCAL_MODIFY_TIME': 0x59,                   # 本地修改时间(保留不使用) */
        'LOCAL_UPGRADE': 0x5a,                       # 本地升级 */
        'LOCAL_RECFILE_OUTPUT': 0x5b,                # 本地备份录象文件 */
        'LOCAL_FORMAT_HDD': 0x5c,                    # 本地初始化硬盘 */
        'LOCAL_CFGFILE_OUTPUT': 0x5d,                # 导出本地配置文件 */
        'LOCAL_CFGFILE_INPUT': 0x5e,                 # 导入本地配置文件 */
        'LOCAL_COPYFILE': 0x5f,                      # 本地备份文件 */
        'LOCAL_LOCKFILE': 0x60,                      # 本地锁定录像文件 */
        'LOCAL_UNLOCKFILE': 0x61,                    # 本地解锁录像文件 */
        'LOCAL_DVR_ALARM': 0x62,                     # 本地手动清除和触发报警*/
        'IPC_ADD': 0x63,                             # 本地添加IPC */
        'IPC_DEL': 0x64,                             # 本地删除IPC */
        'IPC_SET': 0x65,                             # 本地设置IPC */
        'LOCAL_START_BACKUP': 0x66,                  # 本地开始备份 */
        'LOCAL_STOP_BACKUP': 0x67,                   # 本地停止备份*/
        'LOCAL_COPYFILE_START_TIME': 0x68,           # 本地备份开始时间*/
        'LOCAL_COPYFILE_END_TIME': 0x69,             # 本地备份结束时间*/
        'LOCAL_ADD_NAS': 0x6a,                       # 本地添加网络硬盘 （nfs、iscsi）*/
        'LOCAL_DEL_NAS': 0x6b,                       # 本地删除nas盘 （nfs、iscsi）*/
        'LOCAL_SET_NAS': 0x6c,                       # 本地设置nas盘 （nfs、iscsi）*/
        'LOCAL_RESET_PASSWD': 0x6d,                  # 本地恢复管理员默认密码*/ 
        'REMOTE_LOGIN': 0x70,                        # 远程登录 */
        'REMOTE_LOGOUT': 0x71,                       # 远程注销登陆 */
        'REMOTE_START_REC': 0x72,                    # 远程开始录像 */
        'REMOTE_STOP_REC': 0x73,                     # 远程停止录像 */
        'START_TRANS_CHAN': 0x74,                    # 开始透明传输 */
        'STOP_TRANS_CHAN': 0x75,                     # 停止透明传输 */
        'REMOTE_GET_PARM': 0x76,                     # 远程获取参数 */
        'REMOTE_CFG_PARM': 0x77,                     # 远程配置参数 */
        'REMOTE_GET_STATUS': 0x78,                   # 远程获取状态 */
        'REMOTE_ARM': 0x79,                          # 远程布防 */
        'REMOTE_DISARM': 0x7a,                       # 远程撤防 */
        'REMOTE_REBOOT': 0x7b,                       # 远程重启 */
        'START_VT': 0x7c,                            # 开始语音对讲 */
        'STOP_VT': 0x7d,                             # 停止语音对讲 */
        'REMOTE_UPGRADE': 0x7e,                      # 远程升级 */
        'REMOTE_PLAYBYFILE': 0x7f,                   # 远程按文件回放 */
        'REMOTE_PLAYBYTIME': 0x80,                   # 远程按时间回放 */
        'REMOTE_PTZCTRL': 0x81,                      # 远程云台控制 */
        'REMOTE_FORMAT_HDD': 0x82,                   # 远程格式化硬盘 */
        'REMOTE_STOP': 0x83,                         # 远程关机 */
        'REMOTE_LOCKFILE': 0x84,                     # 远程锁定文件 */
        'REMOTE_UNLOCKFILE': 0x85,                   # 远程解锁文件 */
        'REMOTE_CFGFILE_OUTPUT': 0x86,               # 远程导出配置文件 */
        'REMOTE_CFGFILE_INTPUT': 0x87,               # 远程导入配置文件 */
        'REMOTE_RECFILE_OUTPUT': 0x88,               # 远程导出录象文件 */
        'REMOTE_DVR_ALARM': 0x89,                    # 远程手动清除和触发报警*/
        'REMOTE_IPC_ADD': 0x8a,                      # 远程添加IPC */
        'REMOTE_IPC_DEL': 0x8b,                      # 远程删除IPC */
        'REMOTE_IPC_SET': 0x8c,                      # 远程设置IPC */
        'REBOOT_VCA_LIB': 0x8d,                      # 重启智能库*/
        'REMOTE_ADD_NAS': 0x8e,                      # 远程添加nas盘 （nfs、iscsi）*/
        'REMOTE_DEL_NAS': 0x8f,                      # 远程删除nas盘 （nfs、iscsi）*/
        'REMOTE_SET_NAS': 0x90,                      # 远程设置nas盘 （nfs、iscsi）*/
        'LOCAL_OPERATE_LOCK': 0x9d,                  # 本地操作锁定             */
        'LOCAL_OPERATE_UNLOCK': 0x9e,                # 本地操作解除锁定         */
        'REMOTE_DELETE_HDISK': 0x9a,                 # 远程删除异常不存在的硬盘 */
        'REMOTE_LOAD_HDISK': 0x9b,                   # 远程加载硬盘             */
        'REMOTE_UNLOAD_HDISK': 0x9c,                 # 远程卸载硬盘   */
        'LOCAL_START_REC_CDRW': 0x91,                # 本地开始讯问 */
        'LOCAL_STOP_REC_CDRW': 0x92,                 # 本地停止讯问 */
        'REMOTE_START_REC_CDRW': 0x93,               # 远程开始讯问 */
        'REMOTE_STOP_REC_CDRW': 0x94,                # 远程停止讯问 */
        'LOCAL_PIC_OUTPUT': 0x95,                    # 本地备份图片文件 */ 
        'REMOTE_PIC_OUTPUT': 0x96,                   # 远程备份图片文件 */
        'LOCAL_INQUEST_RESUME': 0x97,                # 本地恢复审讯事件*/
        'REMOTE_INQUEST_RESUME': 0x98,               # 远程恢复审讯事件*/
        'LOCAL_ADD_FILE': 0x99,                      # 本地导入文件*/
        'LOCAL_DEL_FILE': 0x9f,                      # 本地删除审讯*/
        'REMOTE_INQUEST_ADD_FILE': 0x100,            # 远程导入文件*/ 
        'REMOTE_INQUEST_DEL_FILE': 0x101,            # 远程删除文件*/     'SUBSYSTEMREBOOT': 0xa0,                     # 视频综合平台：dm6467 正常重启*/
        'MATRIX_STARTTRANSFERVIDEO': 0xa1,           # 视频综合平台：矩阵切换开始传输图像*/
        'MATRIX_STOPTRANSFERVIDEO': 0xa2,            # 视频综合平台：矩阵切换停止传输图像*/
        'REMOTE_SET_ALLSUBSYSTEM': 0xa3,             # 视频综合平台：设置所有6467子系统信息*/
        'REMOTE_GET_ALLSUBSYSTEM': 0xa4,             # 视频综合平台：获取所有6467子系统信息*/
        'REMOTE_SET_PLANARRAY': 0xa5,                # 视频综合平台：设置计划轮巡组*/
        'REMOTE_GET_PLANARRAY': 0xa6,                # 视频综合平台：获取计划轮巡组*/
        'MATRIX_STARTTRANSFERAUDIO': 0xa7,           # 视频综合平台：矩阵切换开始传输音频*/
        'MATRIX_STOPRANSFERAUDIO': 0xa8,             # 视频综合平台：矩阵切换停止传输音频*/
        'LOGON_CODESPITTER': 0xa9,                   # 视频综合平台：登陆码分器*/
        'LOGOFF_CODESPITTER': 0xaa,                  # 视频综合平台：退出码分器*/
        'START_DYNAMIC_DECODE': 0xb0,                # 开始动态解码*/
        'STOP_DYNAMIC_DECODE': 0xb1,                 # 停止动态解码*/
        'GET_CYC_CFG': 0xb2,                         # 获取解码器通道轮巡配置*/
        'SET_CYC_CFG': 0xb3,                         # 设置解码通道轮巡配置*/
        'START_CYC_DECODE': 0xb4,                    # 开始轮巡解码*/
        'STOP_CYC_DECODE': 0xb5,                     # 停止轮巡解码*/
        'GET_DECCHAN_STATUS': 0xb6,                  # 获取解码通道状态*/
        'GET_DECCHAN_INFO': 0xb7,                    # 获取解码通道当前信息*/
        'START_PASSIVE_DEC': 0xb8,                   # 开始被动解码*/
        'STOP_PASSIVE_DEC': 0xb9,                    # 停止被动解码*/
        'CTRL_PASSIVE_DEC': 0xba,                    # 控制被动解码*/
        'RECON_PASSIVE_DEC': 0xbb,                   # 被动解码重连*/
        'GET_DEC_CHAN_SW': 0xbc,                     # 获取解码通道总开关*/
        'SET_DEC_CHAN_SW': 0xbd,                     # 设置解码通道总开关*/
        'CTRL_DEC_CHAN_SCALE': 0xbe,                 # 解码通道缩放控制*/
        'SET_REMOTE_REPLAY': 0xbf,                   # 设置远程回放*/
        'GET_REMOTE_REPLAY': 0xc0,                   # 获取远程回放状态*/
        'CTRL_REMOTE_REPLAY': 0xc1,                  # 远程回放控制*/
        'SET_DISP_CFG': 0xc2,                        # 设置显示通道*/
        'GET_DISP_CFG': 0xc3,                        # 获取显示通道设置*/
        'SET_PLANTABLE': 0xc4,                       # 设置计划轮巡表*/
        'GET_PLANTABLE': 0xc5,                       # 获取计划轮巡表*/
        'START_PPPPOE': 0xc6,                        # 开始PPPoE连接*/
        'STOP_PPPPOE': 0xc7,                         # 结束PPPoE连接*/
        'UPLOAD_LOGO': 0xc8,                         # 上传LOGO*/
        'LOCAL_PIN': 0xc9,                           # 本地PIN功能操作 */
        'LOCAL_DIAL': 0xca,                          # 本地手动启动断开拨号 */    
        'SMS_CONTROL': 0xcb,                         # 短信控制上下线 */    
        'CALL_ONLINE': 0xcc,                         # 呼叫控制上线 */    
        'REMOTE_PIN': 0xcd,                          # 远程PIN功能操作 */
        'REMOTE_BYPASS': 0xd0,                       # 远程旁路*/
        'REMOTE_UNBYPASS': 0xd1,                     # 远程旁路恢复*/
        'REMOTE_SET_ALARMIN_CFG': 0xd2,              # 远程设置报警输入参数*/
        'REMOTE_GET_ALARMIN_CFG': 0xd3,              # 远程获取报警输入参数*/
        'REMOTE_SET_ALARMOUT_CFG': 0xd4,             # 远程设置报警输出参数*/
        'REMOTE_GET_ALARMOUT_CFG': 0xd5,             # 远程获取报警输出参数*/
        'REMOTE_ALARMOUT_OPEN_MAN': 0xd6,            # 远程手动开启报警输出*/
        'REMOTE_ALARMOUT_CLOSE_MAN': 0xd7,           # 远程手动关闭报警输出*/
        'REMOTE_ALARM_ENABLE_CFG': 0xd8,             # 远程设置报警主机的RS485串口使能状态*/
        'DBDATA_OUTPUT': 0xd9,                       # 导出数据库记录 */
        'DBDATA_INPUT': 0xda,                        # 导入数据库记录 */
        'MU_SWITCH': 0xdb,                           # 级联切换 */
        'MU_PTZ': 0xdc,                              # 级联PTZ控制 */
        'DELETE_LOGO': 0xdd,                         # 删除logo */
        'REMOTE_INQUEST_DEL_FILE': 0xde,             # 远程删除文件*/
        'LOCAL_CONF_REB_RAID': 0x101,                # 本地配置自动重建*/
        'LOCAL_CONF_SPARE': 0x102,                   # 本地配置热备*/
        'LOCAL_ADD_RAID': 0x103,                     # 本地创建阵列*/
        'LOCAL_DEL_RAID': 0x104,                     # 本地删除阵列*/
        'LOCAL_MIG_RAID': 0x105,                     # 本地迁移阵列*/
        'LOCAL_REB_RAID': 0x106,                     # 本地手动重建阵列*/
        'LOCAL_QUICK_CONF_RAID': 0x107,              # 本地一键配置*/
        'LOCAL_ADD_VD': 0x108,                       # 本地创建虚拟磁盘*/
        'LOCAL_DEL_VD': 0x109,                       # 本地删除虚拟磁盘*/
        'LOCAL_RP_VD': 0x10a,                        # 本地修复虚拟磁盘*/
        'LOCAL_STOP_RAID': 0x10d,                    # 本地暂停RAID操作(即安全拔盘)*/  
        'REMOTE_CONF_REB_RAID': 0x111,               # 远程配置自动重建*/
        'REMOTE_CONF_SPARE': 0x112,                  # 远程配置热备*/
        'REMOTE_ADD_RAID': 0x113,                    # 远程创建阵列*/
        'REMOTE_DEL_RAID': 0x114,                    # 远程删除阵列*/
        'REMOTE_MIG_RAID': 0x115,                    # 远程迁移阵列*/
        'REMOTE_REB_RAID': 0x116,                    # 远程手动重建阵列*/
        'REMOTE_QUICK_CONF_RAID': 0x117,             # 远程一键配置*/
        'REMOTE_ADD_VD': 0x118,                      # 远程创建虚拟磁盘*/
        'REMOTE_DEL_VD': 0x119,                      # 远程删除虚拟磁盘*/
        'REMOTE_RP_VD': 0x11a,                       # 远程修复虚拟磁盘*/
        'REMOTE_STOP_RAID': 0x11d,                   # 远程暂停RAID操作(即安全拔盘)*/
        'LOCAL_START_PIC_REC': 0x121,                # 本地开始抓图*/ 
        'LOCAL_STOP_PIC_REC': 0x122,                 # 本地停止抓图*/
        'LOCAL_SET_SNMP': 0x125,                     # 本地配置SNMP*/
        'LOCAL_TAG_OPT': 0x126,                      # 本地标签操作*/
        'REMOTE_START_PIC_REC': 0x131,               # 远程开始抓图*/
        'REMOTE_STOP_PIC_REC': 0x132,                # 远程停止抓图*/
        'REMOTE_SET_SNMP': 0x135,                    # 远程配置SNMP*/
        'REMOTE_TAG_OPT': 0x136,                     # 远程标签操作*/  
        'LOCAL_VOUT_SWITCH': 0x140,                  # 本地输出口切换操作*/
        'STREAM_CABAC': 0x141,                       # 码流压缩性能选项配置操作*/
        'LOCAL_SPARE_OPT': 0x142,                    # 本地N+1 热备相关操作*/
        'REMOTE_SPARE_OPT': 0x143,                   # 远程N+1 热备相关操作*/
        'LOCAL_IPCCFGFILE_OUTPUT': 0x144,            # 本地导出ipc配置文件*/
        'LOCAL_IPCCFGFILE_INPUT': 0x145,             # 本地导入ipc配置文件 */
        'LOCAL_IPC_UPGRADE': 0x146,                  # 本地升级IPC */
        'REMOTE_IPCCFGFILE_OUTPUT': 0x147,           # 远程导出ipc配置文件*/
        'REMOTE_IPCCFGFILE_INPUT': 0x148,            # 远程导入ipc配置文件*/
        'REMOTE_IPC_UPGRADE': 0x149,                 # 远程升级IPC */
        'LOCAL_UNLOAD_HDISK': 0x150,                 # 本地卸载硬盘*/
        'LOCAL_AUDIO_MIX': 0x151,                    # 本地配置音频混音参数*/
        'REMOTE_AUDIO_MIX': 0x152,                   # 远程配置音频混音参数*/
        'LOCAL_TRIAL_PAUSE': 0x153,                  # 本地暂停讯问*/
        'LOCAL_TRIAL_RESUME': 0x154,                 # 本地继续讯问*/
        'REMOTE_TRIAL_PAUSE': 0x155,                 # 远程暂停讯问*/
        'REMOTE_TRIAL_RESUME': 0x156,                # 远程继续讯问*/
        'REMOTE_MODIFY_VERIFICATION_CODE': 0x157,    # 修改平台的验证码*/
        'LOCAL_MAKECALL': 0x180,                     # 本地呼叫*/
        'LOCAL_REJECTCALL': 0x181,                   # 本地拒接*/
        'LOCAL_ANSWERCALL': 0x182,                   # 本地接听*/
        'LOCAL_HANGUPCALL': 0x183,                   # 本地挂断*/
        'REMOTE_MAKECALL': 0x188,                    # 远程呼叫*/
        'REMOTE_REJECTCALL': 0x189,                  # 远程拒接*/
        'REMOTE_ANSWERCALL': 0x18a,                  # 远程接听*/
        'REMOTE_HANGUPCALL': 0x18b,                  # 远程挂断*/
        'SET_MULTI_MASTER': 0x201,                   # 设置大屏主屏*/
        'SET_MULTI_SLAVE': 0x202,                    # 设置大屏子屏*/
        'CANCEL_MULTI_MASTER': 0x203,                # 取消大屏主屏*/
        'CANCEL_MULTI_SLAVE': 0x204,                 # 取消大屏子屏*/
        'DISPLAY_LOGO': 0x205,                       # 显示LOGO*/
        'HIDE_LOGO': 0x206,                          # 隐藏LOGO*/
        'SET_DEC_DELAY_LEVEL': 0x207,                # 解码通道延时级别设置*/
        'SET_BIGSCREEN_DIPLAY_AREA': 0x208,          # 设置大屏显示区域*/
        'CUT_VIDEO_SOURCE': 0x209,                   # 大屏视频源切割设置*/
        'SET_BASEMAP_AREA': 0x210,                   # 大屏底图区域设置*/
        'DOWNLOAD_BASEMAP': 0x211,                   # 下载大屏底图*/
        'CUT_BASEMAP': 0x212,                        # 底图切割配置*/
        'CONTROL_ELEC_ENLARGE': 0x213,               # 电子放大操作(放大或还原)*/
        'SET_OUTPUT_RESOLUTION': 0x214,              # 显示输出分辨率设置*/
        'SET_OSD': 0x216,                            # 显示OSD设置*/
        'RESTORE_DEC_STATUS': 0x217,                 # 恢复初始状态(场景切换时，解码恢复初始状态)*/
        'SCREEN_OPEN_SCREEN': 0x218,                 # 打开屏幕
        'SCREEN_CLOSE_SCREEN': 0x219,                # 关闭屏幕
        'SCREEN_SWITCH_SIGNAL': 0x21a,               # 信号源切换
        'SCREEN_MODIFY_NETWORK': 0x21b,              # 配置网络参数
        'SCREEN_MODIFY_LEDRES': 0x21c,               # 配置输出口LED分辨率
        'SCREEN_SHOW_NORMAL': 0x21d,                 # 配置窗口普通显示模式
        'SCREEN_SHOW_TILE': 0x21e,                   # 配置窗口平铺显示模式
        'SCREEN_DEC_NORMAL': 0x21f,                  # 配置普通解码模式
        'SCREEN_DEC_LOWLATENCY': 0x220,              # 配置低延时解码模式
        'SCREEN_MODIFY_SELFRES': 0x221,              # 配置信号源自定义分辨率
        'SCREEN_OUTPUT_POSITION': 0x222,             # 输出口关联屏幕
        'SCREEN_IMAGE_ENHANCE': 0x223,               # 图像增强
        'SCREEN_JOIN_SIGNAL': 0x224,                 # 信号源拼接
        'SCREEN_SIGNAL_OSD': 0x225,                  # 信号源字符叠加
        'SCREEN_ASSOCIATED_INTERACTION': 0x226,      # 信号源关联多屏互动服务器
        'SCREEN_MODIFY_MATRIX': 0x227,               # 配置矩阵参数
        'SCREEN_WND_TOP_KEEP': 0x228,                # 窗口置顶保持
        'SCREEN_WND_OPEN_KEEP': 0x229,               # 窗口打开保持
        'SCREEN_WALL_MIRROR': 0x22a,                 # 电视墙区域镜像
        'SCREEN_UPLOAD_BASEMAP': 0x22b,              # 上传底图
        'SCREEN_SHOW_BASEMAP': 0x22c,                # 显示底图
        'SCREEN_HIDE_BASEMAP': 0x22d,                # 隐藏底图
        'SCREEN_MODIFY_SERIAL': 0x22e,               # 配置串口参数
        'SCREEN_SET_INPUT': 0x251,                   # 修改输入源*/
        'SCREEN_SET_OUTPUT': 0x252,                  # 修改输出通道*/
        'SCREEN_SET_OSD': 0x253,                     # 修改虚拟LED*/
        'SCREEN_SET_LOGO': 0x254,                    # 修改LOGO*/
        'SCREEN_SET_LAYOUT': 0x255,                  # 设置布局*/
        'SCREEN_PICTUREPREVIEW': 0x256,              # 回显操作*/
        'SCREEN_GET_OSD': 0x257,                     # 获取虚拟LED*/
        'SCREEN_GET_LAYOUT': 0x258,                  # 获取布局*/
        'SCREEN_LAYOUT_CTRL': 0x259,                 # 布局控制*/
        'GET_ALL_VALID_WND': 0x260,                  # 获取所有有效窗口*/
        'GET_SIGNAL_WND': 0x261,                     # 获取单个窗口信息*/
        'WINDOW_CTRL': 0x262,                        # 窗口控制*/
        'GET_LAYOUT_LIST': 0x263,                    # 获取布局列表*/
        'LAYOUT_CTRL': 0x264,                        # 布局控制*/
        'SET_LAYOUT': 0x265,                         # 设置布局*/
        'GET_SIGNAL_LIST': 0x266,                    # 获取输入信号源列表*/
        'GET_PLAN_LIST': 0x267,                      # 获取预案列表*/
        'SET_PLAN': 0x268,                           # 修改预案*/
        'CTRL_PLAN': 0x269,                          # 控制预案*/
        'CTRL_SCREEN': 0x270,                        # 屏幕控制*/
        'ADD_NETSIG': 0x271,                         # 添加信号源*/
        'SET_NETSIG': 0x272,                         # 修改信号源*/
        'SET_DECBDCFG': 0x273,                       # 设置解码板参数*/
        'GET_DECBDCFG': 0x274,                       # 获取解码板参数*/
        'GET_DEVICE_STATUS': 0x275,                  # 获取设备信息*/
        'UPLOAD_PICTURE': 0x276,                     # 底图上传*/
        'SET_USERPWD': 0x277,                        # 设置用户密码*/
        'ADD_LAYOUT': 0x278,                         # 添加布局*/
        'DEL_LAYOUT': 0x279,                         # 删除布局*/
        'DEL_NETSIG': 0x280,                         # 删除信号源*/
        'ADD_PLAN': 0x281,                           # 添加预案*/
        'DEL_PLAN': 0x282,                           # 删除预案*/
        'GET_EXTERNAL_MATRIX_CFG': 0x283,            # 获取外接矩阵配置
        'SET_EXTERNAL_MATRIX_CFG': 0x284,            # 设置外接矩阵配置
        'VOIP_START': 0x28e,                         # VOIP对讲开始
        'VOIP_STOP': 0x28f,                          # VOIP对讲停止
        'WIN_TOP': 0x290,                            # 电视墙窗口置顶
        'WIN_BOTTOM': 0x291,                         # 电视墙窗口置底
        'LOCAL_LOAD_HDISK': 0x300,                   # 本地加载硬盘             
        'LOCAL_DELETE_HDISK': 0x301,                 # 本地删除异常不存在的硬盘
        'LOCAL_HARD_DISK_CHECK': 0x303,              # 本地物理硬盘自检
        'LOCAL_CFG_DEVICE_TYPE': 0x310,              # 本地配置设备类型
        'REMOTE_CFG_DEVICE_TYPE': 0x311,             # 远程配置设备类型
        'LOCAL_CFG_WORK_HOT_SERVER': 0x312,          # 本地配置工作机热备服务器
        'REMOTE_CFG_WORK_HOT_SERVER': 0x313,         # 远程配置工作机热备服务器
        'LOCAL_DELETE_WORK': 0x314,                  # 本地删除工作机
        'REMOTE_DELETE_WORK': 0x315,                 # 远程删除工作机
        'REMOTE_ADD_WORK': 0x317,                    # 远程添加工作机
        'LOCAL_IPCHEATMAP_OUTPUT': 0x318,            # 本地导出热度图文件      */
        'LOCAL_IPCHEATFLOW_OUTPUT': 0x319,           # 本地导出热度流量文件      */
        'REMOTE_SMS_SEND': 0x350,                    # 远程发送短信*/
        'LOCAL_SMS_SEND': 0x351,                     # 本地发送短信*/
        'ALARM_SMS_SEND': 0x352,                     # 发送短信报警*/
        'SMS_RECV': 0x353,                           # 接收短信*/
        'LOCAL_SMS_SEARCH': 0x354,                   # 本地搜索短信*/
        'REMOTE_SMS_SEARCH': 0x355,                  # 远程搜索短信*/
        'LOCAL_SMS_READ': 0x356,                     # 本地查看短信*/
        'REMOTE_SMS_READ': 0x357,                    # 远程查看短信*/
        'REMOTE_DIAL_CONNECT': 0x358,                # 远程开启手动拨号*/
        'REMOTE_DIAL_DISCONN': 0x359,                # 远程停止手动拨号*/
        'LOCAL_WHITELIST_SET': 0x35A,                # 本地配置白名单*/
        'REMOTE_WHITELIST_SET': 0x35B,               # 远程配置白名单*/
        'LOCAL_DIAL_PARA_SET': 0x35C,                # 本地配置拨号参数*/
        'REMOTE_DIAL_PARA_SET': 0x35D,               # 远程配置拨号参数*/
        'LOCAL_DIAL_SCHEDULE_SET': 0x35E,            # 本地配置拨号计划*/
        'REMOTE_DIAL_SCHEDULE_SET': 0x35F,           # 远程配置拨号计划*/
        'PLAT_OPER': 0x360,                          # 平台操作*/
        'REMOTE_CFG_POE_WORK_MODE': 0x361,           # 远程设置POE工作模式
        'LOCAL_CFG_POE_WORK_MODE': 0x362,            # 本地设置POE工作模式
        'REMOTE_CFG_FACE_CONTRAST': 0x363,           # 远程设置人脸比对配置
        'LOCAL_CFG_FACE_CONTRAST': 0x364,            # 本地设置人脸比对配置
        'REMOTE_CFG_WHITELIST_FACE_CONTRAST': 0x365, # 远程设置白名单人脸比对配置
        'LOCAL_CFG_WHITELIST_FACE_CONTRAST': 0x366,  # 本地设置白名单人脸比对配置
        'REMOTE_OPEN_DOOR': 0x400,                   # 远程开门
        'REMOTE_CLOSE_DOOR': 0x401,                  # 远程关门(受控)
        'REMOTE_ALWAYS_OPEN': 0x402,                 # 远程常开(自由)
        'REMOTE_ALWAYS_CLOSE': 0x403,                # 远程常关(禁用)
        'REMOTE_CHECK_TIME': 0x404,                  # 远程手动校时
        'NTP_CHECK_TIME': 0x405,                     # NTP自动校时
        'REMOTE_CLEAR_CARD': 0x406,                  # 远程清空卡号
        'REMOTE_RESTORE_CFG': 0x407,                 # 远程恢复默认参数
        'ALARMIN_ARM': 0x408,                        # 防区布防
        'ALARMIN_DISARM': 0x409,                     # 防区撤防
        'LOCAL_RESTORE_CFG': 0x40a,                  # 本地恢复默认参数 
        'REMOTE_CAPTURE_PIC': 0x40b,                 # 远程抓拍
        'MOD_NET_REPORT_CFG': 0x40c,                 # 修改网络中心参数配置
        'MOD_GPRS_REPORT_PARAM': 0x40d,              # 修改GPRS中心参数配置
        'MOD_REPORT_GROUP_PARAM': 0x40e,             # 修改中心组参数配置
        'AUTO_RENUMBER': 0x410,                      # 自动重新编号
        'AUTO_COMPLEMENT_NUMBER': 0x411,             # 自动补充编号
        'NORMAL_CFGFILE_INPUT': 0x412,               # 导入普通配置文件
        'NORMAL_CFGFILE_OUTTPUT': 0x413,             # 导出普通配置文件
        'CARD_RIGHT_INPUT': 0x414,                   # 导入卡权限参数
        'CARD_RIGHT_OUTTPUT': 0x415,                 # 导出卡权限参数
        'LOCAL_USB_UPGRADE': 0x416,                  # 本地U盘升级
        'REMOTE_VISITOR_CALL_LADDER': 0x417,         # 访客呼梯
        'REMOTE_HOUSEHOLD_CALL_LADDER': 0x418,       # 住户呼梯
        'REMOTE_ACTUAL_GUARD': 0x419,                # 远程实时布防
        'REMOTE_ACTUAL_UNGUARD': 0x41a,              # 远程实时撤防
        'REMOTE_CONTROL_NOT_CODE_OPER_FAILED': 0x41b,# 遥控器未对码操作失败
        'REMOTE_CONTROL_CLOSE_DOOR': 0x41c,          # 遥控器关门
        'REMOTE_CONTROL_OPEN_DOOR': 0x41d,           # 遥控器开门
        'REMOTE_CONTROL_ALWAYS_OPEN_DOOR': 0x41e,    # 遥控器常开门
        'OPERATION_CUSTOM1': 0x900,                  # 门禁自定义操作1
        'OPERATION_CUSTOM2': 0x901,                  # 门禁自定义操作2
        'OPERATION_CUSTOM3': 0x902,                  # 门禁自定义操作3
        'OPERATION_CUSTOM4': 0x903,                  # 门禁自定义操作4
        'OPERATION_CUSTOM5': 0x904,                  # 门禁自定义操作5
        'OPERATION_CUSTOM6': 0x905,                  # 门禁自定义操作6
        'OPERATION_CUSTOM7': 0x906,                  # 门禁自定义操作7
        'OPERATION_CUSTOM8': 0x907,                  # 门禁自定义操作8
        'OPERATION_CUSTOM9': 0x908,                  # 门禁自定义操作9
        'OPERATION_CUSTOM10': 0x909,                 # 门禁自定义操作10
        'OPERATION_CUSTOM11': 0x90a,                 # 门禁自定义操作11
        'OPERATION_CUSTOM12': 0x90b,                 # 门禁自定义操作12
        'OPERATION_CUSTOM13': 0x90c,                 # 门禁自定义操作13
        'OPERATION_CUSTOM14': 0x90d,                 # 门禁自定义操作14
        'OPERATION_CUSTOM15': 0x90e,                 # 门禁自定义操作15
        'OPERATION_CUSTOM16': 0x90f,                 # 门禁自定义操作16
        'OPERATION_CUSTOM17': 0x910,                 # 门禁自定义操作17
        'OPERATION_CUSTOM18': 0x911,                 # 门禁自定义操作18
        'OPERATION_CUSTOM19': 0x912,                 # 门禁自定义操作19
        'OPERATION_CUSTOM20': 0x913,                 # 门禁自定义操作20
        'OPERATION_CUSTOM21': 0x914,                 # 门禁自定义操作21
        'OPERATION_CUSTOM22': 0x915,                 # 门禁自定义操作22
        'OPERATION_CUSTOM23': 0x916,                 # 门禁自定义操作23
        'OPERATION_CUSTOM24': 0x917,                 # 门禁自定义操作24
        'OPERATION_CUSTOM25': 0x918,                 # 门禁自定义操作25
        'OPERATION_CUSTOM26': 0x919,                 # 门禁自定义操作26
        'OPERATION_CUSTOM27': 0x91a,                 # 门禁自定义操作27
        'OPERATION_CUSTOM28': 0x91b,                 # 门禁自定义操作28
        'OPERATION_CUSTOM29': 0x91c,                 # 门禁自定义操作29
        'OPERATION_CUSTOM30': 0x91d,                 # 门禁自定义操作30
        'OPERATION_CUSTOM31': 0x91e,                 # 门禁自定义操作31
        'OPERATION_CUSTOM32': 0x91f,                 # 门禁自定义操作32
        'OPERATION_CUSTOM33': 0x920,                 # 门禁自定义操作33
        'OPERATION_CUSTOM34': 0x921,                 # 门禁自定义操作34
        'OPERATION_CUSTOM35': 0x922,                 # 门禁自定义操作35
        'OPERATION_CUSTOM36': 0x923,                 # 门禁自定义操作36
        'OPERATION_CUSTOM37': 0x924,                 # 门禁自定义操作37
        'OPERATION_CUSTOM38': 0x925,                 # 门禁自定义操作38
        'OPERATION_CUSTOM39': 0x926,                 # 门禁自定义操作39
        'OPERATION_CUSTOM40': 0x927,                 # 门禁自定义操作40
        'OPERATION_CUSTOM41': 0x928,                 # 门禁自定义操作41
        'OPERATION_CUSTOM42': 0x929,                 # 门禁自定义操作42
        'OPERATION_CUSTOM43': 0x92a,                 # 门禁自定义操作43
        'OPERATION_CUSTOM44': 0x92b,                 # 门禁自定义操作44
        'OPERATION_CUSTOM45': 0x92c,                 # 门禁自定义操作45
        'OPERATION_CUSTOM46': 0x92d,                 # 门禁自定义操作46
        'OPERATION_CUSTOM47': 0x92e,                 # 门禁自定义操作47
        'OPERATION_CUSTOM48': 0x92f,                 # 门禁自定义操作48
        'OPERATION_CUSTOM49': 0x930,                 # 门禁自定义操作49
        'OPERATION_CUSTOM50': 0x931,                 # 门禁自定义操作50
        'OPERATION_CUSTOM51': 0x932,                 # 门禁自定义操作51
        'OPERATION_CUSTOM52': 0x933,                 # 门禁自定义操作52
        'OPERATION_CUSTOM53': 0x934,                 # 门禁自定义操作53
        'OPERATION_CUSTOM54': 0x935,                 # 门禁自定义操作54
        'OPERATION_CUSTOM55': 0x936,                 # 门禁自定义操作55
        'OPERATION_CUSTOM56': 0x937,                 # 门禁自定义操作56
        'OPERATION_CUSTOM57': 0x938,                 # 门禁自定义操作57
        'OPERATION_CUSTOM58': 0x939,                 # 门禁自定义操作58
        'OPERATION_CUSTOM59': 0x93a,                 # 门禁自定义操作59
        'OPERATION_CUSTOM60': 0x93b,                 # 门禁自定义操作60
        'OPERATION_CUSTOM61': 0x93c,                 # 门禁自定义操作61
        'OPERATION_CUSTOM62': 0x93d,                 # 门禁自定义操作62
        'OPERATION_CUSTOM63': 0x93e,                 # 门禁自定义操作63
        'OPERATION_CUSTOM64': 0x93f,                 # 门禁自定义操作64
        'SET_TRIGGERMODE_CFG': 0x1001,               # 设置触发模式参数*/
        'GET_TRIGGERMODE_CFG': 0x1002,               # 获取触发模式参数*/
        'SET_IOOUT_CFG': 0x1003,                     # 设置IO输出参数*/
        'GET_IOOUT_CFG': 0x1004,                     # 获取IO输出参数*/
        'GET_TRIGGERMODE_DEFAULT': 0x1005,           # 获取触发模式推荐参数*/
        'GET_ITCSTATUS': 0x1006,                     # 获取状态检测参数*/
        'SET_STATUS_DETECT_CFG': 0x1007,             # 设置状态检测参数*/
        'GET_STATUS_DETECT_CFG': 0x1008,             # 获取状态检测参数*/
        'SET_VIDEO_TRIGGERMODE_CFG': 0x1009,         # 设置视频触发模式参数*/
        'GET_VIDEO_TRIGGERMODE_CFG': 0x100a,         # 获取视频触发模式参数*/
        'LOCAL_ADD_CAR_INFO': 0x2001,                # 本地添加车辆信息*/
        'LOCAL_MOD_CAR_INFO': 0x2002,                # 本地修改车辆信息*/
        'LOCAL_DEL_CAR_INFO': 0x2003,                # 本地删除车辆信息*/
        'LOCAL_FIND_CAR_INFO': 0x2004,               # 本地查找车辆信息*/
        'LOCAL_ADD_MONITOR_INFO': 0x2005,            # 本地添加布控信息*/
        'LOCAL_MOD_MONITOR_INFO': 0x2006,            # 本地修改布控信息*/
        'LOCAL_DEL_MONITOR_INFO': 0x2007,            # 本地删除布控信息*/
        'LOCAL_FIND_MONITOR_INFO': 0x2008,           # 本地查询布控信息*/
        'LOCAL_FIND_NORMAL_PASS_INFO': 0x2009,       # 本地查询正常通行信息*/
        'LOCAL_FIND_ABNORMAL_PASS_INFO': 0x200a,     # 本地查询异常通行信息*/
        'LOCAL_FIND_PEDESTRIAN_PASS_INFO': 0x200b,   # 本地查询正常通行信息*/
        'LOCAL_PIC_PREVIEW': 0x200c,                 # 本地图片预览*/
        'LOCAL_SET_GATE_PARM_CFG': 0x200d,           # 设置本地配置出入口参数*/
        'LOCAL_GET_GATE_PARM_CFG': 0x200e,           # 获取本地配置出入口参数*/
        'LOCAL_SET_DATAUPLOAD_PARM_CFG': 0x200f,     # 设置本地配置数据上传参数*/
        'LOCAL_GET_DATAUPLOAD_PARM_CFG': 0x2010,     # 获取本地配置数据上传参数*/
        'LOCAL_DEVICE_CONTROL': 0x2011,              # 本地设备控制(本地开关闸)*/
        'LOCAL_ADD_EXTERNAL_DEVICE_INFO': 0x2012,    # 本地添加外接设备信息 */
        'LOCAL_MOD_EXTERNAL_DEVICE_INFO': 0x2013,    # 本地修改外接设备信息 */
        'LOCAL_DEL_EXTERNAL_DEVICE_INFO': 0x2014,    # 本地删除外接设备信息 */
        'LOCAL_FIND_EXTERNAL_DEVICE_INFO': 0x2015,   # 本地查询外接设备信息 */
        'LOCAL_ADD_CHARGE_RULE': 0x2016,             # 本地添加收费规则 */
        'LOCAL_MOD_CHARGE_RULE': 0x2017,             # 本地修改收费规则 */
        'LOCAL_DEL_CHARGE_RULE': 0x2018,             # 本地删除收费规则 */
        'LOCAL_FIND_CHARGE_RULE': 0x2019,            # 本地查询收费规则 */
        'LOCAL_COUNT_NORMAL_CURRENTINFO': 0x2020,    # 本地统计正常通行信息 */
        'LOCAL_EXPORT_NORMAL_CURRENTINFO_REPORT': 0x2021,# 本地导出正常通行信息统计报表 */
        'LOCAL_COUNT_ABNORMAL_CURRENTINFO': 0x2022,  # 本地统计异常通行信息 */
        'LOCAL_EXPORT_ABNORMAL_CURRENTINFO_REPORT': 0x2023,# 本地导出异常通行信息统计报表 */
        'LOCAL_COUNT_PEDESTRIAN_CURRENTINFO': 0x2024,# 本地统计行人通行信息 */
        'LOCAL_EXPORT_PEDESTRIAN_CURRENTINFO_REPORT': 0x2025,# 本地导出行人通行信息统计报表 */
        'LOCAL_FIND_CAR_CHARGEINFO': 0x2026,         # 本地查询过车收费信息 */
        'LOCAL_COUNT_CAR_CHARGEINFO': 0x2027,        # 本地统计过车收费信息 */
        'LOCAL_EXPORT_CAR_CHARGEINFO_REPORT': 0x2028,# 本地导出过车收费信息统计报表 */
        'LOCAL_FIND_SHIFTINFO': 0x2029,              # 本地查询交接班信息 */
        'LOCAL_FIND_CARDINFO': 0x2030,               # 本地查询卡片信息 */
        'LOCAL_ADD_RELIEF_RULE': 0x2031,             # 本地添加减免规则 */
        'LOCAL_MOD_RELIEF_RULE': 0x2032,             # 本地修改减免规则 */
        'LOCAL_DEL_RELIEF_RULE': 0x2033,             # 本地删除减免规则 */
        'LOCAL_FIND_RELIEF_RULE': 0x2034,            # 本地查询减免规则 */
        'LOCAL_GET_ENDETCFG': 0x2035,                # 本地获取出入口控制机离线检测配置 */ 
        'LOCAL_SET_ENDETCFG': 0x2036,                # 本地设置出入口控制机离线检测配置*/
        'LOCAL_SET_ENDEV_ISSUEDDATA': 0x2037,        # 本地设置出入口控制机下发卡片信息 */
        'LOCAL_DEL_ENDEV_ISSUEDDATA': 0x2038,        # 本地清空出入口控制机下发卡片信息 */
        'REMOTE_DEVICE_CONTROL': 0x2101,             # 远程设备控制*/
        'REMOTE_SET_GATE_PARM_CFG': 0x2102,          # 设置远程配置出入口参数*/
        'REMOTE_GET_GATE_PARM_CFG': 0x2103,          # 获取远程配置出入口参数*/
        'REMOTE_SET_DATAUPLOAD_PARM_CFG': 0x2104,    # 设置远程配置数据上传参数*/
        'REMOTE_GET_DATAUPLOAD_PARM_CFG': 0x2105,    # 获取远程配置数据上传参数*/
        'REMOTE_GET_BASE_INFO': 0x2106,              # 远程获取终端基本信息*/
        'REMOTE_GET_OVERLAP_CFG': 0x2107,            # 远程获取字符叠加参数配置*/              
        'REMOTE_SET_OVERLAP_CFG': 0x2108,            # 远程设置字符叠加参数配置*/ 
        'REMOTE_GET_ROAD_INFO': 0x2109,              # 远程获取路口信息*/
        'REMOTE_START_TRANSCHAN': 0x210a,            # 远程建立同步数据服务器*/
        'REMOTE_GET_ECTWORKSTATE': 0x210b,           # 远程获取出入口终端工作状态*/
        'REMOTE_GET_ECTCHANINFO': 0x210c,            # 远程获取出入口终端通道状态*/
        'REMOTE_ADD_EXTERNAL_DEVICE_INFO': 0x210d,   # 远程添加外接设备信息 */
        'REMOTE_MOD_EXTERNAL_DEVICE_INFO': 0x210e,   # 远程修改外接设备信息 */
        'REMOTE_GET_ENDETCFG': 0x210f,               # 远程获取出入口控制机离线检测配置 */ 
        'REMOTE_SET_ENDETCFG': 0x2110,               # 远程设置出入口控制机离线检测配置*/
        'REMOTE_ENDEV_ISSUEDDATA': 0x2111,           # 远程设置出入口控制机下发卡片信息 */
        'REMOTE_DEL_ENDEV_ISSUEDDATA': 0x2112,       # 远程清空出入口控制机下发卡片信息 */
        'REMOTE_ON_CTRL_LAMP': 0x2115,               # 开启远程控制车位指示灯*/       
        'REMOTE_OFF_CTRL_LAMP': 0x2116,              # 关闭远程控制车位指示灯*/
        'SET_VOICE_LEVEL_PARAM': 0x2117,             # 设置音量大小 */
        'SET_VOICE_INTERCOM_PARAM': 0x2118,          # 设置音量录音 */
        'SET_INTELLIGENT_PARAM': 0x2119,             # 智能配置*/ 
        'LOCAL_SET_RAID_SPEED': 0x211a,              # 本地设置raid速度*/
        'REMOTE_SET_RAID_SPEED': 0x211b,             # 远程设置raid速度*/
        'REMOTE_CREATE_STORAGE_POOL': 0x211c,        # 远程添加存储池
        'REMOTE_DEL_STORAGE_POOL': 0x211d,           # 远程删除存储池
        'REMOTE_DEL_PIC': 0x2120,                    # 远程删除图片数据
        'REMOTE_DEL_RECORD': 0x2121,                 # 远程删除录像数据
        'REMOTE_CLOUD_ENABLE': 0x2123,               # 远程设置云系统启用
        'REMOTE_CLOUD_DISABLE': 0x2124,              # 远程设置云系统禁用
        'REMOTE_CLOUD_MODIFY_PARAM': 0x2125,         # 远程修改存储池参数
        'REMOTE_CLOUD_MODIFY_VOLUME': 0x2126,        # 远程修改存储池容量
        'REMOTE_GET_GB28181_SERVICE_PARAM': 0x2127,  # 远程获取GB28181服务参数
        'REMOTE_SET_GB28181_SERVICE_PARAM': 0x2128,  # 远程设置GB28181服务参数
        'LOCAL_GET_GB28181_SERVICE_PARAM': 0x2129,   # 本地获取GB28181服务参数
        'LOCAL_SET_GB28181_SERVICE_PARAM': 0x212a,   # 本地配置B28181服务参数
        'REMOTE_SET_SIP_SERVER': 0x212b,             # 远程配置SIP SERVER
        'LOCAL_SET_SIP_SERVER': 0x212c,              # 本地配置SIP SERVER
        'LOCAL_BLACKWHITEFILE_OUTPUT': 0x212d,       # 本地黑白名单导出
        'LOCAL_BLACKWHITEFILE_INPUT': 0x212e,        # 本地黑白名单导入
        'REMOTE_BALCKWHITECFGFILE_OUTPUT': 0x212f,   # 远程黑白名单导出
        'REMOTE_BALCKWHITECFGFILE_INPUT': 0x2130,    # 远程黑白名单导入
        'REMOTE_CREATE_MOD_VIEWLIB_SPACE': 0x2200,   # 远程创建/修改视图库空间*/
        'REMOTE_DELETE_VIEWLIB_FILE': 0x2201,        # 远程删除视图库文件*/
        'REMOTE_DOWNLOAD_VIEWLIB_FILE': 0x2202,      # 远程下载视图库文件*/
        'REMOTE_UPLOAD_VIEWLIB_FILE': 0x2203,        # 远程上传视图库文件*/
        'LOCAL_CREATE_MOD_VIEWLIB_SPACE': 0x2204,    # 本地创建/修改视图库空间*/
        'LOCAL_SET_DEVICE_ACTIVE': 0x3000,           # 本地激活设备
        'REMOTE_SET_DEVICE_ACTIVE': 0x3001,          # 远程激活设备
        'LOCAL_PARA_FACTORY_DEFAULT': 0x3002,        # 本地回复出厂设置
        'REMOTE_PARA_FACTORY_DEFAULT': 0x3003,       # 远程恢复出厂设置
        'UPLAOD_STATIC_MATERIAL': 0x2401,            # 静态素材上传
        'UPLOAD_DYNAMIC_MATERIAL': 0x2402,           # 动态素材上传
        'DELETE_MATERIAL': 0x2403,                   # 删除素材
        'DOWNLOAD_STATIC_MATERIAL': 0x2404,          # 静态素材下载
        'COVER_STATIC_MATERIAL': 0x2405,             # 静态素材覆盖
        'APPROVE_MATERIAL': 0x2406,                  # 素材审核
        'UPLAOD_PROGRAM': 0x2407,                    # 上传节目
        'DOWNLOAD_PROGRAM': 0x2408,                  # 下载节目
        'DELETE_PROGRAM': 0x2409,                    # 删除节目
        'MODIFY_PROGRAM': 0x240a,                    # 节目属性修改
        'APPROVE_PRAGRAM': 0x240b,                   # 节目审核
        'UPLAOD_SCHEDULE': 0x240c,                   # 上传日程
        'DOWNLOAD_SCHEDULE': 0x240d,                 # 下载日程
        'DELETE_SCHEDULE': 0x240e,                   # 删除日程
        'MODIFY_SCHEDULE': 0x240f,                   # 修改日程属性
        'RELEASE_SCHEDULE': 0x2410,                  # 发布日程
        'ADD_TERMINAL': 0x2411,                      # 添加终端
        'DELETE_TERMINAL': 0x2412,                   # 删除终端
        'MODIFY_TERMIANL_PARAM': 0x2413,             # 修改终端参数            
        'MODIFY_TERMIANL_PLAY_PARAM': 0x2414,        # 配置终端播放参数
        'ADD_TERMIANL_GROUP': 0x2415,                # 添加终端组
        'MODIFY_TERMINAL_GROUP_PARAM': 0x2416,       # 修改终端组参数
        'DELETE_TERMIANL_GROUP': 0x2417,             # 删除终端组
        'TERMINAL_PLAY_CONTROL': 0x2418,             # 终端播放控制
        'TERMINAL_ON_OFF_LINE': 0x2419,              # 终端上下线
        'SET_SWITCH_PLAN': 0x241a,                   # 设置终端定时开关机计划
        'SET_VOLUME_PLAN': 0x241b,                   # 设置终端定时音量计划
        'TERMINAL_SCREENSHOT': 0x241c,               # 终端截屏
        'BACKUP_DATA': 0xc41,                        # 数据备份
        'TRANSFER_DATA': 0xc42,                      # 数据迁移
        'RESTORE_DATA': 0xc43,                       # 数据还原
        'SET_INPUT_PLAN': 0xc44,                     # 设置终端定时输入切换计划
        'TERMINAL_ADB': 0xc45,                       # 终端ADB配置
        'TERMINAL_VOLUME': 0xc46,                    # 终端音量配置
        'TERMINAL_LOGO': 0xc47,                      # 终端LOGO配置
        'TERMINAL_DEFAULT_SCHEDULE': 0xc48,          # 垫片日程使能
        'TERMINAL_PASSWORD': 0xc49,                  # 设置终端密码
        'TERMINAL_IP': 0xc4a,                        # 终端IP配置
        'TERMINAL_RELATE_IPC': 0xc4b,                # 终端关联IPC
        'TERMINAL_SERVER': 0xc4c,                    # 终端关联服务器配置
        'TERMINAL_SADP': 0xc4d,                      # 终端SADP开关配置
        'TERMINAL_TIMEZONE': 0xc4e,                  # 终端时区配置
        'TERMINAL_TEMP_PROTECT': 0xc4f,              # 终端温度保护配置
        'ADD_ORGANIZATION': 0xc50,                   # 添加组织
        'DELETE_ORGANIZATION': 0xc51,                # 删除组织
        'MODIFY_ORGANIZATION': 0xc52,                # 修改组织 
        'WEATHER_FACTORY': 0xc53,                    # 天气厂商配置 
        'SADP_ENABLE': 0xc54,                        # sadp开关配置 
        'SSH_ENABLE': 0xc55,                         # SSH开关配置
        'MODIFY_MATERIAL': 0xc56,                    # 素材参数修改 
        'INSERT_CHARACTER': 0xc57,                   # 插播文字消息
        'REMOTE_CONFERENCE_CONFIG': 0x2501,          # MCU会议配置
        'REMOTE_TERMINAL_CONFIG': 0x2502,            # MCU终端配置
        'REMOTE_GROUP_CONFIG': 0x2503,               # MCU分组配置
        'REMOTE_CONFERENCE_CTRL': 0x2504,            # MCU会议控制
        'REMOTE_TERMINAL_CTRL': 0x2505,              # MCU终端控制
        'LOCAL_RESET_LOGIN_PASSWORD': 0x2600,        # 本地重置admin登陆密码*/ 
        'REMOTE_RESET_LOGIN_PASSWORD': 0x2601,       # 远程重置admin登录密码 */
        'LOCAL_FACE_BASE_CREATE': 0x2602,            # 本地人脸对比库创建*/ 
        'REMOTE_FACE_BASE_CREATE': 0x2603,           # 远程人脸对比库创建*/
        'LOCAL_FACE_BASE_MODIFY': 0x2604,            # 本地人脸对比库修改*/ 
        'REMOTE_FACE_BASE_MODIFY': 0x2605,           # 远程人脸对比库修改*/
        'LOCAL_FACE_BASE_DELETE': 0x2606,            # 本地人脸对比库删除*/ 
        'REMOTE_FACE_BASE_DELETE': 0x2607,           # 远程人脸对比库删除*/
        'LOCAL_FACE_DATA_APPEND': 0x2608,            # 本地录入人脸数据*/ 
        'REMOTE_FACE_DATA_APPEND': 0x2609,           # 远程录入人脸数据*/
        'LOCAL_FACE_DATA_SEARCH': 0x2610,            # 本地人脸比对数据查找*/ 
        'REMOTE_FACE_DATA_SEARCH': 0x2611,           # 远程人脸比对数据查找*/
        'LOCAL_FACE_DATA_ANALYSIS': 0x2612,          # 本地图片分析操作*/ 
        'REMOTE_FACE_DATA_ANALYSIS': 0x2613,         # 远程图片分析操作*/
        'LOCAL_FACE_DATA_EDIT': 0x2614,              # 本地人脸数据修改*/ 
        'REMOTE_FACE_DATA_EDIT': 0x2615,             # 远程人脸数据修改*/
        'LOCAL_FACE_DATA_DELETE': 0x2616,            # 本地人脸数据删除*/ 
        'REMOTE_FACE_DATA_DELET': 0x2617,            # 远程人脸数据删除*/
        'LOCAL_VCA_ANALYSIS_CFG': 0x2618,            # 本地智能分析配置*/ 
        'REMOTE_VCA_ANALYSIS_CFG': 0x2619,           # 远程智能分析配置*/
        'LOCAL_FACE_BASE_IMPORT': 0x261a,            # 本地导入人脸库*/ 
        'LOCAL_FACE_BASE_EXPORT': 0x261b,            # 本地导出人脸库*/
        'REMOTE_CLUSTER_MODE_CONFIG': 0x261c,        # 远程集群模式配置操作*/
        'LOCAL_CLUSTER_MODE_CONFIG': 0x261d,         # 本地集群模式配置操作*/
        'REMOTE_CLUSTER_NETWORK_CONFIG': 0x261e,     # 远程集群组网配置操作*/
        'LOCAL_CLUSTER_NETWORK_CONFIG': 0x261f,      # 本地集群组网配置操作*/
        'REMOTE_CLUSTER_ADD_DEVICE': 0x2620,         # 远程集群添加设备操作*/
        'LOCAL_CLUSTER_ADD_DEVICE': 0x2621,          # 本地集群添加设备操作*/
        'REMOTE_CLUSTER_DEL_DEVICE': 0x2622,         # 远程集群删除设备操作*/
        'LOCAL_CLUSTER_DEL_DEVICE': 0x2623,          # 本地集群删除设备操作*/
        'REMOTE_HFPD_CFG': 0x2624,                   # 远程高频人员检测配置*/
    },
    'Information': {
        'All': 0x0,
        'HDD_INFO': 0xa1,                            # 硬盘信息*/
        'SMART_INFO': 0xa2,                          # SMART信息*/
        'REC_START': 0xa3,                           # 开始录像*/
        'REC_STOP': 0xa4,                            # 停止录像*/
        'REC_OVERDUE': 0xa5,                         # 过期录像删除*/
        'LINK_START': 0xa6,                          # 连接前端设备
        'LINK_STOP': 0xa7,                           # 断开前端设备　
        'NET_DISK_INFO': 0xa8,                       # 网络硬盘信息
        'RAID_INFO': 0xa9,                           # raid相关信息
        'RUN_STATUS_INFO': 0xaa,                     # 系统运行状态信息*/
        'SPARE_START_BACKUP': 0xab,                  # 热备系统开始备份指定工作机*/
        'SPARE_STOP_BACKUP': 0xac,                   # 热备系统停止备份指定工作机*/
        'SPARE_CLIENT_INFO': 0xad,                   # 热备客户机信息*/
        'ANR_RECORD_START': 0xae,                    # ANR录像开始*/
        'ANR_RECORD_END': 0xaf,                      # ANR录像结束*/
        'ANR_ADD_TIME_QUANTUM': 0xb0,                # ANR添加时间段*/
        'ANR_DEL_TIME_QUANTUM': 0xb1,                # ANR删除时间段*/
        'PIC_REC_START': 0xb3,                       # 开始抓图*/    
        'PIC_REC_STOP': 0xb4,                        # 停止抓图*/
        'PIC_REC_OVERDUE': 0xb5,                     # 过期图片文件删除 */
        'UNLOCK_RECORD': 0xc3,                       # 开锁记录
        'VIS_ALARM': 0xc4,                           # 防区报警
        'TALK_RECORD': 0xc5,                         # 通话记录
        'ACCESSORIES_MESSAGE': 0xc6,                 # 配件板信息
        'KMS_EXPAMSION_DISK_INSERT': 0xc7,           # KMS扩容盘插入
        'IPC_CONNECT': 0xc8,                         # IPC连接信息
        'INTELLIGENT_BOARD_STATUS': 0xc9,            # 智能板状态
        'IPC_CONNECT_STATUS': 0xca,                  # IPC连接状态
        'EZVIZ_OPERATION': 0xcc,                     # 萤石运行状态
        'CLUSTER_DEVICE_ONLINE': 0xcd,               # 集群设备上线
        'CLUSTER_MGR_SERVICE_STARTUP': 0xce,         # 集群管理服务启动
        'CLUSTER_BUSINESS_TRANSFER': 0xcf,           # 集群业务迁移
        'CLUSTER_STATUS': 0xd0,                      # 集群状态信息
        'CLUSTER_CS_STATUS': 0xd1,                   # 集群CS向CM发送设备状态失败，记录CS和CM的IP地址
        'CLUSTER_CM_STATUS': 0xd2,                   # CM状态切换，记录CM转变的角色，如leader、follower、candidate
    },
    'Event': {
        'All': 0x0,
        'LEGAL_CARD_PASS': 0x01,                     # 合法卡认证通过
        'CARD_AND_PSW_PASS': 0x02,                   # 刷卡加密码认证通过
        'CARD_AND_PSW_FAIL': 0x03,                   # 刷卡加密码认证失败
        'CARD_AND_PSW_TIMEOUT': 0x04,                # 数卡加密码认证超时
        'CARD_AND_PSW_OVER_TIME': 0x05,              # 刷卡加密码超次
        'CARD_NO_RIGHT': 0x06,                       # 未分配权限
        'CARD_INVALID_PERIOD': 0x07,                 # 无效时段
        'CARD_OUT_OF_DATE': 0x08,                    # 卡号过期
        'INVALID_CARD': 0x09,                        # 无此卡号
        'ANTI_SNEAK_FAIL': 0x0a,                     # 反潜回认证失败
        'INTERLOCK_DOOR_NOT_CLOSE': 0x0b,            # 互锁门未关闭
        'NOT_BELONG_MULTI_GROUP': 0x0c,              # 卡不属于多重认证群组
        'INVALID_MULTI_VERIFY_PERIOD': 0x0d,         # 卡不在多重认证时间段内
        'MULTI_VERIFY_SUPER_RIGHT_FAIL': 0x0e,       # 多重认证模式超级权限认证失败
        'MULTI_VERIFY_REMOTE_RIGHT_FAIL': 0x0f,      # 多重认证模式远程认证失败
        'MULTI_VERIFY_SUCCESS': 0x10,                # 多重认证成功
        'LEADER_CARD_OPEN_BEGIN': 0x11,              # 首卡开门开始
        'LEADER_CARD_OPEN_END': 0x12,                # 首卡开门结束
        'ALWAYS_OPEN_BEGIN': 0x13,                   # 常开状态开始
        'ALWAYS_OPEN_END': 0x14,                     # 常开状态结束
        'LOCK_OPEN': 0x15,                           # 门锁打开
        'LOCK_CLOSE': 0x16,                          # 门锁关闭
        'DOOR_BUTTON_PRESS': 0x17,                   # 开门按钮打开
        'DOOR_BUTTON_RELEASE': 0x18,                 # 开门按钮放开
        'DOOR_OPEN_NORMAL': 0x19,                    # 正常开门（门磁）
        'DOOR_CLOSE_NORMAL': 0x1a,                   # 正常关门（门磁）
        'DOOR_OPEN_ABNORMAL': 0x1b,                  # 门异常打开（门磁）
        'DOOR_OPEN_TIMEOUT': 0x1c,                   # 门打开超时（门磁）
        'ALARMOUT_ON': 0x1d,                         # 报警输出打开
        'ALARMOUT_OFF': 0x1e,                        # 报警输出关闭
        'ALWAYS_CLOSE_BEGIN': 0x1f,                  # 常关状态开始
        'ALWAYS_CLOSE_END': 0x20,                    # 常关状态结束                          
        'MULTI_VERIFY_NEED_REMOTE_OPEN': 0x21,       # 多重多重认证需要远程开门
        'MULTI_VERIFY_SUPERPASSWD_VERIFY_SUCCESS': 0x22,# 多重认证超级密码认证成功事件
        'MULTI_VERIFY_REPEAT_VERIFY': 0x23,          # 多重认证重复认证事件
        'MULTI_VERIFY_TIMEOUT': 0x24,                # 多重认证重复认证事件
        'DOORBELL_RINGING': 0x25,                    # 门铃响
        'FINGERPRINT_COMPARE_PASS': 0x26,            # 指纹比对通过
        'FINGERPRINT_COMPARE_FAIL': 0x27,            # 指纹比对失败
        'CARD_FINGERPRINT_VERIFY_PASS': 0x28,        # 刷卡加指纹认证通过
        'CARD_FINGERPRINT_VERIFY_FAIL': 0x29,        # 刷卡加指纹认证失败
        'CARD_FINGERPRINT_VERIFY_TIMEOUT': 0x2a,     # 刷卡加指纹认证超时
        'CARD_FINGERPRINT_PASSWD_VERIFY_PASS': 0x2b, # 刷卡加指纹加密码认证通过
        'CARD_FINGERPRINT_PASSWD_VERIFY_FAIL': 0x2c, # 刷卡加指纹加密码认证失败
        'CARD_FINGERPRINT_PASSWD_VERIFY_TIMEOUT': 0x2d,# 刷卡加指纹加密码认证超时
        'FINGERPRINT_PASSWD_VERIFY_PASS': 0x2e,      # 指纹加密码认证通过
        'FINGERPRINT_PASSWD_VERIFY_FAIL': 0x2f,      # 指纹加密码认证失败
        'FINGERPRINT_PASSWD_VERIFY_TIMEOUT': 0x30,   # 指纹加密码认证超时
        'FINGERPRINT_INEXISTENCE': 0x31,             # 指纹不存在
        'CARD_PLATFORM_VERIFY': 0x32,                # 刷卡平台认证
        'CALL_CENTER': 0x33,                         # 呼叫中心事件
        'FIRE_RELAY_TURN_ON_DOOR_ALWAYS_OPEN': 0x34, # 消防继电器导通触发门常开
        'FIRE_RELAY_RECOVER_DOOR_RECOVER_NORMAL': 0x35,# 消防继电器恢复门恢复正常
        'FACE_AND_FP_VERIFY_PASS': 0x36,             # 人脸加指纹认证通过
        'FACE_AND_FP_VERIFY_FAIL': 0x37,             # 人脸加指纹认证失败
        'FACE_AND_FP_VERIFY_TIMEOUT': 0x38,          # 人脸加指纹认证超时
        'FACE_AND_PW_VERIFY_PASS': 0x39,             # 人脸加密码认证通过
        'FACE_AND_PW_VERIFY_FAIL': 0x3a,             # 人脸加密码认证失败
        'FACE_AND_PW_VERIFY_TIMEOUT': 0x3b,          # 人脸加密码认证超时
        'FACE_AND_CARD_VERIFY_PASS': 0x3c,           # 人脸加刷卡认证通过
        'FACE_AND_CARD_VERIFY_FAIL': 0x3d,           # 人脸加刷卡认证失败
        'FACE_AND_CARD_VERIFY_TIMEOUT': 0x3e,        # 人脸加刷卡认证超时
        'FACE_AND_PW_AND_FP_VERIFY_PASS': 0x3f,      # 人脸加密码加指纹认证通过
        'FACE_AND_PW_AND_FP_VERIFY_FAIL': 0x40,      # 人脸加密码加指纹认证失败
        'FACE_AND_PW_AND_FP_VERIFY_TIMEOUT': 0x41,   # 人脸加密码加指纹认证超时
        'FACE_CARD_AND_FP_VERIFY_PASS': 0x42,        # 人脸加刷卡加指纹认证通过
        'FACE_CARD_AND_FP_VERIFY_FAIL': 0x43,        # 人脸加刷卡加指纹认证失败
        'FACE_CARD_AND_FP_VERIFY_TIMEOUT': 0x44,     # 人脸加刷卡加指纹认证超时
        'EMPLOYEENO_AND_FP_VERIFY_PASS': 0x45,       # 工号加指纹认证通过
        'EMPLOYEENO_AND_FP_VERIFY_FAIL': 0x46,       # 工号加指纹认证失败
        'EMPLOYEENO_AND_FP_VERIFY_TIMEOUT': 0x47,    # 工号加指纹认证超时
        'EMPLOYEENO_AND_FP_AND_PW_VERIFY_PASS': 0x48,# 工号加指纹加密码认证通过
        'EMPLOYEENO_AND_FP_AND_PW_VERIFY_FAIL': 0x49,# 工号加指纹加密码认证失败
        'EMPLOYEENO_AND_FP_AND_PW_VERIFY_TIMEOUT': 0x4a,# 工号加指纹加密码认证超时
        'FACE_VERIFY_PASS': 0x4b,                    # 人脸认证通过
        'FACE_VERIFY_FAIL': 0x4c,                    # 人脸认证失败
        'EMPLOYEENO_AND_FACE_VERIFY_PASS': 0x4d,     # 工号加人脸认证通过
        'EMPLOYEENO_AND_FACE_VERIFY_FAIL': 0x4e,     # 工号加人脸认证失败
        'EMPLOYEENO_AND_FACE_VERIFY_TIMEOUT': 0x4f,  # 工号加人脸认证超时
        'FACE_RECOGNIZE_FAIL': 0x50,                 # 人脸识别失败
        'FIRSTCARD_AUTHORIZE_BEGIN': 0x51,           # 首卡授权开始
        'FIRSTCARD_AUTHORIZE_END': 0x52,             # 首卡授权结束
        'DOORLOCK_INPUT_SHORT_CIRCUIT': 0x53,        # 门锁输入短路报警
        'DOORLOCK_INPUT_BROKEN_CIRCUIT': 0x54,       # 门锁输入断路报警
        'DOORLOCK_INPUT_EXCEPTION': 0x55,            # 门锁输入异常报警
        'DOORCONTACT_INPUT_SHORT_CIRCUIT': 0x56,     # 门磁输入短路报警
        'DOORCONTACT_INPUT_BROKEN_CIRCUIT': 0x57,    # 门磁输入断路报警
        'DOORCONTACT_INPUT_EXCEPTION': 0x58,         # 门磁输入异常报警
        'OPENBUTTON_INPUT_SHORT_CIRCUIT': 0x59,      # 开门按钮输入短路报警
        'OPENBUTTON_INPUT_BROKEN_CIRCUIT': 0x5a,     # 开门按钮输入断路报警
        'OPENBUTTON_INPUT_EXCEPTION': 0x5b,          # 开门按钮输入异常报警
        'DOORLOCK_OPEN_EXCEPTION': 0x5c,             # 门锁异常打开
        'DOORLOCK_OPEN_TIMEOUT': 0x5d,               # 门锁打开超时
        'FIRSTCARD_OPEN_WITHOUT_AUTHORIZE': 0x5e,    # 首卡未授权开门失败
        'CALL_LADDER_RELAY_BREAK': 0x5f,             # 呼梯继电器断开
        'CALL_LADDER_RELAY_CLOSE': 0x60,             # 呼梯继电器闭合
        'AUTO_KEY_RELAY_BREAK': 0x61,                # 自动按键继电器断开
        'AUTO_KEY_RELAY_CLOSE': 0x62,                # 自动按键继电器闭合
        'KEY_CONTROL_RELAY_BREAK': 0x63,             # 按键梯控继电器断开
        'KEY_CONTROL_RELAY_CLOSE': 0x64,             # 按键梯控继电器闭合
        'EMPLOYEENO_AND_PW_PASS': 0x65,              # 工号加密码认证通过
        'EMPLOYEENO_AND_PW_FAIL': 0x66,              # 工号加密码认证失败
        'EMPLOYEENO_AND_PW_TIMEOUT': 0x67,           # 工号加密码认证超时
        'HUMAN_DETECT_FAIL': 0x68,                   # 真人检测失败
        'PEOPLE_AND_ID_CARD_COMPARE_PASS': 0x69,     # 人证比对通过
        'PEOPLE_AND_ID_CARD_COMPARE_FAIL': 0x70,     # 人证比对失败
        'CERTIFICATE_BLACK_LIST': 0x71,              # 黑名单事件
        'LEGAL_MESSAGE': 0x72,                       # 合法短信
        'ILLEGAL_MESSAGE': 0x73,                     # 非法短信
        'MAC_DETECT': 0x74,                          # MAC侦测
        'DOOR_OPEN_OR_DORMANT_FAIL': 0x75,           # 门状态常闭或休眠状态认证失败
        'AUTH_PLAN_DORMANT_FAIL': 0x76,              # 认证计划休眠模式认证失败
        'CARD_ENCRYPT_VERIFY_FAIL': 0x77,            # 卡加密校验失败
        'SUBMARINEBACK_REPLY_FAIL': 0x78,            # 反潜回服务器应答失败
        'DOOR_OPEN_OR_DORMANT_OPEN_FAIL': 0x82,      # 门常闭或休眠时开门按钮开门失败
        'HEART_BEAT': 0x83,                          # 心跳事件
        'DOOR_OPEN_OR_DORMANT_LINKAGE_OPEN_FAIL': 0x84,# 门常闭或休眠时开门联动开门失败
        'TRAILING': 0x85,                            # 尾随通行
        'REVERSE_ACCESS': 0x86,                      # 反向闯入
        'FORCE_ACCESS': 0x87,                        # 外力冲撞
        'CLIMBING_OVER_GATE': 0x88,                  # 翻越
        'PASSING_TIMEOUT': 0x89,                     # 通行超时
        'INTRUSION_ALARM': 0x8a,                     # 误闯报警
        'FREE_GATE_PASS_NOT_AUTH': 0x8b,             # 闸机自由通行时未认证通过
        'DROP_ARM_BLOCK': 0x8c,                      # 摆臂被阻挡
        'DROP_ARM_BLOCK_RESUME': 0x8d,               # 摆臂阻挡消除
        'EVENT_CUSTOM1': 0x500,                      # 门禁自定义事件1
        'EVENT_CUSTOM2': 0x501,                      # 门禁自定义事件2
        'EVENT_CUSTOM3': 0x502,                      # 门禁自定义事件3
        'EVENT_CUSTOM4': 0x503,                      # 门禁自定义事件4
        'EVENT_CUSTOM5': 0x504,                      # 门禁自定义事件5
        'EVENT_CUSTOM6': 0x505,                      # 门禁自定义事件6
        'EVENT_CUSTOM7': 0x506,                      # 门禁自定义事件7
        'EVENT_CUSTOM8': 0x507,                      # 门禁自定义事件8
        'EVENT_CUSTOM9': 0x508,                      # 门禁自定义事件9
        'EVENT_CUSTOM10': 0x509,                     # 门禁自定义事件10
        'EVENT_CUSTOM11': 0x50a,                     # 门禁自定义事件11
        'EVENT_CUSTOM12': 0x50b,                     # 门禁自定义事件12
        'EVENT_CUSTOM13': 0x50c,                     # 门禁自定义事件13
        'EVENT_CUSTOM14': 0x50d,                     # 门禁自定义事件14
        'EVENT_CUSTOM15': 0x50e,                     # 门禁自定义事件15
        'EVENT_CUSTOM16': 0x50f,                     # 门禁自定义事件16
        'EVENT_CUSTOM17': 0x510,                     # 门禁自定义事件17
        'EVENT_CUSTOM18': 0x511,                     # 门禁自定义事件18
        'EVENT_CUSTOM19': 0x512,                     # 门禁自定义事件19
        'EVENT_CUSTOM20': 0x513,                     # 门禁自定义事件20
        'EVENT_CUSTOM21': 0x514,                     # 门禁自定义事件21
        'EVENT_CUSTOM22': 0x515,                     # 门禁自定义事件22
        'EVENT_CUSTOM23': 0x516,                     # 门禁自定义事件23
        'EVENT_CUSTOM24': 0x517,                     # 门禁自定义事件24
        'EVENT_CUSTOM25': 0x518,                     # 门禁自定义事件25
        'EVENT_CUSTOM26': 0x519,                     # 门禁自定义事件26
        'EVENT_CUSTOM27': 0x51a,                     # 门禁自定义事件27
        'EVENT_CUSTOM28': 0x51b,                     # 门禁自定义事件28
        'EVENT_CUSTOM29': 0x51c,                     # 门禁自定义事件29
        'EVENT_CUSTOM30': 0x51d,                     # 门禁自定义事件30
        'EVENT_CUSTOM31': 0x51e,                     # 门禁自定义事件31
        'EVENT_CUSTOM32': 0x51f,                     # 门禁自定义事件32
        'EVENT_CUSTOM33': 0x520,                     # 门禁自定义事件33
        'EVENT_CUSTOM34': 0x521,                     # 门禁自定义事件34
        'EVENT_CUSTOM35': 0x522,                     # 门禁自定义事件35
        'EVENT_CUSTOM36': 0x523,                     # 门禁自定义事件36
        'EVENT_CUSTOM37': 0x524,                     # 门禁自定义事件37
        'EVENT_CUSTOM38': 0x525,                     # 门禁自定义事件38
        'EVENT_CUSTOM39': 0x526,                     # 门禁自定义事件39
        'EVENT_CUSTOM40': 0x527,                     # 门禁自定义事件40
        'EVENT_CUSTOM41': 0x528,                     # 门禁自定义事件41
        'EVENT_CUSTOM42': 0x529,                     # 门禁自定义事件42
        'EVENT_CUSTOM43': 0x52a,                     # 门禁自定义事件43
        'EVENT_CUSTOM44': 0x52b,                     # 门禁自定义事件44
        'EVENT_CUSTOM45': 0x52c,                     # 门禁自定义事件45
        'EVENT_CUSTOM46': 0x52d,                     # 门禁自定义事件46
        'EVENT_CUSTOM47': 0x52e,                     # 门禁自定义事件47
        'EVENT_CUSTOM48': 0x52f,                     # 门禁自定义事件48
        'EVENT_CUSTOM49': 0x530,                     # 门禁自定义事件49
        'EVENT_CUSTOM50': 0x531,                     # 门禁自定义事件50
        'EVENT_CUSTOM51': 0x532,                     # 门禁自定义事件51
        'EVENT_CUSTOM52': 0x533,                     # 门禁自定义事件52
        'EVENT_CUSTOM53': 0x534,                     # 门禁自定义事件53
        'EVENT_CUSTOM54': 0x535,                     # 门禁自定义事件54
        'EVENT_CUSTOM55': 0x536,                     # 门禁自定义事件55
        'EVENT_CUSTOM56': 0x537,                     # 门禁自定义事件56
        'EVENT_CUSTOM57': 0x538,                     # 门禁自定义事件57
        'EVENT_CUSTOM58': 0x539,                     # 门禁自定义事件58
        'EVENT_CUSTOM59': 0x53a,                     # 门禁自定义事件59
        'EVENT_CUSTOM60': 0x53b,                     # 门禁自定义事件60
        'EVENT_CUSTOM61': 0x53c,                     # 门禁自定义事件61
        'EVENT_CUSTOM62': 0x53d,                     # 门禁自定义事件62
        'EVENT_CUSTOM63': 0x53e,                     # 门禁自定义事件63
        'EVENT_CUSTOM64': 0x53f,                     # 门禁自定义事件64
    },
}




log_major_type_map = {
    'Information': 0x4,
    'All': 0x0,
    'Alarm': 0x1,
    'Exception': 0x2,
    'Operation': 0x3,
    'Event': 0x5,
}
log_para_type_map = {
    0x1: 'PARA_VIDEOOUT',
    0x2: 'PARA_IMAGE',
    0x4: 'PARA_ENCODE',
    0x8: 'PARA_NETWORK',
    0x10: 'PARA_ALARM',
    0x20: 'PARA_EXCEPTION',
    0x40: 'PARA_DECODER',
    0x80: 'PARA_RS232',
    0x100: 'PARA_PREVIEW',
    0x200: 'PARA_SECURITY',
    0x400: 'PARA_DATETIME',
    0x800: 'PARA_FRAMETYPE',
    0x1000: 'PARA_DETECTION',
    0x1001: 'PARA_VCA_RULE',
    0x1002: 'PARA_VCA_CTRL',
    0x1003: 'PARA_VCA_PLATE',
    0x2000: 'PARA_CODESPLITTER',
    0x2001: 'PARA_RS485',
    0x2002: 'PARA_DEVICE',
    0x2003: 'PARA_HARDDISK',
    0x2004: 'PARA_AUTOBOOT',
    0x2005: 'PARA_HOLIDAY',
    0x2006: 'PARA_IPC',
}

# 云台控制命令映射表
ptz_command_map = {
    'LIGHT_PWRON': 2,          # 接通灯光电源
    'WIPER_PWRON': 3,          # 接通雨刷开关
    'FAN_PWRON': 4,            # 接通风扇开关
    'HEATER_PWRON': 5,         # 接通加热器开关
    'AUX_PWRON1': 6,           # 接通辅助设备开关
    'AUX_PWRON2': 7,           # 接通辅助设备开关
    'ZOOM_IN': 11,             # 焦距以速度SS变大(倍率变大)
    'ZOOM_OUT': 12,            # 焦距以速度SS变小(倍率变小)
    'FOCUS_NEAR': 13,          # 焦点以速度SS前调
    'FOCUS_FAR': 14,           # 焦点以速度SS后调
    'IRIS_OPEN': 15,           # 光圈以速度SS扩大
    'IRIS_CLOSE': 16,          # 光圈以速度SS缩小
    'TILT_UP': 21,             # 云台以SS的速度上仰
    'TILT_DOWN': 22,           # 云台以SS的速度下俯
    'PAN_LEFT': 23,            # 云台以SS的速度左转
    'PAN_RIGHT': 24,           # 云台以SS的速度右转
    'UP_LEFT': 25,             # 云台以SS的速度上仰和左转
    'UP_RIGHT': 26,            # 云台以SS的速度上仰和右转
    'DOWN_LEFT': 27,           # 云台以SS的速度下俯和左转
    'DOWN_RIGHT': 28,          # 云台以SS的速度下俯和右转
    'PAN_AUTO': 29,            # 云台以SS的速度左右自动扫描
}


# 使能，是否有效
Enable = {
    0: "False",
    1: "True",
    0xff: "Invalid",
}
reverse_Enable = {}
for key in list(Enable.keys()):
    reverse_Enable[Enable[key]] = key


stream_type = {
    0: 'Main',
    1: 'Sub',
    2: 'Event',
    3: 'Third'}
reverse_stream_type = {}
for key in list(stream_type.keys()):
    reverse_stream_type[stream_type[key]] = key


SVCLevel = {
    0: "no",
    1: "half",
    2: "three_quarter",
}
reverse_SVCLevel = {}
for key in list(SVCLevel.keys()):
    reverse_SVCLevel[SVCLevel[key]] = key



# 录象延时时间
RecordTime = {
    0: "5s",
    1: "10s",
    2: "30s",
    3: "1m",
    4: "2m",
    5: "5m",
    6: "10m",
}
reverse_RecordTime = {}
for key in list(RecordTime.keys()):
    reverse_RecordTime[RecordTime[key]] = key


# 预录时间
PreRecordTime = {
    0: "disable",
    1: "5s",
    2: "10s",
    3: "15s",
    4: "20s",
    5: "25s",
    6: "30s",
    7: "max time",
}
reverse_PreRecordTime = {}
for key in list(PreRecordTime.keys()):
    reverse_PreRecordTime[PreRecordTime[key]] = key


# 录象类型
RecordType = {
    0: "scheduled record",
    1: "motion detection record",
    2: "alarm record",
    3: "motion|alarm",
    4: "motion & alarm",
    5: "command trigger",
    6: "intelligent alarm record",
    10: "PIR alarm",
    11: "wireless alarm",
    12: "calling for help alarm",
    13: "PIR|wireless|calling for help alarm",
    14: "intelligent traffic event",
    15: "line detection",
    16: 'field detection',
    17: 'audio exception',
    18: 'scenechange detection',
    19: 'intelligent detection',
    20: 'face detection',
    21: 'pos record',
    22: 'region entrance detection',
    23: 'region exit detection',
    24: 'loitering detection',
    25: 'people gather detection',
    26: 'rapidmove detection',
    27: 'parking detection',
    28: 'unattended baggage detection',
    29: 'attended baggage detection',
    30: 'fire detection',
    31: 'vandalproof detection',
}
reverse_RecordType = {}
for key in list(RecordType.keys()):
    reverse_RecordType[RecordType[key]] = key


# 录像类型映射表(搜索条件)
record_type_map_for_search = {
    'All': 0xff,                        # 全部
    'Schedule': 0,                      # 定时录像
    'Motion Detect': 1,                 # 移动侦测
    'Alarm': 2,                         # 报警触发
    'Alarm|Motion': 3,                  # 报警触发或移动侦测
    'Alarm&Motion': 4,                  # 报警触发和移动侦测
    'Command': 5,                       # 命令触发录像
    'Manual': 6,                        # 手动录像
    'VCA Alarm': 7,                     # 智能报警
    'PIR Alarm': 10,                    # PIR报警
    'WIRELESS Alarm': 11,               # 无线报警
    'CALLHELP Alarm': 12,               # 呼救报警
    'PIR|WIRELESS|CALLHELP Alarm': 13,  # PIR|无线|呼救报警
    'Intelligent Transportation': 14,   # 智能交通事件
    'Line Detection': 15,               # 越界侦测
    'Field Detectuin': 16,              # 区域入侵
    'Audio Exception': 17,              # 声音异常
    'Scenechange Detection': 18,        # 场景变更侦测
    'Intelligent Detection': 19,        # 智能侦测
    'Face Detection': 20,               # 人脸侦测
    'SignalAlarm': 21,                      # 信号量
    'ReturnBack': 22,                   # 回传
    'ReturnBackRecord': 23,            # 回迁录像
    'Cover': 24,                       # 遮挡
    'EneterArea': 26,                  # 进入区域侦测
    'LeaveArea': 27,                    # 离开区域侦测
    'Hover': 28,                        # 徘徊侦测
    'HighDensity': 29,                  # 人员聚集侦测
    'FastMove': 30,                     # 快速运动侦测
    'Park': 31,                         # 停车侦测
    'Left': 32,                         # 物品遗留侦测
    'Take': 33,                         # 物品拿取侦测
    'Fire': 34,                          # 火点检测
    'Vandalproof': 35,                  # 防破坏检测
}

# 文件锁定类型映射表(搜索条件)
file_lock_map_for_search = {
    'All': 0xff,                        # 所有文件(包括锁定和未锁定)
    'Unlock': 0,                        # 未锁定文件
    'Lock': 1,                          # 锁定文件
}


# ATM交易类型
transaction_type = {
    1: "All",
    2: "Search",
    3: "Withdraw",
    4: "Edit Password",
    5: "Transfer",
    6: "No Card Search",
    7: "No Card Deposit",
    8: "Swallow Money",
    9: "Swallow Card",
    10: "Custom",
}

reverse_transaction_type = reverse(transaction_type)

# 是否带卡号查找
use_card = {
    0: "No Card",
    1: "By Card",
    2: "By Transaction Type",
    3: "By Transation Amount",
    4: "Combinate Type"
}

reverse_use_card = reverse(use_card)

search_file_by_streamtype = {
    'Main': 0,
    'Sub': 1,
    'Third': 2,
    'All': 3
}

# 文件锁定类型映射表(搜索结果)
file_lock_map_for_result = {
    0: 'Unlock',                        # 未锁定文件
    1: 'Lock',                          # 锁定文件
}

# 录像类型映射表(搜索结果)
record_type_map_for_result = {
    0: 'Schedule',                      # 定时录像
    1: 'Motion Detect',                 # 移动侦测
    2: 'Alarm',                         # 报警触发
    3: 'Alarm|Motion',                  # 报警触发或移动侦测
    4: 'Alarm&Motion',                  # 报警触发和移动侦测
    5: 'Command',                       # 命令触发录像
    6: 'Manual',                        # 手动录像
    7: 'Vibration',                     # 震动报警
    8: 'Environment',                   # 环境报警
    9: 'VCA Alarm',                     # 智能报警
    10: 'PIR Alarm',                    # PIR报警
    11: 'WIRELESS Alarm',               # 无线报警
    12: 'CALLHELP Alarm',               # 呼救报警
    13: 'Motion|Alarm|PIR|WIRELESS|CALLHELP',  # 移动|报警输入|PIR|无线报警|呼救报警
    14: 'Intelligent Transportation',   # 智能交通事件
    15: 'Line Detection',               # 越界侦测
    16: 'Field Detectuin',              # 区域入侵
    17: 'Audio Exception',  # 声音异常
    18: 'Scenechange Detection',        # 场景变更侦测
    19: 'Intelligent Detection',        # 智能侦测
    20: 'Face Detection',               # 人脸侦测
}

# # 图片类型映射表(搜索条件)
# picture_type_map = {
#     'All': 0xff,                            # 全部
#     'Schedule': 0,                          # 定时抓图
#     'Motion Detect': 1,                     # 移动侦测抓图
#     'Alarm': 2,                             # 报警抓图
#     'Alarm|Motion': 3,                      # 报警触发或移动侦测抓图
#     'Alarm&Motion': 4,                      # 报警触发和移动侦测抓图
#     'Manual Capture': 6,                    # 手动抓图
#     'VCA Alarm': 9,                         # 智能报警
#     'PIR Alarm': 10,                        # PIR报警
#     'WIRELESS Alarm': 11,                   # 无线报警
#     'CALLHELP Alarm': 12,                   # 呼救报警
#     'Preview Capture': 0xa,                 # 预览时截图
#     'Detect Face Alarm': 0xd,               # 人脸检测报警
#     'Traverse Plane Detection Alarm': 0xe,  # 越界侦测报警
#     'Field Detection Alarm': 0xf,           # 区域入侵侦测
#     'Scene Detection': 0x10,                # 场景变更侦测
#     'Local Playback Capture': 0x11,         # 设备本地回放时截图
#     'Intelligent Detection': 0x12,          # 智能侦测
#     'Region Entrance Detection': 0x13,      # 进入区域侦测
#     'Region Exit Detection': 0x14,          # 离开区域侦测
#     'Loitering Detection': 0x15,             # 徘徊侦测
#     'People Gather Detection': 0x16,        # 人员聚集侦测
#     'Rapidmove Detection': 0x17,            # 快速运动侦测
#     'Parking Detection': 0x18,              # 停车侦测
#     'Unattended Baggage Detection': 0x19,   # 物品遗留侦测
#     'Attended Baggage Detection': 0x1a,     # 物品拿取侦测
#     'Fire Detection': 0x1e,                 # 火点检测
#     'Vandalproof Detection': 0x1f,          # 防破坏检测
#     'FaceCapture': 0x25,                       # 人脸抓拍
#     'faceCapture': 0x25,                       # 人脸抓拍
#     'mixedTargetDetection': 0x31,                       # 混合目标检测
#     'vehicleDetection': 0x1b,                       # 车牌侦测
#     'HVTVehicleDetection': 0x1c                      # 混行检测
# }

# 图片类型后缀名映射表
pic_type_ext_map = {
    'Schedule': 'TIMING',                               # 定时抓图
    'Motion Detect': 'MOTDEC',                          # 移动侦测
    'Alarm': 'ALARMIN',                                 # 报警输入
    'WIRELESS Alarm': 'WIRELESS',                       # 无线门磁
    'PIR Alarm': 'PIR',                                 # 人体感应
    'CALLHELP Alarm': 'CALLHELP',                       # 呼救报警
    'Detect Face Alarm': 'FACEDETECT',                  # 人脸侦测
    'Scene Detection': 'SCENECHANGE',                   # 场景变更
    'Traverse Plane Detection Alarm': 'LINEDETECT',     # 越界侦测报警
    'Field Detection Alarm': 'INTRUDEDETECT',           # 区域入侵侦测
}

ProvinceMapping = {
    # 0: "ANHUI",   该值保留
    1: "AOMEN",
    2: "BEIJING",
    3: "CHONGQING",
    4: "FUJIAN",
    5: "GANSU",
    6: "GUANGDONG",
    7: "GUANGXI",
    8: "GUIZHOU",
    9: "HAINAN",
    10: "HEBEI",
    11: "HENAN",
    12: "HEILONGJIANG",
    13: "HUBEI",
    14: "HUNAN",
    15: "JILIN",
    16: "JIANGSU",
    17: "JIANGXI",
    18: "LIAONING",
    19: "NEIMENGGU",
    20: "NINGXIA",
    21: "QINGHAI",
    22: "SHANDONG",
    23: "SHANXI_JIN",
    24: "SHANXI_SHAN",
    25: "SHANGHAI",
    26: "SICHUAN",
    27: "TAIWAN",
    28: "TIANJIN",
    29: "XIZANG",
    30: "XIANGGANG",
    31: "XINJIANG",
    32: "YUNNAN",
    33: "ZHEJIANG",
    34: "ANHUI",
    0xff: "ALL"
}
reverse_ProvinceMapping = reverse(ProvinceMapping)

# 图片检索生效项
TrafficType = {
    'LICENSE': 1,
    'PLATECOLOR': 2,
    'CARDNO': 4,
    'PLATETYPE': 8,
    'LISTTYPE': 10,
    'INDEX': 20,
    'OPERATE_INDEX': 40
}

# 车辆类型
VehicleType = {
    'OTHER': 1,
    'SMALLCAR': 2,
    'BIGCAR': 4,
    'BUS': 8,
    'TRUCK': 10,
    'CAR': 20,
    'MINIBUS': 40,
    'SMALL_TRUCK': 80
}

# 混行检测查找子类型
SubHvtType = {
    'All': 0,
    'MotorVehicle': 1,
    'Non-MotorVehicle': 2,
    'Pedestrian': 3
}

# 违章类型
IllegalType = {
    'POSTPIC': 1,
    'LOWSPEED': 2,
    'HIGHSPEED': 4,
    'RETROGRADE': 8,
    'RUSH_REDLIGHT': 10,
    'PRESS_LANE': 20,
    'VIOLATE_GUIDE': 40,
    'ROAD_STRAND': 80,
    'VEHICLE_ILLEGAL_LANE': 100,
    'ILLEGAL_LANE_CHANGE': 200,
    'ILLEGAL_LANE_DRIVE': 400,
    'VIOLATE_BAN': 800,
    'CROSS_PARKING': 1000,
    'GREEN_PARKING': 2000
}

class NET_DVR_REGION_CLIP_COND(Structure):
    pass
NET_DVR_REGION_CLIP_COND._fields_ = [
    ("dwSize", DWORD),
    ("dwChannel", DWORD),
    ("dwStreamType", DWORD),
    ("byRes", BYTE * 8)
]
LPNET_DVR_REGION_CLIP_COND = POINTER(NET_DVR_REGION_CLIP_COND)

class NET_DVR_SYSTEM_TIME(Structure):
    pass
NET_DVR_SYSTEM_TIME._fields_ = [
    ("wYear", WORD),
    ("wMonth", WORD),
    ("wDay", WORD),
    ("wHour", WORD),
    ("wMinute", WORD),
    ("wSecond", WORD),
    ("wMilliSec", WORD),
    ("byRes", BYTE * 2),
]
LPNET_DVR_SYSTEM_TIME = POINTER(NET_DVR_SYSTEM_TIME)

class NET_AIOP_VIDEO_HEAD(Structure):
    pass
NET_AIOP_VIDEO_HEAD._fields_ = [
    ("dwSize", DWORD),
    ("dwChannel", DWORD),
    ("struTime", NET_DVR_SYSTEM_TIME),
    ("szTaskID", c_char * 64),
    ("dwAIOPDataSize", DWORD),
    ("dwPictureSize", DWORD),
    ("szMPID", c_char * 64),
    ("pBufferAIOPData", POINTER(BYTE)),
    ("pBufferPictureSize", POINTER(BYTE)),
    ("byRes", BYTE * 184),
]
LPNET_AIOP_VIDEO_HEAD = POINTER(NET_AIOP_VIDEO_HEAD)

class NET_AIOP_PICTURE_HEAD(Structure):
    pass
NET_AIOP_PICTURE_HEAD._fields_ = [
    ("dwSize", DWORD),
    ("struTime", NET_DVR_SYSTEM_TIME),
    ("szPID", c_char * 64),
    ("dwAIOPDataSize", DWORD),
    ("byStatus", BYTE),
    ("byRes1", BYTE * 3),
    ("szMPID", c_char * 64),
    ("pBufferAIOPData", POINTER(BYTE)),
    ("byRes", BYTE * 184),
]
LPNET_AIOP_PICTURE_HEAD = POINTER(NET_AIOP_PICTURE_HEAD)

class NET_AIOP_POLLING_SNAP_HEAD(Structure):
    pass
NET_AIOP_POLLING_SNAP_HEAD._fields_ = [
    ("dwSize", DWORD),
    ("dwChannel", DWORD),
    ("struTime", NET_DVR_SYSTEM_TIME),
    ("szTaskID", c_char * 64),
    ("dwAIOPDataSize", DWORD),
    ("dwPictureSize", DWORD),
    ("szMPID", c_char * 64),
    ("pBufferAIOPData", POINTER(BYTE)),
    ("pBufferPictureSize", POINTER(BYTE)),
    ("byRes", BYTE * 184),
]
LPNET_AIOP_POLLING_SNAP_HEAD = POINTER(NET_AIOP_POLLING_SNAP_HEAD)

class NET_AIOP_POLLING_VIDEO_HEAD(Structure):
    pass
NET_AIOP_POLLING_VIDEO_HEAD._fields_ = [
    ("dwSize", DWORD),
    ("dwChannel", DWORD),
    ("struTime", NET_DVR_SYSTEM_TIME),
    ("szTaskID", c_char * 64),
    ("dwAIOPDataSize", DWORD),
    ("dwPictureSize", DWORD),
    ("szMPID", c_char * 64),
    ("pBufferAIOPData", POINTER(BYTE)),
    ("pBufferPictureSize", POINTER(BYTE)),
    ("byRes", BYTE * 184),
]
LPNET_AIOP_POLLING_VIDEO_HEAD = POINTER(NET_AIOP_POLLING_VIDEO_HEAD)

class tagNET_DVR_MIME_UNIT(Structure):
    pass
tagNET_DVR_MIME_UNIT._fields_ = [
    # HCNetSDK.h 41341
    ('szContentType', c_char * 32),
    ('szName', c_char * 256),
    ('szFilename', c_char * 256),
    ('dwContentLen', DWORD),
    ('pContent', STRING),
    ('bySelfRead', BYTE),
    ('byRes', BYTE * 15),
]
NET_DVR_MIME_UNIT = tagNET_DVR_MIME_UNIT
LPNET_DVR_MIME_UNIT = POINTER(tagNET_DVR_MIME_UNIT)
# HCNetSDK.h 41355
class tagNET_DVR_XML_CONFIG_INPUT(Structure):
    pass
tagNET_DVR_XML_CONFIG_INPUT._fields_ = [
    # HCNetSDK.h 41355
    ('dwSize', DWORD),
    ('lpRequestUrl', c_void_p),
    ('dwRequestUrlLen', DWORD),
    ('lpInBuffer', c_void_p),
    ('dwInBufferSize', DWORD),
    ('dwRecvTimeOut', DWORD),
    ('byForceEncrpt', BYTE),
    ('byNumOfMultiPart', BYTE),
    ('byRes', BYTE * 30),
]
LPNET_DVR_XML_CONFIG_INPUT = POINTER(tagNET_DVR_XML_CONFIG_INPUT)
NET_DVR_XML_CONFIG_INPUT = tagNET_DVR_XML_CONFIG_INPUT
# HCNetSDK.h 41368
class tagNET_DVR_XML_CONFIG_OUTPUT(Structure):
    pass
tagNET_DVR_XML_CONFIG_OUTPUT._fields_ = [
    # HCNetSDK.h 41368
    ('dwSize', DWORD),
    ('lpOutBuffer', c_void_p),
    ('dwOutBufferSize', DWORD),
    ('dwReturnedXMLSize', DWORD),
    ('lpStatusBuffer', c_void_p),
    ('dwStatusSize', DWORD),
    ('byRes', BYTE * 32),
]
LPNET_DVR_XML_CONFIG_OUTPUT = POINTER(tagNET_DVR_XML_CONFIG_OUTPUT)
NET_DVR_XML_CONFIG_OUTPUT = tagNET_DVR_XML_CONFIG_OUTPUT


class tagNET_DVR_FACELIB_COND(Structure):
    pass
tagNET_DVR_FACELIB_COND._fields_ = [
    # HCNetSDK.h 50325
    ('dwSize', DWORD),
    ('szFDID', c_char * 256),
    ('byConcurrent', BYTE),
    ('byCover', BYTE),
    ('byCustomFaceLibID', BYTE),
    ('byPictureSaveMode', BYTE),
    ('byIdentityKey', BYTE * 64),
    ('byRes', BYTE * 60),
]
LPNET_DVR_FACELIB_COND = POINTER(tagNET_DVR_FACELIB_COND)
NET_DVR_FACELIB_COND = tagNET_DVR_FACELIB_COND

class tagNET_DVR_SEND_PARAM_IN(Structure):
    pass
tagNET_DVR_SEND_PARAM_IN._fields_ = [
    # HCNetSDK.h 40091
    ('pSendData', POINTER(BYTE)),
    ('dwSendDataLen', DWORD),
    ('struTime', NET_DVR_TIME_V30),
    ('byPicType', BYTE),
    ('byRes1', BYTE * 3),
    ('dwPicMangeNo', DWORD),
    ('sPicName', BYTE * 32),
    ('dwPicDisplayTime', DWORD),
    ('pSendAppendData', POINTER(BYTE)),
    ('dwSendAppendDataLen', DWORD),
    ('byRes', BYTE * 192),
]
LPNET_DVR_SEND_PARAM_IN = POINTER(tagNET_DVR_SEND_PARAM_IN)
NET_DVR_SEND_PARAM_IN = tagNET_DVR_SEND_PARAM_IN

class tagNET_DVR_UPLOAD_FILE_RET(Structure):
    pass
tagNET_DVR_UPLOAD_FILE_RET._fields_ = [
    # HCNetSDK.h 40875
    ('sUrl', BYTE * 240),
    ('byRes', BYTE * 260),
]
LPNET_DVR_UPLOAD_FILE_RET = POINTER(tagNET_DVR_UPLOAD_FILE_RET)
NET_DVR_UPLOAD_FILE_RET = tagNET_DVR_UPLOAD_FILE_RET

class tagNET_DVR_SENSOR_ADJUSTMENT(Structure):
    pass
tagNET_DVR_SENSOR_ADJUSTMENT._fields_ = [
    # Sensor调节参数结构体
    ("dwSize", DWORD),
    ("byType", BYTE),
    ("bySensorNo", BYTE),
    ("byRes", BYTE * 2),
    ("iAdjustMentRange", c_int),
    ("byR", BYTE),
    ("byG", BYTE),
    ("byB", BYTE),
    ("byRes1", BYTE * 125)
    ]
LPNET_DVR_SENSOR_ADJUSTMENT = POINTER(tagNET_DVR_SENSOR_ADJUSTMENT)
NET_DVR_SENSOR_ADJUSTMENT = tagNET_DVR_SENSOR_ADJUSTMENT

class tagNET_DVR_STD_CONTROL(Structure):
    pass
tagNET_DVR_STD_CONTROL._fields_ = [
    # 远程控制输入输出参数结构体
    ("lpCondBuffer", LPVOID),
    ("dwCondSize", DWORD),
    ("lpStatusBuffer", LPVOID),
    ("dwStatusSize", DWORD),
    ("lpXmlBuffer", LPVOID),
    ("dwXmlSize", DWORD),
    ("byDataType", BYTE),
    ("byRes", BYTE * 55)
    ]
LPNET_DVR_STD_CONTROL = POINTER(tagNET_DVR_STD_CONTROL)
NET_DVR_STD_CONTROL = tagNET_DVR_STD_CONTROL

class tagNET_DVR_SENSOR_ADJUSTMENT_INFO(Structure):
    pass
tagNET_DVR_SENSOR_ADJUSTMENT_INFO._fields_ = [
    # Sensor调节信息结构体
    ("dwSize", DWORD),
    ("iPan", c_int),
    ("iTilt", c_int),
    ("iRotation", c_int),
    ("iFieldAngle", c_int),
    ("byRes", BYTE * 128)
    ]
LPNET_DVR_SENSOR_ADJUSTMENT_INFO = POINTER(tagNET_DVR_SENSOR_ADJUSTMENT_INFO)
NET_DVR_SENSOR_ADJUSTMENT_INFO = tagNET_DVR_SENSOR_ADJUSTMENT_INFO

class tagNET_DVR_STD_CONFIG(Structure):
    pass
tagNET_DVR_STD_CONFIG._fields_ = [
    # 远程控制输入输出参数结构体
    ("lpCondBuffer", LPVOID),
    ("dwCondSize", DWORD),
    ("lpInBuffer", LPVOID),
    ("dwInSize", DWORD),
    ("lpOutBuffer", LPVOID),
    ("dwOutSize", DWORD),
    ("lpStatusBuffer", LPVOID),
    ("dwStatusSize", DWORD),
    ("lpXmlBuffer", LPVOID),
    ("dwXmlSize", DWORD),
    ("byDataType", BYTE),
    ("byRes", BYTE * 23)
    ]
LPNET_DVR_STD_CONFIG = POINTER(tagNET_DVR_STD_CONFIG)
NET_DVR_STD_CONFIG = tagNET_DVR_STD_CONFIG