// 全局变量
let currentUser = null;
let currentPage = 'workflow-create';
let workflows = JSON.parse(localStorage.getItem('workflows')) || [];
let runningRecords = JSON.parse(localStorage.getItem('runningRecords')) || [];

// 页面加载完成后执行
document.addEventListener('DOMContentLoaded', function() {
    // 初始化登录功能
    initLogin();
    
    // 初始化页面切换
    initPageNavigation();
    
    // 初始化各页面功能
    initWorkflowCreate();
    initWorkflowList();
    initRecordList();
    initSettings();
    
    // 检查本地存储中的用户信息
    checkUserLogin();
});

// 检查用户是否已登录
function checkUserLogin() {
    const savedUser = localStorage.getItem('currentUser');
    if (savedUser) {
        currentUser = JSON.parse(savedUser);
        showMainApp();
    } else {
        showLoginPage();
    }
}

// 显示登录页面
function showLoginPage() {
    document.getElementById('login-page').classList.remove('hidden');
    document.getElementById('main-app').classList.add('hidden');
}

// 显示主应用
function showMainApp() {
    document.getElementById('login-page').classList.add('hidden');
    document.getElementById('main-app').classList.remove('hidden');
    updateUserInfo();
}

// 更新用户信息显示
function updateUserInfo() {
    // 在需要显示用户信息的地方更新
    console.log('Current user:', currentUser);
}

// 初始化登录功能
function initLogin() {
    const loginForm = document.getElementById('login-form');
    loginForm.addEventListener('submit', function(e) {
        e.preventDefault();
        
        const username = document.getElementById('username').value;
        const password = document.getElementById('password').value;
        
        // 模拟登录验证（实际应用中应该调用后端API）
        if (username && password) {
            currentUser = {
                username: username,
                name: username.charAt(0).toUpperCase() + username.slice(1),
                email: `${username}@example.com`
            };
            
            // 保存用户信息到本地存储
            localStorage.setItem('currentUser', JSON.stringify(currentUser));
            
            // 显示主应用
            showMainApp();
            
            // 显示欢迎消息
            showToast(`欢迎回来，${currentUser.name}！`);
        } else {
            showToast('请输入用户名和密码', 'error');
        }
    });
    
    // 初始化退出登录按钮
    document.getElementById('logout-btn').addEventListener('click', function() {
        currentUser = null;
        localStorage.removeItem('currentUser');
        showLoginPage();
        showToast('已成功退出登录');
    });
}

// 初始化页面导航
function initPageNavigation() {
    const navItems = document.querySelectorAll('.nav-item');
    navItems.forEach(item => {
        item.addEventListener('click', function(e) {
            e.preventDefault();
            
            const page = this.getAttribute('data-page');
            switchPage(page);
            
            // 更新导航项样式
            navItems.forEach(nav => {
                nav.classList.remove('bg-gray-900', 'text-white');
                nav.classList.add('text-gray-300', 'hover:bg-gray-700', 'hover:text-white');
            });
            
            this.classList.remove('text-gray-300', 'hover:bg-gray-700', 'hover:text-white');
            this.classList.add('bg-gray-900', 'text-white');
        });
    });
}

// 切换页面
function switchPage(page) {
    // 隐藏所有页面
    document.querySelectorAll('.page-content').forEach(content => {
        content.classList.add('hidden');
    });
    
    // 显示目标页面
    document.getElementById(`${page}-page`).classList.remove('hidden');
    
    // 更新当前页面
    currentPage = page;
    
    // 根据页面类型执行特定的初始化
    switch(page) {
        case 'workflow-list':
            loadWorkflowList();
            break;
        case 'record-list':
            loadRunningRecords();
            break;
        case 'settings':
            loadSettings();
            break;
    }
}

// 显示提示消息
function showToast(message, type = 'success') {
    // 创建提示元素
    const toast = document.createElement('div');
    toast.className = `fixed top-4 right-4 px-6 py-3 rounded-lg shadow-lg z-50 transform transition-all duration-300 translate-y-0 opacity-0 ${type === 'error' ? 'bg-red-500' : 'bg-green-500'} text-white`;
    toast.textContent = message;
    
    // 添加到页面
    document.body.appendChild(toast);
    
    // 显示提示
    setTimeout(() => {
        toast.classList.remove('translate-y-0', 'opacity-0');
        toast.classList.add('translate-y-0', 'opacity-100');
    }, 10);
    
    // 自动隐藏
    setTimeout(() => {
        toast.classList.remove('opacity-100');
        toast.classList.add('opacity-0', 'translate-y-[-20px]');
        
        // 移除元素
        setTimeout(() => {
            document.body.removeChild(toast);
        }, 300);
    }, 3000);
}

// 生成唯一ID
function generateId() {
    return Date.now().toString(36) + Math.random().toString(36).substr(2);
}

// 格式化日期时间
function formatDateTime(date) {
    const d = new Date(date);
    const year = d.getFullYear();
    const month = String(d.getMonth() + 1).padStart(2, '0');
    const day = String(d.getDate()).padStart(2, '0');
    const hours = String(d.getHours()).padStart(2, '0');
    const minutes = String(d.getMinutes()).padStart(2, '0');
    
    return `${year}-${month}-${day} ${hours}:${minutes}`;
}

// 模拟API请求
function mockApiRequest(endpoint, method = 'GET', data = null) {
    return new Promise((resolve, reject) => {
        // 模拟网络延迟
        setTimeout(() => {
            console.log(`[Mock API] ${method} ${endpoint}`, data);
            
            // 根据不同的endpoint返回不同的模拟数据
            switch(endpoint) {
                case '/api/workflows':
                    if (method === 'GET') {
                        resolve(workflows);
                    } else if (method === 'POST') {
                        const newWorkflow = {
                            id: generateId(),
                            ...data,
                            createdAt: new Date().toISOString()
                        };
                        workflows.push(newWorkflow);
                        localStorage.setItem('workflows', JSON.stringify(workflows));
                        resolve(newWorkflow);
                    }
                    break;
                    
                case '/api/records':
                    if (method === 'GET') {
                        resolve(runningRecords);
                    } else if (method === 'POST') {
                        const newRecord = {
                            id: generateId(),
                            ...data,
                            status: 'running',
                            logs: ['开始执行工作流...'],
                            createdAt: new Date().toISOString()
                        };
                        runningRecords.push(newRecord);
                        localStorage.setItem('runningRecords', JSON.stringify(runningRecords));
                        
                        // 模拟工作流执行
                        simulateWorkflowExecution(newRecord.id);
                        
                        resolve(newRecord);
                    }
                    break;
                    
                default:
                    resolve({ success: true });
            }
        }, 500);
    });
}

// 模拟工作流执行
function simulateWorkflowExecution(recordId) {
    const record = runningRecords.find(r => r.id === recordId);
    if (!record) return;
    
    // 模拟执行过程
    let step = 0;
    const totalSteps = Math.floor(Math.random() * 5) + 3;
    
    const interval = setInterval(() => {
        step++;
        
        // 添加日志
        record.logs.push(`执行步骤 ${step}/${totalSteps}...`);
        
        // 随机生成成功或失败
        if (step === totalSteps) {
            const success = Math.random() > 0.3; // 70% 成功率
            record.status = success ? 'success' : 'failed';
            record.logs.push(success ? '工作流执行成功！' : '工作流执行失败！');
            clearInterval(interval);
        }
        
        // 更新本地存储
        localStorage.setItem('runningRecords', JSON.stringify(runningRecords));
        
        // 如果当前在运行记录页面，更新显示
        if (currentPage === 'record-list') {
            loadRunningRecords();
        }
    }, 1000);
}

// 导出工作流为JSON文件
function exportWorkflow(workflow) {
    const dataStr = JSON.stringify(workflow, null, 2);
    const dataUri = 'data:application/json;charset=utf-8,' + encodeURIComponent(dataStr);
    
    const exportFileDefaultName = `${workflow.name || 'workflow'}_${Date.now()}.json`;
    
    const linkElement = document.createElement('a');
    linkElement.setAttribute('href', dataUri);
    linkElement.setAttribute('download', exportFileDefaultName);
    linkElement.click();
}

// 导入工作流从JSON文件
function importWorkflowFromFile(callback) {
    const input = document.createElement('input');
    input.type = 'file';
    input.accept = '.json';
    
    input.onchange = e => {
        const file = e.target.files[0];
        if (!file) return;
        
        const reader = new FileReader();
        reader.onload = event => {
            try {
                const workflow = JSON.parse(event.target.result);
                callback(workflow);
            } catch (error) {
                showToast('导入失败：无效的JSON文件', 'error');
            }
        };
        reader.readAsText(file);
    };
    
    input.click();
}