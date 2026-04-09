#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
工作流节点库 - 新标准
自动发现和注册所有节点
"""

import sys
import os

# 获取当前目录
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

# 导入注册表
from node_registry import (
    register_node,
    get_node,
    list_nodes,
    get_node_metadata,
    NODE_REGISTRY,
    ALL_NODES,
    auto_discover_nodes
)

# 自动发现并注册所有节点
auto_discover_nodes(current_dir)

# 兼容旧版导入
try:
    from base_node import BaseNode
except ImportError:
    BaseNode = None

__all__ = [
    "register_node",
    "get_node",
    "list_nodes",
    "get_node_metadata",
    "NODE_REGISTRY",
    "ALL_NODES",
    "auto_discover_nodes",
    "BaseNode"
]
