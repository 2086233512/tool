// 运行记录页面相关变量
let filteredRecords = [];

// 初始化运行记录页面
function initRecordList() {
    // 初始化搜索功能
    const searchInput = document.getElementById('record-search');
    if (searchInput) {
        searchInput.addEventListener('input', function() {
            filterRecords();
        });
    }
    
    // 初始化状态筛选
    const statusFilter = document.getElementById('status-filter');
    if (statusFilter) {
        statusFilter.addEventListener('change', function() {
            filterRecords();
        });
    }
    
    // 初始化日志弹窗
    initLogModal();
}

// 初始化日志弹窗
function initLogModal() {
    const closeButtons = document.querySelectorAll('#close-log-modal, #close-log-btn');
    closeButtons.forEach(button => {
        button.addEventListener('click', function() {
            document.getElementById('log-modal').classList.add('hidden');
        });
    });
}

// 加载运行记录
function loadRunningRecords() {
    // 从本地存储获取运行记录
    runningRecords = JSON.parse(localStorage.getItem('runningRecords')) || [];
    
    // 复制到过滤后的记录数组
    filteredRecords = [...runningRecords];
    
    // 渲染运行记录列表
    renderRecordList();
}

// 渲染运行记录列表
function renderRecordList() {
    const tableBody = document.getElementById('record-table-body');
    if (!tableBody) return;
    
    // 清空表格
    tableBody.innerHTML = '';
    
    if (filteredRecords.length === 0) {
        // 显示空状态
        const emptyRow = document.createElement('tr');
        emptyRow.innerHTML = `
            <td colspan="4" class="px-6 py-4 text-center text-gray-500">
                暂无运行记录，请运行工作流
            </td>
        `;
        tableBody.appendChild(emptyRow);
        return;
    }
    
    // 按运行时间倒序排序
    filteredRecords.sort((a, b) => new Date(b.createdAt) - new Date(a.createdAt));
    
    // 渲染每个运行记录
    filteredRecords.forEach(record => {
        const row = document.createElement('tr');
        row.className = 'hover:bg-gray-50 transition-colors duration-150';
        
        // 工作流名称
        const nameCell = document.createElement('td');
        nameCell.className = 'px-6 py-4 whitespace-nowrap';
        nameCell.innerHTML = `
            <div class="flex items-center">
                <div class="flex-shrink-0 h-10 w-10 bg-purple-100 rounded-md flex items-center justify-center">
                    <i class="fas fa-project-diagram text-purple-600"></i>
                </div>
                <div class="ml-4">
                    <div class="text-sm font-medium text-gray-900">${escapeHtml(record.workflowName)}</div>
                    <div class="text-xs text-gray-500">ID: ${record.workflowId}</div>
                </div>
            </div>
        `;
        
        // 运行时间
        const timeCell = document.createElement('td');
        timeCell.className = 'px-6 py-4 whitespace-nowrap';
        timeCell.innerHTML = `
            <div class="text-sm text-gray-900">${formatDateTime(record.createdAt)}</div>
        `;
        
        // 状态
        const statusCell = document.createElement('td');
        statusCell.className = 'px-6 py-4 whitespace-nowrap';
        
        const statusBadge = document.createElement('span');
        statusBadge.className = `status-badge ${getStatusClass(record.status)}`;
        
        let statusText = '未知';
        let statusIcon = 'question';
        
        switch (record.status) {
            case 'running':
                statusText = '运行中';
                statusIcon = 'spinner fa-spin';
                break;
            case 'success':
                statusText = '成功';
                statusIcon = 'check';
                break;
            case 'failed':
                statusText = '失败';
                statusIcon = 'times';
                break;
        }
        
        statusBadge.innerHTML = `<i class="fas fa-${statusIcon} mr-1"></i> ${statusText}`;
        statusCell.appendChild(statusBadge);
        
        // 操作按钮
        const actionCell = document.createElement('td');
        actionCell.className = 'px-6 py-4 whitespace-nowrap text-sm font-medium';
        
        const actionButtons = document.createElement('div');
        actionButtons.className = 'flex space-x-2';
        
        // 查看日志按钮
        const logButton = document.createElement('button');
        logButton.className = 'px-3 py-1 bg-blue-100 text-blue-700 rounded-md hover:bg-blue-200 transition-colors duration-150 flex items-center justify-center';
        logButton.innerHTML = '<i class="fas fa-file-alt mr-1"></i> 日志';
        logButton.title = '查看运行日志';
        logButton.addEventListener('click', () => showLogModal(record));
        
        // 重试按钮（仅在失败时显示）
        if (record.status === 'failed') {
            const retryButton = document.createElement('button');
            retryButton.className = 'px-3 py-1 bg-yellow-100 text-yellow-700 rounded-md hover:bg-yellow-200 transition-colors duration-150 flex items-center justify-center';
            retryButton.innerHTML = '<i class="fas fa-redo mr-1"></i> 重试';
            retryButton.title = '重新运行工作流';
            retryButton.addEventListener('click', () => retryWorkflow(record));
            actionButtons.appendChild(retryButton);
        }
        
        actionButtons.appendChild(logButton);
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

// 显示日志弹窗
function showLogModal(record) {
    const modal = document.getElementById('log-modal');
    const title = document.getElementById('log-modal-title');
    const content = document.getElementById('log-content');
    
    // 设置标题
    title.textContent = `${record.workflowName} - 运行日志`;
    
    // 清空内容
    content.innerHTML = '';
    
    // 添加日志条目
    if (record.logs && record.logs.length > 0) {
        record.logs.forEach((log, index) => {
            const logEntry = document.createElement('div');
            logEntry.className = 'log-entry';
            
            // 根据日志内容判断类型
            let logType = 'info';
            if (log.includes('失败') || log.includes('错误') || log.includes('error')) {
                logType = 'error';
            } else if (log.includes('成功') || log.includes('完成')) {
                logType = 'success';
            }
            
            logEntry.className += ` log-${logType}`;
            logEntry.innerHTML = `<span class="text-gray-500">[${index + 1}]</span> ${escapeHtml(log)}`;
            content.appendChild(logEntry);
        });
    } else {
        content.innerHTML = '<div class="text-gray-500 text-center py-4">暂无日志记录</div>';
    }
    
    // 显示弹窗
    modal.classList.remove('hidden');
    
    // 滚动到底部
    content.scrollTop = content.scrollHeight;
}

// 重试工作流
function retryWorkflow(record) {
    // 查找对应的工作流
    const workflow = workflows.find(w => w.id === record.workflowId);
    if (!workflow) {
        showToast('找不到对应的工作流', 'error');
        return;
    }
    
    // 发送运行请求
    mockApiRequest('/api/records', 'POST', {
        workflowId: workflow.id,
        workflowName: workflow.name,
        workflowData: workflow
    }).then(newRecord => {
        showToast('工作流重新开始运行');
        
        // 更新列表
        loadRunningRecords();
    }).catch(error => {
        showToast('运行工作流失败', 'error');
        console.error(error);
    });
}

// 过滤运行记录
function filterRecords() {
    const searchTerm = document.getElementById('record-search').value.toLowerCase().trim();
    const statusFilter = document.getElementById('status-filter').value;
    
    filteredRecords = runningRecords.filter(record => {
        // 搜索过滤
        const matchesSearch = !searchTerm || 
            record.workflowName.toLowerCase().includes(searchTerm) ||
            record.workflowId.toLowerCase().includes(searchTerm);
        
        // 状态过滤
        const matchesStatus = statusFilter === 'all' || record.status === statusFilter;
        
        return matchesSearch && matchesStatus;
    });
    
    renderRecordList();
}

// 获取状态对应的CSS类
function getStatusClass(status) {
    switch (status) {
        case 'running':
            return 'status-running';
        case 'success':
            return 'status-success';
        case 'failed':
            return 'status-failed';
        default:
            return 'status-running';
    }
}