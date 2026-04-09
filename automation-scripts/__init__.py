"""
自动化工具包
============
提供鼠标键盘、浏览器、Excel、定时任务、文件整理等自动化功能

使用示例:
    from automation-scripts import MouseController, BrowserAuto, ExcelHelper

    # 鼠标控制
    mouse = MouseController()
    mouse.move_to(500, 500)
    mouse.click()

    # 浏览器自动化
    browser = BrowserAuto()
    browser.search_baidu("Python教程")

    # Excel操作
    excel = ExcelHelper("data.xlsx")
    excel.create_sample_data()
"""

from .mouse_controller import MouseController
from .browser_auto import BrowserAuto
from .excel_helper import ExcelHelper
from .task_scheduler import TaskScheduler
from .file_organizer import FileOrganizerTool

__version__ = "1.0.0"
__all__ = [
    "MouseController",
    "BrowserAuto",
    "ExcelHelper",
    "TaskScheduler",
    "FileOrganizerTool",
]
