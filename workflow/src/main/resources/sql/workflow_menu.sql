-- 工作流菜单配置
-- 在"系统工具"目录下添加工作流管理菜单

-- 1. 工作流管理菜单（父菜单，目录类型）
INSERT INTO `sys_menu` (`menu_name`, `parent_id`, `order_num`, `path`, `component`, `query`, `route_name`, `is_frame`, `is_cache`, `menu_type`, `visible`, `status`, `perms`, `icon`, `create_by`, `create_time`, `remark`)
VALUES ('工作流管理', 3, 4, 'workflow', NULL, NULL, NULL, 1, 0, 'M', '0', '0', NULL, 'tree', 'admin', NOW(), '工作流管理目录');

-- 获取刚才插入的工作流管理菜单ID
-- 假设插入后获得的 menu_id 是 2000（实际执行时请根据实际情况调整）

-- 2. 工作流编辑器菜单
INSERT INTO `sys_menu` (`menu_name`, `parent_id`, `order_num`, `path`, `component`, `query`, `route_name`, `is_frame`, `is_cache`, `menu_type`, `visible`, `status`, `perms`, `icon`, `create_by`, `create_time`, `remark`)
VALUES ('工作流编辑器', (SELECT menu_id FROM sys_menu WHERE menu_name = '工作流管理' AND parent_id = 3), 1, 'editor', 'workflow/index', NULL, NULL, 1, 0, 'C', '0', '0', 'workflow:editor:list', 'edit', 'admin', NOW(), '工作流编辑器');

-- 3. 工作流列表菜单
INSERT INTO `sys_menu` (`menu_name`, `parent_id`, `order_num`, `path`, `component`, `query`, `route_name`, `is_frame`, `is_cache`, `menu_type`, `visible`, `status`, `perms`, `icon`, `create_by`, `create_time`, `remark`)
VALUES ('工作流列表', (SELECT menu_id FROM sys_menu WHERE menu_name = '工作流管理' AND parent_id = 3), 2, 'list', 'workflow/list', NULL, NULL, 1, 0, 'C', '0', '0', '