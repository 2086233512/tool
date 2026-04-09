#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
工作流节点基类
所有自定义节点都需要继承这个基类
"""

import os
import json
from typing import Dict, Any, Optional


class BaseNode:
    """工作流节点基类"""
    
    def __init__(self, node_id: str, name: str, category: str):
        self.node_id = node_id
        self.name = name
        self.category = category
        self.params: Dict[str, Any] = {}
        self.output: Dict[str, Any] = {}
        self.status = "pending"  # pending, running, success, failed
        self.error_message = ""
    
    def get_param(self, key: str, default: Any = None) -> Any:
        """获取参数"""
        return self.params.get(key, default)
    
    def set_param(self, key: str, value: Any):
        """设置参数"""
        self.params[key] = value
    
    def set_output(self, key: str, value: Any):
        """设置输出"""
        self.output[key] = value
    
    def get_output(self, key: str, default: Any = None) -> Any:
        """获取输出"""
        return self.output.get(key, default)
    
    def load_params_from_env(self):
        """从环境变量加载参数"""
        for key, value in os.environ.items():
            if key.startswith("WF_PARAM_"):
                param_key = key[len("WF_PARAM_"):]
                try:
                    # 尝试解析 JSON
                    self.params[param_key] = json.loads(value)
                except (json.JSONDecodeError, TypeError):
                    # 如果不是 JSON，就作为字符串
                    self.params[param_key] = value
    
    def execute(self) -> bool:
        """
        执行节点逻辑
        子类必须重写此方法
        返回 True 表示成功，False 表示失败
        """
        raise NotImplementedError("子类必须实现 execute 方法")
    
    def run(self) -> Dict[str, Any]:
        """
        运行节点（封装执行逻辑）
        """
        self.status = "running"
        try:
            # 从环境变量加载参数
            self.load_params_from_env()
            
            # 执行节点逻辑
            success = self.execute()
            
            if success:
                self.status = "success"
            else:
                self.status = "failed"
                if not self.error_message:
                    self.error_message = "节点执行失败"
        except Exception as e:
            self.status = "failed"
            self.error_message = str(e)
            print(f"节点执行异常: {e}")
        
        # 返回结果
        result = {
            "node_id": self.node_id,
            "name": self.name,
            "category": self.category,
            "status": self.status,
            "success": self.status == "success",
            "error_message": self.error_message,
            "params": self.params,
            "output": self.output
        }
        
        # 输出结果到标准输出（供 Java 端读取）
        print(json.dumps(result, ensure_ascii=False))
        
        return result
