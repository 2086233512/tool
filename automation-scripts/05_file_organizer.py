"""
文件整理自动化工具
功能：自动整理文件夹，按类型、日期等分类
"""
import os
import shutil
from datetime import datetime
from pathlib import Path
import json


class FileOrganizer:
    """文件整理器"""
    
    # 文件类型分类规则
    FILE_CATEGORIES = {
        '图片': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp', '.ico'],
        '文档': ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt', '.xls', '.xlsx', '.ppt', '.pptx', '.csv'],
        '视频': ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm', '.m4v'],
        '音频': ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma', '.m4a'],
        '压缩包': ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2'],
        '程序': ['.exe', '.msi', '.dmg', '.pkg', '.deb', '.rpm'],
        '代码': ['.py', '.java', '.cpp', '.c', '.h', '.js', '.html', '.css', '.php', '.go', '.rs', '.swift'],
        '数据': ['.json', '.xml', '.yaml', '.yml', '.sql', '.db', '.sqlite'],
    }
    
    def __init__(self, source_dir, organize_by='type'):
        """
        初始化文件整理器
        
        Args:
            source_dir: 源目录路径
            organize_by: 整理方式 ('type'-按类型, 'date'-按日期, 'size'-按大小)
        """
        self.source_dir = Path(source_dir)
        self.organize_by = organize_by
        self.stats = {
            'total_files': 0,
            'organized_files': 0,
            'errors': [],
            'categories': {}
        }
    
    def get_file_category(self, file_path):
        """获取文件分类"""
        extension = file_path.suffix.lower()
        
        for category, extensions in self.FILE_CATEGORIES.items():
            if extension in extensions:
                return category
        
        return '其他'
    
    def get_date_folder(self, file_path):
        """根据文件修改日期获取文件夹名称"""
        try:
            mtime = os.path.getmtime(file_path)
            date = datetime.fromtimestamp(mtime)
            return date.strftime('%Y-%m')
        except:
            return '未知日期'
    
    def get_size_category(self, file_path):
        """根据文件大小获取分类"""
        try:
            size = os.path.getsize(file_path)
            
            if size < 1024:
                return '小于1KB'
            elif size < 1024 * 1024:
                return '1KB-1MB'
            elif size < 10 * 1024 * 1024:
                return '1MB-10MB'
            elif size < 100 * 1024 * 1024:
                return '10MB-100MB'
            else:
                return '大于100MB'
        except:
            return '未知大小'
    
    def organize_files(self, dry_run=False):
        """
        整理文件
        
        Args:
            dry_run: 如果为True，只预览不实际移动文件
        """
        print(f"{'[预览模式] ' if dry_run else ''}开始整理文件...")
        print(f"源目录: {self.source_dir}")
        print(f"整理方式: {self.organize_by}\n")
        
        if not self.source_dir.exists():
            print(f"❌ 目录不存在: {self.source_dir}")
            return
        
        # 遍历所有文件
        for file_path in self.source_dir.rglob('*'):
            if file_path.is_file():
                self.stats['total_files'] += 1
                
                # 跳过脚本本身
                if file_path.name == os.path.basename(__file__):
                    continue
                
                # 确定目标文件夹
                if self.organize_by == 'type':
                    folder_name = self.get_file_category(file_path)
                elif self.organize_by == 'date':
                    folder_name = self.get_date_folder(file_path)
                elif self.organize_by == 'size':
                    folder_name = self.get_size_category(file_path)
                else:
                    folder_name = '未分类'
                
                # 统计
                if folder_name not in self.stats['categories']:
                    self.stats['categories'][folder_name] = 0
                self.stats['categories'][folder_name] += 1
                
                # 构建目标路径
                target_dir = self.source_dir / folder_name
                target_path = target_dir / file_path.name
                
                # 处理重名文件
                counter = 1
                original_target = target_path
                while target_path.exists() and not dry_run:
                    stem = original_target.stem
                    suffix = original_target.suffix
                    target_path = target_dir / f"{stem}_{counter}{suffix}"
                    counter += 1
                
                if dry_run:
                    print(f"📄 {file_path.name}")
                    print(f"   -> {target_path.relative_to(self.source_dir)}")
                else:
                    try:
                        # 创建目标目录
                        target_dir.mkdir(exist_ok=True)
                        
                        # 移动文件
                        shutil.move(str(file_path), str(target_path))
                        print(f"✅ 已移动: {file_path.name} -> {folder_name}/")
                        self.stats['organized_files'] += 1
                        
                    except Exception as e:
                        error_msg = f"❌ 移动失败 {file_path.name}: {e}"
                        print(error_msg)
                        self.stats['errors'].append(error_msg)
        
        self.print_stats()
    
    def print_stats(self):
        """打印统计信息"""
        print("\n" + "=" * 50)
        print("整理统计")
        print("=" * 50)
        print(f"总文件数: {self.stats['total_files']}")
        print(f"已整理: {self.stats['organized_files']}")
        print(f"失败: {len(self.stats['errors'])}")
        
        if self.stats['categories']:
            print("\n分类统计:")
            for category, count in sorted(self.stats['categories'].items(), key=lambda x: x[1], reverse=True):
                print(f"  {category}: {count} 个文件")
        
        if self.stats['errors']:
            print("\n错误详情:")
            for error in self.stats['errors'][:10]:  # 只显示前10个错误
                print(f"  {error}")
            if len(self.stats['errors']) > 10:
                print(f"  ... 还有 {len(self.stats['errors']) - 10} 个错误")


def find_duplicate_files(directory):
    """查找重复文件"""
    print(f"\n=== 查找重复文件: {directory} ===")
    
    from collections import defaultdict
    import hashlib
    
    def get_file_hash(filepath):
        """计算文件MD5哈希"""
        hash_md5 = hashlib.md5()
        try:
            with open(filepath, "rb") as f:
                for chunk in iter(lambda: f.read(4096), b""):
                    hash_md5.update(chunk)
            return hash_md5.hexdigest()
        except:
            return None
    
    file_hashes = defaultdict(list)
    
    # 遍历文件
    for file_path in Path(directory).rglob('*'):
        if file_path.is_file():
            file_hash = get_file_hash(file_path)
            if file_hash:
                file_hashes[file_hash].append(file_path)
    
    # 显示重复文件
    duplicates = {k: v for k, v in file_hashes.items() if len(v) > 1}
    
    if duplicates:
        print(f"\n发现 {len(duplicates)} 组重复文件:")
        for file_hash, files in duplicates.items():
            print(f"\n哈希: {file_hash[:16]}...")
            for i, file in enumerate(files, 1):
                size = os.path.getsize(file) / 1024  # KB
                print(f"  {i}. {file} ({size:.1f} KB)")
    else:
        print("未发现重复文件")
    
    return duplicates


def clean_empty_folders(directory):
    """清理空文件夹"""
    print(f"\n=== 清理空文件夹: {directory} ===")
    
    removed_count = 0
    
    for root, dirs, files in os.walk(directory, topdown=False):
        for dir_name in dirs:
            dir_path = os.path.join(root, dir_name)
            try:
                # 检查是否为空
                if os.path.exists(dir_path) and not os.listdir(dir_path):
                    os.rmdir(dir_path)
                    print(f"🗑️  已删除空文件夹: {dir_path}")
                    removed_count += 1
            except Exception as e:
                print(f"❌ 删除失败 {dir_path}: {e}")
    
    print(f"\n共清理 {removed_count} 个空文件夹")


def batch_rename(directory, pattern="{name}_{index}{ext}"):
    """批量重命名文件"""
    print(f"\n=== 批量重命名: {directory} ===")
    
    files = [f for f in Path(directory).iterdir() if f.is_file()]
    files.sort()
    
    print(f"找到 {len(files)} 个文件")
    print("预览重命名结果:")
    
    for i, file_path in enumerate(files, 1):
        new_name = pattern.format(
            name=file_path.stem,
            index=i,
            ext=file_path.suffix,
            date=datetime.now().strftime('%Y%m%d')
        )
        print(f"  {file_path.name} -> {new_name}")
    
    confirm = input("\n确认重命名? (y/n): ").strip().lower()
    
    if confirm == 'y':
        for i, file_path in enumerate(files, 1):
            new_name = pattern.format(
                name=file_path.stem,
                index=i,
                ext=file_path.suffix,
                date=datetime.now().strftime('%Y%m%d')
            )
            new_path = file_path.parent / new_name
            
            try:
                file_path.rename(new_path)
                print(f"✅ 已重命名: {new_name}")
            except Exception as e:
                print(f"❌ 重命名失败: {e}")
    else:
        print("已取消")


if __name__ == "__main__":
    print("=" * 50)
    print("文件整理自动化工具")
    print("=" * 50)
    
    print("\n请选择功能：")
    print("1. 按文件类型整理")
    print("2. 按日期整理")
    print("3. 按文件大小整理")
    print("4. 查找重复文件")
    print("5. 清理空文件夹")
    print("6. 批量重命名")
    print("0. 退出")
    
    choice = input("\n请输入选项 (0-6): ").strip()
    
    if choice in ['1', '2', '3']:
        source_dir = input("请输入要整理的文件夹路径: ").strip()
        
        if not source_dir:
            print("❌ 路径不能为空")
        elif not os.path.exists(source_dir):
            print(f"❌ 路径不存在: {source_dir}")
        else:
            organize_by = {'1': 'type', '2': 'date', '3': 'size'}[choice]
            organizer = FileOrganizer(source_dir, organize_by)
            
            preview = input("是否先预览? (y/n): ").strip().lower()
            
            if preview == 'y':
                organizer.organize_files(dry_run=True)
                confirm = input("\n确认执行整理? (y/n): ").strip().lower()
                if confirm == 'y':
                    organizer.organize_files(dry_run=False)
            else:
                organizer.organize_files(dry_run=False)
    
    elif choice == '4':
        directory = input("请输入要扫描的文件夹路径: ").strip()
        if directory and os.path.exists(directory):
            find_duplicate_files(directory)
    
    elif choice == '5':
        directory = input("请输入要清理的文件夹路径: ").strip()
        if directory and os.path.exists(directory):
            clean_empty_folders(directory)
    
    elif choice == '6':
        directory = input("请输入文件夹路径: ").strip()
        if directory and os.path.exists(directory):
            print("\n命名模式变量:")
            print("  {name} - 原文件名")
            print("  {index} - 序号")
            print("  {ext} - 扩展名")
            print("  {date} - 当前日期")
            print("\n示例: photo_{index:03d}{ext} -> photo_001.jpg")
            
            pattern = input("请输入命名模式 (默认: {name}_{index}{ext}): ").strip()
            if not pattern:
                pattern = "{name}_{index}{ext}"
            batch_rename(directory, pattern)
    
    else:
        print("退出程序")
