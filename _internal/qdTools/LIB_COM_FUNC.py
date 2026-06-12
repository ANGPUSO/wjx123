# -*- coding: utf-8 -*-
"""
@Auth ： Fanghe.Lin
@File ：LIB_COM_FUNC.py
@IDE ：PyCharm
@Time ： 2024/5/30 13:53
@Institution: Hikvision, China
"""

from qdTools import LIB_ISAPI, LIB_HIKSDK
import requests
import datetime
from requests.auth import HTTPDigestAuth
from lxml import etree

import qdTools.utils.HikSdkStruct as HikSdkStruct
from requests.auth import AuthBase
from qdTools.utils.PY_RUN_DEF import *
from qdTools.utils.zhimakaimen_ssh import *
import threading
import re
from requests.compat import urlparse #, str
import hashlib
import time
import os
import traceback
import urllib3
import json

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# 中文设备智能包名
HEOP_APP_ZH = {
    "facesnap": ["人脸抓拍"],
    "faceContrast": ["人脸抓拍", "比对建模"],
    "mixedTargetDetection": ["全结构化"],
    "faceHumanModelingContrast": ["全结构化", "比对建模"],
    "roadDetection": ["道路监控"],
    "smart": ["smart"],
    "intelligentTraffic": ["智能交通"],
    "mixedTargetFaceHuman": ["全结构化"],
    "AIOpenPlatform": ["AI开放平台"],
    "personDensity": ["人员密度"],
    "SafeHelmet": ["安全帽检测"],
    'Dismission/Sleeping': ['岗位值守检测'],
    'KitchenHygieneDetection': ['明厨亮灶'],
    'GarbageDetection': ['垃圾检测'],
    'WorkingClothesDetection': ['工服检测'],
    'IndoorFirePassageDetection': ['室内消防通道占用'],
    'riverwayGaugeReading': ["水尺检测"],
    'smokeDetection': ["烟雾检测"],
    'personArming': ["人员布控"],
    'ShipAndFloatDetection': ["船只和漂浮物检测"],
    'multidimensionalPeopleCounting': ["多维客流"],
    'objectsThrownDetection': ["高空抛物检测"],
    'personDensityQueueLeavePosition': ["人数统计"],
    'heelPDC': ["倾斜客流"],
    'waterQualityDetection': ["河长应用"],
    'studentBehavior': ["智慧课堂学生"],
    'teacherBehavior': ["智慧课堂教师"],
    'mixedTargetAllCapture': ["全结构化"],
    'fallingObjectDetection': ["坠物检测"],
    'crowdedPreventDetection': ["拥挤检测"],
    'laneOccupationDetection': ["通道占用检测"],
    'heatmap': ["热度图"],
    'smokeDetectionAndFlameCombustion': ["烟火检测"],
    'PhysicalTraining': ["体育考"]
}

# 英文设备智能包名
HEOP_APP_EN = {
    "facesnap": ["Face Capture"],
    "faceContrast": ["Face Capture", "Comparison and Modeling"],
    "mixedTargetDetection": ["Capture Target With Feature"],
    "faceHumanModelingContrast":
        ["Capture Target With Feature", "Comparison and Modeling"],
    "roadDetection": ["Road Traffic"],
    "smart": ["Smart Event"],
    "intelligentTraffic": ["Intell Traffic Event"],
    "mixedTargetFaceHuman": ["Capture Target With Feature"],
    "AIOpenPlatform": ["AI Open Plat"],
    "personDensity": ["basePersonDensity"],
    "SafeHelmet": ["Hard Hat Detection"],
    'Dismission/Sleeping': ['Leave Position Detection'],
    'KitchenHygieneDetection': ['Kitchen Hygiene Detection'],
    'GarbageDetection': ['Garbage Detection'],
    'WorkingClothesDetection': ['Working Clothes Detection'],
    'IndoorFirePassageDetection': ['Indoor Fire Passage Detection'],
    'smokeDetection': ["SMOG DETECT"],
    'ShipAndFloatDetection': ["Ship and Float Detection"],
    'personArming': ["Person Arming"],
    'multidimensionalPeopleCounting': ["multidimensional pdc"],
    'objectsThrownDetection': ["Thrown Detect Event"],
    'personDensityQueueLeavePosition': ["personCounting"],
    'heelPDC': ["heelPassengerCounting"],
    'waterQualityDetection': ["NULL"],
    'studentBehavior': ["studentBehavior"],
    'teacherBehavior': ["teacherBehavior"],
    'riverwayGaugeReading': ["riverwayGaugeReading"],
    'crowdedPreventDetection': ["CROWDED PREVENT DETECTION"],
    'laneOccupationDetection': ["Lane Occupation Detection"],
    'heatmap': ["heatmap"],
    'PhysicalTraining': ["PhysicalTraining"]
}


def SHA256(str):
    sha256 = hashlib.sha256()
    sha256.update(str.encode('utf-8'))
    return sha256.hexdigest()

class AutoVivification(dict):
    """定义多级字典"""

    def __getitem__(self, item):
        try:
            return dict.__getitem__(self, item)
        except KeyError:
            value = self[item] = type(self)()
            return value

class MyHTTPDigestAuth(AuthBase):
    """Attaches HTTP Digest SHA256 Authentication to the given Request object."""
    def __init__(self, username, password):
        self.username = username
        self.password = password
        # Keep state in per-thread local storage
        self._thread_local = threading.local()

    def init_per_thread_state(self):
        # Ensure state is initialized just once per-thread
        if not hasattr(self._thread_local, 'init'):
            self._thread_local.init = True
            self._thread_local.last_nonce = ''
            self._thread_local.nonce_count = 0
            self._thread_local.chal = {}
            self._thread_local.pos = None
            self._thread_local.num_401_calls = None

    def build_digest_header(self, method, url):
        """
        :rtype: str
        """

        realm = self._thread_local.chal['realm']
        nonce = self._thread_local.chal['nonce']
        qop = self._thread_local.chal.get('qop')
        algorithm = self._thread_local.chal.get('algorithm')
        opaque = self._thread_local.chal.get('opaque')
        hash_utf8 = None

        if algorithm is None:
            _algorithm = 'MD5'
        else:
            _algorithm = algorithm.upper()
        # lambdas assume digest modules are imported at the top level
        if _algorithm == 'MD5' or _algorithm == 'MD5-SESS':

            def md5_utf8(x):
                if isinstance(x, str):
                    x = x.encode('utf-8')
                return hashlib.md5(x).hexdigest()

            hash_utf8 = md5_utf8
        elif _algorithm == 'SHA':

            def sha_utf8(x):
                if isinstance(x, str):
                    x = x.encode('utf-8')
                return hashlib.sha1(x).hexdigest()

            hash_utf8 = sha_utf8
        elif _algorithm == 'SHA-256':

            def sha256_utf8(x):
                if isinstance(x, str):
                    x = x.encode('utf-8')
                return hashlib.sha256(x).hexdigest()

            hash_utf8 = sha256_utf8

        KD = lambda s, d: hash_utf8("%s:%s" % (s, d))

        if hash_utf8 is None:
            return None

        # XXX not implemented yet
        entdig = None
        p_parsed = urlparse(url)
        #: path is request-uri defined in RFC 2616 which should not be empty
        path = p_parsed.path or "/"
        if p_parsed.query:
            path += '?' + p_parsed.query

        A1 = '%s:%s:%s' % (self.username, realm, self.password)
        A2 = '%s:%s' % (method, path)

        HA1 = hash_utf8(A1)
        HA2 = hash_utf8(A2)

        if nonce == self._thread_local.last_nonce:
            self._thread_local.nonce_count += 1
        else:
            self._thread_local.nonce_count = 1
        ncvalue = '%08x' % self._thread_local.nonce_count
        s = str(self._thread_local.nonce_count).encode('utf-8')
        s += nonce.encode('utf-8')
        s += time.ctime().encode('utf-8')
        s += os.urandom(8)

        cnonce = (hashlib.sha1(s).hexdigest()[:16])
        if _algorithm == 'MD5-SESS':
            HA1 = hash_utf8('%s:%s:%s' % (HA1, nonce, cnonce))

        if not qop:
            respdig = KD(HA1, "%s:%s" % (nonce, HA2))
        elif qop == 'auth' or 'auth' in qop.split(','):
            noncebit = "%s:%s:%s:%s:%s" % (nonce, ncvalue, cnonce, 'auth', HA2)
            respdig = KD(HA1, noncebit)
        else:
            # XXX handle auth-int.
            return None

        self._thread_local.last_nonce = nonce

        # XXX should the partial digests be encoded too?
        base = 'username="%s", realm="%s", nonce="%s", uri="%s", ' \
               'response="%s"' % (self.username, realm, nonce, path, respdig)
        if opaque:
            base += ', opaque="%s"' % opaque
        if algorithm:
            base += ', algorithm="%s"' % algorithm
        if entdig:
            base += ', digest="%s"' % entdig
        if qop:
            base += ', qop="auth", nc=%s, cnonce="%s"' % (ncvalue, cnonce)

        return 'Digest %s' % (base)

    def handle_redirect(self, r, **kwargs):
        """Reset num_401_calls counter on redirects."""
        if r.is_redirect:
            self._thread_local.num_401_calls = 1

    def handle_401(self, r, **kwargs):
        """
        Takes the given response and tries digest-auth, if needed.

        :rtype: requests.Response
        """

        if self._thread_local.pos is not None:
            # Rewind the file position indicator of the body to where
            # it was to resend the request.
            r.request.body.seek(self._thread_local.pos)
        s_auth = r.headers.get('www-authenticate', '')

        if 'digest' in s_auth.lower() and self._thread_local.num_401_calls < 2:

            self._thread_local.num_401_calls += 1
            pat = re.compile(r'digest ', flags=re.IGNORECASE)
            self._thread_local.chal = requests.utils.parse_dict_header(
                pat.sub('', s_auth, count=1))

            # Consume content and release the original connection
            # to allow our new request to reuse the same one.
            r.content
            r.close()
            prep = r.request.copy()
            requests.cookies.extract_cookies_to_jar(prep._cookies, r.request,
                                                    r.raw)
            prep.prepare_cookies(prep._cookies)

            prep.headers['Authorization'] = self.build_digest_header(
                prep.method, prep.url)
            _r = r.connection.send(prep, **kwargs)
            _r.history.append(r)
            _r.request = prep

            return _r

        self._thread_local.num_401_calls = 1
        return r

    def __call__(self, r):
        # Initialize per-thread state, if needed
        self.init_per_thread_state()
        # If we have a saved nonce, skip the 401
        if self._thread_local.last_nonce:
            r.headers['Authorization'] = self.build_digest_header(
                r.method, r.url)
        try:
            self._thread_local.pos = r.body.tell()
        except AttributeError:
            # In the case of HTTPDigestAuth being reused and the body of
            # the previous request was a file-like object, pos has the
            # file position of the previous body. Ensure it's set to
            # None.
            self._thread_local.pos = None
        r.register_hook('response', self.handle_401)
        r.register_hook('response', self.handle_redirect)
        self._thread_local.num_401_calls = 1

        return r

    def __eq__(self, other):
        return all([
            self.username == getattr(other, 'username', None),
            self.password == getattr(other, 'password', None)
        ])

    def __ne__(self, other):
        return not self == other



class LIB_COM_FUNC:
    LIB_SSH = None
    def __init__(self, ip: str, username: str, password: str, isapi_port: int=80, sdk_port: int=8000, ssh_port: int=22):
        print(
            f'ip={ip}, username={username}, password={password}, isapi_port={isapi_port}, sdk_port={sdk_port}')
        self.ip = ip
        self.username = username
        self.password = password
        self.isapi_port = isapi_port
        self.sdk_port = sdk_port
        self.ssh_port = ssh_port
        self.IsLogin = False  # 是否登录成功
        self.login_msg = ''  # 登录失败时的错误信息
        self.status_code = 0
        self.isapi = self.ISAPI(port=isapi_port)
        self.sdk = None
        self.ssh = None
        self.zhimakaimen = None

        self.dev_model = ''
        self.dev_type = ''
        self.dev_model = ''
        self.dev_platform = ''
        self.dict = AutoVivification()

        if not self.isapi or not self.isapi.IsLogin:
            self.isapi = None
        else:
            self.IsLogin = True

        if self.IsLogin:
            self.get_deviceInfo()
            self.get_dev_info()

    def SDK(self, port: int = 8000, ssh_enable_try: bool = True) -> object:
        self.sdk = LIB_HIKSDK.LIB_HIKSDK(ip=self.ip, username=self.username,
                                         password=self.password, port=port,
                                         ssh_enable_try=ssh_enable_try)
        if not self.sdk.isInitOK:
            self.sdk = None
        return self.sdk

    def ISAPI(self, port: int = 80) -> object:
        self.isapi = LIB_ISAPI.LIB_ISAPI(ip=self.ip, username=self.username,
                                         password=self.password, port=port)
        if not self.isapi.IsLogin:
            self.isapi = None
        else:
            self.IsLogin = True
        return self.isapi


    def _SSH(self,) -> object:
        '''
        加载SSH类
        :return:
        '''
        if LIB_COM_FUNC.LIB_SSH is not None:
            return LIB_COM_FUNC.LIB_SSH
        print(f"import_module LIB_SSH")
        LIB_COM_FUNC.LIB_SSH = importlib.import_module("qdTools.utils.zhimakaimen_ssh")
        return LIB_COM_FUNC.LIB_SSH

    # API
    def SSH(self, type=1, sdk_open=True) -> None:
        '''
        SSH初始化
        :param
            type：连接类型：默认值为1
            sdk_open：SDK是否使能
        :return: ssh object
        '''
        try:
            if self.isapi and ">false<" in self.isapi.get("/ISAPI/System/Network/ssh"):
                self.isapi.put("/ISAPI/System/Network/ssh", "<SSH><enabled>true</enabled><port>22</port></SSH>")
                time.sleep(2)
        except Exception as e:
            print(e)
        if sdk_open:
            if self.sdk is None:  # 用来启用ssh使能，因为sdk初始化中包含了ssh使能
                print('通过sdk初始化来启用ssh使能')
                self.sdk = self.SDK()
                if self.sdk:
                    try:
                        self.sdk.logout()
                        self.sdk = None
                    except Exception as e:
                        print('Exception as %s' % str(e))
                        pass

        print("SSH连接type=1……")
        if self.ssh is not None:
            return self.ssh
        LIB_COM_FUNC.LIB_SSH = self._SSH()
        zhimakaimen = MySShConnect(self.ip, self.username, self.password)
        ##芝麻开门
        flag, (ssh, client) = zhimakaimen.zhimakaimeng_debug()
        if not flag:
            errMsg = "创建SSH对象建立与设备的ssh连接失败!"
            print(errMsg)
            self.ssh = None
            return self.ssh

        self.ssh = ssh
        if not self.ssh:
            self.ssh = None
        print(f'self.ssh={self.ssh}')
        return self.ssh


    def get_deviceInfo(self, keyword: str='deviceDescription') -> [bool, str]:
        '''

        :param:
            keyword: 需要获取设备信息的字段，默认获取设备类型，IPC/IPD
                deviceDescription： 设备类型IPC/IPD/IPZ
        :return:
            是否执行成功, 设备信息
        '''
        try:
            url = '/ISAPI/System/deviceInfo'
            devInfo = self.isapi.get(url)
            if "notSupport" in devInfo or "invalidOperation" in devInfo or "404 -- Not Found" in devInfo:
                return False, ""

            if "</DeviceInfo>" not in devInfo:
                return False, f"通过/ISAPI/System/deviceInfo接口获取设备信息协议执行失败:{self.isapi.get_xml_subStatusCode(devInfo)}!"

            res = re.findall(f"<{keyword}>(.*?)</{keyword}>", devInfo, re.S)[0]
            if res == 'IPCamera':
                self.dict["dev_type"] = "IPC"
                return True, 'IPC'
            elif res == 'IPDome':
                self.dict["dev_type"] = "IPD"
                return True, 'IPD'
            elif res == 'IPZoom':
                self.dict["dev_type"] = "IPZ"
                return True, 'IPZ'
            else:
                return False, f"获取到未知设备类型:{res}"
        except Exception as e:
            print(traceback.print_exc())
            return False, f"获取设备信息操作失败:{str(e)}!"

    def get_dev_type(self):
        if not self.dict.get("dev_type"):
            print('获取dev_type')
            self.get_deviceInfo()
            if 'dev_type' not in self.dict:
                msg = u'无法获取设备类型'
                print('PY_RUN_NT: %s' % msg)
                return None
        else:
            print('之前获取过，直接返回dev_type')
        print(f'dev_type={self.dict.get("dev_type")}')
        return self.dict.get("dev_type")

    # API
    def get_dev_info(self) -> dict:
        '''
        获取设备型号、平台、类型等信息
        :param
        :return
            dict 包含设备信息的字典
        '''
        # dev_info = {}
        page = ''
        for i in range(3):
            page = self.isapi.get('/ISAPI/System/deviceInfo')
            if 'serialNumber' in page:
                break
            else:
                time.sleep(1)

        root = etree.XML(str(page).encode('utf-8'))

        serialNumber = root.xpath("//*[local-name()='serialNumber']")[0].text if root.xpath(
            "//*[local-name()='serialNumber']") else ""

        self.dict.update({"serialNumber": serialNumber})
        if '</model>' in str(page):
            self.dev_model = root.xpath("//*[local-name()='model']")[0].text
            if not self.dev_model:
                self.dev_model = ''
            self.dict['dev_model'] = self.dev_model

        if '</deviceName>' in str(page):
            self.dev_model = root.xpath("//*[local-name()='deviceName']")[0].text
            # dev_info['deviceName']=self.dev_model
            self.dict['deviceName'] = self.dev_model
        if '</deviceDescription>' in str(page):
            deviceDescription = root.xpath("//*[local-name()='deviceDescription']")[0].text
            if 'IPD' in deviceDescription:
                self.dev_type = 'IPD'

            elif 'IPC' in deviceDescription:
                self.dev_type = 'IPC'
            elif 'IPZ' in deviceDescription:
                self.dev_type = 'IPZ'
            else:
                # dev_info['dev_type'] = deviceDescription
                self.dev_type = deviceDescription
            self.dict['dev_type'] = self.dev_type
            self.dict['deviceDescription'] = deviceDescription
        elif '</deviceType>' in str(page):
            self.dev_type = root.xpath("//*[local-name()='deviceType']")[0].text
            # dev_info['dev_type']=self.dev_type
            self.dict['dev_type'] = self.dev_type
            self.dict['deviceType'] = self.dev_type

        if '</firmwareVersionInfo>' in str(page):
            firmwareVersionInfo = root.xpath("//*[local-name()='firmwareVersionInfo']")[0].text
            print(firmwareVersionInfo)
            print(firmwareVersionInfo.upper().split('-'))
            self.dev_platform = firmwareVersionInfo.upper().split('-')[2]
            self.dict['dev_platform'] = self.dev_platform
            self.dict.update({"firmwareVersionInfo": firmwareVersionInfo})
        else:
            self.dict['dev_platform'] = ''
        if '</firmwareVersion>' in str(page):
            firmwareVersion = root.xpath("//*[local-name()='firmwareVersion']")[0].text
            self.dict['firmwareVersion'] = firmwareVersion
        else:
            self.dict['firmwareVersion'] = ''
        if '</firmwareReleasedDate>' in str(page):
            firmwareReleasedDate = root.xpath("//*[local-name()='firmwareReleasedDate']")[0].text
            self.dict['firmwareReleasedDate'] = firmwareReleasedDate
        else:
            self.dict['firmwareReleasedDate'] = ''
        if self.dict['firmwareReleasedDate'] != '' and self.dict['firmwareVersion'] != '':
            self.dict['dev_softwareVersion'] = f"{self.dict['firmwareVersion']} {self.dict['firmwareReleasedDate']}"
            # dev_info['softwareVersion'] = self.dict['softwareVersion']
        print(self.dict)
        return self.dict

    def _convert_content_str_to_dict(self, content_str: str) -> dict:
        '''
        字符串类型的content转成dict
        :param
            content_str: 待校验的字符串格式json数据
        :return
            成功返回字典, 失败报错
        '''
        print('-----convert_content_str_to_dict------')
        content_str = content_str.replace('\\t', '').replace('\\n', '').replace('\\"', '"')
        # print content_str
        content_str = content_str.replace(':true', ':"true"').replace(':false', ':"false"')
        print(content_str)
        content_dict = json.loads(content_str)
        # print('content=',content_dict)
        return content_dict

    def _get_json_node_value(self, content_str, node_path) -> str:
        '''
        获取json数据中指定节点的值
        :param
            content_str: 字符串格式json数据
            node_path: 待校验的节点的路径，如 'faceCapture/0/faces/faceRect/x'
        :return
            成功返回节点值，失败报错
        '''
        print('------get_json_node_value-----')
        if content_str=='':
            raise Exception('传入的json数据为空')
        print('type(content_str)=',type(content_str))
        if type(content_str)==type('') or type(content_str)==type(''):
            check_dict = self._convert_content_str_to_dict(content_str)
        else:
            check_dict = content_str
        actual_value = ''
        node_list = node_path.strip('/').split('/')
        check_data = check_dict
        # print check_dict['faceCapture']
        pre_node = ''
        i = 0
        for node in node_list:

            print('==============================',i)
            print('check_data=',check_data)
            print('==============================')
            print('node=',node)
            if not node:
                continue
            # pre_node = node
            if isinstance(check_data, dict):
                print('dict')
                if node not in check_data:
                    if i == 0:
                        raise Exception('json数据第一层不包含名为%s的key' % (node))
                    else:
                        raise Exception('路径%s中节点%s不包含名为%s的key' % (node_path,pre_node,node))
                if not isinstance(check_data[node], dict) and not isinstance(check_data[node], list):
                    actual_value = check_data[node]
                    print(('actual_value=',actual_value))
                    break
                else:
                    print(('check_data[node]=',check_data[node]))
                    check_data = check_data[node]


            elif isinstance(check_data, list):
                print('list',node.isdigit())
                print('node=',node,type(node))

                if not node.isdigit():
                    raise Exception('路径格式有误，节点%s的值为列表，其子节点应该为列表索引号，而非%s' % (pre_node,node))

                if int(node) >(len(check_data)-1):

                    raise Exception('路径%s中列表节点%s的索引值%s超出列表长度%s' % (node_path,pre_node,node,len(check_data)))

                if not isinstance(check_data[int(node)], dict) and not isinstance(check_data[int(node)], list):
                    return_value = check_data[int(node)]
                    break
                else:
                    print(('check_data=check_data[int(node)]=',check_data[int(node)]))
                    check_data = check_data[int(node)]
            pre_node = node
            i +=1

        print(('actual_value=',actual_value))
        return actual_value

    # API
    def enable_ssh_by_sdk(self, try_num: int=10) -> bool:
        '''
        通过sdk使能ssh
        :param
            try_num 重试次数
        :return:
            是否使能成功
        '''
        if not self.sdk:
            if not self.SDK():
                return False
        for ii in range(try_num):
            try:
                self.sdk.netsdk_ssh_enable()
                print('ssh启用成功')
                return True
            except Exception as e:
                print('ssh_enable fail:', str(e))
                if ii == try_num - 1:
                    msg = '启用ssh失败，无法登陆ssh'
                    print(msg)
                    return False
                else:
                    print('try again...')
                    time.sleep(10)
        return False

    # API
    def judge_device_isSupportSSH(self) -> [bool, str]:
        """
        判断设备是否支持SSH连接
        :param
        :return
            bool 是否执行成功
            str 执行信息
        """
        try:
            # 判断SSH能力
            sshCapUrl = f'http://{self.ip}/ISAPI/System/Network/ssh/capabilities'
            req = requests.get(sshCapUrl,
                               auth=HTTPDigestAuth(self.username,
                                                   self.password),
                               timeout=25)
            content = req.text
            req.close()

            print(content)
            if "notSupport" in content or "invalidOperation" in content:
                print("该设备不支持SSH能力!")
                return True, False
            elif '<?xml version="1.0" encoding="UTF-8"?>' not in content:
                print(
                    "通过/ISAPI/System/Network/ssh/capabilities协议获取设备SSH能力是否支持执行失败!"
                )
                return False, "通过/ISAPI/System/Network/ssh/capabilities协议获取设备SSH能力是否支持执行失败!"
            elif '</SSH>' not in content:
                print("该设备不支持SSH能力!")
                return True, False
            else:
                return True, True
        except Exception as e:
            traceback.print_exc()
            return False, f"判断设备是否支持SSH连接操作出现异常:{str(e)}!"
    # API
    def device_is_overseas_judge(self) -> [bool, bool]:
        '''
        设备是否为海外设备判断
        :param
        :return
            1.接口执行成功，是否是海外设备
            2.接口执行失败，详细报错信息
        '''
        try:
            languageUrl = '/SDK/language'
            ret = self.isapi.isapi_get(languageUrl, path=[".//type"], type=["value"])
            if not ret['success']:
                return False, f"判断设备是否为海外设备协议执行失败:{ret['msg']}!"

            language = ret['data'][0][0]

            if language not in ['english', 'English']:
                return True, False

            return True, True
        except Exception as e:
            print(traceback.print_exc())
            return False, f"判断设备是否为海外设备出现异常:{str(e)}!"

    def channel_VCAResourse_OpenHEOP_cap_judge(self, channel: int=1, vcaType: str='facesnap') -> [bool, object]:
        """
            开放HEOP智能资源能力判断接口

            :params:
                channel:通道号,从1开始
                vcaType:智能资源名称
            :return:
                1.接口执行成功，[是否是开放HEOP架构，是否支持该智能，智能对应的id号，通道当前智能字典]
                    示例：return True, [True, True, 1]
                2.接口执行失败，详细报错信息
                    示例：return False, “详细失败报错信息”
        """
        try:
            isCurrentVca = False

            # 开放HEOP能力判断
            openHeopCapUrl = "/ISAPI/Custom/OpenPlatform/capabilities"
            openHeopCap = self.isapi.get(openHeopCapUrl)
            print(openHeopCap)

            if "notSupport" in openHeopCap or "invalidOperation" in openHeopCap:
                return True, [False, False, 0, isCurrentVca]

            if "404 -- Not Found" in openHeopCap or "RequestUrlNotFound" in openHeopCap:
                return True, [False, False, 0, isCurrentVca]

            if "</OpenPlatformCap>" not in openHeopCap:
                return False, f"通道/ISAPI/Custom/OpenPlatform/capabilities接口判断设备是否为开放HEOP平台设备协议执行失败:{self.isapi.get_xml_subStatusCode(openHeopCap)}!"

            if "</isSupportOpenPlatform>" not in openHeopCap:
                return True, [False, False, 0, isCurrentVca]

            isSupportOpenPlatform = re.findall(
                "<isSupportOpenPlatform>(.*?)</isSupportOpenPlatform>",
                openHeopCap, re.S)[0]

            if isSupportOpenPlatform == "false":
                return True, [False, False, 0, isCurrentVca]

            # 人脸比对和混合目标比对暂不测试
            if vcaType == "faceContrast" or vcaType == "faceHumanModelingContrast":
                return True, [True, False, 0, isCurrentVca]

            # 判断是否是多通道的开放HEOP架构，目前暂不测试多通道的设备
            if "</AppChannels>" in openHeopCap:
                channelNum = re.findall('<channel min="(.*?)" max="(.*?)">',
                                        openHeopCap, re.S)
                if channelNum:
                    minNum = channelNum[0][0]
                    maxNum = channelNum[0][1]
                    if minNum != "1" or maxNum != "1":
                        return True, [True, False, 0, isCurrentVca]
                else:
                    maxChannelNum = re.findall(
                        '<maxChannelNum>(.*?)</maxChannelNum>', openHeopCap,
                        re.S)
                    print(f"maxChannelNum={maxChannelNum}")
                    if maxChannelNum and maxChannelNum[0] != "1":
                        print("该设备是多通道的开放HEOP架构，支持AIOP切换通道的，目前暂不支持这类设备测试!")
                        return True, [True, False, 0, isCurrentVca]

            # 判断设备是否为海外设备
            isOverseasFlag, isOverseasMsg = self.device_is_overseas_judge()
            if not isOverseasFlag:
                return False, isOverseasMsg

            # 普通监控在开放HEIOP架构中不存在
            if vcaType == "close":
                return True, [True, False, 0, isCurrentVca]

            nameList = HEOP_APP_EN[
                vcaType] if isOverseasMsg else HEOP_APP_ZH[vcaType]

            # 获取设备当前已加载所有智能资源
            openHeopUrl = "/ISAPI/Custom/OpenPlatform/App"
            openHeopData = self.isapi.get(openHeopUrl)
            print(openHeopData)
            if "</AppList>" not in openHeopData:
                return False, f"通过/ISAPI/Custom/OpenPlatform/App接口获取设备所有智能列表协议执行失败:{self.isapi.get_xml_subStatusCode(openHeopData)}!"

            if "</App>" not in openHeopData:
                return True, [True, False, 0, isCurrentVca]

            idList = re.findall("<id>(.*?)</id>", openHeopData, re.S)
            packageNameList = re.findall("<packageName>(.*?)</packageName>",
                                         openHeopData, re.S)
            runStatusList = re.findall("<runStatus>(.*?)</runStatus>",
                                       openHeopData, re.S)

            print(f"packageNameList={packageNameList}")
            print(f"runStatusList={runStatusList}")

            if len(idList) == 0 or len(packageNameList) == 0:
                return False, "通过/ISAPI/Custom/OpenPlatform/App接口获取设备所有智能列表失败!"

            for i in nameList:
                if i not in packageNameList:
                    if i == "Road Traffic" and "road_traffic" in packageNameList:
                        print("该设备支持道路监控,但是道路监控的APP名为road_traffic")
                        nameList.remove("Road Traffic")
                        nameList.append("road_traffic")
                    else:
                        return True, [True, False, 0, isCurrentVca]

            packageName = nameList[0]
            packageName_id = {}
            for i in range(len(idList)):
                packageName_id[packageNameList[i]] = idList[i]

            print(packageName_id)

            appId = packageName_id[packageName]

            for index, runStatus in enumerate(runStatusList):
                if runStatus == "true" and packageNameList[
                    index] == packageName:
                    isCurrentVca = True

            return True, [True, True, appId, isCurrentVca]

        except Exception as e:
            print(traceback.print_exc())
            return False, f"设备通道{channel}判断智能资源能力出现异常:{str(e)}!"

    def judge_channel_current_VCAResourse_is_vcaName(self,
                                                     channel=1,
                                                     vcaType="Normal",
                                                     vcaName="facesnap") -> [bool, str]:
        """
        判断设备指定通道当前智能是否为预期智能
        :params:
            channel:通道号,从1开始
            vcaType:智能资源类型
            vcaName:智能资源名称
        :return:
            1.接口执行成功，设备指定通道当前智能是否为预期智能
            2.接口执行失败，详细报错信息
        """
        try:
            isCurrentVca = False
            if vcaType == "Relative":
                vcaResourceUrl = '/ISAPI/System/RelatedVCAResource?format=json'
                vcaResource = self.isapi.get(vcaResourceUrl)
                print(vcaResource)
                if "RelatedVCAResource" not in vcaResource:
                    return False, f"设备通道{channel}获取关联智能资源能力失败:{self._get_json_node_value(vcaResource, 'subStatusCode')}!"

                channelsResource = json.loads(
                    vcaResource)['RelatedVCAResource']['ChannelsResource']
                print(channelsResource)

                for item in channelsResource:
                    if int(item['channelID']
                           ) == channel and item['resourceType'] == vcaName:
                        isCurrentVca = True
            elif vcaType == "OpenHeop":
                pass
            else:
                # 获取当前设备该通道智能资源
                vcaResourceUrl = f'/ISAPI/System/Video/inputs/channels/{channel}/VCAResource'
                ret = self.isapi.get(vcaResourceUrl)
                print(ret)
                if "</VCAResource>" not in ret:
                    return False, f'设备通道{channel}获取当前智能资源协议执行失败:{self.isapi.get_xml_subStatusCode(ret)}!'

                currentType = re.findall("<type>(.*?)</type>", ret, re.S)[0]
                print("currentType=", currentType)
                if currentType == vcaName:
                    isCurrentVca = True

            print(f"isCurrentVca={isCurrentVca}")
            return True, isCurrentVca
        except Exception as e:
            print(traceback.print_exc())
            return False, f"获取设备通道{channel}当前智能模式操作出现异常:{str(e)}!"

    def channel_VCAResourse_cap_judge(self, channel: int=1, vcaType: str='facesnap'):
        '''
        判断智能资源能力
        :params:
            channel:通道号,从1开始
            vcaType:智能资源名称
        :return:
            1.接口执行成功，[是否有智能资源概念，是否支持该智能，是否是关联智能关系, 是否是开放HEOP架构, 智能对应id, 是否当前已启用智能]
                示例：return True, [True, True, isRelative, True, 1]
            2.接口执行失败，详细报错信息
                示例：return False, “详细失败报错信息”
        '''
        try:
            isCurrentFlag = False

            # 是否为关联智能资源标志
            isRelative = False

            # 是否为开放HEOP标准
            openHeopFlag, openHeopMsg = self.channel_VCAResourse_OpenHEOP_cap_judge(
                channel, vcaType)
            if not openHeopFlag:
                return False, openHeopMsg

            if openHeopMsg[0]:
                if not openHeopMsg[1]:
                    return True, [
                        True, False, isRelative, True, 0, openHeopMsg[3]
                    ]
                else:
                    return True, [
                        True, True, isRelative, True, openHeopMsg[2],
                        openHeopMsg[3]
                    ]

            # 关联智能资源能力
            relatedVCAResourceCapUrl = "/ISAPI/System/RelatedVCAResource/capabilities?format=json"
            relatedVCAResourceCap = self.isapi.get(relatedVCAResourceCapUrl)
            print(relatedVCAResourceCap)

            # 非关联智能资源能力
            vcaResourceCapUrl = f"/ISAPI/System/Video/inputs/channels/{channel}/VCAResource/capabilities"
            vcaResourceCap = self.isapi.get(vcaResourceCapUrl)
            print(vcaResourceCap)

            # 所有支持的智能资源能力列表
            resultCapList = []

            # # 设备为开放HEOP设备
            # if "<isSupportOpenPlatform>true</isSupportOpenPlatform>" in openHeopCap:
            #     return False, "当前设备为开放HEOP设备，目前工具暂不支持开放HEOP设备的APP有效性测试，请手动测试!"
            # 不存在智能应用概念
            if ("notSupport" in relatedVCAResourceCap
                or "invalidOperation" in relatedVCAResourceCap
                or "Not Found" in relatedVCAResourceCap
                or "RequestUrlNotFound" in relatedVCAResourceCap) and (
                    "notSupport" in vcaResourceCap or "invalidOperation"
                    in vcaResourceCap or "Not Found" in vcaResourceCap
                    or "RequestUrlNotFound" in vcaResourceCap):
                if vcaType == "smart":
                    smartUrl = "/ISAPI/Smart/capabilities"
                    ret = self.isapi.get(smartUrl)
                    if "notSupport" in ret or "invalidOperation" in ret:
                        return True, [False, False, isRelative]
                    if "</SmartCap>" not in ret:
                        return False, f"设备通道{channel}获取Smart智能资源能力失败:{self.isapi.get_xml_subStatusCode(ret)}!"
                    return True, [False, True, isRelative, False, True]
                else:
                    return True, [False, False, isRelative, False, False]
            # 关联智能模式
            elif ("notSupport" not in relatedVCAResourceCap
                  and "invalidOperation" not in relatedVCAResourceCap
                  and "Not Found" not in relatedVCAResourceCap
                  and "RequestUrlNotFound" not in relatedVCAResourceCap
            ) and "RelatedVCAResourceCap" in relatedVCAResourceCap:
                isRelative = True
                relationResuleList = []
                capList = json.loads(relatedVCAResourceCap
                                     )["RelatedVCAResourceCap"]["ResourceList"]
                for item in capList:
                    tempDict = {}
                    for key, value in item.items():
                        if key == "MainChannelResource":
                            MainChannelId = value['channelID']
                            MainChannelType = value['resourceType']
                            tempDict[str(MainChannelId)] = MainChannelType
                        elif key == "RelatedChannelsResource":
                            for sonChannel in value:
                                sonChannelId = sonChannel['channelID']
                                sonChannelType = sonChannel['resourceType']
                                tempDict[str(sonChannelId)] = sonChannelType
                    relationResuleList.append(tempDict)
                print(relationResuleList)
                for item in relationResuleList:
                    temp = item[str(channel)]
                    if isinstance(temp, list):
                        resultCapList += temp
                    elif temp not in capList:
                        resultCapList.append(temp)
                resultCapList = list(set(resultCapList))

                getCurrentFlag, getCurrentResult = self.judge_channel_current_VCAResourse_is_vcaName(
                    channel=channel, vcaType="Relative", vcaName=vcaType)
                if not getCurrentFlag:
                    print(getCurrentResult)
                else:
                    isCurrentFlag = getCurrentResult
            # 非关联智能模式
            elif ("notSupport" not in vcaResourceCap and "invalidOperation"
                  not in vcaResourceCap and "Not Found" not in vcaResourceCap
                  and "RequestUrlNotFound" not in vcaResourceCap
            ) and "</VCAResource>" in vcaResourceCap:
                resultCapList = re.findall('<type opt="(.*?)">',
                                           vcaResourceCap, re.S)[0].split(',')
                getCurrentFlag, getCurrentResult = self.judge_channel_current_VCAResourse_is_vcaName(
                    channel=channel, vcaType="Normal", vcaName=vcaType)
                if not getCurrentFlag:
                    print(getCurrentResult)
                else:
                    isCurrentFlag = getCurrentResult
            else:
                return False, f"设备通道{channel}获取智能资源能力失败!"

            print(f"resultCapList = {resultCapList}")
            print(f"isCurrentFlag = {isCurrentFlag}")

            if len(resultCapList) != 0 and vcaType in resultCapList:
                return True, [True, True, isRelative, False, isCurrentFlag]
            else:
                return True, [True, False, isRelative, False, isCurrentFlag]
        except Exception as e:
            print(traceback.print_exc())
            return False, f"设备通道{channel}判断智能资源能力出现异常:{str(e)}!"

    def channel_Intelligent_VCAResource_change_isRebootRequired(self, channel: int=1, vcaType: str='facesnap') -> [bool, object]:
        '''
        判断切换智能是不是需要重启操作接口
        :params:
            channel:通道号,从1开始
            vcaType:智能资源名称
        :return:
            return 接口执行成功，是否需要重启
            return 接口执行失败，详细报错信息

            成功:
                return True, True
                return True, False
            失败:
                return False, “出现异常”
        '''
        try:
            rebootRequiredUrl = f"/ISAPI/System/Video/inputs/channels/{channel}/VCAResource/test"

            DATA = f'''
                <?xml version="1.0" encoding="UTF-8"?>
                <VCAResource version="2.0" xmlns="http://www.hikvision.com/ver20/XMLSchema">
                    <type>{vcaType}</type>
                </VCAResource>
                '''
            ret = self.isapi.post(rebootRequiredUrl, DATA)
            if "</VCAResourceResult>" not in ret:
                return False, f'设备通道{channel}判断切换智能{vcaType}是否需要重启协议执行失败:{self.isapi.get_xml_subStatusCode(ret)}!'

            getReboot = re.findall('<reboot>(.*?)</reboot>', ret, re.S)[0]

            if getReboot == "false":
                return True, False

            return True, True
        except Exception as e:
            print(traceback.print_exc())
            return False, f"设备通道{channel}判断切换智能{vcaType}是否需要重启出现异常:{str(e)}!"

    def OpenPlatform_App_runStatus_judge(self, vcaType='facesnap') -> [bool, str]:
        """
        智能是否已经起来判断
        :param
            vcaType: 执行名称
        :return
            是否执行成功，执行信息
        """
        App_corresponding = {
            'basicBehavior':
                ['基本行为', 'basicBehavior', "行为分析", 'Behavior Analysis '],
            'fullBehavior':
                ['所有行为', 'fullBehavior', '行为分析', 'Behavior Analysis '],
            'facesnapBehavior': [
                '人脸抓拍行为', 'facesnapBehavior', '行为分析 + 人脸抓拍', "行为分析", "人脸抓拍",
                'Behavior Analysis  + Face Capture ',
                'Behavior Analysis  + Face Recognition', 'Behavior Analysis',
                'Face Capture', 'Face Recognition'
            ],
            'facesnap':
                ['人脸抓拍', 'facesnap', 'Face Capture', 'Face Recognition'],
            'TFS': ['交通取证检测', 'TFS', '违章事件', 'Traffic Violations '],
            'ITS': ['ITS', '智能交通', 'ITS(Intelligent Transportation System)'],
            'smartVehicleDetection': [
                '简易智能&&车辆检测', 'smartVehicleDetection', 'Smart事件 + 车辆检测',
                '车辆检测', 'SMART Event + Vehicle Detection', 'Vehicle Detection'
            ],
            'smartHVTDetection': [
                '简易智能&&混行检测', 'smartHVTDetection', 'Smart事件 + 混行检测',
                'SMART Event + Mixed-traffic Detection',
                'Mixed-traffic Detection', 'SMART Event'
            ],
            'smart': ['简易智能', 'smart', 'Smart Event', 'Smart事件'],
            'judicial': ['司法', 'judicial', '司法事件', 'Judicial Events'],
            'smart264AndRoadDetection': [
                'Smart264事件+道路监控', 'smart264AndRoadDetection',
                'Smart事件 + 道路监控', '道路监控', 'SMART Event + Road Traffic',
                'Road Traffic'
            ],
            'smart264AndFaceDetection': [
                'Smart264事件+人脸侦测', 'smart264AndFaceDetection',
                'Smart事件 + 人脸侦测', '人脸侦测', 'SMART Event + Face Detection',
                'Face Detection'
            ],
            'smart264AndHeatMap': [
                'Smart264事件+热度图', 'smart264AndHeatMap', 'Smart事件 + 热度图', '热度图',
                'SMART Event + Heat Map', 'Heat Map'
            ],
            'smartIntelligentMonitor': [
                '简易智能&&车辆违法停车检测', 'smartIntelligentMonitor', 'Smart事件 + 智慧监控',
                '智慧监控', 'SMART Event + Intelligent Monitoring',
                'Intelligent Monitoring'
            ],
            'smartVehicleIllegalParkingDetection': [
                'Smart事件 + 车辆检测 + 违停检测', 'smartVehicleIllegalParkingDetection',
                '违停检测', '车辆检测',
                'SMART Event + Vehicle Detection + Illegal Parking Detection',
                'Vehicle Detection', 'Illegal Parking Detection'
            ],
            'smartTrafficDataCollection': [
                'Smart事件+智慧监控', 'smartTrafficDataCollection',
                'Smart事件 + 交通数据采集', '交通数据采集',
                'SMART Event + Traffic Data Statistics',
                'Traffic Data Statistics'
            ],
            'roadDetection': ['道路检测', 'roadDetection', '道路监控', 'Road Traffic'],
            'humanRecognition': ['人体目标识别', 'humanRecognition'],
            'perimeterCapture':
                ['周界抓拍', 'perimeterCapture', 'Perimeter Capture'],
            'vehicleDetection': ['车辆检测', 'vehicleDetection'],
            'hvtVehicleDetection':
                ['混行检测', 'HVTDetection', 'hvtVehicleDetection'],
            'mixedTargetDetection': [
                '混合目标检测', 'mixedTargetDetection', '全结构化',
                'Capture Target With Feature'
            ],
            'trackingCaptureMode': ['全景抓拍模式', 'trackingCaptureMode'],
            'nonTrackingCaptureMode': ['单点抓拍模式', 'nonTrackingCaptureMode'],
            'close': ['关闭该通道下所有智能资源', 'close', '普通监控', 'Monitoring'],
            'faceHumanModelingContrast': [
                '混合目标', 'faceHumanModelingContrast', "混合目标比对", "比对模式", "人体",
                "人脸", "人体+人脸", 'Comparison Mode',
                'Multi-Target-Type Comparison', '全结构化', '比对建模'
            ],
            'cityManagement':
                ['智慧城管监测', 'cityManagement', '智慧城管', 'City Management'],
            'teacherBehavior': [
                '教师行为检测', 'teacherBehavior', '教师行为分析',
                "Teacher's Behavior Analysis"
            ],
            '12MPLiveView':
                ['主码流1200W', '12MPLiveView', '1200W预览模式', '12 MP Live Views'],
            'personQueueDetection':
                ['人员排队检测', 'personQueueDetection', '区域关注度', 'Queue Management'],
            'verticalPeopleCounting': ['垂直客流', 'verticalPeopleCounting'],
            'AIOpenPlatform':
                ['AI开放平台', 'AIOpenPlatform', '应用仓库', 'AI Open Platform'],
            'mixedTargetFaceHuman': [
                '混合目标抓拍人脸人体模式',
                'mixedTargetFaceHuman',
                '人脸 + 人体',
                '人脸',
                '人体',
                'Face + Human',
                'Face',
                'Human',
            ],
            'mixedTargetAll':
                ['混合目标抓拍全结构化模式', 'mixedTargetAll', 'Capture Target With Feature'],
            'safetyHelmet': ['安全帽检测', 'safetyHelmet'],
            'faceContrast': [
                '人脸比对', 'faceContrast', 'Face Picture Comparison', '人脸抓拍',
                'Face Capture', '比对建模'
            ],
            'faceMonitor': ['人脸布控', 'faceMonitor'],
            'vehicleMonitor': ['车辆布控', 'vehicleMonitor'],
            'faceCounting': ['人脸客流', 'faceCounting'],
            'heelPDC': ['倾斜客流', 'heelPDC', '倾斜客流统计', 'People Counting'],
            'personDensity':
                ['人员密度', 'personDensity', '人员密度检测', "People Density"],
            'behaviorMixedTargetAll':
                ['行为分析混合目标全结构化', 'behaviorMixedTargetAll', '全结构化'],
            'operationMonitor': ['作业监测', 'operationMonitor'],
            'fielddetection': ['区域入侵', 'fielddetection'],
            'personArming': ['人员布控', 'personArming', 'Person Arming'],
            'smokeDetectAlarm': ['抽烟检测', 'smokeDetectAlarm'],
            'smokeDetection': ['烟雾检测', 'smokeDetection'],
            'personDensityQueueLeavePosition': [
                '横幅检测', 'personDensityQueueLeavePosition'
            ],
            'waterQualityDetection': ['水质检测', 'waterQualityDetection'],
            'ATMSurround': ['ATM环境模式', 'ATMSurround'],
            'ATMPanel': ['ATM面板模式', 'ATMPanel'],
            'ATMSafetyCabin': ['ATM防护舱模式', 'ATMSafetyCabin'],
            'intelligentTraffic': ['智能交通', 'intelligentTraffic'],
            'objectsThrownDetection': [
                '高空抛物检测', '高空抛物', 'objectsThrownDetection', 'objectsThrown'
            ],
            'fullBehaviorAndMixedTargetDetection': [
                '行为分析 + 混合目标检测', 'fullBehaviorAndMixedTargetDetection',
                '混合目标检测', '行为分析', 'Multi-Target-Type Detection',
                'Behavior Analysis '
            ]
        }

        try:
            if vcaType == "close":
                time.sleep(10)
                return True, "普通监控无需判断!"

            # 判断设备是否为海外设备
            judgeFlag, isOverseas = self.device_is_overseas_judge()
            if not judgeFlag:
                return False, isOverseas

            url = "/ISAPI/Custom/OpenPlatform/App"
            errMsg = ""
            isUp = False
            for index in range(24):
                ret = self.isapi.get(url)

                print(ret)
                if "notSupport" in ret or "invalidOperation" in ret:
                    time.sleep(15)
                    isUp = True
                    break

                if "404 -- Not Found" in ret or "RequestUrlNotFound" in ret:
                    time.sleep(15)
                    isUp = True
                    break

                if "</packageName>" not in ret:
                    errMsg = f"设备等待两分钟依然未获取到{vcaType}智能是否起来的信息!"
                    time.sleep(5)
                    continue

                idList = re.findall("<id>(.*?)</id>", ret, re.S)
                packageNameList = re.findall(
                    "<packageName>(.*?)</packageName>", ret, re.S)
                runStatusList = re.findall("<runStatus>(.*?)</runStatus>", ret,
                                           re.S)

                id_status_dict = {}
                for i in range(len(idList)):
                    id_status_dict[idList[i]] = runStatusList[i]
                print(id_status_dict)

                name_status_dict = {}
                for i in range(len(packageNameList)):
                    name_status_dict[packageNameList[i]] = runStatusList[i]
                print(name_status_dict)

                if vcaType == "AIOpenPlatform":
                    pageItemUrl = "/ISAPI/Custom/OpenPlatform/pageItem"
                    ret = self.isapi.get(pageItemUrl)
                    if "notSupport" in ret or "invalidOperation" in ret:
                        time.sleep(15)
                        isUp = True
                        break
                    if "</pageItemList>" not in ret:
                        errMsg = "设备等待两分钟依然未获取到智能是否起来的信息!"
                        time.sleep(5)
                        continue

                    idListTemp = re.findall("<id>(.*?)</id>", ret, re.S)
                    appNameListTemp = re.findall("<appName>(.*?)</appName>",
                                                 ret, re.S)

                    print(
                        f"appNameListTemp={appNameListTemp}, idListTemp={idListTemp}"
                    )

                    isFind = False
                    for index in range(len(appNameListTemp)):
                        if appNameListTemp[index] == "aiOpenPlat":
                            status = runStatusList[index]
                            if status == "true":
                                isFind = True
                                break
                            else:
                                continue

                    if not isFind:
                        errMsg = "设备等待两分钟依然未获取到智能是否起来的信息!"
                        time.sleep(5)
                        continue

                    isUp = True
                    break

                nameList = HEOP_APP_EN[
                    vcaType] if isOverseas else HEOP_APP_ZH[vcaType]

                tempFlag = True
                for name in nameList:
                    if name not in packageNameList:
                        errMsg = f"设备等待两分钟依然未获取到{name}是否起来的信息!"
                        tempFlag = False
                        break
                    if name_status_dict[name] != "true":
                        errMsg = f"设备等待两分钟后，{name}的是否起来的状态依然是false!"
                        tempFlag = False
                        break

                if not tempFlag:
                    # 兼容道路监控智能其他名称
                    if vcaType == "roadDetection" and "road_traffic" in packageNameList and name_status_dict[
                        "road_traffic"] == "true":
                        isUp = True
                        break
                    # 兼容人数统计智能其他名称
                    elif vcaType == "personDensityQueueLeavePosition" and "People Management" in packageNameList and \
                            name_status_dict[
                                "People Management"] == "true":
                        isUp = True
                        break
                    time.sleep(5)
                    continue

                isUp = True
                break

            if not isUp:
                return False, errMsg

            return True, "智能已经起来!"
        except Exception as e:
            print(traceback.print_exc())
            return False, f"设备判断切换智能{vcaType}后智能是否起来出现异常:{str(e)}!"

    # API
    def channel_Intelligent_VCAResource_change(self,
                                               channel: int=1,
                                               vcaType: str='facesnap',
                                               isRelative: bool=False,
                                               isOpenHeop: bool=False,
                                               appId: int=0,
                                               sleepTime: int=60,
                                               judgeRunStatue: bool=True) -> [bool, str]:
        f"""
        智能资源切换接口
        :params:
            channel:通道号,从1开始
            vcaType:智能资源名称
            isRelative:是否为关联智能资源
            isOpenHeop:是否为开放HEOP架构
            appId:开放HEOP架构智能对应id
            sleepTime:掉电记忆等待时间
            judgeRunStatue:是否判断智能运行状态
            
            ------------------------- 智能资源名称【vcaType】映射表 -------------------
                            "facesnap": ["人脸抓拍"],
                            "faceContrast": ["人脸抓拍", "比对建模"],
                            "mixedTargetDetection": ["全结构化"],
                            "faceHumanModelingContrast": ["全结构化", "比对建模"],
                            "roadDetection": ["道路监控"],
                            "smart": ["smart"],
                            "intelligentTraffic": ["智能交通"],
                            "mixedTargetFaceHuman": ["全结构化"],
                            "AIOpenPlatform": ["AI开放平台"],
                            "personDensity": ["人员密度"],
                            "SafeHelmet": ["安全帽检测"],
                            'Dismission/Sleeping': ['岗位值守检测'],
                            'KitchenHygieneDetection': ['明厨亮灶'],
                            'GarbageDetection': ['垃圾检测'],
                            'WorkingClothesDetection': ['工服检测'],
                            'IndoorFirePassageDetection': ['室内消防通道占用'],
                            'riverwayGaugeReading': ["水尺检测"],
                            'smokeDetection': ["烟雾检测"],
                            'personArming': ["人员布控"],
                            'ShipAndFloatDetection': ["船只和漂浮物检测"],
                            'multidimensionalPeopleCounting': ["多维客流"],
                            'objectsThrownDetection': ["高空抛物检测"],
                            'personDensityQueueLeavePosition': ["人数统计"],
                            'heelPDC': ["倾斜客流"],
                            'waterQualityDetection': ["河长应用"],
                            'studentBehavior': ["智慧课堂学生"],
                            'teacherBehavior': ["智慧课堂教师"],
                            'mixedTargetAllCapture': ["全结构化"],
                            'fallingObjectDetection': ["坠物检测"],
                            'crowdedPreventDetection': ["拥挤检测"],
                            'laneOccupationDetection': ["通道占用检测"],
                            'heatmap': ["热度图"],
                            'smokeDetectionAndFlameCombustion': ["烟火检测"]
            ----------------------------------------------------------------------
        :return:
            return 接口执行成功，成功信息
            return 接口执行失败，详细报错信息

            成功:
                return True, “智能资源切换成功”
            失败
                return False, “详细失败报错信息”
        """
        try:
            if not global_variable.VCA_FLAG:
                sleepTime = 5

            needReboot = False
            needRebootFlag, needRebootMsg = self.channel_Intelligent_VCAResource_change_isRebootRequired(
                channel, vcaType)
            if not needRebootFlag:
                print(needRebootMsg)
            else:
                needReboot = needRebootMsg

            if isOpenHeop:
                # 获取设备当前已加载所有智能资源
                openHeopUrl = "/ISAPI/Custom/OpenPlatform/App"
                openHeopData = self.isapi.get(openHeopUrl)
                print(openHeopData)
                if "</AppList>" not in openHeopData:
                    return False, f"通过/ISAPI/Custom/OpenPlatform/App接口获取设备所有智能列表协议执行失败:{self.isapi.get_xml_subStatusCode(openHeopData)}!"

                idList = re.findall("<id>(.*?)</id>", openHeopData, re.S)
                packageNameList = re.findall(
                    "<packageName>(.*?)</packageName>", openHeopData, re.S)
                runStatusList = re.findall("<runStatus>(.*?)</runStatus>",
                                           openHeopData, re.S)

                # 先停用所有已启用的智能
                for i in range(len(runStatusList)):
                    if runStatusList[i] == "true":
                        stopUrl = f"/ISAPI/Custom/OpenPlatform/App/{idList[i]}/stop"
                        ret = self.isapi.put(stopUrl, None, timeout=180)

                        if "OK" not in ret:
                            return False, f"在正式测试目标智能前关闭所有智能时出现关闭{packageNameList[i]}智能协议执行失败:{self.isapi.get_xml_subStatusCode(ret)}!"
                        time.sleep(5)
                    else:
                        continue

                # 掉电记忆
                if self.dict["dev_type"] == 'IPD' and channel == 1:
                    # 获取当前位置信息并存入记录至self.dict
                    init_flag, init_ptz = self.ptz_status_judge(move_channel=channel,
                                                                judge_move=False)
                    if init_flag:
                        print("获取设备初始ptz位置成功:{init_ptz}")
                        self.dict['init_ptz'][channel] = init_ptz
                    time.sleep(3)

                    print("等待60s保证掉电记忆配置保存!")
                    time.sleep(sleepTime)
                else:
                    print("等待60s保证掉电记忆配置保存!")
                    time.sleep(sleepTime)

                # 配置启用目标智能
                startUrl = f"/ISAPI/Custom/OpenPlatform/App/{appId}/start"
                ret = self.isapi.put(startUrl, None, timeout=300)

                if "rebootRequired" in ret:
                    rebootFlag, rebootMsg = self.integ_reboot_device()
                    if not rebootFlag:
                        return False, f"设备通道{channel}切换智能资源{vcaType}后重启失败:{rebootMsg}!"

                    if self.dict["dev_type"] == 'IPD' and channel == 1:
                        if global_variable.VCA_FLAG:
                            if 'init_ptz' in self.dict:
                                init_ptz = self.dict['init_ptz'].get(channel)
                                if init_ptz:
                                    move_flag, move_msg = self.ptz_absolute_move(channel=channel,
                                                                                 direction='PTZ',
                                                                                 loc_p=init_ptz[0],
                                                                                 loc_t=init_ptz[1],
                                                                                 loc_z=init_ptz[2])
                                    if not move_flag:
                                        return False, f"智能还未切换，但是{move_msg}"
                        time.sleep(3)
                    if judgeRunStatue:
                        isUpFlag, isUpMsg = self.OpenPlatform_App_runStatus_judge(
                            vcaType)
                        if not isUpFlag:
                            return False, isUpMsg

                    return True, f"设备通道{channel}切换智能资源{vcaType}成功,已完成重启!"
                elif "OK" in ret:
                    if needReboot:
                        rebootFlag, rebootMsg = self.integ_reboot_device()
                        if not rebootFlag:
                            return False, f"设备通道{channel}切换智能资源{vcaType}后重启失败:{rebootMsg}!"

                        if self.dict["dev_type"] == 'IPD' and channel == 1:
                            if global_variable.VCA_FLAG:
                                if 'init_ptz' in self.dict:
                                    init_ptz = self.dict['init_ptz'].get(channel)
                                    if init_ptz:
                                        move_flag, move_msg = self.ptz_absolute_move(channel=channel,
                                                                                     direction='PTZ',
                                                                                     loc_p=init_ptz[0],
                                                                                     loc_t=init_ptz[1],
                                                                                     loc_z=init_ptz[2])
                                        if not move_flag:
                                            return False, f"智能还未切换，但是{move_msg}"

                            time.sleep(3)

                    if judgeRunStatue:
                        isUpFlag, isUpMsg = self.OpenPlatform_App_runStatus_judge(
                            vcaType)
                        if not isUpFlag:
                            return False, isUpMsg

                    return True, f"设备通道{channel}切换智能资源{vcaType}成功,无需重启!"
                else:
                    return False, f"设备通道{channel}切换智能资源{vcaType}协议执行失败:{self.isapi.get_xml_subStatusCode(ret)}!"
            elif not isRelative:
                # 获取当前设备该通道智能资源
                vcaResourceUrl = f'/ISAPI/System/Video/inputs/channels/{channel}/VCAResource'
                ret = self.isapi.get(vcaResourceUrl)
                print(ret)
                if "</VCAResource>" not in ret:
                    return False, f'设备通道{channel}获取当前智能资源协议执行失败:{self.isapi.get_xml_subStatusCode(ret)}!'

                currentType = re.findall("<type>(.*?)</type>", ret, re.S)[0]
                print("currentType=", currentType)

                # 当前智能资源与需要切换的智能资源比较
                if currentType == vcaType:
                    if self.dict["dev_type"] == 'IPD' and channel == 1:
                        print("等待60s保证掉电记忆配置保存!")
                        time.sleep(sleepTime)
                        # 获取当前位置信息并存入记录至self.dict
                        init_flag, init_ptz = self.ptz_status_judge(move_channel=channel,
                                                                    judge_move=False)
                        if init_flag:
                            print("获取设备初始ptz位置成功:{init_ptz}")
                            self.dict['init_ptz'][channel] = init_ptz
                        time.sleep(3)
                    else:
                        print("等待60s保证掉电记忆配置保存!")
                        time.sleep(sleepTime)
                    return True, f"设备通道{channel}当前智能资源就是{vcaType},无需切换!"

                # 切换智能资源操作
                if self.dict["dev_type"] == 'IPD' and channel == 1:
                    print("等待60s保证掉电记忆配置保存!")
                    time.sleep(sleepTime)

                    if global_variable.VCA_FLAG:
                        if 'init_ptz' in self.dict:
                            init_ptz = self.dict['init_ptz'].get(channel)
                            if init_ptz:
                                move_flag, move_msg = self.ptz_absolute_move(channel=channel,
                                                                             direction='PTZ',
                                                                             loc_p=init_ptz[0],
                                                                             loc_t=init_ptz[1],
                                                                             loc_z=init_ptz[2])
                                if not move_flag:
                                    return False, f"智能还未切换，但是{move_msg}"

                    time.sleep(3)
                else:
                    print("等待60s保证掉电记忆配置保存!")
                    time.sleep(sleepTime)

                vcaResourceUrl = f'/ISAPI/System/Video/inputs/channels/{channel}/VCAResource'
                DATA = f"""
                    <VCAResource xmlns="http://www.hikvision.com/ver20/XMLSchema" version="2.0">
                        <type>{vcaType}</type>
                    </VCAResource>
                    """

                ret = self.isapi.put(
                    vcaResourceUrl,
                    DATA,
                    timeout=300)

                if "rebootRequired" in ret:
                    rebootFlag, rebootMsg = self.integ_reboot_device()
                    if not rebootFlag:
                        return False, f"设备通道{channel}切换智能资源{vcaType}后重启失败:{rebootMsg}!"

                    if self.dict["dev_type"] == 'IPD' and channel == 1:
                        if global_variable.VCA_FLAG:
                            if 'init_ptz' in self.dict:
                                init_ptz = self.dict['init_ptz'].get(channel)
                                if init_ptz:
                                    move_flag, move_msg = self.ptz_absolute_move(channel=channel,
                                                                                 direction='PTZ',
                                                                                 loc_p=init_ptz[0],
                                                                                 loc_t=init_ptz[1],
                                                                                 loc_z=init_ptz[2])
                                    if not move_flag:
                                        return False, f"智能还未切换，但是{move_msg}"
                        time.sleep(3)

                    if judgeRunStatue:
                        isUpFlag, isUpMsg = self.OpenPlatform_App_runStatus_judge(
                            vcaType)
                        if not isUpFlag:
                            return False, isUpMsg

                    return True, f"设备通道{channel}切换智能资源{vcaType}成功,已完成重启!"
                elif "OK" in ret:
                    if needReboot:
                        rebootFlag, rebootMsg = self.integ_reboot_device()
                        if not rebootFlag:
                            return False, f"设备通道{channel}切换智能资源{vcaType}后重启失败:{rebootMsg}!"

                        if self.dict["dev_type"] == 'IPD' and channel == 1:
                            if global_variable.VCA_FLAG:
                                if 'init_ptz' in self.dict:
                                    init_ptz = self.dict['init_ptz'].get(channel)
                                    if init_ptz:
                                        move_flag, move_msg = self.ptz_absolute_move(channel=channel,
                                                                                     direction='PTZ',
                                                                                     loc_p=init_ptz[0],
                                                                                     loc_t=init_ptz[1],
                                                                                     loc_z=init_ptz[2])
                                        if not move_flag:
                                            return False, f"智能还未切换，但是{move_msg}"
                            time.sleep(3)

                    if judgeRunStatue:
                        isUpFlag, isUpMsg = self.OpenPlatform_App_runStatus_judge(
                            vcaType)
                        if not isUpFlag:
                            return False, isUpMsg

                    return True, f"设备通道{channel}切换智能资源{vcaType}成功,无需重启!"
                else:
                    return False, f"设备通道{channel}切换智能资源{vcaType}协议执行失败:{self.isapi.get_xml_subStatusCode(ret)}!"

                # if status_code == 200 and ("rebootRequired" in content
                #                            or needReboot):
                #     rebootFlag, rebootMsg = self.integ_reboot_device()
                #     if not rebootFlag:
                #         return False, f"设备通道{channel}切换智能资源{vcaType}后重启失败:{rebootMsg}!"

                #     if self.dict["dev_type"] == 'IPD' and channel == 1:
                #         moveFlag, moveMsg = self.put_device_position_cfg()
                #         if not moveFlag:
                #             return False, moveMsg
                #         time.sleep(3)

                #     isUpFlag, isUpMsg = self.OpenPlatform_App_runStatus_judge(
                #         vcaType)
                #     if not isUpFlag:
                #         return False, isUpMsg

                #     return True, f"设备通道{channel}切换智能资源{vcaType}成功,已完成重启!"
                # elif status_code == 200 and "OK" in content:
                #     isUpFlag, isUpMsg = self.OpenPlatform_App_runStatus_judge(
                #         vcaType)
                #     if not isUpFlag:
                #         return False, isUpMsg

                #     return True, f"设备通道{channel}切换智能资源{vcaType}成功,无需重启!"
                # else:
                #     return False, f"设备通道{channel}切换智能资源{vcaType}协议执行失败:{self.isapi.get_xml_subStatusCode(content)}!"
            else:
                # 获取当前设备该通道智能资源
                chan_current_type = {}

                vcaResourceUrl = '/ISAPI/System/RelatedVCAResource?format=json'
                vcaResource = self.isapi.get(vcaResourceUrl)
                print(vcaResource)
                if "RelatedVCAResource" not in vcaResource:
                    return False, f"设备通道{channel}获取关联智能资源能力失败:{self._get_json_node_value(vcaResource, 'subStatusCode')}!"

                channelsResource = json.loads(
                    vcaResource)['RelatedVCAResource']['ChannelsResource']
                print(channelsResource)

                for item in channelsResource:
                    chan_current_type[str(
                        item['channelID'])] = item['resourceType']

                print(chan_current_type)

                # 当前智能资源与需要切换的智能资源比较
                if chan_current_type[str(channel)] == vcaType:
                    if self.dict["dev_type"] == 'IPD' and channel == 1:
                        if global_variable.VCA_FLAG:
                            if 'init_ptz' in self.dict:
                                init_ptz = self.dict['init_ptz'].get(channel)
                                if init_ptz:
                                    move_flag, move_msg = self.ptz_absolute_move(channel=channel,
                                                                                 direction='PTZ',
                                                                                 loc_p=init_ptz[0],
                                                                                 loc_t=init_ptz[1],
                                                                                 loc_z=init_ptz[2])
                                    if not move_flag:
                                        return False, f"智能还未切换，但是{move_msg}"
                        time.sleep(3)

                    else:
                        print("等待60s保证掉电记忆配置保存!")
                        time.sleep(sleepTime)
                    return True, f"设备通道{channel}当前智能资源就是{vcaType},无需切换!"

                # 关联智能资源能力
                relatedVCAResourceCapUrl = "/ISAPI/System/RelatedVCAResource/capabilities?format=json"
                relatedVCAResourceCap = self.isapi.get(
                    relatedVCAResourceCapUrl)
                print(relatedVCAResourceCap)
                if "RelatedVCAResourceCap" not in relatedVCAResourceCap:
                    return False, f"设备通道{channel}获取关联智能资源能力失败:{self._get_json_node_value(relatedVCAResourceCap, 'subStatusCode')}!"

                # 主通道号
                MainChannelId = ''
                # 关联关系表
                relationResuleList = []
                # 处理关联关系并生成关联关系表
                capList = json.loads(relatedVCAResourceCap
                                     )['RelatedVCAResourceCap']['ResourceList']
                for item in capList:
                    tempDict = {}
                    for key, value in item.items():
                        if key == "MainChannelResource":
                            MainChannelId = value['channelID']
                            MainChannelType = value['resourceType']
                            tempDict[str(MainChannelId)] = MainChannelType
                        elif key == "RelatedChannelsResource":
                            for sonChannel in value:
                                sonChannelId = sonChannel['channelID']
                                sonChannelType = sonChannel['resourceType']
                                tempDict[str(sonChannelId)] = sonChannelType
                    relationResuleList.append(tempDict)

                print(MainChannelId)
                print(relationResuleList)

                paras = {}
                for item in relationResuleList:
                    if vcaType in item[str(channel)]:
                        paras = item
                        break
                print(paras)

                putData = {"RelatedVCAResource": {"ChannelsResource": []}}

                for index in range(1, len(paras) + 1):
                    temp = {"channelID": "1", "resourceType": "smart"}
                    if index == channel:
                        temp["channelID"] = index
                        temp["resourceType"] = vcaType
                    else:
                        temp["channelID"] = index
                        if isinstance(paras[str(index)], list):
                            temp["resourceType"] = paras[str(index)][0]
                        else:
                            temp["resourceType"] = paras[str(index)]
                    putData['RelatedVCAResource']['ChannelsResource'].append(
                        temp)

                DATA = json.dumps(putData)
                print(DATA)

                # 切换智能资源
                if self.dict["dev_type"] == 'IPD' and channel == 1:
                    if global_variable.VCA_FLAG:
                        if 'init_ptz' in self.dict:
                            init_ptz = self.dict['init_ptz'].get(channel)
                            if init_ptz:
                                move_flag, move_msg = self.ptz_absolute_move(channel=channel,
                                                                             direction='PTZ',
                                                                             loc_p=init_ptz[0],
                                                                             loc_t=init_ptz[1],
                                                                             loc_z=init_ptz[2])
                                if not move_flag:
                                    return False, f"智能还未切换，但是{move_msg}"
                    time.sleep(3)
                else:
                    print("等待60s保证掉电记忆配置保存!")
                    time.sleep(sleepTime)

                vcaResourceUrl = '/ISAPI/System/RelatedVCAResource?format=json'
                ret = self.isapi.put(vcaResourceUrl, DATA, timeout=300)

                if "rebootRequired" in ret:
                    rebootFlag, rebootMsg = self.integ_reboot_device()
                    if not rebootFlag:
                        return False, f"设备通道{channel}切换智能资源{vcaType}后重启失败:{rebootMsg}!"

                    if self.dict["dev_type"] == 'IPD' and channel == 1:
                        if global_variable.VCA_FLAG:
                            if 'init_ptz' in self.dict:
                                init_ptz = self.dict['init_ptz'].get(channel)
                                if init_ptz:
                                    move_flag, move_msg = self.ptz_absolute_move(channel=channel,
                                                                                 direction='PTZ',
                                                                                 loc_p=init_ptz[0],
                                                                                 loc_t=init_ptz[1],
                                                                                 loc_z=init_ptz[2])
                                    if not move_flag:
                                        return False, f"智能还未切换，但是{move_msg}"
                        time.sleep(3)

                    if judgeRunStatue:
                        isUpFlag, isUpMsg = self.OpenPlatform_App_runStatus_judge(
                            vcaType)
                        if not isUpFlag:
                            return False, isUpMsg

                    return True, f"设备通道{channel}切换智能资源{vcaType}成功,已完成重启!"
                elif "OK" in ret:
                    if needReboot:
                        rebootFlag, rebootMsg = self.integ_reboot_device()
                        if not rebootFlag:
                            return False, f"设备通道{channel}切换智能资源{vcaType}后重启失败:{rebootMsg}!"

                        if self.dict["dev_type"] == 'IPD' and channel == 1:
                            if global_variable.VCA_FLAG:
                                if 'init_ptz' in self.dict:
                                    init_ptz = self.dict['init_ptz'].get(channel)
                                    if init_ptz:
                                        move_flag, move_msg = self.ptz_absolute_move(channel=channel,
                                                                                     direction='PTZ',
                                                                                     loc_p=init_ptz[0],
                                                                                     loc_t=init_ptz[1],
                                                                                     loc_z=init_ptz[2])
                                        if not move_flag:
                                            return False, f"智能还未切换，但是{move_msg}"
                            time.sleep(3)

                    if judgeRunStatue:
                        isUpFlag, isUpMsg = self.OpenPlatform_App_runStatus_judge(
                            vcaType)
                        if not isUpFlag:
                            return False, isUpMsg

                    return True, f"设备通道{channel}切换智能资源{vcaType}成功,无需重启!"
                else:
                    return False, f"设备通道{channel}配置切换智能资源为{vcaType}协议执行失败:{self._get_json_node_value(ret, 'subStatusCode')}!"
        except Exception as e:
            print(traceback.print_exc())
            return False, f"设备通道{channel}切换智能资源为{vcaType}出现异常:{str(e)}!"

    # 系统测试自检接口
    def wait_for_the_reboot_finished(self,
                                     ip: str,
                                     paramDict: dict,
                                     wait_ptz: bool=True,
                                     wait_time: int=10,
                                     need_sdk_login: bool=True) -> [bool, str]:
        '''
        先判断是否开始重启，确认开始重启后等待重启完成(通过isapi或isapi+sdk登陆看是否重启成功)
        :param
            wait_ptz: 是否等待ptz自检到位
            wait_time: 判断是否登陆成功前等待的时间，默认10s,若为0则不等待
            need_sdk_login: 重启过程中是否通过sdk登录来验证重启是否完成(无论该项设为什么值，在重启完成后，若重启前sdk登陆着，则会重登陆sdk)
        :return
            是否执行成功，执行信息
            [bool, str]
        '''
        print('========wait_for_the_reboot_finished----')
        print(f'wait_ptz={wait_ptz},wait_time={wait_time},need_sdk_login={need_sdk_login}')
        # 等待设备重启
        print('等待一段时间')
        if wait_time > 0:
            time.sleep(wait_time)  # 有些设备重启很快，所以这里等待时间短点
        t1 = time.time()
        rebooting = False
        # 虚拟设备重启超时时间定为15分钟,普通设备为6分钟
        reboot_wait_time = int(paramDict.get('reboot_time', 360)) - 10 if "10.4." != self.ip[:5] else 890
        try:
            while (time.time() - t1) < (reboot_wait_time):
                # 若无线拨号设备，需要改路由
                soc_route_flag, soc_route_msg = self.set_dev_soc_route()
                if not soc_route_flag:
                    msg = f"设备{ip}设置路由失败:{soc_route_msg}"
                    return False, msg

                isapi = LIB_ISAPI.LIB_ISAPI(ip=self.ip,
                                            username=self.username,
                                            password=self.password,
                                            port=self.isapi_port)
                print(f'isapi.IsLogin={isapi.IsLogin}')
                if need_sdk_login:

                    sdkClient = LIB_HIKSDK.LIB_HIKSDK(ip=self.ip, username=self.username,
                                         password=self.password, port=self.sdk_port,
                                         ssh_enable_try=True)
                    print(f'sdkClient.isInitOK={sdkClient.isInitOK}')
                    if sdkClient.isInitOK:
                        self.sdk = sdkClient
                    else:
                        self.sdk = None
                if (need_sdk_login and isapi.IsLogin and sdkClient.isInitOK) or (
                        not need_sdk_login and isapi.IsLogin):  # 登陆成功
                    print('是否重启过：' + str(rebooting))
                    if need_sdk_login:
                        sdkClient.logout()
                    if rebooting or (time.time() - t1 > 180):  # 若重启过并登陆成功，则退出循环;等待3分钟设备仍在线，认为已经重启过
                        print('重启过并重新登陆成功')
                        print('wait_for_the_reboot_finished--------login success')
                        print(('重启结束：', self._get_pc_time()))

                        # 等待自检完成
                        try:
                            self.atClient_relogin()  # 若之前ssh之前没登陆过，则这里也不会重登陆
                        except Exception as e:
                            print(traceback.format_exc())
                            msg = '重启后' + str(e)
                            print(msg)
                            return False, msg
                        # 需要检查自检是否完成
                        if wait_ptz:
                            self.wait_for_selfcheck_finish()
                        return True, '重启结束'

                else:  # 若登陆不上，则说明已在重启
                    print('出现登录不上的情况，说明已经在重启')
                    # 重启后,只有直接连接设备的ssh_0连接断开，需要重连，如果连接服务器无需重连，connect_type判断具体的连接位置
                    if self.ssh is not None and self.ssh.connect_type is False:
                        print("直接连接设备的ssh_0连接断开，需要重连")
                        self.ssh = None
                    self.ssh = None
                    rebooting = True
                    if need_sdk_login:
                        if not sdkClient.isInitOK:
                            print((HikSdkStruct.ErrorCode[sdkClient.lastErr]))
                        else:
                            sdkClient.logout()

                print(('等待设备重启,T:%d s' % (time.time() - t1)))
                time.sleep(3)
            if not rebooting:
                msg = f"{reboot_wait_time + wait_time}秒内一直没有重启，设备始终能连上"
            else:
                msg = '设备无法正常启动'
            print(msg)
            return False, msg
        except Exception as e:
            print(traceback.format_exc())
            msg = f'连接设备时出错:{e}'
            return False, msg

    # 系统测试自检接口-自检部分可以删除
    def wait_for_selfcheck_finish(self, timeout: int=360) -> bool:
        '''
        等待设备自检完成，并在自检完成后等待ptz不再变化（有些设备自检完成后还会做方位角校准，会有ptz变化）
            备注: 这个方法跑完后，只要支持ssh且能获取到设备类型，则ssh肯定登陆过了
        :param
            timeout 超时时间
        :return
            bool 是否执行成功
        '''
        print('----wait_for_selfcheck_finish---')

        t1 = time.time()
        if self.get_dev_type() is None:
            msg = f'无法获取设备类型，无法判断是否需要等待自检结束'
            print(f'PY_RUN_NT: {msg}')
            return False
        # 先确保启用ssh
        if not self.enable_ssh_by_sdk():
            return False

        # --------------------------
        # SSH的还没封装好
        if not self.ssh:  # 若ssh未登陆过则登陆
            if not self.SSH():
                return False
        try:
            if self.dict["dev_type"] == 'IPD':
                return self.wait_for_selfcheck_finish_ipd()
            else:
                support = self.is_support_ipc_selfptz(1)
                if support:  # 支持自带云台，则等待90s
                    print(u'ipc自带云台，直接等待90s')
                    t = 90 - int(t1)

                else:  # 不支持自带云台或无法判断是否支持自带云台，则等待10s
                    print('非自带云台的ipc或无法判断是否支持自带云台，则等待20s')
                    t = 20 - int(t1)
                if t > 0:
                    time.sleep(t)
                print(u'等待结束，可开始其他操作')  # get_pc_time())
                return True
        except Exception as e:
            print(traceback.format_exc())
            msg = '判断云台自检是否完成时出现异常:' + str(e)
            print(msg)
            return False

    # 系统测试自检接口
    def wait_for_selfcheck_finish_ipd(self, timeout=360) -> None:
        '''
        等待IPD设备自检完成
        :param
            timeout: 超时时间
        :return:
            bool 是否自检成功
        '''
        try:
            init_t = time.time()
            t1 = time.time()
            t2 = time.time()
            if not self.ssh:
                if not self.SSH():
                    return False

            timeout = int(timeout)
            support_get = False  # 是否支持ssh获取自检状态

            # 发送获取自检状态命令，并检查返回
            checking_start = False
            ret_null_num = 0  # 连读获取到空的次数
            print('set timeout=', timeout)
            find_getSelfcheckResult = False
            info_disappear_num = 0  # 获取ssh的自检返回信息后，自检状态又查不到的次数，超过3次就认为自检已经结束
            while t2 - t1 < timeout:
                if ret_null_num > 5:
                    msg = f'无法获取到ssh返回信息'
                    print(msg)
                    return False
                print('ssh send getSelfcheckResult', t2 - t1)
                time.sleep(3)
                # self.ssh.send('outputClose')
                self.ssh.send('getSelfcheckResult')

                time.sleep(1)
                ret = self.ssh.recv(1024 * 1024)

                t2 = time.time()
                print('send ret=', ret)

                if ret == '':
                    ret_null_num = ret_null_num + 1
                    print(f'未获取到过ssh返回信息，继续获取')
                    continue
                elif 'getSelfcheckResult' in str(ret):
                    print('获取到了getSelfcheckResulte')
                    find_getSelfcheckResult = True
                elif 'selfcheck' in str(ret):
                    print('获取到了selfcheck')
                    find_getSelfcheckResult = True
                print('find_getSelfcheckResult=', find_getSelfcheckResult)
                if not find_getSelfcheckResult:
                    continue

                if 'selfcheck success' in str(ret):  # 自检完成，则退出循环

                    support_get = True
                    checking_start = True
                    print(f'ssh获取自检状态为完成且自检成功')
                    break
                elif 'selfcheck failed' in str(ret):  # 自检完成，则退出循环
                    support_get = True
                    print(f'ssh获取自检状态为完成且自检失败')
                    break

                elif 'self checking' in str(ret):  # 正在自检中，则继续等待

                    checking_start = True
                    continue
                elif checking_start:  # 支持ssh获取自检状态，只是本次获取内容中无自检相关提示，继续获取
                    print(u'支持ssh获取自检状态，只是本次获取内容中无自检相关提示，继续获取。。。')
                    info_disappear_num += 1
                    if info_disappear_num == 3:  # 连续三次没有查到自检状态，就认为自检已结束，因为有些设备自检结束不会显示selfcheck success，而是直接获取不到自检状态
                        break
                    else:
                        continue
                else:  # 无自检相关提示，则退出
                    print(u'ssh接收到了getSelfcheckResulte命令，但是无自检相关提示')
                    if t2 - t1 > 10:
                        (u'ssh接收到了getSelfcheckResulte命令，但是无自检相关提示，可能不支持，退出')
                        break

            if support_get or checking_start:  # 支持自检，且自检完成
                print(f'支持自检，且自检完成，等待ptz不再变化')  # get_pc_time()
                # timeout2 = timeout-(t2-t1)
                timeout2 = 60  # 自检完成后，等待ptz不再变化的超时时间
                # 检查ptz是否还在运动，因为有可能自检完成还在校准方位角校准
                print(f'自检完成后，检查ptz是否不再变化')
                t1 = time.time()
                t2 = time.time()
                while t2 - t1 < timeout2:
                    pos_1 = self.get_pos_by_isapi()
                    time.sleep(10)
                    pos_2 = self.get_pos_by_isapi()
                    t2 = time.time()
                    if str(pos_1) == str(pos_2):
                        print(u"自检完成后10秒内PTZ信息未发生变化，判断自检完成")  # get_pc_time())
                        return True
                    else:
                        print(u'等待10s,ptz位置有变化，继续等待。。。')
            elif t2 - t1 >= timeout:
                print('未获取到成功的信息，但是已等待超过%s秒，结束等待' % timeout)
                return True
            else:  # 不支持自检状态获取,则直接等待
                print(f'不支持自检状态获取，一般为IPC，直接等待')  # get_pc_time()
                # -----------------------------------------------------------------
                ########################## 这个接口要多关注，可能有问题
                # -----------------------------------------------------------------
                support = self.is_support_ipc_selfptz(1)
                if support:  # 支持自带云台，则等待90s
                    print(u'ipc自带云台，直接等待90s')
                    t = 90 - int(init_t)

                else:  # 不支持自带云台或无法判断是否支持自带云台，则等待10s
                    print('非自带云台的ipc或无法判断是否支持自带云台，则等待20s')
                    t = 20 - int(init_t)
                if t > 0:
                    time.sleep(t)
                print(u'等待结束，可开始其他操作')  # get_pc_time())
                return True
            msg = u'自检完成后%s秒内ptz仍一直在变化' % timeout2
            print('PY_RUN_WRONG:' + msg)
            return False
        except Exception as e:
            print(traceback.format_exc())
            msg = u'获取自检完成状态时出现异常：' + str(e)
            print(msg)
            print('PyErr: %s %s' % (type(e), e), e)
            return False

    # 系统测试自检接口
    def is_support_ipc_selfptz(self, channel=1, isreboot=False) -> bool:
        '''
        是否是自带云台的IPC
        :param
            channel:通道号
            isreboot: 调用方法前是否刚重启过
        :return
            bool 是否是自带云台的IPC
        '''
        print('---is_support_ipc_selfptz---')
        try:
            if self.get_dev_type() != 'IPC':
                return False
            # 若已经判断过，则直接将之前判断的结果返回
            if self.dict.get('SelfPtz') and str(channel) in self.dict['SelfPtz'] and self.dict['SelfPtz'][
                str(channel)].get('result'):
                result = self.dict['SelfPtz'][str(channel)]['result']
                if result == PY_RUN_CORRECT:
                    return True
                else:
                    return False
            else:
                # 未判断过，则继续
                self.dict['SelfPtz'] = {}

            uni_if_cmd = 'setDebug -l 7 -d 111 -m uni_if'
            support_str = 'need SELFPT process'  # 键控时有这条打印，说明为自带云台

            # 判断设备是不是自带云台
            SelfPtz = False
            if not self.ssh:
                if not self.SSH():
                    return False

                # ---------------- 因为这里是复用的zhimakaimen_ssh.py下的MySShConnect类作为ssh
                # ---------------- 而qd的ssh走的是LIB_SSH这一套，类有差异，这一段先注释

                # # 如果设备连接服务器，重启后获取ssh是有时间延迟的，而且有可能需要打开一下开关，所以必须要判断一下前面是否有重启操作
                # if self.ssh_0.connect_type and isreboot:
                #     print("重启后登录ssh0")
                #     self.ssh_0._ssh.OpenReadSw()
                #     time.sleep(10)

        except Exception as e:
            print(traceback.format_exc())
            msg = f'判断是否支持自带云台时出现异常：{e}'
            print(msg)
            return False

        try:
            # self.ssh_outputClose()
            # self.ssh.send('dsp_debug -setPrtLevel ALL NON')
            # self.ssh.send('setDebug -m ALL -l 0')
            # self.connect_ssh_outputOpen()
            # 清空一些干扰信息
            # for ret_index in range(10):
            #     self.ssh.recv(1024 * 1024)
            # 发送自带云台调试命令
            self.ssh.send(uni_if_cmd)

        except Exception as e1:
            msg = 'ssh命令执行失败，无法判断是否为自带云台设备，请手动测试'
            print('PY_RUN_NT: %s' % (msg), e1)
            self.dict['SelfPtz'][str(channel)] = {}
            self.dict['SelfPtz'][str(channel)]['msg'] = msg
            self.dict['SelfPtz'][str(channel)]['result'] = PY_RUN_NT
            return False
        try:
            # 键控，查看键控中打印是否有自带云台相关的打印
            ptz_ctrl_url = '/ISAPI/PTZCtrl/channels/%s/continuous' % str(channel)
            data = '<PTZData><pan>-60</pan><tilt>0</tilt></PTZData>'
            self.isapi.put(ptz_ctrl_url, data)
            time.sleep(2)
            # 停止键控
            data = '<PTZData><pan>0</pan><tilt>0</tilt></PTZData>'
            self.isapi.put(ptz_ctrl_url, data)

            t1 = time.time()
            t2 = time.time()
            ptz_cmd_num = 0
            while t2 - t1 < 30:
                t2 = time.time()
                time.sleep(1)
                ret = self.ssh.recv(1024 * 1024).decode("utf-8", "ignore").replace("\r\n", "\n")
                if ret == '':
                    print('获取为空')
                else:
                    if support_str in ret:
                        print('支持selfptz')
                        SelfPtz = True
                        break
                    elif '[SetPTZParam]PTZ control: command =' in ret:
                        ptz_cmd_num += 1
                        if ptz_cmd_num == 2:
                            print('已获取到ptz操作的debug信息，但是没有获取到自带云台的debug,说明不支持自带云台')
                            msg = '设备不支持自带云台'
                            print('PY_RUN_WRONG: %s' % (msg))
                            self.dict['SelfPtz'][str(channel)] = {}
                            self.dict['SelfPtz'][str(channel)]['msg'] = self.msg
                            self.dict['SelfPtz'][str(channel)]['result'] = PY_RUN_WRONG
                            return False

            if not SelfPtz:
                msg = '设备不支持自带云台或无法判断是否支持自带云台'
                print('PY_RUN_WRONG: %s' % (msg))
                self.dict['SelfPtz'][str(channel)] = {}
                self.dict['SelfPtz'][str(channel)]['msg'] = msg
                self.dict['SelfPtz'][str(channel)]['result'] = PY_RUN_WRONG
                return False
            else:
                print('设备支持自带云台')
                msg = ''
                self.dict['SelfPtz'][str(channel)] = {}
                self.dict['SelfPtz'][str(channel)]['msg'] = ''
                self.dict['SelfPtz'][str(channel)]['result'] = PY_RUN_CORRECT
                return True
        except Exception as e:
            print(traceback.format_exc())
            msg = '判断是否支持自带云台时出现异常：{e}'
            print(msg)
            return False

    # 系统测试重启API
    def reboot_device(self, need_sdk_login=True) -> [bool, str]:
        """
        重启设备
        :params：
            need_sdk_login: 重启后是否需要登录sdk
        :return
            [bool, str] 是否执行成功, 执行信息
        """
        # 先判断当前是否启用了无线拨号
        wirless_dial_flag, wirless_dial_msg = self.check_WirelessDial_enabled()
        if wirless_dial_flag and wirless_dial_msg == PY_RUN_CORRECT:
            self.dict['needSetSocRoute'] = True
        else:
            self.dict['needSetSocRoute'] = False
        print('开始重启。。。')

        try:
            ret = self.isapi.put('/ISAPI/System/reboot', '')
            if "OK" not in ret:
                msg = f'对设备下发重启协议执行失败:{self.isapi.get_xml_subStatusCode(ret)}'
                print(msg)
                return False, msg
            print("下发重启协议成功")
        except Exception as e:
            print(traceback.format_exc())
            msg = f'执行重启命令出现异常:{e}'
            print(msg)
            return False, msg
        if self.ssh:
            ssh_need_login = True
        else:
            ssh_need_login = False


        selfcheck_flag, selfcheck_msg = self.wait_for_the_reboot_finished(self.ip, self.dict, wait_ptz=False, wait_time=10,
                                                 need_sdk_login=need_sdk_login)
        if not selfcheck_flag:
            msg = f'设备下发重启命令后{selfcheck_msg}'
            return False, msg

        # 等完全重启完成后，启用ssh
        if ssh_need_login:
            if not self.sdk:  # 若need_sdk_login=False，而之前登陆过ssh，则登陆sdk启用ssh，否则直接用sdk启用ssh
                self.SDK()
            if self.sdk:
                for i in range(10):
                    try:
                        self.sdk.netsdk_ssh_enable()
                        break
                    except Exception as e:
                        print('ssh_enable fail:', str(e))

                    print('try again...')
                    time.sleep(10)

                # --------------- 暂不支持ssh 等SSH模块封装好再添加 ------------
                # # 重启成功，若重启前连了ssh则重连ssh
                # self.ssh = self.SSH()
                # ----------------------------------------------------------

        print("重启成功")
        return True, '重启成功'

    # 集成测试自检
    def check_device_selfChaeck_finish_newVersion_cmd(self):
        """通过最新的自检命令判断设备自检状态（此自检包含设备重启后所有的自检操作）"""
        try:
            ssh = None
            client = None
            # 最新自检判断命令（此自检包含设备重启后所有的自检操作）
            cmd = "debug -m sys_state -f getStart"
            # ssh连接设备
            zhimakaimen = MySShConnect(self.ip, self.username, self.password)
            ##芝麻开门
            flag, (ssh, client) = zhimakaimen.zhimakaimeng_debug()
            if not flag:
                ssh = None
                client = None
                return False, "设备SSH连接失败，无法判断自检是否成功!"

            # 6.4.1.发送ssh命令并收集打印
            sshData = zhimakaimen.send_cmd(ssh, cmd, 1024, 10, 5)
            print(f"sshData = {sshData}")
            if "[YES = 1,NO = 0]" not in sshData:
                return True, [False, False, "设备不支持该自检判断命令"]

            getStart = re.findall("getStart = (.*?) \[YES = 1,NO = 0]",
                                  sshData, re.S)[0]
            if getStart != "1":
                print(
                    f"当前获取到的自检状态为getStart={getStart} [YES = 1,NO = 0], 继续等待!")
            else:
                return True, [True, True, f"设备自检已完成,getStart={getStart}!"]

            time.sleep(3)

            index = 1
            isFind = False
            while index < 100:
                sshData = zhimakaimen.send_cmd(ssh, cmd, 1024, 10, 5)
                print(f"sshData = {sshData}")
                if "[YES = 1,NO = 0]" not in sshData:
                    print("自检命令发送后的打印中没有看到自检相关信息, 尝试重新发送!")
                    time.sleep(3)
                    index += 1
                    continue

                getStart = re.findall("getStart = (.*?) \[YES = 1,NO = 0]",
                                      sshData, re.S)[0]
                if getStart != "1":
                    print(
                        f"当前获取到的自检状态为getStart={getStart} [YES = 1,NO = 0], 继续等待!"
                    )
                    time.sleep(3)
                    index += 1
                    continue
                else:
                    isFind = True
                    break

            if not isFind:
                return True, [
                    True, False,
                    f"连续5分钟使用自检命令判断设备自检状态的结果均为自检未完成,getStart={getStart}!"
                ]

            return True, [True, True, f"设备自检已完成,getStart={getStart}!"]
        except Exception as e:
            traceback.print_exc()
            return False, f"通过最新自检状态判断命令查看设备是否自检成功操作出现异常:{str(e)}!"
        finally:
            if ssh:
                ssh.close()
                client.close()

    # API-集成测试自检-API
    def integ_wait_for_selfcheck_finish(self, timeout=360):
        '''等待设备自检完成，并在自检完成后等待ptz不再变化（有些设备自检完成后还会做方位角校准，会有ptz变化）
            备注: 这个方法跑完后，只要支持ssh且能获取到设备类型，则ssh肯定登陆过了
        '''
        print('----wait_for_selfcheck_finish---')

        if not self.get_dev_type():
            msg = "无法获取设备类型,无法判断是否需要等待自检结束,默认等待90秒!"
            print(msg)
            time.sleep(90)
            return True, msg

        # 判断SSH能力
        sshFlag, sshMsg = self.judge_device_isSupportSSH()

        if sshFlag and sshMsg:
            # 先确保启用ssh
            if not self.enable_ssh_by_sdk():
                return False, "设备通过SDK启用SSH失败,无法判断自检状态!"
            if not self.ssh:  # 若ssh未登陆过则登陆
                if not self.SSH():
                    return False, "SSH启用失败,无法判断自检状态!"
            try:
                if self.dict.get("dev_type") == 'IPD':
                    newVersionCheckFlag, newVersionCheckFlagMsg = self.check_device_selfChaeck_finish_newVersion_cmd(
                    )
                    if not newVersionCheckFlag:
                        print(newVersionCheckFlagMsg)
                    elif not newVersionCheckFlagMsg[0]:
                        print(newVersionCheckFlagMsg[2])
                    elif not newVersionCheckFlagMsg[1]:
                        return False, newVersionCheckFlagMsg[2]
                    else:
                        return True, newVersionCheckFlagMsg[2]

                    # 球机设备PT自检
                    ipd_flag = self.wait_for_selfcheck_finish_ipd()
                    if not ipd_flag:
                        msg = f"自检失败:{self.msg}"
                    else:
                        msg = "自检成功!"

                    return ipd_flag, msg
                else:
                    support = self.is_support_ipc_selfptz(1)
                    if support:  # 支持自带云台，则等待90s
                        print(u'ipc自带云台，直接等待90s')
                        time.sleep(90)

                    else:  # 不支持自带云台或无法判断是否支持自带云台，则等待90s
                        print('非自带云台的ipc或无法判断是否支持自带云台，则等待90s')
                        time.sleep(90)
                    print(u'等待结束，可开始其他操作')  # get_pc_time())
                    return True, "自检成功!"
            except Exception as e:
                print(traceback.format_exc())
                return False, f'判断云台自检是否完成时出现异常:{str(e)}!'
        else:
            if self.dict.get("dev_type") == 'IPD':
                time.sleep(30)
                isMoveFlag = True
                for i in range(12):
                    pos_1 = self.get_pos_by_isapi()
                    time.sleep(10)
                    pos_2 = self.get_pos_by_isapi()
                    if str(pos_1) == str(pos_2):
                        print(u"自检完成后10秒内PTZ信息未发生变化，判断自检完成")
                        isMoveFlag = False
                        break
                    else:
                        print(u'等待10s,ptz位置有变化，继续等待。。。')

                if isMoveFlag:
                    return False, "自检失败,设备PT一直在转动!"
                return True, "自检成功!"
            else:
                print("IPC默认等待45秒")
                time.sleep(45)
                return True, "自检成功!"


    # API-集成测试重启
    def integ_reboot_device(self, wait_selfcheck: bool=True) -> None:
        '''
        判断设备重启和自检是否成功
        :params:
            wait_selfcheck: 是否等待自检完成
        :return: bool, str
        '''
        try:
            # ---------------- 需要根据qd挂载服务器判断是否有core文件，线下工具暂不执行该步骤 ---------
            # # 重启设备前检测是否有正在传输的core文件_检测方案对接人-李会炯
            # print("重启设备前检测是否有正在传输的core文件")
            # self.check_coredump_status()
            # --------------------------------------------------------------------------------

            # 重启设备
            rebootFlag, rebootMsg = self.reboot_device()
            if not rebootFlag:
                # if self.msg:
                return False, rebootMsg
                # else:
                #     return False, "设备重启操作失败!"

            print("工具判断到设备重启成功!")

            # 自检
            if wait_selfcheck:
                selfcheckFlag, selfcheckMsg = self.integ_wait_for_selfcheck_finish(
                )

                if not selfcheckFlag:
                    if "ptz仍一直在变化" in selfcheckMsg:
                        pass
                    else:
                        time.sleep(10)
                        selfcheckFlag, selfcheckMsg = self.integ_wait_for_selfcheck_finish(
                        )
                        if not selfcheckFlag:
                            return False, f"设备重启成功,但是:{selfcheckMsg}!"

                # 兼容重载云台设备PT自检后需要等待一段时间再开始机芯自检
                if self.dict.get("dev_model"):
                    if "DYH" in self.dict["dev_model"]:
                        print("该设备为重载云台设备，PT自检完成后等待40s再判断设备是否还在运动，完成机芯自检")
                        time.sleep(40)

                if self.dict["dev_type"] == 'IPD':
                    isMoveFlag = True
                    for i in range(12):
                        pos_1 = self.get_pos_by_isapi()
                        time.sleep(15)
                        pos_2 = self.get_pos_by_isapi()
                        if str(pos_1) == str(pos_2):
                            print(u"自检完成后15秒内PTZ信息未发生变化，判断自检完成")
                            isMoveFlag = False
                            break
                        else:
                            print(u'等待15s,ptz位置有变化，继续等待。。。')

                    if isMoveFlag:
                        return False, "设备重启成功,但是自检失败,设备一直在转动!"

                if self.dict.get("dev_model"):
                    if "DYH" in self.dict["dev_model"]:
                        print("该设备为重载云台设备，PT自检完成后等待20s再判断设备是否还在运动，完成机芯自检")
                        time.sleep(20)

                return True, "设备重启成功且自检成功!"
            return True, f"设备重启成功!"
        except Exception as e:
            print(traceback.print_exc())
            return False, f"设备重启出现异常:{str(e)}!"

    def atClient_relogin(self) -> bool:
        '''
        依次重登陆SDK、ISAPI、SSH(若之前未登陆过ssh则不登陆，若登陆过，则再登陆sdk成功后，先启用ssh，再登陆ssh)
        :param
        :return
            bool 是否执行成功
        '''
        print('----atClient_relogin----')
        # 先注销SDK
        if self.sdk:
            try:
                self.sdk.logout()
                self.sdk = None
            except Exception as e:
                print(traceback.format_exc())
                print(('PyErr: %s' % (str(e)), e))

            # SDK重连
            for i in range(3):  # 登录失败则重试
                try:
                    # self.sdk = self.SDK(ssh_enable_try=False)
                    sdk = LIB_HIKSDK.LIB_HIKSDK(self.ip, self.username, self.password, self.sdk_port,
                                                          ssh_enable_try=False)

                except Exception as e:
                    print(traceback.format_exc())
                    print(HikSdkStruct.ErrorCode[sdk.lastErr])
                    if i == 2:
                        msg = f"设备SDK登录失败(用户名={self.username}，密码={self.password}，端口号={str(self.sdk_port)})出现异常:{str(e)}!"
                        self.sdk = None
                        sdk = None
                        raise Exception(msg)
                if not (sdk and sdk.isInitOK):
                    if i == 2:
                        msg = '设备SDK登录失败(用户名=%s，密码=%s，端口号=%s), 原因：%s!' % (
                            self.username, self.password, str(self.sdk_port),
                            HikSdkStruct.ErrorCode[self.sdk.lastErr])
                        self.sdk = None
                        sdk = None
                        raise Exception(msg)
                    else:
                        time.sleep(5)
                        print('重试sdk登陆')
                else:
                    print('SDK重登陆成功')
                    self.sdk = sdk
                    break
                self.sdk = None

        # ISAPI重连
        print('检查isapi登陆')
        for i in range(3):
            self.ISAPI()
            if not self.isapi:
                if i == 2:
                    msg = f"设备ISAPI登录失败(用户名={self.username}，密码={self.password}，端口号={str(self.isapi_port)})!"
                    raise Exception(msg)
                else:
                    print('重试')
                    time.sleep(5)
                    continue
            else:
                print('ISAPI重登陆成功')
                break

        # 注销SSH
        if self.ssh:
            # ssh_need_login = True
            print('之前登录过ssh,本次需要验证重登陆是否成功')
            try:
                self.ssh.close()
                self.ssh = None
            except Exception as e:
                print(traceback.format_exc())
                print(('PyErr: %s' % (str(e)), e))
            print('验证ssh重登陆')
            # 先启用ssh
            for ii in range(10):
                try:
                    self.sdk.netsdk_ssh_enable()
                    print('ssh启用成功')
                    break
                except Exception as e:
                    print('ssh_enable fail:', str(e))
                    if ii == 10:
                        msg = '启用ssh失败，无法登陆ssh'
                        raise Exception(msg)
                print('try again...')
                time.sleep(10)
            # 登陆ssh
            self.SSH()
            if self.ssh is not None: # 之前登录过ssh，且现在ssh和isapi、sdk都登陆成功，则退出循环
                print('ssh重登陆成功，,故return True')
                return True
            else:
                return False
        else:
            # 之前未登录过ssh，且现在ISAPI、SDK登陆成功，则退出循环
            print('SDK和isapi重登陆成功(ssh之前没登陆过，本次也不验证登陆),故return True')
            return True

    ############### 网络相关 #####################
    def check_WirelessDial_enabled(self) -> [bool, object]:
        '''
        检查无线拨号连接状态
        :params
        :return
            1.协议执行成功
                True, 是否支持无线拨号
            2.协议执行失败
                False, 报错信息
        '''
        print('---check_WirelessDial_enabled----')
        try:
            ret = self.isapi.get("/ISAPI/System/Network/WirelessDial/Interfaces/1/dialstatus")
            print(ret)
            if '>VALID</UIMInfo>' in ret and '>connected</Dialstat>' in ret:
                return True, PY_RUN_CORRECT
            else:
                msg = '无线拨号未连接或不支持'
                print(msg)
                return True, PY_RUN_NA

        except Exception as e:
            print(traceback.format_exc())
            msg = f'获取无线拨号配置失败:{e}'
            print(msg)
            return False, msg

    def set_dev_soc_route(self) -> [bool, str]:
        '''
        通过同网段修改设备SOC路由,主要用于无线拨号设备重启后修改路由，使有线网络能访问设备
        '''
        print('---set_dev_soc_route---')
        if 'needSetSocRoute' in self.dict and self.dict['needSetSocRoute']:
            # ---------------- 暂不支持修改路由操作 -----------------------------------
            # # 设备开启了无线拨号，或者之前没有检查过是否开了无线拨号，需要去尝试修改路由
            # return self.run_same_net_case(self.ip, Password=self.dict["Password"],
            #                               func_name='general_set_dev_soc_route')
            # -----------------------------------------------------------------------
            return False, f"判断到设备开启了无线拨号, 重启后通过有线网络可能搜不到设备！"
        else:
            msg = '设备不支持无线拨号或未开启无线拨号，所以不用修改路由'
            return True, msg


    def _get_pc_time(self):
        cur_time = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        print(cur_time)
        return cur_time

    ############### PTZ相关 #####################
    # API
    def get_pos_by_isapi(self,channel=1) -> dict:
        """
        通过isapi获取ptz信息
        参数:
            channel: 通道号
        返回值:
            若支持ptz则返回{'pan':azimuth,'tilt':elevation,'zoom':absoluteZoom}
            若不支持，则返回{'pan':0.0,'tilt':0.0,'zoom':0.0}
        """
        ret = self.isapi.get('/ISAPI/PTZCtrl/channels/%s/status' % str(channel))
        root = etree.XML(str(ret).encode('utf-8'))
        if '</absoluteZoom>' in str(ret):
            # print float(root.xpath("//*[local-name()='elevation']")[0].text)
            # print float(root.xpath("//*[local-name()='elevation']")[0].text)/10.0
            elevation = '%0.1f' % (float(root.xpath("//*[local-name()='elevation']")[0].text)/10.0)
            azimuth = '%0.1f' % (float(root.xpath("//*[local-name()='azimuth']")[0].text)/10.0)
            absoluteZoom= '%0.1f' % (float(root.xpath("//*[local-name()='absoluteZoom']")[0].text)/10.0)
            # if absoluteZoom!=0.0:
            #     # elevation = root.xpath("//*[local-name()='elevation']")[0].text
            #     # azimuth = root.xpath("//*[local-name()='azimuth']")[0].text
            #     # absoluteZoom= root.xpath("//*[local-name()='absoluteZoom']")[0].text
            pos_dict = {'pan':azimuth,'tilt':elevation,'zoom':absoluteZoom}
            print(f'get pos={pos_dict}')
            return pos_dict
            # else:
            #     print(ret)
            #     print('获取到的ptz位置为0')
            #     return None
        else:
            print(ret)
            print('获取不到ptz位置')
            pos_dict = {'pan':0.0,'tilt':0.0,'zoom':0.0}
            return pos_dict

    def ptz_status_judge(self,
                         move_channel: None,
                         judge_move: bool=True,
                         return_type: str='list') -> (bool, list):
        '''
        ptz_status
        :param move_channel:设备用到
        :param judge_move:判断设备是否停止运动
        :param return_type:返回类型 list: [1,2,3]; dict: {'pan':1, 'tilt: 2, 'zoom': 3}
        :return [True/False, [p, t, z]]
        '''
        try:
            if not move_channel:
                move_channel = 1
            statusUrl = f'/ISAPI/PTZCtrl/channels/{move_channel}/status'
            ret = self.isapi.isapi_get(statusUrl,
                                       path=[
                                           './/AbsoluteHigh/azimuth',
                                           './/AbsoluteHigh/elevation',
                                           './/AbsoluteHigh/absoluteZoom'
                                       ],
                                       type=["value", "value", "value"])
            if not ret['success']:
                msg = f"设备通道{move_channel}获取位置配置协议执行失败:{ret['msg']}!"
                return False, msg
            p_pos = ret['data'][0][0]
            t_pos = ret['data'][1][0]
            z_pos = ret['data'][2][0]

            # 判断设备是否停止运动
            if judge_move:
                stop_flag = False
                for i in range(10):
                    time.sleep(1)
                    next_flag, next_ptz = self.ptz_status_judge(move_channel=move_channel,
                                                                judge_move=False)
                    if not next_flag:
                        return False, next_ptz
                    if p_pos != next_ptz[0] or t_pos != next_ptz[1] \
                            or z_pos != next_ptz[2]:
                        p_pos, t_pos, z_pos = next_ptz
                    else:
                        stop_flag = True
                        break

                if not stop_flag:
                    return False, "设备运动了20s仍处于运动状态,请检查设备是否存在问题!"

            return True, [p_pos, t_pos, z_pos] if return_type == 'list' else {
                'pan': p_pos,
                'tilt': t_pos,
                'zoom': z_pos
            }
        except Exception as e:
            msg = f"判断ptz位置配置出现异常:{e}"
            return False, msg

    # API
    def ptz_absolute_move(self, channel: int=1, direction='Z',
                          loc_p: int=0, loc_t: int=0, loc_z: int=0,
                          time_wait: int=10) -> (bool, str):
        '''
        运动到指定位置
        :param
            :channel 设备通道
            :direction P/T/Z direction
            :loc_p P  absolute location
            :loc_t T absolute location
            :loc_z Z absolute location
            :time_wait wait seconds
        :return [bool, msg]
        '''
        try:
            # 获取初始位置
            next_flag, next_ptz = self.ptz_status_judge(move_channel=channel,
                                                        judge_move=False)
            if not next_flag:
                return False, f"设备获取初始位置信息失败!"
            def_P, def_T, def_Z = next_ptz

            direction_dict = {'P':0, 'T':1, 'Z':2}
            loc_var_dict = {'P': loc_p, 'T': loc_t, 'Z': loc_z}
            if direction == 'P':
                data = f"""<?xml version="1.0" encoding="UTF-8"?>
                            <PTZData version="2.0" xmlns="http://www.hikvision.com/ver20/XMLSchema">
                                <AbsoluteHigh>
                                    <elevation>{def_P}</elevation>
                                    <azimuth>{loc_p}</azimuth>
                                    <absoluteZoom>{def_Z}</absoluteZoom>
                                </AbsoluteHigh>
                            </PTZData>"""
                # data = re.sub('<azimuth>.*</azimuth>',f'<azimuth>{loc_p}</azimuth>', data)
            elif direction == 'T':
                data = f"""<?xml version="1.0" encoding="UTF-8"?>
                            <PTZData version="2.0" xmlns="http://www.hikvision.com/ver20/XMLSchema">
                                <AbsoluteHigh>
                                    <elevation>{loc_t}</elevation>
                                    <azimuth>{def_P}</azimuth>
                                    <absoluteZoom>{def_Z}</absoluteZoom>
                                </AbsoluteHigh>
                            </PTZData>"""
                # data = re.sub('<elevation>.*</elevation>', f'<elevation>{loc_t}</elevation>', data)
            elif direction == 'Z':
                data = f"""<?xml version="1.0" encoding="UTF-8"?>
                            <PTZData version="2.0" xmlns="http://www.hikvision.com/ver20/XMLSchema">
                                <AbsoluteHigh>
                                    <elevation>{def_T}</elevation>
                                    <azimuth>{def_P}</azimuth>
                                    <absoluteZoom>{loc_z}</absoluteZoom>
                                </AbsoluteHigh>
                            </PTZData>"""
                # data = re.sub('<absoluteZoom>.*</absoluteZoom>', f'<absoluteZoom>{loc_z}</absoluteZoom>', data)
            elif direction == 'PTZ':
                data = f"""<?xml version="1.0" encoding="UTF-8"?>
                            <PTZData version="2.0" xmlns="http://www.hikvision.com/ver20/XMLSchema">
                                <AbsoluteHigh>
                                    <elevation>{loc_t}</elevation>
                                    <azimuth>{loc_p}</azimuth>
                                    <absoluteZoom>{loc_z}</absoluteZoom>
                                </AbsoluteHigh>
                            </PTZData>"""
                # data = re.sub('<azimuth>.*</azimuth>', f'<azimuth>{loc_p}</azimuth>', data)
                # data = re.sub('<elevation>.*</elevation>', f'<elevation>{loc_t}</elevation>', data)
                # data = re.sub('<absoluteZoom>.*</absoluteZoom>', f'<absoluteZoom>{loc_z}</absoluteZoom>', data)

            # 1.运动到指定位置
            absoluteUrl = f'/ISAPI/PTZCtrl/channels/{channel}/absolute'
            ret = self.isapi.put(absoluteUrl, data)
            if 'OK' not in ret:
                return False, f'设备在{direction}方向运动到位置{loc_var_dict[direction]}协议执行失败!'

            # 2.位置判断
            time.sleep(time_wait)
            status_flag, status_msg = self.ptz_status_judge(move_channel=channel, judge_move=True)
            if not status_flag:
                return False, status_msg

            after_pos = status_msg if direction =='PTZ' else status_msg[direction_dict[direction]]
            loc = [str(loc_p), str(loc_t), str(loc_z)] if direction == 'PTZ' else str(loc_var_dict[direction])
            if loc != after_pos:
                return False, f"设备{direction}方向运动到{str(loc)}位置失效，实际位置为:{str(after_pos)}!"
            return True, f"设备{direction}方向运动到{str(loc)}执行成功!"

        except Exception as e:
            msg = f"运动到指定位置出现异常!"
            return False, msg