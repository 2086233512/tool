-- ----------------------------
-- 工作流表
-- ----------------------------
DROP TABLE IF EXISTS `sys_workflow`;
CREATE TABLE `sys_workflow` (
  `workflow_id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '工作流ID',
  `workflow_name` varchar(100) NOT NULL COMMENT '工作流名称',
  `description` varchar(500) DEFAULT NULL COMMENT '工作流描述',
  `nodes` text COMMENT '节点配置（JSON格式）',
  `connections` text COMMENT '连接关系（JSON格式）',
  `status` char(1) DEFAULT '0' COMMENT '状态（0正常 1停用）',
  `create_by` varchar(64) DEFAULT '' COMMENT '创建者',
  `create_time` datetime DEFAULT NULL COMMENT '创建时间',
  `update_by` varchar(64) DEFAULT '' COMMENT '更新者',
  `update_time` datetime DEFAULT NULL COMMENT '更新时间',
  `remark` varchar(500) DEFAULT NULL COMMENT '备注',
  PRIMARY KEY (`workflow_id`)
) ENGINE=InnoDB AUTO_INCREMENT=1 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci COMMENT='工作流表';

-- ----------------------------
-- 工作流节点表
-- ----------------------------
DROP TABLE IF EXISTS `sys_workflow_node`;
CREATE TABLE `sys_workflow_node` (
  `node_id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '节点ID',
  `node_type` varchar(50) NOT NULL COMMENT '节点类型',
  `node_name` varchar(100) NOT NULL COMMENT '节点名称',
  `category` varchar(50) DEFAULT NULL COMMENT '节点类别',
  `description` varchar(500) DEFAULT NULL COMMENT '节点描述',
  `parameters` text COMMENT '参数定义（JSON格式）',
  `python_path` varchar(255) DEFAULT NULL COMMENT 'Python脚本路径',
  `status` char(1) DEFAULT '0' COMMENT '状态（0正常 1停用）',
  `create_by` varchar(64) DEFAULT '' COMMENT '创建者',
  `create_time` datetime DEFAULT NULL COMMENT '创建时间',
  `update_by` varchar(64) DEFAULT '' COMMENT '更新者',
  `update_time` datetime DEFAULT NULL COMMENT '更新时间',
  `remark` varchar(500) DEFAULT NULL COMMENT '备注',
  PRIMARY KEY (`node_id`),
  UNIQUE KEY `uk_node_type` (`node_type`)
) ENGINE=InnoDB AUTO_INCREMENT=1 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci COMMENT='工作流节点表';

-- ----------------------------
-- 工作流执行记录表
-- ----------------------------
DROP TABLE IF EXISTS `sys_workflow_execution`;
CREATE TABLE `sys_workflow_execution` (
  `execution_id` bigint(20) NOT NULL AUTO_INCREMENT COMMENT '执行ID',
  `workflow_id` bigint(20) NOT NULL COMMENT '工作流ID',
  `workflow_name` varchar(100) NOT NULL COMMENT '工作流名称',
  `status` char(1) DEFAULT '0' COMMENT '执行状态（0执行中 1成功 2失败）',
  `logs` text COMMENT '执行日志',
  `start_time` datetime DEFAULT NULL COMMENT '开始时间',
  `end_time` datetime DEFAULT NULL COMMENT '结束时间',
  `create_by` varchar(64) DEFAULT '' COMMENT '创建者',
  `create_time` datetime DEFAULT NULL COMMENT '创建时间',
  `remark` varchar(500) DEFAULT NULL COMMENT '备注',
  PRIMARY KEY (`execution_id`)
) ENGINE=InnoDB AUTO_INCREMENT=1 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci COMMENT='工作流执行记录表';

-- ----------------------------
-- 初始化节点数据
-- ----------------------------
INSERT INTO `sys_workflow_node` (`node_type`, `node_name`, `category`, `description`, `parameters`, `python_path`, `status`, `create_by`, `create_time`) VALUES
('browser_open', '打开网页', '浏览器', '打开指定URL的网页', '{"url":{"type":"string","label":"URL","default":"https://www.baidu.com","required":true}}', 'nodes/browser/open.py', '0', 'admin', NOW()),
('browser_search', '搜索', '浏览器', '在当前网页搜索', '{"search_query":{"type":"string","label":"搜索关键词","default":"","required":true}}', 'nodes/browser/search.py', '0', 'admin', NOW()),
('browser_click', '点击元素', '浏览器', '点击页面元素', '{"selector_type":{"type":"select","label":"选择器类型","options":["id","name","class_name","css_selector","xpath"],"default":"id","required":true},"selector":{"type":"string","label":"选择器","default":"","required":true}}', 'nodes/browser/click.py', '0', 'admin', NOW()),
('browser_input', '输入文本', '浏览器', '在输入框中输入文本', '{"selector_type":{"type":"select","label":"选择器类型","options":["id","name","class_name","css_selector","xpath"],"default":"id","required":true},"selector":{"type":"string","label":"选择器","default":"","required":true},"input_text":{"type":"string","label":"输入文本","default":"","required":true}}', 'nodes/browser/input.py', '0', 'admin', NOW()),
('excel_create', '创建Excel', '办公', '创建新的Excel文件', '{"file_path":{"type":"string","label":"文件路径","default":"output.xlsx","required":true}}', 'nodes/excel/create.py', '0', 'admin', NOW()),
('excel_read', '读取Excel', '办公', '读取Excel文件数据', '{"file_path":{"type":"string","label":"文件路径","default":"data.xlsx","required":true}}', 'nodes/excel/read.py', '0', 'admin', NOW()),
('mouse_click', '鼠标点击', '系统', '模拟鼠标点击', '{"x":{"type":"number","label":"X坐标","default":0,"required":true},"y":{"type":"number","label":"Y坐标","default":0,"required":true},"button":{"type":"select","label":"鼠标按钮","options":["left","right","middle"],"default":"left","required":true}}', 'nodes/system/mouse.py', '0', 'admin', NOW()),
('keyboard_input', '键盘输入', '系统', '模拟键盘输入', '{"text":{"type":"string","label":"输入文本","default":"","required":true}}', 'nodes/system/keyboard.py', '0', 'admin', NOW()),
('hotkey', '快捷键', '系统', '执行快捷键组合', '{"hotkey":{"type":"string","label":"快捷键","default":"ctrl,c","required":true}}', 'nodes/system/hotkey.py', '0', 'admin', NOW()),
('file_read', '读取文件', '文件', '读取文件内容', '{"file_path":{"type":"string","label":"文件路径","default":"input.txt","required":true}}', 'nodes/file/read.py', '0', 'admin', NOW()),
('file_write', '写入文件', '文件', '写入内容到文件', '{"file_path":{"type":"string","label":"文件路径","default":"output.txt","required":true},"content":{"type":"text","label":"内容","default":"","required":true}}', 'nodes/file/write.py', '0', 'admin', NOW());
