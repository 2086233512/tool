"""
可视化工作流编辑器
功能：通过拖放方式创建、编辑和运行自动化工作流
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
    QScrollArea, QGraphicsView, QGraphicsScene, QGraphicsItem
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


class BrowserNode(WorkflowNode):
    """浏览器操作节点"""
    def __init__(self):
        super().__init__("浏览器操作", "网络")
        self.parameters = {
            'url': 'https://www.baidu.com',
            'action': 'open',  # open, search, click, input
            'search_query': 'Python教程',
            'selector': '',
            'input_text': ''
        }

    def execute(self, context):
        from browser_auto import BrowserAuto
        
        with BrowserAuto() as browser:
            action = self.parameters['action']
            
            if action == 'open':
                browser.open(self.parameters['url'])
                context['browser'] = browser
                return f"已打开: {self.parameters['url']}"
            
            elif action == 'search':
                if 'browser' in context:
                    browser = context['browser']
                browser.search_baidu(self.parameters['search_query'])
                results = browser.get_baidu_results(limit=3)
                context['search_results'] = results
                return f"搜索完成，找到 {len(results)} 个结果"
            
            elif action == 'click':
                if 'browser' in context:
                    browser = context['browser']
                success = browser.click('css_selector', self.parameters['selector'])
                return f"点击 {'成功' if success else '失败'}"
            
            elif action == 'input':
                if 'browser' in context:
                    browser = context['browser']
                success = browser.input_text('css_selector', self.parameters['selector'], 
                                         self.parameters['input_text'])
                return f"输入 {'成功' if success else '失败'}"


class ExcelNode(WorkflowNode):
    """Excel操作节点"""
    def __init__(self):
        super().__init__("Excel操作", "办公")
        self.parameters = {
            'file_path': 'output.xlsx',
            'action': 'create',  # create, read, write
            'data': [['姓名', '年龄'], ['张三', 25], ['李四', 30]],
            'sheet_name': 'Sheet1'
        }

    def execute(self, context):
        from excel_helper import ExcelHelper, create_excel, read_excel
        
        action = self.parameters['action']
        
        if action == 'create':
            create_excel(self.parameters['file_path'], 
                        self.parameters['data'])
            return f"已创建Excel文件: {self.parameters['file_path']}"
        
        elif action == 'read':
            df = read_excel(self.parameters['file_path'])
            context['excel_data'] = df.to_dict('records')
            return f"已读取Excel文件: {self.parameters['file_path']}"


class MouseNode(WorkflowNode):
    """鼠标键盘操作节点"""
    def __init__(self):
        super().__init__("鼠标键盘", "系统")
        self.parameters = {
            'action': 'click',  # click, typewrite, hotkey
            'x': 500,
            'y': 500,
            'text': 'Hello World',
            'keys': 'ctrl,c'
        }

    def execute(self, context):
        from mouse_controller import MouseController, click, typewrite, hotkey
        
        action = self.parameters['action']
        
        if action == 'click':
            click(self.parameters['x'], self.parameters['y'])
            return f"已点击 ({self.parameters['x']}, {self.parameters['y']})"
        
        elif action == 'typewrite':
            typewrite(self.parameters['text'])
            return f"已输入: {self.parameters['text']}"
        
        elif action == 'hotkey':
            keys = self.parameters['keys'].split(',')
            hotkey(*keys)
            return f"已执行快捷键: {self.parameters['keys']}"


class FileNode(WorkflowNode):
    """文件操作节点"""
    def __init__(self):
        super().__init__("文件操作", "系统")
        self.parameters = {
            'action': 'read',  # read, write, copy
            'file_path': 'input.txt',
            'content': 'Hello World',
            'destination': 'output.txt'
        }

    def execute(self, context):
        action = self.parameters['action']
        
        if action == 'read':
            if os.path.exists(self.parameters['file_path']):
                with open(self.parameters['file_path'], 'r', encoding='utf-8') as f:
                    content = f.read()
                context['file_content'] = content
                return f"已读取文件: {self.parameters['file_path']}"
            return f"文件不存在: {self.parameters['file_path']}"
        
        elif action == 'write':
            with open(self.parameters['file_path'], 'w', encoding='utf-8') as f:
                f.write(self.parameters['content'])
            return f"已写入文件: {self.parameters['file_path']}"


class NodeItem(QGraphicsItem):
    """画布上的节点项"""
    def __init__(self, node_type, node_name, position):
        super().__init__()
        self.node_type = node_type
        self.node_name = node_name
        self.position = position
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
        painter.drawText(20, 50, f"类型: {self.node_type}")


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


class WorkflowEditor(QMainWindow):
    """工作流编辑器主窗口"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("自动化工作流编辑器")
        self.setGeometry(100, 100, 1200, 800)
        
        # 初始化工作流
        self.workflow = {
            'name': '新工作流',
            'nodes': [],
            'connections': []
        }
        
        # 注册节点类型
        self.node_types = {
            'browser': BrowserNode,
            'excel': ExcelNode,
            'mouse': MouseNode,
            'file': FileNode
        }
        
        # 节点项映射
        self.node_items = {}
        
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
        self.property_tab.addTab(QWidget(), "节点属性")
        self.property_tab.addTab(QWidget(), "工作流属性")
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
            node_item = NodeItem(node_type, node.name, (scene_pos.x(), scene_pos.y()))
            self.scene.addItem(node_item)
            self.node_items[len(self.workflow['nodes']) - 1] = node_item
    
    def run_workflow(self):
        """运行工作流"""
        self.log_output.clear()
        self.log_output.append(f"[{datetime.now().strftime('%H:%M:%S')}] 开始运行工作流: {self.workflow['name']}")
        
        context = {}
        success = True
        
        # 按顺序执行节点
        for node_data in self.workflow['nodes']:
            node_type = node_data.get('type')
            if node_type in self.node_types:
                node = self.node_types[node_type]()
                node.from_dict(node_data)
                
                try:
                    result = node.execute(context)
                    self.log_output.append(f"[{datetime.now().strftime('%H:%M:%S')}] ✅ {node.name}: {result}")
                except Exception as e:
                    self.log_output.append(f"[{datetime.now().strftime('%H:%M:%S')}] ❌ {node.name}: 错误 - {str(e)}")
                    success = False
                    break
        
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
                        node_item = NodeItem(node_type, node.name, position)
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
