# -*- coding: utf-8 -*-
"""
@Auth ： Fanghe.Lin
@File ：LIB_ISAPI.py
@IDE ：PyCharm
@Time ： 2024/2/23 15:58
@Institution: Hikvision, China
"""

# -*- coding: utf-8 -*-
import requests
import datetime
from requests.auth import HTTPDigestAuth
from lxml import etree

from requests.auth import AuthBase
from qdTools.utils.PY_RUN_DEF import global_variable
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


def SHA256(str):
    sha256 = hashlib.sha256()
    sha256.update(str.encode('utf-8'))
    return sha256.hexdigest()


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


class LIB_ISAPI:
    def __init__(self, ip, username, password, port=80):
        print(
            f'ip={ip}, username={username}, password={password}, port={port}')
        self.IsLogin = False  # 是否登录成功
        self.login_msg = ''  # 登录失败时的错误信息
        self.status_code = 0
        try:
            self.ip = ip
            self.username = username
            self.password = password
            self.port = port
            self.session = requests.Session()
            self.session.auth = MyHTTPDigestAuth(self.username, self.password)

            page = self.session.get('http://' + self.ip +
                                    f':{port}/ISAPI/System/deviceInfo',
                                    timeout=10,
                                    verify=False)
            self.IsLogin = page.ok
            self.content = None
        except Exception as e:
            print(traceback.format_exc())
            self.login_msg = "LIB_ISAPI init fail：" + str(e)
            print(("***WRIN*** LIB_ISAPI init fail：" + str(e)))
        if self.IsLogin:
            print("LIB_ISAPI init success!")
        else:
            print("LIB_ISAPI init fail!")
        print(f'IsLogin={self.IsLogin}')

    def isJson(self, jsonStr):
        try:
            dic = json.loads(jsonStr)
            return True
        except Exception as e:
            print(str(e))
            return False

    def get(self, path, file_path=None, timeout=30, data=None, auth=None, **kwargs):
        if 'https://' in path or 'http://' in path:
            url = path
        else:
            url = 'http://' + self.ip + path
        content = None
        isResSuc = 'F'
        logfilepath = global_variable.LOGRESFILEPATH
        get_time = str(datetime.datetime.now())[:19]
        for i in range(3):
            try:
                get_time = str(datetime.datetime.now())[:19]
                print('ISAPI [GET %s]' % (url))
                content = self.session.get(url,
                                           timeout=timeout,
                                           verify=False,
                                           data=data, auth=auth)
                self.content = content
                self.status_code = content.status_code
                if "configurationData" not in url:
                    print(f"[Response {content.text}]")
                elif "<subStatusCode>" in content.text:
                    print(f"[Response {content.text}]")
                else:
                    print("[Response fileBytes]")
                ##判断是否为能力接口
                if not self.isJson(content.text):
                    if 'capabilities' in url:
                        if '<statusCode>' not in content.text and 'Access Error' not in content.text:
                            isResSuc = 'P'
                            break
                        elif 'notSupport' in content.text or 'invalidOperation' in content.text or 'Access Error' in content.text:
                            isResSuc = 'NA'
                            break
                        else:
                            continue
                    elif "/ISAPI/System/Network/WirelessDial/Interfaces/1/dialstatus" in url and 'notSupport' in content.text:
                        isResSuc = 'NA'
                        break
                    elif "/ISAPI/System/Network/PPPoE/1" in url and 'notSupport' in content.text:
                        isResSuc = 'NA'
                        break
                    elif "/ISAPI/System/upgradeStatus" in url:
                        if '</upgrading>' in content.text:
                            isResSuc = "P"
                        else:
                            isResSuc = "F"
                        break
                    else:
                        if '<statusCode>' not in content.text and 'Access Error' not in content.text:
                            isResSuc = 'P'
                            break
                        elif path[:24] == "/ISAPI/PTZCtrl/channels/" and path[
                                -8:] == "/lockPTZ" and (
                                    "notSupport" in content.text
                                    or "invalidOperation" in content.text):
                            isResSuc = 'NA'
                            break
                else:
                    if 'capabilities' in url:
                        if 'statusCode' not in content.text and 'Access Error' not in content.text:
                            isResSuc = 'P'
                            break
                        elif 'notSupport' in content.text or 'invalidOperation' in content.text or 'Access Error' in content.text:
                            isResSuc = 'NA'
                            break
                        else:
                            continue
                    else:
                        if 'statusCode' not in content.text and 'Access Error' not in content.text:
                            isResSuc = 'P'
                            break
            except Exception as e:
                if i == 2:
                    print(traceback.format_exc())
                    if 'timed out' in str(e).lower() or 'timeout' in str(
                            e).lower():
                        msg = f'ISAPI [GET {url}]操作超时'
                    elif 'Failed to establish a new connection' in str(e):
                        msg = f'ISAPI [GET {url}]连接失败'
                    else:
                        msg = f'ISAPI [GET {url}]操作失败{e}'

                    #组装报文
                    resdic = {
                        "httpType": "GET",  #请求方式
                        "URL": url,  #请求链接
                        "Status": isResSuc,  #请求结果状态
                        "responseData": msg,  #设备响应信息
                        "putDataType": "",  #下发数据类型
                        "putData": None,  #下发数据
                        "time": get_time  #下发时间
                    }
                    # import json
                    start_time = time.time()
                    if logfilepath != None:
                        logfilepath.append(resdic)
                        # with open(logfilepath,"a+") as f:
                        #     f.writelines(json.dumps(resdic))
                        #     f.writelines("\n")
                        #     f.close()
                    print(time.time() - start_time)
                    raise Exception(msg)
            print("url %s try again more time %d" % (url, i))
            time.sleep(1)
        if "configurationData" not in url:
            getData = content.text
        elif "<subStatusCode>" in content.text:
            getData = content.text
        else:
            getData = "fileBytes"
        #组装报文
        resdic = {
            "httpType": "GET",  #请求方式
            "URL": url,  #请求链接
            "Status": isResSuc,  #请求结果状态
            "responseData": getData,  #设备响应信息
            "putDataType": "",  #下发数据类型
            "putData": None,  #下发数据
            "time": get_time  #下发时间
        }
        # import json
        # print(resdic)
        # print(json.dumps(resdic).replace('\\"','"'))
        if logfilepath != None:
            logfilepath.append(resdic)
            # with open(logfilepath,"a+") as f:
            #     f.writelines(json.dumps(resdic))
            #     f.writelines("\n")
            #     f.close()
        if file_path is not None:
            file_content = content.content
            with open(file_path, 'wb') as f:
                f.write(file_content)
        # print('ISAPI [GET %s]\r\n[Response %s]' % (url,content.text))
        return content.text

    def get_stream(self, path, timeout=30, **kwargs):
        url = 'http://' + self.ip + path
        print('ISAPI [GET %s]' % (url))
        content = None
        for i in range(3):
            try:
                content = self.session.get(url,
                                           timeout=timeout,
                                           verify=False,
                                           stream=True)
                self.content = content
                self.status_code = content.status_code
                break
            except Exception as e:
                if i == 2:
                    print(traceback.format_exc())
                    if 'timed out' in str(e).lower() or 'timeout' in str(
                            e).lower():
                        msg = f'ISAPI [GET {url}]操作超时'
                    elif 'Failed to establish a new connection' in str(e):
                        msg = f'ISAPI [GET {url}]连接失败'
                    else:
                        msg = f'ISAPI [GET {url}]操作失败{e}'
                    raise Exception(msg)
                else:
                    time.sleep(1)
        return content

    def post(self,
             path,
             data=None,
             timeout=30,
             stream=False,
             isRetJudgeFlag=True,
             **kwargs):
        if 'https://' in path or 'http://' in path:
            url = path
        else:
            url = 'http://' + self.ip + path
        # print('ISAPI [POST %s]' % (url))
        postData = None
        logfilepath = global_variable.LOGRESFILEPATH
        content = None
        isResSuc = 'F'
        get_time = str(datetime.datetime.now())[:19]
        for i in range(3):
            try:
                get_time = str(datetime.datetime.now())[:19]
                if not data:
                    print('ISAPI [POST %s]\r\n[PostData None]' % (url))
                    postData = None
                else:
                    if not type(b"\x00") == type(data):
                        print('ISAPI [POST %s]\r\n[PostData %s]' % (url, data))
                        if "\n" in data:
                            postData = data.replace("\n", "")
                        else:
                            postData = data
                    elif b'xmlns="http://www.hikvision.com/ver20/XMLSchema"' in data or b'<?xml version="1.0" encoding="UTF-8"?>' in data:
                        print(
                            f'ISAPI [POST {url}]\r\n[PostData {data.decode()}]'
                        )
                        postData = data.decode()
                    else:
                        try:
                            json.loads(data)
                            print(f'ISAPI [POST {url}]\r\n[PostData {data}]')
                            postData = data
                        except Exception as e:
                            print(
                                'ISAPI [POST %s]\r\n[PostData is fileBytes]' %
                                (url))
                            postData = 'fileBytes'
                if type(data) == type(''):
                    DATA = data.encode()
                else:
                    DATA = data
                content = self.session.post(url,
                                            DATA,
                                            timeout=timeout,
                                            verify=False,
                                            stream=stream)
                self.content = content
                self.status_code = content.status_code
                if stream:
                    return content
                print('ISAPI [POST %s]\r\n[Response %s]' % (url, content.text))
                if isRetJudgeFlag:
                    if self.isJson(content.text):
                        JsonData = json.loads(content.text)
                        if JsonData.get('statusCode', '') == 1 or JsonData.get(
                                'statusCode', ''
                        ) == 7 or 'ok' in content.text or 'OK' in content.text or JsonData.get(
                                "errorCode", "") == 0:
                            isResSuc = 'P'
                            break
                    else:
                        if '<statusCode>1</statusCode>' in content.text or '<statusCode>7</statusCode>' in content.text or 'ok' in content.text or 'OK' in content.text or '<errorCode>0</errorCode>' in content.text or '</reboot>' in content.text or '<responseStatus>true</responseStatus>' in content.text:
                            isResSuc = 'P'
                            break
                        elif "VCAResource/test" in url:
                            isResSuc = 'P'
                            break
                else:
                    if self.status_code == 200:
                        isResSuc = 'P'
                        break

            except Exception as e:
                if i == 2:
                    print(traceback.format_exc())
                    if 'timed out' in str(e).lower() or 'timeout' in str(
                            e).lower():
                        msg = f'ISAPI [POST {url}]操作超时'
                    elif 'Failed to establish a new connection' in str(e):
                        msg = f'ISAPI [POST {url}]连接失败'
                    else:
                        msg = f'ISAPI [POST {url}]操作失败{e}'
                    #组装报文
                    resdic = {
                        "httpType": "POST",  #请求方式
                        "URL": url,  #请求链接
                        "Status": isResSuc,  #请求结果状态
                        "responseData": msg,  #设备响应信息
                        "putDataType": "XML/JSON",  #下发数据类型
                        "putData": postData,  #下发数据
                        "time": get_time  #下发时间
                    }
                    # import json
                    if logfilepath != None:
                        logfilepath.append(resdic)
                        # with open(logfilepath,"a+") as f:
                        #     f.writelines(json.dumps(resdic))
                        #     f.writelines("\n")
                        #     f.close()
                    raise Exception(msg)
            print("url %s try again more time %d" % (url, i))
            time.sleep(1)

        #组装报文
        resdic = {
            "httpType": "POST",  #请求方式
            "URL": url,  #请求链接
            "Status": isResSuc,  #请求结果状态
            "responseData": content.text,  #设备响应信息
            "putDataType": "XML/JSON",  #下发数据类型
            "putData": postData,  #下发数据 .decode("utf-8").replace("\n","")
            "time": get_time  #下发时间
        }
        # import json
        # print(json.dumps(resdic).replace('\\',''))
        if logfilepath != None:
            logfilepath.append(resdic)
            # with open(logfilepath,"a+") as f:
            #     f.writelines(json.dumps(resdic))
            #     f.writelines("\n")
            #     f.close()
        return content.text

    def post_file(self,
                  path,
                  data,
                  filename,
                  filepath,
                  timeout=30,
                  binary_key='importImage',
                  **kwargs):  #发送Data和File的混合数据
        '''将filepath对应的文件上传
        '''
        url = 'http://' + self.ip + path
        print('ISAPI [POST FILE %s]' % (url))
        content = None
        if type(data) == type(''):
            data = data.encode()
        for i in range(3):
            try:
                content = self.session.post(url,
                                            data,
                                            timeout=timeout,
                                            verify=False)
                self.content = content
                self.status_code = content.status_code
                break
            except Exception as e:
                if i == 2:
                    print(traceback.format_exc())
                    if 'timed out' in str(e).lower() or 'timeout' in str(
                            e).lower():
                        msg = f'ISAPI [POST {url}]操作超时'
                    elif 'Failed to establish a new connection' in str(e):
                        msg = f'ISAPI [POST {url}]连接失败'
                    else:
                        msg = f'ISAPI [POST {url}]操作失败{e}'
                    raise Exception(msg)
                else:
                    time.sleep(1)

        data[binary_key] = (filename, open(filepath, 'rb').read())
        encode_data = urllib3.encode_multipart_formdata(data)
        data = encode_data[0]
        content.headers['Content-Type'] = encode_data[1]
        content = self.session.post(url,
                                    data,
                                    headers=content.headers,
                                    timeout=timeout,
                                    verify=False)
        return content.text

    def post_file_by_url(self,
                         path,
                         data,
                         filename,
                         file_url,
                         timeout=30,
                         binary_key='importImage',
                         **kwargs):  # 发送Data和File的混合数据
        '''将file_url对应的文件上传
        '''
        url = 'http://' + self.ip + path
        print('ISAPI [POST FILE %s]' % (url))
        resp = requests.get(file_url)
        file_content = resp.content
        content = None
        for i in range(3):
            try:
                content = self.session.post(url,
                                            data,
                                            timeout=timeout,
                                            verify=False)
                self.content = content
                break
            except Exception as e:
                if i == 2:
                    if 'timed out' in str(e) or 'timeout' in str(e):
                        msg = f'ISAPI [POST {url}]操作超时'
                        raise Exception(msg)
                    else:
                        raise Exception(e)
                else:
                    time.sleep(1)
        print('data=', data)
        data[binary_key] = (filename, file_content)
        # data['importImage'] = (filename, file_content)
        encode_data = urllib3.encode_multipart_formdata(data)
        data = encode_data[0]
        content.headers['Content-Type'] = encode_data[1]
        content = self.session.post(url,
                                    data,
                                    headers=content.headers,
                                    timeout=timeout,
                                    verify=False)
        self.status_code = content.status_code
        return content.text

    def put(self, path, data=None, timeout=60, ResponseCode=False, auth=None, **kwargs):
        if 'http://' in path or 'https://' in path:
            url = path
        else:
            url = 'http://' + self.ip + path
        putData = None
        # self.pathList
        logfilepath = global_variable.LOGRESFILEPATH
        # print('ISAPI [PUT %s]' % (url))
        content = None
        isResSuc = 'F'
        # content = self.session.put(url, data, timeout=timeout, verify=False)
        get_time = str(datetime.datetime.now())[:19]
        for i in range(3):
            try:
                get_time = str(datetime.datetime.now())[:19]
                if not data:
                    print('ISAPI [PUT %s]\r\n[PutData None]' % (url))
                    putData = None
                else:
                    if not type(b"\x00") == type(data):
                        print('ISAPI [PUT %s]\r\n[PutData %s]' % (url, data))
                        if "\n" in data:
                            putData = data.replace("\n", "")
                        else:
                            putData = data
                    elif b'xmlns="http://www.hikvision.com/ver20/XMLSchema"' in data or b'<?xml version="1.0" encoding="UTF-8"?>' in data:
                        print(
                            f'ISAPI [PUT {url}]\r\n[PutData {data.decode()}]')
                        putData = data.decode()
                    else:
                        try:
                            json.loads(data)
                            print(f'ISAPI [PUT {url}]\r\n[PutData {data}]')
                            putData = data
                        except Exception as e:
                            print('ISAPI [PUT %s]\r\n[PutData is fileBytes]' %
                                  (url))
                            putData = 'fileBytes'
                        # print(data)
                if type(data) == type(''):
                    DATA = data.encode()
                else:
                    DATA = data
                content = self.session.put(url,
                                           DATA,
                                           timeout=timeout,
                                           verify=False,
                                           auth=auth)
                self.content = content
                self.status_code = content.status_code
                print('ISAPI [PUT %s]\r\n[Response %s]' % (url, content.text))
                ##判断报文格式是否为json字符串
                if self.isJson(content.text):
                    JsonData = json.loads(content.text)
                    if JsonData.get('statusCode', '') == 1 or JsonData.get(
                            'statusCode', '') == 7:
                        isResSuc = 'P'
                        break
                else:
                    if '<statusCode>1</statusCode>' in content.text or '<statusCode>7</statusCode>' in content.text:
                        isResSuc = 'P'
                        break
                    elif "/ISAPI/System/updateFirmware" in url:
                        break
            except Exception as e:
                if i == 2 or "/ISAPI/System/updateFirmware" in url:
                    print(traceback.format_exc())
                    if 'timed out' in str(e).lower() or 'timeout' in str(
                            e).lower():
                        msg = f'ISAPI [PUT {url}]操作超时'
                    elif 'Failed to establish a new connection' in str(e):
                        msg = f'ISAPI [PUT {url}]连接失败'
                    else:
                        msg = f'ISAPI [PUT {url}]操作失败{str(e)}'
                    #组装报文
                    resdic = {
                        "httpType": "PUT",  #请求方式
                        "URL": url,  #请求链接
                        "Status": isResSuc,  #请求结果状态
                        "responseData": msg,  #设备响应信息
                        "putDataType": "XML/JSON",  #下发数据类型
                        "putData": putData,  #下发数据
                        "time": get_time  #下发时间
                    }
                    # import json
                    if logfilepath != None:
                        logfilepath.append(resdic)
                        # with open(logfilepath,"a+") as f:
                        #     f.writelines(json.dumps(resdic))
                        #     f.writelines("\n")
                        #     f.close()
                    raise Exception(msg)
            print("url %s try again more time %d" % (url, i))
            time.sleep(1)
        # print('ISAPI [PUT %s]\r\n[Response %s]' % (url,content.text))
        #组装报文
        resdic = {
            "httpType": "PUT",  #请求方式
            "URL": url,  #请求链接
            "Status": isResSuc,  #请求结果状态
            "responseData": content.text,  #设备响应信息
            "putDataType": "XML/JSON",  #下发数据类型
            "putData": putData,  #下发数据 .decode("utf-8").replace("\n","")
            "time": get_time  #下发时间
        }
        # import json
        # print(resdic)
        # print(json.dumps(resdic))
        # print(json.dumps(resdic).replace('\\"','"'))
        if logfilepath != None:
            logfilepath.append(resdic)
            # with open(logfilepath,"a+") as f:
            #     f.writelines(json.dumps(resdic))
            #     f.writelines("\n")
            #     f.close()

        if ResponseCode:
            return content.status_code
        elif content.text != "":
            return content.text
        else:
            return content.status_code

    def putforUpgrade(self, path, data=None, timeout=(10,1800), ResponseCode=False, auth=None, **kwargs):
        if 'http://' in path or 'https://' in path:
            url = path
        else:
            url = 'http://' + self.ip + path
        putData = None
        # self.pathList
        logfilepath = global_variable.LOGRESFILEPATH
        # print('ISAPI [PUT %s]' % (url))
        content = None
        isResSuc = 'F'
        # content = self.session.put(url, data, timeout=timeout, verify=False)
        get_time = str(datetime.datetime.now())[:19]
        for i in range(3):
            try:
                get_time = str(datetime.datetime.now())[:19]
                if not data:
                    print('ISAPI [PUT %s]\r\n[PutData None]' % (url))
                    putData = None
                else:
                    if not type(b"\x00") == type(data):
                        print('ISAPI [PUT %s]\r\n[PutData %s]' % (url, data))
                        if "\n" in data:
                            putData = data.replace("\n", "")
                        else:
                            putData = data
                    elif b'xmlns="http://www.hikvision.com/ver20/XMLSchema"' in data or b'<?xml version="1.0" encoding="UTF-8"?>' in data:
                        print(
                            f'ISAPI [PUT {url}]\r\n[PutData {data.decode()}]')
                        putData = data.decode()
                    else:
                        try:
                            json.loads(data)
                            print(f'ISAPI [PUT {url}]\r\n[PutData {data}]')
                            putData = data
                        except Exception as e:
                            print('ISAPI [PUT %s]\r\n[PutData is fileBytes]' %
                                  (url))
                            putData = 'fileBytes'
                        # print(data)
                if type(data) == type(''):
                    DATA = data.encode()
                else:
                    DATA = data
                content = self.session.put(url,
                                           DATA,
                                           timeout=timeout,
                                           verify=False,
                                           auth=auth)
                self.content = content
                self.status_code = content.status_code
                print('ISAPI [PUT %s]\r\n[Response %s]' % (url, content.text))
                ##判断报文格式是否为json字符串
                if self.isJson(content.text):
                    JsonData = json.loads(content.text)
                    if JsonData.get('statusCode', '') == 1 or JsonData.get(
                            'statusCode', '') == 7:
                        isResSuc = 'P'
                        break
                else:
                    if '<statusCode>1</statusCode>' in content.text or '<statusCode>7</statusCode>' in content.text:
                        isResSuc = 'P'
                        break
                    elif "/ISAPI/System/updateFirmware" in url:
                        break
            except Exception as e:
                if i == 2 or "/ISAPI/System/updateFirmware" in url:
                    print(traceback.format_exc())
                    if 'timed out' in str(e).lower() or 'timeout' in str(
                            e).lower():
                        msg = f'ISAPI [PUT {url}]操作超时'
                    elif 'Failed to establish a new connection' in str(e):
                        msg = f'ISAPI [PUT {url}]连接失败'
                    else:
                        msg = f'ISAPI [PUT {url}]操作失败{str(e)}'
                    #组装报文
                    resdic = {
                        "httpType": "PUT",  #请求方式
                        "URL": url,  #请求链接
                        "Status": isResSuc,  #请求结果状态
                        "responseData": msg,  #设备响应信息
                        "putDataType": "XML/JSON",  #下发数据类型
                        "putData": putData,  #下发数据
                        "time": get_time  #下发时间
                    }
                    # import json
                    if logfilepath != None:
                        logfilepath.append(resdic)
                        # with open(logfilepath,"a+") as f:
                        #     f.writelines(json.dumps(resdic))
                        #     f.writelines("\n")
                        #     f.close()
                    raise Exception(msg)
            print("url %s try again more time %d" % (url, i))
            time.sleep(1)
        # print('ISAPI [PUT %s]\r\n[Response %s]' % (url,content.text))
        #组装报文
        resdic = {
            "httpType": "PUT",  #请求方式
            "URL": url,  #请求链接
            "Status": isResSuc,  #请求结果状态
            "responseData": content.text,  #设备响应信息
            "putDataType": "XML/JSON",  #下发数据类型
            "putData": putData,  #下发数据 .decode("utf-8").replace("\n","")
            "time": get_time  #下发时间
        }
        # import json
        # print(resdic)
        # print(json.dumps(resdic))
        # print(json.dumps(resdic).replace('\\"','"'))
        if logfilepath != None:
            logfilepath.append(resdic)
            # with open(logfilepath,"a+") as f:
            #     f.writelines(json.dumps(resdic))
            #     f.writelines("\n")
            #     f.close()

        if ResponseCode:
            return content.status_code
        elif content.text != "":
            return content.text
        else:
            return content.status_code


    def put_file(self,
                 path,
                 filepath,
                 timeout=None,
                 ResponseCode=False,
                 **kwargs):
        '''
        上传文件（流式上传）
         参数：
            path：uri
            filepath: 文件路径
            timeout： 请求超时时间
            ResponseCode: 是否返回响应码
        '''
        if 'https://' in path or 'http://' in path:
            url = path
        else:
            url = 'http://' + self.ip + path
        print('ISAPI [PUT %s]' % (url))

        content = None
        # content = self.session.put(url, data, timeout=timeout, verify=False)
        try_times = 5
        for i in range(try_times):
            try:
                t1 = time.time()
                with open(filepath, 'rb') as f:
                    content = self.session.put(url,
                                               data=f,
                                               timeout=timeout,
                                               verify=False)
                self.content = content
                self.status_code = content.status_code
                t2 = time.time()
                print(f'this loop consum_time = {t2-t1}')
                break
            except Exception as e:
                print(traceback.format_exc())
                t2 = time.time()
                print(f'this loop consum_time = {t2-t1}')
                if i == try_times - 1:
                    print(traceback.format_exc())
                    if 'timed out' in str(e).lower() or 'timeout' in str(
                            e).lower():
                        msg = f'ISAPI [PUT {url}]操作超时'
                    elif 'Failed to establish a new connection' in str(e):
                        msg = f'ISAPI [PUT {url}]连接失败'
                    else:
                        msg = f'ISAPI [PUT {url}]操作失败{e}'
                    raise Exception(msg)
                else:
                    time.sleep(1)
                    print('try again...')
        if ResponseCode:
            return content.status_code
        else:
            return content.text

    def delete(self, path, timeout=30, data=None, **kwargs):
        url = 'http://' + self.ip + path
        logfilepath = global_variable.LOGRESFILEPATH
        content = None
        isResSuc = 'F'
        get_time = str(datetime.datetime.now())[:19]
        for i in range(3):
            try:
                get_time = str(datetime.datetime.now())[:19]
                print('ISAPI [DELETE %s]' % (url))
                if type(data) == dict:
                    content = self.session.delete(url,
                                                  timeout=timeout,
                                                  verify=False,
                                                  data=json.dumps(data))
                elif data == None:
                    content = self.session.delete(url,
                                                  timeout=timeout,
                                                  verify=False)
                else:
                    content = self.session.delete(url,
                                                  timeout=timeout,
                                                  verify=False,
                                                  data=data)

                self.content = content
                self.status_code = content.status_code
                print(f"[Reponse {content.text}]")
                ##判断报文格式是否为json字符串
                if self.isJson(content.text):
                    JsonData = json.loads(content.text)
                    if JsonData.get('statusCode', '') == 1 or JsonData.get(
                            'statusCode', '') == 7:
                        isResSuc = 'P'
                        break
                else:
                    if '<statusCode>1</statusCode>' in content.text or '<statusCode>7</statusCode>' in content.text:
                        isResSuc = 'P'
                        break
                    elif "faceLibInitializing" in content.text:
                        isResSuc = 'P'
                        break
            except Exception as e:
                if i == 2:
                    print(traceback.format_exc())
                    if 'timed out' in str(e).lower() or 'timeout' in str(
                            e).lower():
                        msg = f'ISAPI [DELETE {url}]操作超时'
                    elif 'Failed to establish a new connection' in str(e):
                        msg = f'ISAPI [DELETE {url}]连接失败'
                    else:
                        msg = f'ISAPI [DELETE {url}]操作失败{e}'
                    #组装报文
                    resdic = {
                        "httpType": "DELETE",  #请求方式
                        "URL": url,  #请求链接
                        "Status": isResSuc,  #请求结果状态
                        "responseData": msg,  #设备响应信息
                        "putDataType": "XML/JSON",  #下发数据类型
                        "putData": None,  #下发数据
                        "time": get_time  #下发时间
                    }
                    # import json
                    if logfilepath != None:
                        logfilepath.append(resdic)
                        # with open(logfilepath,"a+") as f:
                        #     f.writelines(json.dumps(resdic))
                        #     f.writelines("\n")
                        #     f.close()
                    raise Exception(msg)
            print("url %s try again more time %d" % (url, i))
            time.sleep(1)
        #组装报文
        resdic = {
            "httpType": "DELETE",  #请求方式
            "URL": url,  #请求链接
            "Status": isResSuc,  #请求结果状态
            "responseData": content.text,  #设备响应信息
            "putDataType": "XML/JSON",  #下发数据类型
            "putData": None,  #下发数据 .decode("utf-8").replace("\n","")
            "time": get_time  #下发时间
        }
        # import json
        # print(resdic)
        # print(json.dumps(resdic))
        # print(json.dumps(resdic).replace('\\"','"'))
        if logfilepath != None:
            logfilepath.append(resdic)
            # with open(logfilepath,"a+") as f:
            #     f.writelines(json.dumps(resdic))
            #     f.writelines("\n")
            #     f.close()
        return content.text

    def get_by_xpath(self, path, xpath):
        """
        :param path: ISAPI URL
        :param xpath: str or list ,xpath为标准格式
        :return: str or dict
        :example: get_by_xpath('/ISAPI/Smart/LineDetection/1', 'aa/bb/cc')
        """
        content = self.get(path)
        print("ISAPI [get_by_xpath get %s]\r\n[Response %s]" % (path, content))
        if 'Access Error: 401 -- Unauthorized' in str(content):
            raise Exception('GET %s fail: Access Error: 401 -- Unauthorized' %
                            path)
        if str(content) == '' or content is None:
            raise Exception('response of GET %s is null! ' % path)
        try:
            content_xml = etree.XML(str(content).encode('utf-8'))
        except Exception as e:
            print('get_by_xpath first content= ', content)
            raise Exception(e)
        if isinstance(xpath, str):
            elements = content_xml.xpath(xpath)
            if len(elements) == 0:
                print(f'response: {content}')
                raise Exception('not find element by xpath %s! ' % xpath)
            else:
                return elements[0]
        if isinstance(xpath, list):
            dict = {}
            for item_xpath in xpath:
                elements = content_xml.xpath(item_xpath)
                if len(elements) == 0:
                    print(f'response: {content}')
                    raise Exception('not find element by xpath %s! ' % xpath)
                else:
                    value = elements[0]
                    dict[item_xpath] = value
            return dict

    def set_by_xpath(self, path, xpath, value, timeout=30, index=0, auth = None):
        """
        :param path: ISAPI URL
        :param xpath: str or list ,xpath为标准格式，修改节点内容定位到路径
        :return: str or dict
        :example: set_by_xpath('/ISAPI/Smart/LineDetection/1', 'aa/bb/cc', 'true')
        """
        content = self.get(path, auth=auth)
        print("ISAPI [set_by_xpath get %s]\r\n[Response %s]" % (path, content))

        if 'Access Error: 401 -- Unauthorized' in str(content):
            raise Exception('GET %s fail: Access Error: 401 -- Unauthorized' %
                            path)
        if str(content) == '' or content is None:
            raise Exception('response of GET %s is null! ' % path)
        try:
            content_xml = etree.XML(str(content).encode('utf-8'))
        except Exception as e:
            print('set_by_xpath first get content= ', content)
            raise Exception(e)
        if isinstance(xpath, str):
            elements = content_xml.xpath(xpath)
            if len(elements) == 0:
                print(f'response: {content}')
                raise Exception('xpath=' + xpath +
                                " is not in the response of 'GET %s'" % path)
            else:
                content_xml.xpath(xpath)[index].text = str(value)
        if isinstance(xpath, list):
            for item_xpath in xpath:
                if len(content_xml.xpath(item_xpath)) == 0:
                    print(f'response: {content}')
                    raise Exception('xpath=' + item_xpath +
                                    " is not in the response of 'GET %s'" %
                                    path)
                content_xml.xpath(item_xpath)[index].text = str(
                    value[xpath.index(item_xpath)])
        # print(etree.tostring(content_xml).decode("utf-8","ignore"))
        return self.put(path,
                        etree.tostring(content_xml).decode("utf-8", "ignore"),
                        timeout,auth=auth)

    def get_pwd(self):
        url = f"/ISAPI/Security/sessionLogin/capabilities?username={self.username}&random=39656791"
        page = self.get(url)
        if 'Invalid Operation' in page:
            self.IsLogin = True
            print('isapi login success')
        else:

            if len(re.findall(r'<sessionID>(.*?)</sessionID>', page)) == 0:
                print('the response page=', page)
                raise Exception(
                    'ISAPI Connection Failure! the response of [%s] is not contain "sessionID"'
                    % url)
            sessionID = re.findall(r'<sessionID>(.*?)</sessionID>', page)[0]
            challenge = re.findall(r'<challenge>(.*?)</challenge>', page)[0]
            iterations = re.findall(r'<iterations>(.*?)</iterations>', page)[0]

            #isIrreversible = re.findall(r'<isIrreversible>(.*?)</isIrreversible>', page)[0]
            #salt = re.findall(r'<salt>(.*?)</salt>', page)[0]
            isIrreversible = ''
            Irreversible = re.findall(
                r'<isIrreversible>(.*?)</isIrreversible>', page)
            if Irreversible:
                isIrreversible = Irreversible[0]
            salt = []
            s = re.findall(r'<salt>(.*?)</salt>', page)
            if s:
                salt = s[0]
            if bool(isIrreversible):
                pwd = SHA256(self.username + salt + self.password)
                self.first_pwd = pwd
        return self.first_pwd

    def isapi_get(self, url, data=None, path=[], type=[], attrib=[], print_respone=False, auth=None):
        """
            实现ISAPI-GET操作,并获取指定路径的节点内容或属性值
            输入参数：
                url: 通过ISAPI get操作的URL
                data：通过ISAPI get操作的数据
                path：查询路径，以列表传入，路径格式由//、/以及节点名称组成（其中//为相对路径，/为绝对路径）
                type: 查询类型，包含element, value, attrib，分别代表节点、值、属性，以列表传入
                attrib：属性名，当查询类型为属性时，需传入属性名，以列表传入
            输出参数：
                {
                    'success':True/False,
                    'msg':'',
                    'data':[]
                }
                其中：
                    success为True时, data为各path对应的值或属性等，[path1查询结果，path2查询结果……]
                    success为False时, msg为错误信息
                举例：
                # xml（一） 所有节点获取成功
                url = '/ISAPI/ContentMgmt/channels/%s/cloudStorage/1' % self.dict['Chan']
                path_list = ["//V2.0/enabled","//V2.0/ipAddress","//V2.0/port"]
                type_list = ['value','value','value']
                ret = self.isapi_get(url, path=path_list, type=type_list)
                if ret['success']:
                    ret_data = ret['data']
                else:
                    self.msg = ret['msg']
                    self.result = PY_RUN_NT
                    return False
                enable = ret_data[0][0]
                ipAddress = ret_data[1][0]
                port = ret_data[2][0]

                # xml（二）部分节点获取成功
                返回{'success': False, 'msg': '//SupplementLight//mode节点不存在', 'data': ['//SupplementLight//mode节点不存在', ['close,auto,open']]}

                # json
                cap_url = f'/ISAPI/Intelligent/channels/{channel}/mixedTargetDetection/capturePicOverlap/capabilities?format=json'
                ret = self.isapi_get(cap_url,path=['MixedTargetCapturePicOverlapCap/itemType/@opt','MixedTargetCapturePicOverlapCap/targetAttribute/@opt'],type=['value','value'])
                if not ret['success']:
                    self.msg = f'通道{channel}不支持混合目标检测的图片字符叠加项能力'
                    print(self.msg)
                    self.result = PY_RUN_NA
                    return False
                itemType_opt = ret['data'][0].split(',')
                targetAttribute_opt = ret['data'][1].split(',')
        """

        if auth is not None:
            ret = self.get(url, data, auth=auth)
        else:
            ret = self.get(url, data)
        if print_respone:
            print(ret)
        return self.http_data_get(ret, path, type, attrib)

    def http_data_get(self, data=None, path_list=[], type_list=[], attrib_list=[]):
        """
        实现xml或json数据的节点相关内容获取操作
        输入参数：
            data：要处理的xml或json数据
            path_list：查询路径，以列表传入
            type_list: 查询类型，包含element, value, attrib，分别代表节点、值、属性，以列表传入
            attrib_list：属性名，当查询类型为属性时，需传入属性名，以列表传入
        输出参数：
            {
                'success':True/False,
                'msg':'',
                'data':[]
            }
            其中：
            success为True时, data为各path对应的值或属性等（若对应节点不存在，则为该节点不存在的报错信息），[path1查询结果，path2查询结果……]
            success为False时, msg为错误信息, 只要有一个节点不存在，结果就是False
                如：data = '{"key1":1,"key2":2,"key3":3,"key4":4}'
                    ret = self.http_data_get(data,['//key1','//key5'])
                    返回ret为{'success': False, 'msg': '//key5节点内容为空！', 'data': [[1], '//key5节点内容为空！']}
        """
        ret = {
            'success': True,
            'msg': '',
            'data': []
        }
        if not isinstance(path_list, list):
            ret['success'] = False
            ret['msg'] = '参数path_list必须为列表'
            return ret
        if not isinstance(type_list, list):
            ret['success'] = False
            ret['msg'] = '参数type_list必须为列表'
            return ret
        if not isinstance(attrib_list, list):
            ret['success'] = False
            ret['msg'] = '参数attrib_list必须为列表'
            return ret
        flag = True  # 返回结果
        result_list = []  # 返回内容
        error = []
        xml_ret = self._isapi_is_xml(data)
        if xml_ret is not None:
            # 处理XML
            error_code = xml_ret.xpath(".//*[local-name()='subStatusCode']")
            if error_code:
                print(data)
                ret['success'] = False
                ret['msg'] = u"获取内容出错:%s！" % (error_code[0].text)
                return ret

            if not path_list:
                ret['data'] = data
                return ret

            for index, path_item in enumerate(path_list):
                xml_path = re.sub(r'/([^/][\w\.]*)', r"/*[local-name()='\1']", path_item)
                # print(u"xpath路径:" + xml_path)
                result = xml_ret.xpath(xml_path)
                # print(result)
                print(f'type_list[{index}]={type_list[index]}')
                if not result:
                    result_list.append(u"%s节点不存在" % path_item)
                    error.append("%s节点不存在" % path_item)
                    flag = False
                elif type_list[index] == "element":
                    result_list.append(result)
                elif type_list[index] == "value":
                    # print('value')
                    value = []
                    for one in result:
                        if one.text:  # 节点内容非空
                            value.append(one.text)
                        else:  # 节点内容为空时返回空字符串
                            value.append('')
                    result_list.append(value)
                elif type_list[index] == "attrib":
                    result_list.append([one.attrib.get(attrib_list[index]) for one in result])
                else:
                    print(data)
                    raise Exception(f'传入的参数type_list中存在不支持的值{type_list[index]}')
        else:
            json_ret = self._isapi_is_json(data)
            if not json_ret:
                ret = {
                    'success': False,
                    'msg': u"返回内容不是XML/JSON格式！",
                    'data': []
                }
                return ret
            else:
                for path_item in path_list:
                    print("json路径:" + path_item)
                    json_temp = json_ret
                    path_json = path_item.split("/")
                    while "" in path_json:
                        path_json.remove("")
                    for item in path_json:
                        if isinstance(json_temp, list):
                            try:
                                json_temp = json_temp[int(item)]
                            except Exception as e:
                                print(str(e))
                                error.append(str(e))
                                flag = False
                                break
                        elif isinstance(json_temp, dict):
                            json_temp = json_temp.get(item)
                        else:
                            flag = False
                            break
                        if json_temp is None:
                            flag = False
                            break
                    if json_temp is None:
                        result_list.append(u"%s节点内容为空！" % path_item)
                        error.append(u"%s节点内容为空！" % path_item)
                    else:
                        result_list.append(json_temp)
        if not flag:
            print(data)
        if not flag:
            print(data)
        ret['success'] = flag
        ret['msg'] = ','.join(error)
        ret['data'] = result_list
        print(f'ret={ret}')
        return ret

    def get_subStatusCode(self, data=""):
        """获取设备返回报文中的的错误状态码"""
        try:
            # 判断报文的格式
            formatFlag, formatMsg = self.judge_data_format(data)
            if not formatFlag:
                # self.my_print(formatMsg)
                return ""
            if "Access Error: 404 -- Not Found" in data:
                return "该接口执行返回Access Error: 404 -- Not Found"
            if "subStatusCode" not in data:
                return ""

            if formatMsg[0] == 0:
                subStatusCode = formatMsg[1].xpath("//*[local-name()='subStatusCode']")
                return subStatusCode
            elif formatMsg[0] == 1:
                subStatusCode = formatMsg[1].get("subStatusCode")
                return subStatusCode
            else:
                return ""
        except Exception as e:
            # self.my_print(traceback.format_exc())
            # self.my_print(f"获取错误状态码失败:{str(e)}!")
            return ""

    def get_xml_subStatusCode(self,xml_str):
        try:
            root = etree.XML(str(xml_str).encode('utf-8'))
            subStatusCode = root.xpath("//*[local-name()='subStatusCode']")[0].text
            return subStatusCode
        except Exception as e:
            print("get_xml_subStatusCode error",e)
            print(xml_str)
            return ""
    def _isapi_is_json(self, param):
        """
        检查输入参数是否是JSON格式
        """
        if type(param) == dict:
            return param
        try:
            ret_dict = json.loads(param)
        except Exception as e:
            print(e)
            return None
        else:
            return ret_dict

    def _isapi_is_xml(self, param):
        """
        检查输入参数是否是XML格式
        """
        for i in ['gbk','utf-8']:
            try:
                xml_ret = etree.XML(param.encode(i))
                return xml_ret
            except Exception as e:
                print(e)
                if i == 'gbk':
                    continue
                else:
                    print('报错，说明非xml')
                    return None

if __name__ == "__main__":
    # lib = LIB_ISAPI('10.65.95.142', 'admin', 'abcd1234', 8000)
    lib = LIB_ISAPI('192.168.169.155', 'admin', 'abcd1234', 80)
    url = '/ISAPI/Event/capabilities'
    aa = '/home/qianjin6/test_init/intelligenteventtest/pyExe/Data/qianjin6/10.41.203.60/62148bc52d8731fa7f2227f77/data/ET_S_53862549/ET_S_53862547_deviceResDataLog_20220928T150858.log'
    # data = f'''<SecurityQuestion><QuestionList><Question><id>2</id><answer>aa</answer></Question></QuestionList><password>abcd1234</password></SecurityQuestion>'''
    # ret = lib.get(url)
    # print(ret)
    #     data = '''
    #    <PersonInfoExtendList><PersonInfoExtend><id>1</id><enable>true</enable><name>111</name></PersonInfoExtend><PersonInfoExtend><id>2</id><enable>true</enable><name>222</name></PersonInfoExtend><PersonInfoExtend><id>3</id><enable>true</enable><name>333</name></PersonInfoExtend></PersonInfoExtendList>: '''
    #     ret = lib.put('/ISAPI/Intelligent/faceContrast/personInfoExtend?security=1&iv=d1b0c532086ba2ee1854ea079b4476a1',data)
    #     print(ret)

    # data = '{ "searchID":"1", "searchResultPosition": 0, "maxResults": 20 }'
    # ret = lib.post('/ISAPI/System/appPackageUpgrade/logSearch?format=json',data)
    # print(ret)
    data = '<CMSearchDescription><searchID>C965731A-6360-0001-6346-1FA15F009B40</searchID><metaId>log.std-cgi.com</metaId><timeSpanList><timeSpan><startTime>2022-08-10T08:53:54Z</startTime><endTime>2022-08-10T10:53:54Z</endTime></timeSpan></timeSpanList><maxResults>100</maxResults></CMSearchDescription>'
    LogPage = lib.post('/ISAPI/ContentMgmt/logSearch', data)
    print(LogPage)

    # lib = LIB_ISAPI('192.168.200.133', 'admin', 'abcd1234', 8000)
    # upgrade_dav_path = '/home/chenyiru/IntelligentEventTest/pyExe/Data/chenyiru/IPD_H8_CN_STD_5.7.0_210105/digicap.dav'
    # url = 'https://alipicdeco.ys7.com:8089/file/open/down?url=aHR0cDovL3N5c3RlbS10ZXN0LXRlYW0tZGF0YS5vc3MtY24taGFuZ3pob3UuYWxpeXVuY3MuY29tL0lTQVBJX0ZJTEVTL0M3NzcyNDkzOV8xLzIwMjEwMzI5MTEwMzU1NDEzLUM3NzcyNDkzOS0xLTEwMDAwP0V4cGlyZXM9MTYxNjk4OTQyNyZPU1NBY2Nlc3NLZXlJZD1MVEFJNEZya3g4RkEycnVNS1hXS25LengmU2lnbmF0dXJlPXF0ZDFWczIlMkJWd2RmcEtFVVk3eENxaGVoSW5nJTNE&crypt=2&time=2021-03-29T11:03:55&key=362ea4c8a6bf00241ffb46d46f1677e7'
    # lib.get(url,'/home/chenyiru/intelligenteventtest/pyExe/Data/chenyiru/ABC123.jpg')
    # upgrade_dav_path = '/home/chenyiru/digicap.dav'
#     data = '''
# <position3D>
# <StartPoint>
# <positionX>247</positionX>
# <positionY>5</positionY>
# </StartPoint>
# <EndPoint>
# <positionX>255</positionX>
# <positionY>15</positionY>
# </EndPoint>
# </position3D>
#     '''
#     ret = lib.put('/ISAPI/PTZCtrl/channels/1/position3D',data)
#     print(ret)
# ret = lib.put_file('/ISAPI/System/updateFirmware', upgrade_dav_path, timeout=None)
# print('ret=',ret)
# if 'ok' in ret or 'reboot' in ret.lower():
#     ret = lib.put('/ISAPI/System/reboot','')
#     print('ret=',ret)

