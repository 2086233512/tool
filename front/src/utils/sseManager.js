import { ElMessage } from 'element-plus'

/**
 * SSE连接管理器
 * 负责建立SSE连接、格式化消息、分发事件
 */
class SseManager {
    constructor() {
        this.eventSource = null // 存储SSE连接实例
        this.baseApi = import.meta.env.VITE_APP_BASE_API // 基础接口地址
        this.defaultMsgStruct = { // 标准化默认数据结构
            type: 'TASK_NOTIFICATION',
            message: '',
            taskId: '',
            taskName: '',
            bucketName: '',
            clientName: ''
        }
    }

    /**
     * 建立SSE连接
     * @param {string} userId - 用户ID
     */
    connect(userId) {
        // 先关闭已有连接，避免重复连接
        this.disconnect()

        if (!userId) {
            console.error('SSE连接失败：用户ID为空')
            return
        }

        if (typeof(EventSource) === 'undefined') {
            console.error('浏览器不支持EventSource，无法建立SSE连接')
            return
        }

        // 拼接SSE连接地址
        const sseUrl = `${this.baseApi}/api/sse/connect/${userId}`
        this.eventSource = new EventSource(sseUrl)

        // 监听消息
        this.eventSource.onmessage = (event) => {
            try {
                const formattedData = this.normalizeMessage(event.data)
                console.log('SSE消息（标准化JSON）:', formattedData)
                // 分发自定义事件，供其他组件监听
                this.dispatchCustomEvent('taskAddedEvent', formattedData)
            } catch (error) {
                console.error('SSE消息格式化失败:', error)
            }
        }

        // 监听连接错误
        this.eventSource.onerror = (error) => {
            console.error('SSE连接错误:', error)
            this.disconnect()
        }

        // 监听连接成功
        this.eventSource.onopen = () => {
            console.log('SSE连接已成功建立')
        }
    }

    /**
     * 格式化SSE消息为标准JSON格式
     * @param {string} rawData - 原始SSE消息
     * @returns {object} 标准化的JSON对象
     */
    normalizeMessage(rawData) {
        // 深拷贝默认结构，避免污染原对象
        const result = { ...this.defaultMsgStruct }

        try {
            // 优先尝试直接解析JSON字符串
            const parsed = JSON.parse(rawData)
            // 合并解析结果到标准结构（覆盖默认值）
            return { ...result, ...parsed }
        } catch {
            // 如果不是JSON，解析文本格式（兼容原有逻辑）
            const text = String(rawData || '')
            // 提取文本中的关键信息
            const pick = (label) => {
                const m = text.match(new RegExp(label + '[：:]\\s*([^，,]+)'))
                return m ? m[1].trim() : ''
            }

            // 填充到标准结构中
            result.message = text
            result.taskId = pick('任务ID')
            result.taskName = pick('任务名称')
            result.bucketName = pick('客户端编码')
            result.clientName = pick('客户端名称')
            return result
        }
    }

    /**
     * 分发自定义事件
     * @param {string} eventName - 事件名
     * @param {object} data - 事件携带的数据
     */
    dispatchCustomEvent(eventName, data) {
        const customEvent = new CustomEvent(eventName, {
            detail: data,
            bubbles: true, // 允许事件冒泡
            cancelable: true
        })
        window.dispatchEvent(customEvent)
    }

    /**
     * 关闭SSE连接
     */
    disconnect() {
        if (this.eventSource) {
            this.eventSource.close()
            this.eventSource = null
            console.log('SSE连接已关闭')
        }
    }

    /**
     * 监听SSE消息事件（供外部组件使用）
     * @param {string} eventName - 事件名
     * @param {Function} callback - 回调函数
     */
    onMessage(eventName, callback) {
        window.addEventListener(eventName, (e) => {
            callback(e.detail)
        })
    }
}

// 导出单例实例（全局唯一SSE连接）
export default new SseManager()
