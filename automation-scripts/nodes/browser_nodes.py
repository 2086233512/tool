#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
浏览器操作节点
"""

import sys
import os
from base_node import BaseNode

# 添加父目录到路径，以便导入 browser_auto
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from browser_auto import BrowserAuto
    BrowserAutomation = BrowserAuto
except ImportError:
    print("警告: 无法导入 browser_auto 模块，浏览器功能将不可用")
    BrowserAutomation = None


class OpenBrowserNode(BaseNode):
    """打开浏览器节点"""
    
    def __init__(self):
        super().__init__("open_browser", "打开浏览器", "browser")
    
    def execute(self) -> bool:
        if BrowserAutomation is None:
            self.error_message = "浏览器自动化模块未找到"
            return False
        
        try:
            url = self.get_param("url", "https://www.baidu.com")
            browser_type = self.get_param("browser_type", "chrome")
            headless = self.get_param("headless", False)
            
            # BrowserAuto的构造函数参数是 (headless, browser)
            self.browser = BrowserAutomation(headless=headless, browser=browser_type)
            self.browser.start()
            self.browser.open(url)
            
            self.set_output("browser", self.browser)
            self.set_output("current_url", url)
            
            return True
        except Exception as e:
            self.error_message = str(e)
            return False


class NavigateToNode(BaseNode):
    """导航到 URL 节点"""
    
    def __init__(self):
        super().__init__("navigate_to", "导航到 URL", "browser")
    
    def execute(self) -> bool:
        try:
            url = self.get_param("url", "https://www.baidu.com")
            
            # 这里应该从上下文获取浏览器实例
            # 为了简化演示，我们直接创建一个新的浏览器实例
            if BrowserAutomation is None:
                self.error_message = "浏览器自动化模块未找到"
                return False
            
            browser = BrowserAutomation()
            browser.start()
            browser.open(url)
            
            self.set_output("current_url", url)
            return True
        except Exception as e:
            self.error_message = str(e)
            return False


class ClickElementNode(BaseNode):
    """点击元素节点"""
    
    def __init__(self):
        super().__init__("click_element", "点击元素", "browser")
    
    def execute(self) -> bool:
        try:
            selector = self.get_param("selector", "")
            selector_type = self.get_param("selector_type", "xpath")
            
            # 这里简化处理，实际应该从上下文获取浏览器
            print(f"点击元素: {selector_type}={selector}")
            return True
        except Exception as e:
            self.error_message = str(e)
            return False


class InputTextNode(BaseNode):
    """输入文本节点"""
    
    def __init__(self):
        super().__init__("input_text", "输入文本", "browser")
    
    def execute(self) -> bool:
        try:
            selector = self.get_param("selector", "")
            text = self.get_param("text", "")
            selector_type = self.get_param("selector_type", "xpath")
            
            print(f"在元素 {selector_type}={selector} 中输入: {text}")
            return True
        except Exception as e:
            self.error_message = str(e)
            return False


class CloseBrowserNode(BaseNode):
    """关闭浏览器节点"""
    
    def __init__(self):
        super().__init__("close_browser", "关闭浏览器", "browser")
    
    def execute(self) -> bool:
        try:
            print("关闭浏览器")
            return True
        except Exception as e:
            self.error_message = str(e)
            return False


# 节点注册表
BROWSER_NODES = {
    "open_browser": OpenBrowserNode,
    "navigate_to": NavigateToNode,
    "click_element": ClickElementNode,
    "input_text": InputTextNode,
    "close_browser": CloseBrowserNode
}
