// 工作流创建页面相关变量
let workflowNodes = [];
let connections = [];
let selectedNode = null;
let isConnecting = false;
let connectionStart = null;
let connectionEnd = null;
let canvasOffset = { x: 0, y: 0 };
let canvasScale = 1;
let isDraggingCanvas = false;
let dragStart = { x: 0, y: 0 };
let actionHistory = [];
let historyIndex = -1;

// 节点类型配置
const nodeTypes = {
    browser: {
        name: '浏览器操作',
        color: 'bg-blue-100',
        icon: 'fas fa-globe text-blue-500',
        config: [
            { name: 'url', label: '网址', type: 'text', required: true },
            { name: 'action', label: '操作类型', type: 'select', options: ['访问', '截图', '提取内容'], required: true },
            { name: 'selector', label: '元素选择器', type: 'text', required: false },
            { name: 'waitTime', label: '等待时间(秒)', type: 'number', required: false, default: 3 }
        ]
    },
    file: {
        name: '文件操作',
        color: 'bg-green-100',
        icon: 'fas fa-file text-green-500',
        config: [
            { name: 'action', label: '操作类型', type: 'select', options: ['创建文件夹', '移动文件', '复制文件', '删除文件'], required: true },
            { name: 'sourcePath', label: '源路径', type: 'text', required: true },
            { name: 'targetPath', label: '目标路径', type: 'text', required: false },
            { name: 'overwrite', label: '覆盖已存在文件', type: 'checkbox', required: false }
        ]
    },
    software: {
        name: '软件启动',
        color: 'bg-yellow-100',
        icon: 'fas fa-desktop text-yellow-500',
        config: [
            { name: 'path', label: '软件路径', type: 'text', required: true },
            { name: 'arguments', label: '启动参数', type: 'text', required: false },
            { name: 'waitForExit', label: '等待软件退出', type: 'checkbox', required: false }
        ]
    },
    script: {
        name: '脚本执行',
        color: 'bg-purple-100',
        icon: 'fas fa-code text-purple-500',
        config: [
            { name: 'scriptPath', label: '脚本路径', type: 'text', required: true },
            { name: 'language', label: '脚本语言', type: 'select', options: ['Python', 'JavaScript', 'PowerShell'], required: true },
            { name: 'arguments', label: '脚本参数', type: 'text', required: false },
            { name: 'timeout', label: '超时时间(秒)', type: 'number', required: false, default: 300 }
        ]
    },
    condition: {
        name: '条件判断',
        color: 'bg-gray-100',
        icon: 'fas fa-random text-gray-500',
        config: [
            { name: 'conditionType', label: '条件类型', type: 'select', options: ['文件存在', '文件夹存在', '文件大小', '自定义条件'], required: true },
            { name: 'path', label: '文件/文件夹路径', type: 'text', required: false },
            { name: 'operator', label: '运算符', type: 'select', options: ['等于', '大于', '小于', '包含'], required: false },
            { name: 'value', label: '比较值', type: 'text', required: false }
        ]
    }
};

// 初始化工作流创建页面
function initWorkflowCreate() {
    const canvas = document.getElementById('workflow-canvas');
    const canvasContainer = document.getElementById('canvas-container');
    
    // 初始化拖拽功能
    initDragAndDrop();
    
    // 初始化画布交互
    initCanvasInteraction(canvas, canvasContainer);
    
    // 初始化工具栏按钮
    initToolbarButtons();
    
    // 初始化节点配置面板
    initNodeConfigPanel();
    
    // 保存初始状态到历史记录
    saveToHistory();
}

// 初始化拖拽功能
function initDragAndDrop() {
    const nodeTypes = document.querySelectorAll('.node-type');
    const canvas = document.getElementById('workflow-canvas');
    
    nodeTypes.forEach(nodeType => {
        nodeType.addEventListener('dragstart', function(e) {
            e.dataTransfer.setData('text/plain', this.getAttribute('data-type'));
            e.dataTransfer.effectAllowed = 'copy';
        });
    });
    
    canvas.addEventListener('dragover', function(e) {
        e.preventDefault();
        e.dataTransfer.dropEffect = 'copy';
    });
    
    canvas.addEventListener('drop', function(e) {
        e.preventDefault();
        const nodeType = e.dataTransfer.getData('text/plain');
        
        if (nodeType) {
            const rect = canvas.getBoundingClientRect();
            const x = (e.clientX - rect.left - canvasOffset.x) / canvasScale;
            const y = (e.clientY - rect.top - canvasOffset.y) / canvasScale;
            
            addNode(nodeType, x, y);
        }
    });
}

// 初始化画布交互
function initCanvasInteraction(canvas, container) {
    // 画布拖动
    canvas.addEventListener('mousedown', function(e) {
        // 如果点击的是画布背景而不是节点
        if (e.target === canvas || e.target === container) {
            isDraggingCanvas = true;
            dragStart = { x: e.clientX, y: e.clientY };
            canvas.style.cursor = 'grabbing';
            e.preventDefault();
        }
    });
    
    document.addEventListener('mousemove', function(e) {
        if (isDraggingCanvas) {
            const deltaX = e.clientX - dragStart.x;
            const deltaY = e.clientY - dragStart.y;
            
            canvasOffset.x += deltaX;
            canvasOffset.y += deltaY;
            
            updateCanvasTransform(container);
            updateConnections();
            
            dragStart = { x: e.clientX, y: e.clientY };
        }
        
        // 如果正在创建连接，更新临时连接线
        if (isConnecting && connectionStart) {
            updateTempConnection(e.clientX, e.clientY);
        }
    });
    
    document.addEventListener('mouseup', function() {
        isDraggingCanvas = false;
        canvas.style.cursor = 'default';
        
        // 如果正在创建连接，结束连接
        if (isConnecting) {
            finishConnection();
        }
    });
    
    // 画布缩放
    canvas.addEventListener('wheel', function(e) {
        e.preventDefault();
        
        const delta = e.deltaY > 0 ? -0.1 : 0.1;
        const newScale = Math.max(0.1, Math.min(2, canvasScale + delta));
        
        if (newScale !== canvasScale) {
            canvasScale = newScale;
            updateCanvasTransform(container);
            updateConnections();
        }
    });
}

// 更新画布变换
function updateCanvasTransform(container) {
    container.style.transform = `translate(${canvasOffset.x}px, ${canvasOffset.y}px) scale(${canvasScale})`;
}

// 初始化工具栏按钮
function initToolbarButtons() {
    // 撤销按钮
    document.getElementById('undo-btn').addEventListener('click', function() {
        undo();
    });
    
    // 重做按钮
    document.getElementById('redo-btn').addEventListener('click', function() {
        redo();
    });
    
    // 保存按钮
    document.getElementById('save-btn').addEventListener('click', function() {
        saveWorkflow();
    });
    
    // 导入按钮
    document.getElementById('import-btn').addEventListener('click', function() {
        importWorkflow();
    });
    
    // 运行按钮
    document.getElementById('run-btn').addEventListener('click', function() {
        runWorkflow();
    });
}

// 初始化节点配置面板
function initNodeConfigPanel() {
    const configForm = document.getElementById('node-config-form');
    
    configForm.addEventListener('submit', function(e) {
        e.preventDefault();
        
        if (selectedNode) {
            // 保存配置
            const formData = new FormData(configForm);
            const config = {};
            
            formData.forEach((value, key) => {
                config[key] = value;
            });
            
            selectedNode.config = config;
            
            // 更新节点显示
            updateNodeDisplay(selectedNode);
            
            // 保存到历史记录
            saveToHistory();
            
            showToast('节点配置已保存');
        }
    });
}

// 添加节点
function addNode(type, x, y) {
    const node = {
        id: generateId(),
        type: type,
        x: x,
        y: y,
        config: {},
        inputs: [],
        outputs: []
    };
    
    workflowNodes.push(node);
    
    // 创建节点元素
    createNodeElement(node);
    
    // 保存到历史记录
    saveToHistory();
    
    return node;
}

// 创建节点元素
function createNodeElement(node) {
    const canvasContainer = document.getElementById('canvas-container');
    const nodeType = nodeTypes[node.type];
    
    const nodeElement = document.createElement('div');
    nodeElement.className = `workflow-node ${nodeType.color}`;
    nodeElement.id = `node-${node.id}`;
    nodeElement.style.left = `${node.x}px`;
    nodeElement.style.top = `${node.y}px`;
    
    // 节点头部
    const header = document.createElement('div');
    header.className = 'node-header';
    
    const title = document.createElement('div');
    title.className = 'node-title';
    title.innerHTML = `<i class="${nodeType.icon} mr-2"></i>${nodeType.name}`;
    
    const removeBtn = document.createElement('button');
    removeBtn.className = 'node-remove';
    removeBtn.innerHTML = '<i class="fas fa-times"></i>';
    removeBtn.addEventListener('click', function(e) {
        e.stopPropagation();
        removeNode(node.id);
    });
    
    header.appendChild(title);
    header.appendChild(removeBtn);
    
    // 节点内容
    const content = document.createElement('div');
    content.className = 'node-content';
    content.textContent = '点击配置节点';
    
    // 输入输出点
    const input = document.createElement('div');
    input.className = 'node-input';
    input.addEventListener('mousedown', function(e) {
        e.stopPropagation();
        startConnection('input', node.id, e);
    });
    
    const output = document.createElement('div');
    output.className = 'node-output';
    output.addEventListener('mousedown', function(e) {
        e.stopPropagation();
        startConnection('output', node.id, e);
    });
    
    nodeElement.appendChild(header);
    nodeElement.appendChild(content);
    nodeElement.appendChild(input);
    nodeElement.appendChild(output);
    
    // 节点拖动
    makeNodeDraggable(nodeElement, node);
    
    // 节点选择
    nodeElement.addEventListener('click', function() {
        selectNode(node.id);
    });
    
    canvasContainer.appendChild(nodeElement);
}

// 使节点可拖动
function makeNodeDraggable(element, node) {
    let isDragging = false;
    let offset = { x: 0, y: 0 };
    
    element.addEventListener('mousedown', function(e) {
        if (e.target.classList.contains('node-input') || e.target.classList.contains('node-output') || e.target.classList.contains('node-remove')) {
            return;
        }
        
        isDragging = true;
        const rect = element.getBoundingClientRect();
        offset = {
            x: e.clientX - rect.left,
            y: e.clientY - rect.top
        };
        
        element.style.zIndex = '100';
    });
    
    document.addEventListener('mousemove', function(e) {
        if (isDragging) {
            const canvas = document.getElementById('workflow-canvas');
            const canvasRect = canvas.getBoundingClientRect();
            
            const newX = (e.clientX - canvasRect.left - offset.x - canvasOffset.x) / canvasScale;
            const newY = (e.clientY - canvasRect.top - offset.y - canvasOffset.y) / canvasScale;
            
            node.x = newX;
            node.y = newY;
            
            element.style.left = `${newX}px`;
            element.style.top = `${newY}px`;
            
            updateConnections();
        }
    });
    
    document.addEventListener('mouseup', function() {
        if (isDragging) {
            isDragging = false;
            element.style.zIndex = '10';
            
            // 保存到历史记录
            saveToHistory();
        }
    });
}

// 选择节点
function selectNode(nodeId) {
    // 取消之前的选择
    if (selectedNode) {
        const prevNodeElement = document.getElementById(`node-${selectedNode.id}`);
        if (prevNodeElement) {
            prevNodeElement.classList.remove('selected');
        }
    }
    
    // 选择新节点
    selectedNode = workflowNodes.find(node => node.id === nodeId);
    
    if (selectedNode) {
        const nodeElement = document.getElementById(`node-${nodeId}`);
        if (nodeElement) {
            nodeElement.classList.add('selected');
        }
        
        // 显示配置面板
        showNodeConfigPanel(selectedNode);
    } else {
        // 隐藏配置面板
        hideNodeConfigPanel();
    }
}

// 显示节点配置面板
function showNodeConfigPanel(node) {
    const panel = document.getElementById('node-config-panel');
    const form = document.getElementById('node-config-form');
    const nodeType = nodeTypes[node.type];
    
    // 清空表单
    form.innerHTML = '';
    
    // 添加节点类型配置项
    nodeType.config.forEach(configItem => {
        const formGroup = document.createElement('div');
        formGroup.className = 'mb-4';
        
        const label = document.createElement('label');
        label.className = 'block text-sm font-medium text-gray-700 mb-1';
        label.textContent = configItem.label;
        if (configItem.required) {
            label.innerHTML += ' <span class="text-red-500">*</span>';
        }
        
        let input;
        
        switch (configItem.type) {
            case 'text':
            case 'number':
                input = document.createElement('input');
                input.type = configItem.type;
                input.name = configItem.name;
                input.className = 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500';
                input.value = node.config[configItem.name] || configItem.default || '';
                if (configItem.required) {
                    input.required = true;
                }
                break;
                
            case 'select':
                input = document.createElement('select');
                input.name = configItem.name;
                input.className = 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500';
                
                configItem.options.forEach(option => {
                    const optionElement = document.createElement('option');
                    optionElement.value = option;
                    optionElement.textContent = option;
                    if (node.config[configItem.name] === option) {
                        optionElement.selected = true;
                    }
                    input.appendChild(optionElement);
                });
                
                if (configItem.required) {
                    input.required = true;
                }
                break;
                
            case 'checkbox':
                const checkboxContainer = document.createElement('div');
                checkboxContainer.className = 'flex items-center';
                
                input = document.createElement('input');
                input.type = 'checkbox';
                input.name = configItem.name;
                input.id = configItem.name;
                input.className = 'h-4 w-4 text-blue-600 focus:ring-blue-500 border-gray-300 rounded';
                if (node.config[configItem.name] === 'on' || node.config[configItem.name] === true) {
                    input.checked = true;
                }
                
                const checkboxLabel = document.createElement('label');
                checkboxLabel.htmlFor = configItem.name;
                checkboxLabel.className = 'ml-2 block text-sm text-gray-900';
                checkboxLabel.textContent = configItem.label;
                
                checkboxContainer.appendChild(input);
                checkboxContainer.appendChild(checkboxLabel);
                
                formGroup.appendChild(checkboxContainer);
                form.appendChild(formGroup);
                return; // 跳过后续的append操作
                
            default:
                input = document.createElement('input');
                input.type = 'text';
                input.name = configItem.name;
                input.className = 'w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500';
                input.value = node.config[configItem.name] || '';
        }
        
        formGroup.appendChild(label);
        formGroup.appendChild(input);
        form.appendChild(formGroup);
    });
    
    // 添加提交按钮
    const submitButton = document.createElement('button');
    submitButton.type = 'submit';
    submitButton.className = 'w-full px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700';
    submitButton.textContent = '保存配置';
    
    form.appendChild(submitButton);
    
    // 显示面板
    panel.classList.remove('hidden');
}

// 隐藏节点配置面板
function hideNodeConfigPanel() {
    const panel = document.getElementById('node-config-panel');
    panel.classList.add('hidden');
}

// 开始创建连接
function startConnection(type, nodeId, e) {
    isConnecting = true;
    connectionStart = { type: type, nodeId: nodeId };
    
    // 创建临时连接线
    const tempLine = document.createElement('div');
    tempLine.className = 'connection-line dragging';
    tempLine.id = 'temp-connection';
    document.getElementById('canvas-container').appendChild(tempLine);
    
    e.preventDefault();
}

// 更新临时连接线
function updateTempConnection(x, y) {
    const tempLine = document.getElementById('temp-connection');
    if (!tempLine || !connectionStart) return;
    
    const startNode = document.getElementById(`node-${connectionStart.nodeId}`);
    if (!startNode) return;
    
    const startRect = startNode.getBoundingClientRect();
    const canvasRect = document.getElementById('workflow-canvas').getBoundingClientRect();
    
    let startX, startY;
    
    if (connectionStart.type === 'output') {
        startX = startRect.right - canvasRect.left;
        startY = startRect.top + startRect.height / 2 - canvasRect.top;
    } else {
        startX = startRect.left - canvasRect.left;
        startY = startRect.top + startRect.height / 2 - canvasRect.top;
    }
    
    const length = Math.sqrt(Math.pow(x - canvasRect.left - startX, 2) + Math.pow(y - canvasRect.top - startY, 2));
    const angle = Math.atan2(y - canvasRect.top - startY, x - canvasRect.left - startX) * 180 / Math.PI;
    
    tempLine.style.width = `${length}px`;
    tempLine.style.left = `${startX}px`;
    tempLine.style.top = `${startY}px`;
    tempLine.style.transform = `rotate(${angle}deg)`;
}

// 结束创建连接
function finishConnection() {
    isConnecting = false;
    
    // 移除临时连接线
    const tempLine = document.getElementById('temp-connection');
    if (tempLine) {
        tempLine.remove();
    }
    
    connectionStart = null;
    connectionEnd = null;
}

// 创建连接
function createConnection(outputNodeId, inputNodeId) {
    // 检查是否已存在相同的连接
    const existingConnection = connections.find(conn => 
        conn.outputNodeId === outputNodeId && conn.inputNodeId === inputNodeId
    );
    
    if (existingConnection) {
        showToast('已存在相同的连接', 'error');
        return;
    }
    
    const connection = {
        id: generateId(),
        outputNodeId: outputNodeId,
        inputNodeId: inputNodeId
    };
    
    connections.push(connection);
    createConnectionElement(connection);
    
    // 保存到历史记录
    saveToHistory();
    
    return connection;
}

// 创建连接线元素
function createConnectionElement(connection) {
    const outputNode = document.getElementById(`node-${connection.outputNodeId}`);
    const inputNode = document.getElementById(`node-${connection.inputNodeId}`);
    
    if (!outputNode || !inputNode) return;
    
    const line = document.createElement('div');
    line.className = 'connection-line';
    line.id = `connection-${connection.id}`;
    
    document.getElementById('canvas-container').appendChild(line);
    
    updateConnectionElement(line, outputNode, inputNode);
}

// 更新连接线元素
function updateConnectionElement(line, outputNode, inputNode) {
    const outputRect = outputNode.getBoundingClientRect();
    const inputRect = inputNode.getBoundingClientRect();
    const canvasRect = document.getElementById('workflow-canvas').getBoundingClientRect();
    
    const startX = outputRect.right - canvasRect.left;
    const startY = outputRect.top + outputRect.height / 2 - canvasRect.top;
    const endX = inputRect.left - canvasRect.left;
    const endY = inputRect.top + inputRect.height / 2 - canvasRect.top;
    
    const length = Math.sqrt(Math.pow(endX - startX, 2) + Math.pow(endY - startY, 2));
    const angle = Math.atan2(endY - startY, endX - startX) * 180 / Math.PI;
    
    line.style.width = `${length}px`;
    line.style.left = `${startX}px`;
    line.style.top = `${startY}px`;
    line.style.transform = `rotate(${angle}deg)`;
}

// 更新所有连接线
function updateConnections() {
    connections.forEach(connection => {
        const line = document.getElementById(`connection-${connection.id}`);
        const outputNode = document.getElementById(`node-${connection.outputNodeId}`);
        const inputNode = document.getElementById(`node-${connection.inputNodeId}`);
        
        if (line && outputNode && inputNode) {
            updateConnectionElement(line, outputNode, inputNode);
        }
    });
}

// 移除节点
function removeNode(nodeId) {
    // 移除相关连接
    connections = connections.filter(conn => 
        conn.outputNodeId !== nodeId && conn.inputNodeId !== nodeId
    );
    
    // 移除节点元素
    const nodeElement = document.getElementById(`node-${nodeId}`);
    if (nodeElement) {
        nodeElement.remove();
    }
    
    // 从数组中移除节点
    workflowNodes = workflowNodes.filter(node => node.id !== nodeId);
    
    // 如果删除的是选中的节点，取消选择
    if (selectedNode && selectedNode.id === nodeId) {
        selectedNode = null;
        hideNodeConfigPanel();
    }
    
    // 移除相关连接线元素
    document.querySelectorAll('.connection-line').forEach(line => {
        const id = line.id.replace('connection-', '');
        if (!connections.find(conn => conn.id === id)) {
            line.remove();
        }
    });
    
    // 保存到历史记录
    saveToHistory();
}

// 更新节点显示
function updateNodeDisplay(node) {
    const contentElement = document.querySelector(`#node-${node.id} .node-content`);
    if (!contentElement) return;
    
    // 根据节点类型显示不同的配置摘要
    let summary = '';
    
    switch (node.type) {
        case 'browser':
            summary = node.config.url || '未配置URL';
            break;
        case 'file':
            summary = `${node.config.action || '未配置'}: ${node.config.sourcePath || '未配置路径'}`;
            break;
        case 'software':
            summary = node.config.path || '未配置路径';
            break;
        case 'script':
            summary = `${node.config.language || '未配置'}: ${node.config.scriptPath || '未配置路径'}`;
            break;
        case 'condition':
            summary = node.config.conditionType || '未配置条件';
            break;
        default:
            summary = '已配置';
    }
    
    contentElement.textContent = summary;
}

// 保存工作流
function saveWorkflow() {
    const name = document.getElementById('workflow-name').value.trim();
    
    if (!name) {
        showToast('请输入工作流名称', 'error');
        return;
    }
    
    if (workflowNodes.length === 0) {
        showToast('请添加至少一个节点', 'error');
        return;
    }
    
    const workflow = {
        id: generateId(),
        name: name,
        nodes: workflowNodes,
        connections: connections,
        createdAt: new Date().toISOString(),
        updatedAt: new Date().toISOString()
    };
    
    // 保存到本地存储
    workflows.push(workflow);
    localStorage.setItem('workflows', JSON.stringify(workflows));
    
    showToast('工作流保存成功');
    
    // 重置画布
    resetCanvas();
}

// 导入工作流
function importWorkflow() {
    importWorkflowFromFile(function(workflow) {
        if (workflow.nodes && workflow.connections) {
            // 清空当前画布
            resetCanvas();
            
            // 导入节点
            workflowNodes = workflow.nodes;
            connections = workflow.connections;
            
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
            document.getElementById('workflow-name').value = workflow.name || '导入的工作流';
            
            // 保存到历史记录
            saveToHistory();
            
            showToast('工作流导入成功');
        } else {
            showToast('导入失败：无效的工作流文件', 'error');
        }
    });
}

// 运行工作流
function runWorkflow() {
    const name = document.getElementById('workflow-name').value.trim();
    
    if (!name) {
        showToast('请输入工作流名称', 'error');
        return;
    }
    
    if (workflowNodes.length === 0) {
        showToast('请添加至少一个节点', 'error');
        return;
    }
    
    // 验证工作流
    const validationError = validateWorkflow();
    if (validationError) {
        showToast(`工作流验证失败: ${validationError}`, 'error');
        return;
    }
    
    // 创建工作流对象
    const workflow = {
        id: generateId(),
        name: name,
        nodes: workflowNodes,
        connections: connections
    };
    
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

// 验证工作流
function validateWorkflow() {
    // 检查是否有起始节点（没有输入连接的节点）
    const startNodes = workflowNodes.filter(node => 
        !connections.find(conn => conn.inputNodeId === node.id)
    );
    
    if (startNodes.length === 0) {
        return '工作流没有起始节点';
    }
    
    // 检查每个节点是否配置完整
    for (const node of workflowNodes) {
        const nodeType = nodeTypes[node.type];
        if (!nodeType) continue;
        
        for (const configItem of nodeType.config) {
            if (configItem.required && !node.config[configItem.name]) {
                return `${nodeType.name} (ID: ${node.id}) 缺少必要配置: ${configItem.label}`;
            }
        }
    }
    
    return null; // 验证通过
}

// 重置画布
function resetCanvas() {
    // 清空节点和连接
    workflowNodes = [];
    connections = [];
    selectedNode = null;
    
    // 清空画布元素
    document.getElementById('canvas-container').innerHTML = '';
    
    // 清空工作流名称
    document.getElementById('workflow-name').value = '';
    
    // 隐藏配置面板
    hideNodeConfigPanel();
    
    // 重置画布变换
    canvasOffset = { x: 0, y: 0 };
    canvasScale = 1;
    updateCanvasTransform(document.getElementById('canvas-container'));
    
    // 保存到历史记录
    saveToHistory();
}

// 保存到历史记录
function saveToHistory() {
    // 移除当前索引之后的历史记录
    actionHistory = actionHistory.slice(0, historyIndex + 1);
    
    // 保存当前状态
    actionHistory.push({
        nodes: JSON.parse(JSON.stringify(workflowNodes)),
        connections: JSON.parse(JSON.stringify(connections))
    });
    
    // 限制历史记录数量
    if (actionHistory.length > 50) {
        actionHistory.shift();
    } else {
        historyIndex++;
    }
}

// 撤销
function undo() {
    if (historyIndex > 0) {
        historyIndex--;
        restoreFromHistory();
    }
}

// 重做
function redo() {
    if (historyIndex < actionHistory.length - 1) {
        historyIndex++;
        restoreFromHistory();
    }
}

// 从历史记录恢复
function restoreFromHistory() {
    const historyItem = actionHistory[historyIndex];
    
    if (!historyItem) return;
    
    // 清空画布
    document.getElementById('canvas-container').innerHTML = '';
    
    // 恢复节点和连接
    workflowNodes = JSON.parse(JSON.stringify(historyItem.nodes));
    connections = JSON.parse(JSON.stringify(historyItem.connections));
    
    // 重新创建节点元素
    workflowNodes.forEach(node => {
        createNodeElement(node);
        updateNodeDisplay(node);
    });
    
    // 重新创建连接线
    connections.forEach(connection => {
        createConnectionElement(connection);
    });
    
    // 取消选择
    selectedNode = null;
    hideNodeConfigPanel();
    
    // 更新所有连接线
    updateConnections();
}