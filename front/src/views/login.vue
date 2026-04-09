<template>
  <div class="login">
    <div class="login-container">
      <div class="login-header">
        <div class="logo">
          <svg-icon icon-class="icon" class="logo-icon" />
          <h1 class="system-title">{{ title }}</h1>
        </div>
        <p class="login-subtitle">软件定义卫星脚手架项目管理系统</p>
      </div>
      <el-form ref="loginRef" :model="loginForm" :rules="loginRules" class="login-form">
        <el-form-item prop="username">
          <el-input
            v-model="loginForm.username"
            type="text"
            size="large"
            auto-complete="off"
            placeholder="请输入账号"
            class="login-input"
          >
            <template #prefix><svg-icon icon-class="user" class="el-input__icon input-icon" /></template>
          </el-input>
        </el-form-item>
        <el-form-item prop="password">
          <el-input
            v-model="loginForm.password"
            type="password"
            size="large"
            auto-complete="off"
            placeholder="请输入密码"
            @keyup.enter="handleLogin"
            class="login-input"
          >
            <template #prefix><svg-icon icon-class="password" class="el-input__icon input-icon" /></template>
          </el-input>
        </el-form-item>
        <el-form-item prop="code" v-if="captchaEnabled">
          <div class="code-input-container">
            <el-input
              v-model="loginForm.code"
              size="large"
              auto-complete="off"
              placeholder="请输入验证码"
              @keyup.enter="handleLogin"
              class="login-input code-input"
            >
              <template #prefix><svg-icon icon-class="validCode" class="el-input__icon input-icon" /></template>
            </el-input>
            <div class="login-code">
              <img :src="codeUrl" @click="getCode" class="login-code-img"/>
            </div>
          </div>
        </el-form-item>
        <div class="login-options">
          <el-checkbox v-model="loginForm.rememberMe" class="remember-me">记住密码</el-checkbox>
          <div v-if="register" class="register-link">
            <router-link class="link-type" :to="'/register'">立即注册</router-link>
          </div>
        </div>
        <el-form-item style="width:100%;">
          <el-button
            :loading="loading"
            size="large"
            type="primary"
            style="width:100%;"
            @click.prevent="handleLogin"
            class="login-button"
          >
            <span v-if="!loading">登录</span>
            <span v-else>登录中...</span>
          </el-button>
        </el-form-item>
      </el-form>
      <div class="login-footer">
        <p>© 2026 软件定义卫星脚手架项目</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { getCodeImg, getInfo } from "@/api/login"
import Cookies from "js-cookie"
import {useRouter, useRoute} from "vue-router";
import { encrypt, decrypt } from "@/utils/jsencrypt"
import useUserStore from '@/store/modules/user'
import sseManager from "@/utils/sseManager.js";

const title = import.meta.env.VITE_APP_TITLE
const userStore = useUserStore()
const route = useRoute()
const router = useRouter()
const { proxy } = getCurrentInstance()

const loginForm = ref({
  username: "admin",
  password: "admin123",
  rememberMe: false,
  code: "",
  uuid: ""
})

const loginRules = {
  username: [{ required: true, trigger: "blur", message: "请输入您的账号" }],
  password: [{ required: true, trigger: "blur", message: "请输入您的密码" }],
  code: [{ required: true, trigger: "change", message: "请输入验证码" }]
}

const codeUrl = ref("")
const loading = ref(false)
// 验证码开关
const captchaEnabled = ref(false)

// 注册开关
const register = ref(false)
const redirect = ref(undefined)

watch(route, (newRoute) => {
    redirect.value = newRoute.query && newRoute.query.redirect
}, { immediate: true })

function handleLogin() {
  proxy.$refs.loginRef.validate(valid => {
    if (valid) {
      loading.value = true
      // 勾选了需要记住密码设置在 cookie 中设置记住用户名和密码
      if (loginForm.value.rememberMe) {
        Cookies.set("username", loginForm.value.username, { expires: 30 })
        Cookies.set("password", encrypt(loginForm.value.password), { expires: 30 })
        Cookies.set("rememberMe", loginForm.value.rememberMe, { expires: 30 })
      } else {
        // 否则移除
        Cookies.remove("username")
        Cookies.remove("password")
        Cookies.remove("rememberMe")
      }
      // 调用action的登录方法
      userStore.login(loginForm.value).then(() => {
        // 登录成功后，获取用户信息并建立SSE连接
        getInfo().then(res => {
          const userId = res.user.userId;
          sseManager.connect(userId);
        }).catch(err => {
          console.log('获取用户信息失败',err)
        });

        const query = route.query
        const otherQueryParams = Object.keys(query).reduce((acc, cur) => {
          if (cur !== "redirect") {
            acc[cur] = query[cur]
          }
          return acc
        }, {})
        router.push({ path: redirect.value || "/", query: otherQueryParams })
      }).catch(() => {
        loading.value = false
        // 重新获取验证码
        if (captchaEnabled.value) {
          getCode()
        }
      })
    }
  })
}

function getCode() {
  getCodeImg().then(res => {
    captchaEnabled.value = res.captchaEnabled === undefined ? true : res.captchaEnabled
    if (captchaEnabled.value) {
      codeUrl.value = "data:image/gif;base64," + res.img
      loginForm.value.uuid = res.uuid
    }
  })
}

function getCookie() {
  const username = Cookies.get("username")
  const password = Cookies.get("password")
  const rememberMe = Cookies.get("rememberMe")
  loginForm.value = {
    username: username === undefined ? loginForm.value.username : username,
    password: password === undefined ? loginForm.value.password : decrypt(password),
    rememberMe: rememberMe === undefined ? false : Boolean(rememberMe)
  }
}

getCode()
getCookie()
</script>

<style lang='scss' scoped>
.login {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  position: relative;
  overflow: hidden;
  
  &:before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: url("../assets/images/login-background.jpg") center/cover no-repeat;
    opacity: 0.1;
    z-index: 0;
  }
  
  .login-container {
    position: relative;
    z-index: 1;
    width: 420px;
    max-width: 90%;
    background: rgba(255, 255, 255, 0.95);
    backdrop-filter: blur(10px);
    border-radius: var(--border-radius-xl);
    box-shadow: var(--shadow-xl);
    padding: 40px;
    animation: slideInUp 0.6s ease-out;
    transition: all var(--transition-normal);
    
    &:hover {
      box-shadow: var(--shadow-xl), 0 0 30px rgba(59, 130, 246, 0.2);
    }
  }
  
  .login-header {
    text-align: center;
    margin-bottom: 32px;
    
    .logo {
      display: flex;
      align-items: center;
      justify-content: center;
      margin-bottom: 16px;
      
      .logo-icon {
        width: 48px;
        height: 48px;
        color: var(--primary);
        margin-right: 12px;
        animation: pulse 2s infinite;
      }
      
      .system-title {
        font-size: 24px;
        font-weight: 600;
        color: var(--neutral-800);
        margin: 0;
      }
    }
    
    .login-subtitle {
      font-size: 14px;
      color: var(--neutral-500);
      margin: 0;
    }
  }
  
  .login-form {
    width: 100%;
    
    .login-input {
      height: 48px;
      border-radius: var(--border-radius-md);
      border: 1px solid var(--neutral-200);
      transition: all var(--transition-fast);
      
      &:hover {
        border-color: var(--primary-light);
        box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
      }
      
      &.is-focus {
        border-color: var(--primary);
        box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.2);
      }
      
      input {
        height: 48px;
        font-size: 14px;
      }
    }
    
    .input-icon {
      height: 48px;
      width: 20px;
      margin-left: 12px;
      color: var(--neutral-400);
    }
  }
  
  .code-input-container {
    display: flex;
    gap: 12px;
    align-items: center;
    
    .code-input {
      flex: 1;
    }
  }
  
  .login-code {
    height: 48px;
    border-radius: var(--border-radius-md);
    overflow: hidden;
    box-shadow: var(--shadow-sm);
    
    img {
      cursor: pointer;
      vertical-align: middle;
      transition: transform var(--transition-fast);
      
      &:hover {
        transform: scale(1.02);
      }
    }
  }
  
  .login-code-img {
    height: 48px;
    width: 120px;
    object-fit: cover;
  }
  
  .login-options {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin: 24px 0;
    
    .remember-me {
      font-size: 14px;
      color: var(--neutral-600);
      
      .el-checkbox__label {
        margin-left: 8px;
      }
    }
    
    .register-link {
      font-size: 14px;
    }
  }
  
  .login-button {
    height: 48px;
    font-size: 16px;
    font-weight: 500;
    border-radius: var(--border-radius-md);
    transition: all var(--transition-fast);
    
    &:hover {
      transform: translateY(-2px);
      box-shadow: var(--shadow-md);
    }
    
    &:active {
      transform: translateY(0);
    }
  }
  
  .login-footer {
    text-align: center;
    margin-top: 32px;
    
    p {
      font-size: 12px;
      color: var(--neutral-500);
      margin: 0;
    }
  }
  
  .link-type {
    color: var(--primary);
    transition: color var(--transition-fast);
    
    &:hover {
      color: var(--primary-dark);
      text-decoration: underline;
    }
  }
}

// 动画效果
@keyframes slideInUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes pulse {
  0%, 100% {
    transform: scale(1);
  }
  50% {
    transform: scale(1.05);
  }
}

// 响应式设计
@media (max-width: 768px) {
  .login {
    padding: 0 20px;
    
    .login-container {
      padding: 32px 24px;
    }
  }
}
</style>
