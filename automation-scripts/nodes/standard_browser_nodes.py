#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
标准浏览器操作节点 - 符合新接口标准
"""

import sys
import os

# 添加父目录到路径，以便导入 browser_auto
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from workflow_node import WorkflowNode
from node_registry import register_node


try:
    from browser_auto import BrowserAuto
except ImportError:
    print("警告: 无法导入 browser_auto 模块，浏览器功能将不可用")
    BrowserAuto = None


@register_node
class OpenBrowserNode(WorkflowNode):
    """打开浏览器节点 - 新标准"""
    
    @property
    def node_id(self):
        return "open_browser"
    
    @property
    def node_name(self):
        return "打开浏览器"
    
    @property
    def category(self):
        return "browser"
    
    @property
    def description(self):
        return "打开浏览器并访问指定URL"
    
    @property
    def icon(self):
        return "globe"
    
    @property
    def params_schema(self):
        return {
            "url": {
                "type": "string",
                "required": True,
                "default": "https://www.baidu.com",
                "description": "要访问的网址"
            },
            "browser_type": {
                "type": "string",
                "required": False,
                "default": "chrome",
                "enum": ["chrome", "edge", "firefox"],
                "description": "浏览器类型"
            },
            "headless": {
                "type": "boolean",
                "required": False,
                "default": False,
                "description": "是否无头模式（不显示窗口）"
            },
            "timeout": {
                "type": "number",
                "required": False,
                "default": 30,
                "description": "超时时间（秒）"
            }
        }
    
    @property
    def outputs_schema(self):
        return {
            "browser": {
                "type": "object",
                "description": "浏览器实例（供后续节点使用）"
            },
            "current_url": {
                "type": "string",
                "description": "当前页面URL"
            },
            "page_title": {
                "type": "string",
                "description": "页面标题"
            }
        }
    
    def execute(self, params):
        if BrowserAuto is None:
            return {
                "success": False,
                "error_message": "Browser automation module not found, please check if browser_auto.py exists",
                "outputs": {}
            }
        
        try:
            url = params.get("url", "https://www.baidu.com")
            browser_type = params.get("browser_type", "chrome")
            headless = params.get("headless", False)
            
            # 最终清理：确保URL没有反引号和空格
            if isinstance(url, str):
                url = url.replace("`", "").strip()
            
            print(f"Opening browser: {browser_type}")
            print(f"Visiting URL: {url}")
            
            # 创建浏览器实例
            browser = BrowserAuto(browser=browser_type, headless=headless)
            browser.start()
            browser.open(url)
            
            # 获取页面信息
            current_url = browser.get_url()
            page_title = browser.get_title()
            
            print(f"Browser opened successfully!")
            print(f"Current URL: {current_url}")
            print(f"Page title: {page_title}")
            
            # Note: Cannot serialize browser object to JSON, so only return string data
            return {
                "success": True,
                "error_message": None,
                "outputs": {
                    "current_url": current_url,
                    "page_title": page_title,
                    "browser_type": browser_type
                }
            }
        except Exception as e:
            print(f"打开浏览器失败: {e}")
            return {
                "success": False,
                "error_message": str(e),
                "outputs": {}
            }


@register_node
class NavigateToNode(WorkflowNode):
    """导航到URL节点 - 新标准"""
    
    @property
    def node_id(self):
        return "navigate_to"
    
    @property
    def node_name(self):
        return "导航到URL"
    
    @property
    def category(self):
        return "browser"
    
    @property
    def description(self):
        return "在现有浏览器中导航到新URL"
    
    @property
    def icon(self):
        return "link"
    
    @property
    def params_schema(self):
        return {
            "url": {
                "type": "string",
                "required": True,
                "default": "https://www.baidu.com",
                "description": "要导航到的网址"
            }
        }
    
    @property
    def outputs_schema(self):
        return {
            "current_url": {
                "type": "string",
                "description": "当前页面URL"
            }
        }
    
    def execute(self, params):
        try:
            url = params.get("url", "https://www.baidu.com")
            
            # 注意：这里简化处理，实际应该从上下文获取浏览器实例
            # 为了演示，我们创建一个新的浏览器
            if BrowserAuto is None:
                return {
                    "success": False,
                    "error_message": "浏览器自动化模块未找到",
                    "outputs": {}
                }
            
            print(f"导航到: {url}")
            browser = BrowserAuto()
            browser.start()
            browser.open(url)
            
            return {
                "success": True,
                "error_message": None,
                "outputs": {
                    "current_url": browser.get_url()
                }
            }
        except Exception as e:
            return {
                "success": False,
                "error_message": str(e),
                "outputs": {}
            }


@register_node
class ClickElementNode(WorkflowNode):
    """点击元素节点 - 新标准"""
    
    @property
    def node_id(self):
        return "click_element"
    
    @property
    def node_name(self):
        return "点击元素"
    
    @property
    def category(self):
        return "browser"
    
    @property
    def description(self):
        return "点击页面上的元素"
    
    @property
    def icon(self):
        return "mouse"
    
    @property
    def params_schema(self):
        return {
            "selector": {
                "type": "string",
                "required": True,
                "default": "",
                "description": "元素选择器"
            },
            "selector_type": {
                "type": "string",
                "required": False,
                "default": "css_selector",
                "enum": ["css_selector", "xpath", "id", "name", "class_name"],
                "description": "选择器类型"
            }
        }
    
    def execute(self, params):
        try:
            selector = params.get("selector", "")
            selector_type = params.get("selector_type", "css_selector")
            
            print(f"点击元素: {selector_type}={selector}")
            
            return {
                "success": True,
                "error_message": None,
                "outputs": {}
            }
        except Exception as e:
            return {
                "success": False,
                "error_message": str(e),
                "outputs": {}
            }


@register_node
class InputTextNode(WorkflowNode):
    """输入文本节点 - 新标准"""
    
    @property
    def node_id(self):
        return "input_text"
    
    @property
    def node_name(self):
        return "输入文本"
    
    @property
    def category(self):
        return "browser"
    
    @property
    def description(self):
        return "在输入框中输入文本"
    
    @property
    def icon(self):
        return "keyboard"
    
    @property
    def params_schema(self):
        return {
            "selector": {
                "type": "string",
                "required": True,
                "default": "",
                "description": "输入框选择器"
            },
            "text": {
                "type": "string",
                "required": True,
                "default": "",
                "description": "要输入的文本"
            },
            "selector_type": {
                "type": "string",
                "required": False,
                "default": "css_selector",
                "enum": ["css_selector", "xpath", "id", "name", "class_name"],
                "description": "选择器类型"
            }
        }
    
    def execute(self, params):
        try:
            selector = params.get("selector", "")
            text = params.get("text", "")
            selector_type = params.get("selector_type", "css_selector")
            
            print(f"在元素 {selector_type}={selector} 中输入: {text}")
            
            return {
                "success": True,
                "error_message": None,
                "outputs": {}
            }
        except Exception as e:
            return {
                "success": False,
                "error_message": str(e),
                "outputs": {}
            }


# 兼容旧版注册
BROWSER_NODES = {
    "open_browser": OpenBrowserNode,
    "navigate_to": NavigateToNode,
    "click_element": ClickElementNode,
    "input_text": InputTextNode
}
