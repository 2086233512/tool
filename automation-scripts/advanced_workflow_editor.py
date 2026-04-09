"""
高级可视化工作流编辑器
功能：支持节点排序、精细操作节点和可视化参数配置
"""
import sys
import json
import os
from pathlib import Path
from datetime import datetime

# 添加当前目录到路径
sys.path.insert(0, str(Path(__file__).parent))

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QPushButton, QListWidget, QListWidgetItem, QTextEdit, QLabel,
    QFileDialog, QTreeWidget, QTreeWidgetItem, QTabWidget,
    QLineEdit, QGridLayout, QMessageBox, QSplitter, QFrame,
    QScrollArea, QGraphicsView, QGraphicsScene, QGraphicsItem,
    QFormLayout, QComboBox, QSpinBox, QDoubleSpinBox, QCheckBox,
    QMenu
)
from PyQt5.QtCore import Qt, QMimeData, QPoint, QRectF, QByteArray
from PyQt5.QtGui import QDrag, QIcon, QColor, QPen, QBrush


class WorkflowNode:
    """工作流节点基类"""
    def __init__(self, name, category, inputs=None, outputs=None):
        self.name = name
        self.category = category
        self.inputs = inputs or []
        self.outputs = outputs or []
        self.parameters = {}
        self.position = (0, 0)

    def to_dict(self):
        """转换为字典"""
        return {
            'name': self.name,
            'category': self.category,
            'inputs': self.inputs,
            'outputs': self.outputs,
            'parameters': self.parameters,
            'position': self.position
        }

    def from_dict(self, data):
        """从字典加载"""
        self.name = data.get('name', self.name)
        self.category = data.get('category', self.category)
        self.inputs = data.get('inputs', self.inputs)
        self.outputs = data.get('outputs', self.outputs)
        self.parameters = data.get('parameters', self.parameters)
        self.position = data.get('position', self.position)

    def execute(self, context):
        """执行节点"""
        pass

    def get_parameter_widgets(self):
        """获取参数配置控件"""
        return {}


# ===== 浏览器操作节点 =====
class BrowserOpenNode(WorkflowNode):
    """浏览器打开网页节点"""
    def __init__(self):
        super().__init__("打开网页", "浏览器")
        self.parameters = {
            'url': 'https://www.baidu.com'
        }

    def execute(self, context):
        from browser_auto import BrowserAuto
        
        try:
            # 不使用with语句，让浏览器在工作流执行期间保持打开
            browser = BrowserAuto(headless=False)
            browser.start()
            browser.open(self.parameters['url'])
            context['browser'] = browser
            import time
            time.sleep(2)
            return f"已打开: {self.parameters['url']}"
        except Exception as e:
            return f"错误: {str(e)}"

    def get_parameter_widgets(self):
        return {
            'url': {'type': 'lineedit', 'label': 'URL', 'default': self.parameters['url']}
        }


class BrowserSearchNode(WorkflowNode):
    """浏览器搜索节点"""
    def __init__(self):
        super().__init__("搜索", "浏览器")
        self.parameters = {
            'query': 'Python教程'
        }

    def execute(self, context):
        from browser_auto import BrowserAuto
        
        try:
            if 'browser' in context:
                browser = context['browser']
            else:
                browser = BrowserAuto(headless=False).start()
                context['browser'] = browser
            
            browser.search_baidu(self.parameters['query'])
            results = browser.get_baidu_results(limit=3)
            context['search_results'] = results
            import time
            time.sleep(2)
            return f"搜索完成，找到 {len(results)} 个结果"
        except Exception as e:
            return f"错误: {str(e)}"

    def get_parameter_widgets(self):
        return {
            'query': {'type': 'lineedit', 'label': '搜索关键词', 'default': self.parameters['query']}
        }


class BrowserClickNode(WorkflowNode):
    """浏览器点击节点"""
    def __init__(self):
        super().__init__("点击元素", "浏览器")
        self.parameters = {
            'selector': '',
            'by': 'css_selector'
        }

    def execute(self, context):
        try:
            if 'browser' in context:
                browser = context['browser']
                success = browser.click(self.parameters['by'], self.parameters['selector'])
                import time
                time.sleep(1)
                return f"点击 {'成功' if success else '失败'}"
            return "错误：浏览器未初始化"
        except Exception as e:
            return f"错误: {str(e)}"

    def get_parameter_widgets(self):
        return {
            'by': {'type': 'combobox', 'label': '选择器类型', 'options': ['css_selector', 'id', 'name', 'xpath'], 'default': self.parameters['by']},
            'selector': {'type': 'lineedit', 'label': '选择器', 'default': self.parameters['selector']}
        }


class BrowserInputNode(WorkflowNode):
    """浏览器输入节点"""
    def __init__(self):
        super().__init__("输入文本", "浏览器")
        self.parameters = {
            'selector': '',
            'text': '',
            'by': 'css_selector'
        }

    def execute(self, context):
        try:
            if 'browser' in context:
                browser = context['browser']
                success = browser.input_text(self.parameters['by'], self.parameters['selector'], self.parameters['text'])
                import time
                time.sleep(1)
                return f"输入 {'成功' if success else '失败'}"
            return "错误：浏览器未初始化"
        except Exception as e:
            return f"错误: {str(e)}"

    def get_parameter_widgets(self):
        return {
            'by': {'type': 'combobox', 'label': '选择器类型', 'options': ['css_selector', 'id', 'name', 'xpath'], 'default': self.parameters['by']},
            'selector': {'type': 'lineedit', 'label': '选择器', 'default': self.parameters['selector']},
            'text': {'type': 'lineedit', 'label': '输入文本', 'default': self.parameters['text']}
        }


# ===== Excel操作节点 =====
class ExcelCreateNode(WorkflowNode):
    """Excel创建节点"""
    def __init__(self):
        super().__init__("创建Excel", "办公")
        self.parameters = {
            'file_path': 'output.xlsx',
            'data': [['姓名', '年龄'], ['张三', 25], ['李四', 30]]
        }

    def execute(self, context):
        try:
            from excel_helper import create_excel
            create_excel(self.parameters['file_path'], self.parameters['data'])
            return f"已创建Excel文件: {self.parameters['file_path']}"
        except Exception as e:
            return f"错误: {str(e)}"

    def get_parameter_widgets(self):
        return {
            'file_path': {'type': 'lineedit', 'label': '文件路径', 'default': self.parameters['file_path']}
        }


class ExcelReadNode(WorkflowNode):
    """Excel读取节点"""
    def __init__(self):
        super().__init__("读取Excel", "办公")
        self.parameters = {
            'file_path': 'data.xlsx'
        }

    def execute(self, context):
        try:
            from excel_helper import read_excel
            df = read_excel(self.parameters['file_path'])
            context['excel_data'] = df.to_dict('records')
            return f"已读取Excel文件: {self.parameters['file_path']}"
        except Exception as e:
            return f"错误: {str(e)}"

    def get_parameter_widgets(self):
        return {
            'file_path': {'type': 'lineedit', 'label': '文件路径', 'default': self.parameters['file_path']}
        }


# ===== 鼠标键盘节点 =====
class MouseClickNode(WorkflowNode):
    """鼠标点击节点"""
    def __init__(self):
        super().__init__("鼠标点击", "系统")
        self.parameters = {
            'x': 500,
            'y': 500,
            'button': 'left'
        }

    def execute(self, context):
        try:
            from mouse_controller import click
            click(self.parameters['x'], self.parameters['y'])
            return f"已点击 ({self.parameters['x']}, {self.parameters['y']})"
        except Exception as e:
            return f"错误: {str(e)}"

    def get_parameter_widgets(self):
        return {
            'x': {'type': 'spinbox', 'label': 'X坐标', 'default': self.parameters['x'], 'min': 0, 'max': 3840},
            'y': {'type': 'spinbox', 'label': 'Y坐标', 'default': self.parameters['y'], 'min': 0, 'max': 2160},
            'button': {'type': 'combobox', 'label': '鼠标按钮', 'options': ['left', 'right', 'middle'], 'default': self.parameters['button']}
        }


class KeyboardTypeNode(WorkflowNode):
    """键盘输入节点"""
    def __init__(self):
        super().__init__("键盘输入", "系统")
        self.parameters = {
            'text': 'Hello World'
        }

    def execute(self, context):
        try:
            from mouse_controller import typewrite
            typewrite(self.parameters['text'])
            return f"已输入: {self.parameters['text']}"
        except Exception as e:
            return f"错误: {str(e)}"

    def get_parameter_widgets(self):
        return {
            'text': {'type': 'lineedit', 'label': '输入文本', 'default': self.parameters['text']}
        }


class HotkeyNode(WorkflowNode):
    """快捷键节点"""
    def __init__(self):
        super().__init__("快捷键", "系统")
        self.parameters = {
            'keys': 'ctrl,c'
        }

    def execute(self, context):
        try:
            from mouse_controller import hotkey
            keys = self.parameters['keys'].split(',')
            hotkey(*keys)
            return f"已执行快捷键: {self.parameters['keys']}"
        except Exception as e:
            return f"错误: {str(e)}"

    def get_parameter_widgets(self):
        return {
            'keys': {'type': 'lineedit', 'label': '快捷键', 'default': self.parameters['keys'], 'placeholder': '例如: ctrl,c'}
        }


# ===== 文件操作节点 =====
class FileReadNode(WorkflowNode):
    """文件读取节点"""
    def __init__(self):
        super().__init__("读取文件", "文件")
        self.parameters = {
            'file_path': 'input.txt'
        }

    def execute(self, context):
        try:
            if os.path.exists(self.parameters['file_path']):
                with open(self.parameters['file_path'], 'r', encoding='utf-8') as f:
                    content = f.read()
                context['file_content'] = content
                return f"已读取文件: {self.parameters['file_path']}"
            return f"文件不存在: {self.parameters['file_path']}"
        except Exception as e:
            return f"错误: {str(e)}"

    def get_parameter_widgets(self):
        return {
            'file_path': {'type': 'lineedit', 'label': '文件路径', 'default': self.parameters['file_path']}
        }


class FileWriteNode(WorkflowNode):
    """文件写入节点"""
    def __init__(self):
        super().__init__("写入文件", "文件")
        self.parameters = {
            'file_path': 'output.txt',
            'content': 'Hello World'
        }

    def execute(self, context):
        try:
            with open(self.parameters['file_path'], 'w', encoding='utf-8') as f:
                f.write(self.parameters['content'])
            return f"已写入文件: {self.parameters['file_path']}"
        except Exception as e:
            return f"错误: {str(e)}"

    def get_parameter_widgets(self):
        return {
            'file_path': {'type': 'lineedit', 'label': '文件路径', 'default': self.parameters['file_path']},
            'content': {'type': 'lineedit', 'label': '文件内容', 'default': self.parameters['content']}
        }


class NodeItem(QGraphicsItem):
    """画布上的节点项"""
    def __init__(self, node_type, node_name, position, node_index, parent_window):
        super().__init__()
        self.node_type = node_type
        self.node_name = node_name
        self.position = position
        self.node_index = node_index
        self.parent_window = parent_window
        self.setPos(position[0], position[1])
        self.setFlag(QGraphicsItem.ItemIsMovable)
        self.setFlag(QGraphicsItem.ItemIsSelectable)
        self.setFlag(QGraphicsItem.ItemSendsGeometryChanges)
        
    def boundingRect(self):
        return QRectF(0, 0, 150, 80)
    
    def paint(self, painter, option, widget):
        # 绘制节点
        painter.setPen(QPen(QColor(100, 100, 200), 2))
        painter.setBrush(QBrush(QColor(220, 220, 255)))
        painter.drawRect(self.boundingRect())
        
        # 绘制节点名称
        painter.drawText(20, 30, self.node_name)
        painter.drawText(20, 50, f"#{self.node_index}")
    
    def mousePressEvent(self, event):
        """鼠标按下事件"""
        super().mousePressEvent(event)
        # 通知父窗口选择了此节点
        if self.parent_window:
            self.parent_window.select_node(self.node_index - 1)
    
    def contextMenuEvent(self, event):
        """右键菜单事件"""
        menu = QMenu()
        delete_action = menu.addAction("删除节点")
        action = menu.exec_(event.screenPos())
        if action == delete_action and self.parent_window:
            self.parent_window.delete_node(self.node_index - 1)


class NodeListWidget(QListWidget):
    """支持拖拽的节点列表"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setDragEnabled(True)
        self.setSelectionMode(QListWidget.SingleSelection)
    
    def startDrag(self, supportedActions):
        """开始拖拽"""
        item = self.currentItem()
        if item and item.data(Qt.UserRole):
            mime_data = QMimeData()
            mime_data.setText(item.data(Qt.UserRole))
            
            drag = QDrag(self)
            drag.setMimeData(mime_data)
            drag.exec_(Qt.CopyAction)
    
    def mousePressEvent(self, event):
        """鼠标按下事件"""
        super().mousePressEvent(event)
        item = self.itemAt(event.pos())
        if item and item.data(Qt.UserRole):
            self.setCurrentItem(item)


class WorkflowView(QGraphicsView):
    """工作流画布视图"""
    def __init__(self, scene, parent=None):
        super().__init__(scene, parent)
        self.setAcceptDrops(True)
        self.parent_window = parent
        self.setDragMode(QGraphicsView.NoDrag)
    
    def dragEnterEvent(self, event):
        """处理拖入事件"""
        if event.mimeData().hasText():
            event.acceptProposedAction()
    
    def dragMoveEvent(self, event):
        """处理拖拽移动事件"""
        if event.mimeData().hasText():
            event.acceptProposedAction()
    
    def dropEvent(self, event):
        """处理放置事件"""
        if event.mimeData().hasText():
            node_type = event.mimeData().text()
            
            # 获取放置位置
            scene_pos = self.mapToScene(event.pos())
            
            # 通知主窗口
            if hasattr(self.parent_window, 'handle_drop'):
                self.parent_window.handle_drop(node_type, scene_pos)
            
            event.acceptProposedAction()
    
    def keyPressEvent(self, event):
        """键盘事件"""
        if event.key() == Qt.Key_Delete and self.parent_window:
            self.parent_window.delete_selected_node()
        super().keyPressEvent(event)


class WorkflowEditor(QMainWindow):
    """工作流编辑器主窗口"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("高级自动化工作流编辑器")
        self.setGeometry(100, 100, 1200, 800)
        
        # 初始化工作流
        self.workflow = {
            'name': '新工作流',
            'nodes': [],
            'connections': []
        }
        
        # 注册节点类型
        self.node_types = {
            # 浏览器节点
            'browser_open': BrowserOpenNode,
            'browser_search': BrowserSearchNode,
            'browser_click': BrowserClickNode,
            'browser_input': BrowserInputNode,
            # Excel节点
            'excel_create': ExcelCreateNode,
            'excel_read': ExcelReadNode,
            # 系统节点
            'mouse_click': MouseClickNode,
            'keyboard_type': KeyboardTypeNode,
            'hotkey': HotkeyNode,
            # 文件节点
            'file_read': FileReadNode,
            'file_write': FileWriteNode
        }
        
        # 节点项映射
        self.node_items = {}
        self.selected_node = None
        self.selected_node_index = -1
        
        # 创建UI
        self.create_ui()
        
    def create_ui(self):
        """创建用户界面"""
        central_widget = QWidget()
        main_layout = QVBoxLayout(central_widget)
        
        # 顶部：工具栏
        toolbar = QWidget()
        toolbar_layout = QHBoxLayout(toolbar)
        
        self.workflow_name = QLineEdit(self.workflow['name'])
        self.workflow_name.textChanged.connect(self.update_workflow_name)
        toolbar_layout.addWidget(QLabel("工作流名称:"))
        toolbar_layout.addWidget(self.workflow_name)
        
        self.run_btn = QPushButton("运行")
        self.run_btn.clicked.connect(self.run_workflow)
        toolbar_layout.addWidget(self.run_btn)
        
        self.save_btn = QPushButton("保存")
        self.save_btn.clicked.connect(self.save_workflow)
        toolbar_layout.addWidget(self.save_btn)
        
        self.load_btn = QPushButton("加载")
        self.load_btn.clicked.connect(self.load_workflow)
        toolbar_layout.addWidget(self.load_btn)
        
        # 添加删除按钮
        self.delete_btn = QPushButton("删除节点")
        self.delete_btn.clicked.connect(self.delete_selected_node)
        toolbar_layout.addWidget(self.delete_btn)
        
        main_layout.addWidget(toolbar)
        
        # 中间：主要内容
        main_splitter = QSplitter(Qt.Horizontal)
        
        # 左侧：节点库
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)
        left_layout.addWidget(QLabel("节点库"))
        
        self.node_list = NodeListWidget()
        self.populate_node_list()
        left_layout.addWidget(self.node_list)
        
        # 中间：工作流画布
        canvas_widget = QWidget()
        canvas_layout = QVBoxLayout(canvas_widget)
        canvas_layout.addWidget(QLabel("工作流画布"))
        
        self.scene = QGraphicsScene()
        self.scene.setSceneRect(0, 0, 800, 600)
        
        self.view = WorkflowView(self.scene, self)
        canvas_layout.addWidget(self.view)
        
        # 右侧：属性面板
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)
        right_layout.addWidget(QLabel("属性"))
        
        self.property_tab = QTabWidget()
        self.node_property_widget = QWidget()
        self.node_property_layout = QFormLayout(self.node_property_widget)
        self.property_tab.addTab(self.node_property_widget, "节点属性")
        
        self.workflow_property_widget = QWidget()
        self.workflow_property_layout = QFormLayout(self.workflow_property_widget)
        self.property_tab.addTab(self.workflow_property_widget, "工作流属性")
        
        # 工作流属性
        self.workflow_desc = QLineEdit()
        self.workflow_property_layout.addRow(QLabel("描述:"), self.workflow_desc)
        
        right_layout.addWidget(self.property_tab)
        
        main_splitter.addWidget(left_widget)
        main_splitter.addWidget(canvas_widget)
        main_splitter.addWidget(right_widget)
        main_splitter.setSizes([200, 600, 300])
        
        # 底部：日志输出
        self.log_output = QTextEdit()
        self.log_output.setReadOnly(True)
        self.log_output.setPlaceholderText("运行日志将显示在这里...")
        
        main_layout.addWidget(main_splitter)
        main_layout.addWidget(self.log_output)
        
        self.setCentralWidget(central_widget)
    
    def populate_node_list(self):
        """填充节点列表"""
        categories = {}
        
        # 按类别组织节点
        for node_name, node_class in self.node_types.items():
            node = node_class()
            if node.category not in categories:
                categories[node.category] = []
            categories[node.category].append((node_name, node))
        
        # 添加到列表
        for category, nodes in categories.items():
            # 添加类别标题
            category_item = QListWidgetItem(category)
            category_item.setFlags(Qt.ItemIsEnabled)
            category_item.setBackground(QColor(200, 200, 200))
            self.node_list.addItem(category_item)
            
            # 添加节点
            for node_name, node in nodes:
                item = QListWidgetItem(node.name)
                item.setData(Qt.UserRole, node_name)
                self.node_list.addItem(item)
    
    def update_workflow_name(self):
        """更新工作流名称"""
        self.workflow['name'] = self.workflow_name.text()
    
    def handle_drop(self, node_type, scene_pos):
        """处理节点放置"""
        if node_type in self.node_types:
            # 创建节点
            node = self.node_types[node_type]()
            node_data = node.to_dict()
            node_data['type'] = node_type
            node_data['position'] = (int(scene_pos.x()), int(scene_pos.y()))
            
            # 添加到工作流
            self.workflow['nodes'].append(node_data)
            
            # 创建节点项
            node_index = len(self.workflow['nodes']) - 1
            node_item = NodeItem(node_type, node.name, (scene_pos.x(), scene_pos.y()), node_index + 1, self)
            self.scene.addItem(node_item)
            self.node_items[node_index] = node_item
            
            # 更新节点序号
            self.update_node_indices()
            
            # 选择新添加的节点
            self.select_node(node_index)
    
    def update_node_indices(self):
        """更新节点序号"""
        for i, (node_index, node_item) in enumerate(self.node_items.items()):
            # 更新节点序号
            node_item.node_index = i + 1
            # 重新绘制
            node_item.update()
    
    def select_node(self, node_index):
        """选择节点"""
        if 0 <= node_index < len(self.workflow['nodes']):
            self.selected_node_index = node_index
            node_data = self.workflow['nodes'][node_index]
            node_type = node_data.get('type')
            
            if node_type in self.node_types:
                node = self.node_types[node_type]()
                node.from_dict(node_data)
                self.selected_node = node
                self.update_node_properties(node)
    
    def update_node_properties(self, node):
        """更新节点属性面板"""
        # 清空现有控件
        for i in reversed(range(self.node_property_layout.count())):
            widget = self.node_property_layout.takeAt(i).widget()
            if widget:
                widget.deleteLater()
        
        # 添加节点名称
        self.node_property_layout.addRow(QLabel("节点名称:"), QLabel(node.name))
        
        # 添加参数控件
        widgets = node.get_parameter_widgets()
        for param_name, param_info in widgets.items():
            if param_info['type'] == 'lineedit':
                edit = QLineEdit(param_info.get('default', ''))
                if 'placeholder' in param_info:
                    edit.setPlaceholderText(param_info['placeholder'])
                edit.textChanged.connect(lambda text, p=param_name: self.update_parameter(p, text))
                self.node_property_layout.addRow(QLabel(param_info['label']), edit)
            
            elif param_info['type'] == 'combobox':
                combo = QComboBox()
                combo.addItems(param_info['options'])
                if 'default' in param_info:
                    combo.setCurrentText(param_info['default'])
                combo.currentTextChanged.connect(lambda text, p=param_name: self.update_parameter(p, text))
                self.node_property_layout.addRow(QLabel(param_info['label']), combo)
            
            elif param_info['type'] == 'spinbox':
                spin = QSpinBox()
                spin.setRange(param_info.get('min', 0), param_info.get('max', 9999))
                if 'default' in param_info:
                    spin.setValue(param_info['default'])
                spin.valueChanged.connect(lambda value, p=param_name: self.update_parameter(p, value))
                self.node_property_layout.addRow(QLabel(param_info['label']), spin)
            
            elif param_info['type'] == 'checkbox':
                check = QCheckBox()
                check.setChecked(param_info.get('default', False))
                check.stateChanged.connect(lambda state, p=param_name: self.update_parameter(p, bool(state)))
                self.node_property_layout.addRow(QLabel(param_info['label']), check)
    
    def update_parameter(self, param_name, value):
        """更新节点参数"""
        if self.selected_node and self.selected_node_index >= 0:
            self.selected_node.parameters[param_name] = value
            self.workflow['nodes'][self.selected_node_index]['parameters'][param_name] = value
    
    def delete_node(self, node_index):
        """删除节点"""
        if 0 <= node_index < len(self.workflow['nodes']):
            # 从场景中删除节点项
            if node_index in self.node_items:
                node_item = self.node_items[node_index]
                self.scene.removeItem(node_item)
                del self.node_items[node_index]
            
            # 从工作流中删除节点
            del self.workflow['nodes'][node_index]
            
            # 更新节点项索引
            new_node_items = {}
            for i, (old_index, node_item) in enumerate(self.node_items.items()):
                if old_index > node_index:
                    new_node_items[i] = node_item
                else:
                    new_node_items[old_index] = node_item
            self.node_items = new_node_items
            
            # 更新节点序号
            self.update_node_indices()
            
            # 清除选择
            self.selected_node = None
            self.selected_node_index = -1
            
            # 清空属性面板
            for i in reversed(range(self.node_property_layout.count())):
                widget = self.node_property_layout.takeAt(i).widget()
                if widget:
                    widget.deleteLater()
    
    def delete_selected_node(self):
        """删除选中的节点"""
        if self.selected_node_index >= 0:
            self.delete_node(self.selected_node_index)
    
    def run_workflow(self):
        """运行工作流"""
        self.log_output.clear()
        self.log_output.append(f"[{datetime.now().strftime('%H:%M:%S')}] 开始运行工作流: {self.workflow['name']}")
        
        context = {}
        success = True
        
        # 按顺序执行节点
        for i, node_data in enumerate(self.workflow['nodes']):
            node_type = node_data.get('type')
            if node_type in self.node_types:
                node = self.node_types[node_type]()
                node.from_dict(node_data)
                
                try:
                    result = node.execute(context)
                    self.log_output.append(f"[{datetime.now().strftime('%H:%M:%S')}] ✅ #{i+1} {node.name}: {result}")
                except Exception as e:
                    self.log_output.append(f"[{datetime.now().strftime('%H:%M:%S')}] ❌ #{i+1} {node.name}: 错误 - {str(e)}")
                    success = False
                    break
        
        # 清理浏览器
        if 'browser' in context:
            try:
                context['browser'].quit()
            except:
                pass
        
        if success:
            self.log_output.append(f"[{datetime.now().strftime('%H:%M:%S')}] 🎉 工作流执行完成！")
        else:
            self.log_output.append(f"[{datetime.now().strftime('%H:%M:%S')}] ❌ 工作流执行失败")
    
    def save_workflow(self):
        """保存工作流"""
        file_path, _ = QFileDialog.getSaveFileName(
            self, "保存工作流", "", "工作流文件 (*.json)"
        )
        
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as f:
                    json.dump(self.workflow, f, indent=2, ensure_ascii=False)
                QMessageBox.information(self, "成功", f"工作流已保存到: {file_path}")
            except Exception as e:
                QMessageBox.warning(self, "错误", f"保存失败: {str(e)}")
    
    def load_workflow(self):
        """加载工作流"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "加载工作流", "", "工作流文件 (*.json)"
        )
        
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    self.workflow = json.load(f)
                
                self.workflow_name.setText(self.workflow.get('name', '未命名工作流'))
                
                # 清空画布并重新添加节点
                self.scene.clear()
                self.node_items = {}
                
                for i, node_data in enumerate(self.workflow['nodes']):
                    node_type = node_data.get('type')
                    if node_type in self.node_types:
                        position = node_data.get('position', (0, 0))
                        node = self.node_types[node_type]()
                        node_item = NodeItem(node_type, node.name, position, i + 1, self)
                        self.scene.addItem(node_item)
                        self.node_items[i] = node_item
                
                QMessageBox.information(self, "成功", f"工作流已加载: {file_path}")
            except Exception as e:
                QMessageBox.warning(self, "错误", f"加载失败: {str(e)}")


def main():
    """主函数"""
    app = QApplication(sys.argv)
    editor = WorkflowEditor()
    editor.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
