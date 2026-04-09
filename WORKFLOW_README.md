# 工作流编辑器项目文档

## 项目概述

基于 Spring Boot + Vue 的可视化工作流编辑器，支持拖拽式节点编排，Python 脚本执行。

## 已完成的工作

### 1. 数据库表创建 ✅

已在 MySQL 数据库中成功创建三个表，使用 `wyt_` 前缀：

| 表名 | 说明 |
|------|------|
| wyt_workflow | 工作流表 |
| wyt_workflow_node | 工作流节点表 |
| wyt_workflow_execution | 工作流执行记录表 |

**表结构特点：**
- 使用 `wyt_` 前缀命名
- 包含完整的审计字段：`create_by`、`create_time`、`update_by`、`update_time`、`remark`
- 所有字段都有 COMMENT 注释
- 使用 utf8mb4 字符集和 InnoDB 引擎
- 主键使用 bigint(20) AUTO_INCREMENT

**初始化数据：**
- 已预置 11 个常用节点（浏览器、办公、系统、文件等）

### 2. 后端模块结构 ✅

创建了完整的 workflow 模块结构：

```
workflow/
├── pom.xml
├── src/main/java/com/sds/cli/workflow/
│   ├── domain/          # 实体类
│   │   ├── Workflow.java
│   │   ├── WorkflowNode.java
│   │   └── WorkflowExecution.java
│   ├── mapper/          # Mapper 接口
│   │   ├── WorkflowMapper.java
│   │   ├── WorkflowNodeMapper.java
│   │   └── WorkflowExecutionMapper.java
│   ├── service/         # Service 接口
│   │   ├── IWorkflowService.java
│   │   ├── IWorkflowNodeService.java
│   │   └── IWorkflowExecutionService.java
│   └── service/impl/    # Service 实现
│       ├── WorkflowServiceImpl.java
│       ├── WorkflowNodeServiceImpl.java
│       └── WorkflowExecutionServiceImpl.java
└── src/main/resources/
    ├── mapper/workflow/  # MyBatis 映射（使用 MyBatis Plus，不需要XML）
    └── sql/
        └── workflow_tables.sql
```

### 3. 实体类 (Entity) ✅

所有实体类都使用 MyBatis Plus 注解：

| 实体类 | 说明 | 注解 |
|--------|------|------|
| Workflow | 工作流 | @TableName("wyt_workflow") |
| WorkflowNode | 工作流节点 | @TableName("wyt_workflow_node") |
| WorkflowExecution | 执行记录 | @TableName("wyt_workflow_execution") |

**实体类特点：**
- 使用 Lombok @Data 注解，自动生成 getter/setter
- 使用 @EqualsAndHashCode(callSuper = true)
- 使用 @Schema(description = "") 注解（Swagger 文档）
- 使用 @TableId(type = IdType.AUTO) 注解主键
- 使用 @Excel 注解支持 Excel 导入导出
- 继承 BaseEntity 获得审计字段

### 4. Mapper 接口 ✅

所有 Mapper 接口继承 MyBatis Plus 的 BaseMapper：

```java
@Mapper
public interface WorkflowMapper extends BaseMapper<Workflow> {
}
```

**特点：**
- 不需要编写 MyBatis XML 映射文件
- 自动获得 CRUD 方法
- 支持 Lambda 查询

### 5. Service 层 ✅

已创建完整的 Service 层：

**接口：**
- IWorkflowService
- IWorkflowNodeService
- IWorkflowExecutionService

**实现类：**
- WorkflowServiceImpl
- WorkflowNodeServiceImpl
- WorkflowExecutionServiceImpl

**Service 特点：**
- 继承 ServiceImpl<Mapper, Entity>
- 实现 selectXxxList 方法
- 使用 LambdaQueryWrapper 构建查询条件
- 支持模糊查询、精确查询、时间范围查询
- 使用 @Service 注解

## 待完成的工作

### 后端部分
1. **Controller 层**
   - WorkflowController.java
   - WorkflowNodeController.java
   - WorkflowExecutionController.java
   - PythonExecutor.java (Python 执行工具)

2. **集成到主项目**
   - 在 admin/pom.xml 中添加 workflow 模块依赖
   - 在主启动类中添加包扫描

### 前端部分
1. **API 接口文件**
   - workflow.js (API 调用)

2. **Vue 组件**
   - WorkflowEditor.vue (工作流编辑器主组件)
   - NodeLibrary.vue (节点库面板)
   - WorkflowCanvas.vue (画布组件)
   - PropertyPanel.vue (属性面板)

3. **路由配置**
   - 添加工作流相关路由

4. **菜单配置**
   - 在系统菜单中添加工作流入口

### Python 节点库
1. **节点基类**
   - base_node.py

2. **各类节点实现**
   - browser/ (浏览器相关节点)
   - excel/ (Excel相关节点)
   - system/ (系统操作节点)
   - file/ (文件操作节点)

## 数据库表说明

### wyt_workflow (工作流表)
| 字段 | 类型 | 说明 |
|------|------|------|
| workflow_id | bigint(20) | 工作流ID（主键） |
| workflow_name | varchar(100) | 工作流名称 |
| description | varchar(500) | 工作流描述 |
| nodes | text | 节点配置（JSON格式） |
| connections | text | 连接关系（JSON格式） |
| status | char(1) | 状态（0正常 1停用） |
| create_by | varchar(64) | 创建者 |
| create_time | datetime | 创建时间 |
| update_by | varchar(64) | 更新者 |
| update_time | datetime | 更新时间 |
| remark | varchar(500) | 备注 |

### wyt_workflow_node (工作流节点表)
| 字段 | 类型 | 说明 |
|------|------|------|
| node_id | bigint(20) | 节点ID（主键） |
| node_type | varchar(50) | 节点类型（唯一） |
| node_name | varchar(100) | 节点名称 |
| category | varchar(50) | 节点类别 |
| description | varchar(500) | 节点描述 |
| parameters | text | 参数定义（JSON格式） |
| python_path | varchar(255) | Python脚本路径 |
| status | char(1) | 状态（0正常 1停用） |
| create_by | varchar(64) | 创建者 |
| create_time | datetime | 创建时间 |
| update_by | varchar(64) | 更新者 |
| update_time | datetime | 更新时间 |
| remark | varchar(500) | 备注 |

### wyt_workflow_execution (执行记录表)
| 字段 | 类型 | 说明 |
|------|------|------|
| execution_id | bigint(20) | 执行ID（主键） |
| workflow_id | bigint(20) | 工作流ID |
| workflow_name | varchar(100) | 工作流名称 |
| status | char(1) | 执行状态（0执行中 1成功 2失败） |
| logs | text | 执行日志 |
| start_time | datetime | 开始时间 |
| end_time | datetime | 结束时间 |
| create_by | varchar(64) | 创建者 |
| create_time | datetime | 创建时间 |
| remark | varchar(500) | 备注 |

## 技术栈

### 后端
- Spring Boot 3.x
- MyBatis Plus (增强版 MyBatis)
- MySQL
- Lombok (简化代码)
- Swagger/Knife4j (API文档)

### 前端
- Vue 3
- Element Plus
- Vue Flow (工作流画布)
- Axios

### Python
- Python 3.x
- Selenium (浏览器自动化)
- PyAutoGUI (鼠标键盘)
- OpenPyXL (Excel操作)

## 下一步操作

### 1. 数据库已完成 ✅
- 表已创建并初始化数据

### 2. 继续创建后端代码
- 创建 Controller 层
- 集成 workflow 模块到主项目

### 3. 创建前端代码
- 创建 Vue 组件
- 配置路由和菜单

### 4. 创建 Python 节点库
- 实现各类节点

## 项目结构

```
tool/
├── workflow/                     # 工作流模块
│   ├── src/
│   │   ├── main/
│   │   │   ├── java/com/sds/cli/workflow/
│   │   │   │   ├── domain/       # 实体类 ✅
│   │   │   │   │   ├── Workflow.java
│   │   │   │   │   ├── WorkflowNode.java
│   │   │   │   │   └── WorkflowExecution.java
│   │   │   │   ├── mapper/       # Mapper接口 ✅
│   │   │   │   │   ├── WorkflowMapper.java
│   │   │   │   │   ├── WorkflowNodeMapper.java
│   │   │   │   │   └── WorkflowExecutionMapper.java
│   │   │   │   ├── service/      # Service层 ✅
│   │   │   │   │   ├── IWorkflowService.java
│   │   │   │   │   ├── IWorkflowNodeService.java
│   │   │   │   │   ├── IWorkflowExecutionService.java
│   │   │   │   │   └── impl/
│   │   │   │   │       ├── WorkflowServiceImpl.java
│   │   │   │   │       ├── WorkflowNodeServiceImpl.java
│   │   │   │   │       └── WorkflowExecutionServiceImpl.java
│   │   │   │   └── controller/   # Controller层(待创建)
│   │   │   └── resources/
│   │   │       └── sql/
│   │   │           └── workflow_tables.sql ✅
│   │   └── pom.xml ✅
├── front/                        # 前端(待创建)
│   └── src/
│       ├── api/workflow/
│       ├── views/workflow/
│       └── ...
├── python-nodes/                 # Python节点库(待创建)
│   ├── base_node.py
│   ├── browser/
│   ├── excel/
│   ├── system/
│   └── file/
└── WORKFLOW_README.md ✅
```

## 注意事项

1. **表名前缀** - 使用 wyt_ 前缀
2. **MyBatis Plus** - 使用 MyBatis Plus 而不是传统 MyBatis
3. **Lombok** - 使用 Lombok 简化代码
4. **审计字段** - 所有表都有 create_by, create_time, update_by, update_time, remark
5. **字符集** - 使用 utf8mb4 字符集
6. **Python环境** - 需要配置Python环境和依赖
