-- =============================================
-- 完整的工作流自动化系统数据库脚本
-- =============================================

-- 工作流表
DROP TABLE IF EXISTS wf_workflow;
CREATE TABLE wf_workflow (
    workflow_id BIGINT PRIMARY KEY AUTO_INCREMENT COMMENT '工作流ID',
    workflow_name VARCHAR(200) NOT NULL COMMENT '工作流名称',
    description TEXT COMMENT '工作流描述',
    nodes JSON COMMENT '节点配置JSON',
    connections JSON COMMENT '连线配置JSON',
    status TINYINT DEFAULT 1 COMMENT '状态：1-启用 0-禁用',
    version INT DEFAULT 1 COMMENT '版本号',
    create_by VARCHAR(64) COMMENT '创建者',
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    update_by VARCHAR(64) COMMENT '更新者',
    update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    del_flag TINYINT DEFAULT 0 COMMENT '删除标志：0-存在 2-删除',
    INDEX idx_status (status),
    INDEX idx_create_time (create_time)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='工作流表';

-- 工作流执行记录表
DROP TABLE IF EXISTS wf_execution;
CREATE TABLE wf_execution (
    execution_id BIGINT PRIMARY KEY AUTO_INCREMENT COMMENT '执行ID',
    workflow_id BIGINT NOT NULL COMMENT '工作流ID',
    execution_name VARCHAR(200) COMMENT '执行名称',
    status TINYINT DEFAULT 0 COMMENT '状态：0-待执行 1-执行中 2-成功 3-失败 4-已取消',
    start_time DATETIME COMMENT '开始时间',
    end_time DATETIME COMMENT '结束时间',
    duration BIGINT COMMENT '执行时长(毫秒)',
    result JSON COMMENT '执行结果JSON',
    logs TEXT COMMENT '执行日志',
    error_message TEXT COMMENT '错误信息',
    create_by VARCHAR(64) COMMENT '创建者',
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    INDEX idx_workflow_id (workflow_id),
    INDEX idx_status (status),
    INDEX idx_create_time (create_time)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='工作流执行记录表';

-- 节点执行记录表
DROP TABLE IF EXISTS wf_node_execution;
CREATE TABLE wf_node_execution (
    node_execution_id BIGINT PRIMARY KEY AUTO_INCREMENT COMMENT '节点执行ID',
    execution_id BIGINT NOT NULL COMMENT '执行ID',
    node_id VARCHAR(100) NOT NULL COMMENT '节点ID',
    node_type VARCHAR(100) NOT NULL COMMENT '节点类型',
    node_name VARCHAR(200) COMMENT '节点名称',
    status TINYINT DEFAULT 0 COMMENT '状态：0-待执行 1-执行中 2-成功 3-失败',
    start_time DATETIME COMMENT '开始时间',
    end_time DATETIME COMMENT '结束时间',
    duration BIGINT COMMENT '执行时长(毫秒)',
    input_params JSON COMMENT '输入参数',
    output_data JSON COMMENT '输出数据',
    logs TEXT COMMENT '执行日志',
    error_message TEXT COMMENT '错误信息',
    sort_order INT COMMENT '执行顺序',
    INDEX idx_execution_id (execution_id),
    INDEX idx_status (status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='节点执行记录表';

-- 节点模板表
DROP TABLE IF EXISTS wf_node_template;
CREATE TABLE wf_node_template (
    template_id BIGINT PRIMARY KEY AUTO_INCREMENT COMMENT '模板ID',
    template_name VARCHAR(200) NOT NULL COMMENT '模板名称',
    node_type VARCHAR(100) NOT NULL COMMENT '节点类型',
    category VARCHAR(100) COMMENT '分类',
    description TEXT COMMENT '描述',
    params_config JSON COMMENT '参数配置',
    icon VARCHAR(200) COMMENT '图标',
    status TINYINT DEFAULT 1 COMMENT '状态：1-启用 0-禁用',
    create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    INDEX idx_category (category),
    INDEX idx_status (status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='节点模板表';

-- 插入节点模板数据
INSERT INTO wf_node_template (template_name, node_type, category, description, params_config, icon, status) VALUES
('打开网页', 'browser_open', '浏览器', '打开指定URL网页', 
'{"url":{"type":"string","label":"URL","default":"https://www.baidu.com","placeholder":"请输入网页URL"}}',
'el-icon-link', 1),

('搜索', 'browser_search', '浏览器', '在搜索引擎中搜索关键词',
'{"query":{"type":"string","label":"搜索关键词","default":"Python教程","placeholder":"请输入搜索关键词"}}',
'el-icon-search', 1),

('点击元素', 'browser_click', '浏览器', '点击页面元素',
'{"by":{"type":"select","label":"选择器类型","options":["css_selector","id","name","xpath"],"default":"css_selector"},"selector":{"type":"string","label":"选择器","default":"","placeholder":"请输入选择器"}}',
'el-icon-pointer', 1),

('输入文本', 'browser_input', '浏览器', '在输入框中输入文本',
'{"by":{"type":"select","label":"选择器类型","options":["css_selector","id","name","xpath"],"default":"css_selector"},"selector":{"type":"string","label":"选择器","default":"","placeholder":"请输入选择器"},"text":{"type":"string","label":"输入文本","default":"","placeholder":"请输入要输入的文本"}}',
'el-icon-edit', 1),

('下载图片', 'browser_download_image', '浏览器', '下载页面图片',
'{"selector":{"type":"string","label":"图片选择器","default":"img","placeholder":"请输入图片选择器"},"save_path":{"type":"string","label":"保存路径","default":"D:\\素材\\图片\\","placeholder":"请输入保存路径"}}',
'el-icon-picture', 1),

('下载文件', 'browser_download_file', '浏览器', '下载文件',
'{"selector":{"type":"string","label":"下载链接选择器","default":"a[download]","placeholder":"请输入下载链接选择器"},"save_path":{"type":"string","label":"保存路径","default":"D:\\素材\\文件\\","placeholder":"请输入保存路径"}}',
'el-icon-download', 1),

('截图', 'browser_screenshot', '浏览器', '截取页面截图',
'{"save_path":{"type":"string","label":"保存路径","default":"D:\\素材\\截图\\","placeholder":"请输入保存路径"},"full_page":{"type":"boolean","label":"全屏截图","default":true}}',
'el-icon-camera', 1),

('创建文件夹', 'file_create_dir', '文件', '创建文件夹',
'{"dir_path":{"type":"string","label":"文件夹路径","default":"D:\\素材\\","placeholder":"请输入文件夹路径"}}',
'el-icon-folder-add', 1),

('移动文件', 'file_move', '文件', '移动或重命名文件',
'{"source_path":{"type":"string","label":"源文件路径","default":"","placeholder":"请输入源文件路径"},"target_path":{"type":"string","label":"目标路径","default":"","placeholder":"请输入目标路径"}}',
'el-icon-document-copy', 1),

('复制文件', 'file_copy', '文件', '复制文件',
'{"source_path":{"type":"string","label":"源文件路径","default":"","placeholder":"请输入源文件路径"},"target_path":{"type":"string","label":"目标路径","default":"","placeholder":"请输入目标路径"}}',
'el-icon-document', 1),

('删除文件', 'file_delete', '文件', '删除文件或文件夹',
'{"file_path":{"type":"string","label":"文件路径","default":"","placeholder":"请输入文件路径"}}',
'el-icon-delete', 1),

('解压文件', 'file_unzip', '文件', '解压压缩包',
'{"zip_path":{"type":"string","label":"压缩包路径","default":"","placeholder":"请输入压缩包路径"},"extract_path":{"type":"string","label":"解压路径","default":"","placeholder":"请输入解压路径"}}',
'el-icon-files', 1),

('压缩文件', 'file_zip', '文件', '压缩文件或文件夹',
'{"source_path":{"type":"string","label":"源路径","default":"","placeholder":"请输入源路径"},"zip_path":{"type":"string","label":"压缩包路径","default":"","placeholder":"请输入压缩包路径"}}',
'el-icon-folder-opened', 1),

('打开应用', 'system_open_app', '系统', '打开指定应用程序',
'{"app_path":{"type":"string","label":"应用程序路径","default":"","placeholder":"请输入应用程序路径"}}',
'el-icon-monitor', 1),

('运行命令', 'system_run_command', '系统', '执行系统命令',
'{"command":{"type":"string","label":"命令","default":"","placeholder":"请输入要执行的命令"},"work_dir":{"type":"string","label":"工作目录","default":"","placeholder":"请输入工作目录"}}',
'el-icon-setting', 1),

('等待', 'system_wait', '系统', '等待指定时间',
'{"seconds":{"type":"number","label":"等待秒数","default":5,"min":1,"max":3600}}',
'el-icon-time', 1),

('打开剪辑软件', 'video_open_editor', '剪辑', '打开视频剪辑软件',
'{"software":{"type":"select","label":"剪辑软件","options":["剪映","Premiere","DaVinci Resolve","Final Cut Pro"],"default":"剪映"}}',
'el-icon-video-play', 1),

('导入素材', 'video_import_media', '剪辑', '导入素材到项目',
'{"media_path":{"type":"string","label":"素材路径","default":"D:\\素材\\","placeholder":"请输入素材路径"}}',
'el-icon-folder-opened', 1),

('添加到时间轴', 'video_add_to_timeline', '剪辑', '将素材添加到时间轴',
'{"order":{"type":"string","label":"素材顺序","default":"","placeholder":"请输入素材顺序"}}',
'el-icon-sort', 1),

('添加转场', 'video_add_transition', '剪辑', '添加转场效果',
'{"transition_type":{"type":"select","label":"转场类型","options":["淡入淡出","划像","擦除","缩放"],"default":"淡入淡出"},"duration":{"type":"number","label":"转场时长(秒)","default":1,"min":0.1,"max":10}}',
'el-icon-switch-button', 1),

('导出视频', 'video_export', '剪辑', '导出视频文件',
'{"output_path":{"type":"string","label":"输出路径","default":"D:\\素材\\成品\\","placeholder":"请输入输出路径"},"quality":{"type":"select","label":"画质","options":["1080p","4K","720p"],"default":"1080p"}}}',
'el-icon-video-camera', 1);

-- 插入工作流菜单
INSERT INTO sys_menu (menu_name, parent_id, order_num, path, component, is_frame, is_cache, menu_type, visible, status, perms, icon, create_by, create_time) VALUES
('工作流', 0, 5, 'workflow', NULL, 1, 0, 'M', '0', '0', '', 'el-icon-s-operation', 'admin', NOW()),
('我的工作流', 181, 1, 'myWorkflow', 'workflow/myWorkflow/index', 1, 0, 'C', '0', '0', 'workflow:myWorkflow:list', 'el-icon-document', 'admin', NOW()),
('节点库', 181, 2, 'nodeLibrary', 'workflow/nodeLibrary/index', 1, 0, 'C', '0', '0', 'workflow:nodeLibrary:list', 'el-icon-s-grid', 'admin', NOW()),
('执行历史', 181, 3, 'executionHistory', 'workflow/executionHistory/index', 1, 0, 'C', '0', '0', 'workflow:executionHistory:list', 'el-icon-time', 'admin', NOW());
