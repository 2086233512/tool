// 工作流列表页面相关变量
let filteredWorkflows = [];

// 初始化工作流列表页面
function initWorkflowList() {
    // 初始化搜索功能
    const searchInput = document.getElementById('workflow-search');
    if (searchInput) {
        searchInput.addEventListener('input', function() {
            filterWorkflows();
        });
    }
}

// 加载工作流列表
function loadWorkflowList() {
    // 从本地存储获取工作流数据
    workflows = JSON.parse(localStorage.getItem('workflows')) || [];
    
    // 复制到过滤后的工作流数组
    filteredWorkflows = [...workflows];
    
    // 渲染工作流列表
    renderWorkflowList();
}

// 渲染工作流列表
function renderWorkflowList() {
    const tableBody = document.getElementById('workflow-table-body');
    if (!tableBody) return;
    
    // 清空表格
    tableBody.innerHTML = '';
    
    if (filteredWorkflows.length === 0) {
        // 显示空状态
        const emptyRow = document.createElement('tr');
        emptyRow.innerHTML = `
            <td colspan="4" class="px-6 py-4 text-center text-gray-500">
                暂无工作流，请创建新的工作流
            </td>
        `;
        tableBody.appendChild(emptyRow);
        return;
    }
    
    // 按创建时间倒序排序
    filteredWorkflows.sort((a, b) => new Date(b.createdAt) - new Date(a.createdAt));
    
    // 渲染每个工作流
    filteredWorkflows.forEach(workflow => {
        const row = document.createElement('tr');
        row.className = 'hover:bg-gray-50 transition-colors duration-150';
        
        // 工作流名称
        const nameCell = document.createElement('td');
        nameCell.className = 'px-6 py-4 whitespace-nowrap';
        nameCell.innerHTML = `
            <div class="flex items-center">
                <div class="flex-shrink-0 h-10 w-10 bg-blue-100 rounded-md flex items-center justify-center">
                    <i class="fas fa-project-diagram text-blue-600"></i>
                </div>
                <div class="ml-4">
                    <div class="text-sm font-medium text-gray-900">${escapeHtml(workflow.name)}</div>
                    <div class="text-sm text-gray-500">${workflow.nodes.length} 个节点</div>
                </div>
            </div>
        `;
        
        // 创建时间
        const timeCell = document.createElement('td');
        timeCell.className = 'px-6 py-4 whitespace-nowrap';
        timeCell.innerHTML = `
            <div class="text-sm text-gray-900">${formatDateTime(workflow.createdAt)}</div>
            ${workflow.updatedAt && workflow.updatedAt !== workflow.createdAt ? 
                `<div class="text-xs text-gray-500">更新于 ${formatDateTime(workflow.updatedAt)}</div>` : ''}
        `;
        
        // 状态
        const statusCell = document.createElement('td');
        statusCell.className = 'px-6 py-4 whitespace-nowrap';
        
        // 检查工作流是否有效
        const isValid = validateWorkflowForList(workflow);
        const statusBadge = document.createElement('span');
        statusBadge.className = `status-badge ${isValid ? 'status-success' : 'status-failed'}`;
        statusBadge.textContent = isValid ? '有效' : '无效';
        
        // 添加状态提示
        if (!isValid) {
            statusBadge.title = '工作流缺少必要配置或连接';
            statusBadge.className += ' cursor-help';
        }
        
        statusCell.appendChild(statusBadge);
        
        // 操作按钮
        const actionCell = document.createElement('td');
        actionCell.className = 'px-6 py-4 whitespace-nowrap text-sm font-medium';
        
        const actionButtons = document.createElement('div');
        actionButtons.className = 'flex space-x-2';
        
        // 编辑按钮
        const editButton = document.createElement('button');
        editButton.className = 'px-3 py-1 bg-blue-100 text-blue-700 rounded-md hover:bg-blue-200 transition-colors duration-150 flex items-center justify-center';
        editButton.innerHTML = '<i class="fas fa-edit mr-1"></i> 编辑';
        editButton.title = '编辑工作流';
        editButton.addEventListener('click', () => editWorkflow(workflow.id));
        
        // 运行按钮
        const runButton = document.createElement('button');
        runButton.className = `px-3 py-1 ${isValid ? 'bg-green-100 text-green-700 hover:bg-green-200' : 'bg-gray-100 text-gray-400 cursor-not-allowed'} rounded-md transition-colors duration-150 flex items-center justify-center`;
        runButton.innerHTML = '<i class="fas fa-play mr-1"></i> 运行';
        runButton.title = isValid ? '运行工作流' : '工作流无效，无法运行';
        if (isValid) {
            runButton.addEventListener('click', () => runWorkflowFromList(workflow.id));
        }
        
        // 导出按钮
        const exportButton = document.createElement('button');
        exportButton.className = 'px-3 py-1 bg-purple-100 text-purple-700 rounded-md hover:bg-purple-200 transition-colors duration-150 flex items-center justify-center';
        exportButton.innerHTML = '<i class="fas fa-download mr-1"></i> 导出';
        exportButton.title = '导出工作流';
        exportButton.addEventListener('click', () => exportWorkflowFromList(workflow.id));
        
        // 删除按钮
        const deleteButton = document.createElement('button');
        deleteButton.className = 'px-3 py-1 bg-red-100 text-red-700 rounded-md hover:bg-red-200 transition-colors duration-150 flex items-center justify-center';
        deleteButton.innerHTML = '<i class="fas fa-trash mr-1"></i> 删除';
        deleteButton.title = '删除工作流';
        deleteButton.addEventListener('click', () => deleteWorkflow(workflow.id));
        
        actionButtons.appendChild(editButton);
        actionButtons.appendChild(runButton);
        actionButtons.appendChild(exportButton);
        actionButtons.appendChild(deleteButton);
        actionCell.appendChild(actionButtons);
        
        // 添加单元格到行
        row.appendChild(nameCell);
        row.appendChild(timeCell);
        row.appendChild(statusCell);
        row.appendChild(actionCell);
        
        // 添加行到表格
        tableBody.appendChild(row);
    });
}

// 过滤工作流
function filterWorkflows() {
    const searchTerm = document.getElementById('workflow-search').value.toLowerCase().trim();
    
    if (!searchTerm) {
        filteredWorkflows = [...workflows];
    } else {
        filteredWorkflows = workflows.filter(workflow => 
            workflow.name.toLowerCase().includes(searchTerm)
        );
    }
    
    renderWorkflowList();
}

// 编辑工作流
function editWorkflow(workflowId) {
    const workflow = workflows.find(w => w.id === workflowId);
    if (!workflow) {
        showToast('工作流不存在', 'error');
        return;
    }
    
    // 切换到工作流创建页面
    switchPage('workflow-create');
    document.querySelector('[data-page="workflow-create"]').click();
    
    // 清空当前画布
    resetCanvas();
    
    // 导入工作流数据
    workflowNodes = JSON.parse(JSON.stringify(workflow.nodes));
    connections = JSON.parse(JSON.stringify(workflow.connections));
    
    // 创建节点元素
    workflowNodes.forEach(node => {
        createNodeElement(node);
        updateNodeDisplay(node);
    });
    
    // 创建连接线
    connections.forEach(connection => {
        createConnectionElement(connection);
    });
    
    // 设置工作流名称
    document.getElementById('workflow-name').value = workflow.name;
    
    // 更新所有连接线
    updateConnections();
    
    // 保存到历史记录
    saveToHistory();
    
    showToast('工作流已加载到编辑器');
}

// 从列表运行工作流
function runWorkflowFromList(workflowId) {
    const workflow = workflows.find(w => w.id === workflowId);
    if (!workflow) {
        showToast('工作流不存在', 'error');
        return;
    }
    
    // 验证工作流
    const validationError = validateWorkflowForList(workflow);
    if (validationError) {
        showToast(`工作流验证失败: ${validationError}`, 'error');
        return;
    }
    
    // 发送运行请求
    mockApiRequest('/api/records', 'POST', {
        workflowId: workflow.id,
        workflowName: workflow.name,
        workflowData: workflow
    }).then(record => {
        showToast('工作流开始运行');
        
        // 跳转到运行记录页面
        switchPage('record-list');
        document.querySelector('[data-page="record-list"]').click();
    }).catch(error => {
        showToast('运行工作流失败', 'error');
        console.error(error);
    });
}

// 从列表导出工作流
function exportWorkflowFromList(workflowId) {
    const workflow = workflows.find(w => w.id === workflowId);
    if (!workflow) {
        showToast('工作流不存在', 'error');
        return;
    }
    
    exportWorkflow(workflow);
    showToast('工作流导出成功');
}

// 删除工作流
function deleteWorkflow(workflowId) {
    const workflow = workflows.find(w => w.id === workflowId);
    if (!workflow) {
        showToast('工作流不存在', 'error');
        return;
    }
    
    // 确认删除
    if (confirm(`确定要删除工作流 "${workflow.name}" 吗？此操作不可撤销。`)) {
        // 从数组中删除
        workflows = workflows.filter(w => w.id !== workflowId);
        
        // 更新本地存储
        localStorage.setItem('workflows', JSON.stringify(workflows));
        
        // 更新列表
        loadWorkflowList();
        
        showToast('工作流已删除');
    }
}

// 验证工作流（用于列表显示）
function validateWorkflowForList(workflow) {
    if (!workflow || !workflow.nodes || !workflow.connections) {
        return false;
    }
    
    if (workflow.nodes.length === 0) {
        return false;
    }
    
    // 检查是否有起始节点
    const startNodes = workflow.nodes.filter(node => 
        !workflow.connections.find(conn => conn.inputNodeId === node.id)
    );
    
    if (startNodes.length === 0) {
        return false;
    }
    
    // 检查每个节点是否有必要的配置
    for (const node of workflow.nodes) {
        const nodeType = nodeTypes[node.type];
        if (!nodeType) continue;
        
        for (const configItem of nodeType.config) {
            if (configItem.required && !node.config[configItem.name]) {
                return false;
            }
        }
    }
    
    return true;
}

// HTML转义
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}