#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
节点执行脚本 - 新标准
用于从后端调用执行指定的节点
"""

import sys
import os
import json
import io

# 强制使用UTF-8编码输出
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# 获取脚本所在目录（nodes目录）
current_dir = os.path.dirname(os.path.abspath(__file__))

# 添加nodes目录到路径
sys.path.insert(0, current_dir)

# 从注册表导入
from node_registry import get_node, list_nodes, auto_discover_nodes

# 确保节点已被发现和注册
current_dir = os.path.dirname(os.path.abspath(__file__))
auto_discover_nodes(current_dir)


def main():
    """主函数 - 新标准"""
    
    # 1. 获取节点类型
    if len(sys.argv) < 2:
        result = {
            "success": False,
            "error_message": "请指定节点类型",
            "outputs": {}
        }
        print(json.dumps(result, ensure_ascii=False))
        sys.exit(1)
    
    node_id = sys.argv[1]
    
    # 2. 获取节点类
    node_class = get_node(node_id)
    if not node_class:
        from node_registry import list_nodes
        available_nodes = list(list_nodes().keys())
        result = {
            "success": False,
            "error_message": f"未知的节点类型 '{node_id}'，可用节点: {available_nodes}",
            "outputs": {}
        }
        print(json.dumps(result, ensure_ascii=False))
        sys.exit(1)
    
    # 3. 创建节点实例
    node = node_class()
    
    # 4. 检查是否使用新标准
    if hasattr(node, 'execute') and hasattr(node, 'params_schema'):
        # 使用新标准: 从环境变量加载参数，然后调用 execute(params)
        print(f"Executing node (new standard): {node_id}")
        
        # 从环境变量加载参数
        env_params = {}
        for key, value in os.environ.items():
            if key.startswith("WF_PARAM_"):
                param_key = key[len("WF_PARAM_"):].lower()
                try:
                    env_params[param_key] = json.loads(value)
                except (json.JSONDecodeError, TypeError):
                    env_params[param_key] = value
        
        # 强制清理所有字符串参数（无论来源）
        for key, value in env_params.items():
            if isinstance(value, str):
                env_params[key] = value.replace("`", "").strip()
        
        print(f"Environment params (after clean): {env_params}")
        
        # 合并默认参数
        if hasattr(node, 'merge_params'):
            merged_params = node.merge_params(env_params)
        else:
            merged_params = env_params.copy()
        
        # 再次强制清理所有参数
        for key, value in merged_params.items():
            if isinstance(value, str):
                merged_params[key] = value.replace("`", "").strip()
        
        print(f"Merged params (final clean): {merged_params}")
        
        # 验证参数
        if hasattr(node, 'validate_params'):
            is_valid, error_msg = node.validate_params(merged_params)
            if not is_valid:
                result = {
                    "success": False,
                    "error_message": error_msg,
                    "outputs": {}
                }
                print(json.dumps(result, ensure_ascii=False))
                sys.exit(1)
        
        # 执行节点
        try:
            result = node.execute(merged_params)
            
            # 确保输出格式正确
            if "success" not in result:
                result["success"] = False
            if "error_message" not in result:
                result["error_message"] = None
            if "outputs" not in result:
                result["outputs"] = {}
            
            print(json.dumps(result, ensure_ascii=False))
            
            if result.get("success", False):
                sys.exit(0)
            else:
                sys.exit(1)
                
        except Exception as e:
            result = {
                "success": False,
                "error_message": f"执行异常: {str(e)}",
                "outputs": {}
            }
            print(json.dumps(result, ensure_ascii=False))
            sys.exit(1)
    
    else:
        # 使用旧标准: 调用 run() 方法
        print(f"执行节点 (旧标准): {node_id}")
        result = node.run()
        
        if result.get("success", False):
            sys.exit(0)
        else:
            sys.exit(1)


if __name__ == "__main__":
    main()
