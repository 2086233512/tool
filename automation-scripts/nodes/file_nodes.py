#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文件操作节点
"""

import os
import shutil
from base_node import BaseNode


class ReadFileNode(BaseNode):
    """读取文件节点"""
    
    def __init__(self):
        super().__init__("read_file", "读取文件", "file")
    
    def execute(self) -> bool:
        try:
            file_path = self.get_param("file_path", "")
            encoding = self.get_param("encoding", "utf-8")
            
            if not os.path.exists(file_path):
                self.error_message = f"文件不存在: {file_path}"
                return False
            
            with open(file_path, 'r', encoding=encoding) as f:
                content = f.read()
            
            self.set_output("content", content)
            self.set_output("file_path", file_path)
            
            return True
        except Exception as e:
            self.error_message = str(e)
            return False


class WriteFileNode(BaseNode):
    """写入文件节点"""
    
    def __init__(self):
        super().__init__("write_file", "写入文件", "file")
    
    def execute(self) -> bool:
        try:
            file_path = self.get_param("file_path", "")
            content = self.get_param("content", "")
            encoding = self.get_param("encoding", "utf-8")
            append = self.get_param("append", False)
            
            mode = 'a' if append else 'w'
            
            # 确保目录存在
            directory = os.path.dirname(file_path)
            if directory and not os.path.exists(directory):
                os.makedirs(directory)
            
            with open(file_path, mode, encoding=encoding) as f:
                f.write(content)
            
            self.set_output("file_path", file_path)
            return True
        except Exception as e:
            self.error_message = str(e)
            return False


class CopyFileNode(BaseNode):
    """复制文件节点"""
    
    def __init__(self):
        super().__init__("copy_file", "复制文件", "file")
    
    def execute(self) -> bool:
        try:
            source_path = self.get_param("source_path", "")
            target_path = self.get_param("target_path", "")
            
            if not os.path.exists(source_path):
                self.error_message = f"源文件不存在: {source_path}"
                return False
            
            # 确保目标目录存在
            target_dir = os.path.dirname(target_path)
            if target_dir and not os.path.exists(target_dir):
                os.makedirs(target_dir)
            
            shutil.copy2(source_path, target_path)
            
            self.set_output("target_path", target_path)
            return True
        except Exception as e:
            self.error_message = str(e)
            return False


class DeleteFileNode(BaseNode):
    """删除文件节点"""
    
    def __init__(self):
        super().__init__("delete_file", "删除文件", "file")
    
    def execute(self) -> bool:
        try:
            file_path = self.get_param("file_path", "")
            
            if not os.path.exists(file_path):
                self.error_message = f"文件不存在: {file_path}"
                return False
            
            if os.path.isfile(file_path):
                os.remove(file_path)
            else:
                shutil.rmtree(file_path)
            
            return True
        except Exception as e:
            self.error_message = str(e)
            return False


# 节点注册表
FILE_NODES = {
    "read_file": ReadFileNode,
    "write_file": WriteFileNode,
    "copy_file": CopyFileNode,
    "delete_file": DeleteFileNode
}
