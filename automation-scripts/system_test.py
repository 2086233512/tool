#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
System integrity test script
Tests all components of the workflow system
"""

import os
import sys
import json

# Set stdout to UTF-8
sys.stdout = open(sys.stdout.fileno(), mode='w', encoding='utf-8', buffering=1)

# Add paths
current_dir = os.path.dirname(os.path.abspath(__file__))
nodes_dir = os.path.join(current_dir, 'nodes')
sys.path.insert(0, nodes_dir)
sys.path.insert(0, current_dir)

def test_node_registry():
    """测试节点注册表"""
    print("=" * 60)
    print("TEST 1: Node Registry")
    print("=" * 60)
    
    try:
        from node_registry import auto_discover_nodes, get_node, NODE_REGISTRY
        
        # 自动发现节点
        auto_discover_nodes(nodes_dir)
        
        print(f"Registered nodes: {len(NODE_REGISTRY)}")
        for node_id in NODE_REGISTRY.keys():
            print(f"  - {node_id}")
        
        # 测试获取节点
        open_browser_node = get_node("open_browser")
        if open_browser_node:
            print("✓ open_browser node found!")
        else:
            print("✗ open_browser node NOT found!")
            return False
            
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_param_cleaning():
    """测试参数清理"""
    print("\n" + "=" * 60)
    print("TEST 2: Parameter Cleaning")
    print("=" * 60)
    
    test_cases = [
        ('`https://www.baidu.com`', 'https://www.baidu.com'),
        ('  hello world  ', 'hello world'),
        ('`test`', 'test'),
        ('normal text', 'normal text'),
        ('` spaced `', 'spaced'),
    ]
    
    all_passed = True
    for input_val, expected in test_cases:
        cleaned = input_val.replace("`", "").strip()
        if cleaned == expected:
            print(f"✓ '{input_val}' -> '{cleaned}'")
        else:
            print(f"✗ '{input_val}' -> '{cleaned}' (expected: '{expected}')")
            all_passed = False
    
    return all_passed


def test_node_execution():
    """测试节点执行（不实际打开浏览器）"""
    print("\n" + "=" * 60)
    print("TEST 3: Node Execution (Mock)")
    print("=" * 60)
    
    try:
        from node_registry import get_node
        
        node_class = get_node("open_browser")
        if not node_class:
            print("✗ Could not find open_browser node")
            return False
        
        node = node_class()
        
        # 验证节点属性
        assert hasattr(node, 'node_id'), "Missing node_id"
        assert hasattr(node, 'node_name'), "Missing node_name"
        assert hasattr(node, 'category'), "Missing category"
        assert hasattr(node, 'params_schema'), "Missing params_schema"
        assert hasattr(node, 'execute'), "Missing execute method"
        
        print(f"✓ Node ID: {node.node_id}")
        print(f"✓ Node Name: {node.node_name}")
        print(f"✓ Category: {node.category}")
        print(f"✓ Params Schema: {list(node.params_schema.keys())}")
        
        # 测试参数合并
        default_params = node.get_default_params()
        print(f"✓ Default params: {default_params}")
        
        # 测试参数验证
        is_valid, error_msg = node.validate_params({"url": "https://example.com"})
        print(f"✓ Validation: valid={is_valid}, msg={error_msg}")
        
        return True
    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_json_output_format():
    """测试JSON输出格式"""
    print("\n" + "=" * 60)
    print("TEST 4: JSON Output Format")
    print("=" * 60)
    
    # 标准输出格式
    standard_output = {
        "success": True,
        "error_message": None,
        "outputs": {
            "url": "https://example.com",
            "title": "Example"
        }
    }
    
    error_output = {
        "success": False,
        "error_message": "Something went wrong",
        "outputs": {}
    }
    
    # 验证格式
    required_keys = ["success", "error_message", "outputs"]
    
    def validate_format(data):
        for key in required_keys:
            if key not in data:
                return False, f"Missing key: {key}"
            if key == "success" and not isinstance(data[key], bool):
                return False, f"'success' must be bool"
            if key == "outputs" and not isinstance(data[key], dict):
                return False, f"'outputs' must be dict"
        return True, "OK"
    
    ok1, msg1 = validate_format(standard_output)
    ok2, msg2 = validate_format(error_output)
    
    if ok1 and ok2:
        print("✓ Standard output format: VALID")
        print("✓ Error output format: VALID")
        return True
    else:
        print(f"✗ Standard format: {msg1}")
        print(f"✗ Error format: {msg2}")
        return False


def main():
    """运行所有测试"""
    print("\n" + "=" * 60)
    print("WORKFLOW SYSTEM INTEGRATION TEST")
    print("=" * 60 + "\n")
    
    results = []
    
    # 运行测试
    results.append(("Node Registry", test_node_registry()))
    results.append(("Parameter Cleaning", test_param_cleaning()))
    results.append(("Node Execution", test_node_execution()))
    results.append(("JSON Output Format", test_json_output_format()))
    
    # 输出结果
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "PASS" if result else "FAIL"
        symbol = "✓" if result else "✗"
        print(f"{symbol} {name}: {status}")
    
    print("\n" + "=" * 60)
    print(f"RESULT: {passed}/{total} tests passed")
    print("=" * 60)
    
    if passed == total:
        print("\n🎉 All tests passed! System is ready.")
        return 0
    else:
        print(f"\n⚠️  {total - passed} test(s) failed. Please check the errors above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
