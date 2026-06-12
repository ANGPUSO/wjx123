# -*- coding: utf-8 -*-
"""
@Auth ： Fanghe.Lin
@File ：queueUtil.py
@IDE ：PyCharm
@Time ： 2024/11/26 11:42
@Institution: Hikvision, China
"""
import queue
from multiprocessing import Queue
msg_queue = Queue(maxsize=100)
status_queue = Queue(maxsize=100)

# msg_queue = queue.Queue(maxsize=100)
# status_queue = queue.Queue(maxsize=100)
