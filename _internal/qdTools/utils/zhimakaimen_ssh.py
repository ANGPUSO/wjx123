# -*- coding: utf-8 -*-
"""
@Auth ： Fanghe.Lin
@File ：zhimakaimen_ssh.py
@IDE ：PyCharm
@Time ： 2024/5/31 13:54
@Institution: Hikvision, China
"""

import re
import json
import urllib
import paramiko
import time
import ssl
import base64
import requests
from functools import wraps
from http import cookiejar as cookielib
import traceback


def sslwrap(func):
    @wraps(func)
    def bar(*args, **kw):
        kw['ssl_version'] = ssl.PROTOCOL_TLSv1
        return func(*args, **kw)

    return bar

ssl.wrap_socket = sslwrap(ssl.wrap_socket)
ssl._create_default_https_context = ssl._create_unverified_context

class Zhimakaimen:
    OPENAPI_AUTH_SERVER_ENDPOINT = 'https://hicode-auth-hz.hikvision.com/oauth/token'
    OPENAPI_AUTH_SERVER_CLIENT_ID = '30075'
    OPENAPI_AUTH_SERVER_CLIENT_SECRET = 'qnKi6CIQzxJhb5lqan5lKOq5h4RZV7iHATq0Yn1mxBSVEk8RfiRPXBgdGG8ynZj2'
    OPENAPI_INTERFACE = "https://itapi.hikvision.com/api/"

    def __init__(self, username=None, password=None):
        '''
        参数说明：
        username：oa用户名，已废弃，直接填None即可
        password：oa密码，已废弃，直接填None即可
        zhima：芝麻开门设备特征码或密码重置的密钥申请口令
        '''
        # 此处填写oa账户名和密码
        self.g_user = ''
        self.g_pass = ''
        self.token = None
        self.session = requests.Session()

    def _get_token(self):
        url = self.OPENAPI_AUTH_SERVER_ENDPOINT
        data = {
            "grant_type": "client_credentials",
            "client_id": self.OPENAPI_AUTH_SERVER_CLIENT_ID,
            "client_secret": self.OPENAPI_AUTH_SERVER_CLIENT_SECRET
        }

        header = {
            'Content-Type': 'application/x-www-form-urlencoded'
        }

        ret, resp = self.post(url=url,
                              data=urllib.parse.urlencode(data),
                              headers=header,
                              auth=False)
        if not ret:
            print(f'获取Application Token异常, {resp}')
            return None
        if resp.get('http_status_code') == 200:
            return resp.get('access_token')
        else:
            print(
                f"获取token失败:{resp.get('http_status_code')}, {resp.get('message')}")
            return None

    def _init(self):
        self.token = self._get_token()
        return self.token is not None

    def post(self, url, params=None, data=None, headers=None, auth=True, json=None):
        return self.request(
            'POST',
            url,
            params=params,
            data=data,
            headers=headers,
            auth=auth, json=json)

    def request(self, method, url, params=None, data=None, headers=None, auth=True, json=None):
        if auth:
            if not self.token and not self._init():
                return False, {'code': -1, 'message': '获取token失败'}
            headers = headers if isinstance(headers, dict) else {}
            headers.update({
                'X-HiCode-Authorization': f'Bearer {self.token}',
                'X-CloudApi-ClientId': self.OPENAPI_AUTH_SERVER_CLIENT_ID
            })
        try:
            res = self.session.request(
                method,
                url,
                params=params,
                data=data,
                json=json,
                headers=headers, timeout=5)
            if res.status_code != 200:
                print(f"请求[{url}]失败: {res.status_code}; 响应：{res.text}")
                return False, {
                    'http_status_code': res.status_code,
                    'message': res.text
                }
            response = res.json()
            response.update({'http_status_code': res.status_code})
            # 认证信息错误
            if response.get('code') == '403003':
                print(
                    f"认证信息错误: {response.get('message')}, run self._init()")
                # 重新请求token
                if self._init():
                    return self.request(method, url,
                                        params=params, data=data,
                                        headers=headers,
                                        auth=auth, json=json)
                else:
                    print(f"认证信息错误: {response.get('message')}")
                    return False, res

            return True, response
        except TimeoutError:
            print(f"请求it接口超时: {url}")
            return False, {
                "message": "请求it接口超时"
            }
        except Exception as e:
            print(f"请求it接口失败: {url}, 错误信息: {e}")
            return False, {
                "message": f"请求it接口失败, 错误信息: {e}"
            }

    def Psh_Inside(self, inStr):
        '''
          获取芝麻开门口令
          '''
        ret, ret_msg = self.post(self.OPENAPI_INTERFACE, headers={
            'X-CloudApi-ApiKey': '10568011346'
        }, json={
            "source": inStr,
            "userName": 'tuzhixing'
        })
        if ret:
            return ret_msg.get('data', {}).get('data')
        else:
            return None

    def GetZhima(self, inStr):
        ret = self.Psh_Inside(inStr)
        if ret:
            # sql = f"insert into com_data (DKey, DValue) values ('{self.g_key_str}', '{ret['data']}')"
            # self.mysql.execute_replay(sql)
            return ret
        else:
            return None


class MySShConnect():
    def __init__(self, ip, username, password):
        self.ip = ip
        self.username = username
        self.password = password
        self.port = 22

    def SSH_client(self, port=22):
        recv_buffer = 99999
        self.port = port
        try:
            ssh = paramiko.SSHClient()  # 1.创建一个ssh对象
            ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy(
            ))  # 2.解决问题:如果之前没有，连接过的ip，会出现选择yes或者no的操作，自动选择yes
            ssh.connect(hostname=self.ip,
                        port=port,
                        username=self.username,
                        password=self.password,
                        timeout=30,
                        allow_agent=False,
                        look_for_keys=False)  # 3.连接服务器
            connect_result = True
        except Exception as e:
            # 不能正常连接的server打印信息到控制台
            print(f"SSH连接创建失败:{str(e)}")
            recv_buffer = str(e)
            connect_result = False
        return ssh, recv_buffer, connect_result

    def psh_koulin(self, ssh):
        kaimenCmds = ["debug\n", "zhimakaimen\n"]
        koulin = ''
        for cmd in kaimenCmds:
            ssh.send(cmd)
            koulin = ssh.recv(115200).decode("utf-8", "ignore")
            while (not koulin.endswith(': ')) and (
                    not koulin.endswith('# ')) and (len(koulin) < 1024 * 10):
                koulin = koulin + ssh.recv(115200).decode("utf-8", "ignore")
            if (len(koulin) != 0) and ("help" not in koulin):
                break
        return str(koulin)

    def send_cmd(self, ssh, cmd, limit=1024, rate=10, packageNums=100):
        recv_buffer = 65536
        recv_buffer_limit = limit * rate
        try:
            package = 1
            ssh.send(cmd + '\n')
            time.sleep(1)
            out = ssh.recv(recv_buffer).decode("utf-8",
                                               "ignore")  # recv_buffer
            while (not out.endswith('# ') and not out.endswith('# \x1b[0m')
                   ) and (len(out) < recv_buffer_limit) and (package <
                                                             packageNums):
                out = out + ssh.recv(recv_buffer).decode("utf-8", "ignore")
                package += 1
        except Exception as why:
            info = 'Failed to execute SSH command %s: %s .' % (cmd, repr(why))
            return info

        string = str(out)
        return string

    def send_cmd_toSalve(self,
                         ssh,
                         Salve,
                         limit=1024,
                         rate=10,
                         packageNums=100,
                         needDebug=False):
        recv_buffer = 65536
        recv_buffer_limit = limit * rate
        try:
            package = 1
            cmd = f"dbclient admin@{Salve} -y"
            sshout = self.send_cmd(ssh, f"netstat -an | grep :{self.port};")
            print(
                f"***查看当前SSH连接情况netstat -an | grep :{self.port};***\n{sshout}")
            for i in range(3):
                ssh.send(cmd + '\r\n')
                time.sleep(1)
                out = ssh.recv(recv_buffer).decode("utf-8",
                                                   "ignore")  # recv_buffer
                print(out)
                if "password" in str(out):
                    ssh.send(f"{self.password}\r\n")
                    time.sleep(1)
                    out = ssh.recv(recv_buffer).decode("utf-8", "ignore")
                    print(out)
                    if "psh" in str(out):
                        if not needDebug:
                            return True, (ssh, "切换成功")
                        koulin = self.psh_koulin(ssh)
                        print(koulin)
                        zhimakaimen = Zhimakaimen()
                        if len(koulin) > 1000:
                            if "enc_string:" in koulin:
                                final_koulin = koulin.split("\n")[-2][11:]
                            else:
                                final_koulin = koulin.split("\n")[-2]
                        else:
                            final_koulin = koulin.split("\n")[1]
                        reStr = zhimakaimen.GetZhima(final_koulin)
                        if reStr is not None:
                            try:
                                reStr = reStr.encode('ascii').decode(
                                    "utf-8", "ignore")
                                if reStr is not None:
                                    self.send_cmd(ssh, reStr)
                                    time.sleep(1)
                                    return True, (ssh, "从机进入debug成功")
                            except Exception as why:
                                return False, (ssh, str(why))
                    elif "ash" in str(out):
                        return True, (ssh, "切换成功")
                    else:
                        continue
                elif "y/n" in str(out):
                    ssh.send("y" + '\r\n')
                    time.sleep(1)
                    ssh.send(f"{self.password}\r\n")
                    time.sleep(1)
                    out = ssh.recv(recv_buffer).decode("utf-8", "ignore")
                    if "psh" in str(out):
                        if not needDebug:
                            return True, (ssh, "切换成功")
                        koulin = self.psh_koulin(ssh)
                        print(koulin)
                        zhimakaimen = Zhimakaimen()
                        if len(koulin) > 1000:
                            if "enc_string:" in koulin:
                                final_koulin = koulin.split("\n")[-2][11:]
                            else:
                                final_koulin = koulin.split("\n")[-2]
                        else:
                            final_koulin = koulin.split("\n")[1]
                        reStr = zhimakaimen.GetZhima(final_koulin)
                        if reStr is not None:
                            try:
                                reStr = reStr.encode('ascii').decode(
                                    "utf-8", "ignore")
                                if reStr is not None:
                                    self.send_cmd(ssh, reStr)
                                    time.sleep(1)
                                    return True, (ssh, "从机进入debug成功")
                            except Exception as why:
                                return False, (ssh, str(why))
                    elif "ash" in str(out):
                        return True, (ssh, "切换成功")
                    else:
                        continue
            else:
                return False, (ssh, "切换失败")
        except Exception as why:
            info = 'Failed to execute SSH dbclient admin@%s: %s .' % (
                Salve, repr(why))
            return False, (ssh, info)

    def send_cmd_4G(self, ssh, cmd, limit=1024, rate=10, packageNums=100):
        recv_buffer = 65536
        # recv_buffer_limit = limit * rate
        try:
            # package = 1
            ssh.send(cmd + '\r\n')
            time.sleep(2)
            out = ssh.recv(recv_buffer).decode("utf-8",
                                               "ignore")  # recv_buffer
        except Exception as why:
            info = 'Failed to execute SSH command %s: %s .' % (cmd, repr(why))
            return info

        string = str(out)
        return string

    def psh_change_to_ash(self, ssh):
        koulin = self.psh_koulin(ssh)
        print(koulin)
        zhimakaimen = Zhimakaimen()
        # if zhimakaimen.Login():
        if len(koulin) > 1000:
            if "enc_string:" in koulin:
                final_koulin = koulin.split("\n")[-2][11:]
            else:
                final_koulin = koulin.split("\n")[-2]
        else:
            final_koulin = koulin.split("\n")[1]
        reStr = zhimakaimen.GetZhima(final_koulin)
        if reStr is not None:
            try:
                reStr = reStr.encode('utf-8').decode("utf-8", "ignore")
                if reStr is not None:
                    self.send_cmd(ssh, reStr)
                    time.sleep(1)
                    return True, ssh
            except Exception as why:
                return False, repr(why)
        # else:
        #     print('error', "Login failed, please check <config.ini>.")
        #     return False, "Login failed, please check <config.ini>."
        else:
            return False, "get zhimaCode is failed, please try again"

    def zhimakaimeng_debug(self, port=22, timeout=60):
        errFlag = False
        client = None
        ssh = None
        try:
            client, recv_buffer, result = self.SSH_client(port)
            if not result:
                errFlag = True
                return False, (f"SSH连接失败:{recv_buffer}，请确认是否真的支持SSH或功能是否正常!", "")
            ssh = client.invoke_shell()
            ssh.settimeout(timeout)
            out = ssh.recv(recv_buffer).decode("utf-8", "ignore")
            print(out)
            while (not out.endswith('# ') and not out.endswith('# \x1b[0m')):
                out = out + ssh.recv(1024).decode("utf-8", "ignore")
            print(out)
            if "ash" in out:
                return True, (ssh, client)
            elif "psh" not in out:
                outStr = self.send_cmd(ssh, "ls")
                print(f"outStr:{outStr}")
                if "davinci" in outStr:
                    return True, (ssh, client)

            # PSH 模式进入debug
            koulin = self.psh_koulin(ssh)
            print(koulin)
            zhimakaimen = Zhimakaimen()
            # if zhimakaimen.Login():
            if len(koulin) > 1000:
                if "enc_string:" in koulin:
                    final_koulin = koulin.split("\n")[-2][11:]
                else:
                    final_koulin = koulin.split("\n")[-2]
            else:
                final_koulin = koulin.split("\n")[1]
            reStr = zhimakaimen.GetZhima(final_koulin)
            print("zhima:", reStr)
            if reStr is not None:
                try:
                    reStr = reStr.encode('ascii').decode("utf-8", "ignore")
                    if reStr is not None:
                        self.send_cmd(ssh, reStr)
                        time.sleep(1)
                        return True, (ssh, client)
                    # instring = raw_input("Pass anykey to exit!!!")
                except Exception as why:
                    errFlag = True
                    return False, (str(why), "")
            else:
                errFlag = True
                return False, ("get zhimaCode is failed, please try again", None)
        except Exception as why:
            errFlag = True
            return False, (str(why), "")
        finally:
            if errFlag:
                try:
                    if ssh and not isinstance(ssh, str):
                        ssh.close()
                        ssh = None
                except Exception as e:
                    print(f"结束SSH对象失败:{str(e)}")
                try:
                    if client and not isinstance(client, str):
                        client.close()
                        client = None
                except Exception as e:
                    print(f"结束Client对象失败:{str(e)}")

    def judge_device_is_psh(self, port=22, timeout=60):
        """
        判断设备SSH是否为PSH方式
        :param port: 端口
        :param timeout: 超时时间
        """
        errFlag = False
        client = None
        ssh = None
        try:
            client, recv_buffer, result = self.SSH_client(port)
            if not result:
                errFlag = True
                return False
            ssh = client.invoke_shell()
            ssh.settimeout(timeout)
            out = ssh.recv(recv_buffer).decode("utf-8", "ignore")
            print(out)
            while (not out.endswith('# ') and not out.endswith('# \x1b[0m')):
                out = out + ssh.recv(1024).decode("utf-8", "ignore")
            print(out)
            if "ash" in out:
                return False
            elif "psh" not in out:
                outStr = self.send_cmd(ssh, "ls")
                print(f"outStr:{outStr}")
                if "davinci" in outStr:
                    return False
            return True
        except Exception as why:
            errFlag = True
            print(traceback.format_exc())
            return False
        finally:
            if errFlag:
                try:
                    if ssh and not isinstance(ssh, str):
                        ssh.close()
                        ssh = None
                except Exception as e:
                    print(f"结束SSH对象失败:{str(e)}")
                try:
                    if client and not isinstance(client, str):
                        client.close()
                        client = None
                except Exception as e:
                    print(f"结束Client对象失败:{str(e)}")

if __name__ == "__main__":
    # key_str = 'DAAAAK+r6LNOKPP8NkFCFSKme8Vf6FVEvy9przxtMJ3tgDP363mmKN6/6WCF7kVCf0gaN7d9zTMdKMVAZ2l0TFZKvfC6VStrCsnAM7x4T7iCI1E+Uk0wmHheRmoi1A9NzAUgJphEtuJyLdb5W3jBlb3WHyHD9G+4lDzKEolprPuYyIi1EalljlUMCTY46hdFWCA3W+/1ktJhNOv+tBEaKbOXd0bbZjly4xluBmtNIQE9WL+bpPOuTTdYMKt6ZFpg8qGagJZpu6cK9zhqdg2eI5DUit7dgjsIm4BnaShr2TVqzZsg6fC4kpHiLRI92c4unOeae/izcAgXQiYUYTNeqpTzL3A='
    # zhimakaimen = Zhimakaimen("pubyfcs055", "DFp03yg7]")
    # s = zhimakaimen.GetZhima(key_str)
    # print(s)
    zhimakaimen = MySShConnect("10.41.140.65", "admin", "abcd1234")
    flag, (ssh, client) = zhimakaimen.zhimakaimeng_debug()
    cmd = "dsp_debug dtom_dspstatus"
    sshData = zhimakaimen.send_cmd(ssh, cmd, 1024, 10, 5)
    print(f"sshData = {sshData}")
    splitList = sshData.split("\r\n")
    resultList = []
    startFlag = False
    btList = []
    for line in splitList:
        tempLine = line.strip()
        if not startFlag and tempLine.startswith("app_chan"):
            startFlag = True
            btList = re.split(r'\s+', tempLine)
            continue
        if startFlag and tempLine.startswith("print finish"):
            startFlag = False
            break
        if not startFlag or tempLine == "":
            continue
        # print(tempLine)
        reResult = re.split(r'\s+', tempLine)
        print(reResult)
        if len(btList) == len(reResult):
            tempDict = dict(zip(btList, reResult))
            resultList.append(tempDict)
    print(resultList)
    ssh.close()
    client.close()
