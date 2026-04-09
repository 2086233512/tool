#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Excel 操作节点
"""

import sys
import os
from base_node import BaseNode

# 添加父目录到路径，以便导入 excel_helper
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from excel_helper import ExcelHelper
except ImportError:
    print("警告: 无法导入 excel_helper 模块，Excel 功能将不可用")
    ExcelHelper = None


class ReadExcelNode(BaseNode):
    """读取 Excel 节点"""
    
    def __init__(self):
        super().__init__("read_excel", "读取 Excel", "excel")
    
    def execute(self) -> bool:
        if ExcelHelper is None:
            self.error_message = "Excel 辅助模块未找到"
            return False
        
        try:
            file_path = self.get_param("file_path", "")
            sheet_name = self.get_param("sheet_name", None)
            
            excel = ExcelHelper(file_path)
            data = excel.read_sheet(sheet_name)
            
            self.set_output("data", data)
            self.set_output("file_path", file_path)
            
            return True
        except Exception as e:
            self.error_message = str(e)
            return False


class WriteExcelNode(BaseNode):
    """写入 Excel 节点"""
    
    def __init__(self):
        super().__init__("write_excel", "写入 Excel", "excel")
    
    def execute(self) -> bool:
        if ExcelHelper is None:
            self.error_message = "Excel 辅助模块未找到"
            return False
        
        try:
            file_path = self.get_param("file_path", "")
            data = self.get_param("data", [])
            sheet_name = self.get_param("sheet_name", "Sheet1")
            
            excel = ExcelHelper(file_path)
            excel.write_sheet(data, sheet_name)
            
            self.set_output("file_path", file_path)
            return True
        except Exception as e:
            self.error_message = str(e)
            return False


# 节点注册表
EXCEL_NODES = {
    "read_excel": ReadExcelNode,
    "write_excel": WriteExcelNode
}
