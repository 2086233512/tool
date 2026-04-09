#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
系统操作节点 - 符合新接口标准
"""

import os
import sys
import subprocess
import time
import platform
from workflow_node import WorkflowNode
from node_registry import register_node


@register_node
class OpenApplicationNode(WorkflowNode):
    """打开应用程序节点"""
    
    @property
    def node_id(self):
        return "system_open_app"
    
    @property
    def node_name(self):
        return "打开应用程序"
    
    @property
    def category(self):
        return "system"
    
    @property
    def description(self):
        return "打开指定的应用程序"
    
    @property
    def icon(self):
        return "🖥️"
    
    @property
    def params_schema(self):
        return {
            "app_path": {
                "type": "string",
                "required": True,
                "default": "",
                "description": "应用程序路径或名称"
            },
            "arguments": {
                "type": "string",
                "required": False,
                "default": "",
                "description": "启动参数"
            },
            "wait_seconds": {
                "type": "number",
                "required": False,
                "default": 3,
                "description": "启动后等待时间（秒）"
            }
        }
    
    def execute(self, params):
        try:
            app_path = params.get("app_path", "")
            arguments = params.get("arguments", "")
            wait_seconds = params.get("wait_seconds", 3)
            
            if not app_path:
                return {
                    "success": False,
                    "error_message": "应用程序路径不能为空",
                    "outputs": {}
                }
            
            system = platform.system()
            
            cmd = []
            if system == "Windows":
                if arguments:
                    cmd = [app_path] + arguments.split()
                else:
                    cmd = [app_path]
            elif system == "Darwin":
                if app_path.endswith(".app"):
                    cmd = ["open", app_path]
                    if arguments:
                        cmd.extend(["--args"] + arguments.split())
                else:
                    cmd = [app_path] + arguments.split()
            else:
                cmd = [app_path] + arguments.split()
            
            print(f"正在打开应用程序: {cmd}")
            
            subprocess.Popen(cmd)
            
            if wait_seconds > 0:
                time.sleep(wait_seconds)
            
            print(f"应用程序已打开: {app_path}")
            
            return {
                "success": True,
                "error_message": None,
                "outputs": {
                    "app_path": app_path,
                    "opened": True
                }
            }
        except Exception as e:
            print(f"打开应用程序失败: {e}")
            return {
                "success": False,
                "error_message": str(e),
                "outputs": {}
            }


@register_node
class RunCommandNode(WorkflowNode):
    """运行命令节点"""
    
    @property
    def node_id(self):
        return "system_run_command"
    
    @property
    def node_name(self):
        return "运行命令"
    
    @property
    def category(self):
        return "system"
    
    @property
    def description(self):
        return "执行系统命令"
    
    @property
    def icon(self):
        return "⚡"
    
    @property
    def params_schema(self):
        return {
            "command": {
                "type": "string",
                "required": True,
                "default": "",
                "description": "要执行的命令"
            },
            "work_dir": {
                "type": "string",
                "required": False,
                "default": "",
                "description": "工作目录"
            },
            "timeout": {
                "type": "number",
                "required": False,
                "default": 300,
                "description": "超时时间（秒）"
            },
            "shell": {
                "type": "boolean",
                "required": False,
                "default": True,
                "description": "是否使用shell执行"
            }
        }
    
    def execute(self, params):
        try:
            command = params.get("command", "")
            work_dir = params.get("work_dir", "")
            timeout = params.get("timeout", 300)
            use_shell = params.get("shell", True)
            
            if not command:
                return {
                    "success": False,
                    "error_message": "命令不能为空",
                    "outputs": {}
                }
            
            print(f"正在执行命令: {command}")
            
            kwargs = {
                "shell": use_shell,
                "stdout": subprocess.PIPE,
                "stderr": subprocess.PIPE,
                "text": True,
                "timeout": timeout
            }
            
            if work_dir:
                kwargs["cwd"] = work_dir
            
            result = subprocess.run(command, **kwargs)
            
            print(f"命令执行完成，退出码: {result.returncode}")
            print(f"标准输出: {result.stdout}")
            if result.stderr:
                print(f"错误输出: {result.stderr}")
            
            return {
                "success": result.returncode == 0,
                "error_message": result.stderr if result.returncode != 0 else None,
                "outputs": {
                    "command": command,
                    "stdout": result.stdout,
                    "stderr": result.stderr,
                    "returncode": result.returncode
                }
            }
        except subprocess.TimeoutExpired as e:
            print(f"命令执行超时: {e}")
            return {
                "success": False,
                "error_message": f"命令执行超时（{timeout}秒）",
                "outputs": {}
            }
        except Exception as e:
            print(f"执行命令失败: {e}")
            return {
                "success": False,
                "error_message": str(e),
                "outputs": {}
            }


@register_node
class WaitNode(WorkflowNode):
    """等待节点"""
    
    @property
    def node_id(self):
        return "system_wait"
    
    @property
    def node_name(self):
        return "等待"
    
    @property
    def category(self):
        return "system"
    
    @property
    def description(self):
        return "等待指定时间"
    
    @property
    def icon(self):
        return "⏱️"
    
    @property
    def params_schema(self):
        return {
            "seconds": {
                "type": "number",
                "required": True,
                "default": 5,
                "min": 0,
                "max": 3600,
                "description": "等待秒数"
            }
        }
    
    def execute(self, params):
        try:
            seconds = params.get("seconds", 5)
            
            print(f"等待 {seconds} 秒...")
            
            time.sleep(seconds)
            
            print(f"等待完成")
            
            return {
                "success": True,
                "error_message": None,
                "outputs": {
                    "waited_seconds": seconds
                }
            }
        except Exception as e:
            print(f"等待失败: {e}")
            return {
                "success": False,
                "error_message": str(e),
                "outputs": {}
            }


@register_node
class GetSystemInfoNode(WorkflowNode):
    """获取系统信息节点"""
    
    @property
    def node_id(self):
        return "system_info"
    
    @property
    def node_name(self):
        return "获取系统信息"
    
    @property
    def category(self):
        return "system"
    
    @property
    def description(self):
        return "获取当前系统信息"
    
    @property
    def icon(self):
        return "💻"
    
    @property
    def params_schema(self):
        return {}
    
    def execute(self, params):
        try:
            system_info = {
                "system": platform.system(),
                "release": platform.release(),
                "version": platform.version(),
                "machine": platform.machine(),
                "processor": platform.processor(),
                "python_version": platform.python_version(),
                "current_directory": os.getcwd(),
                "home_directory": os.path.expanduser("~")
            }
            
            print(f"系统信息: {system_info}")
            
            return {
                "success": True,
                "error_message": None,
                "outputs": system_info
            }
        except Exception as e:
            print(f"获取系统信息失败: {e}")
            return {
                "success": False,
                "error_message": str(e),
                "outputs": {}
            }
