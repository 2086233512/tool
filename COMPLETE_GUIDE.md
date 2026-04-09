# 全能工作流系统 - 完整使用指南

## 📋 项目概述

这是一个功能完整的可视化工作流自动化系统，支持：
- 🎨 可视化拖拽式工作流编辑
- 🐍 Python脚本自动化执行
- 📦 丰富的节点库（浏览器、文件、系统、视频剪辑等）
- 📊 执行监控和历史记录
- 💾 工作流导入导出

---

## 🏗️ 项目架构

```
/workspace/
├── admin/                    # 后端主应用
├── workflow/                 # 工作流模块（核心）
├── front/                    # 前端Vue应用
├── automation-scripts/       # Python自动化脚本库
│   └── nodes/               # Python节点实现
│       ├── standard_browser_nodes.py    # 浏览器节点
│       ├── file_nodes.py                # 文件操作节点
│       ├── system_nodes.py              # 系统操作节点
│       └── video_nodes.py               # 视频剪辑节点
├── workflow-management-system/  # 独立工作流管理界面
└── README.md
```

---

## 🚀 快速开始

### 前置要求

1. **Java 21+** - 后端运行环境
2. **Node.js 16+** - 前端运行环境
3. **Python 3.8+** - 自动化脚本执行环境
4. **MySQL 8.0+** - 数据库

### 安装步骤

#### 1. 数据库配置

```bash
# 创建数据库
mysql -u root -p
CREATE DATABASE sds_cli DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;

# 导入工作流表结构
mysql -u root -p sds_cli < workflow/src/main/resources/sql/workflow_complete.sql
```

#### 2. 后端配置

修改 `admin/src/main/resources/application.yml` 中的数据库配置：

```yaml
spring:
  datasource:
    url: jdbc:mysql://localhost:3306/sds_cli?useUnicode=true&characterEncoding=utf8
    username: root
    password: your_password
```

启动后端：

```bash
cd admin
mvn spring-boot:run
```

#### 3. 前端配置

```bash
cd front
npm install
npm run dev
```

#### 4. Python依赖安装

```bash
cd automation-scripts
pip install -r requirements.txt
```

---

## 📦 节点库说明

### 1. 浏览器节点 (browser)

| 节点ID | 节点名称 | 功能描述 |
|---------|---------|---------|
| open_browser | 打开浏览器 | 打开浏览器并访问指定URL |
| navigate_to | 导航到URL | 在现有浏览器中导航到新URL |
| click_element | 点击元素 | 点击页面上的元素 |
| input_text | 输入文本 | 在输入框中输入文本 |

### 2. 文件节点 (file)

| 节点ID | 节点名称 | 功能描述 |
|---------|---------|---------|
| file_create_dir | 创建文件夹 | 创建指定路径的文件夹 |
| file_copy | 复制文件 | 复制文件或文件夹 |
| file_move | 移动文件 | 移动或重命名文件/文件夹 |
| file_delete | 删除文件 | 删除文件或文件夹 |
| file_zip | 压缩文件 | 压缩文件或文件夹为ZIP |
| file_unzip | 解压文件 | 解压ZIP文件 |
| file_list | 列出文件 | 列出指定目录下的文件 |

### 3. 系统节点 (system)

| 节点ID | 节点名称 | 功能描述 |
|---------|---------|---------|
| system_open_app | 打开应用程序 | 打开指定的应用程序 |
| system_run_command | 运行命令 | 执行系统命令 |
| system_wait | 等待 | 等待指定时间 |
| system_info | 获取系统信息 | 获取当前系统信息 |

### 4. 视频剪辑节点 (video)

| 节点ID | 节点名称 | 功能描述 |
|---------|---------|---------|
| video_open_editor | 打开剪辑软件 | 打开视频剪辑软件（剪映、Premiere等） |
| video_import_media | 导入素材 | 导入素材到剪辑项目 |
| video_add_to_timeline | 添加到时间轴 | 将素材添加到时间轴 |
| video_add_transition | 添加转场 | 添加转场效果 |
| video_export | 导出视频 | 导出视频文件 |

---

## 🎯 使用示例：视频素材收集与剪辑工作流

### 场景描述

自动完成以下任务：
1. 打开浏览器，访问素材网站
2. 下载素材到指定文件夹
3. 打开剪映软件
4. 导入素材到剪映
5. 等待用户手动剪辑（可选）
6. 导出视频

### 工作流配置示例

```json
{
  "name": "视频素材收集与剪辑",
  "description": "自动下载素材并准备剪辑",
  "nodes": [
    {
      "type": "open_browser",
      "name": "打开浏览器",
      "position": [100, 100],
      "parameters": {
        "url": "https://www.pexels.com/videos/",
        "browser_type": "chrome",
        "headless": false
      }
    },
    {
      "type": "file_create_dir",
      "name": "创建素材文件夹",
      "position": [100, 250],
      "parameters": {
        "dir_path": "D:\\素材\\视频素材"
      }
    },
    {
      "type": "system_wait",
      "name": "等待下载",
      "position": [100, 400],
      "parameters": {
        "seconds": 30
      }
    },
    {
      "type": "video_open_editor",
      "name": "打开剪映",
      "position": [350, 100],
      "parameters": {
        "software": "剪映",
        "wait_seconds": 5
      }
    },
    {
      "type": "video_import_media",
      "name": "导入素材",
      "position": [350, 250],
      "parameters": {
        "media_path": "D:\\素材\\视频素材",
        "recursive": true
      }
    }
  ],
  "connections": []
}
```

---

## 🔧 自定义节点开发

### 创建新节点

1. 在 `automation-scripts/nodes/` 目录下创建新文件

2. 继承 `WorkflowNode` 基类并实现必需方法：

```python
from workflow_node import WorkflowNode
from node_registry import register_node

@register_node
class MyCustomNode(WorkflowNode):
    
    @property
    def node_id(self):
        return "my_custom_node"
    
    @property
    def node_name(self):
        return "我的自定义节点"
    
    @property
    def category(self):
        return "custom"
    
    @property
    def description(self):
        return "这是一个自定义节点"
    
    @property
    def icon(self):
        return "🎯"
    
    @property
    def params_schema(self):
        return {
            "param1": {
                "type": "string",
                "required": True,
                "default": "",
                "description": "参数1描述"
            }
        }
    
    def execute(self, params):
        try:
            param1 = params.get("param1", "")
            
            # 执行你的逻辑
            print(f"执行自定义节点，参数: {param1}")
            
            return {
                "success": True,
                "error_message": None,
                "outputs": {
                    "result": "执行成功"
                }
            }
        except Exception as e:
            return {
                "success": False,
                "error_message": str(e),
                "outputs": {}
            }
```

---

## 📊 数据库表说明

### wf_workflow (工作流表)
存储工作流定义和配置

### wf_execution (工作流执行记录表)
存储每次工作流执行的记录

### wf_node_execution (节点执行记录表)
存储每个节点的执行详情

### wf_node_template (节点模板表)
存储节点模板信息

---

## 🔐 API接口文档

### 工作流管理

- `GET /workflow/workflow/list` - 查询工作流列表
- `GET /workflow/workflow/{id}` - 获取工作流详情
- `POST /workflow/workflow` - 创建工作流
- `PUT /workflow/workflow` - 更新工作流
- `DELETE /workflow/workflow/{ids}` - 删除工作流
- `POST /workflow/workflow/execute/{id}` - 执行工作流

### 执行记录

- `GET /workflow/execution/list` - 查询执行记录列表
- `GET /workflow/execution/{id}` - 获取执行详情

### 节点模板

- `GET /workflow/nodeTemplate/list` - 查询节点模板列表

---

## 🎨 前端功能

### 工作流编辑器

- 📦 左侧节点库 - 按分类展示可用节点
- 🎨 中间画布 - 拖拽编排工作流
- ⚙️ 右侧属性面板 - 配置节点参数
- 📝 底部日志 - 实时显示执行日志

### 工作流列表

- 查看所有工作流
- 创建/编辑/删除工作流
- 导入/导出工作流
- 一键执行工作流

### 执行历史

- 查看所有执行记录
- 查看执行详情和日志
- 重新执行工作流

---

## 🛠️ 常见问题

### Q: Python脚本执行失败怎么办？

A: 检查以下几点：
1. Python环境是否正确安装
2. requirements.txt中的依赖是否已安装
3. 脚本路径配置是否正确
4. 查看后端日志获取详细错误信息

### Q: 如何添加新的节点类型？

A: 参考"自定义节点开发"章节，创建新的Python节点类并使用@register_node装饰器注册。

### Q: 工作流执行时如何实时查看日志？

A: 在工作流编辑器的底部日志面板可以实时查看执行日志，也可以在执行历史页面查看完整日志。

---

## 📚 技术栈

### 后端
- Spring Boot 3.5.4
- Java 21
- MyBatis Plus 3.5.9
- MySQL 8.2.0
- Redis

### 前端
- Vue 3.5.16
- Element Plus 2.9.9
- Vite 6.3.5
- Pinia 3.0.2

### Python
- Python 3.8+
- Selenium (浏览器自动化)
- PyAutoGUI (鼠标键盘)
- OpenPyXL (Excel操作)

---

## 📄 许可证

本项目基于若依(RuoYi)框架开发，遵循MIT许可证。

---

## 🤝 贡献

欢迎提交Issue和Pull Request！

---

## 📞 联系方式

如有问题，请提交Issue或联系项目维护者。
