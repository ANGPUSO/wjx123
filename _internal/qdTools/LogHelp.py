# -*- coding: utf-8 -*-
"""
@Auth ： Fanghe.Lin
@File ：LogHelp.py
@IDE ：PyCharm
@Time ： 2024/8/23 15:12
@Institution: Hikvision, China
"""

import os, sys, logging, threading
from logging.handlers import RotatingFileHandler
# from datetime import datetime
# from pytz import timezone
# from elasticsearch import Elasticsearch

class Logger(object):
    def __init__(self, path, name='log.txt', user='', dev='', host='', max_bytes=100*1024*1024, backup_count=30):
        self.logger = logging.getLogger(__name__)
        self.logger.setLevel(level=logging.DEBUG)
        formatter = logging.Formatter("%(asctime)s %(levelname)s %(message)s", "%Y-%m-%d %H:%M:%S")

        if not os.path.exists(path):
            os.makedirs(path)
        log_file = os.path.join(path, name)
        handler = RotatingFileHandler(
            log_file,
            maxBytes=max_bytes,
            backupCount=backup_count,
            encoding='utf-8'
        )
        handler.setLevel(logging.DEBUG)
        handler.setFormatter(formatter)

        console = logging.StreamHandler()
        console.setLevel(logging.DEBUG)
        console.setFormatter(formatter)

        self.logger.addHandler(handler)
        self.logger.addHandler(console)

        self.doc = {
            "user": user,
            "device": dev,
            "host": host,
            "source": "python",
        }
        self.lock = threading.Lock()

    def write(self, message):
        message = message.strip()
        if message:
            log_file = str(os.path.basename(sys._getframe().f_back.f_code.co_filename))
            log_func = str(sys._getframe().f_back.f_code.co_name)
            log_line = str(sys._getframe().f_back.f_lineno)
            total_line_msg = f'{log_line[-18:-3]:>15} - {log_func[-25:]:>25} - {log_line:>5} - {message}'.encode().decode("utf-8")
            self.logger.debug(total_line_msg)

    def flush(self):
        pass

    # 关闭已经定向的文件
    def _closeFile(self):
        for handler in self.logger.handlers[:]:
            self.logger.removeHandler(handler)
            handler.close()