"""
Excel 操作工具
功能：封装 openpyxl 和 pandas 提供简洁的Excel操作接口
"""
import openpyxl
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, Reference
from openpyxl.utils.dataframe import dataframe_to_rows
import pandas as pd
from typing import List, Dict, Any, Optional, Tuple, Union
from pathlib import Path
import os


class ExcelHelper:
    """Excel操作助手类"""

    def __init__(self, filepath: Optional[str] = None):
        """
        初始化Excel助手

        Args:
            filepath: Excel文件路径，None则创建新工作簿
        """
        self.filepath = filepath
        self.workbook: Optional[Workbook] = None
        self.worksheet = None

        if filepath and os.path.exists(filepath):
            self.load(filepath)
        else:
            self.create_new()

    def create_new(self):
        """创建新工作簿"""
        self.workbook = Workbook()
        self.worksheet = self.workbook.active
        return self

    def load(self, filepath: str):
        """加载现有文件"""
        self.filepath = filepath
        self.workbook = load_workbook(filepath)
        self.worksheet = self.workbook.active
        return self

    def save(self, filepath: Optional[str] = None):
        """保存文件"""
        save_path = filepath or self.filepath
        if not save_path:
            raise ValueError("请提供文件路径")
        self.workbook.save(save_path)
        self.filepath = save_path
        return self

    def set_active_sheet(self, name: str):
        """设置活动工作表"""
        if name in self.workbook.sheetnames:
            self.worksheet = self.workbook[name]
        else:
            self.worksheet = self.workbook.create_sheet(title=name)
        return self

    def create_sheet(self, name: str, index: Optional[int] = None):
        """创建工作表"""
        if index is not None:
            self.workbook.create_sheet(title=name, index=index)
        else:
            self.workbook.create_sheet(title=name)
        return self

    # ===== 数据操作 =====

    def write_cell(self, row: int, column: int, value: Any):
        """写入单元格"""
        self.worksheet.cell(row=row, column=column, value=value)
        return self

    def read_cell(self, row: int, column: int) -> Any:
        """读取单元格"""
        return self.worksheet.cell(row=row, column=column).value

    def write_row(self, row: int, data: List[Any], start_column: int = 1):
        """写入一行数据"""
        for i, value in enumerate(data):
            self.write_cell(row, start_column + i, value)
        return self

    def write_column(self, column: int, data: List[Any], start_row: int = 1):
        """写入一列数据"""
        for i, value in enumerate(data):
            self.write_cell(start_row + i, column, value)
        return self

    def append_row(self, data: List[Any]):
        """追加一行数据"""
        self.worksheet.append(data)
        return self

    def read_row(self, row: int, start_column: int = 1, end_column: Optional[int] = None) -> List[Any]:
        """读取一行数据"""
        if end_column is None:
            end_column = self.worksheet.max_column
        return [self.read_cell(row, col) for col in range(start_column, end_column + 1)]

    def read_column(self, column: int, start_row: int = 1, end_row: Optional[int] = None) -> List[Any]:
        """读取一列数据"""
        if end_row is None:
            end_row = self.worksheet.max_row
        return [self.read_cell(row, column) for row in range(start_row, end_row + 1)]

    def read_all(self) -> List[List[Any]]:
        """读取所有数据"""
        data = []
        for row in self.worksheet.iter_rows(values_only=True):
            data.append(list(row))
        return data

    def write_dataframe(self, df: pd.DataFrame, header: bool = True, index: bool = False):
        """写入DataFrame"""
        for r_idx, row in enumerate(dataframe_to_rows(df, index=index, header=header), 1):
            for c_idx, value in enumerate(row, 1):
                self.write_cell(r_idx, c_idx, value)
        return self

    def to_dataframe(self, header_row: int = 1) -> pd.DataFrame:
        """转换为DataFrame"""
        data = self.read_all()
        if header_row > 0 and data:
            headers = data[header_row - 1]
            data = data[header_row:]
            return pd.DataFrame(data, columns=headers)
        return pd.DataFrame(data)

    # ===== 样式设置 =====

    def set_header_style(self, row: int = 1, bg_color: str = "4472C4", font_color: str = "FFFFFF"):
        """设置表头样式"""
        fill = PatternFill(start_color=bg_color, end_color=bg_color, fill_type="solid")
        font = Font(bold=True, color=font_color, size=12)
        alignment = Alignment(horizontal="center", vertical="center")

        for cell in self.worksheet[row]:
            cell.fill = fill
            cell.font = font
            cell.alignment = alignment
        return self

    def set_column_width(self, column: Union[str, int], width: float):
        """设置列宽"""
        if isinstance(column, int):
            column = openpyxl.utils.get_column_letter(column)
        self.worksheet.column_dimensions[column].width = width
        return self

    def add_border(self, start_row: int, start_col: int, end_row: int, end_col: int):
        """添加边框"""
        border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )
        for row in range(start_row, end_row + 1):
            for col in range(start_col, end_col + 1):
                self.worksheet.cell(row=row, column=col).border = border
        return self

    # ===== 快捷功能 =====

    def create_sample_data(self, filename: str = "sample.xlsx"):
        """创建示例数据"""
        headers = ["序号", "产品", "数量", "单价", "金额"]
        data = [
            [1, "产品A", 100, 50, 5000],
            [2, "产品B", 200, 30, 6000],
            [3, "产品C", 150, 40, 6000],
        ]

        self.write_row(1, headers)
        for i, row_data in enumerate(data, 2):
            self.write_row(i, row_data)

        self.set_header_style()
        self.add_border(1, 1, len(data) + 1, len(headers))

        for i in range(1, len(headers) + 1):
            self.set_column_width(i, 12)

        self.save(filename)
        return self


# 便捷函数
def create_excel(filename: str, data: List[List[Any]], headers: Optional[List[str]] = None):
    """
    快速创建Excel文件

    Args:
        filename: 文件名
        data: 数据列表
        headers: 表头
    """
    helper = ExcelHelper()

    if headers:
        helper.write_row(1, headers)
        helper.set_header_style()
        start_row = 2
    else:
        start_row = 1

    for i, row in enumerate(data, start_row):
        helper.write_row(i, row)

    helper.save(filename)
    return helper


def read_excel(filename: str, sheet_name: Optional[str] = None) -> pd.DataFrame:
    """
    快速读取Excel为DataFrame

    Args:
        filename: 文件名
        sheet_name: 工作表名

    Returns:
        DataFrame
    """
    if sheet_name:
        return pd.read_excel(filename, sheet_name=sheet_name)
    return pd.read_excel(filename)


def merge_excel_files(files: List[str], output: str):
    """
    合并多个Excel文件

    Args:
        files: 文件列表
        output: 输出文件
    """
    all_data = []
    for file in files:
        df = pd.read_excel(file)
        df['来源文件'] = os.path.basename(file)
        all_data.append(df)

    merged = pd.concat(all_data, ignore_index=True)
    merged.to_excel(output, index=False)
    return merged


if __name__ == "__main__":
    print("Excel工具演示")
    print("=" * 40)

    # 示例1: 创建Excel
    print("\n示例1: 创建Excel")
    helper = ExcelHelper()
    helper.create_sample_data("demo.xlsx")
    print("已创建 demo.xlsx")

    # 示例2: 使用便捷函数
    print("\n示例2: 快速创建")
    data = [[1, "张三", 100], [2, "李四", 200]]
    create_excel("quick.xlsx", data, ["ID", "姓名", "分数"])
    print("已创建 quick.xlsx")
