// 设置页面相关变量
let settings = JSON.parse(localStorage.getItem('settings')) || {
    defaultFolder: '',
    pythonPath: '',
    notifications: true,
    autoSave: true
};

// 初始化设置页面
function initSettings() {
    // 初始化基础设置表单
    const basicSettingsForm = document.getElementById('basic-settings-form');
    if (basicSettingsForm) {
        basicSettingsForm.addEventListener('submit', function(e) {
            e.preventDefault();
            saveBasicSettings();
        });
    }
    
    // 初始化个人信息表单
    const userInfoForm = document.getElementById('user-info-form');
    if (userInfoForm) {
        userInfoForm.addEventListener('submit', function(e) {
            e.preventDefault();
            saveUserInfo();
        });
    }
}

// 加载设置
function loadSettings() {
    // 加载基础设置
    document.getElementById('default-folder').value = settings.defaultFolder || '';
    document.getElementById('python-path').value = settings.pythonPath || '';
    
    // 加载用户信息
    if (currentUser) {
        document.getElementById('user-name').value = currentUser.name || '';
        document.getElementById('user-email').value = currentUser.email || '';
    }
}

// 保存基础设置
function saveBasicSettings() {
    const defaultFolder = document.getElementById('default-folder').value.trim();
    const pythonPath = document.getElementById('python-path').value.trim();
    
    // 更新设置
    settings.defaultFolder = defaultFolder;
    settings.pythonPath = pythonPath;
    
    // 保存到本地存储
    localStorage.setItem('settings', JSON.stringify(settings));
    
    showToast('基础设置已保存');
}

// 保存用户信息
function saveUserInfo() {
    if (!currentUser) return;
    
    const name = document.getElementById('user-name').value.trim();
    const email = document.getElementById('user-email').value.trim();
    
    // 验证邮箱格式
    if (email && !isValidEmail(email)) {
        showToast('请输入有效的邮箱地址', 'error');
        return;
    }
    
    // 更新用户信息
    currentUser.name = name;
    currentUser.email = email;
    
    // 保存到本地存储
    localStorage.setItem('currentUser', JSON.stringify(currentUser));
    
    showToast('个人信息已更新');
}

// 验证邮箱格式
function isValidEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}