
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
最简单的测试：直接运行execute_node.py
"""

import os
import sys

# 添加路径
nodes_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'nodes')
sys.path.insert(0, nodes_dir)

os.chdir(nodes_dir)

# 设置环境变量
os.environ['WF_PARAM_URL'] = '`https://www.baidu.com`'

# 执行脚本
os.system('python execute_node.py open_browser')
