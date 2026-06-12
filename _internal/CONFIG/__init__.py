# -*- coding: utf-8 -*-
"""
@Auth ： Fanghe.Lin
@File ：__init__.py.py
@IDE ：PyCharm
@Time ： 2024/10/30 16:36
@Institution: Hikvision, China
"""

import os, sys
from pathlib import Path

FILE = Path(__file__).resolve()
ROOT = os.path.dirname(FILE.parents[0])
# sys.path.append(ROOT)
BASE_PATH = os.getcwd()
if sys.executable.endswith('python.exe'):
    BASE_PATH = ROOT
#     OUTPUT_BASE_PATH = BASE_PATH
# else:
#     OUTPUT_BASE_PATH = BASE_PATH

# BASE_PATH = os.path.dirname(os.path.abspath(sys.argv[0]))
# BASE_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # 调试非主文件单用
print(f"BASE_PATH:{BASE_PATH}")
OUTPUT_BASE_PATH = BASE_PATH

FAKE_VIDEO_LISTENER_SERVER_PORT = 8889

# 原始数据目录
RAW_DATA_PATH = os.path.join(BASE_PATH, "results")
# 测试报告目录
REPORT_PATH = os.path.join(BASE_PATH, "reports")