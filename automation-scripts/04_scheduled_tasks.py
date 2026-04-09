"""
定时任务自动化示例
使用 schedule 和 APScheduler 实现定时任务
"""
import schedule
import time
from datetime import datetime
import os
import threading
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
import json


# 任务日志文件
LOG_FILE = "task_log.txt"


def log_message(message):
    """记录日志"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] {message}"
    print(log_entry)
    
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(log_entry + "\n")


def task_reminder():
    """提醒任务"""
    log_message("⏰ 提醒：该休息一下了！")


def task_backup_files():
    """备份文件任务"""
    log_message("📦 开始执行文件备份...")
    # 这里可以添加实际的备份逻辑
    import shutil
    
    source_dir = "./important_files"
    backup_dir = f"./backup/backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    
    if os.path.exists(source_dir):
        try:
            shutil.copytree(source_dir, backup_dir)
            log_message(f"✅ 备份完成: {backup_dir}")
        except Exception as e:
            log_message(f"❌ 备份失败: {e}")
    else:
        log_message(f"⚠️ 源目录不存在: {source_dir}")


def task_clean_temp():
    """清理临时文件"""
    log_message("🧹 开始清理临时文件...")
    
    temp_dirs = [
        os.path.expanduser("~\\AppData\\Local\\Temp"),
        "./temp"
    ]
    
    total_cleaned = 0
    for temp_dir in temp_dirs:
        if os.path.exists(temp_dir):
            try:
                for item in os.listdir(temp_dir):
                    item_path = os.path.join(temp_dir, item)
                    try:
                        if os.path.isfile(item_path):
                            os.remove(item_path)
                            total_cleaned += 1
                        elif os.path.isdir(item_path):
                            import shutil
                            shutil.rmtree(item_path)
                            total_cleaned += 1
                    except:
                        pass
            except Exception as e:
                log_message(f"清理 {temp_dir} 时出错: {e}")
    
    log_message(f"✅ 清理完成，共清理 {total_cleaned} 个项目")


def task_system_info():
    """收集系统信息"""
    log_message("📊 收集系统信息...")
    
    import psutil
    
    # CPU 使用率
    cpu_percent = psutil.cpu_percent(interval=1)
    # 内存使用
    memory = psutil.virtual_memory()
    # 磁盘使用
    disk = psutil.disk_usage('/')
    
    info = {
        "时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "CPU使用率": f"{cpu_percent}%",
        "内存使用": f"{memory.percent}% ({memory.used // (1024**3):.1f}GB / {memory.total // (1024**3):.1f}GB)",
        "磁盘使用": f"{disk.percent}% ({disk.used // (1024**3):.1f}GB / {disk.total // (1024**3):.1f}GB)"
    }
    
    log_message(f"系统状态: {json.dumps(info, ensure_ascii=False)}")


def task_daily_report():
    """生成日报"""
    log_message("📄 生成日报...")
    
    report_file = f"daily_report_{datetime.now().strftime('%Y%m%d')}.txt"
    
    report_content = f"""
日报 - {datetime.now().strftime('%Y年%m月%d日')}
{'=' * 40}
生成时间: {datetime.now().strftime('%H:%M:%S')}

今日任务完成情况:
- 待补充...

系统状态:
- 待补充...

备注:
- 此报告由自动化脚本生成

{'=' * 40}
"""
    
    with open(report_file, "w", encoding="utf-8") as f:
        f.write(report_content)
    
    log_message(f"✅ 日报已生成: {report_file}")


def demo_basic_schedule():
    """基础定时任务演示（使用 schedule 库）"""
    print("\n=== 基础定时任务演示 ===")
    print("使用 schedule 库 - 适合简单定时任务")
    print("按 Ctrl+C 停止\n")
    
    # 清除之前的任务
    schedule.clear()
    
    # 设置定时任务
    schedule.every(10).seconds.do(lambda: log_message("每10秒执行的任务"))
    schedule.every(30).seconds.do(task_reminder)
    schedule.every(1).minutes.do(lambda: log_message("每分钟执行的任务"))
    
    # 特定时间执行
    schedule.every().day.at("09:00").do(lambda: log_message("每天早上9点的任务"))
    schedule.every().day.at("18:00").do(lambda: log_message("每天晚上6点的任务"))
    
    # 每周任务
    schedule.every().monday.at("08:00").do(lambda: log_message("周一早上8点的任务"))
    
    log_message("定时任务已启动...")
    
    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        log_message("定时任务已停止")


def demo_advanced_scheduler():
    """高级定时任务演示（使用 APScheduler）"""
    print("\n=== 高级定时任务演示 ===")
    print("使用 APScheduler 库 - 适合复杂定时任务")
    print("按 Ctrl+C 停止\n")
    
    scheduler = BackgroundScheduler()
    
    # 间隔触发器 - 每30秒
    scheduler.add_job(
        task_system_info,
        'interval',
        seconds=30,
        id='system_info',
        replace_existing=True
    )
    
    # Cron触发器 - 每天的特定时间
    scheduler.add_job(
        task_backup_files,
        CronTrigger(hour=12, minute=0),
        id='backup',
        replace_existing=True
    )
    
    scheduler.add_job(
        task_clean_temp,
        CronTrigger(hour=18, minute=0),
        id='clean_temp',
        replace_existing=True
    )
    
    scheduler.add_job(
        task_daily_report,
        CronTrigger(hour=17, minute=30),
        id='daily_report',
        replace_existing=True
    )
    
    # 启动调度器
    scheduler.start()
    log_message("高级定时任务调度器已启动...")
    
    try:
        # 保持主线程运行
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        scheduler.shutdown()
        log_message("调度器已停止")


def demo_custom_scheduler():
    """自定义定时任务配置"""
    print("\n=== 自定义定时任务配置 ===")
    
    scheduler = BackgroundScheduler()
    
    print("\n可选任务:")
    print("1. 系统信息收集")
    print("2. 文件备份")
    print("3. 清理临时文件")
    print("4. 生成日报")
    print("5. 自定义提醒")
    
    tasks = {
        '1': ('系统信息收集', task_system_info),
        '2': ('文件备份', task_backup_files),
        '3': ('清理临时文件', task_clean_temp),
        '4': ('生成日报', task_daily_report),
        '5': ('自定义提醒', task_reminder)
    }
    
    while True:
        task_choice = input("\n选择要添加的任务 (1-5)，输入 q 完成: ").strip()
        
        if task_choice.lower() == 'q':
            break
        
        if task_choice not in tasks:
            print("无效选择")
            continue
        
        task_name, task_func = tasks[task_choice]
        
        print("\n触发方式:")
        print("1. 间隔执行 (interval)")
        print("2. 定时执行 (cron)")
        print("3. 一次性执行 (date)")
        
        trigger_choice = input("选择触发方式 (1-3): ").strip()
        
        if trigger_choice == '1':
            interval = input("输入间隔秒数: ").strip()
            try:
                scheduler.add_job(
                    task_func,
                    'interval',
                    seconds=int(interval),
                    id=f'{task_name}_{int(time.time())}'
                )
                print(f"✅ 已添加: {task_name}，每 {interval} 秒执行")
            except:
                print("❌ 输入无效")
                
        elif trigger_choice == '2':
            cron_expr = input("输入Cron表达式 (如: 0 9 * * * 表示每天9点): ").strip()
            try:
                parts = cron_expr.split()
                if len(parts) == 5:
                    scheduler.add_job(
                        task_func,
                        CronTrigger(
                            minute=parts[0],
                            hour=parts[1],
                            day=parts[2],
                            month=parts[3],
                            day_of_week=parts[4]
                        ),
                        id=f'{task_name}_{int(time.time())}'
                    )
                    print(f"✅ 已添加: {task_name}，Cron: {cron_expr}")
                else:
                    print("❌ Cron表达式格式错误")
            except Exception as e:
                print(f"❌ 添加失败: {e}")
    
    if scheduler.get_jobs():
        print(f"\n共添加 {len(scheduler.get_jobs())} 个任务")
        print("启动调度器...")
        scheduler.start()
        
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            scheduler.shutdown()
            log_message("调度器已停止")
    else:
        print("没有添加任何任务")


def show_task_manager():
    """任务管理器"""
    print("\n=== 任务管理器 ===")
    
    if not os.path.exists(LOG_FILE):
        print("暂无任务日志")
        return
    
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        logs = f.readlines()
    
    print(f"\n共有 {len(logs)} 条日志记录")
    print("\n最近10条日志:")
    print("-" * 50)
    for log in logs[-10:]:
        print(log.strip())


if __name__ == "__main__":
    print("=" * 50)
    print("定时任务自动化演示")
    print("=" * 50)
    
    print("\n请选择功能：")
    print("1. 基础定时任务演示 (schedule)")
    print("2. 高级定时任务演示 (APScheduler)")
    print("3. 自定义定时任务配置")
    print("4. 查看任务日志")
    print("0. 退出")
    
    choice = input("\n请输入选项 (0-4): ").strip()
    
    if choice == "1":
        demo_basic_schedule()
    elif choice == "2":
        demo_advanced_scheduler()
    elif choice == "3":
        demo_custom_scheduler()
    elif choice == "4":
        show_task_manager()
    else:
        print("退出程序")
