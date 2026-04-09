#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文件操作节点 - 符合新接口标准
"""

import os
import shutil
import zipfile
from pathlib import Path
from workflow_node import WorkflowNode
from node_registry import register_node


@register_node
class CreateDirectoryNode(WorkflowNode):
    """创建文件夹节点"""
    
    @property
    def node_id(self):
        return "file_create_dir"
    
    @property
    def node_name(self):
        return "创建文件夹"
    
    @property
    def category(self):
        return "file"
    
    @property
    def description(self):
        return "创建指定路径的文件夹"
    
    @property
    def icon(self):
        return "📁"
    
    @property
    def params_schema(self):
        return {
            "dir_path": {
                "type": "string",
                "required": True,
                "default": "",
                "description": "文件夹路径"
            },
            "create_parents": {
                "type": "boolean",
                "required": False,
                "default": True,
                "description": "是否创建父目录"
            }
        }
    
    def execute(self, params):
        try:
            dir_path = params.get("dir_path", "")
            create_parents = params.get("create_parents", True)
            
            if not dir_path:
                return {
                    "success": False,
                    "error_message": "文件夹路径不能为空",
                    "outputs": {}
                }
            
            path = Path(dir_path)
            path.mkdir(parents=create_parents, exist_ok=True)
            
            print(f"文件夹创建成功: {dir_path}")
            
            return {
                "success": True,
                "error_message": None,
                "outputs": {
                    "dir_path": dir_path,
                    "exists": True
                }
            }
        except Exception as e:
            print(f"创建文件夹失败: {e}")
            return {
                "success": False,
                "error_message": str(e),
                "outputs": {}
            }


@register_node
class CopyFileNode(WorkflowNode):
    """复制文件节点"""
    
    @property
    def node_id(self):
        return "file_copy"
    
    @property
    def node_name(self):
        return "复制文件"
    
    @property
    def category(self):
        return "file"
    
    @property
    def description(self):
        return "复制文件或文件夹"
    
    @property
    def icon(self):
        return "📋"
    
    @property
    def params_schema(self):
        return {
            "source_path": {
                "type": "string",
                "required": True,
                "default": "",
                "description": "源文件/文件夹路径"
            },
            "target_path": {
                "type": "string",
                "required": True,
                "default": "",
                "description": "目标路径"
            },
            "overwrite": {
                "type": "boolean",
                "required": False,
                "default": True,
                "description": "是否覆盖已存在文件"
            }
        }
    
    def execute(self, params):
        try:
            source_path = params.get("source_path", "")
            target_path = params.get("target_path", "")
            overwrite = params.get("overwrite", True)
            
            if not source_path or not target_path:
                return {
                    "success": False,
                    "error_message": "源路径和目标路径不能为空",
                    "outputs": {}
                }
            
            source = Path(source_path)
            target = Path(target_path)
            
            if not source.exists():
                return {
                    "success": False,
                    "error_message": f"源文件不存在: {source_path}",
                    "outputs": {}
                }
            
            if target.exists() and not overwrite:
                return {
                    "success": False,
                    "error_message": f"目标文件已存在: {target_path}",
                    "outputs": {}
                }
            
            if source.is_file():
                shutil.copy2(source, target)
            elif source.is_dir():
                if target.exists():
                    shutil.rmtree(target)
                shutil.copytree(source, target)
            
            print(f"文件复制成功: {source_path} -> {target_path}")
            
            return {
                "success": True,
                "error_message": None,
                "outputs": {
                    "source_path": source_path,
                    "target_path": target_path
                }
            }
        except Exception as e:
            print(f"复制文件失败: {e}")
            return {
                "success": False,
                "error_message": str(e),
                "outputs": {}
            }


@register_node
class MoveFileNode(WorkflowNode):
    """移动文件节点"""
    
    @property
    def node_id(self):
        return "file_move"
    
    @property
    def node_name(self):
        return "移动文件"
    
    @property
    def category(self):
        return "file"
    
    @property
    def description(self):
        return "移动或重命名文件/文件夹"
    
    @property
    def icon(self):
        return "🚚"
    
    @property
    def params_schema(self):
        return {
            "source_path": {
                "type": "string",
                "required": True,
                "default": "",
                "description": "源文件/文件夹路径"
            },
            "target_path": {
                "type": "string",
                "required": True,
                "default": "",
                "description": "目标路径"
            },
            "overwrite": {
                "type": "boolean",
                "required": False,
                "default": True,
                "description": "是否覆盖已存在文件"
            }
        }
    
    def execute(self, params):
        try:
            source_path = params.get("source_path", "")
            target_path = params.get("target_path", "")
            overwrite = params.get("overwrite", True)
            
            if not source_path or not target_path:
                return {
                    "success": False,
                    "error_message": "源路径和目标路径不能为空",
                    "outputs": {}
                }
            
            source = Path(source_path)
            target = Path(target_path)
            
            if not source.exists():
                return {
                    "success": False,
                    "error_message": f"源文件不存在: {source_path}",
                    "outputs": {}
                }
            
            if target.exists() and not overwrite:
                return {
                    "success": False,
                    "error_message": f"目标文件已存在: {target_path}",
                    "outputs": {}
                }
            
            shutil.move(source, target)
            
            print(f"文件移动成功: {source_path} -> {target_path}")
            
            return {
                "success": True,
                "error_message": None,
                "outputs": {
                    "source_path": source_path,
                    "target_path": target_path
                }
            }
        except Exception as e:
            print(f"移动文件失败: {e}")
            return {
                "success": False,
                "error_message": str(e),
                "outputs": {}
            }


@register_node
class DeleteFileNode(WorkflowNode):
    """删除文件节点"""
    
    @property
    def node_id(self):
        return "file_delete"
    
    @property
    def node_name(self):
        return "删除文件"
    
    @property
    def category(self):
        return "file"
    
    @property
    def description(self):
        return "删除文件或文件夹"
    
    @property
    def icon(self):
        return "🗑️"
    
    @property
    def params_schema(self):
        return {
            "file_path": {
                "type": "string",
                "required": True,
                "default": "",
                "description": "文件/文件夹路径"
            }
        }
    
    def execute(self, params):
        try:
            file_path = params.get("file_path", "")
            
            if not file_path:
                return {
                    "success": False,
                    "error_message": "文件路径不能为空",
                    "outputs": {}
                }
            
            path = Path(file_path)
            
            if not path.exists():
                return {
                    "success": False,
                    "error_message": f"文件不存在: {file_path}",
                    "outputs": {}
                }
            
            if path.is_file():
                path.unlink()
            elif path.is_dir():
                shutil.rmtree(path)
            
            print(f"文件删除成功: {file_path}")
            
            return {
                "success": True,
                "error_message": None,
                "outputs": {
                    "file_path": file_path,
                    "deleted": True
                }
            }
        except Exception as e:
            print(f"删除文件失败: {e}")
            return {
                "success": False,
                "error_message": str(e),
                "outputs": {}
            }


@register_node
class ZipFileNode(WorkflowNode):
    """压缩文件节点"""
    
    @property
    def node_id(self):
        return "file_zip"
    
    @property
    def node_name(self):
        return "压缩文件"
    
    @property
    def category(self):
        return "file"
    
    @property
    def description(self):
        return "压缩文件或文件夹为ZIP"
    
    @property
    def icon(self):
        return "📦"
    
    @property
    def params_schema(self):
        return {
            "source_path": {
                "type": "string",
                "required": True,
                "default": "",
                "description": "源文件/文件夹路径"
            },
            "zip_path": {
                "type": "string",
                "required": True,
                "default": "",
                "description": "输出ZIP文件路径"
            }
        }
    
    def execute(self, params):
        try:
            source_path = params.get("source_path", "")
            zip_path = params.get("zip_path", "")
            
            if not source_path or not zip_path:
                return {
                    "success": False,
                    "error_message": "源路径和输出路径不能为空",
                    "outputs": {}
                }
            
            source = Path(source_path)
            
            if not source.exists():
                return {
                    "success": False,
                    "error_message": f"源文件不存在: {source_path}",
                    "outputs": {}
                }
            
            with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
                if source.is_file():
                    zipf.write(source, source.name)
                elif source.is_dir():
                    for root, dirs, files in os.walk(source):
                        for file in files:
                            file_path = os.path.join(root, file)
                            arcname = os.path.relpath(file_path, source)
                            zipf.write(file_path, arcname)
            
            print(f"文件压缩成功: {source_path} -> {zip_path}")
            
            return {
                "success": True,
                "error_message": None,
                "outputs": {
                    "source_path": source_path,
                    "zip_path": zip_path
                }
            }
        except Exception as e:
            print(f"压缩文件失败: {e}")
            return {
                "success": False,
                "error_message": str(e),
                "outputs": {}
            }


@register_node
class UnzipFileNode(WorkflowNode):
    """解压文件节点"""
    
    @property
    def node_id(self):
        return "file_unzip"
    
    @property
    def node_name(self):
        return "解压文件"
    
    @property
    def category(self):
        return "file"
    
    @property
    def description(self):
        return "解压ZIP文件"
    
    @property
    def icon(self):
        return "📤"
    
    @property
    def params_schema(self):
        return {
            "zip_path": {
                "type": "string",
                "required": True,
                "default": "",
                "description": "ZIP文件路径"
            },
            "extract_path": {
                "type": "string",
                "required": True,
                "default": "",
                "description": "解压目标路径"
            }
        }
    
    def execute(self, params):
        try:
            zip_path = params.get("zip_path", "")
            extract_path = params.get("extract_path", "")
            
            if not zip_path or not extract_path:
                return {
                    "success": False,
                    "error_message": "ZIP路径和解压路径不能为空",
                    "outputs": {}
                }
            
            if not os.path.exists(zip_path):
                return {
                    "success": False,
                    "error_message": f"ZIP文件不存在: {zip_path}",
                    "outputs": {}
                }
            
            os.makedirs(extract_path, exist_ok=True)
            
            with zipfile.ZipFile(zip_path, 'r') as zipf:
                zipf.extractall(extract_path)
            
            print(f"文件解压成功: {zip_path} -> {extract_path}")
            
            return {
                "success": True,
                "error_message": None,
                "outputs": {
                    "zip_path": zip_path,
                    "extract_path": extract_path
                }
            }
        except Exception as e:
            print(f"解压文件失败: {e}")
            return {
                "success": False,
                "error_message": str(e),
                "outputs": {}
            }


@register_node
class ListFilesNode(WorkflowNode):
    """列出文件节点"""
    
    @property
    def node_id(self):
        return "file_list"
    
    @property
    def node_name(self):
        return "列出文件"
    
    @property
    def category(self):
        return "file"
    
    @property
    def description(self):
        return "列出指定目录下的文件"
    
    @property
    def icon(self):
        return "📋"
    
    @property
    def params_schema(self):
        return {
            "dir_path": {
                "type": "string",
                "required": True,
                "default": ".",
                "description": "目录路径"
            },
            "pattern": {
                "type": "string",
                "required": False,
                "default": "*",
                "description": "文件名匹配模式"
            },
            "recursive": {
                "type": "boolean",
                "required": False,
                "default": False,
                "description": "是否递归子目录"
            }
        }
    
    def execute(self, params):
        try:
            dir_path = params.get("dir_path", ".")
            pattern = params.get("pattern", "*")
            recursive = params.get("recursive", False)
            
            if not os.path.exists(dir_path):
                return {
                    "success": False,
                    "error_message": f"目录不存在: {dir_path}",
                    "outputs": {}
                }
            
            path = Path(dir_path)
            files = []
            
            if recursive:
                for file_path in path.rglob(pattern):
                    if file_path.is_file():
                        files.append(str(file_path))
            else:
                for file_path in path.glob(pattern):
                    if file_path.is_file():
                        files.append(str(file_path))
            
            print(f"找到 {len(files)} 个文件")
            
            return {
                "success": True,
                "error_message": None,
                "outputs": {
                    "dir_path": dir_path,
                    "files": files,
                    "count": len(files)
                }
            }
        except Exception as e:
            print(f"列出文件失败: {e}")
            return {
                "success": False,
                "error_message": str(e),
                "outputs": {}
            }
