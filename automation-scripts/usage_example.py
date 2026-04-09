"""
自动化工具包使用示例
演示如何调用各个工具类
"""

# ==================== 方式1: 导入整个工具包 ====================
print("=" * 60)
print("方式1: 导入整个工具包")
print("=" * 60)

# 注意：需要将目录名改为合法的Python包名（去掉连字符）
# 或者使用 sys.path 添加路径

import sys
from pathlib import Path

# 添加工具包路径
sys.path.insert(0, str(Path(__file__).parent))

# 现在可以导入工具类了
from mouse_controller import MouseController, click, typewrite, hotkey
from browser_auto import BrowserAuto, search
from excel_helper import ExcelHelper, create_excel, read_excel


# ==================== 鼠标键盘控制示例 ====================
print("\n" + "=" * 60)
print("鼠标键盘控制示例")
print("=" * 60)

def demo_mouse():
    """演示鼠标控制"""
    # 创建控制器实例
    mouse = MouseController()

    # 获取屏幕尺寸
    width, height = mouse.get_screen_size()
    print(f"屏幕尺寸: {width} x {height}")

    # 获取当前鼠标位置
    x, y = mouse.get_position()
    print(f"当前鼠标位置: ({x}, {y})")

    # 移动鼠标到屏幕中心
    center_x, center_y = width // 2, height // 2
    # mouse.move_to(center_x, center_y)  # 取消注释以实际执行

    # 点击
    # mouse.click(center_x, center_y)

    # 输入文字
    # mouse.typewrite("Hello World!")

    # 按下组合键 (复制)
    # mouse.hotkey('ctrl', 'c')

    # 截图
    # mouse.screenshot("screenshot.png")

    # 打开应用
    # mouse.open_application("notepad")

    print("\n鼠标控制方法:")
    print("  - move_to(x, y): 移动到指定位置")
    print("  - click(x, y): 点击")
    print("  - typewrite(text): 输入文字")
    print("  - hotkey('ctrl', 'c'): 组合键")
    print("  - screenshot('img.png'): 截图")
    print("  - open_application('notepad'): 打开应用")

    # 使用便捷函数（无需创建实例）
    # click(100, 100)
    # typewrite("快速输入")
    # hotkey('win', 'r')


demo_mouse()


# ==================== 浏览器自动化示例 ====================
print("\n" + "=" * 60)
print("浏览器自动化示例")
print("=" * 60)

def demo_browser():
    """演示浏览器自动化"""

    print("\n示例1: 使用上下文管理器（推荐）")
    print("-" * 40)
    print("""
with BrowserAuto() as browser:
    browser.open("https://www.baidu.com")
    browser.input_text("id", "kw", "Python教程")
    browser.click("id", "su")
    results = browser.get_baidu_results()
    for r in results[:3]:
        print(r['title'])
""")

    print("\n示例2: 手动管理浏览器")
    print("-" * 40)
    print("""
browser = BrowserAuto()
browser.start()
browser.open("https://www.example.com")
title = browser.get_title()
print(f"页面标题: {title}")
browser.quit()
""")

    print("\n示例3: 百度搜索快捷函数")
    print("-" * 40)
    print("""
from browser_auto import search

results = search("Python自动化", engine="baidu")
for r in results[:5]:
    print(f"标题: {r['title']}")
    print(f"链接: {r['url']}")
""")

    print("\n示例4: 通用登录")
    print("-" * 40)
    print("""
with BrowserAuto() as browser:
    browser.login(
        url="https://example.com/login",
        username="admin",
        password="123456",
        username_selector="username",
        password_selector="password",
        submit_selector="submit-btn",
        by="id"
    )
""")

    # 实际运行示例（取消注释以执行）
    # with BrowserAuto(headless=True) as browser:
    #     browser.open("https://www.baidu.com")
    #     print(f"页面标题: {browser.get_title()}")


demo_browser()


# ==================== Excel操作示例 ====================
print("\n" + "=" * 60)
print("Excel操作示例")
print("=" * 60)

def demo_excel():
    """演示Excel操作"""

    print("\n示例1: 创建新Excel文件")
    print("-" * 40)

    # 创建Excel助手
    excel = ExcelHelper()

    # 写入表头
    headers = ["姓名", "年龄", "部门", "工资"]
    excel.write_row(1, headers)

    # 写入数据
    data = [
        ["张三", 25, "技术部", 15000],
        ["李四", 30, "销售部", 12000],
        ["王五", 28, "技术部", 18000],
    ]
    for i, row in enumerate(data, 2):
        excel.write_row(i, row)

    # 设置样式
    excel.set_header_style()
    excel.add_border(1, 1, len(data) + 1, len(headers))

    # 设置列宽
    for i in range(1, len(headers) + 1):
        excel.set_column_width(i, 15)

    # 保存
    excel.save("员工信息.xlsx")
    print("已创建: 员工信息.xlsx")

    print("\n示例2: 读取Excel文件")
    print("-" * 40)
    print("""
# 加载现有文件
excel = ExcelHelper("员工信息.xlsx")

# 读取所有数据
data = excel.read_all()
print(data)

# 读取特定单元格
value = excel.read_cell(2, 1)  # 第2行第1列
print(f"A2单元格: {value}")

# 转换为DataFrame
df = excel.to_dataframe()
print(df)
""")

    print("\n示例3: 使用便捷函数")
    print("-" * 40)

    # 快速创建
    data = [[1, "产品A", 100], [2, "产品B", 200]]
    create_excel("产品列表.xlsx", data, ["ID", "名称", "数量"])
    print("已创建: 产品列表.xlsx")

    # 快速读取
    # df = read_excel("产品列表.xlsx")
    # print(df)

    print("\n示例4: 修改现有文件")
    print("-" * 40)
    print("""
excel = ExcelHelper("员工信息.xlsx")

# 修改单元格
excel.write_cell(2, 2, 26)  # 修改张三的年龄

# 追加行
excel.append_row(["赵六", 35, "人事部", 10000])

# 保存
excel.save()
""")


demo_excel()


# ==================== 综合示例 ====================
print("\n" + "=" * 60)
print("综合示例：自动化工作流")
print("=" * 60)

def demo_workflow():
    """演示完整工作流"""

    print("""
# 场景：自动抓取网页数据并保存到Excel

from browser_auto import BrowserAuto
from excel_helper import ExcelHelper

def scrape_and_save():
    # 1. 打开浏览器抓取数据
    with BrowserAuto() as browser:
        browser.search_baidu("Python教程")
        results = browser.get_baidu_results(limit=10)
    
    # 2. 保存到Excel
    excel = ExcelHelper()
    excel.write_row(1, ["标题", "链接"])
    
    for i, result in enumerate(results, 2):
        excel.write_row(i, [result['title'], result['url']])
    
    excel.set_header_style()
    excel.save("搜索结果.xlsx")
    print(f"已保存 {len(results)} 条结果")

# 执行
scrape_and_save()
""")

    print("\n" + "=" * 60)
    print("场景：批量处理Excel并生成报告")
    print("=" * 60)
    print("""
import pandas as pd
from excel_helper import ExcelHelper

def batch_process():
    # 读取多个Excel文件
    files = ["data1.xlsx", "data2.xlsx", "data3.xlsx"]
    
    all_data = []
    for file in files:
        df = pd.read_excel(file)
        all_data.append(df)
    
    # 合并数据
    merged = pd.concat(all_data, ignore_index=True)
    
    # 数据分析
    summary = merged.groupby("部门").agg({
        "工资": ["mean", "sum", "count"]
    })
    
    # 保存到新的Excel（多个工作表）
    with pd.ExcelWriter("分析报告.xlsx") as writer:
        merged.to_excel(writer, sheet_name="原始数据", index=False)
        summary.to_excel(writer, sheet_name="统计汇总")
    
    print("分析报告已生成")

batch_process()
""")


demo_workflow()


# ==================== 总结 ====================
print("\n" + "=" * 60)
print("工具类总结")
print("=" * 60)

print("""
1. MouseController - 鼠标键盘控制
   - 移动、点击、拖拽
   - 键盘输入、组合键
   - 截图、图像识别
   - 打开应用程序

2. BrowserAuto - 浏览器自动化
   - 打开网页、查找元素
   - 输入文本、点击按钮
   - 百度搜索快捷方法
   - 通用登录方法

3. ExcelHelper - Excel操作
   - 读写单元格、行列
   - 设置样式、边框、列宽
   - 与pandas互转
   - 创建图表

4. 便捷函数
   - click(), typewrite(), hotkey() - 快速操作
   - search(), fetch_page() - 浏览器快捷操作
   - create_excel(), read_excel() - Excel快捷操作
""")

print("\n提示：")
print("- 所有工具类都支持链式调用（返回self）")
print("- BrowserAuto支持上下文管理器（with语句）")
print("- 可以根据需要扩展更多功能")
