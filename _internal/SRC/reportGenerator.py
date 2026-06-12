# -*- coding: utf-8 -*-
"""
@Auth ： Fanghe.Lin
@File ：reportGenerator.py
@IDE ：PyCharm
@Time ： 2024/12/11 16:31
@Institution: Hikvision, China
"""

import re
import time
import datetime
from PyQt6.QtCore import QThread, pyqtSignal
import traceback
import json
import os, sys
import shutil
import openpyxl
# from adodbapi.examples.xls_read import sheet
# from numpy.distutils.system_info import blas_src_info
from openpyxl.styles import Font, Alignment, PatternFill, Color, Border, Side
from qdTools.utils.PY_RUN_DEF import PICPATHLIST

from CONFIG import BASE_PATH, OUTPUT_BASE_PATH
from LIBS.comClass import AutoVivification
from LIBS.toolComFun import get_current_time, service_cfg_general,  insert_or_update_data_to_databse
from openpyxl.drawing.image import Image as IMG
from openpyxl.utils import get_column_letter, column_index_from_string


class ReportGenerator(QThread):
    show_log = pyqtSignal(int, str, int)  # 0:INFO,1:WARNING,2:ERROR；日志信息；log ID号
    result_info_signal = pyqtSignal(int, bool, str, dict)  # 【0:登录 1:退出, 2:智能能力获取, 3:当前智能获取, 4:智能资源切换，5: 算法能力获取，6：算法切换，7：测试完成，8：报告生成】；【True:成功 False:失败】；【执行信息】；【设备信息】
    show_message_signal = pyqtSignal(int, str)  # 0:INFO,1:WARNING,2:ERROR；弹窗提示信号函数
    READ_GROUD_TRUE_DATA_DICT = {
        "Smart-区域入侵": "smart_load_true_data",
        "水位观测智能": "riverwayGaugeReading_load_true_data",
        "体育考-实心球": "PhysicalTraining_solidBallSport_load_true_data",
        "体育考-跳远": "PhysicalTraining_standingLongJump_load_true_data",
        "体育考-跳绳": "PhysicalTraining_jumpRope_load_true_data",
        "电梯半球-电瓶车检测": "ElevatorRunningDetection_nonVehicles_load_true_data",
        "全结构化": "mixedTargetDetection_load_true_data",
    }

    EXEC_FUN_DICT = {
        "Smart-区域入侵": "smart_report_export",
        "水位观测智能": "riverwayGaugeReading_report_export",
        "体育考-实心球": "PhysicalTraining_solidBallSport_report_export",
        "体育考-跳远": "PhysicalTraining_standingLongJump_report_export",
        "体育考-跳绳": "PhysicalTraining_jumpRope_report_export",
        "电梯半球-电瓶车检测": "ElevatorRunningDetection_nonVehicles_report_export",
        "全结构化": "mixedTargetDetection_report_export",
    }

    REPORT_TEMPLATE_FILE_DICT = {
        "Smart-区域入侵": "周界智能算法智能效果自动化测试报告模板.xlsx",
        "水位观测智能": "智能效果_(水位观测智能性能效果测试报告)_V01.00.xlsx",
        "体育考-实心球": "AI智慧体育_实心球智能测试报告模板V02.02.xlsx"

    }

    VCA_NAME_INDEX = {
        "Smart-区域入侵": "Smart",
        "水位观测智能": "gaugeRead"
    }
    
    SMART_TARGET_TYPE_DICT = {
        0: "Human",
        1: "Vehicle",
        2: "Animal",
        3: "Others",
        4: "NonVehicle",
        5: "Bird",
        6: "SmallAnimal",
        7: "BigAnimal"
    }
    
    SMART_XLSX_INDEX = {
        "1":{
            "sheetName": "报告总览",
            "cellIndex":{
                "model": "C9",
                "platformName": "C12",
                "firmwareVersion": "C11"
            }
        },
        "7":{
            "sheetName": "测试数据",
            "columnIndex": {
                "specification": "B",
                "specificationDesc": "C",
                "videoNumber": "D",
                "videoDesc": "E",
                "video_url": "H",
                "trueHuman": "I",
                "trueNonVehicle": "J",
                "trueVehicle": "K",
                "trueAnimal": "L",
                "trueBird": "M",
                "trueSmallAnimal": "N",
                "trueBigAnimal": "O",
                "trueOthers": "P",
                "trueTotal": "Q",
                "testHuman": "R",
                "testNonVehicle": "S",
                "testVehicle": "T",
                "testAnimal": "U",
                "testBird": "V",
                "testSmallAnimal": "W",
                "testBigAnimal": "X",
                "testOthers": "Y",
                "testTotal": "Z",
                "errMsg": "AH"
            },
            "startRowIndex": 4
        }
    }
    
    SMART_TRUE_DATA_XLSX_INDEX = {
        "1": {
            "sheetName": "周界智能效果测试视频真值",
            "startRowIndex": 3,
            "columnIndex": {
                "videoUrl": "A",
                "Human": "B",
                "NonVehicle": "C",
                "Vehicle": "D",
                "Animal": "E",
                "Bird": "F",
                "SmallAnimal": "G",
                "BigAnimal": "H",
                "Others": "I",
                "Total": "J",
        }
            }
    }
    
    RIVERWAYGAUGEREADING_XLSX_INDEX = {
        "1":{
            "sheetName": "报告总览",
            "cellIndex":{
                "model": "C8",
                "platformName": "C11",
                "firmwareVersion": "C10"
            }
        },
        "5":{
            "sheetName": "附录1 过视频测试数据",
            "columnIndex": {
                "specification": "B",
                "specificationDesc": "C",
                "videoNumber": "A",
                "videoDesc": "D",
                "video_url": "G",
                "errMsg": "R",
                "trueValue": "K",
                "testValue": "L",
                "passFlag": "M"
            },
            "startRowIndex": 4
        }
    }

    RIVERWAYGAUGEREADING_TRUE_DATA_XLSX_INDEX = {
        "7": {
            "sheetName": "附录1 过视频测试数据",
            "startRowIndex": 4,
            "columnIndex": {
                "videoUrl": "G",
                "trueValue": "K",
            },
            "cleanDataColIndexList":
                ["L", "M", "N", "O", "P", "Q"]
        }
    }

    PHYSICALTRAINING_SOLIDBALLSPORT_XLSX_INDEX = {
        "1": {
            "sheetName": "报告总览",
            "cellIndex": {
                "model": "C8",
                "platformName": "C11",
                "firmwareVersion": "C10"
            }
        },
        "5": {
            "sheetName": "04正常抛球过视频测试数据",
            "columnIndex": {
                "specification": "B",
                "specificationDesc": "C",
                "videoNumber": "A",
                "video_url": "F",
                "errMsg": "S",
                "trueValue": "O",
                "testValue": "P",
                "diffValue": "Q",
            },
            "startRowIndex": 4,
            "cleanDataColIndexList":
                ["P", "Q", "R", "S"]
        },
        "6": {
            "sheetName": "05违规行为过视频测试数据",
            "columnIndex": {
                "specification": "B",
                "specificationDesc": "C",
                "videoNumber": "A",
                "video_url": "F",
                "errMsg": "O",
                "testValue": "M",
            },
            "startRowIndex": 4,
            "cleanDataColIndexList":
                ["K", "L", "M", "N", "O"]
        }
    }

    PHYSICALTRAINING_STANDINGLONGJUMP_XLSX_INDEX = {
        "1": {
            "sheetName": "报告总览",
            "cellIndex": {
                "model": "C8",
                "platformName": "C11",
                "firmwareVersion": "C10"
            }
        },
        "4": {
            "sheetName": "03过视频测试详细数据",
            "columnIndex": {
                "specification": "B",
                "specificationDesc": "C",
                "videoNumber": "A",
                "video_url": "F",
                "errMsg": "R",
                "trueValue": "M",
                "testValue": "N",
                "diffValue": "P",
            },
            "startRowIndex": 4,
            "cleanDataColIndexList":
                ["N", "O", "P", "Q", "R"]
        }
    }

    PHYSICALTRAINING_JUMPROPE_XLSX_INDEX = {
        "1": {
            "sheetName": "报告总览",
            "cellIndex": {
                "model": "C8",
                "platformName": "C11",
                "firmwareVersion": "C10"
            }
        },
        "4": {
            "sheetName": "03正常场景过视频测试数据",
            "columnIndex": {
                "specification": "B",
                "specificationDesc": "C",
                "videoNumber": "A",
                "video_url": "F",
                "errMsg": "S",
                "trueValue": "O",
                "testValue": "P",
                "diffValue": "Q",
            },
            "startRowIndex": 4,
            "cleanDataColIndexList":
                ["P", "Q", "R", "S"]
        }
    }

    ELEVATORRUNNINGDETECTION_NONVEHICLES_XLSX_INDEX = {
        "1": {
            "sheetName": "报告总览",
            "cellIndex": {
                "model": "C9",
                "platformName": "C12",
                "firmwareVersion": "C11"
            }
        },
        "5": {
            "sheetName": "测试场景素材过视频正报详细数据",
            "columnIndex": {
                "specification": "B",
                "specificationDesc": "C",
                'videoNumber': "D",
                "videoName": "E",
                "video_url": "F",
                "errMsg": "Q",
                "trueValue": "J",
                "testValue": "K",
                "misreportValue": "L",
                "recall": "M",
                "insertPic": "R"
            },
            "startRowIndex": 4,
            "cleanDataColIndexList":
                ["K", "L", "M", "N", "O", "P", "Q", "R"]
        },
        "6": {
            "sheetName": "测试场景素材过视频误报详细数据",
            "columnIndex": {
                "specification": "B",
                "specificationDesc": "C",
                'videoNumber': "D",
                "videoName": "E",
                "video_url": "F",
                "errMsg": "L",
                "misreportValue": "J",
                "insertPic": "M"
            },
            "startRowIndex": 4,
            "cleanDataColIndexList":
                ["J", "K", "L"]
        }
    }

    MIXEDTARGETDETECTION_XLSX_INDEX = {
        "1": {
            "sheetName": "报告总览",
            "cellIndex": {
                "model": "C9",
                "platformName": "C12",
                "firmwareVersion": "C11"
            }
        },
        "6": {
            "sheetName": "主测设备过视频性能测试数据",
            "columnIndex": {
                "specification": "B",
                "specificationDesc": "C",
                'videoNumber': "D",
                "videoName": "E",
                "video_url": "H",
                "errMsg": "AZ",
                "true_face": "J",
                "true_human": "K",
                "true_nonMotor": "L",
                "true_vehicle": "M",
                "true_licensePlate": "N",
                "test_face": "O",
                "test_human": "P",
                "test_nonMotor": "Q",
                "test_vehicle": "R",
                "test_licensePlate": "S",
                "insertPic": "BA"
            },
            "startRowIndex": 4,
            "cleanDataColIndexList":
                ["O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z", "AA", "AB", "AC", "AD", "AE", "AF", "AG", "AH", "AI"]
        }
    }

    def __init__(self, vca: str, raw_data_path: str, true_data_path: str="", deviceIP: str="", subClassType: str="TN", *args, **kwargs):
        super().__init__()
        self.vca = vca
        self.raw_data_path = raw_data_path
        self.true_data_path = true_data_path
        self.device_ip = deviceIP
        self.subClassType = subClassType
        self.xlsx_obj = None
        self.report_file_path = ""
        self.base_path = os.path.dirname(os.path.dirname(self.raw_data_path))
        self.raw_data = {}
        self.true_data = {}
        self.processed_data =AutoVivification()
        self.template_file = ""
        self._log_parse_id = 3
        self.is_stop = False
        self.aiop_targetID_dict = {}
        self.insertDataToDB = kwargs.get("insertDataToDB", {})
        self.result = "F"
        self.msg = ""
        self.picInsertEnabled = 0
        self._config_init()

    def _config_init(self):
        """
        界面更新
        """
        # 加载云函数配置的智能测试信息
        try:
            infoFlag, infoMsg = self.get_report_info()
            if not infoFlag:
                print(f"加载云函数配置的报告信息失败:{infoMsg}!基于工具内置的配置进行报告导出")
            else:
                newDict = {k: v.get("templateFilePath", "") for k, v in infoMsg.items()}
                flag = all(v != "" for v in newDict.values())
                if flag:  
                    self.REPORT_TEMPLATE_FILE_DICT = newDict
                    self.VCA_NAME_INDEX = {k: v["vcaName"] for k, v in infoMsg.items()}
                    print(f"加载云函数配置的报告信息成功:{infoMsg}!基于云函数配置的信息进行报告导出")
                else:
                    print(f"加载云函数配置的报告信息失败:{infoMsg}!基于工具内置的配置进行报告导出")
                    return

                insertCapFlag = infoMsg.get(self.vca, {}).get("picInsertCap")
                insertFlag = infoMsg.get(self.vca, {}).get("picInsertEnabled")
                if insertCapFlag is not None and insertFlag is not None:
                    self.picInsertEnabled = insertCapFlag & insertFlag
        except Exception as e:
            traceback.print_exc()
            print(f"加载云函数配置的报告信息失败:{str(e)}!基于工具内置的配置进行报告导出")

    def load_raw_data(self, raw_data_path:str) -> [bool, object]:
        """
        加载测试原始数据
        :params raw_data_path: 原始数据文件路径
        :return:
            bool 是否执行成功
            object 原始数据 | 执行失败信息
        """
        templateTrueFileMergeVCA = [
            "体育考-实心球",
            "体育考-跳远",
            "体育考-跳绳",
            "电梯半球-电瓶车检测",
            "全结构化"
        ]
        try:
            encodings = ['utf-8', 'latin-1', 'iso-8859-1', 'gbk']
            encodeFlag = False
            for encoding in encodings:
                try:
                    with open(raw_data_path, 'r', encoding=encoding) as f:
                        DATA = json.load(f)
                        encodeFlag = True
                    break
                except UnicodeDecodeError:
                    continue
            if not encodeFlag:
                return False, f"无法解码文件:{raw_data_path}!"

            # vca = DATA.get("VCA", "")
            # if vca == "":
            #     return False, f"未找到VCA字段,无法自动化导出报告!"
            # self.vca = vca
            self.device_ip = DATA.get("deviceInfo", {}).get("deviceIP", "") if self.device_ip == "" else self.device_ip
            templateName = self.REPORT_TEMPLATE_FILE_DICT.get(self.vca, "")
            # 加载模板文件
            if templateName == "":
                return False, f"未找到对应的报告模板文件,无法导出自动化测试报告!"

            # TODO 体育考模板真值二合一 后续考虑对其他智能也进行优化
            if self.vca in templateTrueFileMergeVCA:
                self.template_file = self.true_data_path
            else:
                if sys.executable.endswith('python.exe'):
                    self.template_file = os.path.join(BASE_PATH, "RES", "reportTemplate", templateName)
                else:
                    self.template_file = os.path.join(BASE_PATH, "_internal", "RES", "reportTemplate", templateName)

            self.raw_data = DATA
            return True, DATA
        
        except Exception as e:
            traceback.print_exc()
            return False, f"加载测试原始数据出现异常:{str(e)}!"

    def create_result_xlsx(self) -> [bool, str]:
        """
        创建报告的xlsx表格
        :params: None
        :return: bool, str
        """
        try:
            if not os.path.exists(self.template_file):
                return False, f"未找到模板文件:{self.template_file}!"
            current_time = datetime.datetime.now().strftime("%Y%m%dT%H%M%S")
            xlsxName = os.path.basename(self.raw_data_path).split(".json")[0].replace("_testResult", "") + "_" + current_time + "_report.xlsx"
            if self.device_ip != "":
                xlsxName = os.path.join(BASE_PATH, "results", self.device_ip, "report", xlsxName)
            else:
                xlsxName = os.path.join(BASE_PATH, "results", "report", xlsxName)
            self.report_file_path = xlsxName
            os.makedirs(os.path.dirname(xlsxName), exist_ok=True)
            shutil.copy(self.template_file, xlsxName)
            self.xlsx_obj = openpyxl.load_workbook(xlsxName)
            return True, f"创建报告的xlsx表格成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"创建报告的xlsx表格出现异常:{str(e)}!"

    def vcaSmart_resolve_pic(self, picPath) -> [bool, str]:
        """
        周界智能 解析图片的type类型
        :param picPath: 图片路径
        :return: bool, str
        """
        try:
            if not os.path.exists(picPath):
                dir_list = picPath.split(os.sep)
                sub_dir = dir_list[-2]
                pic_dir = dir_list[-1]
                newPicPath = os.path.join(self.base_path, sub_dir, pic_dir)
                if not os.path.exists(newPicPath):
                    return False, f"图片路径不存在:{newPicPath}!"


            # 获取文件后缀名
            file_suffix = os.path.splitext(picPath)[1]
            if file_suffix not in [".jpg", ".jpeg", ".png", ".bmp"]:
                return False, f"图片后缀名错误:{file_suffix}!"
            
            # 用文本形式打开图片
            with open(picPath, "rb") as f:
                img = f.read()
            
            if img is None:
                return False, f"图片读取失败:{picPath}!"

            pattern = b"\[type:(\d+)\]"
            match = re.findall(pattern, img)
            if len(match) > 0:
                type_id = int(match[0].decode("utf-8"))
                return True, int(type_id)
            else:
                return False, f"图片类型解析失败:{picPath}!"
            
        except Exception as e:
            traceback.print_exc()
            return False, f"解析图片类型出现异常:{str(e)}"

    def insert_pic_to_excel(self, ws:object, cellCol:str, cellRow: str, img_path:str) -> bool:
        """
        往报告对应的单元格插入图片
        :param ws: 工作表
        :param cellCol: 单元格-列名
        :param cellRow: 单元格-行名
        :param img_path: 图片路径
        :return bool: 是否执行成功
        """
        try:
            # 加载要插入的图片
            if not os.path.exists(img_path):
                print(f"图片路径不存在:{img_path}")
            img = IMG(img_path)

            # 设置图片位置
            img.anchor = f"{cellCol}{cellRow}"

            # 获取单元格的宽度和高度
            cell_width = ws.column_dimensions[cellCol].width
            cell_height = ws.row_dimensions[int(cellRow)].height

            # 计算图片的宽度和高度（需将点转为英寸）
            ratio_ratio = min(cell_width / img.width * 7, cell_height / img.height * 7)
            img.width = int(img.width * ratio_ratio)
            img.height = int(img.height * ratio_ratio)

            # 插入单元格
            ws.add_image(img)
            return True
        except Exception as e:
            traceback.print_exc()
            print(f"往excel中插入图{img_path}片出现异常:{e}!")
            return False

    def smart_data_process(self) -> [bool, str]:
        """
        处理原始数据
        :return: bool, str
        """
        from collections import defaultdict
        try:
            i = 0
            for sub_res in self.raw_data["testResultList"]:
                errMsg = ""
                resDict = {
                    "errMsg": "",
                    "testDataDict": {},
                    "trueDataDict": {}
                }
                print(f"正在处理第{i}个视频数据...")
                picDict = defaultdict(int)
                try:
                    i += 1    
                    video_url = sub_res["video_url"]
                    video_name = sub_res["video_name"]
                    specification = sub_res.get("specification", "")
                    specificationDesc = sub_res.get("specificationDesc", "")
                    videoNumber = sub_res.get("videoNumber", "")
                    videoDesc = sub_res.get("videoDesc", "")
                    
                    # 获取真值
                    trueData = self.true_data.get(video_url, {})
                    if len(trueData) == 0:
                        errMsg += f"真值数据为空,报告中无法填充!\n"
                    resDict["trueDataDict"] = trueData
                    
                    if sub_res.get("result", "") != "P":
                        errMsg += f'测试视频{video_name}测试为{sub_res.get("result", "")},跳过数据统计!\n'
                        print(errMsg)
                        resDict["errMsg"] = errMsg
                        continue

                    blankRes = {
                        "Human": 0,
                        "Vehicle": 0,
                        "NonVehicle": 0,
                        "Animal": 0,
                        "Bird": 0,
                        "SmallAnimal": 0,
                        "BigAnimal": 0,
                        "Others": 0,
                        "Total": 0,
                        "Unknown": 0
                    }
                    result = sub_res["resultDetail"]
                    picDir = sub_res["data_dir"]
                    for alarm in result:
                        picPath = alarm.get("PicPath", "")
                        if picPath == "":
                            errMsg += f"时间为{alarm.get('AbsTime'), ''}的报警数据存在PicPath为空,无法识别检测类型,跳过该条数据!\n"
                            continue
                        
                        if not os.path.exists(picPath):
                            print(f"图片路径不存在:{picPath}")
                            picPath = os.path.join(picDir, os.path.basename(picPath))
                        if not os.path.exists(picPath):
                            errMsg += f"图片路径不存在:{picPath}!\n"
                            continue
                        if picDict[picPath] > 0:
                            msg = f"图片{picPath}已处理过,跳过该条数据!\n"
                            print(msg)
                            continue
                        picDict[picPath] += 1
                        typeFlag, typeMsg = self.vcaSmart_resolve_pic(picPath)
                        if not typeFlag:
                            errMsg += f"{typeMsg}\n"
                            continue
                        
                        if typeMsg not in self.SMART_TARGET_TYPE_DICT.keys():
                            blankRes["unknown"] += 1
                        else:
                            targetType = self.SMART_TARGET_TYPE_DICT[typeMsg]
                            blankRes[targetType] += 1
                            
                    blankRes["Total"] = sum(blankRes.values())
                    resDict["testDataDict"] = blankRes
                except Exception as e:
                    traceback.print_exc()
                    errMsg += f"处理测试视频{video_name}出现异常:{str(e)}!\n"
                    resDict["errMsg"] = errMsg
                finally:
                    if resDict["testDataDict"].get("Unknown", 0) > 0:
                        errMsg += f'存在{resDict["testDataDict"]["Unknown"]}条未知类型数据,请检查!\n'
                    resDict["errMsg"] = errMsg
                    self.processed_data[str(i)] = {}
                    self.processed_data[str(i)]["videoInfo"] = {
                        "video_url": video_url,
                        "video_name": video_name,
                        "specification": specification,
                        "specificationDesc": specificationDesc,
                        "videoNumber": videoNumber,
                        "videoDesc": videoDesc,
                    }
                    self.processed_data[str(i)]["processData"] = resDict
            if self.report_file_path != "":
                reportJsonPath = self.report_file_path.replace(".xlsx", ".json")
                with open(reportJsonPath, "w") as f:
                    json.dump(self.processed_data, f, indent=4, ensure_ascii=False)
                print(f"导出json文件成功:{reportJsonPath}")
            else:
                print("报告文件路径为空,无法导出json文件!")
            return True, f"处理原始数据成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"处理原始数据出现异常:{str(e)}!"

    def xlsx_cell_style_set(
            self,
            cell_object:object,
            font_style:str="微软雅黑",
            font_size:int=8,
            align_h:str="center",
            align_v:str="center"
    ) -> None:
        """
        设置单元格样式
        :params
            cell_object: 单元格对象
            font_style: 字体样式
            font_size: 字体大小
            align_h: 水平对齐方式
            align_v: 垂直对齐方式
        :return: None
        """
        try:
            cell_object.font = Font(name=font_style, size=font_size)
            cell_object.alignment = Alignment(horizontal=align_h, vertical=align_v)
            side = Side(style="medium", color=Color(index=0))
            cell_object.border = Border(side, side, side, side)
        except Exception as e:
            traceback.print_exc()
            return False, f"设置单元格样式出现异常:{str(e)}!"

    def xlsx_clean_col_data(self, sheet:object, col:int, start_row:int, end_row:int) -> None:
        """
        清空指定列的数据
        :params
            sheet: 工作表对象
            col: 列号
            start_row: 起始行
            end_row: 结束行
        :return
            bool, str 执行结果，执行信息
        """
        try:
            # 如果col是字母类型 则转换为int
            if isinstance(col, str):
                col = column_index_from_string(col)
            for i in range(start_row, end_row+1):
                sheet.cell(row=i, column=col).value = None
            return True, f"清空{col}列的数据成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"清空指定列的数据出现异常:{str(e)}!"

    def get_report_info(self)-> [bool, str]:
        """'
        获取云函数配置的智能能力信息
        """
        try:
            infoFLag, infoMsg = service_cfg_general("FVTT_REPORT_CONFIG_INFO")
            if not infoFLag:
                return False, infoMsg
            return True, infoMsg
        except Exception as e:
            traceback.print_exc()
            msg = f"获取云函数配置智能能力信息异常:{e}"
            return False, msg

    def smart_data_write(self) -> [bool, str]:
        """
        周界智能过视频结果写入
        """
        returnMsg = ""
        returnFlag = ""
        try:
            # 报告总览
            # 1.设备型号
            model = self.raw_data.get("deviceInfo", {}).get("model", "")
            cellIndex = self.SMART_XLSX_INDEX["1"]["cellIndex"]["model"]
            sheet = self.xlsx_obj["报告总览"]
            sheet[cellIndex].value = model

            # 2.版本程序
            firmwareVersion = self.raw_data.get("deviceInfo", {}).get("firmwareVersion", "")
            cellIndex = self.SMART_XLSX_INDEX["1"]["cellIndex"]["firmwareVersion"]
            sheet = self.xlsx_obj["报告总览"]
            sheet[cellIndex].value = firmwareVersion

            # 3.规格
            platformName = self.raw_data.get("deviceInfo", {}).get("platformName", "")
            specification = f"""平台:{platformName}\r\n检测分辨率:\r\n算法:\r\n镜头:\r\n图像技术:\r\n补光:\r\n"""
            cellIndex = self.SMART_XLSX_INDEX["1"]["cellIndex"]["platformName"]
            sheet = self.xlsx_obj["报告总览"]
            sheet[cellIndex].value = specification

            # 测试数据
            sheet = self.xlsx_obj["测试数据"]
            columnIndexDict = self.SMART_XLSX_INDEX["7"]["columnIndex"]
            startRow = self.SMART_XLSX_INDEX["7"]["startRowIndex"]
            for i, data in self.processed_data.items():
                # 测试规格编号
                sheet[f'{columnIndexDict["specification"]}{startRow}'].value = data.get("videoInfo", {}).get(
                    "specification", "")
                # 测试规格描述
                sheet[f'{columnIndexDict["specificationDesc"]}{startRow}'].value = data.get("videoInfo", {}).get(
                    "specificationDesc", "")
                # 测试素材编号
                sheet[f'{columnIndexDict["videoNumber"]}{startRow}'].value = data.get("videoInfo", {}).get(
                    "videoNumber", "")
                # 测试素材描述
                sheet[f'{columnIndexDict["videoDesc"]}{startRow}'].value = data.get("videoInfo", {}).get(
                    "videoDesc", "")
                # 测试链接url
                sheet[f'{columnIndexDict["video_url"]}{startRow}'].value = data.get("videoInfo", {}).get(
                    "video_url", "")

                # 投入目标数
                sheet[f'{columnIndexDict["trueHuman"]}{startRow}'].value = data.get("processData", {}).get("trueDataDict", {}).get(
                    "Human", "")
                sheet[f'{columnIndexDict["trueNonVehicle"]}{startRow}'].value = data.get("processData", {}).get("trueDataDict", {}).get(
                    "NonVehicle", "")
                sheet[f'{columnIndexDict["trueVehicle"]}{startRow}'].value = data.get("processData", {}).get("trueDataDict", {}).get(
                    "Vehicle", "")
                sheet[f'{columnIndexDict["trueAnimal"]}{startRow}'].value = data.get("processData", {}).get("trueDataDict", {}).get(
                    "Animal", "")
                sheet[f'{columnIndexDict["trueBird"]}{startRow}'].value = data.get("processData", {}).get("trueDataDict", {}).get(
                    "Bird", "")
                sheet[f'{columnIndexDict["trueSmallAnimal"]}{startRow}'].value = data.get("processData", {}).get("trueDataDict", {}).get(
                    "SmallAnimal", "")
                sheet[f'{columnIndexDict["trueBigAnimal"]}{startRow}'].value = data.get("processData", {}).get("trueDataDict", {}).get(
                    "BigAnimal", "")
                sheet[f'{columnIndexDict["trueOthers"]}{startRow}'].value = data.get("processData", {}).get("trueDataDict", {}).get(
                    "Others", "")
                sheet[f'{columnIndexDict["trueTotal"]}{startRow}'].value = data.get("processData", {}).get("trueDataDict", {}).get(
                    "Total", "")

                # 告警目标数
                sheet[f'{columnIndexDict["testHuman"]}{startRow}'].value = data.get("processData", {}).get("testDataDict", {}).get(
                    "Human", "")
                sheet[f'{columnIndexDict["testNonVehicle"]}{startRow}'].value = data.get("processData", {}).get("testDataDict", {}).get(
                    "NonVehicle", "")
                sheet[f'{columnIndexDict["testVehicle"]}{startRow}'].value = data.get("processData", {}).get("testDataDict", {}).get(
                    "Vehicle", "")
                sheet[f'{columnIndexDict["testAnimal"]}{startRow}'].value = data.get("processData", {}).get("testDataDict", {}).get(
                    "Animal", "")
                sheet[f'{columnIndexDict["testBird"]}{startRow}'].value = data.get("processData", {}).get("testDataDict", {}).get(
                    "Bird", "")
                sheet[f'{columnIndexDict["testSmallAnimal"]}{startRow}'].value = data.get("processData", {}).get("testDataDict", {}).get(
                    "SmallAnimal", "")
                sheet[f'{columnIndexDict["testBigAnimal"]}{startRow}'].value = data.get("processData", {}).get("testDataDict", {}).get(
                    "BigAnimal", "")
                sheet[f'{columnIndexDict["testOthers"]}{startRow}'].value = data.get("processData", {}).get("testDataDict", {}).get(
                    "Others", "")
                sheet[f'{columnIndexDict["testTotal"]}{startRow}'].value = data.get("processData", {}).get("testDataDict", {}).get(
                    "Total", "")

                # 错误日志
                sheet[f'{columnIndexDict["errMsg"]}{startRow}'].value = data.get("processData", {}).get(
                    "errMsg", "")

            return True, f"【Smart智能】数据写入报告成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"数据写入报告出现异常:{str(e)}!"
        finally:
            # 保存文件
            self.xlsx_obj.save(self.report_file_path)

    def smart_report_export(self, subClassType: "TN") -> None:
        """
        周界智能过视频测试自动化报告导出
        """
        returnMsg = ""
        returnFlag = False
        try:
            if self.VCA_NAME_INDEX[self.vca] != self.raw_data.get("VCA"):
                returnMsg += f"【{self.vca}】测试原始数据中的VCA字段与工具所选智能不一致，请检查!"
                return returnFlag, returnMsg

            # 1、创建报告
            create_flag, create_msg = self.create_result_xlsx()
            if not create_flag:
                returnMsg += create_msg
                return returnFlag, returnMsg

            # 2、数据处理
            process_flag, process_msg = self.smart_data_process()
            if not process_flag:
                returnMsg += process_msg
                return returnFlag, returnMsg

            # 3、数据写入报告
            write_flag, write_msg = self.smart_data_write()
            if not write_flag:
                returnMsg += write_msg
                return returnFlag, returnMsg

            returnFlag = True
            returnMsg = f"【Smart智能】过视频测试报告导出成功!"
            return returnFlag, returnMsg
        except Exception as e:
            traceback.print_exc()
            returnMsg += f"【Smart智能】导出过视频测试报告出现异常:{str(e)}!"
            return returnFlag, returnMsg
        finally:
            if not returnFlag:
                self.show_message_signal.emit(2, returnMsg)
            self.result_info_signal.emit(8, returnFlag, returnMsg, {})
            if returnFlag:
                self.result, self.msg = "P", returnMsg
            else:
                self.result, self.msg = "F", returnMsg

    def smart_load_true_data(self, filePath: str) -> [bool, str]:
        """
        加载真值数据
        """
        true_data_dict = AutoVivification()
        try:
            if not os.path.exists(filePath):
                msg = f"【Smart智能】真值数据文件不存在:{filePath}!"
                return False, msg

            xlsx_obj = openpyxl.load_workbook(filePath, data_only=True)
            sheetIndex = self.SMART_TRUE_DATA_XLSX_INDEX["1"]["columnIndex"]
            sheet = xlsx_obj[self.SMART_TRUE_DATA_XLSX_INDEX["1"]["sheetName"]]
            startRow = self.SMART_TRUE_DATA_XLSX_INDEX["1"]["startRowIndex"]

            for index in range(startRow, sheet.max_row + 1):
                videoUrl = sheet[f"{sheetIndex['videoUrl']}{index}"].value
                true_data_dict[videoUrl] = {}
                true_data_dict[videoUrl]["Human"] = sheet[f"{sheetIndex['Human']}{index}"].value
                true_data_dict[videoUrl]["NonVehicle"] = sheet[f"{sheetIndex['NonVehicle']}{index}"].value
                true_data_dict[videoUrl]["Vehicle"] = sheet[f"{sheetIndex['Vehicle']}{index}"].value
                true_data_dict[videoUrl]["Animal"] = sheet[f"{sheetIndex['Animal']}{index}"].value
                true_data_dict[videoUrl]["Bird"] = sheet[f"{sheetIndex['Bird']}{index}"].value
                true_data_dict[videoUrl]["SmallAnimal"] = sheet[f"{sheetIndex['SmallAnimal']}{index}"].value
                true_data_dict[videoUrl]["BigAnimal"] = sheet[f"{sheetIndex['BigAnimal']}{index}"].value
                true_data_dict[videoUrl]["Others"] = sheet[f"{sheetIndex['Others']}{index}"].value
                true_data_dict[videoUrl]["Total"] = sheet[f"{sheetIndex['Total']}{index}"].value
            self.true_data = true_data_dict
            return True, "【Smart智能】加载真值数据成功!"
        except Exception as e:
            traceback.print_exc()
            msg = f"【Smart智能】加载真值数据出现异常:{str(e)}!"
            return False, msg

    def physicalTraining_data_write(self) -> [bool, str]:
        """
        将处理后的数据写入报告中
        :params None
        :return: bool, str
        """
        try:
            video_name_column = self.SHEET_INDEX_DICT["PhysicalTraining"]["COLUMNS"]["video_name"]
            true_value_column = self.SHEET_INDEX_DICT["PhysicalTraining"]["COLUMNS"]["true_value"]
            result_column = self.SHEET_INDEX_DICT["PhysicalTraining"]["COLUMNS"]["result"]
            result_msg_vaild_column = self.SHEET_INDEX_DICT["PhysicalTraining"]["COLUMNS"]["result_msg_vaild"]
            result_msg_invaild_column = self.SHEET_INDEX_DICT["PhysicalTraining"]["COLUMNS"]["result_msg_invaild"]
            start_row_index = self.SHEET_INDEX_DICT["PhysicalTraining"]["START_ROW"]
            for hash_name, data in self.processed_data.items():
                if start_row_index >= 29:
                    self.sheet.insert_rows(start_row_index, 1)
                    self.xlsx_obj.save(self.report_file_path)
                self.sheet.cell(start_row_index, video_name_column).value = data["video_name"]
                self.sheet.cell(start_row_index, result_column).value = data["result"]
                self.sheet.cell(start_row_index, result_msg_vaild_column).value = data["result_msg_vaild"]
                self.sheet.cell(start_row_index, result_msg_invaild_column).value = data["result_msg_invaild"]
                # self.sheet.cell(true_value_column, index).value = data["true_value"]  # 这个暂时没有
                start_row_index += 1

                # 设置单元格格式
                self.xlsx_cell_style_set(self.sheet.cell(video_name_column, start_row_index))
                self.xlsx_cell_style_set(self.sheet.cell(result_column, start_row_index))
                self.xlsx_cell_style_set(self.sheet.cell(result_msg_vaild_column, start_row_index))
                self.xlsx_cell_style_set(self.sheet.cell(result_msg_invaild_column, start_row_index))
            return True, f"数据写入报告成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"数据写入报告出现异常:{str(e)}!"
        finally:
            # 保存文件
            self.xlsx_obj.save(self.report_file_path)

    def physicalTraining_report_export(self) -> None:
        """
        体育考过视频导出报告
        :params None
        :return: None
        """
        returnMsg = ""
        returnFlag = False
        try:
            # 1、创建报告
            create_flag, create_msg = self.create_result_xlsx()
            if not create_flag:
                returnMsg += create_msg
                return returnFlag, returnMsg

            # 2、加载原始数据
            load_flag, load_msg = self.load_raw_data(self.raw_data_path)
            if not load_flag:
                returnMsg += load_msg
                return returnFlag, returnMsg

            # 3、数据处理
            process_flag, process_msg = self.physicalTraining_data_process(load_msg)
            if not process_flag:
                returnMsg += process_msg
                return returnFlag, returnMsg

            # 4、数据写入报告
            write_flag, write_msg = self.physicalTraining_data_write()
            if not write_flag:
                returnMsg += write_msg
                return returnFlag, returnMsg

            returnFlag = True
            returnMsg = f"体育考过视频测试报告导出成功!"
            return returnFlag, returnMsg
        except Exception as e:
            traceback.print_exc()
            returnMsg += f"体育考过视频导出报告出现异常:{str(e)}!"
            return returnFlag, returnMsg
        finally:
            if not returnFlag:
                self.show_message_signal.emit(2, returnMsg)
            self.result_info_signal.emit(8, returnFlag, returnMsg, {})
            if returnFlag:
                self.result, self.msg = "P", returnMsg
            else:
                self.result, self.msg = "F", returnMsg

    def riverwayGaugeReading_load_true_data(self, filePath: str) -> [bool, str]:
        """
        加载真值数据
        """
        true_data_dict = AutoVivification()
        errMsg = ""
        try:
            if not os.path.exists(filePath):
                msg = f"【{self.vca}】真值数据文件不存在:{filePath}!"
                return False, msg

            xlsx_obj = openpyxl.load_workbook(filePath, data_only=True)
            sheetIndex = self.RIVERWAYGAUGEREADING_TRUE_DATA_XLSX_INDEX["7"]["columnIndex"]
            sheet = xlsx_obj[self.RIVERWAYGAUGEREADING_TRUE_DATA_XLSX_INDEX["7"]["sheetName"]]
            startRow = self.RIVERWAYGAUGEREADING_TRUE_DATA_XLSX_INDEX["7"]["startRowIndex"]

            for index in range(startRow, sheet.max_row + 1):
                videoUrl = sheet[f"{sheetIndex['videoUrl']}{index}"].value
                if videoUrl is None or videoUrl == "":
                    continue
                true_data_dict[videoUrl] = {}
                trueValue = sheet[f"{sheetIndex['trueValue']}{index}"].value
                trueValueList = str(trueValue).split("-")
                if len(trueValueList) == 2:
                    try:
                        Min = float(trueValueList[0])
                        Max = float(trueValueList[1])
                        true_data_dict[videoUrl]["Min"] = Min
                        true_data_dict[videoUrl]["Max"] = Max
                    except Exception as e:
                        msg = f"视频{videoUrl}真值数据格式错误:{trueValue}!"
                        print(msg)
                        errMsg += msg
                elif trueValue is None or trueValue == "" or None in trueValueList:
                    msg = f"视频{videoUrl}真值数据格式错误:{trueValue}!"
                    print(msg)
                    errMsg += msg
                    continue
                else:
                    msg = f"视频{videoUrl}真值数据格式错误:{trueValue}!"
                    print(msg)
                    errMsg += msg
                    continue
            self.true_data = true_data_dict
            if errMsg != "":
                return True, errMsg
            return True, f"【{self.vca}】加载真值数据成功!"
        except Exception as e:
            traceback.print_exc()
            msg = f"【{self.vca}】加载真值数据出现异常:{str(e)}!"
            return False, msg

    def riverwayGaugeReading_data_process(self) -> [bool, str]:
        """
        处理原始数据
        :return bool, str
        """
        from collections import defaultdict
        pattern = r'water_truth_value\s*([+-]?\d*\.?\d+(?:[eE][+-]?\d+)?)[^\d]*?'
        try:
            i = 0
            for sub_res in self.raw_data["testResultList"]:
                errMsg = ""
                resDict = {
                    "errMsg": "",
                    "testDataDict": {},
                    "trueDataDict": {}
                }
                print(f"正在处理第{i}个视频数据...")
                picDict = defaultdict(int)
                try:
                    i += 1
                    video_url = sub_res["video_url"]
                    video_name = sub_res["video_name"]
                    specification = sub_res.get("specification", "")
                    specificationDesc = sub_res.get("specificationDesc", "")
                    videoNumber = sub_res.get("videoNumber", "")
                    videoDesc = sub_res.get("videoDesc", "")

                    # 获取真值
                    trueData = self.true_data.get(video_url, {})
                    if len(trueData) == 0:
                        errMsg += f"真值数据为空,报告中无法填充!\n"
                    resDict["trueDataDict"] = trueData

                    result = sub_res["resultDetail"]
                    blankRes = {
                        "Min": 9999,
                        "Max": -9999,
                    }
                    sshLog = sub_res.get("sshLog", "")
                    if sshLog == "":
                        errMsg += f"测试视频{video_name}的ssh日志为空,无法解析!\n"
                        print(errMsg)
                        resDict["errMsg"] = errMsg
                        continue
                    sshLogList = []
                    sshLogDir = os.path.dirname(sshLog)
                    # 查询该目录下文件名包含ssh_log.txt的所有文件（因为日志会分片）
                    for root, dirs, files in os.walk(sshLogDir):
                        for file in files:
                            if "ssh_log" in file:
                                sshLog = os.path.join(root, file)
                                sshLogList.append(sshLog)
                    
                    if len(sshLogList) == 0:
                        errMsg += f"测试视频{video_name}的ssh日志为空,无法解析!\n"
                        print(errMsg)
                        resDict["errMsg"] = errMsg
                        continue
                        
                    waterLevelValueTotal = []
                    subErrMsg = ""
                    for sshLog in sshLogList:
                        with open(sshLog, "r") as f:
                            DATA = f.read()
    
                        # 使用findall查找所有匹配的数值
                        matches = re.findall(pattern, DATA)
                        # 将匹配到的字符串转换为浮点数
                        # 注意：直接转换可能遇到空字符串，先用列表推导式过滤
                        try:
                            water_values = [float(match) for match in matches if match]
                            waterLevelValueTotal += water_values
                            print(f"{sshLog}成功提取到的数值列表：{water_values}")
                        except ValueError as e:
                            subErrMsg += f"转换数值时出错:{e},原始匹配结果: {matches}"
                            print(subErrMsg)
                            continue
    
                        # 同时看到匹配的原始上下文，可以使用finditer
                        # print("\n--- 详细匹配信息 ---")
                        # for match in re.finditer(pattern, sshLog):
                        #     # match.group(0) 是整个匹配的字符串
                        #     # match.group(1) 是第一个捕获组，即我们的数值
                        #     full_match = match.group(0)
                        #     number_str = match.group(1)
                        #     print(f"完整匹配: '{full_match}' -> 提取数值: '{number_str}'")
                      
                    if subErrMsg != "":
                        errMsg += f"{subErrMsg}\n"
                        print(errMsg)
                        resDict["errMsg"] = errMsg
                        continue
                    if len(waterLevelValueTotal ) > 0:
                        blankRes["Min"] = min(waterLevelValueTotal)
                        blankRes["Max"] = max(waterLevelValueTotal)
                    resDict["testDataDict"] = blankRes
                except Exception as e:
                    traceback.print_exc()
                    errMsg += f"处理测试视频{video_name}出现异常:{str(e)}!\n"
                    resDict["errMsg"] = errMsg
                finally:
                    if resDict["testDataDict"].get("Min") == 9999 or resDict["testDataDict"].get("Max") == -9999:
                        errMsg += f'未在ssh日志中获取到水位检测值，请排查!\n'
                    resDict["errMsg"] = errMsg
                    self.processed_data[str(i)] = {}
                    self.processed_data[str(i)]["videoInfo"] = {
                        "video_url": video_url,
                        "video_name": video_name,
                        "specification": specification,
                        "specificationDesc": specificationDesc,
                        "videoNumber": videoNumber,
                        "videoDesc": videoDesc,
                    }
                    self.processed_data[str(i)]["processData"] = resDict
            if self.report_file_path != "":
                reportJsonPath = self.report_file_path.replace(".xlsx", ".json")
                with open(reportJsonPath, "w") as f:
                    json.dump(self.processed_data, f, indent=4, ensure_ascii=False)
                print(f"导出json文件成功:{reportJsonPath}")
            else:
                print("报告文件路径为空,无法导出json文件!")
            return True, f"处理原始数据成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"处理原始数据出现异常:{str(e)}!"

    def riverwayGaugeReading_data_write(self):
        """
        水位观测智能测试报告结果写入
        """
        returnMsg = ""
        returnFlag = False
        testDataSheetIndex = "5"
        try:
            # 1.报告总览
            model = self.raw_data.get("deviceInfo", {}).get("model", "")
            cellIndex = self.RIVERWAYGAUGEREADING_XLSX_INDEX["1"]["cellIndex"]["model"]
            sheet = self.xlsx_obj["报告总览"]
            sheet[cellIndex].value = model

            # 2.版本程序
            firmwareVersion = self.raw_data.get("deviceInfo", {}).get("firmwareVersion", "")
            cellIndex = self.RIVERWAYGAUGEREADING_XLSX_INDEX["1"]["cellIndex"]["firmwareVersion"]
            sheet = self.xlsx_obj["报告总览"]
            sheet[cellIndex].value = firmwareVersion

            # 3.平台
            platformName = self.raw_data.get("deviceInfo", {}).get("platformName", "")
            specification = f"""平台: {platformName}\r\n算法版本: ****\r\n镜头: ****\r\nsensor:****"""
            cellIndex = self.RIVERWAYGAUGEREADING_XLSX_INDEX["1"]["cellIndex"]["platformName"]
            sheet = self.xlsx_obj["报告总览"]
            sheet[cellIndex].value = specification

            # 4.测试数据
            dataSheetName = self.RIVERWAYGAUGEREADING_XLSX_INDEX[testDataSheetIndex]["sheetName"]
            sheet = self.xlsx_obj[dataSheetName]
            columnIndexDict = self.RIVERWAYGAUGEREADING_XLSX_INDEX[testDataSheetIndex]["columnIndex"]
            startRow = self.RIVERWAYGAUGEREADING_XLSX_INDEX[testDataSheetIndex]["startRowIndex"]

            # 清空模板中的测试数据
            clean_col_key_list = self.RIVERWAYGAUGEREADING_XLSX_INDEX[testDataSheetIndex][
                "cleanDataColIndexList"]
            max_row = sheet.max_row
            for col_key in clean_col_key_list:
                cleanFlag, cleanMsg = self.xlsx_clean_col_data(sheet, col_key, startRow, max_row)
                if not cleanFlag:
                    returnMsg += f"【{self.vca}】报告模板{dataSheetName}中{col_key}列数据写入前清空失败:{cleanMsg}!\n"
                else:
                    print(cleanMsg)

            index = 1
            for i, data in self.processed_data.items():
                # 测试规格编号
                sheet[f'{columnIndexDict["specification"]}{startRow}'].value = data.get("videoInfo", {}).get(
                    "specification", "")
                # 测试规格描述
                sheet[f'{columnIndexDict["specificationDesc"]}{startRow}'].value = data.get("videoInfo", {}).get(
                    "specificationDesc", "")
                # 测试素材编号
                sheet[f'{columnIndexDict["videoNumber"]}{startRow}'].value = data.get("videoInfo", {}).get(
                    "videoNumber", index)
                # 测试素材描述
                sheet[f'{columnIndexDict["videoDesc"]}{startRow}'].value = data.get("videoInfo", {}).get(
                    "videoDesc", "")
                # 测试链接url
                sheet[f'{columnIndexDict["video_url"]}{startRow}'].value = data.get("videoInfo", {}).get(
                    "video_url", "")
                # 测试结果数据
                Min = data.get("processData", {}).get("testDataDict", {}).get("Min", 9999)
                Max = data.get("processData", {}).get("testDataDict", {}).get("Max", -9999)
                testValue = f"{Min}-{Max}"
                sheet[f'{columnIndexDict["testValue"]}{startRow}'].value = testValue

                TrueMin = data.get("processData", {}).get("trueDataDict", {}).get("Min", None)
                TrueMax = data.get("processData", {}).get("trueDataDict", {}).get("Max", None)
                if not TrueMin or not TrueMax:
                    print(f"【{self.vca}】测试数据中无真实值,无法进行对比,请输入真值文件!")
                else:
                    passFlag = "准确" if TrueMin <= Min and TrueMax >= Max else "不准确"
                    sheet[f'{columnIndexDict["passFlag"]}{startRow}'].value = passFlag
                    trueValue = f"{TrueMin}-{TrueMax}"
                    sheet[f'{columnIndexDict["trueValue"]}{startRow}'].value = trueValue
                index += 1
                startRow += 1
            return True, f"【{self.vca}】数据写入报告成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"数据写入报告出现异常:{str(e)}!"
        finally:
            # 保存文件
            self.xlsx_obj.save(self.report_file_path)

    def riverwayGaugeReading_report_export(self, subClassType: "TN") -> None:
        """
        水位观测智能测试报告导出
        """
        returnMsg = ""
        returnFlag = False
        try:
            if self.VCA_NAME_INDEX[self.vca] != self.raw_data.get("VCA"):
                returnMsg += f"【{self.vca}】测试原始数据中的VCA字段与工具所选智能不一致，请检查!"
                return returnFlag, returnMsg
            # 1.创建报告
            create_flag, create_msg = self.create_result_xlsx()
            if not create_flag:
                returnMsg += create_msg
                return returnFlag, returnMsg

            # 2.数据处理
            process_flag, process_msg = self.riverwayGaugeReading_data_process()
            if not process_flag:
                returnMsg += process_msg
                return returnFlag, returnMsg

            # 3.数据写入报告
            write_flag, write_msg = self.riverwayGaugeReading_data_write()
            if not write_flag:
                returnMsg += write_msg
                return returnFlag, returnMsg

            returnFlag = True
            returnMsg = f"【{self.vca}】过视频测试报告导出成功!"
            return returnFlag, returnMsg
        except Exception as e:
            traceback.print_exc()
            returnMsg += f"【{self.vca}】导出过视频测试报告出现异常:{str(e)}!"
            return returnFlag, returnMsg
        finally:
            if not returnFlag:
                self.show_message_signal.emit(2, returnMsg)
            self.result_info_signal.emit(8, returnFlag, returnMsg, {})
            if returnFlag:
                self.result, self.msg = "P", returnMsg
            else:
                self.result, self.msg = "F", returnMsg

    def PhysicalTraining_solidBallSport_load_true_data(self, filePath: str) -> [bool, str]:
        """
        实心球训练真值读取
        """
        true_data_dict = AutoVivification()
        errMsg = ""
        try:
            if not os.path.exists(filePath):
                msg = f"【{self.vca}】真值数据文件不存在:{filePath}!"
                return False, msg

            if self.subClassType == "TN":
                sheetIndex = "5"
            elif self.subClassType == "FN":
                sheetIndex = "6"
            else:
                return False, f"【{self.vca}】未知的子类类型:{self.subClassType}!"

            xlsx_obj = openpyxl.load_workbook(filePath, data_only=True)
            sheet = xlsx_obj[self.PHYSICALTRAINING_SOLIDBALLSPORT_XLSX_INDEX[sheetIndex]["sheetName"]]
            startRow = self.PHYSICALTRAINING_SOLIDBALLSPORT_XLSX_INDEX[sheetIndex]["startRowIndex"]
            sheetDict = self.PHYSICALTRAINING_SOLIDBALLSPORT_XLSX_INDEX[sheetIndex]["columnIndex"]

            for index in range(startRow, sheet.max_row + 1):
                videoUrl = sheet[f"{sheetDict['video_url']}{index}"].value
                if videoUrl is None or videoUrl == "":
                    continue
                true_data_dict[videoUrl] = {}
                if self.subClassType == "TN":
                    trueValue = sheet[f"{sheetDict['trueValue']}{index}"].value
                    if trueValue is None or trueValue == "":
                        msg = f"视频{videoUrl}真值数据格式错误:{trueValue}!"
                        print(msg)
                        errMsg += msg + "\n"
                        continue
                    try:
                        trueValue = float(trueValue)
                    except Exception as e:
                        msg = f"视频{videoUrl}真值数据格式错误:{trueValue}!"
                        print(msg)
                        trueValue = -9999

                    if trueValue == -9999:
                        msg = f"视频{videoUrl}真值数据格式错误:{trueValue}!"
                        print(msg)
                        errMsg += msg
                        continue
                    true_data_dict[videoUrl]["trueValue"] = trueValue

                true_data_dict[videoUrl]["rowIndex"] = index
            self.true_data = true_data_dict
            if errMsg != "":
                return True, errMsg
            return True, f"【{self.vca}】加载真值数据成功!"
        except Exception as e:
            traceback.print_exc()
            msg = f"【{self.vca}】加载真值数据出现异常:{str(e)}!"
            return False, msg

    def PhysicalTraining_solidBallSport_TN_data_process(self) -> [bool, str]:
        """
        实心球训练智能测试数据预处理
        :return:
        """
        from collections import defaultdict
        try:
            i = 0
            for sub_res in self.raw_data["testResultList"]:
                errMsg = ""
                resDict = {
                    "errMsg": "",
                    "testDataDict": {},
                    "trueDataDict": {}
                }
                print(f"正在处理第{i}个视频数据...")
                maxRecord = -9999
                try:
                    i += 1
                    video_url = sub_res["video_url"]
                    video_name = sub_res["video_name"]
                    specification = sub_res.get("specification", "")
                    specificationDesc = sub_res.get("specificationDesc", "")
                    videoNumber = sub_res.get("videoNumber", "")
                    videoDesc = sub_res.get("videoDesc", "")

                    # 获取真值
                    trueData = self.true_data.get(video_url, {})
                    if len(trueData) == 0:
                        errMsg += f"真值数据为空,报告中无法填充!\n"
                    resDict["trueDataDict"]= trueData

                    # 处理测试数据
                    resultList = sub_res["resultDetail"]
                    for result in resultList:
                        grade = result.get("grades")
                        if grade is None:
                            continue
                            
                        try:
                            grade = float(grade)
                        except Exception as e:
                            traceback.print_exc()
                            msg = f"将报警成绩字段转换为float类型出现异常：{e}！"
                            print(msg)
                            continue

                        maxRecord = max(maxRecord, grade)
                    resDict["testDataDict"]["grade"] = maxRecord
                except Exception as e:
                    traceback.print_exc()
                    errMsg += f"处理测试视频{video_name}出现异常:{str(e)}!\n"
                    resDict["errMsg"] = errMsg
                finally:
                    if resDict["testDataDict"].get("grade") == -9999:
                        errMsg += f'未在报警中获取到成绩grade字段，请排查!\n'
                    resDict["errMsg"] = errMsg
                    self.processed_data[str(i)] = {}
                    self.processed_data[str(i)]["videoInfo"] = {
                        "video_url": video_url,
                        "video_name": video_name,
                        "specification": specification,
                        "specificationDesc": specificationDesc,
                        "videoNumber": videoNumber,
                        "videoDesc": videoDesc,
                    }
                    self.processed_data[str(i)]["processData"] = resDict

            testUrl = [data["videoInfo"]["video_url"] for data in self.processed_data.values()]
            trueUrl = [key for key in self.true_data.keys()]
            if len(set(testUrl).intersection(set(trueUrl))) == 0:
                return False, f"测试视频url与报告模板url不匹配,无法导出报告!"
            return True, f"【{self.vca}】实心球训练智能测试[TN]数据预处理成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"【{self.vca}】实心球训练智能测试[TN]数据预处理出现异常:{str(e)}!"
        
    def PhysicalTraining_solidBallSport_FN_data_process(self) -> [bool, str]:
        from collections import defaultdict
        try:
            i = 0
            for sub_res in self.raw_data["testResultList"]:
                errMsg = ""
                resDict = {
                    "errMsg": "",
                    "testDataDict": {},
                    "trueDataDict": {}
                }
                print(f"正在处理第{i}个视频数据...")
                maxRecord = -9999
                try:
                    i += 1
                    video_url = sub_res["video_url"]
                    video_name = sub_res["video_name"]
                    specification = sub_res.get("specification", "")
                    specificationDesc = sub_res.get("specificationDesc", "")
                    videoNumber = sub_res.get("videoNumber", "")
                    videoDesc = sub_res.get("videoDesc", "")

                    # 获取真值
                    trueData = self.true_data.get(video_url, {})
                    if len(trueData) == 0:
                        errMsg += f"真值数据为空,报告中无法填充!\n"
                    resDict["trueDataDict"] = trueData

                    # 处理测试数据
                    passFlag = False
                    resultList = sub_res["resultDetail"]
                    for result in resultList:
                        if result.get("solidBallThrowState") in ["violation"] and \
                                "footOnLine" in result.get("currentNonStandardActionInfoList", []):
                            passFlag = True
                            break

                    passFlag = "检出" if passFlag else "未检出"
                    resDict["testDataDict"]["passFlag"] = passFlag
                except Exception as e:
                    traceback.print_exc()
                    errMsg += f"处理测试视频{video_name}出现异常:{str(e)}!\n"
                    resDict["errMsg"] = errMsg
                finally:
                    if resDict["testDataDict"].get("passFlag") is None:
                        errMsg += f'未能在报警中解析是否有违规（踩线脚）字段，请排查!\n'
                    resDict["errMsg"] = errMsg
                    self.processed_data[str(i)] = {}
                    self.processed_data[str(i)]["videoInfo"] = {
                        "video_url": video_url,
                        "video_name": video_name,
                        "specification": specification,
                        "specificationDesc": specificationDesc,
                        "videoNumber": videoNumber,
                        "videoDesc": videoDesc,
                    }
                    self.processed_data[str(i)]["processData"] = resDict
            testUrl = [data["videoInfo"]["video_url"] for data in self.processed_data.values()]
            trueUrl = [key for key in self.true_data.keys()]
            if len(set(testUrl).intersection(set(trueUrl))) == 0:
                return False, f"测试视频url与报告模板url不匹配,无法导出报告!"
            return True, f"【{self.vca}】实心球训练智能测试[TN]数据预处理成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"【{self.vca}】实心球训练智能测试[TN]数据预处理出现异常:{str(e)}!"
        
    def PhysicalTraining_solidBallSport_TN_data_write(self) -> [bool, str]:
        """
        体育考智能实心球测试报告结果写入（正报数据）
        """
        returnMsg = ""
        returnFlag = False
        reportOverviewSheetIndex = "1"
        testDataSheetIndex = "5"
        try:
            # 1.报告总览
            model = self.raw_data.get("deviceInfo", {}).get("model", "")
            cellIndex = self.PHYSICALTRAINING_SOLIDBALLSPORT_XLSX_INDEX[reportOverviewSheetIndex]["cellIndex"]["model"]
            sheet = self.xlsx_obj["报告总览"]
            sheet[cellIndex].value = model

            # 2.版本程序
            firmwareVersion = self.raw_data.get("deviceInfo", {}).get("firmwareVersion", "")
            cellIndex = self.PHYSICALTRAINING_SOLIDBALLSPORT_XLSX_INDEX[reportOverviewSheetIndex]["cellIndex"]["firmwareVersion"]
            sheet = self.xlsx_obj["报告总览"]
            sheet[cellIndex].value = firmwareVersion

            # 3.平台
            platformName = self.raw_data.get("deviceInfo", {}).get("platformName", "")
            specification = f"""平台: {platformName}\r\n算法版本: ****\r\n算法盒子版本: ****"""
            cellIndex = self.PHYSICALTRAINING_SOLIDBALLSPORT_XLSX_INDEX[reportOverviewSheetIndex]["cellIndex"]["platformName"]
            sheet = self.xlsx_obj["报告总览"]
            sheet[cellIndex].value = specification

            # 4.测试数据
            dataSheetName = self.PHYSICALTRAINING_SOLIDBALLSPORT_XLSX_INDEX[testDataSheetIndex]["sheetName"]
            sheet = self.xlsx_obj[dataSheetName]
            columnIndexDict = self.PHYSICALTRAINING_SOLIDBALLSPORT_XLSX_INDEX[testDataSheetIndex]["columnIndex"]
            startRow = self.PHYSICALTRAINING_SOLIDBALLSPORT_XLSX_INDEX[testDataSheetIndex]["startRowIndex"]

            # 清空模板中的测试数据
            clean_col_key_list = self.PHYSICALTRAINING_SOLIDBALLSPORT_XLSX_INDEX[testDataSheetIndex][
                "cleanDataColIndexList"]
            max_row = sheet.max_row
            for col_key in clean_col_key_list:
                cleanFlag, cleanMsg = self.xlsx_clean_col_data(sheet, col_key, startRow, max_row)
                if not cleanFlag:
                    returnMsg += f"【{self.vca}】报告模板{dataSheetName}中{col_key}列数据写入前清空失败:{cleanMsg}!\n"
                else:
                    print(cleanMsg)

            index = 1
            for i, data in self.processed_data.items():
                # # 测试规格编号
                # sheet[f'{columnIndexDict["specification"]}{startRow}'].value = data.get("videoInfo", {}).get(
                #     "specification", "")

                # # 测试规格描述
                # sheet[f'{columnIndexDict["specificationDesc"]}{startRow}'].value = data.get("videoInfo", {}).get(
                #     "specificationDesc", "")
                #
                # # 测试素材编号
                # sheet[f'{columnIndexDict["videoNumber"]}{startRow}'].value = data.get("videoInfo", {}).get(
                #     "videoNumber", index)

                # # 测试素材描述
                # sheet[f'{columnIndexDict["videoDesc"]}{startRow}'].value = data.get("videoInfo", {}).get(
                #     "videoDesc", "")

                # # 测试链接url
                # sheet[f'{columnIndexDict["video_url"]}{startRow}'].value = data.get("videoInfo", {}).get(
                #     "video_url", "")

                TrueGrade = data.get("processData", {}).get("trueDataDict", {}).get("trueValue", None)
                rowIndex = data.get("processData", {}).get("trueDataDict", {}).get("rowIndex", None)
                if not rowIndex:
                    returnMsg += f'未获取到视频{i}的rowIndex字段，无法填写报告!\n'
                    continue
                elif not TrueGrade:
                    print(f"【{self.vca}】测试数据中无真值,无法计算误差值,请输入真值文件!")
                else:
                    # 测试结果数据
                    grade = data.get("processData", {}).get("testDataDict", {}).get("grade", f"未获取到成绩")
                    sheet[f'{columnIndexDict["testValue"]}{rowIndex}'].value = grade
                    if type(grade) == int or type(grade) == float:
                        diffValue = round(float(abs(TrueGrade - grade)),2)
                        sheet[f'{columnIndexDict["diffValue"]}{rowIndex}'].value = diffValue
                index += 1
                startRow += 1
            return True, f"【{self.vca}】数据写入报告成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"数据写入报告出现异常:{str(e)}!"
        finally:
            # 保存文件
            self.xlsx_obj.save(self.report_file_path)
        
    def PhysicalTraining_solidBallSport_FN_data_write(self) -> [bool, str]:
        """
        体育考智能测试报告结果写入（误报数据）
        """
        returnMsg = ""
        returnFlag = False
        reportOverviewSheetIndex = "1"
        testDataSheetIndex = "6"
        try:
            # 1.报告总览
            model = self.raw_data.get("deviceInfo", {}).get("model", "")
            cellIndex = self.PHYSICALTRAINING_SOLIDBALLSPORT_XLSX_INDEX[reportOverviewSheetIndex]["cellIndex"]["model"]
            sheet = self.xlsx_obj["报告总览"]
            sheet[cellIndex].value = model

            # 2.版本程序
            firmwareVersion = self.raw_data.get("deviceInfo", {}).get("firmwareVersion", "")
            cellIndex = self.PHYSICALTRAINING_SOLIDBALLSPORT_XLSX_INDEX[reportOverviewSheetIndex]["cellIndex"][
                "firmwareVersion"]
            sheet = self.xlsx_obj["报告总览"]
            sheet[cellIndex].value = firmwareVersion

            # 3.平台
            platformName = self.raw_data.get("deviceInfo", {}).get("platformName", "")
            specification = f"""平台: {platformName}\r\n算法版本: ****\r\n算法盒子版本: ****"""
            cellIndex = self.PHYSICALTRAINING_SOLIDBALLSPORT_XLSX_INDEX[reportOverviewSheetIndex]["cellIndex"][
                "platformName"]
            sheet = self.xlsx_obj["报告总览"]
            sheet[cellIndex].value = specification

            # 4.测试数据
            dataSheetName = self.PHYSICALTRAINING_SOLIDBALLSPORT_XLSX_INDEX[testDataSheetIndex]["sheetName"]
            sheet = self.xlsx_obj[dataSheetName]
            columnIndexDict = self.PHYSICALTRAINING_SOLIDBALLSPORT_XLSX_INDEX[testDataSheetIndex]["columnIndex"]
            startRow = self.PHYSICALTRAINING_SOLIDBALLSPORT_XLSX_INDEX[testDataSheetIndex]["startRowIndex"]

            # 清空模板中的测试数据
            clean_col_key_list = self.PHYSICALTRAINING_SOLIDBALLSPORT_XLSX_INDEX[testDataSheetIndex][
                "cleanDataColIndexList"]
            max_row = sheet.max_row
            for col_key in clean_col_key_list:
                cleanFlag, cleanMsg = self.xlsx_clean_col_data(sheet, col_key, startRow, max_row)
                if not cleanFlag:
                    returnMsg += f"【{self.vca}】报告模板{dataSheetName}中{col_key}列数据写入前清空失败:{cleanMsg}!\n"
                else:
                    print(cleanMsg)

            index = 1
            for i, data in self.processed_data.items():
                # 测试结果数据
                rowIndex = data.get("processData", {}).get("trueDataDict", {}).get("rowIndex", None)
                if not rowIndex:
                    returnMsg += f'未获取到视频{i}的rowIndex字段，无法填写报告!\n'
                    continue
                else:
                    grade = data.get("processData", {}).get("testDataDict", {}).get("passFlag", "")
                    sheet[f'{columnIndexDict["testValue"]}{rowIndex}'].value = grade
                index += 1
                startRow += 1
            return True, f"【{self.vca}】数据写入报告成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"数据写入报告出现异常:{str(e)}!"
        finally:
            # 保存文件
            self.xlsx_obj.save(self.report_file_path)

    def PhysicalTraining_solidBallSport_report_export(self, subClassType: "TN") -> None:
        """
        实心球训练智能测试报告导出
        """
        returnMsg = ""
        returnFlag = False
        fun_dict = {
            "TN_process": self.PhysicalTraining_solidBallSport_TN_data_process,
            "FN_process": self.PhysicalTraining_solidBallSport_FN_data_process,
            "TN_write": self.PhysicalTraining_solidBallSport_TN_data_write,
            "FN_write": self.PhysicalTraining_solidBallSport_FN_data_write
        }
        try:
            if self.VCA_NAME_INDEX[self.vca] != self.raw_data.get("VCA"):
                returnMsg += f"【{self.vca}】测试原始数据中的VCA字段与工具所选智能不一致，请检查!"
                return returnFlag, returnMsg
            # 1.创建报告
            create_flag, create_msg = self.create_result_xlsx()
            if not create_flag:
                returnMsg += create_msg
                return returnFlag, returnMsg

            # 2.数据处理
            key1 = f"{subClassType}_process"
            fun1 = fun_dict.get(key1)
            if fun1 is None:
                returnMsg += f"【{self.vca}】[{subClassType}数据]未找到对应的数据处理函数,请检查!"
                return returnFlag, returnMsg
            process_flag, process_msg = fun1()
            if not process_flag:
                returnMsg += process_msg
                return returnFlag, returnMsg

            # 3.数据写入报告
            key2 = f"{subClassType}_write"
            fun2 = fun_dict.get(key2)
            if fun2 is None:
                returnMsg += f"【{self.vca}】[{subClassType}数据]未找到对应的数据写入报告函数,请检查!"
                return returnFlag, returnMsg
            write_flag, write_msg = fun2()
            if not write_flag:
                returnMsg += write_msg
                return returnFlag, returnMsg

            returnFlag = True
            returnMsg = f"【{self.vca}】过视频测试报告导出成功!"
            return returnFlag, returnMsg
        except Exception as e:
            traceback.print_exc()
            returnMsg += f"【{self.vca}】导出过视频测试报告出现异常:{str(e)}!"
            return returnFlag, returnMsg
        finally:
            if not returnFlag:
                self.show_message_signal.emit(2, returnMsg)
            self.result_info_signal.emit(8, returnFlag, returnMsg, {})
            if returnFlag:
                self.result, self.msg = "P", returnMsg
            else:
                self.result, self.msg = "F", returnMsg

    def PhysicalTraining_standingLongJump_load_true_data(self, filePath: str) -> [bool, str]:
        """
        跳远训练真值读取
        """
        true_data_dict = AutoVivification()
        errMsg = ""
        try:
            if not os.path.exists(filePath):
                msg = f"【{self.vca}】真值数据文件不存在:{filePath}!"
                return False, msg

            if self.subClassType == "TN":
                sheetIndex = "4"
            else:
                return False, f"【{self.vca}】未知的子类类型:{self.subClassType}!"

            xlsx_obj = openpyxl.load_workbook(filePath, data_only=True)
            sheet = xlsx_obj[self.PHYSICALTRAINING_STANDINGLONGJUMP_XLSX_INDEX[sheetIndex]["sheetName"]]
            startRow = self.PHYSICALTRAINING_STANDINGLONGJUMP_XLSX_INDEX[sheetIndex]["startRowIndex"]
            sheetDict = self.PHYSICALTRAINING_STANDINGLONGJUMP_XLSX_INDEX[sheetIndex]["columnIndex"]

            for index in range(startRow, sheet.max_row + 1):
                videoUrl = sheet[f"{sheetDict['video_url']}{index}"].value
                if videoUrl is None or videoUrl == "":
                    continue
                true_data_dict[videoUrl] = {}
                if self.subClassType == "TN":
                    trueValue = sheet[f"{sheetDict['trueValue']}{index}"].value
                    if trueValue is None or trueValue == "":
                        msg = f"视频{videoUrl}真值数据格式错误:{trueValue}!"
                        print(msg)
                        errMsg += msg + "\n"
                        continue
                    try:
                        trueValue = float(trueValue)
                    except Exception as e:
                        msg = f"视频{videoUrl}真值数据格式错误:{trueValue}!"
                        print(msg)
                        trueValue = -9999

                    if trueValue == -9999:
                        msg = f"视频{videoUrl}真值数据格式错误:{trueValue}!"
                        print(msg)
                        errMsg += msg
                        continue
                    true_data_dict[videoUrl]["trueValue"] = trueValue

                true_data_dict[videoUrl]["rowIndex"] = index
            self.true_data = true_data_dict
            if errMsg != "":
                return True, errMsg
            return True, f"【{self.vca}】加载真值数据成功!"
        except Exception as e:
            traceback.print_exc()
            msg = f"【{self.vca}】加载真值数据出现异常:{str(e)}!"
            return False, msg

    def PhysicalTraining_standingLongJump_TN_data_process(self) -> [bool, str]:
        """
        跳远训练智能测试数据预处理
        :return:
        """
        from collections import defaultdict
        try:
            i = 0
            for sub_res in self.raw_data["testResultList"]:
                errMsg = ""
                resDict = {
                    "errMsg": "",
                    "testDataDict": {},
                    "trueDataDict": {}
                }
                print(f"正在处理第{i}个视频数据...")
                maxRecord = -9999
                try:
                    i += 1
                    video_url = sub_res["video_url"]
                    video_name = sub_res["video_name"]
                    specification = sub_res.get("specification", "")
                    specificationDesc = sub_res.get("specificationDesc", "")
                    videoNumber = sub_res.get("videoNumber", "")
                    videoDesc = sub_res.get("videoDesc", "")

                    # 获取真值
                    trueData = self.true_data.get(video_url, {})
                    if len(trueData) == 0:
                        errMsg += f"真值数据为空,报告中无法填充!\n"
                    resDict["trueDataDict"] = trueData

                    # 处理测试数据
                    resultList = sub_res["resultDetail"]
                    for result in resultList:
                        if result.get("standingLongJumpState") not in ["finish"]:
                            print(f"视频{video_name}standingLongJumpState状态异常:{result.get('standingLongJumpState')}!")
                            continue
                            
                        grade = result.get("grades")
                        if grade is None:
                            continue

                        try:
                            grade = float(grade)
                        except Exception as e:
                            traceback.print_exc()
                            msg = f"将报警成绩字段转换为float类型出现异常：{e}！"
                            print(msg)
                            continue

                        maxRecord = max(maxRecord, grade)
                    resDict["testDataDict"]["grade"] = maxRecord
                except Exception as e:
                    traceback.print_exc()
                    errMsg += f"处理测试视频{video_name}出现异常:{str(e)}!\n"
                    resDict["errMsg"] = errMsg
                finally:
                    if resDict["testDataDict"].get("grade") == -9999:
                        errMsg += f'未在报警中获取到成绩grade字段，请排查!\n'
                    resDict["errMsg"] = errMsg
                    self.processed_data[str(i)] = {}
                    self.processed_data[str(i)]["videoInfo"] = {
                        "video_url": video_url,
                        "video_name": video_name,
                        "specification": specification,
                        "specificationDesc": specificationDesc,
                        "videoNumber": videoNumber,
                        "videoDesc": videoDesc,
                    }
                    self.processed_data[str(i)]["processData"] = resDict

            testUrl = [data["videoInfo"]["video_url"] for data in self.processed_data.values()]
            trueUrl = [key for key in self.true_data.keys()]
            if len(set(testUrl).intersection(set(trueUrl))) == 0:
                return False, f"测试视频url与报告模板url不匹配,无法导出报告!"
            return True, f"【{self.vca}】跳远训练智能测试[TN]数据预处理成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"【{self.vca}】跳远训练智能测试[TN]数据预处理出现异常:{str(e)}!"

    def PhysicalTraining_standingLongJump_TN_data_write(self) -> [bool, str]:
        """
        体育考跳远智能测试报告结果写入（正报数据）
        """
        returnMsg = ""
        returnFlag = False
        reportOverviewSheetIndex = "1"
        testDataSheetIndex = "4"
        try:
            # 1.报告总览
            model = self.raw_data.get("deviceInfo", {}).get("model", "")
            cellIndex = self.PHYSICALTRAINING_STANDINGLONGJUMP_XLSX_INDEX[reportOverviewSheetIndex]["cellIndex"]["model"]
            sheet = self.xlsx_obj["报告总览"]
            sheet[cellIndex].value = model

            # 2.版本程序
            firmwareVersion = self.raw_data.get("deviceInfo", {}).get("firmwareVersion", "")
            cellIndex = self.PHYSICALTRAINING_STANDINGLONGJUMP_XLSX_INDEX[reportOverviewSheetIndex]["cellIndex"][
                "firmwareVersion"]
            sheet = self.xlsx_obj["报告总览"]
            sheet[cellIndex].value = firmwareVersion

            # 3.平台
            platformName = self.raw_data.get("deviceInfo", {}).get("platformName", "")
            specification = f"""【平台】{platformName}\n【分辨率】****\n【镜头】****\n【算法】****"""
            cellIndex = self.PHYSICALTRAINING_STANDINGLONGJUMP_XLSX_INDEX[reportOverviewSheetIndex]["cellIndex"][
                "platformName"]
            sheet = self.xlsx_obj["报告总览"]
            sheet[cellIndex].value = specification

            # 4.测试数据
            dataSheetName = self.PHYSICALTRAINING_STANDINGLONGJUMP_XLSX_INDEX[testDataSheetIndex]["sheetName"]
            sheet = self.xlsx_obj[dataSheetName]
            columnIndexDict = self.PHYSICALTRAINING_STANDINGLONGJUMP_XLSX_INDEX[testDataSheetIndex]["columnIndex"]
            startRow = self.PHYSICALTRAINING_STANDINGLONGJUMP_XLSX_INDEX[testDataSheetIndex]["startRowIndex"]

            # 清空模板中的测试数据
            clean_col_key_list = self.PHYSICALTRAINING_STANDINGLONGJUMP_XLSX_INDEX[testDataSheetIndex][
                "cleanDataColIndexList"]
            max_row = sheet.max_row
            for col_key in clean_col_key_list:
                cleanFlag, cleanMsg = self.xlsx_clean_col_data(sheet, col_key, startRow, max_row)
                if not cleanFlag:
                    returnMsg += f"【{self.vca}】报告模板{dataSheetName}中{col_key}列数据写入前清空失败:{cleanMsg}!\n"
                else:
                    print(cleanMsg)

            index = 1
            for i, data in self.processed_data.items():
                TrueGrade = data.get("processData", {}).get("trueDataDict", {}).get("trueValue", None)
                rowIndex = data.get("processData", {}).get("trueDataDict", {}).get("rowIndex", None)
                if not rowIndex:
                    returnMsg += f'未获取到视频{i}的rowIndex字段，无法填写报告!\n'
                    continue
                elif not TrueGrade:
                    print(f"【{self.vca}】测试数据中无真值,无法计算误差值,请输入真值文件!")
                else:
                    # 测试结果数据
                    grade = data.get("processData", {}).get("testDataDict", {}).get("grade", f"未获取到成绩")
                    sheet[f'{columnIndexDict["testValue"]}{rowIndex}'].value = grade
                    if type(grade) == int or type(grade) == float:
                        diffValue = round(float(abs(TrueGrade - grade)), 2)
                        sheet[f'{columnIndexDict["diffValue"]}{rowIndex}'].value = diffValue
                index += 1
                startRow += 1
            return True, f"【{self.vca}】数据写入报告成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"数据写入报告出现异常:{str(e)}!"
        finally:
            # 保存文件
            self.xlsx_obj.save(self.report_file_path)

    def PhysicalTraining_standingLongJump_report_export(self, subClassType: "TN") -> None:
        """
        跳远训练智能测试报告导出
        """
        returnMsg = ""
        returnFlag = False
        fun_dict = {
            "TN_process": self.PhysicalTraining_standingLongJump_TN_data_process,
            "TN_write": self.PhysicalTraining_standingLongJump_TN_data_write,
        }
        try:
            if self.VCA_NAME_INDEX[self.vca] != self.raw_data.get("VCA"):
                returnMsg += f"【{self.vca}】测试原始数据中的VCA字段与工具所选智能不一致，请检查!"
                return returnFlag, returnMsg
            # 1.创建报告
            create_flag, create_msg = self.create_result_xlsx()
            if not create_flag:
                returnMsg += create_msg
                return returnFlag, returnMsg

            # 2.数据处理
            key1 = f"{subClassType}_process"
            fun1 = fun_dict.get(key1)
            if fun1 is None:
                returnMsg += f"【{self.vca}】[{subClassType}数据]未找到对应的数据处理函数,请检查!"
                return returnFlag, returnMsg
            process_flag, process_msg = fun1()
            if not process_flag:
                returnMsg += process_msg
                return returnFlag, returnMsg

            # 3.数据写入报告
            key2 = f"{subClassType}_write"
            fun2 = fun_dict.get(key2)
            if fun2 is None:
                returnMsg += f"【{self.vca}】[{subClassType}数据]未找到对应的数据写入报告函数,请检查!"
                return returnFlag, returnMsg
            write_flag, write_msg = fun2()
            if not write_flag:
                returnMsg += write_msg
                return returnFlag, returnMsg

            returnFlag = True
            returnMsg = f"【{self.vca}】过视频测试报告导出成功!"
            return returnFlag, returnMsg
        except Exception as e:
            traceback.print_exc()
            returnMsg += f"【{self.vca}】导出过视频测试报告出现异常:{str(e)}!"
            return returnFlag, returnMsg
        finally:
            if not returnFlag:
                self.show_message_signal.emit(2, returnMsg)
            self.result_info_signal.emit(8, returnFlag, returnMsg, {})
            if returnFlag:
                self.result, self.msg = "P", returnMsg
            else:
                self.result, self.msg = "F", returnMsg

    def PhysicalTraining_jumpRope_load_true_data(self, filePath: str) -> [bool, str]:
        """
        跳绳训练真值读取
        """
        true_data_dict = AutoVivification()
        errMsg = ""
        try:
            if not os.path.exists(filePath):
                msg = f"【{self.vca}】真值数据文件不存在:{filePath}!"
                return False, msg

            if self.subClassType == "TN":
                sheetIndex = "4"
            else:
                return False, f"【{self.vca}】未知的子类类型:{self.subClassType}!"

            xlsx_obj = openpyxl.load_workbook(filePath, data_only=True)
            sheet = xlsx_obj[self.PHYSICALTRAINING_JUMPROPE_XLSX_INDEX[sheetIndex]["sheetName"]]
            startRow = self.PHYSICALTRAINING_JUMPROPE_XLSX_INDEX[sheetIndex]["startRowIndex"]
            sheetDict = self.PHYSICALTRAINING_JUMPROPE_XLSX_INDEX[sheetIndex]["columnIndex"]

            for index in range(startRow, sheet.max_row + 1):
                videoUrl = sheet[f"{sheetDict['video_url']}{index}"].value
                if videoUrl is None or videoUrl == "":
                    continue
                true_data_dict[videoUrl] = {}
                if self.subClassType == "TN":
                    trueValue = sheet[f"{sheetDict['trueValue']}{index}"].value
                    if trueValue is None or trueValue == "":
                        msg = f"视频{videoUrl}真值数据格式错误:{trueValue}!"
                        print(msg)
                        errMsg += msg + "\n"
                        continue

                    true_dict = {}
                    pattern = r'ID(\d+)[:：](\d+)'
                    matches = re.findall(pattern, trueValue)
                    if len(matches) == 0:
                        msg = f"视频{videoUrl}真值数据格式错误:{trueValue}!"
                        print(msg)
                        errMsg += msg + "\n"
                        continue

                    for match in matches:
                        key = match[0]
                        value = match[1]
                        try:
                            value = int(value)
                        except Exception as e:
                            msg = f"视频{videoUrl}真值数据格式错误:{value}!"
                            print(msg)
                            errMsg += msg + "\n"
                            continue
                        true_dict[key] = value

                    true_data_dict[videoUrl]["trueValue"] = true_dict

                true_data_dict[videoUrl]["rowIndex"] = index
            self.true_data = true_data_dict
            if errMsg != "":
                return True, errMsg
            return True, f"【{self.vca}】加载真值数据成功!"
        except Exception as e:
            traceback.print_exc()
            msg = f"【{self.vca}】加载真值数据出现异常:{str(e)}!"
            return False, msg

    def PhysicalTraining_jumpRope_TN_data_process(self) -> [bool, str]:
        """
        跳绳训练智能测试数据预处理
        :return:
        """
        from collections import defaultdict
        try:
            i = 0
            for sub_res in self.raw_data["testResultList"]:
                errMsg = ""
                resDict = {
                    "errMsg": "",
                    "testDataDict": {},
                    "trueDataDict": {}
                }
                print(f"正在处理第{i}个视频数据...")
                maxRecord = -9999
                try:
                    i += 1
                    video_url = sub_res["video_url"]
                    video_name = sub_res["video_name"]
                    specification = sub_res.get("specification", "")
                    specificationDesc = sub_res.get("specificationDesc", "")
                    videoNumber = sub_res.get("videoNumber", "")
                    videoDesc = sub_res.get("videoDesc", "")

                    # 获取真值
                    trueData = self.true_data.get(video_url, {})
                    if len(trueData) == 0:
                        errMsg += f"真值数据为空,报告中无法填充!\n"
                    resDict["trueDataDict"] = trueData

                    # 处理测试数据
                    gradeDict = defaultdict(int)
                    resultList = sub_res["resultDetail"]
                    resDict["testDataDict"]["grade"] = gradeDict
                    for result in resultList:
                        for subResult in result.get("ruleRegion", []):
                            regionID = subResult.get("regionID")
                            if regionID is None:
                                errMsg += f"报警{subResult}的regionID为空,跳过统计!"
                                continue
                            regionID = str(regionID)
                            grade = subResult.get("jumpRopeNumber")
                            if grade is None:
                                errMsg += f"报警{subResult}的jumpRopeNumber为空,跳过统计!"
                            try:
                                grade = int(grade)
                            except Exception as e:
                                traceback.print_exc()
                                msg = f"将报警成绩字段转换为int类型出现异常：{e}！"
                                print(msg)
                                continue

                            gradeDict[regionID] = max(gradeDict[regionID], grade)
                    resDict["testDataDict"]["grade"] = gradeDict
                except Exception as e:
                    traceback.print_exc()
                    errMsg += f"处理测试视频{video_name}出现异常:{str(e)}!\n"
                    resDict["errMsg"] = errMsg
                finally:
                    if len(resDict["testDataDict"].get("grade")) == 0:
                        errMsg += f'未在报警中解析到成绩jumpRopeNumber，请排查!\n'
                    resDict["errMsg"] = errMsg
                    self.processed_data[str(i)] = {}
                    self.processed_data[str(i)]["videoInfo"] = {
                        "video_url": video_url,
                        "video_name": video_name,
                        "specification": specification,
                        "specificationDesc": specificationDesc,
                        "videoNumber": videoNumber,
                        "videoDesc": videoDesc,
                    }
                    self.processed_data[str(i)]["processData"] = resDict

            testUrl = [data["videoInfo"]["video_url"] for data in self.processed_data.values()]
            trueUrl = [key for key in self.true_data.keys()]
            if errMsg != "":
                print(f"PhysicalTraining_jumpRope_TN_data_process errMsg:{errMsg}")
            if len(set(testUrl).intersection(set(trueUrl))) == 0:
                return False, f"测试视频url与报告模板url不匹配,无法导出报告!"
            return True, f"【{self.vca}】跳绳训练智能测试[TN]数据预处理成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"【{self.vca}】跳绳训练智能测试[TN]数据预处理出现异常:{str(e)}!"

    def PhysicalTraining_jumpRope_TN_data_write(self) -> [bool, str]:
        """
        体育考跳绳智能测试报告结果写入（正报数据）
        """
        returnMsg = ""
        returnFlag = False
        reportOverviewSheetIndex = "1"
        testDataSheetIndex = "4"
        try:
            # 1.报告总览
            model = self.raw_data.get("deviceInfo", {}).get("model", "")
            cellIndex = self.PHYSICALTRAINING_JUMPROPE_XLSX_INDEX[reportOverviewSheetIndex]["cellIndex"][
                "model"]
            sheet = self.xlsx_obj["报告总览"]
            sheet[cellIndex].value = model

            # 2.版本程序
            firmwareVersion = self.raw_data.get("deviceInfo", {}).get("firmwareVersion", "")
            cellIndex = self.PHYSICALTRAINING_JUMPROPE_XLSX_INDEX[reportOverviewSheetIndex]["cellIndex"][
                "firmwareVersion"]
            sheet = self.xlsx_obj["报告总览"]
            sheet[cellIndex].value = firmwareVersion

            # 3.平台
            platformName = self.raw_data.get("deviceInfo", {}).get("platformName", "")
            specification = f"""【平台】{platformName}\n【分辨率】****\n【镜头】****\n【算法】****"""
            cellIndex = self.PHYSICALTRAINING_JUMPROPE_XLSX_INDEX[reportOverviewSheetIndex]["cellIndex"][
                "platformName"]
            sheet = self.xlsx_obj["报告总览"]
            sheet[cellIndex].value = specification
            

            # 4.测试数据
            dataSheetName = self.PHYSICALTRAINING_JUMPROPE_XLSX_INDEX[testDataSheetIndex]["sheetName"]
            sheet = self.xlsx_obj[dataSheetName]
            columnIndexDict = self.PHYSICALTRAINING_JUMPROPE_XLSX_INDEX[testDataSheetIndex]["columnIndex"]
            startRow = self.PHYSICALTRAINING_JUMPROPE_XLSX_INDEX[testDataSheetIndex]["startRowIndex"]

            # 清空模板中的测试数据
            clean_col_key_list = self.PHYSICALTRAINING_JUMPROPE_XLSX_INDEX[testDataSheetIndex][
                "cleanDataColIndexList"]
            max_row = sheet.max_row
            for col_key in clean_col_key_list:
                cleanFlag, cleanMsg = self.xlsx_clean_col_data(sheet, col_key, startRow, max_row)
                if not cleanFlag:
                    returnMsg += f"【{self.vca}】报告模板{dataSheetName}中{col_key}列数据写入前清空失败:{cleanMsg}!\n"
                else:
                    print(cleanMsg)

            index = 1
            for i, data in self.processed_data.items():
                TrueGrade = data.get("processData", {}).get("trueDataDict", {}).get("trueValue", None)
                rowIndex = data.get("processData", {}).get("trueDataDict", {}).get("rowIndex", None)
                if not rowIndex:
                    returnMsg += f'未获取到视频{i}的rowIndex字段，无法填写报告!\n'
                    continue
                elif not TrueGrade:
                    print(f"【{self.vca}】测试数据中无真值,无法计算误差值,请输入真值文件!")
                else:
                    # 测试结果数据
                    gradeDict = data.get("processData", {}).get("testDataDict", {}).get("grade", f"未获取到成绩")
                    diffDict = {}
                    for ID, grade in gradeDict.items():
                        if ID in TrueGrade:
                            diffDict[ID] = abs(TrueGrade[ID] - grade)

                    sheet[f'{columnIndexDict["testValue"]}{rowIndex}'].value = '\n'.join([f'ID{ID}:{grade}' for ID, grade in gradeDict.items()])
                    sheet[f'{columnIndexDict["diffValue"]}{rowIndex}'].value = '\n'.join([f'ID{ID}:{diff}' for ID, diff in diffDict.items()])
                index += 1
                startRow += 1
            return True, f"【{self.vca}】数据写入报告成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"数据写入报告出现异常:{str(e)}!"
        finally:
            # 保存文件
            self.xlsx_obj.save(self.report_file_path)

    def PhysicalTraining_jumpRope_report_export(self, subClassType: "TN") -> None:
        """
        跳绳训练智能测试报告导出
        """
        returnMsg = ""
        returnFlag = False
        fun_dict = {
            "TN_process": self.PhysicalTraining_jumpRope_TN_data_process,
            "TN_write": self.PhysicalTraining_jumpRope_TN_data_write,
        }
        try:
            if self.VCA_NAME_INDEX[self.vca] != self.raw_data.get("VCA"):
                returnMsg += f"【{self.vca}】测试原始数据中的VCA字段与工具所选智能不一致，请检查!"
                return returnFlag, returnMsg
            # 1.创建报告
            create_flag, create_msg = self.create_result_xlsx()
            if not create_flag:
                returnMsg += create_msg
                return returnFlag, returnMsg

            # 2.数据处理
            key1 = f"{subClassType}_process"
            fun1 = fun_dict.get(key1)
            if fun1 is None:
                returnMsg += f"【{self.vca}】[{subClassType}数据]未找到对应的数据处理函数,请检查!"
                return returnFlag, returnMsg
            process_flag, process_msg = fun1()
            if not process_flag:
                returnMsg += process_msg
                return returnFlag, returnMsg

            # 3.数据写入报告
            key2 = f"{subClassType}_write"
            fun2 = fun_dict.get(key2)
            if fun2 is None:
                returnMsg += f"【{self.vca}】[{subClassType}数据]未找到对应的数据写入报告函数,请检查!"
                return returnFlag, returnMsg
            write_flag, write_msg = fun2()
            if not write_flag:
                returnMsg += write_msg
                return returnFlag, returnMsg

            returnFlag = True
            returnMsg = f"【{self.vca}】过视频测试报告导出成功!"
            return returnFlag, returnMsg
        except Exception as e:
            traceback.print_exc()
            returnMsg += f"【{self.vca}】导出过视频测试报告出现异常:{str(e)}!"
            return returnFlag, returnMsg
        finally:
            if not returnFlag:
                self.show_message_signal.emit(2, returnMsg)
            self.result_info_signal.emit(8, returnFlag, returnMsg, {})
            if returnFlag:
                self.result, self.msg = "P", returnMsg
            else:
                self.result, self.msg = "F", returnMsg

    def aiop_info_parse_to_targetID(self, AlgSorting: bool, AlgManageInfo: dict) -> [bool, dict]:
        """
        AIOP信息解析为中文名-typeID的映射关系
        :params AlgSorting: 是否为编排算法
        :params AlgManageInfo: AIOP信息
        :return
            - 非编排算法: 返回MPIP-modelID-typeID-中文名的映射关系
            - 编排算法: 返回MPIP-nodeID-typeID-中文名的映射关系
        """
        resultDict = AutoVivification()
        errMsg = ""
        try:
            coordinationModels = AlgManageInfo.get("coordinationModels", [])
            AlgManageInfo = AlgManageInfo.get("AlgorithmModels", [])
            if len(AlgManageInfo) == 0:
                errMsg += f"【{self.vca}】AIOP信息解析出现异常:AIOP信息为空!"
                return False, errMsg
            if AlgSorting:
                for alg in AlgManageInfo:
                    MPID = alg.get("MPID", "")
                    if MPID not in [""]:
                        for subAlgInfo in alg.get("algSortingParams", {}).get("nodeInfos", []):
                            nodeID = subAlgInfo.get("nodeID", "")
                            if nodeID in [""]:
                                continue

                            for subData in subAlgInfo.get("modelDescription", {}).get("description", []):
                                labelInfo = subData.get("labelsInfo", [])
                                for subLabelInfo in labelInfo:
                                    labelID = str(subLabelInfo.get("sortId", ""))
                                    labelName = subLabelInfo.get("labelName", "")
                                    if labelID in [""] or labelName in [""]:
                                        errMsg += f"【{self.vca}】AIOP信息解析出现异常:标签ID或标签名称为空!"
                                        continue

                                    resultDict[MPID][nodeID][labelID] = labelName
                for coordinationModel in coordinationModels:
                    MPID = coordinationModel.get("MPID", "")
                    if MPID in [""]:
                        continue

                    performanceMPID = coordinationModel.get("modelAssociation", {}).get("performanceMPID", "")
                    if performanceMPID in [""]:
                        continue

                    resultDict[MPID] = resultDict[performanceMPID].copy()
            else:
                for alg in AlgManageInfo:
                    MPID = alg.get("MPID", "")
                    if MPID not in [""]:
                        for subAlgInfo in alg.get("description", []):
                            labels = subAlgInfo.get("labels", [])
                            modelId = subAlgInfo.get("modelId", "")
                            if modelId in [""]:
                                continue
                                
                            if len(labels) == 0:
                                continue
                                
                            for label in labels:
                                labelList = label.split(" ")
                                if len(labelList) != 2:
                                    errMsg += f"【{self.vca}】AIOP信息解析出现异常:标签格式错误:{label}!"
                                    continue
                                
                                typeId, typeName = labelList[0], labelList[1]
                                resultDict[MPID][modelId][typeId] = typeName
            if errMsg != "":
                self.show_log.emit(2, errMsg, self._log_parse_id)
            if len(resultDict) == 0:
                msg = f"【{self.vca}】AIOP信息解析出现异常:AIOP信息为空!"
                return False, msg
            return True, resultDict
        except Exception as e:
            traceback.print_exc()
            return False, f"【{self.vca}】AIOP信息解析出现异常:{str(e)}!"
            
    def ElevatorRunningDetection_nonVehicles_target_judge(self, alarmInfo: dict, AlgSorting: bool, typeNameList: list=["电瓶车"]) -> [bool, str]:
        """
        电梯半球电瓶车检测目标判断
        """
        errMsg = ""
        count = 0
        try:
            eventList = alarmInfo.get("events", {}).get("alertInfo", [])
            MPID = self.raw_data.get("aiopInfo", {}).get("MPID", "")
            if AlgSorting:
                for event in eventList:
                    nodeID = event.get("nodeID", "")
                    if nodeID in [""]:
                        continue

                    typeID = str(event.get("target", {}).get("type", ""))
                    targetName = self.aiop_targetID_dict.get(MPID, {}).get(nodeID, {}).get(typeID, "")
                    if targetName in typeNameList:
                        count += 1
            else:
                for event in eventList:
                    modelID = event.get("target", ).get("modelID", "")
                    if modelID in [""]:
                        continue

                    typeID = str(event.get("target", {}).get("type", ""))
                    targetName = self.aiop_targetID_dict.get(MPID, {}).get(modelID, {}).get(typeID, "")
                    if targetName in typeNameList:
                        count += 1
            if errMsg != "":
                self.show_log.emit(2, errMsg, self._log_parse_id)
            return True, count
        except Exception as e:
            traceback.print_exc()
            return False, f"【{self.vca}】电梯半球电瓶车检测目标判断出现异常:{str(e)}!"

    def ElevatorRunningDetection_nonVehicles_load_true_data(self, filePath: str) -> [bool, str]:
        """
        电梯半球电瓶车检测真值读取
        """
        true_data_dict = AutoVivification()
        errMsg = ""
        try:
            if not os.path.exists(filePath):
                msg = f"【{self.vca}】真值数据文件不存在:{filePath}!"
                return False, msg

            if self.subClassType == "TN":
                sheetIndex = "5"
            elif self.subClassType == "FN":
                sheetIndex = "6"
            else:
                return False, f"【{self.vca}】未知的子类类型:{self.subClassType}!"

            xlsx_obj = openpyxl.load_workbook(filePath, data_only=True)
            sheet = xlsx_obj[self.ELEVATORRUNNINGDETECTION_NONVEHICLES_XLSX_INDEX[sheetIndex]["sheetName"]]
            startRow = self.ELEVATORRUNNINGDETECTION_NONVEHICLES_XLSX_INDEX[sheetIndex]["startRowIndex"]
            sheetDict = self.ELEVATORRUNNINGDETECTION_NONVEHICLES_XLSX_INDEX[sheetIndex]["columnIndex"]

            for index in range(startRow, sheet.max_row + 1):
                videoUrl = sheet[f"{sheetDict['video_url']}{index}"].value
                if videoUrl is None or videoUrl == "":
                    continue
                true_data_dict[videoUrl] = {}
                if self.subClassType == "TN":
                    trueValue = sheet[f"{sheetDict['trueValue']}{index}"].value
                    if trueValue is None or trueValue == "":
                        msg = f"视频{videoUrl}真值数据格式错误:{trueValue}!"
                        print(msg)
                        errMsg += msg + "\n"
                        continue

                    try:
                        trueValue = int(trueValue)
                    except Exception as e:
                        msg = f"视频{videoUrl}真值数据格式错误:{trueValue}!"
                        print(msg)
                        errMsg += msg + "\n"
                        continue

                    true_data_dict[videoUrl]["trueValue"] = trueValue
                elif self.subClassType == "FN":
                    # 误报页面没有真值
                    pass

                true_data_dict[videoUrl]["rowIndex"] = index
            self.true_data = true_data_dict
            if errMsg != "":
                return True, errMsg
            return True, f"【{self.vca}】加载真值数据成功!"
        except Exception as e:
            traceback.print_exc()
            msg = f"【{self.vca}】加载真值数据出现异常:{str(e)}!"
            return False, msg

    def ElevatorRunningDetection_nonVehicles_TN_data_process(self) -> [bool, str]:
        """
        电梯半球-电瓶车检测 智能测试数据预处理
        :return:
        """
        from collections import defaultdict, Counter
        typeNameList = ["电动车", "电瓶车"]
        try:
            i = 0
            for sub_res in self.raw_data["testResultList"]:
                errMsg = ""
                resDict = {
                    "errMsg": "",
                    "testDataDict": {},
                    "trueDataDict": {}
                }
                print(f"正在处理第{i}个视频数据...")
                maxRecord = -9999
                try:
                    i += 1
                    video_url = sub_res["video_url"]
                    video_name = sub_res["video_name"]
                    specification = sub_res.get("specification", "")
                    specificationDesc = sub_res.get("specificationDesc", "")
                    videoNumber = sub_res.get("videoNumber", "")
                    videoDesc = sub_res.get("videoDesc", "")

                    # 获取真值
                    trueData = self.true_data.get(video_url, {})
                    if len(trueData) == 0:
                        errMsg += f"真值数据为空,报告中无法填充!\n"
                    resDict["trueDataDict"] = trueData

                    # 处理测试数据
                    targetCountDict = Counter()
                    resultList = sub_res["resultDetail"]
                    sortFlag = self.raw_data.get("aiopInfo", {})["isSupportAlgSorting"]
                    for result in resultList:
                        # 校验typeID是否为目标对象
                        targetFlag, targetCount =  self.ElevatorRunningDetection_nonVehicles_target_judge(
                            result,
                            sortFlag, 
                            typeNameList
                        )
                        if targetFlag:
                            targetCountDict[typeNameList[0]] += targetCount
                        else:
                            errMsg += f"视频{video_name}中判断报警检测到目标对象类型异常:{targetCount}!\n"
                    resDict["testDataDict"]["targetCount"] = targetCountDict

                    # 遍历目录下存在的pic路径
                    data_dir = sub_res["data_dir"]
                    picList = os.listdir(data_dir)
                    for pic in picList:
                        if pic.endswith(".jpg") or pic.endswith(".png") or pic.endswith(".jpeg"):
                            picPath = os.path.join(data_dir, pic)
                            if "picList" not in resDict["testDataDict"]:
                                resDict["testDataDict"]["picList"] = []
                            resDict["testDataDict"]["picList"].append(picPath)
                except Exception as e:
                    traceback.print_exc()
                    errMsg += f"处理测试视频{video_name}出现异常:{str(e)}!\n"
                    resDict["errMsg"] = errMsg
                finally:
                    resDict["errMsg"] = errMsg
                    self.processed_data[str(i)] = {}
                    self.processed_data[str(i)]["videoInfo"] = {
                        "video_url": video_url,
                        "video_name": video_name,
                        "specification": specification,
                        "specificationDesc": specificationDesc,
                        "videoNumber": videoNumber,
                        "videoDesc": videoDesc,
                    }
                    self.processed_data[str(i)]["processData"] = resDict

            testUrl = [data["videoInfo"]["video_url"] for data in self.processed_data.values()]
            trueUrl = [key for key in self.true_data.keys()]
            if len(set(testUrl).intersection(set(trueUrl))) == 0:
                return False, f"测试视频url与报告模板url不匹配,无法导出报告!"
            return True, f"【{self.vca}】电梯半球-电瓶车智能测试[TN]数据预处理成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"【{self.vca}】电梯半球-电瓶车智能测试[TN]数据预处理出现异常:{str(e)}!"

    def ElevatorRunningDetection_nonVehicles_TN_data_write(self) -> [bool, str]:
        """
        电梯半球-电瓶车智能测试报告结果写入（正报数据）
        """
        returnMsg = ""
        returnFlag = False
        reportOverviewSheetIndex = "1"
        testDataSheetIndex = "5"
        try:
            # 1.报告总览
            model = self.raw_data.get("deviceInfo", {}).get("model", "")
            cellIndex = self.ELEVATORRUNNINGDETECTION_NONVEHICLES_XLSX_INDEX[reportOverviewSheetIndex]["cellIndex"][
                "model"]
            sheet = self.xlsx_obj["报告总览"]
            sheet[cellIndex].value = model

            # 2.版本程序
            firmwareVersion = self.raw_data.get("deviceInfo", {}).get("firmwareVersion", "")
            cellIndex = self.ELEVATORRUNNINGDETECTION_NONVEHICLES_XLSX_INDEX[reportOverviewSheetIndex]["cellIndex"][
                "firmwareVersion"]
            sheet = self.xlsx_obj["报告总览"]
            sheet[cellIndex].value = firmwareVersion

            # 3.平台
            platformName = self.raw_data.get("deviceInfo", {}).get("platformName", "")
            specification = f"""【平台】{platformName}\n【分辨率】****\n【镜头】****\n【算法】****"""
            cellIndex = self.ELEVATORRUNNINGDETECTION_NONVEHICLES_XLSX_INDEX[reportOverviewSheetIndex]["cellIndex"][
                "platformName"]
            sheet = self.xlsx_obj["报告总览"]
            sheet[cellIndex].value = specification

            # 4.测试数据
            dataSheetName = self.ELEVATORRUNNINGDETECTION_NONVEHICLES_XLSX_INDEX[testDataSheetIndex]["sheetName"]
            sheet = self.xlsx_obj[dataSheetName]
            columnIndexDict = self.ELEVATORRUNNINGDETECTION_NONVEHICLES_XLSX_INDEX[testDataSheetIndex]["columnIndex"]
            startRow = self.ELEVATORRUNNINGDETECTION_NONVEHICLES_XLSX_INDEX[testDataSheetIndex]["startRowIndex"]
            
            # 清空模板中的测试数据
            clean_col_key_list = self.ELEVATORRUNNINGDETECTION_NONVEHICLES_XLSX_INDEX[testDataSheetIndex]["cleanDataColIndexList"]
            max_row = sheet.max_row
            for col_key in clean_col_key_list:
                cleanFlag, cleanMsg = self.xlsx_clean_col_data(sheet, col_key, startRow, max_row)
                if not cleanFlag:
                    returnMsg += f"【{self.vca}】报告模板{dataSheetName}中{col_key}列数据写入前清空失败:{cleanMsg}!\n"
                else:
                    print(cleanMsg)
            
            index = 1
            for i, data in self.processed_data.items():
                TrueValue = data.get("processData", {}).get("trueDataDict", {}).get("trueValue", None)
                rowIndex = data.get("processData", {}).get("trueDataDict", {}).get("rowIndex", None)
                if not rowIndex:
                    returnMsg += f'未获取到视频{i}的rowIndex字段，无法填写报告!\n'
                    continue
                elif not TrueValue:
                    print(f"【{self.vca}】测试数据中无真值,无法计算误差值,请输入真值文件!")

                # 测试结果数据
                targetCountDict = data.get("processData", {}).get("testDataDict", {}).get("targetCount", {})
                if len(targetCountDict) == 0:
                    continue
                targetCount = list(targetCountDict.values())[0]
                sheet[f'{columnIndexDict["testValue"]}{rowIndex}'].value = targetCount
                if type(targetCount) == int and TrueValue is not None:
                    ratio = f"{round(targetCount / TrueValue * 100, 2)}%"
                    sheet[f'{columnIndexDict["recall"]}{rowIndex}'].value = str(ratio)

                # 将推图叠加至报告中
                if self.picInsertEnabled:
                    picList = self.processed_data[i].get("processData", {}).get("testDataDict", {}).get("picList", [])
                    insertPicStartColIndex = columnIndexDict["insertPic"]
                    current_col_letter = column_index_from_string(insertPicStartColIndex)
                    for pic in picList:
                        insertPicStartColIndex = get_column_letter(current_col_letter)
                        self.insert_pic_to_excel(sheet, insertPicStartColIndex, rowIndex, pic)
                        current_col_letter =  column_index_from_string(insertPicStartColIndex)
                        current_col_letter += 1

                index += 1
                startRow += 1
            return True, f"【{self.vca}】数据写入报告成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"数据写入报告出现异常:{str(e)}!"
        finally:
            # 保存文件
            self.xlsx_obj.save(self.report_file_path)

    def ElevatorRunningDetection_nonVehicles_FN_data_process(self) -> [bool, str]:
        from collections import defaultdict, Counter
        typeNameList = ["电动车", "电瓶车"]
        try:
            i = 0
            for sub_res in self.raw_data["testResultList"]:
                errMsg = ""
                resDict = {
                    "errMsg": "",
                    "testDataDict": {},
                    "trueDataDict": {}
                }
                print(f"正在处理第{i}个视频数据...")
                maxRecord = -9999
                try:
                    i += 1
                    video_url = sub_res["video_url"]
                    video_name = sub_res["video_name"]
                    specification = sub_res.get("specification", "")
                    specificationDesc = sub_res.get("specificationDesc", "")
                    videoNumber = sub_res.get("videoNumber", "")
                    videoDesc = sub_res.get("videoDesc", "")

                    # 获取真值
                    trueData = self.true_data.get(video_url, {})
                    if len(trueData) == 0:
                        errMsg += f"真值数据为空,报告中无法填充!\n"
                    resDict["trueDataDict"] = trueData

                    # 处理测试数据
                    targetCountDict = Counter()
                    resultList = sub_res["resultDetail"]
                    sortFlag = self.raw_data.get("aiopInfo", {})["isSupportAlgSorting"]
                    for result in resultList:
                        # 校验typeID是否为目标对象
                        targetFlag, targetCount = self.ElevatorRunningDetection_nonVehicles_target_judge(
                            result,
                            sortFlag,
                            typeNameList
                        )
                        if targetFlag:
                            targetCountDict[typeNameList[0]] += targetCount
                        else:
                            errMsg += f"视频{video_name}中判断报警检测到目标对象类型异常:{targetCount}!\n"
                    resDict["testDataDict"]["targetCount"] = targetCountDict

                    # 遍历目录下存在的pic路径
                    data_dir = sub_res["data_dir"]
                    picList = os.listdir(data_dir)
                    for pic in picList:
                        if pic.endswith(".jpg") or pic.endswith(".png") or pic.endswith(".jpeg"):
                            picPath = os.path.join(data_dir, pic)
                            if "picList" not in resDict["testDataDict"]:
                                resDict["testDataDict"]["picList"] = []
                            resDict["testDataDict"]["picList"].append(picPath)
                except Exception as e:
                    traceback.print_exc()
                    errMsg += f"处理测试视频{video_name}出现异常:{str(e)}!\n"
                    resDict["errMsg"] = errMsg
                finally:
                    resDict["errMsg"] = errMsg
                    self.processed_data[str(i)] = {}
                    self.processed_data[str(i)]["videoInfo"] = {
                        "video_url": video_url,
                        "video_name": video_name,
                        "specification": specification,
                        "specificationDesc": specificationDesc,
                        "videoNumber": videoNumber,
                        "videoDesc": videoDesc,
                    }
                    self.processed_data[str(i)]["processData"] = resDict

            testUrl = [data["videoInfo"]["video_url"] for data in self.processed_data.values()]
            trueUrl = [key for key in self.true_data.keys()]
            if len(set(testUrl).intersection(set(trueUrl))) == 0:
                return False, f"测试视频url与报告模板url不匹配,无法导出报告!"
            return True, f"【{self.vca}】电梯半球-电瓶车训练智能测试[FN]数据预处理成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"【{self.vca}】电梯半球-电瓶车训练智能测试[FN]数据预处理出现异常:{str(e)}!"

    def ElevatorRunningDetection_nonVehicles_FN_data_write(self) -> [bool, str]:
        """
        电梯半球-电瓶车智能测试报告结果写入（误报数据）
        """
        returnMsg = ""
        returnFlag = False
        reportOverviewSheetIndex = "1"
        testDataSheetIndex = "6"
        try:
            # 1.报告总览
            model = self.raw_data.get("deviceInfo", {}).get("model", "")
            cellIndex = self.ELEVATORRUNNINGDETECTION_NONVEHICLES_XLSX_INDEX[reportOverviewSheetIndex]["cellIndex"][
                "model"]
            sheet = self.xlsx_obj["报告总览"]
            sheet[cellIndex].value = model

            # 2.版本程序
            firmwareVersion = self.raw_data.get("deviceInfo", {}).get("firmwareVersion", "")
            cellIndex = self.ELEVATORRUNNINGDETECTION_NONVEHICLES_XLSX_INDEX[reportOverviewSheetIndex]["cellIndex"][
                "firmwareVersion"]
            sheet = self.xlsx_obj["报告总览"]
            sheet[cellIndex].value = firmwareVersion

            # 3.平台
            platformName = self.raw_data.get("deviceInfo", {}).get("platformName", "")
            specification = f"""【平台】{platformName}\n【分辨率】****\n【镜头】****\n【算法】****"""
            cellIndex = self.ELEVATORRUNNINGDETECTION_NONVEHICLES_XLSX_INDEX[reportOverviewSheetIndex]["cellIndex"][
                "platformName"]
            sheet = self.xlsx_obj["报告总览"]
            sheet[cellIndex].value = specification

            # 4.测试数据
            dataSheetName = self.ELEVATORRUNNINGDETECTION_NONVEHICLES_XLSX_INDEX[testDataSheetIndex]["sheetName"]
            sheet = self.xlsx_obj[dataSheetName]
            columnIndexDict = self.ELEVATORRUNNINGDETECTION_NONVEHICLES_XLSX_INDEX[testDataSheetIndex]["columnIndex"]
            startRow = self.ELEVATORRUNNINGDETECTION_NONVEHICLES_XLSX_INDEX[testDataSheetIndex]["startRowIndex"]

            # 清空模板中的测试数据
            clean_col_key_list = self.ELEVATORRUNNINGDETECTION_NONVEHICLES_XLSX_INDEX[testDataSheetIndex][
                "cleanDataColIndexList"]
            max_row = sheet.max_row
            for col_key in clean_col_key_list:
                cleanFlag, cleanMsg = self.xlsx_clean_col_data(sheet, col_key, startRow, max_row)
                if not cleanFlag:
                    returnMsg += f"【{self.vca}】报告模板{dataSheetName}中{col_key}列数据写入前清空失败:{cleanMsg}!\n"
                else:
                    print(cleanMsg)

            index = 1
            for i, data in self.processed_data.items():
                TrueValue = data.get("processData", {}).get("trueDataDict", {}).get("trueValue", None)
                rowIndex = data.get("processData", {}).get("trueDataDict", {}).get("rowIndex", None)
                if not rowIndex:
                    returnMsg += f'未获取到视频{i}的rowIndex字段，无法填写报告!\n'
                    continue
                elif not TrueValue:
                    print(f"【{self.vca}】FN测试数据中无真值,无需计算误差值!")

                # 测试结果数据
                targetCountDict = data.get("processData", {}).get("testDataDict", {}).get("targetCount", {})
                if len(targetCountDict) == 0:
                    continue
                targetCount = list(targetCountDict.values())[0]
                sheet[f'{columnIndexDict["misreportValue"]}{rowIndex}'].value = targetCount

                # 将推图叠加至报告中
                if self.picInsertEnabled:
                    picList = self.processed_data[i].get("processData", {}).get("testDataDict", {}).get("picList", [])
                    insertPicStartColIndex = columnIndexDict["insertPic"]
                    current_col_letter = column_index_from_string(insertPicStartColIndex)
                    for pic in picList:
                        insertPicStartColIndex = get_column_letter(current_col_letter)
                        self.insert_pic_to_excel(sheet, insertPicStartColIndex, rowIndex, pic)
                        current_col_letter = column_index_from_string(insertPicStartColIndex)
                        current_col_letter += 1

                index += 1
                startRow += 1
            return True, f"【{self.vca}】数据写入报告成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"数据写入报告出现异常:{str(e)}!"
        finally:
            # 保存文件
            self.xlsx_obj.save(self.report_file_path)

    def ElevatorRunningDetection_nonVehicles_report_export(self, subClassType: "TN") -> None:
        """
        电瓶车人体训练智能测试报告导出
        """
        returnMsg = ""
        returnFlag = False
        fun_dict = {
            "TN_process": self.ElevatorRunningDetection_nonVehicles_TN_data_process,
            "FN_process": self.ElevatorRunningDetection_nonVehicles_FN_data_process,
            "TN_write": self.ElevatorRunningDetection_nonVehicles_TN_data_write,
            "FN_write": self.ElevatorRunningDetection_nonVehicles_FN_data_write
        }
        # AIOP能力解析
        sortFlag = self.raw_data.get("aiopInfo", {}).get("isSupportAlgSorting")
        aiopFlag = self.raw_data.get("aiopInfo", {}).get("isAIOP")
        aiopInfo = self.raw_data.get("aiopInfo", {}).get("algorithmCapInfo", {})
        try:
            if aiopFlag == True:
                # 解析aiop能力信息
                parseFlag, parseDict = self.aiop_info_parse_to_targetID(sortFlag, aiopInfo)
                if not parseFlag:
                    returnMsg += parseDict
                    return returnFlag, returnMsg

                self.aiop_targetID_dict = parseDict
                
                if self.VCA_NAME_INDEX[self.vca] != self.raw_data.get("VCA"):
                    returnMsg += f"【{self.vca}】测试原始数据中的VCA字段与工具所选智能不一致，请检查!"
                    return returnFlag, returnMsg
                # 1.创建报告
                create_flag, create_msg = self.create_result_xlsx()
                if not create_flag:
                    returnMsg += create_msg
                    return returnFlag, returnMsg
    
                # 2.数据处理
                key1 = f"{subClassType}_process"
                fun1 = fun_dict.get(key1)
                if fun1 is None:
                    returnMsg += f"【{self.vca}】[{subClassType}数据]未找到对应的数据处理函数,请检查!"
                    return returnFlag, returnMsg
                process_flag, process_msg = fun1()
                if not process_flag:
                    returnMsg += process_msg
                    return returnFlag, returnMsg
    
                # 3.数据写入报告
                key2 = f"{subClassType}_write"
                fun2 = fun_dict.get(key2)
                if fun2 is None:
                    returnMsg += f"【{self.vca}】[{subClassType}数据]未找到对应的数据写入报告函数,请检查!"
                    return returnFlag, returnMsg
                write_flag, write_msg = fun2()
                if not write_flag:
                    returnMsg += write_msg
                    return returnFlag, returnMsg
    
                returnFlag = True
                returnMsg = f"【{self.vca}】过视频测试报告导出成功!"
                return returnFlag, returnMsg
            else:
                returnMsg += f"【{self.vca}】该测试结果为非AIOP智能，无法导出报告，请检查原始数据!"
                return returnFlag, returnMsg
        except Exception as e:
            traceback.print_exc()
            returnMsg += f"【{self.vca}】导出过视频测试报告出现异常:{str(e)}!"
            return returnFlag, returnMsg
        finally:
            if not returnFlag:
                self.show_message_signal.emit(2, returnMsg)
            self.result_info_signal.emit(8, returnFlag, returnMsg, {})
            if returnFlag:
                self.result, self.msg = "P", returnMsg
            else:
                self.result, self.msg = "F", returnMsg

    def mixedTargetDetection_TN_data_process(self) -> [bool, str]:
        """
        混合目标 智能测试数据预处理
        :return:
        """
        from collections import defaultdict, Counter
        try:
            i = 0
            for sub_res in self.raw_data["testResultList"]:
                errMsg = ""
                resDict = {
                    "errMsg": "",
                    "testDataDict": {},
                    "trueDataDict": {}
                }
                print(f"正在处理第{i}个视频数据...")
                maxRecord = -9999
                try:
                    i += 1
                    video_url = sub_res["video_url"]
                    video_name = sub_res["video_name"]
                    specification = sub_res.get("specification", "")
                    specificationDesc = sub_res.get("specificationDesc", "")
                    videoNumber = sub_res.get("videoNumber", "")
                    videoDesc = sub_res.get("videoDesc", "")

                    # 获取真值
                    trueData = self.true_data.get(video_url, {})
                    if len(trueData) == 0:
                        errMsg += f"真值数据为空,报告中无法填充!\n"
                    resDict["trueDataDict"] = trueData

                    # 处理测试数据
                    targetDict = {
                        "face": 0,
                        "human": 0,
                        "vehicle": 0,
                        "nonMotor": 0,
                        "licensePlate": 0
                    }

                    data_dir = sub_res["data_dir"]
                    picList = os.listdir(data_dir)
                    picCountList = []
                    pattern = r"_([^_]+?)Image"
                    for pic in picList:
                        if pic.endswith(".jpg") or pic.endswith(".png") or pic.endswith(".jpeg"):
                            picPath = os.path.join(data_dir, pic)
                            if "BackgroundImage" in picPath:
                                continue

                            picCountList.append(pic)
                            match = re.findall(pattern, pic)
                            if len(match) == 0:
                                errMsg += f"图片{pic}命名格式异常，无法解析对应的目标类型, 请检查!\n"
                                continue
                            
                            targetName = match[0]
                            if targetName not in targetDict:
                                errMsg += f"图片{pic}命名格式异常,无法解析对应的目标类型:{targetName}!\n"
                                continue
                            
                            targetDict[targetName] += 1

                    resDict["testDataDict"]["targetCount"] = targetDict
                    resDict["testDataDict"]["picList"] = picCountList
                except Exception as e:
                    traceback.print_exc()
                    errMsg += f"处理测试视频{video_name}出现异常:{str(e)}!\n"
                    resDict["errMsg"] = errMsg
                finally:
                    resDict["errMsg"] = errMsg
                    self.processed_data[str(i)] = {}
                    self.processed_data[str(i)]["videoInfo"] = {
                        "video_url": video_url,
                        "video_name": video_name,
                        "specification": specification,
                        "specificationDesc": specificationDesc,
                        "videoNumber": videoNumber,
                        "videoDesc": videoDesc,
                    }
                    self.processed_data[str(i)]["processData"] = resDict

            testUrl = [data["videoInfo"]["video_url"] for data in self.processed_data.values()]
            trueUrl = [key for key in self.true_data.keys()]
            if len(set(testUrl).intersection(set(trueUrl))) == 0:
                return False, f"测试视频url与报告模板url不匹配,无法导出报告!"
            return True, f"【{self.vca}】电梯半球-电瓶车智能测试[TN]数据预处理成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"【{self.vca}】电梯半球-电瓶车智能测试[TN]数据预处理出现异常:{str(e)}!"

    def mixedTargetDetection_TN_data_write(self) -> [bool, str]:
        """
        全结构化智能测试报告结果写入（正报数据）
        """
        returnMsg = ""
        returnFlag = False
        reportOverviewSheetIndex = "1"
        testDataSheetIndex = "6"
        try:
            # 1.报告总览
            model = self.raw_data.get("deviceInfo", {}).get("model", "")
            cellIndex = self.MIXEDTARGETDETECTION_XLSX_INDEX[reportOverviewSheetIndex]["cellIndex"][
                "model"]
            sheet = self.xlsx_obj["报告总览"]
            sheet[cellIndex].value = model

            # 2.版本程序
            firmwareVersion = self.raw_data.get("deviceInfo", {}).get("firmwareVersion", "")
            cellIndex = self.MIXEDTARGETDETECTION_XLSX_INDEX[reportOverviewSheetIndex]["cellIndex"][
                "firmwareVersion"]
            sheet = self.xlsx_obj["报告总览"]
            sheet[cellIndex].value = firmwareVersion

            # 3.平台
            platformName = self.raw_data.get("deviceInfo", {}).get("platformName", "")
            specification = f"""【平台】{platformName}\n【算法】****\n【算法帧率】****\n【检测分辨率】****\n【算法版本】****"""
            cellIndex = self.MIXEDTARGETDETECTION_XLSX_INDEX[reportOverviewSheetIndex]["cellIndex"][
                "platformName"]
            sheet = self.xlsx_obj["报告总览"]
            sheet[cellIndex].value = specification

            # 4.测试数据
            dataSheetName = self.MIXEDTARGETDETECTION_XLSX_INDEX[testDataSheetIndex]["sheetName"]
            sheet = self.xlsx_obj[dataSheetName]
            columnIndexDict = self.MIXEDTARGETDETECTION_XLSX_INDEX[testDataSheetIndex]["columnIndex"]
            startRow = self.MIXEDTARGETDETECTION_XLSX_INDEX[testDataSheetIndex]["startRowIndex"]

            # 清空模板中的测试数据
            clean_col_key_list = self.MIXEDTARGETDETECTION_XLSX_INDEX[testDataSheetIndex][
                "cleanDataColIndexList"]
            max_row = sheet.max_row
            for col_key in clean_col_key_list:
                cleanFlag, cleanMsg = self.xlsx_clean_col_data(sheet, col_key, startRow, max_row)
                if not cleanFlag:
                    returnMsg += f"【{self.vca}】报告模板{dataSheetName}中{col_key}列数据写入前清空失败:{cleanMsg}!\n"
                else:
                    print(cleanMsg)

            index = 1
            for i, data in self.processed_data.items():
                TrueValueDict = data.get("processData", {}).get("trueDataDict", {}).get("trueDataDict", None)
                rowIndex = data.get("processData", {}).get("trueDataDict", {}).get("rowIndex", None)
                if not rowIndex:
                    returnMsg += f'未获取到视频{i}的rowIndex字段，无法填写报告!\n'
                    continue
                elif not TrueValueDict:
                    print(f"【{self.vca}】测试数据中无真值,无法计算误差值,请输入真值文件!")

                # 真值数据填写
                if TrueValueDict is not None:
                    for targetName, TrueValue in TrueValueDict.items():
                        colIndexName = f"true_{targetName}"
                        if colIndexName not in columnIndexDict.keys():
                            returnMsg += f"【{self.vca}】真值{targetName}无填写索引配置,无法填写报告!\n"
                            continue
                        sheet[f'{colIndexName}{rowIndex}'].value = TrueValue

                # 测试结果数据
                targetCountDict = data.get("processData", {}).get("testDataDict", {}).get("targetCount", {})
                if len(targetCountDict) == 0:
                    returnMsg += f"【{self.vca}】测试数据中无目标计数,无法填写报告!\n"
                    continue

                for targetName, targetCount in targetCountDict.items():
                    colIndexName = f"test_{targetName}"
                    if colIndexName not in columnIndexDict.keys():
                        returnMsg += f"【{self.vca}】测试数据{targetName}无填写索引配置,无法填写报告!\n"
                        continue
                    sheet[f"{columnIndexDict[colIndexName]}{rowIndex}"].value = targetCount


                # 将推图叠加至报告中
                if self.picInsertEnabled:
                    picList = self.processed_data[i].get("processData", {}).get("testDataDict", {}).get("picList", [])
                    insertPicStartColIndex = columnIndexDict["insertPic"]
                    current_col_letter = column_index_from_string(insertPicStartColIndex)
                    for pic in picList:
                        insertPicStartColIndex = get_column_letter(current_col_letter)
                        self.insert_pic_to_excel(sheet, insertPicStartColIndex, rowIndex, pic)
                        current_col_letter =  column_index_from_string(insertPicStartColIndex)
                        current_col_letter += 1

                index += 1
                startRow += 1
            return True, f"【{self.vca}】数据写入报告成功!"
        except Exception as e:
            traceback.print_exc()
            return False, f"数据写入报告出现异常:{str(e)}!"
        finally:
            # 保存文件
            self.xlsx_obj.save(self.report_file_path)

    def mixedTargetDetection_load_true_data(self, filePath: str) -> [bool, str]:
        """
        全结构化真值读取
        """
        true_data_dict = AutoVivification()
        errMsg = ""
        try:
            if not os.path.exists(filePath):
                msg = f"【{self.vca}】真值数据文件不存在:{filePath}!"
                return False, msg

            if self.subClassType == "TN":
                sheetIndex = "6"
            else:
                return False, f"【{self.vca}】未知的子类类型:{self.subClassType}!"

            xlsx_obj = openpyxl.load_workbook(filePath, data_only=True)
            sheet = xlsx_obj[self.MIXEDTARGETDETECTION_XLSX_INDEX[sheetIndex]["sheetName"]]
            startRow = self.MIXEDTARGETDETECTION_XLSX_INDEX[sheetIndex]["startRowIndex"]
            sheetDict = self.MIXEDTARGETDETECTION_XLSX_INDEX[sheetIndex]["columnIndex"]

            for index in range(startRow, sheet.max_row + 1):
                videoUrl = sheet[f"{sheetDict['video_url']}{index}"].value
                if videoUrl is None or videoUrl == "":
                    continue
                true_data_dict[videoUrl] = {}
                if self.subClassType == "TN":
                    resDict = {
                        "face": 0,
                        "human": 0,
                        "vehicle": 0,
                        "nonMotor": 0,
                        "licensePlate": 0
                    }
                    for target in resDict.keys():
                        colIndex = f"true_{target}"
                        trueValue = sheet[f"{sheetDict[colIndex]}{index}"].value
                        resDict[target] = trueValue
                    true_data_dict[videoUrl]["trueValue"] = resDict

                true_data_dict[videoUrl]["rowIndex"] = index
            self.true_data = true_data_dict
            if errMsg != "":
                return True, errMsg
            return True, f"【{self.vca}】加载真值数据成功!"
        except Exception as e:
            traceback.print_exc()
            msg = f"【{self.vca}】加载真值数据出现异常:{str(e)}!"
            return False, msg

    def mixedTargetDetection_report_export(self, subClassType: "TN") -> None:
        """
        混合目标检测智能测试报告导出
        """
        returnMsg = ""
        returnFlag = False
        fun_dict = {
            "TN_process": self.mixedTargetDetection_TN_data_process,
            "TN_write": self.mixedTargetDetection_TN_data_write,
        }
        try:
            if self.VCA_NAME_INDEX[self.vca] != self.raw_data.get("VCA"):
                returnMsg += f"【{self.vca}】测试原始数据中的VCA字段与工具所选智能不一致，请检查!"
                return returnFlag, returnMsg
            # 1.创建报告
            create_flag, create_msg = self.create_result_xlsx()
            if not create_flag:
                returnMsg += create_msg
                return returnFlag, returnMsg

            # 2.数据处理
            key1 = f"{subClassType}_process"
            fun1 = fun_dict.get(key1)
            if fun1 is None:
                returnMsg += f"【{self.vca}】[{subClassType}数据]未找到对应的数据处理函数,请检查!"
                return returnFlag, returnMsg
            process_flag, process_msg = fun1()
            if not process_flag:
                returnMsg += process_msg
                return returnFlag, returnMsg

            # 3.数据写入报告
            key2 = f"{subClassType}_write"
            fun2 = fun_dict.get(key2)
            if fun2 is None:
                returnMsg += f"【{self.vca}】[{subClassType}数据]未找到对应的数据写入报告函数,请检查!"
                return returnFlag, returnMsg
            write_flag, write_msg = fun2()
            if not write_flag:
                returnMsg += write_msg
                return returnFlag, returnMsg

            returnFlag = True
            returnMsg = f"【{self.vca}】过视频测试报告导出成功!"
            return returnFlag, returnMsg
        except Exception as e:
            traceback.print_exc()
            returnMsg += f"【{self.vca}】导出过视频测试报告出现异常:{str(e)}!"
            return returnFlag, returnMsg
        finally:
            if not returnFlag:
                self.show_message_signal.emit(2, returnMsg)
            self.result_info_signal.emit(8, returnFlag, returnMsg, {})
            if returnFlag:
                self.result, self.msg = "P", returnMsg
            else:
                self.result, self.msg = "F", returnMsg

    def run(self):
        try:
            # 1、读取测试原始数据。
            load_flag, load_msg = self.load_raw_data(self.raw_data_path)
            if not load_flag:
                self.show_message_signal.emit(2, load_msg)
                self.result_info_signal.emit(8, False, load_msg, {})
                self.result, self.msg = "F", load_msg
                return

            # vca = self.raw_data.get("VCA")
            # if vca is None:
            #     msg = f"未找到VCA字段，无法导出报告，请检查原始数据!"
            #     self.show_message_signal.emit(2, msg, self._log_parse_id)
            #     return
            #
            # self.vca = vca
            
            vca = self.raw_data.get("VCA")
            if "aiop" in vca and len(self.raw_data.get("aiopInfo")) == 0:
                msg = f"该测试结果为aiop智能，但未找到aiopInfo字段，无法导出报告，请检查原始数据!"
                self.show_message_signal.emit(2, msg, self._log_parse_id)
                self.result_info_signal.emit(8, False, msg, {})
                self.result, self.msg = "F", msg
                return

            # 2、读取真值文件。
            true_data_flag = False
            true_data_msg = ""
            if self.true_data_path != "":
                readTrueFun = self.READ_GROUD_TRUE_DATA_DICT.get(self.vca)
                if readTrueFun is None:
                    self.show_message_signal.emit(2, f"未找到{self.vca}智能读取真值文件对应的执行函数!")
                    self.result_info_signal.emit(8, False, f"未找到{self.vca}智能读取真值文件对应的执行函数!", {})
                    self.result, self.msg = "F", f"未找到{self.vca}智能读取真值文件对应的执行函数!"
                    return
                method = getattr(self, readTrueFun)
                true_data_flag, true_data_msg = method(self.true_data_path)
                if not true_data_flag:
                    self.show_message_signal.emit(2, true_data_msg)
                    self.show_log.emit(1, true_data_msg, self._log_parse_id)
                    self.result, self.msg = "F", true_data_msg
                else:
                    self.show_log.emit(0, true_data_msg, self._log_parse_id)
            else:
                self.show_message_signal.emit(1, "未选择真值文件，自动化报告中将不包含真值信息")

            # 3、数据校验与报告导出
            fun = self.EXEC_FUN_DICT.get(self.vca)
            if fun is None or self.is_stop:
                self.show_message_signal.emit(2, f"未找到{self.vca}智能报告导出对应的执行函数!")
                self.result_info_signal.emit(8, False, f"未找到{self.vca}智能报告导出对应的执行函数!", {})
                self.result, self.msg = "F", f"未找到{self.vca}智能报告导出对应的执行函数!"
                return
            params = {"subClassType": self.subClassType}
            eval(f"self.{fun}(**params)")
        except Exception as e:
            traceback.print_exc()
            self.show_log.emit(2, f"智能报告导出出现异常:{str(e)}!", self._log_parse_id)
            self.result_info_signal.emit(8, False, "", {})
            self.result, self.msg = "F", f"智能报告导出出现异常:{str(e)}!"
        finally:
            # 数据库记录更新
            if len(self.insertDataToDB) == 0:
                print(f"数据库插入数据为空,不记录本次执行记录")
            else:
                self.insertDataToDB["testResult"] = {
                    "result": self.result,
                    "resultMsg": self.msg
                }
                self.insertDataToDB["testConfig"]["aiopLabelInfo"] = self.aiop_targetID_dict
                self.insertDataToDB["testEndTime"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                insertFlag, insertMsg = insert_or_update_data_to_databse(
                    toolName="FVTT",
                    inserData=self.insertDataToDB
                )
                if not insertFlag:
                    self.result_info_signal.emit(8, False, insertMsg, {})
                else:
                    self.result_info_signal.emit(8, True, insertMsg, {})

    def stop(self):
        self.is_stop = True


if __name__=='__main__':

    file_path = r"D:\Project\fakeVideoTestTool\Documents\requirements\V2.1需求依赖文件\10.40.0.219\testResult\manual_20250724171301_channel1_Smart_testResult.json"
    true_path = r""
    report_thread = ReportGenerator(
        raw_data_path=file_path,
        true_data_path=true_path,
    )
    report_thread.run()



