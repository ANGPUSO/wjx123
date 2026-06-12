# -*- coding: utf-8 -*-
"""
@Auth ： Fanghe.Lin
@File ：listenServer.py
@IDE ：PyCharm
@Time ： 2024/10/30 16:41
@Institution: Hikvision, China
"""

import os, sys
cur_path = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))
print(cur_path)
sys.path.append(cur_path)
# os.chdir(cur_path)
import tornado.web
import tornado.ioloop
from tornado.options import options
import json
from PyQt6.QtCore import QThread, pyqtSignal
import traceback
from LIBS.toolComFun import get_local_ip
from SRC.queueUtil import msg_queue, status_queue
import asyncio
import signal
from CONFIG import FAKE_VIDEO_LISTENER_SERVER_PORT
from multiprocessing import Queue
import queue

class FakeVideoListener(QThread):
    show_log_signal = pyqtSignal(int, str, int)
    fake_video_result_signal = pyqtSignal(object)

    def __init__(self, pipe=None, task_queue: Queue=Queue(maxsize=100), *args, **kwargs):
        QThread.__init__(self, pipe, *args, **kwargs)
        self._app = None
        self.ip = ""
        self.port = 8889
        self._set_up_success = False
        self.task_queue = task_queue

    def _main(self):
        self.ip = get_local_ip()
        if self.ip == "":
            self.show_log_signal.emit(2, "获取本地IP失败", 1)
        else:
            self._set_up_listen_server()

    def _make_app(self):
        print(f"启动过视频监听服务...")
        return tornado.web.Application(
            [
                (r"/fakeVideo/msg", MsgListener),
                (r"/fakeVideo/status", StatusListener),
                (r"/fakeVideoListener/stop", ListenerStop)
            ],
            debug=True
        )

    def _set_up_listen_server(self):
        """
        启动过视频过程监听服务
        :return:
        """
        try:
            self._app = self._make_app()
            self._app.listen(self.port, self.ip)
            print(f"before fakeVideoListener server start at {self.ip}:{self.port}")
            # await asyncio.Event.wait()
            # tornado.ioloop.IOLoop.current().start()
            # self._app.listen(8889, self.ip)
            ioloop = tornado.ioloop.IOLoop.current()
            # signal.signal(signal.SIGINT, self.signal_handler)
            self._set_up_success = True
            ioloop.start()
            print(f"after fakeVideoListener server start at {self.ip}:{self.port}")
        except Exception as e:
            self.show_log_signal.emit(2, f"启动过视频过程监听服务失败:{e}", 1)
            traceback.print_exc()

    @classmethod
    def signal_handler(cls, signal, frame):
        tornado.ioloop.IOLoop.instance().add_callback(cls.stop_callback)

    @classmethod
    def stop_callback(cls):
        print(f"fakeVideoListener server stop!")
        tornado.ioloop.IOLoop.instance().stop()

    def run(self):
        self._main()
        while self._set_up_success:
            try:
                task, params = self.task_queue.get(block=True, timeout=1)
                print(f"fakeVideoListener get task: {task} params: {params}")
                # eval(f"self.{task}(**params)")
            except queue.Empty:
                pass

    def stop(self):
        self.stop_callback()
        self._set_up_success = False

    def __del__(self):
        print("fakeVideoListener server __del__!")

class MsgListener(tornado.web.RequestHandler):
    def set_default_headers(self):
        self.set_header("Content-type", "application/json")
    def post(self):
        """
        接收过视频过程打印信息
        :param:
            jobId: str 任务ID(由过视频任务下发报文的jobId字段确定)
            deviceIp: str 设备IP
            msg: str 日志

        :return:
            Success: bool = False/True
            Message: str = 参照下述错误类型映射表
            data: List/Dict = None
            ErrType:
                1）100200: 接口请求成功!
                2）100201: 报文参数异常（加载报文参数出现异常；jobId/deviceIp内容为空）！
                3）100202: 其他未知异常！

        - 返回示例
            {
            'Success': False,
            'Message': '报文参数异常（ip为空）!',
            'data': None,
            'ErrType': 100201
             }
        """
        response = {
            "Success": True,
            "Message": "接口请求成功!",
            "data": None,
            "ErrType": 100200
        }
        try:
            try:
                DATA = json.loads(self.request.body)
            except Exception as e:
                self.set_status(500)
                response["Success"] = False
                response["Message"] = f"加载报文参数为json出现异常（{e}）!"
                response["ErrType"] = 100201
                self.write(json.dumps(response))
                return

            print(f"msg server listner:{DATA}")

            jobId = DATA.get("jobId", "")
            deviceIp = DATA.get("deviceIp", "")
            msg = DATA.get("msg","")
            if jobId == "":
                self.set_status(500)
                response["Success"] = False
                response["Message"] = f"jobId为空(jobId:{jobId})!"
                response["ErrType"] = 100201
                self.write(json.dumps(response))
                return

            if deviceIp == "":
                self.set_status(500)
                response["Success"] = False
                response["Message"] = f"deviceIp为空(deviceIp:{deviceIp})!"
                response["ErrType"] = 100201
                self.write(json.dumps(response))
                return

            msg_queue.put({
                "jobId": jobId,
                "deviceIp": deviceIp,
                "msg": msg
            })
            # print(self.request.body)    # 测试后删除
            self.write(json.dumps(response))
        except Exception as e:
            traceback.print_exc()
            self.set_status(500)
            response["Success"] = False
            response["Message"] = f"其他未知异常({e})!"
            response["ErrType"] = 100202
            self.write(json.dumps(response))

class StatusListener(tornado.web.RequestHandler):
    def set_default_headers(self):
        self.set_header("Content-type", "application/json")
    def post(self):
        """
        接收过视频过程状态节点
        :param:
            jobId: str = 任务ID
            deviceIp: str = 设备IP
            actionType: str = 操作类型
                pvs_getParms    获取参数
                pvs_createLink  创建连接
                pvs_init        过视频初始化
                pvs_start       过视频开始
                pvs_sending     过视频发送数据
                pvs_stop        过视频停止
                pvs_uninit      过视频去初始化
            errCode: str = 错误码
                200: 执行成功
                500: 设备端异常
                400: 过视频服务异常
            msg: str = 消息

        :return:
            Success: bool = False/True
            Message: str = 参照下述错误类型映射表
            data: List/Dict = None
            ErrType:
                1）100200: 接口请求成功!
                2）100201: 报文参数异常（加载报文参数出现异常；jobId/deviceIp/actionType/errCode内容为空）！
                3）100202: 其他未知异常！

        - 返回示例
            {
            'Success': False,
            'Message': '报文参数异常（ip为空）!',
            'data': None,
            'ErrType': 100201
             }
        """
        response = {
            "Success": True,
            "Message": "接口请求成功!",
            "data": None,
            "ErrType": 100200
        }
        try:
            try:
                DATA = json.loads(self.request.body)
            except Exception as e:
                self.set_status(500)
                response["Success"] = False
                response["Message"] = f"加载报文参数为json出现异常（{e}）!"
                response["ErrType"] = 100201
                self.write(json.dumps(response))
                return

            print(f"status server listner:{DATA}")
            jobId = DATA.get("jobId", "")
            deviceIp = DATA.get("deviceIp", "")
            actionType = DATA.get("actionType", "")
            errCode = DATA.get("errCode", "")
            msg = DATA.get("msg", "")
            if jobId == "":
                self.set_status(500)
                response["Success"] = False
                response["Message"] = f"jobId为空(jobId:{jobId})!"
                response["ErrType"] = 100201
                self.write(json.dumps(response))
                return

            if deviceIp == "":
                self.set_status(500)
                response["Success"] = False
                response["Message"] = f"deviceIp为空(deviceIp:{deviceIp})!"
                response["ErrType"] = 100201
                self.write(json.dumps(response))
                return

            if actionType == "":
                self.set_status(500)
                response["Success"] = False
                response["Message"] = f"actionType为空(actionType:{actionType})!"
                response["ErrType"] = 100201
                self.write(json.dumps(response))
                return

            if errCode == "":
                self.set_status(500)
                response["Success"] = False
                response["Message"] = f"errCode为空(errCode:{errCode})!"
                response["ErrType"] = 100201
                self.write(json.dumps(response))
                return

            if actionType in ["pvs_uninit", "pvs_stop","pvs_uploadps","pvs_upload_finish","pvs_upload264","pvs_uploadbin"] or errCode != 200:
                status_queue.put({
                    "jobId": jobId,
                    "deviceIp": deviceIp,
                    "actionType": actionType,
                    "errCode": errCode,
                    "msg": msg
                })
                response["Message"] += f"过视频当前任务为{actionType},下发终止过视频任务命令!"
            else:
                response["Message"] += f"过视频当前任务为{actionType}!"
            # print(self.request.body)  # 测试后删除
            self.write(json.dumps(response))
        except Exception as e:
            traceback.print_exc()
            self.set_status(500)
            response["Success"] = False
            response["Message"] = f"其他未知异常({e})!"
            response["ErrType"] = 100202
            self.write(json.dumps(response))

class ListenerStop(tornado.web.RequestHandler):
    def set_default_headers(self):
        self.set_header("Content-type", "application/json")

    def post(self):
        self.write(f"fakeVideoListener server stop!")
        tornado.ioloop.IOLoop.instance().stop()
        print(f"fakeVideoListener server stop!")


def make_app() -> object:
    return tornado.web.Application(
        [
            (r"/fakeVideo/msg", MsgListener),
            (r"/fakeVideo/status", StatusListener),
            (r"/fakeVideoListener/stop", ListenerStop)
        ],
        debug=True
    )

def signal_handler(signal, frame):
    tornado.ioloop.IOLoop.instance().add_callback(stop_callback)

def stop_callback():
    print(f"fakeVideoListener server stop!")
    tornado.ioloop.IOLoop.instance().stop()

async def main_1(port:int, ip:str) -> None:
    app = make_app()
    app.listen(port, ip)
    await asyncio.Event().wait()


def setup(port: int, ip: str) -> None:
    ip = get_local_ip()
    app = make_app()
    app.listen(FAKE_VIDEO_LISTENER_SERVER_PORT, ip)

    ioloop = tornado.ioloop.IOLoop.current()
    signal.signal(signal.SIGINT, signal_handler)
    ioloop.start()

def test_main():
    ip = get_local_ip()
    port = FAKE_VIDEO_LISTENER_SERVER_PORT
    app = make_app()
    app.listen(port, ip)
    ioloop = tornado.ioloop.IOLoop.current()
    ioloop.run_in_executor()



if __name__ == '__main__':
    import socket
    def get_local_ip():
        try:
            local_ip = socket.gethostbyname(socket.gethostname())
            return local_ip
        except Exception as e:
            print(str(traceback.format_exc()), "ERROR")
            return ""

    ip = get_local_ip()
    port = 8889
    # asyncio.run(main(port, ip))
    print(f"fakeVideoListener server start at {ip}:{port}")

    # listener = FakeVideoListener()

    app = make_app()
    app.listen(port, ip)
    ioloop = tornado.ioloop.IOLoop.current()
    signal.signal(signal.SIGINT, signal_handler)
    ioloop.start()
    # FakeVideoListenServer = FakeVideoListener()
    # FakeVideoListenServer.start()