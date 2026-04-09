#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
视频剪辑相关节点 - 符合新接口标准
"""

import os
import time
import subprocess
import platform
from pathlib import Path
from workflow_node import WorkflowNode
from node_registry import register_node


@register_node
class OpenVideoEditorNode(WorkflowNode):
    """打开视频剪辑软件节点"""
    
    @property
    def node_id(self):
        return "video_open_editor"
    
    @property
    def node_name(self):
        return "打开剪辑软件"
    
    @property
    def category(self):
        return "video"
    
    @property
    def description(self):
        return "打开视频剪辑软件"
    
    @property
    def icon(self):
        return "🎬"
    
    @property
    def params_schema(self):
        return {
            "software": {
                "type": "string",
                "required": True,
                "default": "剪映",
                "enum": ["剪映", "Premiere", "DaVinci Resolve", "Final Cut Pro", "自定义"],
                "description": "选择剪辑软件"
            },
            "custom_path": {
                "type": "string",
                "required": False,
                "default": "",
                "description": "自定义软件路径（选择'自定义'时使用）"
            },
            "project_path": {
                "type": "string",
                "required": False,
                "default": "",
                "description": "项目文件路径（可选）"
            },
            "wait_seconds": {
                "type": "number",
                "required": False,
                "default": 5,
                "description": "启动后等待时间（秒）"
            }
        }
    
    def execute(self, params):
        try:
            software = params.get("software", "剪映")
            custom_path = params.get("custom_path", "")
            project_path = params.get("project_path", "")
            wait_seconds = params.get("wait_seconds", 5)
            
            app_path = custom_path if software == "自定义" else self._get_software_path(software)
            
            if not app_path:
                return {
                    "success": False,
                    "error_message": f"未找到{software}的安装路径，请使用自定义路径",
                    "outputs": {}
                }
            
            print(f"正在打开 {software}...")
            print(f"软件路径: {app_path}")
            
            cmd = [app_path]
            if project_path and os.path.exists(project_path):
                cmd.append(project_path)
            
            subprocess.Popen(cmd)
            
            if wait_seconds > 0:
                time.sleep(wait_seconds)
            
            print(f"{software} 已打开")
            
            return {
                "success": True,
                "error_message": None,
                "outputs": {
                    "software": software,
                    "app_path": app_path,
                    "project_path": project_path
                }
            }
        except Exception as e:
            print(f"打开剪辑软件失败: {e}")
            return {
                "success": False,
                "error_message": str(e),
                "outputs": {}
            }
    
    def _get_software_path(self, software):
        """获取剪辑软件的默认路径"""
        system = platform.system()
        
        paths = {
            "Windows": {
                "剪映": [
                    r"C:\Users\Public\Desktop\剪映.lnk",
                    r"C:\Program Files\CapCut\CapCut.exe",
                    os.path.expanduser(r"~\AppData\Local\CapCut\CapCut.exe")
                ],
                "Premiere": [
                    r"C:\Program Files\Adobe\Adobe Premiere Pro CC\Adobe Premiere Pro.exe",
                    r"C:\Program Files\Adobe\Adobe Premiere Pro\Adobe Premiere Pro.exe"
                ],
                "DaVinci Resolve": [
                    r"C:\Program Files\Blackmagic Design\DaVinci Resolve\Resolve.exe"
                ]
            },
            "Darwin": {
                "剪映": [
                    "/Applications/CapCut.app"
                ],
                "Premiere": [
                    "/Applications/Adobe Premiere Pro CC/Adobe Premiere Pro.app",
                    "/Applications/Adobe Premiere Pro.app"
                ],
                "DaVinci Resolve": [
                    "/Applications/DaVinci Resolve.app"
                ],
                "Final Cut Pro": [
                    "/Applications/Final Cut Pro.app"
                ]
            }
        }
        
        if system not in paths:
            return None
        
        software_paths = paths[system].get(software, [])
        for path in software_paths:
            if os.path.exists(path):
                return path
        
        return None


@register_node
class ImportMediaNode(WorkflowNode):
    """导入素材节点"""
    
    @property
    def node_id(self):
        return "video_import_media"
    
    @property
    def node_name(self):
        return "导入素材"
    
    @property
    def category(self):
        return "video"
    
    @property
    def description(self):
        return "导入素材到剪辑项目"
    
    @property
    def icon(self):
        return "📁"
    
    @property
    def params_schema(self):
        return {
            "media_path": {
                "type": "string",
                "required": True,
                "default": "",
                "description": "素材文件或文件夹路径"
            },
            "recursive": {
                "type": "boolean",
                "required": False,
                "default": False,
                "description": "是否递归导入子文件夹"
            },
            "supported_extensions": {
                "type": "string",
                "required": False,
                "default": "mp4,avi,mov,mkv,jpg,png,gif,mp3,wav",
                "description": "支持的文件扩展名（逗号分隔）"
            }
        }
    
    def execute(self, params):
        try:
            media_path = params.get("media_path", "")
            recursive = params.get("recursive", False)
            supported_extensions = params.get("supported_extensions", "mp4,avi,mov,mkv,jpg,png,gif,mp3,wav")
            
            if not media_path or not os.path.exists(media_path):
                return {
                    "success": False,
                    "error_message": "素材路径不存在",
                    "outputs": {}
                }
            
            extensions = [ext.strip().lower() for ext in supported_extensions.split(",")]
            media_files = []
            
            if os.path.isfile(media_path):
                if self._check_extension(media_path, extensions):
                    media_files.append(media_path)
            else:
                if recursive:
                    for root, dirs, files in os.walk(media_path):
                        for file in files:
                            if self._check_extension(file, extensions):
                                media_files.append(os.path.join(root, file))
                else:
                    for file in os.listdir(media_path):
                        file_path = os.path.join(media_path, file)
                        if os.path.isfile(file_path) and self._check_extension(file, extensions):
                            media_files.append(file_path)
            
            print(f"找到 {len(media_files)} 个素材文件")
            
            return {
                "success": True,
                "error_message": None,
                "outputs": {
                    "media_path": media_path,
                    "media_files": media_files,
                    "count": len(media_files)
                }
            }
        except Exception as e:
            print(f"导入素材失败: {e}")
            return {
                "success": False,
                "error_message": str(e),
                "outputs": {}
            }
    
    def _check_extension(self, filename, extensions):
        """检查文件扩展名"""
        ext = os.path.splitext(filename)[1].lower().lstrip(".")
        return ext in extensions


@register_node
class AddToTimelineNode(WorkflowNode):
    """添加到时间轴节点"""
    
    @property
    def node_id(self):
        return "video_add_to_timeline"
    
    @property
    def node_name(self):
        return "添加到时间轴"
    
    @property
    def category(self):
        return "video"
    
    @property
    def description(self):
        return "将素材添加到时间轴"
    
    @property
    def icon(self):
        return "⏱️"
    
    @property
    def params_schema(self):
        return {
            "media_files": {
                "type": "string",
                "required": False,
                "default": "",
                "description": "素材文件列表（JSON数组或逗号分隔）"
            },
            "track": {
                "type": "number",
                "required": False,
                "default": 1,
                "min": 1,
                "description": "轨道编号"
            },
            "start_position": {
                "type": "number",
                "required": False,
                "default": 0,
                "description": "起始位置（秒）"
            },
            "gap_between": {
                "type": "number",
                "required": False,
                "default": 0,
                "description": "素材间间隔（秒）"
            }
        }
    
    def execute(self, params):
        try:
            media_files_param = params.get("media_files", "")
            track = params.get("track", 1)
            start_position = params.get("start_position", 0)
            gap_between = params.get("gap_between", 0)
            
            media_files = []
            if media_files_param:
                import json
                try:
                    media_files = json.loads(media_files_param)
                except json.JSONDecodeError:
                    media_files = [f.strip() for f in media_files_param.split(",") if f.strip()]
            
            print(f"准备将 {len(media_files)} 个素材添加到时间轴")
            print(f"轨道: {track}, 起始位置: {start_position}秒")
            
            return {
                "success": True,
                "error_message": None,
                "outputs": {
                    "media_files": media_files,
                    "track": track,
                    "start_position": start_position,
                    "count": len(media_files)
                }
            }
        except Exception as e:
            print(f"添加到时间轴失败: {e}")
            return {
                "success": False,
                "error_message": str(e),
                "outputs": {}
            }


@register_node
class AddTransitionNode(WorkflowNode):
    """添加转场效果节点"""
    
    @property
    def node_id(self):
        return "video_add_transition"
    
    @property
    def node_name(self):
        return "添加转场"
    
    @property
    def category(self):
        return "video"
    
    @property
    def description(self):
        return "添加转场效果"
    
    @property
    def icon(self):
        return "🔄"
    
    @property
    def params_schema(self):
        return {
            "transition_type": {
                "type": "string",
                "required": True,
                "default": "淡入淡出",
                "enum": ["淡入淡出", "划像", "擦除", "缩放", "旋转", "溶解", "闪黑", "闪白"],
                "description": "转场类型"
            },
            "duration": {
                "type": "number",
                "required": False,
                "default": 1,
                "min": 0.1,
                "max": 10,
                "description": "转场时长（秒）"
            },
            "position": {
                "type": "string",
                "required": False,
                "default": "all",
                "enum": ["all", "first", "last", "custom"],
                "description": "应用位置"
            },
            "custom_index": {
                "type": "number",
                "required": False,
                "default": 0,
                "description": "自定义索引（选择'custom'时使用）"
            }
        }
    
    def execute(self, params):
        try:
            transition_type = params.get("transition_type", "淡入淡出")
            duration = params.get("duration", 1)
            position = params.get("position", "all")
            custom_index = params.get("custom_index", 0)
            
            print(f"添加转场效果: {transition_type}")
            print(f"时长: {duration}秒, 位置: {position}")
            
            return {
                "success": True,
                "error_message": None,
                "outputs": {
                    "transition_type": transition_type,
                    "duration": duration,
                    "position": position,
                    "custom_index": custom_index
                }
            }
        except Exception as e:
            print(f"添加转场失败: {e}")
            return {
                "success": False,
                "error_message": str(e),
                "outputs": {}
            }


@register_node
class ExportVideoNode(WorkflowNode):
    """导出视频节点"""
    
    @property
    def node_id(self):
        return "video_export"
    
    @property
    def node_name(self):
        return "导出视频"
    
    @property
    def category(self):
        return "video"
    
    @property
    def description(self):
        return "导出视频文件"
    
    @property
    def icon(self):
        return "📤"
    
    @property
    def params_schema(self):
        return {
            "output_path": {
                "type": "string",
                "required": True,
                "default": "",
                "description": "输出文件路径"
            },
            "quality": {
                "type": "string",
                "required": False,
                "default": "1080p",
                "enum": ["4K", "1080p", "720p", "480p", "自定义"],
                "description": "画质"
            },
            "custom_resolution": {
                "type": "string",
                "required": False,
                "default": "1920x1080",
                "description": "自定义分辨率（选择'自定义'时使用）"
            },
            "format": {
                "type": "string",
                "required": False,
                "default": "mp4",
                "enum": ["mp4", "mov", "avi", "mkv"],
                "description": "输出格式"
            },
            "bitrate": {
                "type": "string",
                "required": False,
                "default": "auto",
                "description": "比特率（Mbps或'auto'）"
            },
            "wait_for_completion": {
                "type": "boolean",
                "required": False,
                "default": True,
                "description": "是否等待导出完成"
            }
        }
    
    def execute(self, params):
        try:
            output_path = params.get("output_path", "")
            quality = params.get("quality", "1080p")
            custom_resolution = params.get("custom_resolution", "1920x1080")
            format = params.get("format", "mp4")
            bitrate = params.get("bitrate", "auto")
            wait_for_completion = params.get("wait_for_completion", True)
            
            if not output_path:
                return {
                    "success": False,
                    "error_message": "输出路径不能为空",
                    "outputs": {}
                }
            
            resolution = custom_resolution if quality == "自定义" else {
                "4K": "3840x2160",
                "1080p": "1920x1080",
                "720p": "1280x720",
                "480p": "854x480"
            }.get(quality, "1920x1080")
            
            if not output_path.endswith(f".{format}"):
                output_path = f"{os.path.splitext(output_path)[0]}.{format}"
            
            output_dir = os.path.dirname(output_path)
            if output_dir and not os.path.exists(output_dir):
                os.makedirs(output_dir, exist_ok=True)
            
            print(f"开始导出视频...")
            print(f"输出路径: {output_path}")
            print(f"画质: {quality} ({resolution})")
            print(f"格式: {format}")
            print(f"比特率: {bitrate}")
            
            return {
                "success": True,
                "error_message": None,
                "outputs": {
                    "output_path": output_path,
                    "quality": quality,
                    "resolution": resolution,
                    "format": format,
                    "bitrate": bitrate
                }
            }
        except Exception as e:
            print(f"导出视频失败: {e}")
            return {
                "success": False,
                "error_message": str(e),
                "outputs": {}
            }
