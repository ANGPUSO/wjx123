#!/usr/bin/env python3.8
# -*- encoding:utf-8 -*-
# ---
# @Software: PyCharm
# @File: informationWindow.py
# @Author: Zhixing.Tu
# @Institution: Hikvision, China
# @Time: 2024/4/2
# ---
import sys

from PyQt6.QtWidgets import QMainWindow, QApplication
from PyQt6.QtCore import Qt

from UI.information_UI import Ui_informationWindow


class InformationWindow(QMainWindow, Ui_informationWindow):
    def __init__(self, title, message):
        super().__init__()
        self.setupUi(self)
        # 禁止最大化
        self.setFixedSize(self.width(), self.height())

        self.setWindowTitle(title)

        self.setWindowFlags(self.windowFlags() & ~Qt.WindowType.WindowCloseButtonHint)  # 移除关闭按钮

        self.setFixedSize(300, 100)  # 可以设置固定的大小，防止用户改变窗口大小

        self.showMessageLabel.setText(message)


if __name__ == '__main__':
    app = QApplication(sys.argv)

    window = InformationWindow("提示窗口", "这是一个提示信息")
    window.show()
    sys.exit(app.exec_())
