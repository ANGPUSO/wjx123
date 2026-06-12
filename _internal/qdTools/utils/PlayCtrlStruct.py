# -*- coding: utf-8 -*-
# -*- coding: utf-8 -*-
"""
@Auth ： Fanghe.Lin
@File ：LIB_HIKSDK.py
@IDE ：PyCharm
@Time ： 2024/3/18 19:12
@Institution: Hikvision, China
"""
from ctypes import *
from enum import Enum


class FRAME_INFO(Structure):
    _fields_ = [
            \
            ("nWidth", c_int),
            ("nHeight", c_int),
            ("nStamp", c_int),
            ("nType", c_int),
            ("nFrameRate", c_int),
            ("dwFrameNum", c_uint),
                ]


class POS_OBJ_MAIN_TYPE(Enum):
    POS_MAIN_TYPE_UNKNOWN = 0,
    # 人
    POS_MAIN_TYPE_HUMAN = 1, 
    # 车
    POS_MAIN_TYPE_VEHICLE = 2, 
    # blob
    POS_MAIN_TYPE_BLOB = 3, 
    # 人脸
    POS_MAIN_TYPE_FACE = 4, 
    # 人头
    POS_MAIN_TYPE_HEAD = 5, 
    # 头肩
    POS_MAIN_TYPE_HESH = 6,
    # 人体 
    POS_MAIN_TYPE_PED = 7, 
    # 车牌
    POS_MAIN_TYPE_PLATE = 8, 
    # 二轮车
    POS_MAIN_TYPE_TWO_WHEEL = 9,
    # 三轮车 
    POS_MAIN_TYPE_THREE_WHEEL = 10 


#48字节POS信息头定义如下
class TI_OSD_INFO_T(Structure):
    pass
TI_OSD_INFO_T._fields_ = [
        \
        # /*48Bytes*/
        ("startcode", c_uint),  #//起始码，0x54584554
        # /* @Def:    text type: 0:UNDEF; 1: POS; 2: ATM*/
        ("text_type", c_ushort),  #//文本类型（默认填0）
        # /* @Def    version, first version is 0x0001*/
        ("def_version", c_ushort),  #//版本信息（默认0x0001）
        # /* @Def:    osd language    */
        ("language", c_ushort),  #//语言类型（该值非0才显示字符）
        # /* @Def:    osd color    */
        ("color", c_ushort),  #//字体颜色，不起作用
        # /* @Def:    osd language    */
        ("line_num", c_ushort),   #//字符行数 （该值非0才显示字符）
        # /* Reserved bytes, Used for the expansion */
        ("res", c_char*14),  #//保留字段14字节，可填0，校验时会用到
        # /* @Def:    Char width of OSD    */
        ("char_width", c_ushort),  #//字符宽度
        # /* @Def:    Char height of OSD    */
        ("char_height", c_ushort),  #//字符高度
        # /* @Def:    Window width of OSD
        ("win_width", c_uint),   #//画面宽度
        # /* @Def:    Window height of OSD    */
        ("win_height", c_uint),  #//画面高度
        # /* @Def:    The length of this osd info.
        # length = sizeof(TI_OSD_INFO_T)+line*(osd line chars)
        ("length", c_uint),  #//数据总长度（包含48字节头）
        # /* @Def:    check sum,  add sum from language to length */
        ("check_sum", c_uint)  #//校验码（该值和数据前44字节各字段数据值总和进行对比校验，具体计算逻辑见底部截图）
            ]


class TI_OSD_LINE_T(Structure):
    pass
TI_OSD_LINE_T._fields_ = [
        \
        # /*32Bytes*/
        # /* @Def:    For the x coordinate of the OSD    */
        ("offsetx", c_uint),  #//单行字符横坐标（归一化，乘以1000的值）
        # /* @Def:    For the y coordinate of the OSD    */
        ("offsety", c_uint),  #单行字符纵坐标（归一化，乘以1000的值）
        # /* @Def:    The length of this osd line.
        #     *      length = sizeof(TI_OSD_LINE_T)+ROUND_UP(strlen(code), 0x10)    */
        ("length", c_ushort),  #//字符行总长度，包含头部的32字节
        # /* @Def:    Horizontal/Vertical Alignment
        #     * @Def:    Refers to the relative position of the upper left corner of the string*/
        ("alignment", c_ubyte),  #//对齐字段
        # /* Reserved bytes, Used for the expansion */
        ("res", c_char*17),  #//保留字段
        # /* @Def:    check sum,  add sum from offsetx to res */
        ("check_sum", c_uint)   #//校验码（从横坐标到保留字段的总和），播放库不进行判断
        # /* @Def:    the string on osd. This must be ROUND_UP(strlen(code), 0x10)  */
            ]


class AdditionDataInfo(Structure):
    pass
AdditionDataInfo._fields_ = [
        \
        ("lDataType", c_long),
        ("lDataStrVersion", c_long),
        ("lDataTimeStamp", c_long),
        ("lDataLength", c_long),
        ("pData", POINTER(c_char))
            ]


class PSTADDDATAINFO(Structure):
    pass
PSTADDDATAINFO._fields_ = [
        \
        ("lDataType", c_long),
        ("lDataStrVersion", c_long),
        ("lDataTimeStamp", c_long),
        ("lDataLength", c_long),
        ("pData", POINTER(c_char))
            ]


class VCA_RECT_F(Structure):
    pass
VCA_RECT_F._fields_ = [
        \
        #矩形左上角X轴坐标
        ("x", c_float),
        #矩形左上角Y轴坐标 
        ("y", c_float),
        #矩形宽度 
        ("width", c_float),
        #矩形高度 
        ("height", c_float),
            ]


##视频pos 单个目标
class HMS_VIDEO_POS_TARGET(Structure):
    pass
HMS_VIDEO_POS_TARGET._fields_ = [
        \
        ("valid", c_int),
        ("id", c_int),
        ("visible", c_int),
        ("reliable", c_int),
        ("main_type", c_int),
        ("det_method",c_int),
        ("confidence",c_int),
        ("rect",VCA_RECT_F)
]


##视频pos相关
class HMS_VIDEO_POS(Structure):
    pass
HMS_VIDEO_POS._fields_ = [
        \
        ("frame_num", c_int),
        ("target_num", c_int),
        ("time_stamp", c_int),
        ("frame_rate", c_int),
        ("hms_video_pos_target", HMS_VIDEO_POS_TARGET*64),
]


##目标信息结构体
class VCA_TARGET_EX(Structure):
    pass
VCA_TARGET_EX._fields_ = [
        \
        ##ID
        ("ID", c_float), 
        ##保留字节         
        ("reserved", c_char*8),
        ##目标框   
        ("rect",VCA_RECT_F),
        ##私有信息扩展字段，暂时以unsigned char数组表示，如果外部有需求再告知具体结构与信息      
        ("reserved1", c_char*40)  
]


##目标框
class VCA_POINT_F(Structure):
    pass
VCA_POINT_F._fields_ = [
        \
        ("x", c_float),
        ("y", c_float)
]


##多边形
class VCA_POLYGON_F(Structure):
    pass
VCA_POLYGON_F._fields_ = [
        \
        ##顶点数
        ("vertex_num", c_uint), 
        ##顶点
        ("point", VCA_POINT_F*10) 
]


##旋转矩形
class VCA_ROTATE_RECT_F(Structure):
    pass
VCA_ROTATE_RECT_F._fields_ = [
        \
        ("cx", c_float),      ##矩形中心点X轴坐标
        ("cy", c_float),      ##矩形中心点Y轴坐标
        ("width", c_float),   ##矩形宽度
        ("height", c_float),  ##矩形高度
        ("theta", c_float),   ##矩形高度
]


class VCA_REGION_UNION(Union):
    pass
VCA_REGION_UNION._fields_ = [
        \
        ("size", c_char*84),
        ("polygon", VCA_POLYGON_F),  ##多边形
        ("rect", VCA_RECT_F),       ##矩形
        ("rotate_rect", VCA_ROTATE_RECT_F)  ##旋转矩形,暂不支持
]


##区域联合体
class VCA_REGION(Structure):
    pass
VCA_REGION._fields_ = [
        \
        ("region_type", c_uint),
        ("reserved", c_char*12),
        ("", VCA_REGION_UNION)
]


##单个目标框结构体
class HIK_TARGET_BLOB_EX(Structure):
    pass
HIK_TARGET_BLOB_EX._fields_ = [
        \
        ("id", c_uint),            #
        ("blob_type", c_uint),     #// 目标类_OBJ_TYPE
        ("confidence", c_short),   #// 目标框置信度
        ("reserved", c_char*14),   #
        ("region", VCA_REGION),    #// 目标位置区域
        ("privt_info", c_char*40)  #// 扩展信息
]


##目标框列表信息定义
class VCA_TARGET_LIST_V1_EX(Structure):
    pass
VCA_TARGET_LIST_V1_EX._fields_ = [
        \
        ("LineType", c_uint),     #框类型，0表示矩形框，1表示四角框
        ("target_num", c_uint),   #// 目标数量
        ("pstTarget", POINTER(HIK_TARGET_BLOB_EX))  #//目标内容，按照HIK_TARGET_BLOB_EX的大小进行偏移读取各个目标具体的信息即可
]


##单规则框结构体
class VCA_RULE_EX(Structure):
    pass
VCA_RULE_EX._fields_ = [
        \
        ("ID", c_char),              #//规则ID
        ("reserved", c_char*15),     #// 保留字节
        ("polygon", VCA_POLYGON_F),  #// 规则对应的多边形区域
        ("privt_info", c_char*40)    #//扩展信息
]


##规则框列表信息定义
class VCA_RULE_LIST_V3_EX(Structure):
    pass
VCA_RULE_LIST_V3_EX._fields_ = [
        \
        ("LineType", c_uint),   #//框类型，0表示矩形框，1 表示四角框
        ("rule_num", c_uint),   #//链表中规则数量
        ("pstRule", POINTER(VCA_RULE_EX))  #// 规则内容，按照VCA_RULE_EX的大小进行偏移读取各个目标具体的信息即可
]


class VCA_ALERT_EX(Structure):
    pass
VCA_ALERT_EX._fields_ = [
        \
        ("alert", c_char),           #//有无报警信息: 0-没有，1-有
        ("reserved", c_char*7),      #//保留字节
        ("rule_info", VCA_RULE_EX),  #// 报警规则信息
        ("target", VCA_TARGET_EX),   # // 报警目标信息
        ("privt_info", c_char*40)    #// 扩展信息
]


##报警信息定义
class VCA_ALERT_LIST_EX(Structure):
    pass
VCA_ALERT_LIST_EX._fields_ = [
        \
        ("alert_num", c_uint),   #//报警数量
        ("pstAlert", POINTER(VCA_ALERT_EX))
]


##//智能信息结构体回调用
class PRIVATE_INFO(Structure):
    pass
PRIVATE_INFO._fields_ = [
        \
        ("type", c_uint),                        #//< 标记回调出了哪些私有信息类型
        ("stTarget", VCA_TARGET_LIST_V1_EX),     #//< 普通目标框，类型 1
        ("stTarget_EX", VCA_TARGET_LIST_V1_EX),  #//< 深眸目标框，类型 2
        ("stRule", VCA_RULE_LIST_V3_EX),         #//< 普通规则框，类型 4
        ("stRule_EX", VCA_RULE_LIST_V3_EX),      #//< 深眸规则框，类型 8
        ("stAlert", VCA_ALERT_LIST_EX)           #//< 报警信息，类型 16
]


##水印信息结构体
class WATERMARK_INFO(Structure):
    pass
WATERMARK_INFO._fields_ = [
        \
        ("pDataBuf", POINTER(c_char)),
        ("nSize", c_long),
        ("nFrameNum", c_long),
        ("bRsaRight", c_int),
        ("nReserved", c_long)
]


##水印信息内容
class ENC_DEV_INFO_S(Structure):
    pass
ENC_DEV_INFO_S._fields_ = [
        \
        ("global_time", c_uint),   #//绝对时间戳
        ("device_sn", c_uint),     #//设备序列号
        ("mac_addr", c_char*6),    #//录像设备的mac地址
        ("device_type", c_char),   #//设备类型
        ("device_info", c_char),   #//设备附加信息
        ("channel_num", c_char),
        ("device_sn_ext", c_char),
        ("device_sn_ext_pre", c_char*3),
        ("reserved", c_char*43)
]


NET_DVR_SYSHEAD = 1  #系统头数据
NET_DVR_STREAMDATA = 2  #流数据（包括复合流或音视频分开的视频流数据）
NET_DVR_AUDIOSTREAMDATA = 3  #音频数据
NET_DVR_PRIVATE_DATA = 112  #私有数据,包括智能信息


STREAME_REALTIME = 0  #Stream type
