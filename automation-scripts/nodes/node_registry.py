#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
节点注册表
自动发现和注册所有符合标准的工作流节点
"""

from typing import Dict, Type, List
import os
import sys
import importlib.util

# 节点注册表
NODE_REGISTRY: Dict[str, Type] = {}

# 旧版ALL_NODES（兼容）
ALL_NODES: Dict[str, Type] = {}


def register_node(node_class):
    """
    装饰器：注册节点
    
    使用方式:
        @register_node
        class MyNode(WorkflowNode):
            ...
    """
    try:
        # 尝试实例化以获取node_id
        node = node_class()
        if hasattr(node, 'node_id'):
            node_id = node.node_id
            NODE_REGISTRY[node_id] = node_class
            ALL_NODES[node_id] = node_class  # 兼容旧版
            print(f"Registered node: {node_id}")
    except Exception as e:
        print(f"Failed to register node {node_class.__name__}: {e}")
    
    return node_class


def get_node(node_id: str):
    """获取节点类"""
    return NODE_REGISTRY.get(node_id)


def list_nodes() -> Dict[str, Type]:
    """列出所有已注册的节点"""
    return NODE_REGISTRY.copy()


def get_node_metadata() -> List[Dict]:
    """
    获取所有节点的元数据（供前端使用）
    
    返回:
        [
            {
                "node_id": "open_browser",
                "node_name": "打开浏览器",
                "category": "browser",
                "description": "...",
                "icon": "🌐",
                "params_schema": {...},
                "outputs_schema": {...}
            },
            ...
        ]
    """
    result = []
    for node_id, node_class in NODE_REGISTRY.items():
        try:
            node = node_class()
            if hasattr(node, 'get_metadata'):
                result.append(node.get_metadata())
            else:
                # 兼容旧版BaseNode
                result.append({
                    "node_id": node.node_id if hasattr(node, 'node_id') else node_id,
                    "node_name": node.name if hasattr(node, 'name') else node_id,
                    "category": node.category if hasattr(node, 'category') else "other",
                    "description": "",
                "icon": "box",
                "params_schema": {},
                "outputs_schema": {}
            })
        except Exception as e:
            print(f"Failed to get node metadata {node_id}: {e}")
    return result


def auto_discover_nodes(nodes_dir=None):
    """
    自动发现并注册nodes目录下的所有节点
    
    Args:
        nodes_dir: nodes目录路径，默认为当前文件所在目录
    """
    if nodes_dir is None:
        nodes_dir = os.path.dirname(os.path.abspath(__file__))
    
    # 添加到路径
    if nodes_dir not in sys.path:
        sys.path.insert(0, nodes_dir)
    
    print("Scanning node directory:", nodes_dir)
    
    # 扫描所有.py文件
    for filename in os.listdir(nodes_dir):
        if filename.endswith('.py') and filename != '__init__.py' and filename != 'execute_node.py' and filename != 'workflow_node.py' and filename != 'node_registry.py':
            module_name = filename[:-3]  # 去掉.py后缀
            
            try:
                # 动态导入模块
                module_path = os.path.join(nodes_dir, filename)
                spec = importlib.util.spec_from_file_location(module_name, module_path)
                if spec and spec.loader:
                    module = importlib.util.module_from_spec(spec)
                    spec.loader.exec_module(module)
                    print("  Loaded:", filename)
            except Exception as e:
                print("  Failed to load", filename, ":", e)
    
    print("Total nodes found:", len(NODE_REGISTRY))


# 初始化时自动发现节点
# 注意：__init__.py会调用此函数
