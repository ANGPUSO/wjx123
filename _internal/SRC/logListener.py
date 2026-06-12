# -*- coding: utf-8 -*-
"""
@Auth ： Fanghe.Lin
@File ：logListener.py
@IDE ：PyCharm
@Time ： 2024/11/28 16:38
@Institution: Hikvision, China
"""
from PyQt6.QtCore import QThread, pyqtSignal
import queue
import traceback
import time


class LogListener(QThread):
    """
    日志监听线程
    """
    show_log_signal = pyqtSignal(int, str, int)                 # 日志信号函数
    ui_update_signal = pyqtSignal(int, bool, str, dict)         # UI更新信号函数
    progress_signal = pyqtSignal(int)                                  # 进度条信号函数
    SIGNAL_DICT = {
        "FVT":{
            "SINGLE TASK OVER":10,
            "TEST OVER":7
        },
        "APS":{
            "TEST OVER":11,
        }
    }

    def __init__(self, pipe=None, testType="FVT", *args, **kwargs):
        QThread.__init__(self, pipe, *args, **kwargs)
        self.pipe = pipe
        self._fakeVideoServer_msg_queue = None
        self.num = 0
        self._log_parse_id = 1
        self.ifStop = False
        self.testType = testType     # FVT-过视频测试，APS-实际点位测试

    def render(self, pipe, fakeVideoServer_msg_queue):
        """
        动态变量赋值
        :param q:
        :param num:
        :return:
        """
        self.pipe = pipe
        self._fakeVideoServer_msg_queue = fakeVideoServer_msg_queue
        self.start()

    def run(self):
        """
        循环监听
        :return:
        """
        print(f"日志监听线程启动, msg queue id:{id(self._fakeVideoServer_msg_queue)}...")
        while not self.ifStop:
            try:
                if self.testType == "FVT":
                    # 过视频日志打印
                    try:
                        Dict = self._fakeVideoServer_msg_queue.get(block=False)
                        print(f"msg_queue 当前队列大小: {self._fakeVideoServer_msg_queue.qsize()}")
                        jobId = Dict.get("jobId")
                        deviceIp = Dict.get("deviceIp")
                        msg = Dict.get("msg")
                        print(f"LogListener for fakeVideoServer msg queue:[jodId:{jobId}], [ip:{deviceIp}], [msg:{msg}]")
                        display_msg = f"过视频任务回填信息:{msg}"
                        self.show_log_signal.emit(0, display_msg, self._log_parse_id)
                    except queue.Empty:
                        pass
                    except Exception as e:
                        print(f"error:{e}")
                        traceback.print_exc()
                # time.sleep(1)

                # # 判断管道是否已经关闭
                # if self.pipe.poll():
                #     print(f"logListener pipe is closed!")
                #     break
                val = self.pipe.recv()
                printType, msg, labelID, progress_value = val
                print(f"log listener:{msg}")
                self.show_log_signal.emit(int(printType), str(msg), int(labelID))
                self.progress_signal.emit(int(progress_value))
                if "TEST OVER" in str(msg):
                    print("日志监听线程结束")
                    signal = self.SIGNAL_DICT[self.testType]["TEST OVER"]
                    if printType == 2:
                        self.ui_update_signal.emit(signal, False, msg, {})
                    else:
                        self.ui_update_signal.emit(signal, True, msg, {})
                    self.ifStop = True
                    break
                
                if "SINGLE TASK OVER" in str(msg):
                    signal = self.SIGNAL_DICT[self.testType]["SINGLE TASK OVER"]
                    self.ui_update_signal.emit(signal, False, msg, {})
            except Exception as e:
                traceback.print_exc()
                print(f"日志线程出现异常:{e}!")
                pass

    def stop(self) -> None:
        self.ifStop = True