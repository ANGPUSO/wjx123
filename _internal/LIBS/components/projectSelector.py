# -*- coding: utf-8 -*-
"""
@Auth ： Fanghe.Lin
@File ：projectSelector.py
@IDE ：PyCharm
@Time ： 2026/5/26 15:16
@Institution: Hikvision, China
"""
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QComboBox,
                             QLineEdit, QCompleter, QAbstractItemView, QMainWindow)
from PyQt6.QtCore import Qt, QStringListModel, QSortFilterProxyModel, QTimer, pyqtSignal
from PyQt6.QtGui import QValidator
from PyQt6.QtWidgets import QSizePolicy
from PyQt6.QtGui import QFont


class ProjectCompleter(QCompleter):
    """自定义补全器，支持输入新增"""

    def __init__(self, items, parent=None):
        super().__init__(items, parent)
        self.setCaseSensitivity(Qt.CaseSensitivity.CaseInsensitive)  # 忽略大小写
        self.setFilterMode(Qt.MatchFlag.MatchContains)  # 包含匹配
        self.setCompletionMode(QCompleter.CompletionMode.PopupCompletion)  # 弹出式补全


class ProjectLineEdit(QLineEdit):
    """项目名输入框，支持自动补全与新增"""

    def __init__(self, project_list, parent=None):
        super().__init__(parent)
        self.project_list = project_list

        # ===== 设置字体 =====
        font = QFont("Microsoft YaHei", 9)  # 微软雅黑，9号
        self.setFont(font)

        # ===== 设置 SizePolicy =====
        size_policy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.setSizePolicy(size_policy)

        # 创建补全器
        self.completer = ProjectCompleter(project_list, self)
        self.completer.setWidget(self)
        self.completer.popup().setStyleSheet("""
            QAbstractItemView {
                border: 1px solid #c0c0c0;
                background: #ffffff;
                selection-background-color: #e6f3ff;
                selection-color: #000000;
                font-size: 12px;
                min-height: 20px;
            }
        """)

        # 连接信号
        self.textChanged.connect(self._on_text_changed)
        self.returnPressed.connect(self._on_return_pressed)

        # 弹出窗口设置
        self.completer.activated.connect(self._on_item_selected)
        self._skip_next = False

    def _on_text_changed(self, text):
        """文本变化时触发补全"""
        if self._skip_next:
            self._skip_next = False
            return

        if text:
            self.completer.setCompletionPrefix(text)
            if self.completer.completionCount() > 0:
                self.completer.complete()
            else:
                self.completer.popup().hide()
        else:
            self.completer.popup().hide()

    def _on_return_pressed(self):
        """回车键处理：选中或新增"""
        current_text = self.text().strip()
        if not current_text:
            return

        # 检查是否完全匹配已有项目
        if current_text not in self.project_list:
            # 创建新项目
            self.project_list.append(current_text)
            self.completer.model().setStringList(self.project_list)
            self._skip_next = True
            self.setText(current_text)
            # 触发自定义信号
            self.parent().new_project_created.emit(current_text)

    def _on_item_selected(self, text):
        """从下拉菜单选中项目"""
        self.setText(text)
        self._skip_next = True


class ProjectSelector(QWidget):
    """项目选择器主组件，集成下拉菜单功能"""
    # 自定义信号
    new_project_created = pyqtSignal(str)
    project_selected = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)

        # 项目数据（在工具启动时预加载）
        self.project_list = self._load_initial_projects()

        # 创建UI
        self._init_ui()

        # 定时器实现防抖（减少频繁查询）
        self._debounce_timer = QTimer()
        self._debounce_timer.setSingleShot(True)
        self._debounce_timer.timeout.connect(self._perform_search)

    def _init_ui(self):
        """初始化界面"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        # 输入框
        self.line_edit = ProjectLineEdit(self.project_list, self)
        self.line_edit.setPlaceholderText("请输入项目名称（支持模糊搜索）")

        # 关键样式：仿原生下拉效果
        self.line_edit.setStyleSheet("""
            QLineEdit {
                padding: 6px 10px;
                border: 1px solid #d9d9d9;
                border-radius: 4px;
                font-size: 12px;
                min-height: 15px;
            }
            QLineEdit:focus {
                border-color: #1890ff;
                box-shadow: 0 0 0 2px rgba(24,144,255,0.2);
            }
        """)

        layout.addWidget(self.line_edit)

        # 信号转发
        self.line_edit.textChanged.connect(self._on_input_changed)
        self.line_edit.completer.activated.connect(self._on_selected)

    def _load_initial_projects(self):
        """模拟：启动时预加载项目列表（实际替换为API查询）"""
        # 实际场景：调用你的get_all_projectInfo()方法
        return [
            "项目A-智慧园区",
            "项目B-平安城市",
            "项目C-交通管控",
            "项目D-校园监控",
            "项目E-工业质检",
        ]

    def _on_input_changed(self, text):
        """输入变化，启动防抖（300ms）"""
        self._debounce_timer.start(300)

    def _perform_search(self):
        """执行真正的搜索逻辑（可用于扩展远程查询）"""
        text = self.line_edit.text().strip()
        # 默认使用本地补全器已经足够，此处留空
        pass

    def _on_selected(self, text):
        """用户最终选择项目"""
        self.project_selected.emit(text)

    def refresh_project_list(self, new_list):
        """外部更新项目列表（如从API重新获取）"""
        self.project_list.clear()
        self.project_list.extend(new_list)
        self.line_edit.completer.model().setStringList(self.project_list)


class MainWindow(QMainWindow):
    """演示主窗口"""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("项目选择器演示")
        self.setGeometry(300, 300, 400, 200)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout(central_widget)

        # 项目选择器
        self.project_selector = ProjectSelector(self)

        # 连接信号
        self.project_selector.project_selected.connect(self._on_project_selected)
        self.project_selector.new_project_created.connect(self._on_new_project)

        layout.addWidget(self.project_selector)
        layout.addStretch()

    def _on_project_selected(self, project_name):
        print(f"选中项目：{project_name}")

    def _on_new_project(self, project_name):
        print(f"创建新项目：{project_name}")

if __name__ == "__main__":
    import sys
    from PyQt6.QtWidgets import QApplication
    app = QApplication(sys.argv)
    # window = ProjectSelector()
    # window.show()
    # sys.exit(app.exec_())
    
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())