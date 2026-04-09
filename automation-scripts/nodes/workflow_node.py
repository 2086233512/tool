#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
通用工作流节点基类 - 标准接口
所有符合此标准的节点都可以完美接入工作流系统
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
import os
import json


class WorkflowNode(ABC):
    """工作流节点基类 - 标准接口"""
    
    # ---------------- 节点元数据（必须实现） ----------------
    @property
    @abstractmethod
    def node_id(self) -> str:
        """
        节点唯一标识（如：browser_open）
        使用小写字母和下划线，保持唯一
        """
        pass
    
    @property
    @abstractmethod
    def node_name(self) -> str:
        """
        节点显示名称（如：打开浏览器）
        用户友好的名称
        """
        pass
    
    @property
    @abstractmethod
    def category(self) -> str:
        """
        节点分类（如：browser, file, system, excel）
        用于前端分类显示
        """
        pass
    
    # ---------------- 节点元数据（可选实现） ----------------
    @property
    def description(self) -> str:
        """节点描述（可选）"""
        return ""
    
    @property
    def icon(self) -> str:
        """节点图标（可选，使用emoji）"""
        return "📦"
    
    @property
    def version(self) -> str:
        """节点版本（可选）"""
        return "1.0.0"
    
    @property
    def author(self) -> str:
        """节点作者（可选）"""
        return ""
    
    # ---------------- 参数定义（必须实现） ----------------
    @property
    @abstractmethod
    def params_schema(self) -> Dict[str, Any]:
        """
        参数Schema定义（JSON Schema格式）
        
        示例:
        {
            "url": {
                "type": "string",
                "required": True,
                "default": "https://www.baidu.com",
                "description": "要打开的URL"
            },
            "headless": {
                "type": "boolean",
                "required": False,
                "default": False,
                "description": "是否无头模式"
            },
            "timeout": {
                "type": "number",
                "required": False,
                "default": 30,
                "description": "超时时间（秒）"
            }
        }
        
        支持的类型:
        - string: 字符串
        - number: 数字
        - boolean: 布尔值
        - array: 数组
        - object: 对象
        """
        pass
    
    # ---------------- 输出定义（可选实现） ----------------
    @property
    def outputs_schema(self) -> Dict[str, Any]:
        """
        输出Schema定义（可选）
        
        示例:
        {
            "browser": {
                "type": "object",
                "description": "浏览器实例"
            },
            "current_url": {
                "type": "string",
                "description": "当前URL"
            }
        }
        """
        return {}
    
    # ---------------- 执行方法（必须实现） ----------------
    @abstractmethod
    def execute(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        执行节点（新标准）
        
        Args:
            params: 参数字典（已根据params_schema验证和填充默认值）
        
        Returns:
            执行结果，必须包含:
            {
                "success": bool,           # 是否成功
                "error_message": str|None, # 错误信息（失败时）
                "outputs": Dict[str, Any]  # 输出数据（供后续节点使用）
            }
        """
        pass
    
    # ---------------- 辅助方法（默认实现） ----------------
    def __init__(self):
        """初始化"""
        self._params = {}
        self._outputs = {}
    
    def get_metadata(self) -> Dict[str, Any]:
        """获取节点完整元数据（供前端使用）"""
        return {
            "node_id": self.node_id,
            "node_name": self.node_name,
            "category": self.category,
            "description": self.description,
            "icon": self.icon,
            "version": self.version,
            "author": self.author,
            "params_schema": self.params_schema,
            "outputs_schema": self.outputs_schema
        }
    
    def validate_params(self, params: Dict[str, Any]) -> tuple[bool, Optional[str]]:
        """
        验证参数（默认实现）
        
        Returns:
            (is_valid, error_message)
        """
        schema = self.params_schema
        
        for param_name, param_def in schema.items():
            # 检查必填参数
            if param_def.get("required", False):
                if param_name not in params or params[param_name] is None:
                    return False, f"缺少必填参数: {param_name}"
            
            # 类型检查（简化版）
            if param_name in params and params[param_name] is not None:
                value = params[param_name]
                expected_type = param_def.get("type", "string")
                
                if expected_type == "string" and not isinstance(value, str):
                    return False, f"参数 {param_name} 应该是字符串类型"
                elif expected_type == "number" and not isinstance(value, (int, float)):
                    return False, f"参数 {param_name} 应该是数字类型"
                elif expected_type == "boolean" and not isinstance(value, bool):
                    return False, f"参数 {param_name} 应该是布尔类型"
        
        return True, None
    
    def get_default_params(self) -> Dict[str, Any]:
        """获取默认参数"""
        result = {}
        for param_name, param_def in self.params_schema.items():
            if "default" in param_def:
                result[param_name] = param_def["default"]
        return result
    
    def merge_params(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """合并用户参数和默认参数"""
        result = self.get_default_params()
        for key, value in params.items():
            if value is not None:
                result[key] = value
        return result
    
    def load_params_from_env(self) -> Dict[str, Any]:
        """
        从环境变量加载参数（新标准）
        环境变量格式: WF_PARAM_参数名（大写）
        """
        params = {}
        for key, value in os.environ.items():
            if key.startswith("WF_PARAM_"):
                param_key = key[len("WF_PARAM_"):].lower()
                try:
                    # 尝试解析JSON（支持复杂类型）
                    params[param_key] = json.loads(value)
                except (json.JSONDecodeError, TypeError):
                    # 不是JSON，作为字符串
                    params[param_key] = value
        return params
    
    # ---------------- 兼容旧接口（run方法） ----------------
    def run(self) -> Dict[str, Any]:
        """
        兼容旧接口的run方法
        新代码建议直接使用 execute(params)
        """
        # 从环境变量加载参数
        env_params = self.load_params_from_env()
        
        # 合并默认参数
        merged_params = self.merge_params(env_params)
        
        # 验证参数
        is_valid, error_msg = self.validate_params(merged_params)
        if not is_valid:
            result = {
                "node_id": self.node_id,
                "name": self.node_name,
                "category": self.category,
                "status": "failed",
                "success": False,
                "error_message": error_msg,
                "params": merged_params,
                "output": {}
            }
            print(json.dumps(result, ensure_ascii=False))
            return result
        
        # 执行节点
        try:
            exec_result = self.execute(merged_params)
            
            # 转换为旧格式
            result = {
                "node_id": self.node_id,
                "name": self.node_name,
                "category": self.category,
                "status": "success" if exec_result.get("success", False) else "failed",
                "success": exec_result.get("success", False),
                "error_message": exec_result.get("error_message"),
                "params": merged_params,
                "output": exec_result.get("outputs", {})
            }
            
            # 输出JSON
            print(json.dumps(result, ensure_ascii=False))
            return result
            
        except Exception as e:
            result = {
                "node_id": self.node_id,
                "name": self.node_name,
                "category": self.category,
                "status": "failed",
                "success": False,
                "error_message": str(e),
                "params": merged_params,
                "output": {}
            }
            print(json.dumps(result, ensure_ascii=False))
            return result
