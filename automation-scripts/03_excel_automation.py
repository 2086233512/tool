"""
Excel 自动化操作示例
使用 openpyxl 和 pandas 处理 Excel 文件
"""
import openpyxl
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, Reference
import pandas as pd
import os
from datetime import datetime


def create_sample_excel(filename="sample.xlsx"):
    """创建示例Excel文件"""
    print(f"=== 创建示例Excel文件: {filename} ===")
    
    # 创建工作簿
    wb = Workbook()
    ws = wb.active
    ws.title = "销售数据"
    
    # 设置表头
    headers = ["序号", "产品名称", "销售数量", "单价", "销售额", "销售日期"]
    ws.append(headers)
    
    # 设置表头样式
    header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF", size=12)
    
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")
    
    # 添加示例数据
    sample_data = [
        [1, "笔记本电脑", 50, 5999, 299950, "2024-01-15"],
        [2, "无线鼠标", 200, 89, 17800, "2024-01-16"],
        [3, "机械键盘", 100, 399, 39900, "2024-01-17"],
        [4, "显示器", 80, 1299, 103920, "2024-01-18"],
        [5, "耳机", 150, 299, 44850, "2024-01-19"],
        [6, "U盘", 300, 59, 17700, "2024-01-20"],
        [7, "移动硬盘", 60, 499, 29940, "2024-01-21"],
        [8, "路由器", 40, 299, 11960, "2024-01-22"],
    ]
    
    for row in sample_data:
        ws.append(row)
    
    # 设置列宽
    ws.column_dimensions['A'].width = 8
    ws.column_dimensions['B'].width = 15
    ws.column_dimensions['C'].width = 12
    ws.column_dimensions['D'].width = 10
    ws.column_dimensions['E'].width = 12
    ws.column_dimensions['F'].width = 15
    
    # 添加边框
    thin_border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    
    for row in ws.iter_rows(min_row=1, max_row=len(sample_data)+1, min_col=1, max_col=6):
        for cell in row:
            cell.border = thin_border
            cell.alignment = Alignment(horizontal="center", vertical="center")
    
    # 保存文件
    wb.save(filename)
    print(f"已创建文件: {filename}")
    print(f"包含 {len(sample_data)} 条数据\n")
    return filename


def read_excel_data(filename):
    """读取Excel数据"""
    print(f"=== 读取Excel文件: {filename} ===")
    
    if not os.path.exists(filename):
        print(f"文件不存在: {filename}")
        return None
    
    # 使用 openpyxl 读取
    wb = load_workbook(filename)
    ws = wb.active
    
    print(f"工作表名称: {ws.title}")
    print(f"数据范围: {ws.dimensions}")
    print(f"总行数: {ws.max_row}, 总列数: {ws.max_column}")
    
    # 读取所有数据
    data = []
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row, values_only=True):
        data.append(row)
        print(row)
    
    return data


def modify_excel_data(filename):
    """修改Excel数据"""
    print(f"=== 修改Excel文件: {filename} ===")
    
    wb = load_workbook(filename)
    ws = wb.active
    
    # 添加新数据行
    new_row = [9, "平板电脑", 30, 3299, 98970, "2024-01-23"]
    ws.append(new_row)
    print(f"添加新数据: {new_row}")
    
    # 修改单元格
    ws['B2'] = "游戏笔记本"
    print("修改 B2 单元格为: 游戏笔记本")
    
    # 添加公式
    total_row = ws.max_row + 1
    ws[f'A{total_row}'] = "合计"
    ws[f'C{total_row}'] = f"=SUM(C2:C{total_row-1})"
    ws[f'E{total_row}'] = f"=SUM(E2:E{total_row-1})"
    print(f"在第 {total_row} 行添加合计公式")
    
    # 设置合计行样式
    for col in ['A', 'C', 'E']:
        cell = ws[f'{col}{total_row}']
        cell.font = Font(bold=True, size=11)
        cell.fill = PatternFill(start_color="E7E6E6", end_color="E7E6E6", fill_type="solid")
    
    wb.save(filename)
    print(f"已保存修改到: {filename}\n")


def create_excel_with_chart(filename="chart_example.xlsx"):
    """创建带图表的Excel"""
    print(f"=== 创建带图表的Excel: {filename} ===")
    
    wb = Workbook()
    ws = wb.active
    ws.title = "图表数据"
    
    # 添加数据
    data = [
        ["月份", "销售额", "利润"],
        ["1月", 15000, 3000],
        ["2月", 18000, 4000],
        ["3月", 22000, 5000],
        ["4月", 25000, 6000],
        ["5月", 28000, 7000],
        ["6月", 32000, 8000],
    ]
    
    for row in data:
        ws.append(row)
    
    # 创建柱状图
    chart = BarChart()
    chart.type = "col"
    chart.style = 10
    chart.title = "月度销售与利润"
    chart.y_axis.title = '金额'
    chart.x_axis.title = '月份'
    
    # 设置数据范围
    data_ref = Reference(ws, min_col=2, min_row=1, max_col=3, max_row=7)
    categories = Reference(ws, min_col=1, min_row=2, max_row=7)
    
    chart.add_data(data_ref, titles_from_data=True)
    chart.set_categories(categories)
    chart.shape = 4
    
    # 添加图表到工作表
    ws.add_chart(chart, "E2")
    
    wb.save(filename)
    print(f"已创建带图表的Excel: {filename}\n")


def excel_with_pandas(filename="pandas_example.xlsx"):
    """使用 pandas 处理Excel"""
    print(f"=== 使用 pandas 处理Excel ===")
    
    # 创建示例数据
    data = {
        '姓名': ['张三', '李四', '王五', '赵六', '钱七'],
        '部门': ['技术部', '销售部', '技术部', '人事部', '销售部'],
        '工资': [15000, 12000, 18000, 10000, 13000],
        '入职日期': ['2020-01-15', '2019-03-20', '2021-06-10', '2018-11-05', '2020-09-12'],
        '绩效评级': ['A', 'B', 'A', 'C', 'B']
    }
    
    df = pd.DataFrame(data)
    print("原始数据:")
    print(df)
    print()
    
    # 数据分析
    print("=== 数据分析 ===")
    print(f"平均工资: {df['工资'].mean():.2f}")
    print(f"最高工资: {df['工资'].max()}")
    print(f"最低工资: {df['工资'].min()}")
    print()
    
    # 按部门分组统计
    print("按部门统计:")
    dept_stats = df.groupby('部门').agg({
        '工资': ['mean', 'sum', 'count']
    })
    print(dept_stats)
    print()
    
    # 筛选数据
    print("技术部员工:")
    tech_employees = df[df['部门'] == '技术部']
    print(tech_employees)
    print()
    
    # 排序
    print("按工资排序:")
    sorted_df = df.sort_values('工资', ascending=False)
    print(sorted_df)
    print()
    
    # 保存到Excel（多个工作表）
    with pd.ExcelWriter(filename, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='员工信息', index=False)
        dept_stats.to_excel(writer, sheet_name='部门统计')
        tech_employees.to_excel(writer, sheet_name='技术部', index=False)
        sorted_df.to_excel(writer, sheet_name='工资排序', index=False)
    
    print(f"已保存到: {filename}")
    print("包含工作表: 员工信息、部门统计、技术部、工资排序\n")


def batch_process_excel(input_dir=".", output_dir="./output"):
    """批量处理Excel文件"""
    print("=== 批量处理Excel文件 ===")
    
    # 确保输出目录存在
    os.makedirs(output_dir, exist_ok=True)
    
    # 查找所有Excel文件
    excel_files = [f for f in os.listdir(input_dir) if f.endswith(('.xlsx', '.xls'))]
    
    if not excel_files:
        print(f"在 {input_dir} 目录下未找到Excel文件")
        return
    
    print(f"找到 {len(excel_files)} 个Excel文件")
    
    for file in excel_files:
        input_path = os.path.join(input_dir, file)
        output_path = os.path.join(output_dir, f"processed_{file}")
        
        try:
            # 读取文件
            df = pd.read_excel(input_path)
            
            # 数据处理（示例：添加处理时间列）
            df['处理时间'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
            # 保存处理后的文件
            df.to_excel(output_path, index=False)
            print(f"已处理: {file} -> processed_{file}")
            
        except Exception as e:
            print(f"处理 {file} 时出错: {e}")
    
    print(f"\n批量处理完成，结果保存在: {output_dir}\n")


def merge_excel_files(file_list, output_file="merged.xlsx"):
    """合并多个Excel文件"""
    print(f"=== 合并Excel文件 ===")
    
    all_data = []
    
    for file in file_list:
        if os.path.exists(file):
            try:
                df = pd.read_excel(file)
                df['来源文件'] = os.path.basename(file)
                all_data.append(df)
                print(f"已读取: {file} ({len(df)} 行)")
            except Exception as e:
                print(f"读取 {file} 失败: {e}")
        else:
            print(f"文件不存在: {file}")
    
    if all_data:
        merged_df = pd.concat(all_data, ignore_index=True)
        merged_df.to_excel(output_file, index=False)
        print(f"\n已合并 {len(all_data)} 个文件")
        print(f"总行数: {len(merged_df)}")
        print(f"保存到: {output_file}\n")
    else:
        print("没有可合并的数据")


if __name__ == "__main__":
    print("=" * 50)
    print("Excel 自动化操作演示")
    print("=" * 50)
    
    print("\n请选择要演示的功能：")
    print("1. 创建示例Excel文件")
    print("2. 读取Excel数据")
    print("3. 修改Excel数据")
    print("4. 创建带图表的Excel")
    print("5. 使用 pandas 处理Excel")
    print("6. 批量处理Excel文件")
    print("7. 合并多个Excel文件")
    print("0. 退出")
    
    choice = input("\n请输入选项 (0-7): ").strip()
    
    if choice == "1":
        create_sample_excel()
    elif choice == "2":
        filename = input("请输入文件名 (默认: sample.xlsx): ").strip() or "sample.xlsx"
        read_excel_data(filename)
    elif choice == "3":
        filename = input("请输入文件名 (默认: sample.xlsx): ").strip() or "sample.xlsx"
        if not os.path.exists(filename):
            create_sample_excel(filename)
        modify_excel_data(filename)
    elif choice == "4":
        create_excel_with_chart()
    elif choice == "5":
        excel_with_pandas()
    elif choice == "6":
        input_dir = input("输入目录 (默认: .): ").strip() or "."
        batch_process_excel(input_dir)
    elif choice == "7":
        files_input = input("请输入要合并的文件名，用逗号分隔: ").strip()
        if files_input:
            file_list = [f.strip() for f in files_input.split(",")]
            merge_excel_files(file_list)
    else:
        print("退出程序")
