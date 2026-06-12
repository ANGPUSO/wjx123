# -*- coding: utf-8 -*-
"""
@Auth ： Fanghe.Lin
@File ：HikSdkDefine.py
@IDE ：PyCharm
@Time ： 2024/3/18 19:15
@Institution: Hikvision, China
"""

# !/usr/bin/env python
# -*- coding: utf-8 -*-

# ---------------------------------------------------------
#
# 压缩参数结构体
#
# ---------------------------------------------------------

HostIP = '0.0.0.0'


def reverse(d):
    result = {}
    for key, val in list(d.items()):
        result[val] = key
    return result


# 声音异常报警类型
vca_audio_abnormal_type = {
    1: "AudioInputAbnormal",
    2: "AudioInputSuddenChange",
}

# 压缩参数类型
Compression = {
    0: "VEncType_M",
    1: "VideoEncComplexity_M",
    2: "AudioEncType_M",
    3: "StreamType_M",
    4: "Resolution_M",
    5: "CBRVBR_M",
    6: "PicQuality_M",
    7: "bps_M(K)",
    8: "fps_M",
    9: "I_M",
    10: "PBBP_M",
    11: "VEncType_S",
    12: "VideoEncComplexity_S",
    13: "AudioEncType_S",
    14: "StreamType_S",
    15: "Resolution_S",
    16: "CBRVBR_S",
    17: "PicQuality_S",
    18: "bps_S(K)",
    19: "fps_S",
    20: "I_S",
    21: "PBBP_S"
}

reverse_Compression = {}

for key in list(Compression.keys()):
    reverse_Compression[Compression[key]] = key

# 视频编码类型, 亦称 码流算法 byVideoEncType
VideoEncType = {
    0: "H.264_Hik",
    1: "H.264_Std",
    2: "Mpeg4_Std",
    7: "M_Jpeg",
    8: "MPEG2",
    9: "SVAC",
    10: "H.265"
}

reverse_VideoEncType = {}

for key in list(VideoEncType.keys()):
    reverse_VideoEncType[VideoEncType[key]] = key

# 视频编码复杂度 byVideoEncComplexity
VideoEncComplexity = {
    0: "Low",
    1: "Middle",
    2: "High"
}

reverse_VideoEncComplexity = {}

for key in list(VideoEncComplexity.keys()):
    reverse_VideoEncComplexity[VideoEncComplexity[key]] = key

# 音频编码类型
AudioEncType = {
    0: "OggVorbis",
    1: "G711_U",
    2: "G711_A",
    5: "MP2L2",
    6: "G726",
    7: "AAC",
    8: "PCM"
}

reverse_AudioEncType = {}

for key in list(AudioEncType.keys()):
    reverse_AudioEncType[AudioEncType[key]] = key

# 码流类型 byStreamType
StreamType = {
    0: "V",
    1: "AV",
}

reverse_StreamType = {}

for key in list(StreamType.keys()):
    reverse_StreamType[StreamType[key]] = key

# 分辨率 byResolution ,码流压缩参数
Resolution = {
    0: "DCIF",  # (528*384/528*320)
    1: "CIF",  # (352*288/352*240)
    2: "QCIF",  # (176*144/176*120)
    3: "4CIF",  # (704*576/704*480)
    4: "2CIF",  # (704*288/704*240)
    6: "QVGA",  # (320*240)
    7: "QQVGA",  # (160*120)
    12: "384*288",
    13: "576*576",
    16: "VGA",  # (640*480)
    17: "UXGA",  # (1600*1200)
    18: "SVGA",  # (800*600)
    19: "HD720P",  # (1280*720)
    20: "XVGA",  # (1280*960)
    21: "HD900P",  # (1600*900)
    23: "1536*1536",
    24: "1920*1920",
    27: "1920*1080",
    28: "2560*1920",
    29: "1600*304",
    30: "2048*1536",
    31: "2448*2048",
    32: "2448*1200",
    33: "2448*800",
    34: "XGA",  # (1024*768)
    35: "SXGA",  # (1280*1024)
    36: "WD1",  # (960*576/960*480)
    37: "1080i",  # (1920*1080)
    38: "WXGA",  # (1440*900)
    39: "HD_F",  # (1920*1080/1280*720)
    40: "HD_H",  # (1920*540/1280*360)
    41: "HD_Q",  # (960*540/630*360)
    42: "2336*1744",
    43: "1920*1456",
    44: "2592*2048",
    45: "3296*2472",
    46: "1376*768",
    47: "1366*768",
    48: "1360*768",
    49: "WSXGA",  # 1680*1050
    50: "720*720",
    51: "1280*1280",
    52: "2048*768",
    53: "2048*2048",
    54: "2560*2048",
    55: "3072*2048",
    56: "2304*1296",
    57: "WXGA",  # 1360*768
    58: "1600*600",
    59: "1600*900",
    60: "2752*2208",
    62: "4000*3000",
    63: "4096*2160",
    64: "3840*2160",
    65: "4000*2250",
    66: "3072*1728",
    67: "2592*1944",
    70: "2560*1440",
    71: "1024*1024",
    72: "160*128",
    73: "324*240",
    74: "324*256",
    75: "336*256",
    76: "640*512",
    77: "2720*2048",
    78: "384*256",
    79: "384*216",
    80: "320*256",
    81: "320*180",
    82: "320*192",
    83: "512*384",
    84: "325*256",
    85: "256*192",
    86: "640*360",
    87: "1776x1340",
    88: "1936x1092",
    89: "2080x784",
    90: "2144x604",
    91: "1920*1200",
    92: "4064*3040",
    93: "3040*3040",
    94: "3072*2304",
    95: "3072*1152",
    96: "2560*2560",
    97: "2688*1536",
    98: "2688*1520",
    99: "3072*3072",
    100: "3392*2008",
    101: "4000*3080",
    102: "960*720",
    103: "1024*1536",
    104: "704*1056",
    105: "352*528",
    106: "2048*1530",
    107: "2560*1600",
    108: "2800*2100",
    109: "4088*4088",
    110: "4000*3072",
    111: "960*1080(1080p Lite)",
    112: "640*720(half 720p)",
    113: "640*960",
    114: "320*480",
    115: "3840*2400",
    116: "3840*1680",
    117: "2560*1120",
    118: "704*320",
    119: "1200*1920",
    120: "480*768",
    121: "768*480",
    122: "320*512",
    123: "512*320",
    124: "4096*1800",
    125: "1280*560",
    126: "2400*3840",
    127: "480*272",
    128: "512*272",
    129: "2592*2592",
    130: "1792*2880",
    131: "1600*2560",
    132: "2720*1192",
    133: "3MP(1920*1536/2048*1536)",
    134: "5MP(2560*1944)",
    135: "2560*960",
    136: "2064*1544",
    137: "4096*1200",
    138: "3840*1080",
    139: "2720*800",
    140: "512*232",
    141: "704*200",
    142: "512*152",
    143: "2048*896",
    144: "2048*600",
    145: "1280*376",
    146: "2592*1520",
    147: "2592*1536",
    148: "3072*8192",
    149: "768*2048",
    150: "8208*3072",
    151: "4096*1536",
    152: "6912*2800",
    153: "3456*1400",
    154: "480*720",
    155: "800*450",
    156: "480*270",
    157: "2560*1536",
    160: "3264*2448",
    161: "288*320",
    162: "144*176",
    163: "480*640",
    164: "240*320",
    165: "120*160",
    166: "576*720",
    167: "720*1280",
    168: "576*960",
    173: "7008*1080",
    174: "3504*540",
    177: "4096*1440",
    178: "4096*1080",
    186: "3200*1800",
    187: "1752*272",
    188: "872*136",
    190: "3520*544",
    191: "2592*1440",
    209: "3000*3000",
    0xff: "Auto"
}

reverse_Resolution = {}

for key in list(Resolution.keys()):
    reverse_Resolution[Resolution[key]] = key

# 码率类型 byBitrateType
BitrateType = {
    0: "VBR",
    1: "CBR",
}

reverse_BitrateType = {}

for key in list(BitrateType.keys()):
    reverse_BitrateType[BitrateType[key]] = key

# byPicQuality 图象质量
PicQuality = {
    0: "Highest",
    1: "Higher",
    2: "High",
    3: "Average",
    4: "Lower",
    5: "Lowest",
}

reverse_PicQuality = {}

for key in list(PicQuality.keys()):
    reverse_PicQuality[PicQuality[key]] = key

# 音频码率
AudioBitrate = {
    0: 'Default',
    1: '8K',
    2: '16K',
    3: '32K',
    4: '64K',
    5: '128K',
    6: '192K',
    7: '40K',
    8: '48K',
    9: '56K',
    10: '80K',
    11: '96K',
    12: '112K',
    13: '144K',
    14: '160K'
}
reverse_AudioBitrate = {}

for key in list(AudioBitrate.keys()):
    reverse_AudioBitrate[AudioBitrate[key]] = key

# 音频采样率
AudioSamplingRate = {
    0: 'Default',
    1: '16K',
    2: '32K',
    3: '48K',
    4: '44.1K',
    5: '8K'
}
reverse_AudioSamplingRate = {}

for key in list(AudioSamplingRate.keys()):
    reverse_AudioSamplingRate[AudioSamplingRate[key]] = key

# 码率 dwVideoBitrate
VideoBitrate = {
    1: "16K",
    2: "32K",
    3: "48K",
    4: "64K",
    5: "80K",
    6: "96K",
    7: "128K",
    8: "160K",
    9: "192K",
    10: "224K",
    11: "256K",
    12: "320K",
    13: "384K",
    14: "448K",
    15: "512K",
    16: "640K",
    17: "768K",
    18: "896K",
    19: "1024K",
    20: "1280K",
    21: "1536K",
    22: "1792K",
    23: "2048K",
    24: "3072K",
    25: "4096K",
    26: "8192K",
    27: "16384K",
}

reverse_VideoBitrate = {}

for key in list(VideoBitrate.keys()):
    reverse_VideoBitrate[VideoBitrate[key]] = key

# 帧率 dwVideoFrameRate
VideoFrameRate = {
    0: "all",
    1: "0.0625",
    2: "0.125",
    3: "0.25",
    4: "0.5",
    5: "1",
    6: "2",
    7: "4",
    8: "6",
    9: "8",
    10: "10",
    11: "12",
    12: "16",
    13: "20",
    14: "15",
    15: "18",
    16: "22",
    17: "25",
    18: "30",
    19: "35",
    20: "40",
    21: "45",
    22: "50",
    23: "55",
    24: "60",
    25: "3",
    26: "5",
    27: "7",
    28: "9",
    29: "100",
    30: "120",
    31: "24",
    32: "48"
}

reverse_VideoFrameRate = {}

for key in list(VideoFrameRate.keys()):
    reverse_VideoFrameRate[VideoFrameRate[key]] = key

# 帧格式 byIntervalBPFrame
IntervalBPFrame = {
    0: "BBP",
    1: "BP",
    2: "P",
    # 0xff:u"Invalid",
}

reverse_IntervalBPFrame = {}

for key in list(IntervalBPFrame.keys()):
    reverse_IntervalBPFrame[IntervalBPFrame[key]] = key

# ---------------------------------------------------------
#
# OSD参数结构体
#
# ---------------------------------------------------------
# 是否启用  byValid
Valid = {
    0: "不启用",
    1: "启用"
}

reverse_Valid = {}
for key in list(Valid.keys()):
    reverse_Valid[Valid[key]] = key

# 显示模式
DispMode = {
    1: 'Transparent',  # 透明
    2: 'Translucent',  # 半透明
    3: 'Coverage'  # 覆盖
}
reverse_DispMode = {val: key for key, val in list(DispMode.items())}

# 光圈模式
IrisMode = {
    1: "ManualIris",
    0: "AutoIris",
}

IrisMode = reverse(IrisMode)

PreRecordTime = {
    0: "不预录",
    1: "5秒",
    2: "10秒",
    3: "15秒",
    4: "20秒",
    5: "25秒",
    6: "30秒",
    7: "尽可能预录"
}

reverse_PreRecordTime = {}
for key in list(PreRecordTime.keys()):
    reverse_PreRecordTime[PreRecordTime[key]] = key

capture_pic_quality = {
    0: "Best",
    1: "Better",
    2: "Normal",
}

reverse_capture_pic_quality = {}
for key in list(capture_pic_quality.keys()):
    reverse_capture_pic_quality[capture_pic_quality[key]] = key

# # 分辨率 byResolution
# FileResolution = {
#     "528*384": 0,  # DCIF
#     "528*320": 0,
#     "352*288": 1,  # CIF
#     "352*240": 1,
#     "176*144": 2,  # QCIF
#     "176*120": 2,
#     "704*576": 3,  # 4CIF
#     "704*480": 3,
#     "704*288": 4,  # 2CIF
#     "704*240": 4,
#     "320*240": 6,  # QVGA
#     "160*120": 7,  # QQVGA
#     "384*288": 12,
#     "576*576": 13,
#     "640*480": 16,  # VGA
#     "1600*1200": 17,  # UXGA
#     "800*600": 18,  # SVGA
#     "1280*720": 19,  # HD720P
#     "1280*960": 20,  # XVGA
#     "1600*900": 21,  # HD900P
#     "1536*1536": 23,
#     "1920*1920": 24,
#     "1920*1080": 27,
#     "2560*1920": 28,
#     "1600*304": 29,
#     "2048*1536": 30,
#     "2448*2048": 31,
#     "2448*1200": 32,
#     "2448*800": 33,
#     "1024*768": 34,  # XGA
#     "1280*1024": 35,  # SXGA
#     "960*576": 36,  # WD1
#     "960*480": 36,  # WD1
#     "1920*1080": 37,  # 1080i
#     "1440*900": 38,
#     "1920*1080": 39,
#     "1280*720": 39,
#     "11920*540": 40,
#     "1280*360": 40,
#     "960*540": 41,
#     "630*360": 41,
#     "2336*1744": 42,
#     "1920*1456": 43,
#     "2592*2048": 44,
#     "3296*2472": 45,
#     "1376*768": 46,
#     "1366*768": 47,
#     "1360*768": 48,
#     "WSXGA": 49,  # 1680*1050
#     "720*720": 50,
#     "1280*1280": 51,
#     "2048*768": 52,
#     "2048*2048": 53,
#     "2560*2048": 54,
#     "3072*2048": 55,
#     "2304*1296": 56,
#     "WXGA": 57,  # 1360*768
#     "1600*600": 58,
#     "1600*900": 59,
#     "2752*2208": 60,
#     "4000*3000": 62,
#     "4096*2160": 63,
#     "3840*2160": 64,
#     "4000*2250": 65,
#     "3072*1728": 66,
#     "2592*1944": 67,
#     "2560*1440": 70,
#     "1024*1024": 71,
#     "160*128": 72,
#     "324*240": 73,
#     "324*256": 74,
#     "336*256": 75,
#     "640*512": 76,
#     "2720*2048": 77,
#     "384*256": 78,
#     "384*216": 79,
#     "320*256": 80,
#     "320*180": 81,
#     "320*192": 82,
#     "512*384": 83,
#     "325*256": 84,
#     "256*192": 85,
#     "640*360": 86,
#     0xff: "Auto"
# }


rosolution_file = {
    "DCIF": "528*384/528*320",
    "CIF": "352*288/352*240",
    "QCIF": "176*144/176*120",
    "4CIF": "704*576/704*480",
    "2CIF": "704*288/704*240",
    "QVGA": "320*240",
    "QQVGA": "160*120",
    "384*288": "384*288",
    "576*576": "576*576",
    "VGA": "640*480",
    "UXGA": "1600*1200",
    "SVGA": "800*600",
    "HD720P": "1280*720",
    "720P": "1280*720",  # wuqihui@20140409
    "XVGA": "1280*960",
    "HD900P": "1600*900",
    "1536*1536": "1536*1536",
    "1920*1920": "1920*1920",
    "1920*1080": "1920*1080",
    "2560*1920": "2560*1920",
    "1600*304": "1600*304",
    "2048*1536": "2048*1536",
    "2448*2048": "2448*2048",
    "2448*1200": "2448*1200",
    "2448*800": "2448*800",
    "XGA": "1024*768",
    "SXGA": "1280*1024",
    "WD1": "960*576/960*480",
    "1080i": "1920*1080",
    "HD1080P": "1920*1080",
    "WXGA": "1440*900",
    "HD_F": "1920*1080/1280*720",
    "HD_H": "1920*540/1280*360",
    "HD_Q": "960*540/630*360",
    "2336*1744": "2336*1744",
    "1920*1456": "1920*1456",
    "2592*2048": "2592*2048",
    "3296*2472": "3296*2472",
    "WSXGA": "1680*1050",  # wuqihui@20140409
    '1080P': "1920*1080",
    "960P": "1280*960",
    "2592*1944": "2592*1944",
    "1600*600": "1600*600",
    "1600*900": "1600*900",
    "2752*2208": "2752*2208",
    "4000*3000": "4000*3000",
    "4096*2160": "4096*2160",
    "3840*2160": "3840*2160",
    "4000*2250": "4000*2250",
    "3072*1728": "3072*1728",
    "2560*1440": "2560*1440",
    "1024*1024": "1024*1024",
    "160*128": "160*128",
    "324*240": "324*240",
    "324*256": "324*256",
    "336*256": "336*256",
    "640*512": "640*512",
    "2720*2048": "2720*2048",
    "384*256": "384*256",
    "384*216": "384*216",
    "320*256": "320*256",
    "320*180": "320*180",
    "320*192": "320*192",
    "512*384": "512*384",
    "325*256": "325*256",
    "256*192": "256*192",
    "640*360": "640*360",
}

net_disk_type = {
    0: "NAS",
    1: "IPSAN",
}

reverse_net_disk_type = {}
for key in list(net_disk_type.keys()):
    reverse_net_disk_type[net_disk_type[key]] = key

# NAS类型
nas_type = {
    0: 'Res',  # 保留
    1: 'NFS',
    2: 'SMB/CIFS',
}

reverse_nas_type = {}
for key in list(nas_type.keys()):
    reverse_nas_type[nas_type[key]] = key

DISK_TYPE = {
    0: "Local",
    1: "EStata",
    2: "NFS",
    3: "iSCSI",
    4: "RAID",
    5: "SD",
}

DISK_STATUS = {
    0: "Active",
    1: "Dormancy",
    2: "Abnormal",
    3: "Dormancy and Abnormal",
    4: "Not Format",
    5: "Not Connect(Net Disk)",
    6: "Being Formating",
}

# 硬盘状态
hd_status = {
    0: 'Normal',  # 正常
    1: 'Unformatted',  # 未格式化
    2: 'Error',  # 错误
    3: 'S.M.A.R.T',  # S.M.A.R.T状态
    4: 'Mismatching',  # 不匹配
    5: 'Dormancy',  # 休眠
    6: 'Unconnect(Net Disk)',  # 未连接(网络硬盘)
    7: 'VD Normal and support expansion',  # 虚拟磁盘正常且支持扩容
    10: 'Repairing',  # 正在修复
    11: 'Formating',  # 正在格式化
    12: 'Waiting for format',  # 正在等待格式化
    13: 'Uninstalled',  # 已卸载
    14: 'HD_Non-existent',  # 本地硬盘不存在
    15: 'Deleting',  # 正在删除
}

# 硬盘工作状态
hd_workstatus = {
    0: 'active',  # 活动
    1: 'Dormancy',  # 休眠
    2: 'Exception',  # 异常
    3: 'Dormancy_error',  # 休眠硬盘出错
    4: 'Unformatted',  # 未格式化
    5: 'Unconnect',  # 未连接(网络硬盘)
    6: 'Formating',  # 正在格式化
}

# 硬盘属性
hd_attr = {
    0: 'Default',  # 默认
    1: 'Redundancy',  # 冗余
    2: 'ReadOnly',  # 只读
}
reverse_hd_attr = {}

for key in list(hd_attr.keys()):
    reverse_hd_attr[hd_attr[key]] = key

# 硬盘类型
hd_type = {
    0: 'Local',  # 本地硬盘
    1: 'ESATA',  # ESATA硬盘
    2: 'NFS',  # NFS硬盘
    3: 'iSCSI',  # iSCSI硬盘
    4: 'RAID',  # RAID虚拟磁盘
    5: 'SD',  # SD卡
}
reverse_hd_type = {}

for key in list(hd_type.keys()):
    reverse_hd_type[hd_type[key]] = key

# 硬盘是否循环利用
hd_recyling = {
    0: 'No',  # 不循环
    1: 'Yes'  # 循环利用
}
reverse_hd_recyling = {}

for key in list(hd_recyling.keys()):
    reverse_hd_recyling[hd_recyling[key]] = key

# 硬盘格式化进度状态
format_static = {
    0: 'Formating',  # 正在格式化
    1: 'All Formatted',  # 硬盘全部完成格式化
    2: 'Format Error',  # 格式化当前硬盘出错，不能继续格式化此硬盘，本地和网络都会出现此错误
    3: 'Format Except'  # 由于网络异常造成网络硬盘丢失而不能开始格式化当前硬盘
}
# 物理硬盘类型,DEMO
phy_disk_type = {
    0: 'Normal',  # 普通
    1: 'Global Spare',  # 全局热备
    2: 'Array Spare',  # 阵列热备
    3: 'Array Disk'  # 阵列盘
}
# 物理硬盘状态,按Demo
phy_disk_static = {
    0: 'Normal',  # 正常
    1: 'reduce rank',  # 降级
    2: 'deleted',  # 已删除
    3: 'disk lost',  # 磁盘丢失
    4: 'offline',  # 下线
    5: 'subnormal',  # 次正常
    6: 'foreign',  # 外来
    7: 'exception',  # 异常
    8: 'SMART abnormal',  # SMART状态异常
    9: 'sleep',  # 休眠
    0XFF: 'Non Existent'  # 不存在
}
# RAID类型
raid_type = {
    1: 'RAID0',
    2: 'RAID1',
    3: 'RAID10',
    4: 'RAID1E',
    5: 'RAID5',
    6: 'RAID6',
    7: 'RAID50',
    8: 'JBOD',
    9: 'RAID60'
}
reverse_raid_type = {}
for key in list(raid_type.keys()):
    reverse_raid_type[raid_type[key]] = key

# 阵列状态,DEMO
array_static = {
    0: 'Online',  # 在线
    1: 'Lost Disk',  # 磁盘丢失
    2: 'Offline',  # 离线
    3: 'Reduce Rank',  # 降级
    4: 'Exception',  # 异常
    5: 'Sub Normal',  # 次正常
    6: 'External Disk',  # 外来盘
    0XFF: 'UnExist'  # 不存在
}
# BGAState
bga_state = {
    0: 'BGA_STATE_NONE',  # 无后台任务
    1: 'BGA_STATE_RUNNING',  # 后台任务正在运行
    2: 'BGA_STATE_ABORTED',  # 后台任务取消
    3: 'BGA_STATE_PAUSED'  # 后台任务暂停
}
# BGAType
bga_type = {
    0x00: 'NULL',
    0x01: 'BGA_REBUILD',  # 重建
    0x02: 'BGA_CONSISTENCY_FIX',  # 一致性检查并修复
    0x04: 'BGA_CONSISTENCY_CHECK',  # 一致性检查
    0x08: 'BGA_INIT_QUICK',  # 初始化(快)
    0x10: 'BGA_INIT_BACK',  # 初始化(完全)
    0x20: 'BGA_MIGRATION',  # 迁移
    0x40: 'BGA_INIT_FORE',  # 初始化
    0x80: 'BGA_COPYBACK'  # 回迁
}
# 阵列初始化方式
InitMode = {
    'QuickInit': 0,  # 快速初始化
    'AllInitFront': 1,  # 完全初始化(前台)
    'AllInitBack': 2,  # 完全初始化(后台)
    'NotInit': 3  # 不初始化
}

# Repair:
repair = {
    0: 'NoNeed',  # 不需要修复
    1: 'Need'  # 需要修复
}

# LUN卷使用方式0- iSCSI，1- FC，2- DVR，3- NAS，4- CVR，5- CVR_WILLBACKUP，6- FREE
LunUsage = {
    0: 'iSCSI',
    1: 'FC',
    2: 'DVR',
    3: 'NAS',
    4: 'CVR',
    5: 'CVR_WILLBACKUP',
    6: 'FREE'
}

# 网络接口模式
NetInterface = {
    1: "10MBase-T",
    2: "10MBase-T full duplex",
    3: "100MBase-TX",
    4: "100M full duplex",
    5: "10M/100M/1000M self-adaptable",
    6: "1000M full duplex",
}

reverse_NetInterface = {}

for key in list(NetInterface.keys()):
    reverse_NetInterface[NetInterface[key]] = key

# 通道名称是否显示
ShowChanName = {
    0: "don't display",
    1: "display",
}

reverse_ShowChanName = {}

for key in list(ShowChanName.keys()):
    reverse_ShowChanName[ShowChanName[key]] = key

# OSD是否显示
ShowOsd = {
    0: "don't display",
    1: "display",
}

reverse_ShowOsd = {}

for key in list(ShowOsd.keys()):
    reverse_ShowOsd[ShowOsd[key]] = key

# OSD类型
OSDType = {
    0: "Y-M-D",
    1: "M-D-Y",
    2: "YMD",
    3: "MDY",
    4: "D-M-Y",
    5: "DMY",
    6: "M/D/Y",
    7: "Y/M/D",
    8: "D/M/Y",
}

reverse_OSDType = {}

for key in list(OSDType.keys()):
    reverse_OSDType[OSDType[key]] = key

# OSD属性
OSDAttrib = {
    1: "Transparent Flash",
    2: "Transparent NoFlash",
    3: "NoTransparent Flash",
    4: "NoTransparent NoFlash",
}

reverse_OSDAttrib = {}

for key in list(OSDAttrib.keys()):
    reverse_OSDAttrib[OSDAttrib[key]] = key

# 星期是否显示
DispWeek = {
    0: "don't display",
    1: "display",
}

reverse_DispWeek = {}

for key in list(DispWeek.keys()):
    reverse_DispWeek[DispWeek[key]] = key

# 小时制
HourOsdType = {
    0: "24",
    1: "12",
}

reverse_HourOsdType = {}

for key in list(HourOsdType.keys()):
    reverse_HourOsdType[HourOsdType[key]] = key

# 字体大小
FontSize = {
    0: "small",
    1: "medium",
    2: "64*64",
    3: "large",
    0xff: "adaptive"
}

reverse_FontSize = {}

for key in list(FontSize.keys()):
    reverse_FontSize[FontSize[key]] = key

# 视频制式
VideoFormat = {
    0: 'None',
    1: "NTSC",
    2: "PAL",
}

reverse_VideoFormat = {}

for key in list(VideoFormat.keys()):
    reverse_VideoFormat[VideoFormat[key]] = key

# 是否处理
EnableHandle = {
    0: "False",
    1: "True",
}

reverse_EnableHandle = {}

for key in list(EnableHandle.keys()):
    reverse_EnableHandle[EnableHandle[key]] = key

# 移动侦测灵敏度
MotionSensitive = {
    0: "0",
    1: "1",
    2: "2",
    3: "3",
    4: "4",
    5: "5",
    0xff: "off",
}

reverse_MotionSensitive = {}

for key in list(MotionSensitive.keys()):
    reverse_MotionSensitive[MotionSensitive[key]] = key

# 是否启动遮挡报警
EnableHideAlarm = {
    0: "off",
    1: "low",
    2: "medium",
    3: "high",
}

reverse_EnableHideAlarm = {}

for key in list(EnableHideAlarm.keys()):
    reverse_EnableHideAlarm[EnableHideAlarm[key]] = key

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

# 邮件发送间隔时间,单位：秒
Mail_Interval = {
    0: '2s',
    1: '3s',
    2: '4s',
    3: '5s'
}
reverse_Mail_Interval = {}

for key in list(Mail_Interval.keys()):
    reverse_Mail_Interval[Mail_Interval[key]] = key

# #SmtpServerVerify是否需要认证
# SmtpServer_Verify= {
#            0:'No',
#            1:'Yes'}
# reverse_SmtpServer_Verify = {}
#
# for key in SmtpServer_Verify.keys():
#    reverse_SmtpServer_Verify[SmtpServer_Verify[key]] = key

# attachment是否带附件
attachment = {
    0: 'No',
    1: 'Yes'
}
reverse_attachment = {}

for key in list(attachment.keys()):
    reverse_attachment[attachment[key]] = key

# enable_ssl是否启用SSL
enable_ssl = {
    0: 'No',
    1: 'Yes'
}
reverse_enable_ssl = {}

for key in list(enable_ssl.keys()):
    reverse_enable_ssl[enable_ssl[key]] = key

# NatType ：UPNP端口映射类型：0- 手动，1- 自动
Nat_Type = {
    0: 'Manual',
    1: 'Automatic'
}
reverse_Nat_Type = {}

for key in list(Nat_Type.keys()):
    reverse_Nat_Type[Nat_Type[key]] = key

# 目录结构
dir_level = {
    0: 'Root',  # 不使用目录结构，直接保存在根目录
    1: 'Top',  # 使用1级目录
    2: 'Sub'  # 使用2级目录
}
reverse_dir_level = {}

for key in list(dir_level.keys()):
    reverse_dir_level[dir_level[key]] = key

# 一级目录
top_dir_mode = {
    1: 'Device Name',  # 使用设备名
    2: 'Device Num',  # 使用设备号
    3: 'Device IP',  # 使用设备ip地址
    4: 'Monitor Point',  # 使用监测点
    5: 'Time',  # 使用时间(年月)
    6: 'Custom',  # 自定义
    7: 'Aginst Type',  # 违规类型
    8: 'Direction',  # 方向
    9: 'Position',  # 地点
    0xa: 'Unit Num',  # 栋号单元号
    0xb: 'Issue Num',  # 期号
}
reverse_top_dir_mode = {}

for key in list(top_dir_mode.keys()):
    reverse_top_dir_mode[top_dir_mode[key]] = key

# 二级目录
sub_dir_mode = {
    1: 'Chanel Name',  # 使用通道名
    2: 'Chanel Num',  # 使用通道号
    3: 'Time',  # 使用时间(年月日)
    4: 'Lane No',  # 使用车道号
    5: 'Custom',  # 自定义
    6: 'Aginst Type',  # 违规类型
    7: 'Direction',  # 方向
    8: 'Position',  # 地点
    9: 'Stall Num',  # 车位编号
    0xa: 'Unit Num',  # 栋号单元号
    0xb: 'Outdoor Num',  # 门口机编号
    0xc: 'Device Num',  # 设备编号
}
reverse_sub_dir_mode = {}

for key in list(sub_dir_mode.keys()):
    reverse_sub_dir_mode[sub_dir_mode[key]] = key

# ftp图片命名规则
FTP_pic_type = {
    1: 'Park',  # 停车场抓拍图片命名规则
    2: 'VideoIntercom',  # 可视对讲抓拍命名规则
}

reverse_FTP_pic_type = {}

for key in list(FTP_pic_type.keys()):
    reverse_FTP_pic_type[FTP_pic_type[key]] = key

# 安全级别
snmp_seclevel = {
    1: 'NoAuth NoPriv',  # 无校验
    2: 'Auth NoPriv',  # 无授权校验
    3: 'Auth Priv'  # 授权校验
}
reverse_snmp_seclevel = {}

for key in list(snmp_seclevel.keys()):
    reverse_snmp_seclevel[snmp_seclevel[key]] = key

# 认证类型
snmp_authtype = {
    0: 'MD5',
    1: 'SHA',
    2: 'None'
}
reverse_snmp_authtype = {}

for key in list(snmp_authtype.keys()):
    reverse_snmp_authtype[snmp_authtype[key]] = key

# 加密类型
snmp_privtype = {
    0: 'DES',
    1: 'AES',
    2: 'None'
}
reverse_snmp_privtype = {}

for key in list(snmp_privtype.keys()):
    reverse_snmp_privtype[snmp_privtype[key]] = key

# 视频输入制式（P制）
CaptureModeP = {
    0: "Off",
    1: "VGA@25",
    2: "VGA@30",
    3: "4CIF@25",
    4: "4CIF@30",
    5: "720P@25",
    6: "720P@30",
    7: "720P@50",
    8: "720P@60",
    9: "960P@15",
    10: "960P@25",
    11: "960P@30",
    12: "SXGA@25",
    13: "SXGA@30",
    14: "1600*900@15",
    15: "UXGA@15",
    16: "1080P@15",
    17: "1080P@25",
    18: "1080P@30",
    19: "1080P@50",
    20: "1080P@60",
    21: "2048*1536@15",
    22: "2048*1536@20",
    23: "2048*1536@24",
    24: "2048*1536@25",
    25: "2048*1536@30",
    26: "2560*2048@25",
    27: "2560*2048@30",
    28: "2560*1920@7.5",
    29: "3072*2048@25",
    30: "3072*2048@30",
    31: "2048*1536@12.5",
    32: "2560*1920@6.25",
    33: "UXGA@25",
    34: "UXGA@30",
    35: "UXGA@12.5",
    36: "1600*900@12.5",
    37: "960P@12.5",
    38: "SVGA@25",
    39: "SVGA@30",
    40: "4000*3000@12.5",
    41: "4000*3000@15",
    42: "4096*2160@20",
    43: "3840*2160@20",
    44: "960*576@25",
    45: "960*480@30",
    46: "752*582@25",
    47: "768*494@30",
    48: "2560*1440@25",
    49: "2560*1440@30",
    50: "720P@100",
    51: "720P@120",
    52: "2048*1536@50",
    53: "2048*1536@60",
    54: "3840*2160@25",
    55: "3840*2160@30",
    56: "4096*2160@25",
    57: "4096*2160@30",
    58: "1280*1024@50",
    59: "1280*1024@60",
    60: "3072*2048@50",
    61: "3072*2048@60",
    62: "3072*1728@25",
    63: "3072*1728@30",
    64: "3072*1728@50",
    65: "3072*1728@60",
    66: "336*256@50",
    67: "336*256@60",
    68: "384*288@50",
    69: "384*288@60",
    70: "640*512@50",
    71: "640*512@60",
    72: "2592*1944@25",
    73: "2592*1944@30",
    78: "2688*1520@20",
    74: "2688*1536@25",
    75: "2688*1536@30",
    76: "2592*1944@20",
    77: "2592*1944@15",
    78: "2688*1520@20",
    79: "2688*1520@15",
    80: "2688*1520@25",
    81: "2688*1520@30",
    82: "2720*2048@25",
    83: "2720*2048@30",
    84: "336*256@25",
    85: "384*288@25",
    86: "640*512@25",
    87: "960P@50",
    88: "960P@60",
    89: "1280*960@100",
    90: "1280*960@120",
    91: "4000*3000@20",
    92: "1920*1200@25",
    93: "1920*1200@30",
    94: "2560*1920@25",
    95: "2560*1920@20",
    96: "2560*1920@30",
    97: "1280*1920@25",
    98: "1280*1920@30",
    99: "4000*3000@24",
    100: "4000*3000@25",
    101: "4000*3000@10",
    102: "384*288@30",
    103: "2560*1920@15",
    104: "2400*3840@25",
    105: "1200*1920@25",
    106: "4096*1800@30",
    107: "3840*1680@30",
    108: "2560*1120@30",
    109: "704*320@30",
    110: "1280*560@30",
    111: "4096*1800@25",
    112: "3840*1680@25",
    113: "2560*1120@25",
    114: "704*320@25",
    115: "1280*560@25",
    116: "2400*3840@24",
    117: "3840*2400@24",
    118: "3840*2400@25",
    119: "2560*1920@12.5",
    120: "2560*2048@12",
    121: "2560*2048@15",
    122: "2560*1536@25",
    123: "2560*1536@30",
    124: "2256*2048@25",
    125: "2256*2048@30",
    126: "2592*2592@12.5",
    127: "2592*2592@15",
    128: "640*512@30",
    129: "2048*1520@30",
    130: "2048*1520@25",
    131: "3840*2160@24",
    132: "2592*1520@25",
    133: "2592*1520@30",
    134: "2592*1536@25",
    135: "2592*1536@30",
    136: "640*960@25",
    137: "640*960@24",
    139: "3840*1080@25",
    140: "3840*1080@30",
    147: "2560*1440@20",
}

reverse_CaptureModeP = {}
for key in CaptureModeP:
    reverse_CaptureModeP[CaptureModeP[key]] = key

# 视频输入制式（N制）
CaptureModeN = {
    0: "Off",
    2: "VGA@30",
    4: "4CIF@30",
    6: "720P@30",
    8: "720P@60",
    9: "960P@15",
    11: "960P@30",
    13: "SXGA@30",
    14: "1600*900@15",
    15: "UXGA@15",
    16: "1080P@15",
    18: "1080P@30",
    20: "1080P@60",
    21: "2048*1536@15",
    22: "2048*1536@20",
    23: "2048*1536@24",
    25: "2048*1536@30",
    27: "2560*2048@30",
    28: "2560*1920@7.5",
    30: "3072*2048@30",
    34: "UXGA@30",
    39: "SVGA@30",
    41: "4000*3000@15",
    43: "3840*2160@20",
    45: "960*480@30",
    47: "768*494@30",
    48: "2560*1440@25",
    49: "2560*1440@30",
    52: "2048*1536@50",
    53: "2048*1536@60",
    54: "3840*2160@25",
    55: "3840*2160@30",
    56: "4096*2160@25",
    57: "4096*2160@30",
    62: "3072*1728@25",
    63: "3072*1728@30",
    73: "2592*1944@30",
    74: "2592*1944@25",
    78: "2688*1520@20",
    82: "2720*2048@25",
    83: "2720*2048@30",
    88: "960P@60",
    90: "1280*960@120",
    91: "4000*3000@20",
    93: "1920*1200@30",
    94: "2560*1920@25",
    95: "2560*1920@20",
    96: "2560*1920@30",
    98: "1280*1920@30",
    102: "384*288@30",
    103: "2560*1920@15",
    104: "2400*3840@25",
    105: "1200*1920@25",
    106: "4096*1800@30",
    107: "3840*1680@30",
    108: "2560*1120@30",
    109: "704*320@30",
    110: "1280*560@30",
    111: "4096*1800@25",
    112: "3840*1680@25",
    113: "2560*1120@25",
    114: "704*320@25",
    115: "1280*560@25",
    116: "2400*3840@24",
    117: "3840*2400@24",
    118: "3840*2400@25",
    119: "2560*1920@12.5",
    120: "2560*2048@12",
    121: "2560*2048@15",
    122: "2560*1536@25",
    123: "2560*1536@30",
    124: "2256*2048@25",
    125: "2256*2048@30",
    126: "2592*2592@12.5",
    127: "2592*2592@15",
    128: "640*512@30",
    129: "2048*1520@30",
    130: "2048*1520@25",
    131: "3840*2160@24",
    132: "2592*1520@25",
    133: "2592*1520@30",
    134: "2592*1536@25",
    135: "2592*1536@30",
    136: "640*960@25",
    137: "640*960@24",
    139: "3840*1080@25",
    140: "3840*1080@30",
    147: "2560*1440@20",
    154: "2560*1920@24",

}

reverse_CaptureModeN = {}
for key in CaptureModeN:
    reverse_CaptureModeN[CaptureModeN[key]] = key

# 快门
Shutter = {
    0: 'CLOSED',
    1: 'AUTOx1',
    2: 'AUTOx2',
    3: 'AUTOx4',
    4: 'AUTOx8',
    5: 'AUTOx16',
    6: 'AUTOx32',
    7: 'AUTOx64',
    8: 'AUTOx128',
    9: '1/1',
    10: '1/2',
    11: '1/3',
    12: '1/4',
    13: '1/6',
    14: '1/8',
    15: '1/12',
    16: '1/15',
    17: '1/25',
    18: '1/30',
    19: '1/50',
    20: '1/60',
    21: '1/75',
    22: '1/90',
    23: '1/100',
    24: '1/120',
    25: '1/125',
    26: '1/150',
    27: '1/180',
    28: '1/200',
    29: '1/215',
    30: '1/250',
    31: '1/300',
    32: '1/350',
    33: '1/425',
    34: '1/500',
    35: '1/600',
    36: '1/725',
    37: '1/1000',
    38: '1/1250',
    39: '1/1500',
    40: '1/1750',
    41: '1/2000',
    42: '1/2500',
    43: '1/3000',
    44: '1/3500',
    45: '1/4000',
    46: '1/6000',
    47: '1/10000',
    48: '1/30000',
    49: '1/100000',
}

# 曝光时间
ExposureTime = {
    '0': 320000,
    '1': 200000,
    '2': 160000,
    '3': 80000,
    '4': 40000,
    '5': 20000,
    '6': 10000,
    '7': 4000,
    '8': 2000,
    '9': 1333,
    '10': 1000,
    '11': 500,
    '12': 250,
    '13': 100,
    '14': 10,
    '17': 6666,
    '18': 5000,
    '20': 1000000}

# 抓图分辨率
JpegResolution = {
    0: "CIF",  # (352*288/352*240)
    1: "QCIF",  # (176*144/176*120)
    2: "4CIF",  # (704*576/704*480)
    3: "UXGA",  # (1600*1200)
    4: "SVGA",  # (800*600)
    5: "HD720P",  # (1280*720)
    6: "VGA",  # (640*480)
    7: "XVGA",  # (1280*960)
    8: "HD900P",  # (1600*900)
    9: "HD1080P",  # (1920*1080)
    10: "2560*1920",
    11: "1600*304",
    12: "2048*1536",
    13: "2448*2048",
    14: "2448*1200",
    15: "2448*800",
    16: "XGA",  # 1024*768
    17: "SXGA",  # 1280*1024
    18: "WD1",  # 960*576/960*480
    19: "1080I",  # 1920*1080
    20: "576*576",
    21: "1536*1536",
    22: "1920*1920",
    0xff: "AUTO",
    70: "2560*1440",
    30: "3072*2048",
    67: "2592*1944",
    129: "2592*2592",
    66: "3072*1728",
    53: "2048*2048",
    71: "1024*1024",
    64: "3840*2160",
}

reverse_JpegResolution = {}

for key in list(JpegResolution.keys()):
    reverse_JpegResolution[JpegResolution[key]] = key
reverse_JpegResolution["1920*1080"] = 9

# 抓图时间间隔
JpegInterval = {
    1: "1s",
    2: "2s",
    3: "3s",
    4: "4s",
    5: "5s",
    6: "10m",
    7: "30m",
    8: "1h",
    9: "12h",
    10: "24h",
}

reverse_JpegInterval = {}
for key in list(JpegInterval.keys()):
    reverse_JpegInterval[JpegInterval[key]] = key

# 抓图质量
JpegQuality = {
    0: "High",
    1: "Middle",
    2: "Low",
}

reverse_JpegQuality = {}

for key in list(JpegQuality.keys()):
    reverse_JpegQuality[JpegQuality[key]] = key

# FTP目录结构
DirLevel = {
    0: "save to root directory",
    1: "use directory of level 1",
    2: "use directory of level 2",
}

reverse_DirLevel = {}

for key in list(DirLevel.keys()):
    reverse_DirLevel[DirLevel[key]] = key

# FTP一级目录
TopDirMode = {
    1: "use device name",
    2: "use device number",
    3: "use IP of device",
    4: "use monitoring point",
    5: "use date",
}

reverse_TopDirMode = {}

for key in list(TopDirMode.keys()):
    reverse_TopDirMode[TopDirMode[key]] = key

# FTP二级目录
TopSubMode = {
    1: "use channel name",
    2: "use channel number",
    3: "use date",
    4: "use lane number",
}

reverse_TopSubMode = {}

for key in list(TopSubMode.keys()):
    reverse_TopSubMode[TopSubMode[key]] = key

# 球机曝光模式
exposure_mode = {
    0: 'Manual',  # 手动模式
    1: 'Auto',  # 自动曝光
    2: 'Aperture Priority',  # 光圈优先
    3: 'Shutter Priority',  # 快门优先
    4: 'Gain Priority',  # 增益优先
}
reverse_exposure_mode = reverse(exposure_mode)

# 球机快门等级
shutter_set = {
    0: 'off',  # 关
    1: 'auto*1',
    2: 'auto*2',
    3: 'auto*4',
    4: 'auto*8',
    5: 'auto*16',
    6: 'auto*32',
    7: 'auto*64',
    8: 'auto*128',
    9: '1/1',
    10: '1/2',
    11: '1/3',
    12: '1/4',
    13: '1/6',
    14: '1/8',
    15: '1/12',
    16: '1/15',
    17: '1/25',
    18: '1/30',
    19: '1/50',
    20: '1/60',
    21: '1/75',
    22: '1/90',
    23: '1/100',
    24: '1/120',
    25: '1/125',
    26: '1/150',
    27: '1/180',
    28: '1/200',
    29: '1/215',
    30: '1/250',
    31: '1/300',
    32: '1/350',
    33: '1/425',
    34: '1/500',
    35: '1/600',
    36: '1/725',
    37: '1/1000',
    38: '1/1250',
    39: '1/1500',
    40: '1/1750',
    41: '1/2000',
    42: '1/2500',
    43: '1/3000',
    44: '1/3500',
    45: '1/4000',
    46: '1/6000',
    47: '1/10000',
    48: '1/30000',
    49: '1/100000',
    50: '1/175',
    51: '1/195',
    52: '1/225',
    53: '1/230',
}
reverse_shutter_set = reverse(shutter_set)

# 球机红外校正
camera_ir_correct = {
    0: 'off',
    1: 'on',
    2: 'auto',
}
reverse_camera_ir_correct = reverse(camera_ir_correct)

# 球机高灵敏度设置
high_sensitivity = {
    0: 'off',
    1: 'on',
}
reverse_high_sensitivity = reverse(high_sensitivity)

# 球机初始化镜头
initialize_lens = {
    0: 'off',
    1: 'on',
}
reverse_initialize_lens = reverse(initialize_lens)

# 区域检测类型
detect_type = {
    0: 'fix',  # 检测ROI固定区域
    1: 'track'  # 检测ROI动态跟踪区域
}
reverse_detect_type = reverse(detect_type)

RecordStreamType = {
    0: 'Main',
    1: 'Sub',
    2: 'Main&Sub',
    3: 'Third'
}
reverse_RecordStreamType = reverse(RecordStreamType)

stream_type = {
    0: 'Main',
    1: 'Sub',
    2: 'Event',
    3: 'Third'}
reverse_stream_type = reverse(stream_type)

# 动态跟踪类型
track_type = {
    0: 'Null',  # 保留
    1: 'Face',  # 人脸侦测(IPC)
    2: 'Object',  # 移动物体跟踪
    3: 'Vehicle'  # 车牌跟踪
}
reverse_track_type = reverse(track_type)

# 白平衡参数
white_balance_mode = {
    0: 'MWB',  # 手动白平衡
    1: 'AWB1',  # 自动白平衡1
    2: 'AWB2',  # 自动白平衡2
    3: 'Locked WB',  # 锁定白平衡
    4: 'Outdoor',  # 室外
    5: 'Indoor',  # 室内
    6: 'Fluorescent Lamp',  # 日光灯
    7: 'Sodium Lamp',  # 钠灯
    8: 'Auto-Track',  # 自动跟踪
    9: 'One Push',  # 一次白平衡
    10: 'Auto-Outdoor',  # 室外自动
    11: 'Auto-Sodiumlight',  # 钠灯自动
    12: 'Mercury Lamp',  # 水银灯
    13: 'Auto',  # 自动白平衡
    14: 'IncandescentLamp',  # 白炽灯
    15: 'Warm Light Lamp',  # 暖光灯
    16: 'Natural Light',  # 自然光
}
reverse_white_balance_mode = reverse(white_balance_mode)

bool_value = {
    'True': True,
    'False': False
}

# 夏时制的周
DSTWeekNo = {
    0: "1",
    1: "2",
    2: "3",
    3: "4",
    4: "Last",
}

reverse_DSTWeekNo = {}

for key in list(DSTWeekNo.keys()):
    reverse_DSTWeekNo[DSTWeekNo[key]] = key

# 夏时制的星期
DSTWeekDate = {
    0: "Sunday",
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
}

reverse_DSTWeekDate = {}

for key in list(DSTWeekDate.keys()):
    reverse_DSTWeekDate[DSTWeekDate[key]] = key

# 低照度电子快门开关模式
low_light_limt = {
    0: 'off',  # 关
    1: 'on',  # 开
}
reverse_low_light_limt = reverse(low_light_limt)

# 低照度电子快门等级
low_light_limt_level = {
    0: 'off',  # 关
    1: 'slow*2',
    2: 'slow*3',
    3: 'slow*4',
    4: 'slow*6',
    5: 'slow*8',
    6: 'slow*12',
    7: 'slow*16',
    8: 'slow*24',
    9: 'slow*32',
    10: 'slow*48',
    11: 'slow*64',
    12: 'slow*96',
    13: 'slow*128',
    14: 'slow*256',
    15: 'slow*512',
    16: 'slow*1.25',
    17: 'slow*1.5',
}
reverse_low_light_limt_level = reverse(low_light_limt_level)

# 预览数目
PreviewNumber = {
    0: '1',
    1: '4',
    2: '9',
    3: '16',
    4: '6',
    5: '8',
    6: '25',
    7: '32',
    8: '36',
    9: '64',
    0xff: 'max',
}
reverse_PreviewNumber = reverse(PreviewNumber)

# 预览切换时间
SwitchTime = {
    0: 'not switch',
    1: '5s',
    2: '10s',
    3: '20s',
    4: '30s',
    5: '60s',
    6: '120s',
    7: '300s',
}
reverse_SwitchTime = reverse(SwitchTime)

# 报警弹出画面的输出通道
AlarmOutChan = {
    0: 'main output',
    1: 'aux output 1',
    2: 'aux output 2',
    3: 'aux output 3',
    4: 'aux output 4',
}
reverse_AlarmOutChan = reverse(AlarmOutChan)

# 抓图类型
CaptureType = {
    0: "schedule",
    1: "motion detection",
    2: "alarm",
    3: "motion|alarm",
    4: "motion & alarm",
    5: "command trigger",
    6: "VCA alarm",
    7: "intelligent alarm",
    8: "all"
}
reverse_CaptureType = reverse(CaptureType)

# 图像参数模式
EffectMode = {
    0: "Standard",
    1: "Indoor",
    2: "Dim light",
    3: "Outdoor",
    0xff: "Customize",
}
reverse_EffectMode = reverse(EffectMode)

# add by shaoan
# 28181码流类型
stream_type_28181 = {
    0: "Main",
    1: "Sub",
    2: "Third"
}
reverse_stream_type_28181 = reverse(stream_type_28181)

# add by shaoan
# BONDING网卡工作模式
bond_mode = {
    0: "Fault-tolerance",
    1: "Balance",
}
reverse_bond_mode = reverse(bond_mode)

# add by shaoan
# BONDING网卡状态
bond_status = {
    0: "Abnormal",
    1: "Normal",
}
reverse_bond_status = reverse(bond_status)

# add by shaoan
# 网卡类型
net_card_type = {
    0: 'Normal-card',
    1: 'Inner-card',
    2: 'Outer-card'
}
reverse_net_card_type = reverse(net_card_type)

# add by shaoan
# 多网卡工作模式
multi_card_mode = {
    0: 'Normal',
    1: 'Isolation'
}
reverse_multi_card_mode = reverse(multi_card_mode)

# 取流方式
GetStreamType = {
    0: "device directly",
    1: "stream server",
    2: "by IPServer",
    3: "by IPServer and stream server",
    4: "stream server by URL",
    5: "easy DDNS",
}

reverse_GetStreamType = {}

for key in list(GetStreamType.keys()):
    reverse_GetStreamType[GetStreamType[key]] = key

SpeedUnit = {
    0: 'km/h',
    1: 'mile/h'}
reverse_SpeedUnit = reverse(SpeedUnit)

NetEnvironment = {
    0: 'wireless',
    1: '3G',
    2: 'wLan',
    3: 'lan'
}
reverse_NetEnvironment = reverse(NetEnvironment)
CurPlatForm = {
    0: 'WVS',
    1: 'EHome',
    2: 'PushMode'
}
reverse_CurPlatForm = reverse(CurPlatForm)
PowerCtrlType = {
    1: 'Delay',  # 延时开关机
    2: 'Timing',  # 定时
}
reverse_PowerCtrlType = reverse(PowerCtrlType)
TriggerType = {
    0: 'High',  # 高电平
    1: 'Low'  # 低电平
}
reverse_TriggerType = reverse(TriggerType)

GpsInterface = {
    0: 'RS232',
    1: 'RS485',
    2: 'FrontPanel',
    3: 'LCD'}
reverse_GpsInterface = reverse(GpsInterface)

Module = {
    0: 'InSet',
    1: 'OutSet'}
reverse_Module = reverse(Module)

# 是否处理
EnableHandle = {
    0: "False",
    1: "True",
}

reverse_EnableHandle = reverse(EnableHandle)
# 时区
AdjustTime = {
    - 12 * 3600: 'GMT-12:00',
    - 11 * 3600: 'GMT-11:00',
    - 10 * 3600: 'GMT-10:00',
    - 9 * 3600: 'GMT-09:00',
    - 8 * 3600: 'GMT-08:00',
    - 7 * 3600: 'GMT-07:00',
    - 6 * 3600: 'GMT-06:00',
    - 5 * 3600: 'GMT-05:00',
    - 4 * 3600: 'GMT-04:00',
    - 3 * 3600: 'GMT-03:00',
    - 2 * 3600: 'GMT-02:00',
    - 1 * 3600: 'GMT-01:00',
    1 * 3600: 'GMT+01:00',
    2 * 3600: 'GMT+02:00',
    3 * 3600: 'GMT+03:00',
    4 * 3600: 'GMT+04:00',
    5 * 3600: 'GMT+05:00',
    6 * 3600: 'GMT+06:00',
    7 * 3600: 'GMT+07:00',
    8 * 3600: 'GMT+08:00',
    9 * 3600: 'GMT+09:00',
    10 * 3600: 'GMT+10:00',
    11 * 3600: 'GMT+11:00',
    12 * 3600: 'GMT+12:00',
    13 * 3600: 'GMT+13:00',
}
reverse_AdjustTime = reverse(AdjustTime)

# 拨号方式
DialMethod = {
    0: 'Auto',
    1: 'Manual'
}
reverse_DialMethod = reverse(DialMethod)
# 切换方式
SwitchMethod = {
    0: 'Auto',
    1: '3GFirst',
    2: 'ManualTo2G',
    3: 'ManualTo3G'}
reverse_SwitchMethod = reverse(SwitchMethod)
# IPCP 校验协议
VerifyProtocal = {
    0: 'Auto',
    1: 'CHAP',
    2: 'PAP'
}
reverse_VerifyProtocal = reverse(VerifyProtocal)
# 码率上限
BitUL = {
    0: '8K',
    1: '16K',
    2: '32K',
    3: '64K',
    4: '128K',
    5: '256K',
    6: '384K',
    7: '512K',
    8: '1152K',
    9: '1536K',
    10: '2048K'
}
reverse_BitUL = reverse(BitUL)
# TrafficClass: (Session)会话类, (Stream)流类, (Mutual)交互类, (Background)背景类,
# (Subscribed)默认
TrafficClass = {
    0: 'Session',
    1: 'Stream',
    2: 'Mutual',
    3: 'Background',
    4: 'Subscribed'
}
reverse_TrafficClass = reverse(TrafficClass)
# add by shaoan
# Sensor报警类型
sensor_alarm_type = {
    1: "Up4",
    2: "Up3",
    3: "Up2",
    4: "Up1",
    5: "Down1",
    6: "Down2",
    7: "Down3",
    8: "Down4",
    255: "Failure Alarm"
}
reverse_sensor_alarm_type = reverse(sensor_alarm_type)

# add by shaoan
# 接入类型
chan_type = {
    1: "Local Analog",
    2: "Local Switch",
    3: "RS485",
    4: "Network"
}
reverse_chan_type = reverse(chan_type)

# add by shaoan
# 点号类型
point_type = {
    1: "Analog",
    2: "Switch"
}
reverse_point_type = reverse(point_type)

# add by shaoan
# 数据上传模式
data_upload_mode = {
    1: "ByChannel",
    2: "ByPoint"
}
reverse_data_upload_mode = reverse(data_upload_mode)

# 面板上的按键
PanelKey = {
    "1": 1,
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7,
    "8": 8,
    "9": 9,
    "10": 10,
    "Power": 11,
    "Menu": 12,
    "Enter": 13,
    "Esc": 14,
    "Up": 15,
    "PTZ_Up_Start": 15,
    "Down": 16,
    "PTZ_Down_Start": 16,
    "Left": 17,
    "PTZ_Left_Start": 17,
    "Right": 18,
    "PTZ_Right_Start": 18,
    "Edit": 19,
    "Iris+_Start": 19,
    "Add": 20,
    "Minus": 21,
    "Play": 22,
    "Record": 23,
    "Pan": 24,
    "Iris-_Start": 24,
    "Multi_Preview": 25,
    "Focus-_Start": 25,
    "Alphabet": 26,
    "Focus+_Start": 26,
    "F1": 27,
    "F2": 28,
    "PTZ_Up_Stop": 32,
    "PTZ_Down_Stop": 33,
    "PTZ_Left_Stop": 34,
    "PTZ_Right_Stop": 35,
    "Iris+_Stop": 36,
    "Iris-_Stop": 37,
    "Focus+_Stop": 38,
    "Focus-_Stop": 39,
    "Zoom+_Start": 40,
    "Zoom+_Stop": 41,
    "Zoom-_Start": 42,
    "Zoom-_Stop": 43,
    "11": 44,
    "12": 45,
    "13": 46,
    "14": 47,
    "15": 48,
    "16": 49,
}
reverse_data_upload_mode = reverse(data_upload_mode)

# add by shaoan
# 报警限值配置类型
alarm_limit_line_type = {
    0: 'Unsupported',
    1: 'Two Value',
    2: 'Four Value'
}
reverse_alarm_limit_line_type = reverse(alarm_limit_line_type)
reverse_data_upload_mode = reverse(data_upload_mode)

# add by huangzhangliang
# 报告类型
report_type = {
    1: "defence_alarm",
    2: "video_alarm",
    3: "virtual_defence_alarm",
    4: "hostage_alarm",
    5: "knock_down_alarm",
    6: "operate_alarm",
    7: "other_abnormal_alarm",
}

reverse_report_type = reverse(report_type)

# 用户类型
user_type = {
    0: "net_user",
    1: "keyboard_user",
}

reverse_user_type = reverse(user_type)

# 是否支持自动重启
auto_reboot = {
    0: "not_support",
    1: "support",
}

reverse_auto_reboot = reverse(user_type)

# 解码器、大屏分辨率
SupportResolution = {
    52505660: 'SVGA_60HZ',
    52505675: 'SVGA_75HZ',
    67207228: 'XGA_60HZ',
    67207243: 'XGA_75HZ',
    84017212: 'SXGA_60HZ',
    84009020: 'SXGA2_60HZ',
    83978300: '720P_60HZ',
    83978290: '720P_50HZ',
    394402876: '1080I_60HZ',
    394402866: '1080I_50HZ',
    125967420: '1080P_60HZ',
    125967410: '1080P_50HZ',
    125967390: '1080P_30HZ',
    125967385: '1080P_25HZ',
    125967384: '1080P_24HZ',
    105011260: 'UXGA_60HZ',
    105011230: 'UXGA_30HZ',
    110234940: 'WSXGA_60HZ',
    125982780: 'WUXGA_60HZ',
    125982750: 'WUXGA_30HZ',
    89227324: 'WXGA_60HZ',
    91884860: 'SXGA_PLUS_60HZ',
}

reverse_SupportResolution = reverse(SupportResolution)

# 视频输出接口类型
VideoOutType = {
    0: 'CVBS',
    1: 'HDMI',
    2: 'VGA',
    3: 'AuxOut1',
    4: 'AuxOut2',
    5: 'AuxOut3',
    6: 'AuxOut4',
    7: 'AuxHDMI',
    8: 'ExpandHDMI1',
    9: 'ExpandHDMI2',
    10: 'ExpandHDMI3',
    11: 'ExpandHDMI4',
}
reverse_VideoOutType = reverse(VideoOutType)

# 屏幕保护时间
ScreenSaveTime_map = {
    '0': 0,  # 从不
    '1': 1,  # 1min
    '2': 2,  # 2min
    '5': 3,  # 5min
    '10': 4,  # 10min
    '20': 5,  # 20min
    '30': 6,  # 30min
}
reverse_ScreenSaveTime_map = reverse(ScreenSaveTime_map)

# WD1使能
WD1Enable_map = {
    'no': 0,  # 关闭
    'yes': 1,  # 打开
}
reverse_WD1Enable_map = reverse(WD1Enable_map)

# N+1工作模式
n_plus_one_worktype = {
    0: "Work",  # 工作机
    1: "Redundant",  # 备机
    2: "Work_V50",  # 工作机V50
    3: "Redundant_V50",  # 备机V50
}
reverse_n_plus_one_worktype = reverse(n_plus_one_worktype)

IPv6Mode = {
    0: 'Route',
    1: 'Manual',
    2: 'DHCP'}
reverse_IPv6Mode = reverse(IPv6Mode)

# 数字通道状态
DigitalChanState = {
    1: "Connected",
    2: "Connecting",
    3: "Band width exceed",
    4: "Domain error",
    5: "Channel error",
    6: "Account error",
    7: "Stream type not support",
    8: "Conflict with DVR",
    9: "Conflict with IPC",
    10: "Network unreachbale",
    11: "IPC not exist",
    12: "IPC Exception",
    13: "Other error",
    14: "Resolution not support",
}

reverse_DigitalChanState = {}

for key in list(DigitalChanState.keys()):
    reverse_DigitalChanState[DigitalChanState[key]] = key

# 数字通道语音对讲状态
DigitalAudioChanTalkState = {
    0: "Not_use",
    1: "Using",
    0xff: "Invalid",
}

reverse_DigitalAudioChanTalkState = {}

for key in list(DigitalAudioChanTalkState.keys()):
    reverse_DigitalAudioChanTalkState[DigitalAudioChanTalkState[key]] = key

# 自定义协议类型
CustomProType = {
    0: "Http",
    1: "Rtsp",
}

reverse_CustomProType = {}

for key in list(CustomProType.keys()):
    reverse_CustomProType[CustomProType[key]] = key

# 自定义传输类型
CustomTransType = {
    0: "Auto",
    1: "Udp",
    2: "Rtp over rtsp",
}

reverse_CustomTransType = {}

for key in list(CustomTransType.keys()):
    reverse_CustomTransType[CustomTransType[key]] = key
reverse_SupportResolution = reverse(SupportResolution)

# 集中式大屏控制器报警类型
screen_alarm_type = {
    1: "Sub-board Out",
    2: "Sub-board In",
    3: "Subsystem Exception",
    4: "Subsystem Resume Normal",
    5: "Input Signal Exception",
    6: "Temperature Alarm",
    7: "FPGA Version Doesn't Match",
    8: "Plan Start",
    9: "Plan End",
    10: "Decode Board Line-off",
    11: "Decode Board IP Conflicted",
    12: "Fan Exception",
}

reverse_screen_alarm_type = reverse(screen_alarm_type)

# 集中式大屏控制器异常输入板类型
screen_board_type = {
    1: "InputBoard",
    2: "OutputBoard",
    3: "MainBoard",
    4: "BackBoard",
}

reverse_screen_board_type = reverse(screen_board_type)

# 集中式大屏控制器输入异常时具体子异常
screen_subexception = {
    1: "Resolution Changed",
    2: "I/O Changed",
    3: "Resolution Error",
    4: "Resolution changing leads to decode resource not be enough, so close the window",
    5: "Resolution changing leads to window not in range[1/8-8]",
    6: "Resolution Resume Normal",
    7: "Resolution changing leads to the data of output-board overrun, so close the window",
}

reverse_screen_subexception = reverse(screen_subexception)

# 定时动作具体动作
task_action = {
    0: "close",
    1: "autoscan",
    2: "framescan",
    3: "randomscan",
    4: "patrol",
    5: "pattern",
    6: "preset",
    7: "panoramascan",
    8: "tiltscan",
    9: "periodreboot",
    10: "periodadjust",
    11: "auxoutput"
}

reverse_task_action = reverse(task_action)

# 使能，是否有效
Enable = {
    0: "False",
    1: "True",
    0xff: "Invalid",
}

reverse_Enable = reverse(Enable)

IllegalLoginLock_Enable = {
    1: "False",
    0: "True",
}
reverse_IllegalLoginLock_Enable = reverse(IllegalLoginLock_Enable)
# 声音播放模式
audio_mode = {
    1: "Singal-audio",
    2: "Multi-audio",
}

reverse_audio_mode = reverse(audio_mode)

# 只能查找类型索引
search_type = {
    0: "MotionScope",
    1: "TraversPlane",
    2: "Intrusion"
}

reverse_search_type = reverse(search_type)

# 警戒面穿越方向
cross_direction = {
    0: "BothDirection",
    1: "LeftGoRight",
    2: "RightGoLeft",
}

reverse_cross_direction = reverse(cross_direction)

# 设备码流加密状态
encrypt_state = {
    True: "Encrypt",
    False: "No Encrypt"
}
reverse_encrypt_state = reverse(encrypt_state)

# IP协议类型
IP_Protocol = {
    0: "IPv4",
    1: "IPv6",
}

reverse_IP_Protocol = reverse(IP_Protocol)

# 智能图片类型
Intelligent_Picture_Type = {
    0: "NormalPicture",
    1: "ContrastPicture",
}

reverse_Intelligent_Picture_Type = reverse(Intelligent_Picture_Type)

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
reverse_vca_event_type_map = reverse(vca_event_type_map)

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
    37: 'VCA_EVENT_COMBINED_RULE',  # 组合规则事件
    45: 'NET_VCA_DURATION',  # 持续报警

}
reverse_vca_event_type_map_ex = reverse(vca_event_type_map_ex)

# 穿越方向
vca_cross_direction = {
    0: "BOTH_DIRECTION",
    1: "LEFT_GO_RIGHT",
    2: "RIGHT_GO_LEFT",
}
reverse_vca_cross_direction = reverse(vca_cross_direction)

# 剧烈运动模式
vca_violent_motion_mode = {
    0: "Video",
    1: "VideoAndAudio",
    2: "Audio",
}
reverse_vca_violent_motion_mode = reverse(vca_violent_motion_mode)

# 起身检测模式
vca_get_up_mode = {
    0: "LongBed",
    1: "HighLowBed",
}
reverse_vca_get_up_mode = reverse(vca_get_up_mode)

# 离岗模式
vca_leave_position_mode = {
    0: "LeaveEvent",
    1: "SleepEvent",
    2: "LeaveSleepEvent",
}
reverse_vca_leave_position_mode = reverse(vca_leave_position_mode)

# 值岗人数
vca_leave_position_person = {
    0: "Single",
    1: "Double",
}
reverse_vca_leave_position_person = reverse(vca_leave_position_person)

# 声音检测模式
vca_audio_abnormal_mode = {
    0: "Sensitivity",
    1: "Decibel",
    2: "Both",
}
reverse_vca_audio_abnormal_mode = reverse(vca_audio_abnormal_mode)

# 智能叠加模式
AddTargetType = {
    0: "False",  # 不叠加
    1: "True",  # 叠加
}
reverse_AddTargetType = reverse(AddTargetType)

# 智能能力类型
VCA_CHAN_ABILITY_TYPE = {
    "VCA_BEHAVIOR_FACESNAP": 16,  # 人脸抓拍和行为分析能力
    "VCA_TFS": 15,  # 道路违章取证
    "VCA_TPS": 14,  # 交通诱导
    "VCA_BEHAVIOR_PRISON_PERIMETER": 13,  # 行为分析监狱版 (周界)
    "VCA_FACE_RECOG": 12,  # 人脸识别能力
    "VCA_FACE_RETRIEVAL": 11,  # 人脸后检索能力
    "VCA_FACE_SNAPRECOG": 10,  # 人脸抓拍和识别能力
    "VCA_FACE_SNAP": 9,  # 人脸抓拍能力
    "VCA_BEHAVIOR_PRISON": 8,  # 行为分析监狱版
    "VCA_ITS": 7,  # 智能交通事件
    "VCA_PDC": 6,  # 人流量统计能力
    "VCA_ATM": 5,  # ATM能力
    "VCA_PLATE": 4,  # 车牌能力
    "VCA_BEHAVIOR_FULL": 3,  # 行为分析完整版
    "VCA_BEHAVIOR_ADVANCE": 2,  # 行为分析高级版
    "VCA_BEHAVIOR_BASE": 1,  # 行为分析基本版
    "VCA_HEATMAP": 17,  # 热度图
    "VCA_SMART_VEHICLE_DETECTION": 18,  # SMART事件+车辆检测
    "VCA_SMART_HVT_DETECTION": 19,  # SMART事件+混行检测
    "VCA_SMART_EVENT": 20,  # SMART事件
    "VCA_VEHICLE_DETECTION": 21,  # 车辆检测
    "VCA_SMART_ROAD_DETECTION": 22,  # SMART事件+道路监控
    "VCA_SMART_FACE_DETECTION": 23,  # SMART事件+人脸侦测
    "VCA_SMART_HEATMAP": 24,  # SMART事件+热度图
    "VCA_HUMAN_RECOGNITION": 25,  # // 人体识别
    "VCA_EDUCATION_STUDENT_DETECTION": 26,  # //教育录播（学生起来检测&&学生人数统计）
    "VCA_ROAD_DETECTION": 27,  # //道路监控
    "VCA_PERSON_DENSITY_DETECTION": 28,  # //人员密度检测
    "VCA_PERIMETER_CAPTURE": 29,  # //周界抓拍
    "VCA_SAFETY_HELMET_DETECTION": 30,  # //安全帽检测
    "VCA_HEEL_PDC": 31,  # //倾斜客流
    "VCA_12MPLIVE_VIEW": 32,  # //主码流 1200W@20fps预览（4000*3000）
    "VCA_TEACHER_BEHAVIOR_DETECTION": 33,  # //教师行为检测
    "VCA_MIXED_TARGET_DETECTION": 34,  # //混合目标检测
    # //人脸对比检测(同时支持人脸抓拍及人脸对比功能，但是算法核心不同。算法采用人脸比对为核心，确保每次比对成功。若目标不适合对比则将舍弃对该目标进行抓拍。)
    "VCA_FACE_CONTRAST": 35,
    "VCA_CITY_MANAGEMENT": 36,  # //智慧城管
    "VCA_MIXED_TARGET_DETECTION_SMART": 37  # //混合目标检测加Smart
}
reverse_VCA_CHAN_ABILITY_TYPE = reverse(VCA_CHAN_ABILITY_TYPE)

# 行为分析完整版模式
BEHAVIOR_SCENE_MODE_TYPE = {
    "BEHAVIOR_SCENE_DEFAULT": 0,  # 系统默认
    "BEHAVIOR_SCENE_WALL": 1,  # 围墙
    "BEHAVIOR_SCENE_INDOOR": 2,  # 室内
}
reverse_BEHAVIOR_SCENE_MODE_TYPE = reverse(BEHAVIOR_SCENE_MODE_TYPE)

# ATM能力模式
VCA_CHAN_MODE_TYPE = {
    "VCA_ATM_PANEL": 0,  # ATM面板
    "VCA_ATM_SURROUND": 1,  # ATM环境
    "VCA_ATM_FACE": 2,  # ATM海鑫人脸识别&私有ATM人脸识别
    "VCA_ATM_SAFETYCABIN": 3  # ATM防护舱
}
reverse_VCA_CHAN_MODE_TYPE = reverse(VCA_CHAN_MODE_TYPE)

# ITS(智能交通事件)能力模式
TRAFFIC_SCENE_MODE = {
    "FREEWAY": 0,  # 高速户外场景
    "TUNNEL": 1,  # 高速隧道场景
    "BRIDGE": 2,  # 高速桥梁场景
}
reverse_TRAFFIC_SCENE_MODE = reverse(TRAFFIC_SCENE_MODE)

# TFS(道路违章取证)能力模式
TFS_CHAN_MODE_TYPE = {
    "TFS_CITYROAD": 0,  # TFS城市道路
    "TFS_FREEWAY": 1,  # TFS高速道路
}
reverse_TFS_CHAN_MODE_TYPE = reverse(TFS_CHAN_MODE_TYPE)

# 标定类型
CALIBRATE_TYPE = {
    "PDC_CALIBRATE": 1,  # 人流量统计标定
    "BEHAVIOR_OUT_CALIBRATE": 2,  # 行为室外场景标定
    "BEHAVIOR_IN_CALIBRATE": 3,  # 行为室内场景标定
    "ITS_CALBIRETE": 4,  # 交通事件标定
}
reverse_CALIBRATE_TYPE = reverse(CALIBRATE_TYPE)

# 过滤器模式
VCA_SIZE_FILTER_MODE = {
    "IMAGE_PIX_MODE": 0,  # 根据像素大小设置
    "REAL_WORLD_MODE": 1,  # 根据实际大小设置
    "DEFAULT_MODE": 2  # 默认模式(目前ATM支持)
}
reverse_VCA_SIZE_FILTER_MODE = reverse(VCA_SIZE_FILTER_MODE)

# 处理方式
HandleType_map = {
    "no_reponse": 0x00,  # 无响应
    "monitor": 0x01,  # 监视器上警告
    "audio": 0x02,  # 声音警告
    "center": 0x04,  # 上传中心
    "alarmout": 0x08,  # 触发报警输出
    "picture": 0x10,  # Jpeg抓图并上传EMail
    "wirelesslight": 0x20,  # 无线声光报警器联动
    "e-map": 0x40,  # 联动电子地图(目前仅PCNVR支持)
    "uploadftp": 0x200,  # 抓图并上传ftp
    "virtual_intersecting_detection_of_linkage_focus": 0x400,  # 虚焦侦测联动聚焦
    "PTZ_track_linkage": 0x800,  # PTZ联动跟踪(球机跟踪目标)

}
reverse_HandleType_map = reverse(HandleType_map)

# 声音异常报警类型
vca_audio_abnormal_type = {
    1: "AudioInputAbnormal",
    2: "AudioInputSuddenChange",
}

# 模拟量报警类型
vca_sensor_type = {
    0: "TypeNone",
    1: "Temperature",
    2: "Humidity",
    3: "WindSpeed",
    4: "Gas",
    5: "ACVoltage",
    6: "ACCurrent",
    7: "DCVoltage",
    8: "DCCurrent",
    9: "WaterPressure",
    10: "PressureTransmitter",
    11: "FlowTransmitter",
    12: "WaterLeakage",
    13: "IntergratedTemperatureDetector",
    14: "IsolationTemperature",
    15: "ResidualChlorine",
    255: "TypeUnknown",
}

# 报警模式
vca_sensor_alarm_mode = {
    15: "HHHH",
    14: "HHHL",
    12: "HHLL",
    8: "HLLL",
    0: "LLLL",
}

# 报警类型
vca_sensor_alarm_type = {
    1: "Up4",
    2: "Up3",
    3: "Up2",
    4: "Up1",
    5: "Down1",
    6: "Down2",
    7: "Down3",
    8: "Down4",
    255: "Failure Alarm"
}

# 外接设备类型
external_device_alarm_type = {
    1: "UPS",
    2: "SwitchPower",
    3: "GasDetectSystem",
    4: "TemperatureHumiditySensor",
}

# UPS报警类型
external_device_ups_alarm_type = {
    1: "APhaseInputVoltageExceedLimit",
    2: "BPhaseInputVoltageExceedLimit",
    3: "CPhaseInputVoltageExceedLimit",
    4: "APhaseOutputVoltageExceedLimit",
    5: "BPhaseOutputVoltageExceedLimit",
    6: "CPhaseOutputVoltageExceedLimit",
    7: "APhaseInputFrequencyExceedLimit",
    8: "BPhaseInputFrequencyExceedLimit",
    9: "CPhaseInputFrequencyExceedLimit",
    10: "RectifierVoltageExceedLimit",
    11: "Overload",
    12: "LowBatteryVoltage",
    13: "BatteryReserveTimeLow",
    14: "BatteryTemperatureHigh",
    15: "InverterOff",
    16: "AutomaticBypassOn",
    17: "RectifierFault",
    18: "InverterFault",
    19: "ChargerFault",
    20: "BatteryFault",
    21: "AutomaticBypassFault",
}

# 开关量电源报警类型
external_device_switch_power_alarm_type = {
    1: "BatteryTestFault",
    2: "ConverterFault",
    3: "InputLine/PhaseAB/AVoltageExceedLimit",
    4: "InputLine/PhaseBC/BVoltageExceedLimit",
    5: "InputLine/PhaseCA/CVoltageExceedLimit",
    6: "OutputCurrentAExceedLimit",
    7: "OutputCurrentBExceedLimit",
    8: "OutputCurrentCExceedLimit",
    9: "RectifierModuleFault",
    10: "FanFault",
    11: "DCVoltageExceedLimit",
}

# 气体检测系统报警类型
external_device_gas_detect_alarm_type = {
    1: "SF6GasContentAbnormal",
    2: "OxygenContentAbnormal",
    3: "TemperatureAbnormal",
    4: "HumidityAbnormal",
    5: "FlowAbnormal",
}

# 温湿度传感器报警类型
external_device_temp_humidity_sensor_alarm_type = {
    1: "TemperatureAbnormal",
    2: "HumidityAbnormal",
}

# 开关报警类型
switch_alarm_type = {
    0: "Normal",
    1: "ShortCircuit",
    2: "BreakCircuit",
}

# 开关事件类型
switch_event_type = {
    0: "Alarm",
    1: "AlarmHostZoneFault",
}

# 报警主机异常报警类型
exception_alarm_type = {
    1: "AntiDisassemble",
    2: "AntiDisassembleRecovery",
    3: "MainPowerLose",
    4: "MainPowerLoseRecovery",
    5: "InternalCommunicationFault",
    6: "InternalCommunicationFaultRecovery",
    7: "TelephoneLineBreak",
    8: "TelephoneLineBreakRecovery",
    9: "SelfCheckingFail",
    10: "SelfCheckingFailRecovery",
    11: "BatteryUndervoltage",
    12: "BatteryUndervoltageRecovery",
    13: "BatteryFault",
    14: "MBUSModuleOffline",
    15: "MBUSModuleOfflineRecovery",
    16: "KeyboardOffline",
    17: "KeyboardOfflineRecovery",
    18: "DeviceRemoved",
    19: "DeviceRemovedReset",
    20: "485PeripheralCircuitBreak",
    21: "485PeripheralCircuitBreakRecovery",
    22: "HardDiskFull",
    23: "HardDiskUnformatted",
    24: "HardDiskIOError",
}

# 防护舱按钮类型
safetycabin_button_type = {
    0: "NotPress",
    1: "PressDown",
}

# 防护舱门类型
safetycabin_door_type = {
    0: "Close",
    1: "Open",
}

# 防护舱锁类型
safetycabin_lock_type = {
    0: "Locked",
    1: "Unlocked",
}

# 防护舱锁类型
safetycabin_abnormal_type = {
    0: "Normal",
    1: "Abnormal",
}

# 防护舱开关类型
safetycabin_switch_type = {
    0: "Off",
    1: "On",
}

# 防护舱人类型
safetycabin_person_type = {
    0: "Nobody",
    1: "Somebody",
}

# alarm_out类型
alarm_out_type = {
    1: "TriggerState",
    2: "AlarmState",
}

# alarm_out状态
alarm_out_state = {
    0: "NoAlarm",
    1: "Alarm",
}

# 人脸检测报警图片类型
face_detect_alarm_picture_type = {
    0: "AbnormalFaceAlarmPicture",
    1: "FacePicture",
}

# IPC辅助报警类型
ipc_aux_alarm_type = {
    0: "Unknown",
    1: "PIR",
    2: "Wireless",
    3: "CallHelp",
}

# ATM类型
atm_type = {
    0: "NCR",
    1: "DIEBOLD",
    2: "WINCOR_NIXDORF",
    3: "SIEMENS",
    4: "OLIVETTI",
    5: "FUJITSU",
    6: "HITACHI",
    7: "SMI",
    8: "IBM",
    9: "BULL",
    10: "YiHua",
    11: "LiDe",
    12: "GDYT",
    13: "Mini_Banl",
    14: "GuangLi",
    15: "DongXin",
    16: "ChenTong",
    17: "NanTian",
    18: "XiaoXing",
    19: "GZYY",
    20: "QHTLT",
    21: "DRS918",
    22: "KALATEL",
    23: "NCR_2",
    24: "NXS",
    1025: "Custom",
}

reverse_atm_type = reverse(atm_type)

# ATM输入模式
atm_input_mode = {
    0: "Network Listen",
    1: "Network Receive",
    2: "Serial Input",
    3: "Serial ATM Code",
}

reverse_atm_input_mode = reverse(atm_input_mode)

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

# 字符模式
char_mode = {
    0: "ASCII",
    1: "HEX",
}

reverse_char_mode = reverse(char_mode)

# 智能查找类型
smart_search_type = {
    0: "MotionScope",
    1: "TraversPlane",
    2: "Intrusion"
}

reverse_smart_search_type = reverse(smart_search_type)

# 报文位置信息模式
offset_mode = {
    0: "Token",
    1: "Fix"
}

reverse_offset_mode = reverse(offset_mode)

# 报文长度类型
length_mode = {
    0: "Variety",
    1: "Fix",
    2: "Custom"
}

reverse_length_mode = reverse(length_mode)

# 叠加交易类型
trade_action_type = {
    0: "Insert",
    1: "Quit",
    2: "Channel Trigger",
    3: "SetTime",
    4: "GetStatus",
    5: "Search",
    6: "Withdraw",
    7: "Deposit",
    8: "Edit Password",
    9: "Transfer",
}
reverse_trade_action_type = reverse(trade_action_type)

# 流录像状态
stream_record_status = {
    0: "not recording",
    1: "recording",
    2: "idle",
    3: "no link",
    4: "no video",
    5: "no load",
    6: "saving",
    7: "backing",
    8: "user or password error",
    9: "no validation",
    10: "saving and recording",
    11: "backing and recording",
}
reverse_stream_record_status = reverse(stream_record_status)

# 审讯机刻录模式
InquestRecordMode = {
    1: "single room and double burned",
    2: "single room and round burned",
    3: "double room and double burned",
}
reverse_InquestRecordMode = reverse(InquestRecordMode)

# 审讯机工作模式
InquestWorkMode = {
    0: "standard",
    1: "general",
}
reverse_InquestWorkMode = reverse(InquestWorkMode)

# 审讯机设备分辨率
InquestResolutionMode = {
    0: "standard",
    1: "D1",
    2: "720P",
    3: "1080P",
}
reverse_InquestResolutionMode = reverse(InquestResolutionMode)

# 审讯机传感器协议
InquestSensorType = {
    1: "Mera",
    2: "Leicai",
    3: "Youli",
    4: "Jiamen",
    5: "Youngkon",
    6: "Longshang",
    7: "Weinashidai",
}
reverse_InquestSensorType = reverse(InquestSensorType)

# 审讯机码率
InquestBitrate = {
    0: "32",
    1: "48",
    2: "64",
    3: "80",
    4: "96",
    5: "128",
    6: "160",
    7: "192",
    8: "224",
    9: "256",
    10: "320",
    11: "384",
    12: "448",
    13: "512",
    14: "640",
    15: "768",
    16: "896",
    17: "1024",
    18: "1280",
    19: "1536",
    20: "1792",
    21: "2048",
    22: "3072",
    23: "4096",
    24: "8192",
}
reverse_InquestBitrate = reverse(InquestBitrate)

# 审讯机时间
InquestTime = {
    0: "1",
    1: "2",
    2: "3",
    3: "4",
    4: "6",
    5: "8",
}
reverse_InquestTime = reverse(InquestTime)

# 审讯机刻录计算类型
InquestCalcType = {
    0: "BitRate",
    1: "Time",
}
reverse_InquestCalcType = reverse(InquestCalcType)

# 审讯机通道分辨率
InquestChannelResolution = {
    0: "720P",
    1: "1080P",
}
reverse_InquestChannelResolution = reverse(InquestChannelResolution)

# OSDColorType
OSDColorType = {
    0: "default",
    1: "custom",
}
reverse_OSDColorType = reverse(OSDColorType)

# 审讯机刻录状态类型
InquestCDRWStatusType = {
    0: "InquestStart",
    1: "InquestProcess",
    2: "InquestStop",
    3: "WriteFile",
    4: "BackUp",
    5: "Idle",
    6: "Initialize",
    7: "Restore",
}
reverse_InquestCDRWStatusType = reverse(InquestCDRWStatusType)

# 审讯机刻录机状态
InquestCDRWStatus = {
    0: "Normal",
    1: "Abnormal",
    2: "Finalized",
    3: "FreeSpaceNotEnough",
    4: "ExceptionStopInquest",
}
reverse_InquestCDRWStatus = reverse(InquestCDRWStatus)

# 证书种类
CertFunc = {
    0: "802.1x",
    1: "HTTPS",
    2: "EAP-TLS",
}
reverse_CertFunc = reverse(CertFunc)

# 证书类型
CertType = {
    0: "CA",
    1: "Certificate",
    2: "PrivateKey",
}
reverse_CertType = reverse(CertType)

# 证书文件类型
CertFileType = {
    0: "PEM",
    1: "PFX ",
}
reverse_CertFileType = reverse(CertFileType)

# 背光补偿模式
Backlight_mode = {
    0: "Off",
    1: "Up",
    2: "Down",
    3: "Left",
    4: "Right",
    5: "Middle",
    6: "Custom",  # 自定义
    10: "On",
    11: "Auto",
    12: "Mularea"  # 多区域背光补偿
}
reverse_Backlight_mode = reverse(Backlight_mode)

# 数字去噪模式
NoiseRemove_type = {
    0: "Disable",  # 不启用
    1: "General",  # 普通模式数字降噪
    2: "Specialist"  # 专家模式数字降噪
}
reverse_NoiseRemove_type = reverse(NoiseRemove_type)

# 光圈模式
Iris_mode = {
    0: "Auto",  # 自动光圈
    1: "Manual",  # 手动光圈
    2: "P-Iris1",  # P-Iris1
    3: "Union_T5280",  # Union 3-9mm F1.6-2.7 (T5280-PQ1)',
    4: "Union_T5289",  # Union 2.8-12mm F1.6-2.7 (T5289-PQ1)
    5: "HIK_HV3816P",  # HIK 3.8-16mm F1.5 (HV3816P-8MPIR)
    6: "HIK_HV1140P",  # HIK 11-40mm F1.7 (HV1140P-8MPIR)
    7: "HIK_TV2712P",  # HIK 2.7-12mm F1.2 (TV2712P-MPIR)
}
reverse_Iris_mode = reverse(Iris_mode)

# 镜像模式
Mirror_mode = {
    0: "Off",
    1: "left-right",
    2: "up-down",
    3: "Middle",
    4: "Auto",
}
reverse_Mirror_mode = reverse(Mirror_mode)

# 本地输出开关变量
LocalOutputGate_type = {
    0: "Close",  # 本地输出关闭
    1: "Open_BNC",  # 本地BNC输出打开
    2: "Close_HDMI",  # HDMI输出关闭
    11: "Zoom",  # 缩放输出
    12: "Clip",  # 裁剪输出
    13: "Zoom_Clip",  # 裁剪缩放输出
    20: "Open_HDMI_720P50",  # HDMI_720P50输出开
    21: "Open_HDMI_720P60",  # HDMI_720P60输出开
    22: "Open_HDMI_1080I60",  # HDMI_1080I60输出开
    23: "Open_HDMI_1080I50",  # HDMI_1080I50输出开
    24: "Open_HDMI_1080P24",  # HDMI_1080P24输出开
    25: "Open_HDMI_1080P25",  # HDMI_1080P25输出开
    26: "Open_HDMI_1080P30",  # HDMI_1080P30输出开
    27: "Open_HDMI_1080P50",  # HDMI_1080P50输出开
    28: "Open_HDMI_1080P60",  # HDMI_1080P60输出开
    40: "Open_SDI_720P50",  # SDI_720P50
    41: "Open_SDI_720P60",  # SDI_720P60
    42: "Open_SDI_1080I50",  # SDI_1080I50
    43: "Open_SDI_1080I60",  # SDI_1080I60
    44: "Open_SDI_1080P24",  # SDI_1080P24
    45: "Open_SDI_1080P25",  # SDI_1080P25
    46: "Open_SDI_1080P30",  # SDI_1080P30
    47: "Open_SDI_1080P50",  # SDI_1080P50
    48: "Open_SDI_1080P60",  # SDI_1080P60
}
reverse_LocalOutputGate_type = reverse(LocalOutputGate_type)

# 编码器fpga输出模式
CoderOutputMode_mode = {
    0: "Straight_in",  # 直通
    3: "Pix_move",  # 像素搬家
}
reverse_CoderOutputMode_mode = reverse(CoderOutputMode_mode)

# 调光模式
Dimmer_type = {
    0: "Half",
    1: "Auto"
}
reverse_Dimmer_type = reverse(Dimmer_type)

# 调色板模式
Palette_mode = {
    0: "White_hot",
    1: "Black_hot",
    2: "Palette_2",
    3: "Palette_3",
    4: "Palette_4",
    5: "Palette_5",
    6: "Palette_6",
    7: "Palette_7",
    8: "Palette_8",
}
reverse_Palette_mode = reverse(Palette_mode)

# 抓拍模式
Capture_mode = {
    0: "CaptureMode1",
    1: "CaptureMode2",
}
reverse_Capture_mode = reverse(Capture_mode)

# 场景模式
Scene_mode = {
    0: "Outdoor",  # 室外
    1: "Indoor",  # 室内
    2: "Default",  # 默认
    3: "Dim_light"  # 弱光
}
reverse_Scene_mode = reverse(Scene_mode)

# 透雾模式
DefogCfg_mode = {
    0: "Disable",
    1: "Auto",
    2: "Normal_Open"
}
reverse_DefogCfg_mode = reverse(DefogCfg_mode)

# 宽动态使能
WDREnable = {
    0: "False",
    1: "True",
    2: "Auto"
}
reverse_WDREnable = reverse(WDREnable)

# 日夜切换模式
DayNightFilter_type = {
    0: "Day",  # 白天
    1: "Night",  # 夜晚
    2: "Auto",  # 自动
    3: "Timing",  # 定时
    4: "AlarmInTrigger"  # 报警输入触发
}
reverse_DayNightFilter_type = reverse(DayNightFilter_type)

# 激光控制模式
LASER_Control_mode = {
    0: "Disable",
    1: "Auto",
    2: "Manual"
}
reverse_LASER_Control_mode = reverse(LASER_Control_mode)

# 激光灯触发方式
LASER_Trigger_mode = {
    0: "Disable",
    1: "Movement",  # 机芯触发
    2: "Photosensitive"  # 光敏触发
}
reverse_LASER_Trigger_mode = reverse(LASER_Trigger_mode)

# 灰度等级
GrayLevel_mode = {
    0: "[0-255]",
    1: "[16-235]",
}
reverse_GrayLevel_mode = reverse(GrayLevel_mode)

# IP监控设备无线 是否启动DHCP
WIFI_EnableDhcp = {
    0: "False",  # 不启动
    1: "True",  # 启动
}
reverse_WIFI_EnableDhcp = reverse(WIFI_EnableDhcp)

# IP监控设备无线 DHCP是否自动获取DNS
WIFI_AutoDns = {
    0: "False",  # 不启动
    1: "True",  # 启动
}
reverse_WIFI_AutoDns = reverse(WIFI_AutoDns)

# IP监控设备无线 工作模式
WIFI_Mode = {
    0: "manage",
    1: "ad-hoc",
}
reverse_WIFI_Mode = reverse(WIFI_Mode)

# IP监控设备无线 加密模式
WIFI_Security = {
    0: "no-security",  # 不加密
    1: "WEP-security",  # WEP加密
    2: "WPA-personal",
    3: "WPA-enterprise",
    4: "WPA2-personal",
    5: "WPA2-enterprise",
}
reverse_WIFI_Security = reverse(WIFI_Security)

# wep加密参数权限类型
WEP_Authentication = {
    0: "open",  # 开放式
    1: "share",  # 共享式
}
reverse_WEP_Authentication = reverse(WEP_Authentication)

# WEP 密钥长度
WEP_KeyLength = {
    0: "64bit",
    1: "128bit",
    2: "152bit",
}
reverse_WEP_KeyLength = reverse(WEP_KeyLength)

# WEP 密钥类型
WEP_KeyType = {
    0: "hex",
    1: "ASCII",
}
reverse_WEP_KeyType = reverse(WEP_KeyType)

# WPA-personal/WPA2-personal 模式下加密类型
WPA_SPK_EncryptType = {
    0: "AES",
    1: "TKIP",
}
reverse_WPA_SPK_EncryptType = reverse(WPA_SPK_EncryptType)

# wpa_wpa2 加密类型
WPA_WPA2_EncryptType = {
    0: "AES",
    1: "TKIP",
}
reverse_WPA_WPA2_EncryptType = reverse(WPA_WPA2_EncryptType)

# wpa_wpa2 认证类型
WPA_WPA2_AuthType = {
    0: "EAP_TTLS",
    1: "EAP_PEAP",
    2: "EAP_TLS",
}
reverse_WPA_WPA2_AuthType = reverse(WPA_WPA2_AuthType)

# EAP_TTLS 内部认证方式
EPA_TTLS_AuthType = {
    0: "PAP",
    1: "MSCHAPV2",
}
reverse_EPA_TTLS_AuthType = reverse(EPA_TTLS_AuthType)

# EPA_PEAP 内部认证方式
EPA_PEAP_authType = {
    0: "GTC",
    1: "MD5",
    2: "MSCHAPV2",
}
reverse_EPA_PEAP_authType = reverse(EPA_PEAP_authType)

# EAP_PEAP标签
EAP_PEAP_Label = {
    0: "old",  # 老标签
    1: "new",  # 新标签
}
reverse_EAP_PEAP_Label = reverse(EAP_PEAP_Label)

# 人脸规则警戒事件类型
FaceDetectEventType = {
    0: "Abnormal",  # 异常人脸
    1: "Normal",  # 正常人脸
    2: "Abnormal_or_Normal",  # 异常人脸&正常人脸
}
reverse_FaceDetectEventType = reverse(FaceDetectEventType)

# 叠加位置
OverlayPosition = {
    0: "left_up",  # 左上
    1: "left_down",  # 左下
    2: "right_up",  # 右上
    3: "right_down"  # 右下
}
reverse_OverlayPosition = reverse(OverlayPosition)

# 分屏模式
FaceSplitScreenMode = {
    0: "1:4",
    1: "1:9",
    2: "1:16"
}
reverse_FaceSplitScreenMode = reverse(FaceSplitScreenMode)

# 快球聚焦模式
FocusMode = {
    0: "Auto",
    1: "Manual",
    2: "SemiAuto"
}
reverse_FocusMode = reverse(FocusMode)
# 快球自动聚焦模式
AutoFocusMode = {
    0: "Off",
    1: "ModeA",
    2: "ModeB",
    3: "ModeAB",
    4: "ModeC"
}
reverse_AutoFocusMode = reverse(AutoFocusMode)

# 前端接入接口类型
InterfaceType = {
    1: "VGA",
    2: "HDMI",
    3: "YPbPr",
    4: "SDI",
    5: "FC",
}
reverse_InterfaceType = reverse(InterfaceType)

# 用户优先级映射表
user_priority_map = {
    'Invalid': 0xff,
    'User': 0,
    'Operator': 1,
    'Administrator': 2,
}
reverse_user_priority_map = reverse(user_priority_map)

# 自动重启模式
AutoRebootMode = {
    0: 'ByWeek',
    1: 'ByMonth'
}
reverse_AutoRebootMode = {val: key for key, val in list(AutoRebootMode.items())}

# 非同源设备菜单输出模式
NotSameSource_MenuOutputMode = {
    0: "Auto",
    1: "CVBS",
    2: "HDMI",
    3: "VGA"
}
reverse_NotSameSource_MenuOutputMode = reverse(NotSameSource_MenuOutputMode)

# 同源设备菜单输出模式
SameSource_MenuOutputMode = {
    0: "Auto",
    1: "CVBS",
    2: "HDMI/VGA",
}
reverse_SameSource_MenuOutputMode = reverse(SameSource_MenuOutputMode)

# 旋转功能-镜像方式
MirrorMode = {
    0: "close",
    1: "left-right",
    2: "up-down",
    3: 'center'
}
reverse_MirrorMode = reverse(MirrorMode)

# PTZ云台锁定模式
PtzLock_WorkMode = {
    0: 'UnLock',
    1: "Lock"
}
reverse_PtzLock_WorkMode = reverse(PtzLock_WorkMode)

phy_disk_status = {
    0: 'Normal',  # 在线
    1: 'Reduce Rank',  # 降级
    2: 'Delete',  # 已删除
    3: 'Lost Disk',  # 磁盘丢失
    4: 'Offline',  # 离线
    5: 'Sub Normal',  # 次正常
    6: 'External Disk',  # 外来盘
    7: 'Exception',  # 异常
    8: 'S.M.A.R.T Exception',  # SMART状态异常
    9: 'Sleep',  # 休眠
    0XFF: 'UnExist'  # 不存在
}

reverse_phy_disk_status = reverse(phy_disk_status)
reverse_AutoRebootMode = {val: key for key, val in list(AutoRebootMode.items())}

# 比对报警模式
MatchType = {
    1: "AlarmAfterDisappear",
    2: "RealTime",
}
reverse_MatchType = reverse(MatchType)

# 报告类型
PDC_ReportType = {
    0: "Invalid",
    1: "DailyStatement",
    2: "WeeklyStatement",
    3: "MonthlyStatement",
    4: "YearlyStatement",
}
reverse_PDC_ReportType = reverse(PDC_ReportType)

# 触发模式
reverse_ITC_TriggerModeType = {
    'ITC_POST_IOSPEED_TYPE': 0x1,
    'ITC_POST_SINGLEIO_TYPE': 0x2,
    'ITC_POST_RS485_TYPE': 0x4,
    'ITC_POST_RS485_RADAR_TYPE': 0x8,
    'ITC_POST_VIRTUALCOIL_TYPE': 0x10,
    'ITC_POST_MPR_TYPE': 0x40,
    'ITC_POST_PRS_TYPE': 0x80,
    'ITC_EPOLICE_IO_TRAFFICLIGHTS_TYPE': 0x100,
    'ITC_EPOLICE_RS485_TYPE': 0x200,
    'ITC_PE_RS485_TYPE': 0x10000,
    'ITC_VIDEO_EPOLICE_TYPE': 0x20000,
    'ITC_VIA_VIRTUALCOIL_TYPE': 0x40000,
    'IPC_POST_HVT_TYPE': 0x100000,
}
ITC_TriggerModeType = reverse(reverse_ITC_TriggerModeType)

# 车牌识别类型
RecogMode = {
    0: 'recognition direction',
    1: 'Big plate of little plate',
    2: 'Colour recognition',
    3: 'Agricultural car recognition',
    4: 'Blur recognition',
    5: 'Frame location or scene location',
    6: 'Frame recognition or scene recognition',
    7: 'Day or night',
    10: 'Small plate',
}
reverse_RecogMode = reverse(RecogMode)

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

FlashMode = {
    0: "at the same time",
    1: "in turn",
}
reverse_FlashMode = reverse(FlashMode)

# SVC状态
SvcState = {
    0: 'False',
    1: 'True',
    2: 'Auto'
}

reverse_SvcState = reverse(SvcState)

GetDownloadConfigState = {
    1: "Succeed",
    2: "Uploading",
    3: "Failed",
    4: "NetworkBroken"
}

IPType = {
    0: "Invalid",
    1: "IPV4",
    2: "IPV6"
}
reverse_IPType = reverse(IPType)

# 自动限波控制模式
AutoLimitWaveMode = {
    0: "fast",
    1: "normal",
    2: "slow"
}
reverse_AutoLimitWaveMode = reverse(AutoLimitWaveMode)

# 自适应滤波器Q值
FilterQValue = {
    0: "1/40",
    1: "1/10"
}
reverse_FilterQValue = reverse(FilterQValue)

# 压缩门限
CompressThreshold = {
    0: "1X",
    1: "2X",
    2: "4X",
    3: "8X"
}
reverse_CompressThreshold = reverse(CompressThreshold)

# 压缩模式
CompressMode = {
    0: "soft-compress",
    1: "hard-compress"
}
reverse_CompressMode = reverse(CompressMode)

# 视频输出口分辨率
VideooutResolution = {
    0: "1024x768",
    1: "1280x720",
    2: "1280x1024",
    3: "1680x1050",
    4: "1920x1080"
}
reverse_VideooutResolution = reverse(VideooutResolution)

# 菜单输出模式
MenuOutputMode = {
    0: "Auto",
    1: "MainCVBS",
    2: "HDMI/VGA",
    3: "VGA"
}
reverse_MenuOutputMode = reverse(MenuOutputMode)

search_file_by_streamtype = {
    'Main': 0,
    'Sub': 1,
    'Third': 2,
    'All': 3
}

# 庭审事件类型
trial_case_type = {
    'All': 0,
    'Criminal': 1,  # 刑事案件
    'Civil': 2  # 民事案件
}

# 片段刻录状态
SegmentState = {
    0: "Normal",  # 刻录正常
    1: "Abnormal",  # 刻录异常
    2: "No recoder",  # 不刻录审讯
}

AdvanceType = {
    'None': 0,  # 不使用组合
    'Face': 1,  # 和人脸属性组合
    'Colour': 2  # 和物品颜色占比组合
}
reverse_GetDownloadConfigState = reverse(GetDownloadConfigState)

# 检测目标
DetectionTarget = {
    0: "all",
    1: "human",
    2: "vehicle",
    4: "other",
}
reverse_DetectionTarget = reverse(DetectionTarget)

# 距离模式
DistanceMode = {
    1: "PixelMode",
    2: "RealMode",
}
reverse_DistanceMode = reverse(DistanceMode)

# 检测模式
DetectMode = {
    1: "Greater",
    2: "Less",
    3: "Equal",
    4: "NotEqual",
}
reverse_DetectMode = reverse(DetectMode)

# 规则触发顺序
RuleSequence = {
    0: "SequenceOrReverse",
    1: "Sequence",
}
reverse_RuleSequence = reverse(RuleSequence)

# PTZ操作类型
PtzActionType = {
    1: 'PTZ',
    2: 'P',
    3: 'T',
    4: 'Z',
    5: 'PT',
}
reverse_PtzActionType = reverse(PtzActionType)

# 智能报警延时
SmartAlarmDelay = {
    0: "5s",
    1: "10s",
    2: "30s",
    3: "60s",
    4: "120s",
    5: "300s",
    6: "600s",
}
reverse_SmartAlarmDelay = reverse(SmartAlarmDelay)

# 年龄段
AgeGroup = {
    'INFANT': 1,
    'CHILD': 2,
    'YOUNGSTER': 3,
    'ADOLESCENT': 4,
    'YOUTH': 5,
    'PRIME': 6,
    'MIDLIFE': 7,
    'MIDAGE': 8,
    'OLD': 9,
    'ALL': 0xffffffff
}

# 性别
SEX = {
    'MAN': 1,
    'WOMAN': 2
}

# 是否戴眼镜
EyeGlass = {
    'True': 1,
    'False': 2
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

# 车载功能对应
MobileDeviceStatusType = {
    "GPS": 0,
    "Gsensor": 1,
    "WIFI": 2,
    "Platform": 3,

}

# WIFI 使能状态
WIFIEnable = {
    0: "True",  # 开启
    1: "False",  # 关闭
}

# WIFI 连接状态
WIFIStatus = {
    0: "LinkFailed ",
    1: "LinkSucceed",
    2: "NoModule",
}

# WIFI 信号强度
WIFISignalStrength = {
    0: "Weak",
    1: "Normal",
    2: "Strong",
}

# GPS 模块
GPSModule = {
    0: "UnExist",
    1: "Exist",
}

# GPS 定位状态
GPSPositionStatus = {
    0: "LocatedFailed",
    1: "LocatedSucceed",
}

# GPS 信号强度
GPSSignalStrength = {
    0: "Weak",
    1: "Normal",
    2: "Strong",
}

# Gsensor 模块
GsensorModule = {
    0: "UnExist",
    1: "InsideMode",
    2: "OutsideMode",
}

# Platform 当前平台
CurPlat = {
    0: "WVS",
    1: "EHome",
    2: "PushMode",
}

# Platform 登陆状态
LoginStatus = {
    0: "True",
    1: "False",
}

# Platform WVS异常信息
WVSexceptionInfo = {
    0: "ConnectServerFailed",
    1: "Registering",
    2: "UserPasswordError",
    3: "RegisterOverTime",
    4: "HeartBeatOverTime",
    5: "RegisterSuccessed",
}

# Platform IVMS异常信息
iVMSExceptionInfo = {
    0: "UnRegister",
    1: "Registering",
    2: "RegisterError",
    3: "RegisterOverTime",
    4: "RegisterInterruptWithLongTimeNoHeartBeat",
    5: "Registeragain",
    6: "NumberOfRegisteredDeviceHasExceededTheLimitedNumber",
    7: "NumberOfRegisteredChannelHasExceededTheLimitedNumber",
    8: "NoConfigurationInWEBManagementCenter",
    9: "CommunicationFailedBetweenCMSAndWEB",
    10: "UnknownErrorLogin",
    11: "RegisterSuccessed",
}

# Platform PushMode异常信息
PushModeExceptionInfo = {
    0: "UnRegister",
    1: "Registering",
    2: "DuplicateRegister",
    3: "RegisterLinkFailed",
    4: "ServerIPChanged",
    5: "RegisterSuccessed",
    6: "UserLogout",
    7: "HeartBeatOverTime",
}

# TPS命令
TPSCMD = {
    1: "Enter",
    2: "Leave",
    3: "Congestion"
}

# 车道状态
LaneState = {
    1: "None",
    2: "NnImpeded",
    3: "Congestion",
    4: "BlockUp"
}

# 录像类型映射表(搜索条件)
record_type_map_for_search = {
    'All': 0xff,  # 全部
    'Schedule': 0,  # 定时录像
    'Motion Detect': 1,  # 移动侦测
    'Alarm': 2,  # 报警触发
    'Alarm|Motion': 3,  # 报警触发或移动侦测
    'Alarm&Motion': 4,  # 报警触发和移动侦测
    'Command': 5,  # 命令触发录像
    'Manual': 6,  # 手动录像
    'VCA Alarm': 7,  # 智能报警
    'PIR Alarm': 10,  # PIR报警
    'WIRELESS Alarm': 11,  # 无线报警
    'CALLHELP Alarm': 12,  # 呼救报警
    'PIR|WIRELESS|CALLHELP Alarm': 13,  # PIR|无线|呼救报警
    'Intelligent Transportation': 14,  # 智能交通事件
    'Line Detection': 15,  # 越界侦测
    'Field Detectuin': 16,  # 区域入侵
    'Audio Exception': 17,  # 声音异常
    'Scenechange Detection': 18,  # 场景变更侦测
    'Intelligent Detection': 19,  # 智能侦测
    'Face Detection': 20,  # 人脸侦测
    'SignalAlarm': 21,  # 信号量
    'ReturnBack': 22,  # 回传
    'ReturnBackRecord': 23,  # 回迁录像
    'Cover': 24,  # 遮挡
    'EneterArea': 26,  # 进入区域侦测
    'LeaveArea': 27,  # 离开区域侦测
    'Hover': 28,  # 徘徊侦测
    'HighDensity': 29,  # 人员聚集侦测
    'FastMove': 30,  # 快速运动侦测
    'Park': 31,  # 停车侦测
    'Left': 32,  # 物品遗留侦测
    'Take': 33,  # 物品拿取侦测
    'Fire': 34,  # 火点检测
    'Vandalproof': 35,  # 防破坏检测
}

# 文件锁定类型映射表(搜索条件)
file_lock_map_for_search = {
    'All': 0xff,  # 所有文件(包括锁定和未锁定)
    'Unlock': 0,  # 未锁定文件
    'Lock': 1,  # 锁定文件
}

# 录像类型映射表(搜索结果)
record_type_map_for_result = {
    0: 'Schedule',  # 定时录像
    1: 'Motion Detect',  # 移动侦测
    2: 'Alarm',  # 报警触发
    3: 'Alarm|Motion',  # 报警触发或移动侦测
    4: 'Alarm&Motion',  # 报警触发和移动侦测
    5: 'Command',  # 命令触发录像
    6: 'Manual',  # 手动录像
    7: 'Vibration',  # 震动报警
    8: 'Environment',  # 环境报警
    9: 'VCA Alarm',  # 智能报警
    10: 'PIR Alarm',  # PIR报警
    11: 'WIRELESS Alarm',  # 无线报警
    12: 'CALLHELP Alarm',  # 呼救报警
    13: 'Motion|Alarm|PIR|WIRELESS|CALLHELP',  # 移动|报警输入|PIR|无线报警|呼救报警
    14: 'Intelligent Transportation',  # 智能交通事件
    15: 'Line Detection',  # 越界侦测
    16: 'Field Detectuin',  # 区域入侵
    17: 'Audio Exception',  # 声音异常
    18: 'Scenechange Detection',  # 场景变更侦测
    19: 'Intelligent Detection',  # 智能侦测
    20: 'Face Detection',  # 人脸侦测
}

# 流文件的录像类型
record_type_map_for_streamID = {
    0: 'Schedule',  # 定时录像
    1: 'Motion Detect',  # 移动侦测
    2: 'Alarm',  # 报警触发
    3: 'Alarm|Motion',  # 报警触发或移动侦测
    4: 'Alarm&Motion',  # 报警触发和移动侦测
    5: 'Command',  # 命令触发录像
    6: 'Manual',  # 手动录像
    7: 'Vibration',  # 震动报警
    8: 'Environment',  # 环境报警
    9: 'VCA Alarm',  # 智能报警
    10: 'PassbackRecord',  # 回传录像
}

# 文件锁定类型映射表(搜索结果)
file_lock_map_for_result = {
    0: 'Unlock',  # 未锁定文件
    1: 'Lock',  # 锁定文件
}

# 录像文件类型映射表
record_file_type_map = {
    'Normal Video': 0,  # 正常音视频录像
    'Picture': 1,  # 图片通道录像
    'ANR': 2,  # ANR通道录像
    'Draw Frame': 3,  # 抽帧通道录像
}

# 手动录像通道类型映射表
manual_record_channel_map = {
    'Analog': 0x00ff,  # 所有模拟通道
    'Digital': 0xff00,  # 所有数字通道
    'All': 0xffff,  # 所有模拟和数字通道
}

# 图片类型映射表(搜索条件)
picture_type_map = {
    'All': 0xff,  # 全部
    'Schedule': 0,  # 定时抓图
    'Motion Detect': 1,  # 移动侦测抓图
    'Alarm': 2,  # 报警抓图
    'Alarm|Motion': 3,  # 报警触发或移动侦测抓图
    'Alarm&Motion': 4,  # 报警触发和移动侦测抓图
    'Manual Capture': 6,  # 手动抓图
    'VCA Alarm': 9,  # 智能报警
    'PIR Alarm': 10,  # PIR报警
    'WIRELESS Alarm': 11,  # 无线报警
    'CALLHELP Alarm': 12,  # 呼救报警
    'Preview Capture': 0xa,  # 预览时截图
    'Detect Face Alarm': 0xd,  # 人脸检测报警
    'Traverse Plane Detection Alarm': 0xe,  # 越界侦测报警
    'Field Detection Alarm': 0xf,  # 区域入侵侦测
    'Scene Detection': 0x10,  # 场景变更侦测
    'Local Playback Capture': 0x11,  # 设备本地回放时截图
    'Intelligent Detection': 0x12,  # 智能侦测
    'Region Entrance Detection': 0x13,  # 进入区域侦测
    'Region Exit Detection': 0x14,  # 离开区域侦测
    'Loitering Detection': 0x15,  # 徘徊侦测
    'People Gather Detection': 0x16,  # 人员聚集侦测
    'Rapidmove Detection': 0x17,  # 快速运动侦测
    'Parking Detection': 0x18,  # 停车侦测
    'Unattended Baggage Detection': 0x19,  # 物品遗留侦测
    'Attended Baggage Detection': 0x1a,  # 物品拿取侦测
    'Fire Detection': 0x1e,  # 火点检测
    'Vandalproof Detection': 0x1f,  # 防破坏检测
    'Face Capture': 0x25,  # -人脸抓拍
    'Face Capture Modeling': 0x30,  # -人脸抓拍建模
    'FaceCaptureModeling': 0x30,  # -人脸抓拍建模
    'MixedTargetDetection': 0x31,  # -混合目标检测
    'HVTVehicleDetection': 0x1c,  # -混行检测
    'ANPR': 0x1b,  # -车牌侦测
    'FaceCapture': 0x25,  # 人脸抓拍
    'faceCapture': 0x25,  # 人脸抓拍
    'mixedTargetDetection': 0x31,  # 混合目标检测
    'vehicleDetection': 0x1b,  # 车牌侦测
    'aiop_detect_Area': 0x67,  # AI开发平台事件-区域目标异常状态检测
    'aiop_detect_LineCross': 0x67,  # AI开发平台事件-跨线目标检测
    'aiop_detect_CombinedRule': 0x67,  # AI开发平台事件-组合规则
    'aiop_detect_FullAnalyse': 0x67,  # AI开发平台事件-全分析规则
    'aiop_count_LineCross': 0x67,  # AI开发平台事件-跨线目标统计
    'aiop_count_Area': 0x67,  # AI开发平台事件-区域目标统计
    'aiop_detect_AreaOverlapRatio': 0x67,  # AI开发平台事件-区域交叠比异常检测
    'aiop_count_AreaOverlapRatio': 0x67,  # AI开发平台事件-区域交叠比统计
    'aiop_detect_RegionExceptionStatus': 0x67,  # AI开发平台事件-区域异常状态检测(分类模型)

}

# 图片类型后缀名映射表
pic_type_ext_map = {
    'Schedule': 'TIMING',  # 定时抓图
    'Motion Detect': 'MOTDEC',  # 移动侦测
    'Alarm': 'ALARMIN',  # 报警输入
    'WIRELESS Alarm': 'WIRELESS',  # 无线门磁
    'PIR Alarm': 'PIR',  # 人体感应
    'CALLHELP Alarm': 'CALLHELP',  # 呼救报警
    'Detect Face Alarm': 'FACEDETECT',  # 人脸侦测
    'Scene Detection': 'SCENECHANGE',  # 场景变更
    'Traverse Plane Detection Alarm': 'LINEDETECT',  # 越界侦测报警
    'Field Detection Alarm': 'INTRUDEDETECT',  # 区域入侵侦测
}

bool_map = {'True': True, 'False': False}

# 录像文件是否抽帧
record_file_draw_frame = {
    0: 'Not Draw Frame',  # 不抽帧录像
    1: 'Draw Frame',  # 抽帧录像
}

# 事件主类型
EVENT_MAIN_TYPE = {
    'Motion': 0,  # 移动侦测
    'Alarm_in': 1,  # 报警输入
    'VCA_Behavior': 2,  # 行为分析
    'Inquest': 3,  # 审讯事件
    'VCA_Detection': 4,  # 智能侦测
    'Trail_case': 4,  # 庭审事件
    'Pos_Video': 5,  # pos录像
    'Stream_info': 100,  # 流ID信息
    'All': 0xffff
}
reverse_EVENT_MAIN_TYPE = {val: key for key, val in list(EVENT_MAIN_TYPE.items())}

# 审讯事件次类型
EVENT_INQUEST_MINOR_TYPE = {
    'START_INFO': 0x1001,  # 审讯开始信息
    'STOP_INFO': 0x1002,  # 审讯停止信息
    'TAG_INFO': 0x1003,  # 重点标记信息
    'SEGMENT_INFO': 0x1004,  # 审讯片断状态信息
    'All': 0xffff
}

# 智能侦测次类型
EVENT_VCA_DETECTION_MINOR_TYPE = {
    'VCA_TRAVERSE_PLANE': 1,  # 越警侦测
    'FIELD_DETECTION': 0x02,  # 区域入侵侦测
    'AUDIO_INPUT_ALARM': 0x03,  # 音频输入异常
    'SOUND_INTENSITY_ALARM': 0x04,  # 声强突变侦测
    'FACE_DETECTION': 0x05,  # 人脸侦测
    'VIRTUAL_FOCUS_ALARM': 0x06,  # *虚焦侦测*/
    'SCENE_CHANGE_ALARM': 0x07,  # *场景变更侦测*/
    'All': 0xffffffff,  # 表示全部
}

# 行为分析次类型
EVENT_BEHAVIOR_MINOR_TYPE = {
    'TRAVERSE_PLANE': 0,  # 穿越警戒面
    'ENTER_AREA': 0x01,  # 目标进入区域,支持区域规则
    'EXIT_AREA': 0x02,  # 目标离开区域,支持区域规则
    'INTRUSION': 0x03,  # 周界入侵,支持区域规则
    'LOITER': 0x04,  # 徘徊,支持区域规则
    'LEFT_TAKE': 0x05,  # 物品遗留拿取,支持区域规则
    'PARKING': 0x06,  # 停车,支持区域规则
    'RUN': 0x07,  # 快速移动,支持区域规则
    'HIGH_DENSITY': 0x08,  # 区域内人员聚集,支持区域规则
    'STICK_UP': 0x09,  # 贴纸条,支持区域规则
    'INSTALL_SCANNER': 0x0a,  # 安装读卡器,支持区域规则
    'OPERATE_OVER_TIME': 0x0b,  # 操作超时
    'FACE_DETECT': 0x0c,  # 异常人脸
    'LEFT': 0x0d,  # 物品遗留
    'TAKE': 0x0e,  # 物品拿取
    'LEAVE_POSITION': 0x0f,  # 离岗事件
    'TRAIL_INFO': 16,  # 尾随
    'FALL_DOWN_INFO': 19,  # 倒地
    'OBJECT_PASTE': 20,  # 异物粘贴区域
    'FACE_CAPTURE_INFO': 21,  # 正常人脸
    'MULTI_FACES_INFO': 22,  # 多张人脸
    'AUDIO_ABNORMAL_INFO': 23,  # 声强突变
    'DETECT': 24,  # 智能侦测
    'All': 0xffff
}

# 流信息次类型
EVENT_STREAM_INFO_MINOR_TYPE = {
    'STREAM_ID': 0,  # 流ID
    'TIMING': 1,  # 定时录像
    'MOTION_DETECT': 2,  # 移动侦测
    'ALARM': 3,  # 报警录像
    'ALARM_OR_MOTION_DETECT': 4,  # 报警或移动侦测
    'ALARM_AND_MOTION_DETECT': 5,  # 报警和移动侦测
    'COMMAND_TRIGGER': 6,  # 命令触发
    'MANNUAL': 7,  # 手动录像
    'BACKUP_VOLUME': 8,  # 存档卷录像
    'All': 0xffff
}

EVENT_TRIAL_CASE_MINOR_TYPE = {
    'START_INFO': 0x1001,  # 庭审开始事件
    'STOP_INFO': 0x1002,  # 庭审结束事件
    'TAG_INFO': 0x1003,  # 庭审重点标注事件
    'SEGMENT_INFO': 0x1004,  # 庭审片段状态信息
    'JUDGE_CASE_INFO': 0x1005,  # 庭审案件信息
    'All': 0xffff
}

# 智能交通报警信息上传类型
alarm_upload_type = {
    'old_alarm_type': 0,
    'new_alarm_type': 1
}

# 报警上传方式
ALARM_UPLOAD_WAY = {
    'normal': 0,
    'variable_length': 1
}

# CVR上传报警信息回调结构体版本
CVR_UPLOAD_STRU = {
    'V30': 0,
    'V40': 1
}

# VQD报警上传类型类型
VQD_UPLAD_TYPE = {
    "normal": 0,
    "abnormal": 1
}

# 人脸侦测报警信息类型
FACE_ALARM_INFO = {
    "detect": 0,
    "facesnap": 1
}

# RegionClip区域剪裁使能
RegionClipEnable = {
    0: "True",
    1: "False",
}

reverse_RegionClipEnable = reverse(RegionClipEnable)

# EZVIZ接入使能
EZVIZAccessEnable = {
    0: "False",
    1: "True",
}

reverse_EZVIZAccessEnable = reverse(EZVIZAccessEnable)

# EZVIZ接入后的在线状态
DeviceStatus = {
    0: "Retain",
    1: "Online",
    2: "Offline"
}

reverse_DeviceStatus = reverse(DeviceStatus)

# EZVIZ是否允许重定向
AllowRedirect = {
    0: "Retain",
    1: "Not_allow",
    2: "Allow"
}

reverse_AllowRedirect = reverse(AllowRedirect)

# EZVIZ网络模式
NetMode = {
    0: "Meaningless",
    1: "Auto",
    2: "Wired_Network_Priority",
    3: "Wired_NetWork(default)",
    4: "Wireless_network",
}

reverse_NetMode = reverse(NetMode)

# 剪裁区域使能
RegionClipEnable = {
    0: "False",
    1: "True",
}
reverse_RegionClipEnable = reverse(RegionClipEnable)

# 码流类型
RegionStreamType = {
    "MainStream": 0,
    "SubStream": 1,
    "ThirdStream": 2,
}

# 当前检测区域类型
CurrentDetectiveRegion = {
    0: "Polygon",
    1: "Inspection line",
}
reverse_CurrentDetectiveRegion = reverse(CurrentDetectiveRegion)

# 目标检测类型
DetecteType = {
    0: "auto",
    1: "head",
    2: "head&shoulder",
}
reverse_DetecteType = reverse(DetecteType)

alarm_type = {
    0: 'Always open',
    1: 'Always close'
}
reverse_alarm_type = reverse(alarm_type)

alarm_in_handle = {
    0: 'No handle',
    1: 'Handle'
}
reverse_alarm_in_handle = reverse(alarm_in_handle)

alarm_in_input_type = {
    0: 'SwitchingMode',
    1: 'PulseMode'
}
reverse_alarm_in_input_type = reverse(alarm_in_input_type)

enable_map = {
    0: False,
    1: True
}
reverse_enable_map = {}
for key in list(enable_map.keys()):
    reverse_enable_map[enable_map[key]] = key

# 输出信号状态维持时间
alarm_out_delay = {
    0: '5s',
    1: '10s',
    2: '30s',
    3: '1min',
    4: '2min',
    5: '5min',
    6: '10min',
    7: 'manual',
    8: '1s',
    0xff: 'unlimited'
}
reverse_alarm_out_delay = {}
for key in list(alarm_out_delay.keys()):
    reverse_alarm_out_delay[alarm_out_delay[key]] = key

# 异常信息处理方式
exception_dict = {
    'hdd full': 0,
    'hdd error': 1,
    'network broken': 2,
    'ip conflict': 3,
    'illegal access': 4,
    'video i/o standard mismatch': 5,
    'video signal exception': 6,
    'recording exception': 7,
    'raid exception': 8,
    'recording resolution does not match with which of front-end camera': 9,
    'overspeed driving(car special)': 10,
    'hotspare exception(n+1)': 11,
    'temperature exception': 12,
    'sub sys exception': 13,
    'fun exception': 14
}
reverse_exception_dict = {}
for key in list(exception_dict.keys()):
    reverse_exception_dict[exception_dict[key]] = key

# 上传报警信息类型映射表
AlarmInfoType_map = {
    0: 'Signal Alarm',  # 信号量报警
    1: 'Hard Disk Full',  # 硬盘满
    2: 'Video Signal Loss',  # 信号丢失
    3: 'Motion Detection',  # 移动侦测
    4: 'Hard Disk Unformatted',  # 硬盘未格式化
    5: 'Hard Disk Error',  # 读写硬盘出错
    6: 'Video Tampering',  # 遮挡报警
    7: 'Video I/O Standard Mismatch',  # 制式不匹配
    8: 'Illegal Access',  # 非法访问
    9: 'Video Signal Abnormal',  # 视频信号异常
    10: 'Recording Abnormal',  # 录像/抓图异常
    11: 'Intelligent Scene Changed',  # 智能场景变化
    12: 'Raid Abnormal',  # 阵列异常
    13: 'Camera/Recording Resolution mismatch',  # 前端/录像分辨率不匹配
    15: 'Intelligent Detection',  # 智能侦测
}

# 可视对讲报警信息类型
video_intercom_AlarmInfoType_map = {
    1: 'defence area alarm',  # 防区报警
    2: 'defend tear alarm',  # 防拆报警
    3: 'hijack alarm',  # 劫持报警
    4: 'password unlocked alarm',  # 多次密码开锁失败报警
    5: 'door close',  # 门没开
    6: 'door open',  # 门没关
    7: 'SOS',
    8: 'intercom calls',  # 通话对讲
    9: 'smartlocker hijacking fingerprint alarm',  # 智能锁劫持指纹报警
    10: 'smartlocker hijacking password alarm',  # 智能锁劫持密码报警
    11: 'smartlocker prised off door alarm',  # 智能锁撬门报警
    12: 'smartlocker locked alarm',  # 智能锁门锁锁定报警
    13: 'smartlocker low battery alarm',  # 智能锁电量不足报警
}

# 可视对讲机防区类型
# 在头文件中，此定义没有使用，使用的是DETECTOR_TYPE，重新定义detector_type
video_intercom_zone_type = {
    1: "smoke",  # 烟感
    2: "gas",  # 煤气
    3: "infrared",  # 红外
    4: "magnetic",  # 门磁
    5: "manual",  # 手动
}

detector_type = {
    0: 'panic_button',  # 紧急开关
    1: 'magnetic_contact',  # 门磁开关
    2: 'smoke_detector',  # 烟感探测器
    3: 'active_infrared_detector',  # 主动红外探测器
    4: 'passive_infrared_detector',  # 被动红外探测器
    5: 'glass_break_detector',  # 玻璃破碎探测器
    6: 'vibration_detector',  # 震动探测器
    7: 'dual_technology_pir_detector',  # 双鉴移动探测器
    8: 'triple_technology_pir_detector',  # 三技术探测器
    9: 'humidity_detector',  # 湿度探测器
    10: 'temperature_detector',  # 温感探测器
    11: 'combustible_gas_detector',  # 可燃气体探测器
    12: 'dynamic_switch',  # 随动开关
    13: 'control_switch',  # 控制开关
    14: 'smart_lock',  # 智能锁
    0xffff: 'other_detector'  # 其他探测器
}

# 可视对讲事件信息类型
video_intercom_event_type = {
    1: "unlock record",  # 开锁记录
    2: "notice return receipt",  # 公告信息阅读回执
}

# 开锁类型
video_intercom_unlock_type = {
    1: "password",  # 密码开锁
    2: "hijacking",  # 劫持开锁
    3: "card",  # 刷卡开锁
    4: "householder",  # 户主开锁
    5: "center platform",  # 中心平台开锁
}

# 门禁主机报警主类型
ACS_Major = {
    0x1: 'MAJOR_ALARM',  # 报警
    0x2: 'MAJOR_EXCEPTION',  # 异常
    0x3: 'MAJOR_OPERATION',  # 操作
    0x5: 'MAJOR_EVENT',  # 事件
}

# 门禁主机报警次类型
ACS_Minor_Alarm = {
    0x400: 'MINOR_ALARMIN_SHORT_CIRCUIT',  # 防区短路报警
    0x401: 'MINOR_ALARMIN_BROKEN_CIRCUIT',  # 防区断路报警
    0x402: 'MINOR_ALARMIN_EXCEPTION',  # 防区异常报警
    0x403: 'MINOR_ALARMIN_RESUME',  # 防区报警恢复
    0x404: 'MINOR_HOST_DESMANTLE_ALARM',  # 防区防拆报警
    0x405: 'MINOR_HOST_DESMANTLE_RESUME',  # 防区防拆恢复
    0x406: 'MINOR_CARD_READER_DESMANTLE_ALARM',  # 读卡器防拆报警
    0x407: 'MINOR_CARD_READER_DESMANTLE_RESUME',  # 读卡器防拆恢复
    0x408: 'MINOR_CASE_SENSOR_ALARM',  # 事件输入报警
    0x409: 'MINOR_CASE_SENSOR_RESUME',  # 事件输入恢复
    0x40a: 'MINOR_STRESS_ALARM',  # 胁迫报警
    0x40b: 'MINOR_OFFLINE_ECENT_NEARLY_FULL',  # 离线事件满90%报警
    0x40c: 'MINOR_CARD_MAX_AUTHENTICATE_FAIL',  # 卡号认证失败超次报警
    0x40d: 'MINOR_SD_CARD_FULL',  # SD卡存储满报警
    0x40e: 'define MINOR_LINKAGE_CAPTURE_PIC',  # 联动抓拍事件报警
}

# 门禁主机报警次类型
ACS_Minor_Exception = {
    0x27: 'MINOR_NET_BROKEN',  # 网络断开
    0x3a: 'MINOR_RS485_DEVICE_ABNORMAL',  # RS485连接状态异常
    0x3b: 'MINOR_RS485_DEVICE_REVERT',  # RS485连接状态异常恢复
    0x400: 'MINOR_DEV_POWER_ON',  # 设备上电启动
    0x401: 'MINOR_DEV_POWER_OFF',  # 设备掉电关闭
    0x402: 'MINOR_WATCH_DOG_RESET',  # 看门狗复位
    0x403: 'MINOR_LOW_BATTERY',  # 蓄电池电压低
    0x404: 'MINOR_BATTERY_RESUME',  # 蓄电池电压恢复正常
    0x405: 'MINOR_AC_OFF',  # 交流电断电
    0x406: 'MINOR_AC_RESUME',  # 交流电恢复
    0x407: 'MINOR_NET_RESUME',  # 网络恢复
    0x408: 'MINOR_FLASH_ABNORMAL',  # FLASH读写异常
    0x409: 'MINOR_CARD_READER_OFFLINE',  # 读卡器掉线
    0x40a: 'MINOR_CARD_READER_RESUME',  # 读卡器掉线恢复
    0x40b: 'MINOR_INDICATOR_LIGHT_OFF',  # 指示灯关闭
    0x40c: 'MINOR_INDICATOR_LIGHT_RESUM',  # 指示灯恢复
}

# 门禁主机报警次类型
ACS_Minor_Operation = {
    0x5a: 'MINOR_LOCAL_UPGRADE',  # 本地升级
    0x70: 'MINOR_REMOTE_LOGIN',  # 远程登录
    0x71: 'MINOR_REMOTE_LOGOUT',  # 远程注销登陆
    0x79: 'MINOR_REMOTE_ARM',  # 远程布防
    0x7a: 'MINOR_REMOTE_DISARM',  # 远程撤防
    0x7b: 'MINOR_REMOTE_REBOOT',  # 远程重启
    0x7e: 'MINOR_REMOTE_UPGRADE',  # 远程升级
    0x86: 'MINOR_REMOTE_CFGFILE_OUTPUT',  # 远程导出配置文件
    0x87: 'MINOR_REMOTE_CFGFILE_INTPUT',  # 远程导入配置文件
    0xd6: 'MINOR_REMOTE_ALARMOUT_OPEN_MAN',  # 远程手动开启报警输出
    0xd7: 'MINOR_REMOTE_ALARMOUT_CLOSE_MAN',  # 远程手动关闭报警输出
    0x400: 'MINOR_REMOTE_OPEN_DOOR',  # 远程开门
    0x401: 'MINOR_REMOTE_CLOSE_DOOR',  # 远程关门
    0x402: 'MINOR_REMOTE_ALWAYS_OPEN',  # 远程常开
    0x403: 'MINOR_REMOTE_ALWAYS_CLOSE',  # 远程常关
    0x404: 'MINOR_REMOTE_CHECK_TIME',  # 远程手动校时
    0x405: 'MINOR_NTP_CHECK_TIME',  # NTP自动校时
    0x406: 'MINOR_REMOTE_CLEAR_CARD',  # 远程清空卡号
    0x407: 'MINOR_REMOTE_RESTORE_CFG',  # 远程恢复默认参数
    0x408: 'MINOR_ALARMIN_ARM',  # 防区布防
    0x409: 'MINOR_ALARMIN_DISARM',  # 防区撤防
    0x40a: 'MINOR_LOCAL_RESTORE_CFG',  # 本地恢复默认参数
    0x40b: 'MINOR_REMOTE_CAPTURE_PIC',  # 远程抓拍
}

# 门禁主机报警次类型
ACS_Minor_Event = {
    0x01: 'MINOR_LEGAL_CARD_PASS',  # 合法卡认证通过
    0x02: 'MINOR_CARD_AND_PSW_PASS',  # 刷卡加密码认证通过
    0x03: 'MINOR_CARD_AND_PSW_FAIL',  # 刷卡加密码认证失败
    0x04: 'MINOR_CARD_AND_PSW_TIMEOUT',  # 数卡加密码认证超时
    0x05: 'MINOR_CARD_AND_PSW_OVER_TIME',  # 刷卡加密码超次
    0x06: 'MINOR_CARD_NO_RIGHT',  # 未分配权限
    0x07: 'MINOR_CARD_INVALID_PERIOD',  # 无效时段
    0x08: 'MINOR_CARD_OUT_OF_DATE',  # 卡号过期
    0x09: 'MINOR_INVALID_CARD',  # 无此卡号
    0x0a: 'MINOR_ANTI_SNEAK_FAIL',  # 反潜回认证失败
    0x0b: 'MINOR_INTERLOCK_DOOR_NOT_CLOSE',  # 互锁门未关闭
    0x0c: 'MINOR_NOT_BELONG_MULTI_GROUP',  # 卡不属于多重认证群组
    0x0d: 'MINOR_INVALID_MULTI_VERIFY_PERIOD',  # 卡不在多重认证时间段内
    0x0e: 'MINOR_MULTI_VERIFY_SUPER_RIGHT_FAIL',  # 多重认证模式超级权限认证失败
    0x0f: 'MINOR_MULTI_VERIFY_REMOTE_RIGHT_FAIL',  # 多重认证模式远程认证失败
    0x10: 'MINOR_MULTI_VERIFY_SUCCESS',  # 多重认证成功
    0x11: 'MINOR_LEADER_CARD_OPEN_BEGIN',  # 首卡开门开始
    0x12: 'MINOR_LEADER_CARD_OPEN_END',  # 首卡开门结束
    0x13: 'MINOR_ALWAYS_OPEN_BEGIN',  # 常开状态开始
    0x14: 'MINOR_ALWAYS_OPEN_END',  # 常开状态结束
    0x15: 'MINOR_LOCK_OPEN',  # 门锁打开
    0x16: 'MINOR_LOCK_CLOSE',  # 门锁关闭
    0x17: 'MINOR_DOOR_BUTTON_PRESS',  # 开门按钮打开
    0x18: 'MINOR_DOOR_BUTTON_RELEASE',  # 开门按钮放开
    0x19: 'MINOR_DOOR_OPEN_NORMAL',  # 正常开门（门磁）
    0x1a: 'MINOR_DOOR_CLOSE_NORMAL',  # 正常关门（门磁）
    0x1b: 'MINOR_DOOR_OPEN_ABNORMAL',  # 门异常打开（门磁）
    0x1c: 'MINOR_DOOR_OPEN_TIMEOUT',  # 门打开超时（门磁）
    0x1d: 'MINOR_ALARMOUT_ON',  # 报警输出打开
    0x1e: 'MINOR_ALARMOUT_OFF',  # 报警输出关闭
    0x1f: 'MINOR_ALWAYS_CLOSE_BEGIN',  # 常关状态开始
    0x20: 'MINOR_ALWAYS_CLOSE_END',  # 常关状态结束
    0x21: 'MINOR_MULTI_VERIFY_NEED_REMOTE_OPEN',  # 多重多重认证需要远程开门
    0x22: 'MINOR_MULTI_VERIFY_SUPERPASSWD_VERIFY_SUCCESS',  # 多重认证超级密码认证成功事件
    0x23: 'MINOR_MULTI_VERIFY_REPEAT_VERIFY',  # 多重认证重复认证事件
    0x24: 'MINOR_MULTI_VERIFY_TIMEOUT',  # 多重认证超时认证事件
    0x25: 'MINOR_DOORBELL_RINGING',  # 门铃响
    0x26: 'MINOR_FINGERPRINT_COMPARE_PASS',  # 指纹比对通过
    0x27: 'MINOR_FINGERPRINT_COMPARE_FAIL',  # 指纹比对失败
    0x28: 'MINOR_CARD_FINGERPRINT_VERIFY_PASS',  # 刷卡加指纹认证通过
    0x29: 'MINOR_CARD_FINGERPRINT_VERIFY_FAIL',  # 刷卡加指纹认证失败
    0x2a: 'MINOR_CARD_FINGERPRINT_VERIFY_TIMEOUT',  # 刷卡加指纹认证超时
    0x2b: 'MINOR_CARD_FINGERPRINT_PASSWD_VERIFY_PASS',  # 刷卡加指纹加密码认证通过
    0x2c: 'MINOR_CARD_FINGERPRINT_PASSWD_VERIFY_FAIL',  # 刷卡加指纹加密码认证失败
    0x2d: 'MINOR_CARD_FINGERPRINT_PASSWD_VERIFY_TIMEOUT',  # 刷卡加指纹加密码认证超时
    0x2e: 'MINOR_FINGERPRINT_PASSWD_VERIFY_PASS',  # 指纹加密码认证通过
    0x2f: 'MINOR_FINGERPRINT_PASSWD_VERIFY_FAIL',  # 指纹加密码认证失败
    0x30: 'MINOR_FINGERPRINT_PASSWD_VERIFY_TIMEOUT',  # 指纹加密码认证超时
    0x31: 'MINOR_FINGERPRINT_INEXISTENCE',  # 指纹不存在
}

# 门禁主机卡类型
ACS_CardType = {
    0: 'Invalid',  # 无效卡
    1: 'Common',  # 普通卡
    2: 'Disabled',  # 残疾人卡
    3: 'Black_List',  # 黑名单卡
    4: 'Patrol',  # 巡更卡
    5: 'Stress',  # 胁迫卡
    6: 'Super',  # 超级卡
    7: 'Guest',  # 来宾卡
}

# 校正模式
CorrectMode = {
    0: "Software_Correction",
    1: "Card_Correction"
}

reverse_CorrectMode = reverse(CorrectMode)

# 安装类型
MountType = {
    0: "Ceiling",
    1: "Desk",
    2: "Wall",
}

reverse_MountType = reverse(MountType)

# 码流输出模式
StreamMode = {
    1: "FISHEYE_STREAM_MODE_FISHEYE",
    2: "FISHEYE_STREAM_MODE_PTZ",
    3: "FISHEYE_STREAM_MODE_PANORAMA",
}

reverse_StreamMode = reverse(StreamMode)

# 实时输出
RealTimeOutput = {
    0: "Fisheye_And_Panorama_MainStream",
    1: "Fisheye_Or_4PTZ",
    2: "Fisheye_MainStream_And_Fisheye_SubStream_And_3PTZ",
    3: "Panorama_MainStream_And_Panorama_SubStream",
    4: "4PTZ",
    5: "Fisheye"
}

reverse_RealTimeOutput = reverse(RealTimeOutput)

# 与字典RealTimeOutput形成映射
FisheyeModeDic = {
    "mode1": 0,
    "mode2": 1,
    "mode3": 2,
    "mode4": 3,
    "mode5": 4,
    "mode6": 5,
}

# 私有多播搜索(SADP)
EnablePrivateMulticastDiscovery = {
    0: "default",
    1: "enable",
    2: "disable",
}

reverse_EnablePrivateMulticastDiscovery = reverse(
    EnablePrivateMulticastDiscovery)

# Onvif多播搜索(SADP)
EnableOnvifMulticastDiscovery = {
    0: "default",
    1: "enable",
    2: "disable",
}

reverse_EnableOnvifMulticastDiscovery = reverse(EnableOnvifMulticastDiscovery)

AlarmEndMark = {
    0: "Remain",
    1: "End",
}

reverse_AlarmEndMark = reverse(AlarmEndMark)

# 是否带口罩
FaceMask = {
    0: 'unknown',  # 表示“未知”（算法不支持）,
    1: 'no',  # – 不戴,
    2: 'yes',  # –戴普通眼镜,
    3: 'Sunglasses',  # –戴墨镜,
    0xff: 'unsupport'  # -算法支持，但是没有识别出来
}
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
    1: 'no',
    2: 'yes'
}

# 是否微笑
Smile = {
    0: 'unsupport',  # 不支持
    1: 'no',
    2: 'yes',
    0xff: 'unknow'  # 未知,算法支持未检出
}

# 表情
FaceExpression = {
    0: 'unsupport',  # 不支持
    1: 'surprised',  # 表示惊讶
    2: 'panic',  # 表示害怕
    3: 'disgusted',  # 厌恶
    4: 'happy',  # 高兴
    5: 'sad',  # 难过
    6: 'angry',  # 愤怒
    7: 'poker-faced',  # 中性
    0xfe: 'all',
    0xff: 'unknow'  # 未知,算法支持未检出
}

# 人种
Race = {
    0: 'unsupport',  # 不支持
    1: 'asians',  # 亚洲人
    2: 'black',  # 黑人
    3: 'white',  # 白人
    0xff: 'unknow'  # 未知,算法支持未检出
}

# 胡子
Beard = {
    0: 'unsupport',  # 不支持
    1: 'no',
    2: 'yes',
    0xff: 'unknow'  # 未知,算法支持未检出
}

# 帽子
Hat = {
    0: 'unsupport',  # 不支持
    1: 'no',
    2: 'yes',
    0xff: 'unknow'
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

# new_reslution = {
#     "DCIF": "528*384",
#     "CIF": "352*288",
#     "QCIF": "176*144",
#     "4CIF": "704*576",
#     "2CIF": "704*288",
#     "QVGA": "320*240",
#     "QQVGA": "160*120",
#     "VGA": "640*480",
#     "UXGA": "1600*1200",
#     "SVGA": "800*600",
#     "HD720P": "1280*720",
#     "XVGA": "1280*960",
#     "HD900P": "1600*900",
#     "XGA": "1024*768",
#     "SXGA": "1280*1024",
#     "WD1": "960*576",
#     "1080i": "1920*1080",
#     "WXGA": "1440*900",
#     "HD_F": "1920*1080",
#     "HD_H": "1920*540",
#     "HD_Q": "960*540",
#     "WSXGA": "1680*1050",
#     "WXGA": "1360*768",
# }


FileType_Dict = {
    "Trial file": 0,
    "Court session": 1
}

NotBurn_Dict = {
    "Video and record": 0,
    "Video and not record": 1
}

enablenotburn = {
    0: True,
    1: False
}

NotBurn_Dict = {
    "Video and record": 0,
    "Video and not record": 1
}

# GPS数据获取方式：0- 自动，1- 手动
GpsDataMode = {
    0: 'Automatic',
    1: 'Manual'
}
reverse_GpsDataMode = {}

for key in list(GpsDataMode.keys()):
    reverse_GpsDataMode[GpsDataMode[key]] = key

# 经度：0- 东经，1- 西经
LongitudeType = {
    0: 'East_longitude',
    1: 'West_longitude'
}
reverse_LongitudeType = {}

for key in list(LongitudeType.keys()):
    reverse_LongitudeType[LongitudeType[key]] = key

# 纬度：0- 南纬，1- 北纬
LatitudeType = {
    0: 'south_LatitudeType',
    1: 'north_LatitudeType'
}
reverse_LatitudeType = {}

for key in list(LatitudeType.keys()):
    reverse_LatitudeType[LatitudeType[key]] = key

# 叠加车牌彩色图：0-不叠加车牌彩色图，1-叠加车牌彩色图
PlateOSD = {
    0: 'False',
    1: 'True'
}
reverse_PlateOSD = {}

for key in list(PlateOSD.keys()):
    reverse_PlateOSD[PlateOSD[key]] = key

# 传送近景JPEG图：0-不传送近景JPEG图，1-传送近景JPEG图
SendJPEG1 = {
    0: 'False',
    1: 'True'
}
reverse_SendJPEG1 = {}

for key in list(SendJPEG1.keys()):
    reverse_SendJPEG1[SendJPEG1[key]] = key

# 传送远景JPEG图：0-不传送远景JPEG图，1-传送远景JPEG图
SendJPEG2 = {
    0: 'False',
    1: 'True'
}
reverse_SendJPEG2 = {}

for key in list(SendJPEG2.keys()):
    reverse_SendJPEG2[SendJPEG2[key]] = key

# 识别模式
recog_mode_bit_mapping = {
    0: "back",
    1: "big_plate",  # Demo中默认开启
    2: "color",
    3: "agricultural",
    4: "fuzzy",
    5: "field_location",
    6: "field_recognition",
    7: "night"
}

reverse_recog_mode_bit_mapping = {}
for key in list(recog_mode_bit_mapping.keys()):
    reverse_recog_mode_bit_mapping[recog_mode_bit_mapping[key]] = key

bechoice_recog_modes = {
    "back": "front",
    "big_plate": "small_plate",
    "field_location": "frame_location",
    "field_recognition": "frame_recognition",
    "night": "day"
}

reverse_bechoice_recog_modes = {}
for key in list(bechoice_recog_modes.keys()):
    reverse_bechoice_recog_modes[bechoice_recog_modes[key]] = key

# 是否发送。用于字段bySendPRRaw、bySendBinImage
IsSend = {
    0: 'False',
    1: 'True'
}
reverse_IsSend = {}

for key in list(IsSend.keys()):
    reverse_IsSend[IsSend[key]] = key

# 是否使用LED控制（仅iDS-65xx支持）：0-否，1-是
UseLED = {
    0: 'False',
    1: 'True'
}
reverse_UseLED = {}

for key in list(UseLED.keys()):
    reverse_UseLED[UseLED[key]] = key

# 抓图方式
BurstMode = {
    0: 'alarm_input_trigger',
    1: 'mobile_detect_trigger',
    2: '232_trigger',
    3: '485_trigger',
    4: 'network_trigger'
}
reverse_BurstMode = {}
for key in list(BurstMode.keys()):
    reverse_BurstMode[BurstMode[key]] = key

# 是否保存到硬盘
SaveToHD = {
    0: 'False',
    1: 'True'
}
reverse_SaveToHD = {}

for key in list(SaveToHD.keys()):
    reverse_SaveToHD[SaveToHD[key]] = key

# 智能交通摄像机图像信息是否叠加
IsOverlay = {
    0: 'False',
    1: 'True'
}
reverse_IsOverlay = {}

for key in list(IsOverlay.keys()):
    reverse_IsOverlay[IsOverlay[key]] = key

# 支持能力
Support = {
    0: 'vca_tracking',
    1: '128channels_fetch_stream'
}
reverse_Support = {}

for key in list(Support.keys()):
    reverse_Support[Support[key]] = key

PipModeDict = {
    "0_picture": 0,  # 当前窗口无小画面
    "1_picture": 1,  # 当前窗口有1个小画面
    "2_pictures": 2,  # 当前窗口有2个小画面
    "3_pictures": 3,  # 当前窗口有3个小画面
    "5_pictures": 5,  # 当前窗口有5个小画面
    "7_pictures": 7,  # 当前窗口有7个小画面
    "8_pictures": 8,  # 当前窗口有8个小画面
    "9_pictures": 9,  # 当前窗口有9个小画面
    "close_preview_pictures": 255  # 当前窗口关闭预览画面
}
reverse_PipModeDict = reverse(PipModeDict)

PicshowModeDict = {
    "pip": 0,  # 画中画
    "picture_sharing": 1,  # 画面均分
    "picture_mosaic": 2,  # 画面拼接

}
reverse_PicshowModeDict = reverse(PicshowModeDict)

CurPicType = {
    'PicQuality': 0,  # 图片质量
    'PicSize': 1,  # 图片大小
}
reverse_CurPicType = reverse(CurPicType)

# OSD对齐方式
Alignment = {
    0: 'Adaptive',  # 自适应
    1: 'Right_alignment',  # 右对齐
    2: 'Left_alignment',  # 左对齐
}
reverse_Alignment = reverse(Alignment)

# OSD颜色模式, 默认为Auto(黑白)
OSDColorType = {
    0: 'Auto',  # 黑白
    1: 'Custom',  # 自定义(颜色见struOsdColor)
}
reverse_OSDColorType = reverse(OSDColorType)

# 镜头焦距类型
LensType = {
    0: 'Unknow',
    1: '8mm',
    2: '12mm',
    3: '16mm',
    4: '25mm',
    5: '35mm',
    6: '50mm',
    7: '4mm',
    8: '6mm',
    9: '2.0mm',
    10: '2.8mm',
}
reverse_LensType = reverse(LensType)

# 架设高度单位
SetupHeightUnit = {
    0: 'm',
    1: 'cm',
}
reverse_SetupHeightUnit = reverse(SetupHeightUnit)

# 架设方式
ErectMethod = {
    0: 'FrontMount',
    1: 'SideMount',
}
reverse_ErectMethod = reverse(ErectMethod)

# 摄像机安装视野角度
CameraViewAngle = {
    0: 'Vertical',
    1: 'Incline',
}
reverse_CameraViewAngle = reverse(CameraViewAngle)

# 硬盘存储模式
hd_storagemode_map = {
    "Group": 0,  # 盘组
    "Quota": 1,  # 配额
    "Drawing": 2  # 抽帧
}
reverse_hd_storagemode_map = {}
for key in list(hd_storagemode_map.keys()):
    reverse_hd_storagemode_map[hd_storagemode_map[key]] = key

#
RecycleRecord_map = {
    'yes': 1,
    'no': 0,
}
reverse_RecycleRecord_map = {}
for key in list(RecycleRecord_map.keys()):
    reverse_RecycleRecord_map[RecycleRecord_map[key]] = key

# 零通道状态
eSATAminisasUsage_map = {
    "backup": 0,  # 备份
    "recorder": 1,  # 录像
}
reverse_eSATAminisasUsage_map = {}
for key in list(eSATAminisasUsage_map.keys()):
    reverse_eSATAminisasUsage_map[eSATAminisasUsage_map[key]] = key

# 通道录像状态
Recordstatus_map = {
    0: "No_Recorder",  # 不在录像
    1: "Recorder",  # 在录像
    2: "Free",  # 空闲
    3: "No_Link",  # 无连接
    4: "No_Video",  # 无输入视频
    5: "No_Load",  # 未加载
    6: "Archiving",  # 存档中
    7: "Rec_Backing",  # 回传中
    8: "User_Error",  # 用户名或密码错
    9: "No_Validation",  # 未验证
    10: "Archiving_and_Recordering",  # 存档中和录像中
    11: "Backing_and_Recordering",  # 录像回传中和录像中
}

DigitalChanState = {
    1: "Connected",  # 已连接
    2: "Connecting",  # 正在连接
    3: "Band width exceed",  # 超过系统带宽
    4: "Domain error",  # 域名错误
    5: "Channel error",  # 通道号错误
    6: "Account error",  # 用户名或密码错误
    7: "Stream type not support",  # 流类型不支持
    8: "Conflict with DVR",  # 和设备IP地址冲突
    9: "Conflict with IPC",  # 和IPC IP地址冲突
    10: "Network unreachbale",  # 网络不可达
    11: "IPC not exist",  # IP通道未接入
    12: "IPC Exception",  # IP通道异常
    13: "Other error",  # 其他错误
    14: "Resolution not support",  # IPC分辨率不支持
    15: "IPC_LAN_ERR",  # IPC语言与NVR语言不匹配
    16: "USER_LOCKED",  # 用户被锁定
    17: "NOT_ACTIVATED",  # 设备未激活
    18: "USER_NOT_EXIST",  # 用户不存在
    19: "IPC_UNREGISTERED",  # IP通道对应设备未注册(GB28181协议接入)
}

# 图片命令规则类型(是否启用FTP_PicNamePrefix)
PicNameRuleType = {
    0: 'False',  # 不启用
    1: 'True'  # 启用
}
reverse_PicNameRuleType = {}
for key in list(PicNameRuleType.keys()):
    reverse_PicNameRuleType[PicNameRuleType[key]] = key

LatitudeTypes = {
    0: "north_latitude",
    1: "south_latitude",
}

reverse_LatitudeTypes = {}
for key in list(LatitudeTypes.keys()):
    reverse_LatitudeTypes[LatitudeTypes[key]] = key

LongitudeTypes = {
    0: "east_longitude",
    1: "west_longitude",
}

reverse_LongitudeTypes = {}
for key in list(LongitudeTypes.keys()):
    reverse_LongitudeTypes[LongitudeTypes[key]] = key

SensorType = {
    0: "CCD",
    1: "CMOS",
}

reverse_SensorType = {}
for key in list(SensorType.keys()):
    reverse_SensorType[SensorType[key]] = key

SVCLevel = {
    0: "no",
    1: "half",
    2: "three_quarter",
}

reverse_SVCLevel = {}
for key in list(SVCLevel.keys()):
    reverse_SVCLevel[SVCLevel[key]] = key

# 奇偶校验映射表
parity_map = {
    0: 'none',  # 无校验
    1: 'odd',  # 奇校验
    2: 'even',  # 偶校验
}
reverse_parity_map = {val: key for key, val in list(parity_map.items())}

# 波特率映射表
baud_rate_map = {
    0: '50',
    1: '75',
    2: '110',
    3: '150',
    4: '300',
    5: '600',
    6: '1200',
    7: '2400',
    8: '4800',
    9: '9600',
    10: '19200',
    11: '38400',
    12: '57600',
    13: '76800',
    14: '115200',
}
reverse_baud_rate_map = {val: key for key, val in list(baud_rate_map.items())}

# from _VCAconfig
# 参数关键字
behavior_paramkey_map = {
    "object_detect_sensitive": 1,  # 目标检测灵敏度
    "background_update_rate": 2,  # 背景更新速度
    "object_min_size": 5,  # 目标最小尺寸
    "object_generate_suppress": 6,  # 目标生成干扰抑制
    "enable_illumination_suppress": 11,  # 启用光照变化抑制
    "human_generate_rate": 50,  # 目标生成速度
    "detect_sensive": 51,  # 检测灵敏度
    "enable_anti_overlap": 65578,  # 启用抗遮挡功能
    "stop_tracking": 65590,  # 目标静止后停止跟踪时间
}
reverse_behavior_paramkey_map = {
    val: key for key, val in list(behavior_paramkey_map.items())}

# from _VCAconfig
# 样本线类型
# 原字典名为LINE_MODE，与header中变量重名
Line_Mode = {
    "HEIGHT": 1,  # 高度样本线
    "LENGTH": 0,  # 长度样本线
}
reverse_Line_Mode = {val: key for key, val in list(Line_Mode.items())}

# from _VCAconfig
# 尺寸规则策略
Strategy_map = {
    "Disable": 0,  # 不启用
    "Height and Width": 1,  # 高度和宽度
    "Area": 2,  # 面积
}
reverse_Strategy_map = {val: key for key, val in list(Strategy_map.items())}

# from _VCAconfig
# 规则的触发方式
TriggerMode_map = {
    "Disable": 0,  # 不启用
    "Locus_of_point": 1,  # 轨迹点
    "Target_area": 2,  # 目标面积
}
reverse_TriggerMode_map = {val: key for key, val in list(TriggerMode_map.items())}

# from _VCAconfig
# 触发点
TriggerPoint_map = {
    "Up": 0,  # 上
    "Middle": 1,  # 中
    "Down": 2,  # 下
}
reverse_TriggerPoint_map = {val: key for key, val in list(TriggerPoint_map.items())}

# 数据位映射表
data_bit_map = {
    0: '5bits',
    1: '6bits',
    2: '7bits',
    3: '8bits',
}
reverse_data_bit_map = {val: key for key, val in list(data_bit_map.items())}

# 停止位映射表
stop_bit_map = {
    0: '1bits',
    1: '2bits',
}
reverse_stop_bit_map = {val: key for key, val in list(stop_bit_map.items())}

# 流控映射表
flow_control_map = {
    0: 'none',  # 无流控
    1: 'software',  # 软流控
    2: 'hardware',  # 硬流控
}
reverse_flow_control_map = {val: key for key, val in list(flow_control_map.items())}

# RS232工作模式映射表
rs232_work_mode_map = {
    0: 'narrowband transmission',  # 窄带传输(232串口用于PPP拨号)
    1: 'control center',  # 控制台(232串口用于参数控制)
    2: 'transparent channel',  # 透明通道
    3: 'ptz',  # PTZ模式（审讯温湿度传感器）
    4: 'alarm box',  # 报警盒模式
}
reverse_rs232_work_mode_map = {
    val: key for key, val in list(rs232_work_mode_map.items())}

# 云台控制命令映射表
ptz_command_map = {
    'LIGHT_PWRON': 2,  # 接通灯光电源
    'WIPER_PWRON': 3,  # 接通雨刷开关
    'FAN_PWRON': 4,  # 接通风扇开关
    'HEATER_PWRON': 5,  # 接通加热器开关
    'AUX_PWRON1': 6,  # 接通辅助设备开关
    'AUX_PWRON2': 7,  # 接通辅助设备开关
    'ZOOM_IN': 11,  # 焦距以速度SS变大(倍率变大)
    'ZOOM_OUT': 12,  # 焦距以速度SS变小(倍率变小)
    'FOCUS_NEAR': 13,  # 焦点以速度SS前调
    'FOCUS_FAR': 14,  # 焦点以速度SS后调
    'IRIS_OPEN': 15,  # 光圈以速度SS扩大
    'IRIS_CLOSE': 16,  # 光圈以速度SS缩小
    'TILT_UP': 21,  # 云台以SS的速度上仰
    'TILT_DOWN': 22,  # 云台以SS的速度下俯
    'PAN_LEFT': 23,  # 云台以SS的速度左转
    'PAN_RIGHT': 24,  # 云台以SS的速度右转
    'UP_LEFT': 25,  # 云台以SS的速度上仰和左转
    'UP_RIGHT': 26,  # 云台以SS的速度上仰和右转
    'DOWN_LEFT': 27,  # 云台以SS的速度下俯和左转
    'DOWN_RIGHT': 28,  # 云台以SS的速度下俯和右转
    'PAN_AUTO': 29,  # 云台以SS的速度左右自动扫描
}

# 云台预置点命令映射表
preset_command_map = {
    'SET_PRESET': 8,  # 设置预置点
    'CLE_PRESET': 9,  # 清除预置点
    'GOTO_PRESET': 39,  # 快球转到预置点
}

# 云台巡航命令映射表
cruise_command_map = {
    'FILL_PRE_SEQ': 30,  # 将预置点加入巡航序列
    'SET_SEQ_DWELL': 31,  # 设置巡航点停顿时间
    'SET_SEQ_SPEED': 32,  # 设置巡航速度
    'CLE_PRE_SEQ': 33,  # 将预置点从巡航序列中删除
    'RUN_SEQ': 37,  # 开始巡航
    'STOP_SEQ': 38,  # 停止巡航
}

# 云台轨迹命令映射表
track_command_map = {
    'STA_MEM_CRUISE': 34,  # 开始记录轨迹
    'STO_MEM_CRUISE': 35,  # 停止记录轨迹
    'RUN_CRUISE': 36,  # 开始轨迹
    'STOP_CRUISE': 44,  # 停止轨迹
    'DELETE_CRUISE': 45,  # 删除单条轨迹
    'DELETE_ALL_CRUISE': 46,  # 删除所有轨迹
}

# 云台守望动作类型映射表
park_action_type_map = {
    0: 'auto scan',  # 自动扫描
    1: 'frame scan',  # 帧扫描
    2: 'random scan',  # 随机扫描
    3: 'patrol scan',  # 巡航扫描
    4: 'patten scan',  # 花样扫描
    5: 'preset',  # 预置点
    6: 'panorama scan',  # 全景扫描
    7: 'tilt scan',  # 垂直扫描
}
reverse_park_action_type_map = {
    val: key for key, val in list(park_action_type_map.items())}

t1_test_status = {
    1: "t1_test_Finish",
    2: "t1_test_Doing",
    3: "t1_test_Failed",
    4: "t1_test_Result",
    5: "t1_test_BuzzerConfirm",
    6: "t1_test_GetPcTime",
}

# 补光灯模式
Supplementlight_Mode = {
    0: 'timing',  # 定时
    1: 'start',  # 开启
    2: 'stop',  # 关闭
    3: 'auto',  # 自动（非光敏，算法画面识别）
}
reverse_Supplementlight_Mode = {
    val: key for key, val in list(Supplementlight_Mode.items())}

# 红外球机配置-控制模式
IrControlMode = {
    0: 'Auto',
    1: 'Manual'
}
reverse_IrControlMode = reverse(IrControlMode)

# 红外触发方式
IrTrigMode = {
    0: "Movement",  # 机芯触发
    1: "Photosensitive"  # 光敏触发, 自动模式下生效
}
reverse_IrTrigMode = reverse(IrTrigMode)

compression_type_mapping = {
    "main": 0,
    "sub": 1,
    "third": 2,
    "fourth": 3,
    "fifth": 4,
}

StreamType_Dict = {
    0: "Main",
    1: "Sub",
}
reverse_StreamType_Dict = reverse(StreamType_Dict)

# 编码方式
CharSetType = {
    0: "UTF-8",
    1: "GB2312",
    2: "Latin-1",
    3: "Latin-2",
    4: "LATIN-3",
    5: "LATIN-4",
    6: "CYRILLIC",
    7: "ARABIC",
    8: "GREEK",
    9: "HEBREW",
    10: "TURKISH",
    11: "NORDIC",
    12: "THAI",
    13: "LATIN-7",
    14: "LATIN-8",
    15: "LATIN-9",
    16: "LATIN-10",
    17: "CENTRAL_EUROPEAN",
    18: "CYRILLIC_SCRIPT",
    19: "HEBREW_DOS862"
}
reverse_CharSetType = reverse(CharSetType)

# 协议类型
ProtocolType = {
    1: 'generic_text',  # generic text协议
    2: 'AVE_VSI_ADD',  # AVE VSI-ADD
    3: 'AVE_Vnet',  # AVE Vnet
    4: 'EPSON',  # EPSON(该类型无需处理pos协议参数)
}
reverse_ProtocolType = reverse(ProtocolType)

# 标志类型
FlagType = {
    0: 'string',  # 字符串
    1: 'hex',  # 十六进制
}
reverse_FlagType = reverse(FlagType)

# 连接模式
ConnectMode = {
    0: 'TCP',  # 网络监听(TCP)
    1: 'Network_Accept',  # 网络接受
    2: 'Serial',  # 串口接收
    3: 'UDP',  # 网络监听（UDP）
    4: 'Monitor',  # 网络侦听
    5: 'MultiCast',  # 多播
}
reverse_ConnectMode = reverse(ConnectMode)

# 串口工作模式
Serial_WorkMode = {
    0: 'ppp',  # 232串口用于PPP拨号
    1: 'param_control',  # 232串口用于参数控制
    2: 'transparent_channel',  # 透明通道
    3: 'trial',  # ptz模式,审讯温湿度传感器
    4: 'alarm_box',  # 报警盒模式
    5: 'matrix',  # 矩阵串口控制
    6: 'screem',  # 屏幕控制
    7: 'direct',  # 串口直连
    8: 'keyboard',  # 键盘控制
    9: 'monitor_manage',  # 监控板管理
    10: 'ptz',  # 控制云台
}
reverse_Serial_WorkMode = reverse(Serial_WorkMode)

# 连接模式
font_size = {
    0: 'small',  # 8*16
    1: 'medium',  # 16*32
    2: 'large',  # 32*64
}
reverse_font_size = reverse(font_size)

# 叠加方式
OverlayMode = {
    0: 'scroll',  # 滚屏
    1: 'page_turning',  # 翻页
}
reverse_OverlayMode = reverse(OverlayMode)

SecurityLevelDict = {
    0: "default",
    1: "md5",
    2: "rsa",
}
reverse_SecurityLevelDict = reverse(SecurityLevelDict)

EncipherLevelDict = {
    0: "default",
    1: "blue_demo",
    2: "green_demo",
    3: "blue_black_demo",
    4: "customize",
}

reverse_EncipherLevelDict = reverse(EncipherLevelDict)

# 光学防抖模式
OisMode = {
    0: "close",  # 关闭
    1: "normal",  # 普通
    2: "professor",  # 专家
}
reverse_OisMode = reverse(OisMode)

# 光学防抖等级
OisLevel = {
    0: "low",  # 低
    1: "middle",  # 中
    2: "high",  # 高(光学防抖模式为专家时有效)
}
reverse_OisLevel = reverse(OisLevel)

# 光学防抖灵敏度
OisSensitivity = {
    0: "low",  # 低
    1: "middle",  # 中
    2: "high",  # 高(光学防抖模式为专家时有效)
}
reverse_OisSensitivity = reverse(OisSensitivity)

# 规则类型（鹰视聚焦标定配置）
RuleType = {
    0: "line",  # 线
}
reverse_RuleType = reverse(RuleType)

# 串口类型
serial_type_map = {
    1: "rs232",  # rs232
    2: "rs485",  # rs485
}
reverse_serial_type_map = reverse(serial_type_map)

# 云类型
cloud_type_map = {
    0: "Remain",
    1: "OneDrive",
    2: "GoogleDrive",
    3: "DropBox",
}
reverse_cloud_type_map = reverse(cloud_type_map)

# 云状态
cloud_status_map = {
    0: "Remain",
    1: "Online",
    2: "Off_line",
}
reverse_cloud_status_map = reverse(cloud_status_map)

# 策略类型
StrategyType_Dict = {
    0: "NULL",
    1: "Record",
    2: "Picture",
}
reverse_StrategyType_Dict = reverse(StrategyType_Dict)

# 无线热点IP地址类型
IPType_map = {
    0: "IPv4",
    1: "IPv6",
}
reverse_IPType_map = reverse(IPType_map)

# 无线热点安全加密安全模式
SecurityMode_map = {
    0: "disabled",
    1: "WEP",
    2: "WPA-personal",
    3: "WPA2-personal",
}
reverse_SecurityMode_map = reverse(SecurityMode_map)

# 无线安全加密, WEP身份认证类型
WepAuthenticationType_map = {
    0: "enable",
    1: "ShareKey",
    2: "Auto",
}
reverse_WepAuthenticationType_map = reverse(WepAuthenticationType_map)

# 无线安全加密, WEP秘钥类型
WepKeyType_map = {
    0: "ASCII",
    1: "HEX",
}
reverse_WepKeyType_map = reverse(WepKeyType_map)

# 无线安全加密, WPA算法类型
WpaAlgorithmType_map = {
    0: "TKIP",
    1: "AES",
    2: "TKIPAES",
}
reverse_WpaAlgorithmType_map = reverse(WpaAlgorithmType_map)

# 设备wifi连接状态
CurWifiStatus_map = {
    1: "Connected",
    2: "Disconnected",
    3: "Connecting",
}
reverse_CurWifiStatus_map = reverse(CurWifiStatus_map)

# 设备wifi连接状态异常错误信息
WifiStatusErrorCode_map = {
    1: "NameOrPasswdError",
    2: "NoRouter",
    3: "UnknownError",
}
reverse_WifiStatusErrorCode_map = reverse(WifiStatusErrorCode_map)

PictureTypeDict = {
    1: 'jpg',
    2: 'bmp',
    3: 'png',
    4: 'SWF',
    5: 'GIF'
}
reverse_PictureTypeDict = reverse(PictureTypeDict)

# 单个防区类型
ZoneSignalType = {
    0: 'Wired',
    1: 'Wireless',
}
reverse_ZoneSignalType = reverse(ZoneSignalType)

# 探测器连接状态
DetetorConnection = {
    0: 'Unregistered',
    1: 'Offline',
    2: 'Online',
}
reverse_DetetorConnection = reverse(DetetorConnection)

# 隐藏信息的功能类型
FuncType = {
    0: 'Pos',
}
reverse_FuncType = reverse(FuncType)

# 标记的设置
Mark = {
    0: 'not_set',
    1: 'set',
}
reverse_Mark = reverse(Mark)

GetDownloadState = {
    1: "Succeed",
    2: "Downloading",
    3: "Failed",
    4: "NetworkBroken",
    6: "ExportGUIDFailed",  # 导出GUIDFile失败
}

# guid锁定模式
GUID_Mode = {
    0: 'UnLock',
    1: "Lock"
}
reverse_GUID_Mode = reverse(GUID_Mode)

# 客流统计OSD显示是否启用
OSD_Enable = {
    0: "False",
    1: "True",
    2: "Enter",
    3: "Exit",
    4: "Number",
}
reverse_OSD_Enable = reverse(OSD_Enable)

# 高度过滤是否开启
HeightFilter_Enable = {
    0: "Reserved",
    1: "False",
    2: "True",
}
reverse_HeightFilter_Enable = reverse(HeightFilter_Enable)

# 标定类型
CalibrateType = {
    0: "Uncalibrate",
    1: "Auto",
    2: "Manual",
}
reverse_CalibrateType = reverse(CalibrateType)

# 是否开启三码流配置：0-否，1-是
ThirdStream_Enable = {
    0: "False",  # 不启动
    1: "True",  # 启动
}
reverse_ThirdStream_Enable = reverse(ThirdStream_Enable)

# web认证配置
WebAuthentication = {
    0: "digest",
    1: "basic",
    2: "digest/basic"
}
reverse_WebAuthentication = reverse(WebAuthentication)

# rtsp认证配置
RtspAuthentication = {
    0: "disable",
    1: "basic",
    2: "digest",
    3: "digest/basic"
}
reverse_RtspAuthentication = reverse(RtspAuthentication)

# 音视频映射
audio_video_map = {
    0: "AV",
    1: "A",
    2: "digest",
}
reverse_audio_video_map = reverse(audio_video_map)
# 异常消息宏定义映射
exception_map = {
    0x8000: 'EXCEPTION_EXCHANGE',  # 用户交互时异常（注册心跳超时，心跳间隔为2分钟）
    0x8001: 'EXCEPTION_AUDIOEXCHANGE',  # 语音对讲异常
    0x8002: 'EXCEPTION_ALARM',  # 语音对讲异常
    0x8003: 'EXCEPTION_PREVIEW',  # 网络预览异常
    0x8004: 'EXCEPTION_SERIAL',  # 透明通道异常
    0x8005: 'EXCEPTION_RECONNECT',  # 预览时重连
    0x8006: 'EXCEPTION_ALARMRECONNECT',  # 报警时重连
    0x8007: 'EXCEPTION_SERIALRECONNECT',  # 透明通道重连
    0x8008: 'SERIAL_RECONNECTSUCCESS',  # 透明通道重连成功
    0x8010: 'EXCEPTION_PLAYBACK',  # 回放异常
    0x8011: 'EXCEPTION_DISKFMT',  # 硬盘格式化
    0x8012: 'EXCEPTION_PASSIVEDECODE',  # 被动解码异常
    0x8013: 'EXCEPTION_EMAILTEST',  # 邮件测试异常
    0x8014: 'EXCEPTION_BACKUP',  # 备份异常
    0x8015: 'PREVIEW_RECONNECTSUCCESS',  # 预览时重连成功
    0x8016: 'ALARM_RECONNECTSUCCESS',  # 报警时重连成功
    0x8017: 'RESUME_EXCHANGE',  # 用户交互恢复
    0x8018: 'NETWORK_FLOWTEST_EXCEPTION',  # 网络流量检测异常
    0x8019: 'EXCEPTION_PICPREVIEWRECONNECT',  # 图片预览重连
    0x8020: 'PICPREVIEW_RECONNECTSUCCESS',  # 图片预览重连成功
    0x8021: 'EXCEPTION_PICPREVIEW',  # 图片预览异常
    0x8022: 'EXCEPTION_MAX_ALARM_INFO',  # 报警信息缓存已达上限
    0x8023: 'EXCEPTION_LOST_ALARM',  # 报警丢失
    0x8024: 'EXCEPTION_PASSIVETRANSRECONNECT',  # 被动转码重连
    0x8025: 'PASSIVETRANS_RECONNECTSUCCESS',  # 被动转码重连成功
    0x8026: 'EXCEPTION_PASSIVETRANS',  # 被动转码异常
    0x8040: 'EXCEPTION_RELOGIN',  # 用户重登陆
    0x8041: 'RELOGIN_SUCCESS',  # 用户重登陆成功
    0x8042: 'EXCEPTION_PASSIVEDECODE_RECONNNECT',  # 被动解码重连
    0x8044: 'EXCEPTION_RELOGIN_FAILED',  # 重登陆失败，停止重登陆
    0x8045: 'EXCEPTION_PREVIEW_RECONNECT_CLOSED',  # 关闭预览重连功能
    0x8046: 'EXCEPTION_ALARM_RECONNECT_CLOSED',  # 关闭报警重连功能
    0x8047: 'EXCEPTION_SERIAL_RECONNECT_CLOSED',  # 关闭透明通道重连功能
    0x8048: 'EXCEPTION_PIC_RECONNECT_CLOSED',  # 关闭回显重连功能
    0x8049: 'EXCEPTION_PASSIVE_DECODE_RECONNECT_CLOSED',  # 关闭被动解码重连功能
    0x804a: 'EXCEPTION_PASSIVE_TRANS_RECONNECT_CLOSED'  # 关闭被动转码重连功能
}
reverse_exception_map = reverse(exception_map)

# DNS服务器地址使能
EnableDNS = {
    0: "Auto",
    1: "Manual",
}
reverse_EnableDNS = reverse(EnableDNS)

# 平台协议类型
SeverProtocolType = {
    1: "private",
    2: "Ehome",
}
reverse_SeverProtocolType = reverse(SeverProtocolType)

# 设备注册到该平台的状态
RegisterStatus = {
    1: "Unregister",
    2: "Register",
}
reverse_RegisterStatus = reverse(RegisterStatus)

# 设备注册到该平台的状态
protocol_RegisterStatus = {
    2: "Unregister",
    1: "Register",
}
# 服务器地址类型
AddressType = {
    1: "ipv4/ipv6",
    2: "Domain",
    0: 'None'
}
reverse_AddressType = reverse(AddressType)

# 补光灯模式：0- 自动，1- 手动
SupplementMode = {
    0: 'Auto',
    1: 'Manual'
}
reverse_SupplementMode = reverse(SupplementMode)

# 远程配置状态映射字典
remote_config_status_map = {
    1000: 'Succeed!',
    1001: 'Processing...',
    1002: 'Failed!'
}

# 图片命名规则
ItsPicRuleNameDict = {
    0: "nothing",
    1: "PICNAME_ITEM_DEV_NAME",
    2: "PICNAME_ITEM_DEV_NO",
    3: "PICNAME_ITEM_DEV_IP",
    4: "PICNAME_ITEM_CHAN_NAME",
    5: "PICNAME_ITEM_CHAN_NO",
    6: "PICNAME_ITEM_TIME",
    7: "PICNAME_ITEM_CARDNO",
    8: "PICNAME_ITEM_PLATE_NO",
    9: "PICNAME_ITEM_PLATE_COLOR",
    10: "PICNAME_ITEM_CAR_CHAN",
    11: "PICNAME_ITEM_CAR_SPEED",
    12: "PICNAME_ITEM_CARCHAN",
    13: "PICNAME_ITEM_PIC_NUMBER",
    14: "PICNAME_ITEM_CAR_NUMBER",
    15: "PICNAME_ITEM_SPEED_LIMIT_VALUES",
    16: "PICNAME_ITEM_ILLEGAL_CODE",
    17: "PICNAME_ITEM_CROSS_NUMBER",
    18: "PICNAME_ITEM_DIRECTION_NUMBER",
    19: "PICNAME_ITEM_CAR_COLOR",
    20: "PICNAME_ITEM_PLATE_COORDINATE",
    21: "PICNAME_ITEM_CAR_TYPE",
    22: "PICNAME_ITEM_VIOLATION_TYPE",
    255: "PICNAME_ITEM_CUSTOM",
}

reverse_ItsPicRuleNameDict = reverse(ItsPicRuleNameDict)

# 私有协议通信模式，0-兼容模式，1-安全模式
CommuMode = {
    0: 'Compatibility',
    1: 'Security'
}
reverse_CommuMode = reverse(CommuMode)

# 低功耗策略 1-休眠模式 2-低功耗模式 低功耗模式下 可见光机芯电源、热成像机芯电源、云台电源控制生效
PowerSavingControl = {
    1: 'dormancy',
    2: 'lowpower'
}
reverse_PowerSavingControl = reverse(PowerSavingControl)

province_dict = {
    '澳': 1,
    '京': 2,
    '渝': 3,
    '闽': 4,
    '甘': 5,
    '粤': 6,
    '桂': 7,
    '贵': 8,
    '琼': 9,
    '冀': 10,
    '豫': 11,
    '黑': 12,
    '鄂': 13,
    '湘': 14,
    '吉': 15,
    '苏': 16,
    '赣': 17,
    '辽': 18,
    '蒙': 19,
    '宁': 20,
    '青': 21,
    '鲁': 22,
    '晋': 23,
    '陕': 24,
    '沪': 25,
    '川': 26,
    '台': 27,
    '津': 28,
    '藏': 29,
    '港': 30,
    '新': 31,
    '云': 32,
    '浙': 33,
    '皖': 34,
}

# 人脸比对结果
match_status = {
    0: 'keep',
    1: 'success',
    2: 'failed'
}

match_type = {
    0: 'All',
    1: 'unknow_person_match',
    2: 'face_match'
}

# 升级辅助设备类型
AuxDevType = {
    0: 'keybord',  # 键盘
    1: 'Movement',  # 机芯
    2: 'network',  # 网络模块
    3: 'router',  # 路由器
    4: 'defence',  # 防区
    5: 'wireless',  # RS485无线扩展模块
    6: 'temperature'  # 温控模块
}
reverse_AuxDevType = reverse(AuxDevType)

# 警号电量状态
SirenPower = {
    0: 'Invalid',  # 无效
    1: 'Normal',  # 正常
    2: 'Undervoltage',  # 欠压
}
reverse_SirenPower = reverse(SirenPower)

# 警号防拆状态
SirenTamperStatus = {
    0: 'Invalid',  # 无效
    1: 'AntiDemolition',  # 防拆
    2: 'NoDemolition',  # 无防拆
}
reverse_SirenTamperStatus = reverse(SirenTamperStatus)

# 探测器电量状态
DetetorPowerStatus = {
    0: 'Normal',  # 正常
    1: 'LowPower',  # 电量低
}
reverse_DetetorPowerStatus = reverse(DetetorPowerStatus)

# 探测器电量的表示类型
DetetorPowerType = {
    0: 'Value',  # 按照电量值表示
    1: 'Staus',  # 按照电量状态表示
}
reverse_DetetorPowerType = reverse(DetetorPowerType)

# 中继器状态
RepeaterStatus = {
    0: 'Invalid',  # 无效
    1: 'Offline',  # 离线
    2: 'Online',  # 在线
    3: 'NoAssociated',  # 未关联
}
reverse_RepeaterStatus = reverse(RepeaterStatus)

# 超时时间范围，
TimeOutRange = {
    0: '0~599',
    1: '0~65535',
}
reverse_TimeOutRange = reverse(TimeOutRange)

# 超时防区计时方式，
TimeOutMethod = {
    0: 'Trigger',  # 触发计时
    1: 'Recovery',  # 恢复计时
}
reverse_TimeOutMethod = reverse(TimeOutMethod)

# 闪光灯输出
AssociateFlashLamp = {
    0: 'Invalid',  # 无效，
    1: 'False',  # 不输出
    2: 'True',  # 输出
}
reverse_AssociateFlashLamp = reverse(AssociateFlashLamp)

# 及时防区在家旁路使能
StayAwayEnabled = {
    0: 'Invalid',  # 无效，
    1: 'False',  # 不使能，
    2: 'True',  # 使能
}
reverse_StayAwayEnabled = reverse(StayAwayEnabled)

#  静音模式使能
SilentModeEnabled = {
    0: 'Invalid',  # 无效，
    1: 'False',  # 不使能，
    2: 'True',  # 使能
}
reverse_SilentModeEnabled = reverse(SilentModeEnabled)

# 报警策略
StrategyTypeDic = {
    0: 'any',  # 任意报警
    1: 'cooperate',  # 协同报警
    2: 'multisystem',  # 多系统报警
    3: 'appointFire',  # 指定火点报警
    4: 'appointSmoke',  # 指定烟雾报警
}

reverse_StrategyTypeDic = reverse(StrategyTypeDic)

# 报警类型
AlarmSubTypeDic = {
    0: 'fire',  # 火点报警
    1: 'smoke',  # 烟雾报警
    2: 'smokefire',  # 烟火报警
}

reverse_AlarmSubTypeDic = reverse(AlarmSubTypeDic)

AgeGroupDic = {  # 与ISAPI命名一致
    1: 'infant',  # 婴幼儿
    2: 'kid',  # 儿童
    3: 'child',  # 少年
    4: 'teenager',  # 青少年
    5: 'young',  # 青年
    6: 'prime',  # 壮年
    7: 'middle',  # 中年
    8: 'middleAged',  # 中老年
    9: 'old',  # 老年

}

SexDic = {
    0: 'unknow',
    1: 'male',
    2: 'female'
}

# 比对结果，0-保留，1-比对成功，2-比对失败
ContrastStatusDic = {
    1: 'success',
    2: 'fail',
}

ContrastSexDic = {
    0: 'male',
    1: 'female',
    0xff: 'unknow'
}

ContrastGlassDic = {
    0: 'unknow',
    1: 'yes',
    2: 'no',
    3: 'sunglasses',  # 墨镜
    # 0xff:'notsupoort'
}

ContrastMaskDic = {
    # 0:'',    # 保留
    1: 'unknow',
    2: 'no',
    3: 'yes',  # 墨镜
    # 0xff:'notsupoort'
}

ITS_DetectType_Dict = {
    0: 'VehicleDetect',
    5: 'HVTVehicleDetect'
}

# NET_ITS_PLATE_RESULT下byVehicleType 车型识别结果枚举类型
ITS_VehicleType_Dict = {
    0: "OTHER",  # 未知
    1: "BUS  ",  # 客车
    2: "TRUCK",  # 货车
    3: "CAR  ",  # 轿车
    4: "MINIBUS",  # 面包车van
    5: "SMALLTRUCK ",  # 小货车
    6: "HUMAN",  # 行人
    7: "TUMBREL",  # 二轮车
    8: "TRIKE",  # 三轮车
    9: "SUV_MPV",  # SUV/MPV
    10: "MEDIUM_BUS",  # 中型客车
    11: "MOTOR_VEHICLE",  # 机动车
    12: "NON_MOTOR_VEHICLE",  # 非机动车
    13: "SMALLCAR",  # 小型轿车
    14: "MICROCAR",  # 微型轿车
    15: "PICKUP",  # 皮卡车
    16: "CONTAINER_TRUCK",  # 集装箱卡车
    17: "MINI_TRUCK ",  # 微卡，栏板卡
    18: "SLAG_CAR   ",  # 渣土车
    19: "CRANE",  # 吊车，工程车
    20: "OIL_TANK_TRUCK       ",  # 油罐车
    21: "CONCRETE_MIXER       ",  # 混凝土搅拌车
    22: "PLATFORM_TRAILER     ",  # 平板拖车
    23: "HATCHBACK  ",  # 两厢轿车
    24: "SALOON ",  # 三厢轿车
    25: "SPORT_SEDAN",  # 轿跑
    26: "SMALL_BUS",  # 小型客车
}

# NET_ITS_PLATE_RESULT下byVehicleType
# 0- 未知，1- 客车(大型)，2- 货车(大型)，3- 轿车(小型)，4- 面包车，5- 小货车，6- 行人，9- SUV/MPV，10- 中型客车，11- 机动车，12- 非机动车，13- 小型轿车，14- 微型轿车，15- 皮卡车 （7- 二轮车，8- 三轮车 这两个实际不识别，都识别为12-非机动车）
vehicle_type_dict = {
    0: 'Unknow',
    1: 'PassengerCar',
    2: 'Truck',
    3: 'Car',
    4: 'Van',
    5: 'MiniVan',
    6: 'Humen',
    7: 'TwoWheeler',
    8: 'ThreeWheeler',
    9: 'SUV/MPV',
    10: 'MediumPassengerCar',
    11: 'Vehicle',
    12: 'NonMotorVehicle',
    13: 'SmallCar',
    14: 'MiniCar',
    15: 'PickupTruck'
}

# NET_ITS_PLATE_RESULT下struVehicleInfo.byVehicleType 车辆类型，
# 0-其他车辆，1-小型车，2-大型车，3- 行人触发，4- 二轮车触发，5- 三轮车触发，6- 机动车触发
VehicleInfo_vehicle_type_dict = {
    0: 'Unknow',
    1: 'SmallVehicle',
    2: 'LargeVehicle',
    3: 'Humen',
    4: 'TwoWheeler',
    5: 'ThreeWheeler',
    6: 'Car',
}

# 车辆检测图片类型
# 0-车牌图，1- 场景图，2- 合成图，3- 特写图，4- 二值图，5- 码流，6- 人脸子图(主驾驶)，7- 人脸子图(副驾驶)，8- 非机动车，9- 行人，10- 称重原始裸数据，11- 目标图，12- 主驾驶室图，13- 副驾驶室图，14- 人脸图抠小图
VehicleInfo_pic_type_dict = {
    0: 'plateImage',  # 车牌图,
    1: 'vehicleBackgroundImage',  # 场景图,
    2: 'compositeImage',  # 合成图,
    3: 'closeUpImage',  # 特写图,
    4: 'binaryImage',  # 二值图,
    5: 'bitStreamImage',  # 码流,
    6: 'faceMainDriverImage',  # 人脸子图(主驾驶),
    7: 'faceCopilotImage',  # 人脸子图(副驾驶),
    8: 'norMotorImage',  # 非机动车,
    9: 'humenImage',  # 行人,
    10: 'rawData',  # 称重原始裸数据,
    11: 'targetImage',  # 目标图,
    12: 'mainCabImage',  # 主驾驶室图,
    13: 'copilotImage',  # 副驾驶室图,
    14: 'faceImage',  # 人脸图抠小图
}
plate_color_dict = {
    0: 'blue',  #
    1: 'yellow',
    2: 'white',
    3: 'black',
    4: 'green',
    5: 'bkair',  # 民航黑色车牌
    0xff: 'other'  # 其他

}
ProvinceID_Dict = {
    0: "ANHUI_PROVINCE",
    1: "AOMEN_PROVINCE",
    2: "BEIJING_PROVINCE",
    3: "CHONGQING_PROVINCE",
    4: "FUJIAN_PROVINCE",
    5: "GANSU_PROVINCE",
    6: "GUANGDONG_PROVINCE",
    7: "GUANGXI_PROVINCE",
    8: "GUIZHOU_PROVINCE",
    9: "HAINAN_PROVINCE",
    10: "HEBEI_PROVINCE",
    11: "HENAN_PROVINCE",
    12: "HEILONGJIANG_PROVINCE",
    13: "HUBEI_PROVINCE",
    14: "HUNAN_PROVINCE",
    15: "JILIN_PROVINCE",
    16: "JIANGSU_PROVINCE",
    17: "JIANGXI_PROVINCE",
    18: "LIAONING_PROVINCE",
    19: "NEIMENGGU_PROVINCE",
    20: "NINGXIA_PROVINCE",
    21: "QINGHAI_PROVINCE",
    22: "SHANDONG_PROVINCE",
    23: "SHANXI_JIN_PROVINCE",
    24: "SHANXI_SHAN_PROVINCE",
    25: "SHANGHAI_PROVINCE",
    26: "SICHUAN_PROVINCE",
    27: "TAIWAN_PROVINCE",
    28: "TIANJIN_PROVINCE",
    29: "XIZANG_PROVINCE",
    30: "XIANGGANG_PROVINCE",
    31: "XINJIANG_PROVINCE",
    32: "YUNNAN_PROVINCE",
    33: "ZHEJIANG_PROVINCE",
}

# 布尔变量映射表
bool_map = {
    'True': True,
    'False': False,
    'On': True,
    'Off': False,
}

# 日志查询方式映射表
log_query_mode_map = {
    'All': 0,
    'ByType': 1,
    'ByTime': 2,
    'ByTime&Type': 3
}

# 本地操作权限映射表
local_right_map = {
    'LocalPTZCtrl': 0,  # 本地PTZ
    'LocalManualRec': 1,  # 本地手动录像
    'LocalPlayback': 2,  # 本地回放
    'LocalSetConfig': 3,  # 本地设置参数
    'LocalGetStatusLog': 4,  # 本地查看状态日志
    'LocalAdvanceSetting': 5,  # 本地高级操作（升级、硬盘管理等）
    'LocalGetConfig': 6,  # 本地查看参数
    'LocalChannelMng': 7,  # 本地通道管理（模拟通道启用/禁用，IP通道添加/删除/修改）
    'LocalBackup': 8,  # 本地备份
    'LocalReboot': 9,  # 本地关机/重启
}

# 远程操作权限映射表
remote_right_map = {
    'RemotePTZCtrl': 0,  # 远程PTZ
    'RemoteManualRec': 1,  # 远程手动录像
    'RemotePlayback': 2,  # 远程回放
    'RemoteSetConfig': 3,  # 远程设置参数
    'RemoteGetStatusLog': 4,  # 远程查看状态日志
    'RemoteAdvanceSetting': 5,  # 远程高级操作（升级、硬盘管理、JPEG抓图、前面板锁定等）
    'RemoteVoiceTalk': 6,  # 远程发起语音对讲
    'RemotePreview': 7,  # 远程预览
    'RemoteAlarm': 8,  # 远程报警 （请求报警上传、设置报警输出）
    'RemoteLocalOutCtrl': 9,  # 远程控制本地输出
    'RemoteSerialCtrl': 10,  # 远程控制串口
    'RemoteGetConfig': 11,  # 远程查看参数
    'RemoteChannelMng': 12,  # 远程通道管理（模拟通道启用/禁用，IP通道添加/删除/修改）
    'RemoteReboot': 13,  # 远程关机/重启
}

# 可按通道（端口）设置的权限名称与属性名称映射表
channel_right_attr_map = {
    'LocalPTZCtrl': 'byLocalPTZRight',  # 本地PTZ
    'LocalManualRec': 'byLocalRecordRight',  # 本地手动录像
    'LocalPlayback': 'byLocalPlaybackRight',  # 本地回放
    'LocalBackup': 'byLocalBackupRight',  # 本地备份
    'RemotePTZCtrl': 'byNetPTZRight',  # 远程PTZ
    'RemoteManualRec': 'byNetRecordRight',  # 远程手动录像
    'RemotePlayback': 'byNetPlaybackRight',  # 远程回放
    'RemotePreview': 'byNetPreviewRight',  # 远程预览
}

# 可按通道（端口）设置的权限名称与属性名称映射表
channel_right_attr_map_v40 = {
    'LocalPTZCtrl': 'dwLocalPTZRight',  # 本地PTZ
    'LocalManualRec': 'dwLocalRecordRight',  # 本地手动录像
    'LocalPlayback': 'dwLocalPlaybackRight',  # 本地回放
    'LocalBackup': 'dwLocalBackupRight',  # 本地备份
    'RemotePTZCtrl': 'dwNetPTZRight',  # 远程PTZ
    'RemoteManualRec': 'dwNetRecordRight',  # 远程手动录像
    'RemotePlayback': 'dwNetPlaybackRight',  # 远程回放
    'RemotePreview': 'dwNetPreviewRight',  # 远程预览
}

# 默认用户权限
default_user_right_map = {
    'User': 'LocalPlayback,LocalGetStatusLog,LocalReboot,\
             RemotePlayback,RemoteGetStatusLog,RemoteReboot',
    'Operator': 'LocalPTZCtrl,LocalManualRec,LocalPlayback,LocalGetStatusLog,LocalReboot,LocalBackup,\
                RemotePTZCtrl,RemoteManualRec,RemotePlayback,RemotePreview,RemoteVoiceTalk,RemoteGetStatusLog,RemoteReboot'
}

# 传输协议类型
transmit_type = {
    0: "TCP",
    1: "UDP",
    2: "Multicast",
    3: "RTP"
}
reverse_transmit_type = {val: key for key, val in transmit_type.items()}

# 解码流类型
dec_stream_type = {
    1: "RealTime",
    2: "File"
}

reverse_dec_stream_type = {val: key for key, val in dec_stream_type.items()}

# 查找文件状态
find_file_status_map = {
    1000: '获得文件信息',
    1001: '未查找到文件',
    1002: '正在查找请等待',
    1003: '没有更多的文件，查找结束',
    1004: '查找文件时异常',
}

# NET_DVR_GetUploadState上传的状态值
UploadState_map = {
    1: "上传成功",  # 关闭连接，需要调用NET_DVR_UploadClose释放资源
    2: "正在上传",  # 不需要处理
    3: "上传失败",  # 关闭连接，需要调用NET_DVR_UploadClose释放资源
    4: "网络断开，状态未知",  # 关闭连接，需要调用NET_DVR_UploadClose释放资源
    6: "硬盘错误",  # 关闭连接，需要调用NET_DVR_UploadClose释放资源
    7: "无审讯文件存放盘",  # 关闭连接，需要调用NET_DVR_UploadClose释放资源
    8: "容量不足",  # 关闭连接，需要调用NET_DVR_UploadClose释放资源
    9: "设备资源不足",  # 关闭连接，需要调用NET_DVR_UploadClose释放资源
    10: "文件个数超过最大值",  # 关闭连接，需要调用NET_DVR_UploadClose释放资源
    11: "文件过大",  # 不会断开连接，可以继续重新上传正确的文件
    12: "文件类型错误",  # 不会断开连接，可以继续重新上传正确的文件
    19: "文件格式不正确",  # 不会断开连接，可以继续重新上传正确的文件
    20: "文件内容不正确",  # 不会断开连接，可以继续重新上传正确的文件
    21: "上传音频采样率不支持",  # 不会断开连接，可以继续重新上传正确的文件
    26: "名称错误",  # 不会断开连接，可以继续重新上传正确的文件
    27: "图片分辨率无效错误",  # 不会断开连接，可以继续重新上传正确的文件
    28: "图片目标个数超过上限",  # 不会断开连接，可以继续重新上传正确的文件
    29: "图片未识别到目标",  # 不会断开连接，可以继续重新上传正确的文件
    30: "图片数据识别失败",  # 不会断开连接，可以继续重新上传正确的文件
    31: "分析引擎异常",  # 关闭连接，需要调用NET_DVR_UploadClose释放资源
    32: "解析图片数据出错",  # 不会断开连接，可以继续重新上传正确的文件
    34: "安全校验密钥错误",  # 关闭连接，需要调用NET_DVR_UploadClose释放资源
    35: "图片URL未开始下载",  # 关闭连接，需要调用NET_DVR_UploadClose释放资源
    36: "customHumanID重复",  # 关闭连接，需要调用NET_DVR_UploadClose释放资源
    37: "customHumanID有误",  # 关闭连接，需要调用NET_DVR_UploadClose释放资源
}