# -*- coding: utf-8 -*-
"""
@Auth ： Fanghe.Lin
@File ：toolComFun.py
@IDE ：PyCharm
@Time ： 2024/10/31 13:47
@Institution: Hikvision, China
"""
import time, datetime
import traceback
from PyQt6.QtWidgets import QMessageBox
import requests
import json
from win32com.client import Dispatch
from CONFIG import BASE_PATH, OUTPUT_BASE_PATH
from qdTools.LogHelp import Logger
import sys, os
import threading
import psutil
import socket
import httpx
import asyncio


# 进程运行状态监控类
class ProcessMonitor(threading.Thread):
    def __init__(self, pid: int) -> None:
        super().__init__()
        self.pid = pid
        self.isStop = False

    def run(self) -> None:
        """
        监控进程的运行状态
        :param pid: 进程ID
        :return: None
        """
        while not self.isStop:
            try:
                # 检查进程是否存在
                print(f"[Application] [pid:{self.pid}] [process status:{psutil.Process(self.pid).status()}] [process CPU%:{psutil.Process(self.pid).cpu_percent()}%] [process memory:{round(int(psutil.Process(self.pid).memory_info().rss)/1024/1024, 2)} MB]")

                # 打印整个电脑的内存情况
                memory = psutil.virtual_memory()
                total_memory = memory.total
                available_memory = memory.available
                used_memory = memory.used
                memory_percent = memory.percent
                PC_info = f"[PC CPU info in total process] [CPU usage:{psutil.cpu_percent()}%] [total_memory:{total_memory / (1024 ** 3):.2f} GB] [available_memory:{available_memory / (1024 ** 3):.2f} GB] [used_memory:{used_memory / (1024 ** 3):.2f} GB] [memory_percent:{memory_percent}%]"
                print(PC_info)

            except OSError:
                print(f"Applicaiton process does not exit")
            time.sleep(10)

    def stop(self) -> None:
        self.isStop = True

# 获取当前时间
def get_current_time(timeType: int=1) -> str:
    """
    获取当前时间
    :param timeType:
        0:2024-11-24_09_32_39
        1:2024-11-24 09:32:41
    :return:
        时间字符串
    """
    currentTime = time.strftime('%Y-%m-%d_%H_%M_%S', time.localtime(time.time())) if timeType == 0 else str(
        datetime.datetime.now())[:19]
    return currentTime

# 自定义异常函数
def excepthook(exc_type, exc_value, exc_traceback):
    # 将异常信息转化为字符串
    traceback.print_exc()
    exception_str = ''.join(traceback.format_exception(exc_type, exc_value, exc_traceback))
    print(f"system running error: {exception_str}")

    # 显示崩溃提醒框
    QMessageBox.critical(None, "异常",
                         f"出现异常，请联系[林芳禾]排查，请勿关闭此弹窗或截图保留！！！\n异常信息：{exception_str}")

# 云查询函数
def service_cfg(service_type="FVVCATT_VERSION"):
    """查询服务配置信息"""
    url = 'http://hice.hikvision.com.cn/gw1/frontends_group_qd/CATTDataManage/CloudParameter/Operation'
    data = {
        "name": service_type,
        "userName": "linfanghe",
        "operation": "view"
    }

    try:
        searchReq = requests.post(url, data=json.dumps(data), timeout=5)
        searchData = searchReq.json()
        searchReq.close()
        if not searchData['Success']:
            return False, f'连接云空间获取{service_type}云服务配置失败,请联系集成测试工具开发组排查!'
        CFG = searchData["msg"]["currentVersion"]
        return True, CFG
    except Exception as ex:
        print(traceback.print_exc())
        return False, f'连接云空间获取{service_type}云服务配置出现异常:{str(ex)}!请联系集成测试工具开发组排查!'

# 版本校验
def checkToolVersion(tool_exe_name: str, tool_name: str="FVTT_GENERAL_VERSION") -> None:
    """
    检查软件版本
    :params tool_exe_name: 工具可执行文件名称，以exe为结尾
    :params tool_name: 工具云函数查询类型的名称
    :return: None
    """
    try:
        parser = Dispatch("Scripting.FileSystemObject")
        current_version = parser.GetFileVersion(BASE_PATH + '\\' + tool_exe_name)
        current_version_list = current_version.split('.')
        print(f"当前所运行工具的版本为：{current_version}")
        flag, newest_version = service_cfg(tool_name)
        if not flag:
            return False, newest_version

        newest_version_list = newest_version.split('.')
        print(f"工具已发布的最新版本为：{newest_version}")

        # 对照年月日
        for i in range(4):
            if current_version_list[i] == newest_version_list[i]:
                continue
            else:
                return False, f"当前{tool_name}版本为{current_version},最新版本为{newest_version},请使用最新版{tool_name}！"
        return True, f"当前{tool_name}已是最新版本，请开始运行！"
    except Exception as e:
        print(str(traceback.format_exc()), "ERROR")
        return False, f"校验{tool_exe_name}测试工具{tool_name}版本出现异常:{str(e)},请联系工具开发排查!"

def query_video_box_ip(service_type="FVVCATT_VERSION") -> [bool, str]:
    """
    查询视频盒子服务IP
    :params service_type: 服务类型
    :return: bool, str
    """
    url = 'http://hice.hikvision.com.cn/gw1/frontends_group_qd/CATTDataManage/CloudParameter/Operation'
    data = {
        "name": service_type,
        "userName": "linfanghe",
        "operation": "view"
    }
    try:
        searchReq = requests.post(url, data=json.dumps(data), timeout=5)
        searchData = searchReq.json()
        searchReq.close()
        if not searchData['Success']:
            return False, f'连接云空间获取{service_type}云服务配置失败,请联系集成测试工具开发组排查!'
        CFG = searchData["msg"]["FAKE_VIDEO_SERVER"]
        flag = True
        if len(CFG) != 4:
            flag = False
            return flag, f'连接云空间获取{service_type}云服务查询视频盒子IP配置异常(fakeVideoServerIpDict:{str(CFG)}),请联系集成测试工具开发组排查!'
        for server_name, ip in CFG.items():
            if ip == "":
                flag = False
                return flag, f'连接云空间获取{service_type}云服务查询视频盒子IP配置异常(fakeVideoServerIpDict:{str(CFG)}),请联系集成测试工具开发组排查!'
        return True, CFG
    except Exception as e:
        traceback.print_exc()
        return False, f'连接云空间获取{service_type}云服务查询视频盒子IP配置出现异常:{str(e)}!请联系集成测试工具开发组排查!'

# 测试初始化日志
def init_dev_log() -> [bool, str]:
    """
    测试日志初始化
    :params None
    :return:
        [bool, str]: [日志初始化是否成功，日志初始化信息]
    """

    try:
        # 1.获取当前执行路径
        print("before init log...")
        nowdate_path = datetime.datetime.now().strftime('%Y-%m-%d')
        nowdate = datetime.datetime.now().strftime('%Y%m%dT%H%M%S')

        # 组装日志路径
        log_path = os.path.join(BASE_PATH, 'logs', nowdate_path)

        if not os.path.exists(log_path):
            os.makedirs(log_path)

        log_name = f"{nowdate}_device_operation_log.txt"

        # 输出重定向
        sys.stdout = Logger(
            path=log_path,
            name=log_name,
            max_bytes=1024*1024*30,
            backup_count=30
        )
        return True, os.path.join(log_path, log_name)
    except Exception as e:
        traceback.print_exc()
        msg = f"测试日志初始化失败：{e}!"
        print(msg)
        return False, msg

def get_local_ip():
    try:
        local_ip = socket.gethostbyname(socket.gethostname())
        return local_ip
    except Exception as e:
        print(str(traceback.format_exc()), "ERROR")
        return ""

def insert_or_update_data_to_databse(toolName: str, inserData: dict, *args, **kwargs) -> [bool, str]:
    """
    测试记录插入数据库
    """
    try:
        # 云函数查询工具配置信息
        service_type = "TEST_TOOL_COLLECTION_NAME"
        url = 'http://hice.hikvision.com.cn/gw1/frontends_group_qd/CATTDataManage/CloudParameter/Operation'
        data = {
            "name": "TEST_TOOL_COLLECTION_NAME",
            "userName": "linfanghe",
            "operation": "view"
        }

        try:
            searchReq = requests.post(url, data=json.dumps(data), timeout=5)
            searchData = searchReq.json()
            searchReq.close()
            if not searchData['Success']:
                return False, f'连接云空间获取{service_type}云服务配置失败,请联系集成测试工具开发组排查!'
            CFG = searchData["msg"]
            if toolName not in CFG:
                return False, f'云空间参数配置中未获取到{toolName}工具相关信息,请联系集成测试工具开发组添加!'
            CN = CFG[toolName]["CN"]
            API = CFG[toolName]["API"]
            COLLECTION_NAME = CFG[toolName]["COLLECTION"]
        except Exception as ex:
            print(traceback.print_exc())
            return False, f'连接云空间获取{service_type}云服务配置出现异常:{str(ex)}!请联系集成测试工具开发组排查!'

        print(f"sys.executable:{sys.executable}")
        if datetime.datetime.now() > datetime.datetime(2026, 1, 26) and not sys.executable.endswith('python.exe'):
            url = f"http://hice.hikvision.com.cn/gw1/{API}"
        else:
            url = f"http://10.41.203.23:9000/{API}"

        try:
            req = requests.post(url, json=inserData, timeout=20)
            statusCode = req.status_code
            content = req.json()
            req.close()
            print(f"insert_or_update_testRecord_to_database content : {content}")
        except Exception as why:
            print(f"insert_or_update_testRecord_to_database error : {str(why)}")
            return False, f"数据库记录失败:{why}"

        if statusCode != 200 or "code" not in str(content):
            return False, "执行记录更新数据库失败,请重试!"

        data = content.get("data")
        Success = data.get("Success")
        msg = data.get("msg")
        if not Success:
            return False, msg
        return True, "执行记录更新数据库成功!"
    except Exception as e:
        print(str(traceback.format_exc()))
        msg = f"测试结果记录数据库失败:{str(e)}"
        return False, msg

# 通用云查询函数
def service_cfg_general(service_type):
    """查询服务配置信息"""
    url = 'http://hice.hikvision.com.cn/gw1/frontends_group_qd/CATTDataManage/CloudParameter/Operation'
    data = {
        "name": service_type,
        "userName": "linfanghe",
        "operation": "view"
    }

    try:
        searchReq = requests.post(url, data=json.dumps(data), timeout=5)
        searchData = searchReq.json()
        searchReq.close()
        if not searchData['Success']:
            return False, f'连接云空间获取{service_type}云服务配置失败,请联系集成测试工具开发组排查!'
        CFG = searchData["msg"]
        return True, CFG
    except Exception as ex:
        print(traceback.print_exc())
        return False, f'连接云空间获取{service_type}云服务配置出现异常:{str(ex)}!请联系集成测试工具开发组排查!'

def create_file_path(path, file_type: str, *args, **kwargs) -> str:
    """
    根据传入的参数生成文件名
    :param path: 文件路径
    :param file_type:文件类型后缀
    :param args: 根据该参数生成具体的文件名
    :param kwargs:
    :return:
    """
    os.makedirs(path, exist_ok=True)
    return os.path.join(
        path,
        datetime.datetime.now().strftime("%Y%m%d%H%M%S") + \
        '_' + '_'.join([str(i) for i in list(args)]) + "." + file_type
    )

def get_all_projectInfo(
        loginName: str,
        pageNum: int=None,
        lineNum: int=None,
        searchCondition: str=None,
        projStatus: str=None
) -> [bool, dict]:
    """
    查询所有项目的信息
    arg1分页；arg2行数；arg3搜索条件(项目名称、项目编号)；arg4项目状态正常结项-NE 执行中-INP 异常结项-ANE
    """
    url = "https://hice.hikvision.com.cn/gw1/frontendsGroupDataserver/openapi?ApiKey=149001239"
    try:
        data = {
            "arg0": loginName,
            "arg1": pageNum,
            "arg2": lineNum,
            "arg3": searchCondition,
            "arg4": projStatus
        }
        import warnings
        from urllib3.exceptions import InsecureRequestWarning

        # 禁用SSL警告
        warnings.simplefilter('ignore', InsecureRequestWarning)
        searchReq = requests.post(url, data=json.dumps(data), timeout=15, verify=False)
        searchData = searchReq.json()
        searchReq.close()
        if not searchData['Success']:
            return False, f'查询项目信息失败:{searchReq.get("msg")},请联系集成测试工具开发组排查!'
        return True, searchData
    except Exception as e:
        traceback.print_exc()
        msg = f"通过软管平台查询项目信息异常:{e}"
        return False, msg


async def notice_by_hiklink(recipient=None, content=""):
    """
    通过Hiklink通知相关信息

    Args:
        recipient : 通知接收人, 列表
        content : 通知具体内容
    """
    try:
        print(f"Hiklink Notice recipient={recipient}")
        print(f"Hiklink Notice content={content}")

        noticeData = {
            "recipient": recipient,
            "content": content
        }
        url = "https://hice.hikvision.com.cn/gw1/frontendsGroupDataserver/sendHiklink"

        async with httpx.AsyncClient(verify=False, timeout=25) as client:
            try:
                resp = await client.post(url=url, json=noticeData)
            except Exception as e:
                print(traceback.format_exc())
                msg = f"触发Hiklink通知出现异常:{str(e)}!"
                print(msg)
                return False, msg

        print(f"Hiklink Notice req.status_code={resp.status_code}")
        reqData = resp.json()
        print(f"Hiklink Notice req.json={reqData}")

        return True, "Hiklink通知成功!"
    except Exception as e:
        print(traceback.format_exc())
        msg = f"触发Hiklink通知出现异常:{str(e)}!"
        print(msg)
        return False, msg

if __name__=='__main__':
    print(get_local_ip())

    # 3. 抑制 urllib3 / httpx 的 SSL 警告信息 (因为代码中使用了 verify=False)
    import urllib3

    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    msg = f"""[测试结果汇总]:
    1. 总测试数: 1
    2. 通过数: 1
    3. 失败数: 1
    4. 未执行数: 1
    5. 消息详情总结: 1】
请确认测试结果!
"""
    # 4. 使用 asyncio.run() 执行异步函数
    result = asyncio.run(
        notice_by_hiklink(recipient=["linfanghe"], content=msg)
    )

    print(f"最终执行结果: {result}")