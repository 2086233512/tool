<template>
  <div class="workflow-editor">
    <!-- 顶部工具栏 -->
    <div class="toolbar">
      <el-form :inline="true" class="toolbar-form">
        <el-form-item label="工作流名称:">
          <el-input v-model="workflow.name" placeholder="输入工作流名称" style="width: 300px" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="runWorkflow">运行</el-button>
        </el-form-item>
        <el-form-item>
          <el-button type="success" @click="saveWorkflow">保存</el-button>
        </el-form-item>
        <el-form-item>
          <el-button @click="loadWorkflow">加载</el-button>
        </el-form-item>
        <el-form-item>
          <el-button type="danger" @click="deleteSelectedNode">删除节点</el-button>
        </el-form-item>
      </el-form>
    </div>

    <!-- 主要内容 -->
    <div class="main-content">
      <!-- 左侧节点库 -->
      <div class="node-library">
        <h3>节点库</h3>
        <div class="node-list">
          <div v-for="(nodes, category) in groupedNodes" :key="category" class="node-category">
            <div class="category-title">{{ category }}</div>
            <div
              v-for="node in nodes"
              :key="node.type"
              class="node-item"
              draggable="true"
              @dragstart="onDragStart($event, node.type)"
            >
              {{ node.name }}
            </div>
          </div>
        </div>
      </div>

      <!-- 中间工作流画布 -->
      <div class="workflow-canvas" ref="canvas">
        <h3>工作流画布</h3>
        <div 
          class="canvas-content" 
          @drop="onDrop" 
          @dragover.prevent 
          @dragenter.prevent
        >
          <div
            v-for="(node, index) in workflow.nodes"
            :key="index"
            class="node-box"
            :class="{ selected: selectedNodeIndex === index }"
            :style="{ left: node.position[0] + 'px', top: node.position[1] + 'px' }"
            @click="selectNode(index)"
            @mousedown="startNodeDrag(index, $event)"
          >
            <div class="node-header">
              <span class="node-name">{{ getNodeName(node.type) }}</span>
              <span class="node-index">#{{ index + 1 }}</span>
            </div>
            <div class="node-actions">
              <el-button size="mini" type="text" @click.stop="deleteNode(index)">删除</el-button>
            </div>
          </div>
        </div>
      </div>

      <!-- 右侧属性面板 -->
      <div class="property-panel">
        <h3>属性</h3>
        <el-tabs v-model="activeTab">
          <el-tab-pane label="节点属性" name="node">
            <div v-if="selectedNode" class="node-properties">
              <el-form label-width="100px">
                <el-form-item label="节点名称">
                  <el-input v-model="selectedNode.name" disabled />
                </el-form-item>
                <el-form-item v-for="(param, key) in getNodeParameters(selectedNode.type)" :key="key" :label="param.label">
                  <el-input
                    v-if="param.type === 'string'"
                    v-model="selectedNode.parameters[key]"
                    :placeholder="param.placeholder"
                    @input="updateParameter(key, selectedNode.parameters[key])"
                  />
                  <el-select
                    v-else-if="param.type === 'select'"
                    v-model="selectedNode.parameters[key]"
                    @change="updateParameter(key, selectedNode.parameters[key])"
                  >
                    <el-option
                      v-for="option in param.options"
                      :key="option"
                      :label="option"
                      :value="option"
                    />
                  </el-select>
                  <el-input-number
                    v-else-if="param.type === 'number'"
                    v-model="selectedNode.parameters[key]"
                    :min="param.min"
                    :max="param.max"
                    @change="updateParameter(key, selectedNode.parameters[key])"
                  />
                  <el-switch
                    v-else-if="param.type === 'boolean'"
                    v-model="selectedNode.parameters[key]"
                    @change="updateParameter(key, selectedNode.parameters[key])"
                  />
                </el-form-item>
              </el-form>
            </div>
            <div v-else class="property-empty">
              <el-empty description="请选择一个节点" />
            </div>
          </el-tab-pane>
          <el-tab-pane label="工作流属性" name="workflow">
            <el-form label-width="100px">
              <el-form-item label="描述">
                <el-input v-model="workflow.description" type="textarea" rows="3" />
              </el-form-item>
            </el-form>
          </el-tab-pane>
        </el-tabs>
      </div>
    </div>

    <!-- 底部日志输出 -->
    <div class="log-output">
      <h3>运行日志</h3>
      <el-scrollbar>
        <div class="log-content">
          <div v-for="(log, index) in logs" :key="index" :class="getLogClass(log.type)">
            <span class="log-time">{{ log.time }}</span>
            <span class="log-content">{{ log.content }}</span>
          </div>
        </div>
      </el-scrollbar>
    </div>

    <!-- 加载文件对话框 -->
    <el-dialog
      v-model="loadDialogVisible"
      title="加载工作流"
      width="500px"
    >
      <el-upload
        class="upload-demo"
        action="#"
        :auto-upload="false"
        :on-change="handleFileChange"
        :show-file-list="false"
      >
        <el-button type="primary">选择文件</el-button>
      </el-upload>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="loadDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="confirmLoadWorkflow">确认加载</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import * as workflowApi from '@/api/workflow'

// 工作流数据
const workflow = reactive({
  name: '新工作流',
  description: '',
  nodes: [],
  connections: []
})

// 状态
const selectedNodeIndex = ref(-1)
const activeTab = ref('node')
const logs = ref([])
const loadDialogVisible = ref(false)
const selectedFile = ref(null)
const canvas = ref(null)
const isDragging = ref(false)
const dragNodeIndex = ref(-1)
const dragOffset = ref({ x: 0, y: 0 })

// 节点类型定义
const nodeTypes = {
  // 浏览器节点
  browser_open: {
    name: '打开网页',
    category: '浏览器',
    parameters: {
      url: { type: 'string', label: 'URL', default: 'https://www.baidu.com' }
    }
  },
  browser_search: {
    name: '搜索',
    category: '浏览器',
    parameters: {
      query: { type: 'string', label: '搜索关键词', default: 'Python教程' }
    }
  },
  browser_click: {
    name: '点击元素',
    category: '浏览器',
    parameters: {
      by: { type: 'select', label: '选择器类型', options: ['css_selector', 'id', 'name', 'xpath'], default: 'css_selector' },
      selector: { type: 'string', label: '选择器', default: '' }
    }
  },
  browser_input: {
    name: '输入文本',
    category: '浏览器',
    parameters: {
      by: { type: 'select', label: '选择器类型', options: ['css_selector', 'id', 'name', 'xpath'], default: 'css_selector' },
      selector: { type: 'string', label: '选择器', default: '' },
      text: { type: 'string', label: '输入文本', default: '' }
    }
  },
  // Excel节点
  excel_create: {
    name: '创建Excel',
    category: '办公',
    parameters: {
      file_path: { type: 'string', label: '文件路径', default: 'output.xlsx' }
    }
  },
  excel_read: {
    name: '读取Excel',
    category: '办公',
    parameters: {
      file_path: { type: 'string', label: '文件路径', default: 'data.xlsx' }
    }
  },
  // 系统节点
  mouse_click: {
    name: '鼠标点击',
    category: '系统',
    parameters: {
      x: { type: 'number', label: 'X坐标', default: 500, min: 0, max: 3840 },
      y: { type: 'number', label: 'Y坐标', default: 500, min: 0, max: 2160 },
      button: { type: 'select', label: '鼠标按钮', options: ['left', 'right', 'middle'], default: 'left' }
    }
  },
  keyboard_type: {
    name: '键盘输入',
    category: '系统',
    parameters: {
      text: { type: 'string', label: '输入文本', default: 'Hello World' }
    }
  },
  hotkey: {
    name: '快捷键',
    category: '系统',
    parameters: {
      keys: { type: 'string', label: '快捷键', default: 'ctrl,c', placeholder: '例如: ctrl,c' }
    }
  },
  // 文件节点
  file_read: {
    name: '读取文件',
    category: '文件',
    parameters: {
      file_path: { type: 'string', label: '文件路径', default: 'input.txt' }
    }
  },
  file_write: {
    name: '写入文件',
    category: '文件',
    parameters: {
      file_path: { type: 'string', label: '文件路径', default: 'output.txt' },
      content: { type: 'string', label: '文件内容', default: 'Hello World' }
    }
  }
}

// 按类别组织节点
const groupedNodes = computed(() => {
  const groups = {}
  for (const [type, node] of Object.entries(nodeTypes)) {
    if (!groups[node.category]) {
      groups[node.category] = []
    }
    groups[node.category].push({ ...node, type })
  }
  return groups
})

// 获取选中的节点
const selectedNode = computed(() => {
  if (selectedNodeIndex.value >= 0 && selectedNodeIndex.value < workflow.nodes.length) {
    return workflow.nodes[selectedNodeIndex.value]
  }
  return null
})

// 拖拽开始
const onDragStart = (event, nodeType) => {
  console.log('拖拽开始:', nodeType)
  event.dataTransfer.setData('text/plain', nodeType)
  event.dataTransfer.effectAllowed = 'copy'
}

// 拖放处理
const onDrop = (event) => {
  event.preventDefault()
  const nodeType = event.dataTransfer.getData('text/plain')
  console.log('拖放节点:', nodeType)
  
  if (nodeType && nodeTypes[nodeType]) {
    const canvasRect = canvas.value.getBoundingClientRect()
    const x = event.clientX - canvasRect.left - 75 // 节点宽度的一半
    const y = event.clientY - canvasRect.top - 40  // 节点高度的一半
    
    // 创建节点
    const nodeData = {
      type: nodeType,
      name: nodeTypes[nodeType].name,
      position: [x, y],
      parameters: {}
    }
    
    // 初始化参数
    for (const [key, param] of Object.entries(nodeTypes[nodeType].parameters)) {
      nodeData.parameters[key] = param.default
    }
    
    workflow.nodes.push(nodeData)
    selectedNodeIndex.value = workflow.nodes.length - 1
    console.log('节点添加成功:', nodeData)
  }
}

// 开始拖拽节点位置
const startNodeDrag = (index, event) => {
  isDragging.value = true
  dragNodeIndex.value = index
  
  const nodeElement = event.currentTarget
  const nodeRect = nodeElement.getBoundingClientRect()
  const canvasRect = canvas.value.getBoundingClientRect()
  
  dragOffset.value = {
    x: event.clientX - nodeRect.left,
    y: event.clientY - nodeRect.top
  }
  
  // 阻止默认行为
  event.preventDefault()
  
  // 添加鼠标移动和释放事件
  document.addEventListener('mousemove', handleNodeDrag)
  document.addEventListener('mouseup', stopNodeDrag)
}

// 处理节点拖拽
const handleNodeDrag = (event) => {
  if (isDragging.value && dragNodeIndex.value >= 0) {
    const canvasRect = canvas.value.getBoundingClientRect()
    const x = event.clientX - canvasRect.left - dragOffset.value.x
    const y = event.clientY - canvasRect.top - dragOffset.value.y
    
    workflow.nodes[dragNodeIndex.value].position = [x, y]
  }
}

// 停止节点拖拽
const stopNodeDrag = () => {
  isDragging.value = false
  dragNodeIndex.value = -1
  
  // 移除事件监听器
  document.removeEventListener('mousemove', handleNodeDrag)
  document.removeEventListener('mouseup', stopNodeDrag)
}

// 选择节点
const selectNode = (index) => {
  selectedNodeIndex.value = index
  activeTab.value = 'node'
}

// 获取节点名称
const getNodeName = (nodeType) => {
  return nodeTypes[nodeType]?.name || '未知节点'
}

// 获取节点参数
const getNodeParameters = (nodeType) => {
  return nodeTypes[nodeType]?.parameters || {}
}

// 更新参数
const updateParameter = (paramName, value) => {
  if (selectedNode.value) {
    selectedNode.value.parameters[paramName] = value
  }
}

// 删除节点
const deleteNode = (index) => {
  workflow.nodes.splice(index, 1)
  if (selectedNodeIndex.value === index) {
    selectedNodeIndex.value = -1
  } else if (selectedNodeIndex.value > index) {
    selectedNodeIndex.value--
  }
}

// 删除选中的节点
const deleteSelectedNode = () => {
  if (selectedNodeIndex.value >= 0) {
    deleteNode(selectedNodeIndex.value)
  }
}

// 运行工作流
const runWorkflow = async () => {
  logs.value = []
  addLog('info', `开始运行工作流: ${workflow.name}`)
  
  try {
    // 首先保存工作流
    addLog('info', '正在保存工作流...')
    
    // 构建工作流数据
    // 构建工作流数据 - 清理节点参数中的特殊字符
    const cleanNodes = workflow.nodes.map(node => {
      const cleanedNode = { ...node }
      if (cleanedNode.parameters) {
        const cleanParams = {}
        for (const [key, value] of Object.entries(cleanedNode.parameters)) {
          if (typeof value === 'string') {
            cleanParams[key] = value.replace(/`/g, '').trim()
          } else {
            cleanParams[key] = value
          }
        }
        cleanedNode.parameters = cleanParams
      }
      return cleanedNode
    })
    
    const workflowData = {
      workflowName: workflow.name,
      description: workflow.description,
      nodes: JSON.stringify(cleanNodes),
      status: 1
    }
    
    // 调用后端 API 保存工作流
    const saveResponse = await workflowApi.createWorkflow(workflowData)
    
    if (saveResponse.code === 200) {
      const workflowId = saveResponse.data.workflowId || 1 // 假设默认ID为1
      addLog('success', `工作流保存成功，ID: ${workflowId}`)
      
      // 调用后端 API 执行工作流
      addLog('info', '正在执行工作流...')
      const executeResponse = await workflowApi.executeWorkflow(workflowId)
      
      if (executeResponse.code === 200) {
        addLog('success', '工作流执行完成！')
        
        // 显示执行结果
        const result = executeResponse.data
        if (result.nodeResults) {
          result.nodeResults.forEach((nodeResult, index) => {
            if (nodeResult.success) {
              addLog('success', `✅ #${index + 1} ${nodeResult.nodeName}: 执行成功`)
              if (nodeResult.output) {
                addLog('info', `   输出: ${nodeResult.output}`)
              }
            } else {
              addLog('error', `❌ #${index + 1} ${nodeResult.nodeName}: 执行失败`)
              if (nodeResult.error) {
                addLog('error', `   错误: ${nodeResult.error}`)
              }
            }
          })
        }
        
        addLog('success', '🎉 工作流执行完成！')
      } else {
        addLog('error', `执行失败: ${executeResponse.msg}`)
      }
    } else {
      addLog('error', `保存失败: ${saveResponse.msg}`)
    }
  } catch (error) {
    addLog('error', `执行失败: ${error.message}`)
  }
}

// 保存工作流
const saveWorkflow = () => {
  const fileName = `${workflow.name || 'workflow'}.json`
  const dataStr = JSON.stringify(workflow, null, 2)
  const dataBlob = new Blob([dataStr], { type: 'application/json' })
  
  const link = document.createElement('a')
  link.href = URL.createObjectURL(dataBlob)
  link.download = fileName
  link.click()
  
  addLog('info', `工作流已保存为: ${fileName}`)
}

// 加载工作流
const loadWorkflow = () => {
  loadDialogVisible.value = true
}

// 处理文件选择
const handleFileChange = (file) => {
  selectedFile.value = file.raw
}

// 确认加载工作流
const confirmLoadWorkflow = () => {
  if (selectedFile.value) {
    const reader = new FileReader()
    reader.onload = (e) => {
      try {
        const data = JSON.parse(e.target.result)
        Object.assign(workflow, data)
        selectedNodeIndex.value = -1
        addLog('info', '工作流加载成功')
      } catch (error) {
        addLog('error', `加载失败: ${error.message}`)
      }
    }
    reader.readAsText(selectedFile.value)
  }
  loadDialogVisible.value = false
  selectedFile.value = null
}

// 添加日志
const addLog = (type, content) => {
  const time = new Date().toLocaleTimeString()
  logs.value.push({ type, content, time })
}

// 获取日志样式类
const getLogClass = (type) => {
  switch (type) {
    case 'success': return 'log-success'
    case 'error': return 'log-error'
    case 'info': return 'log-info'
    default: return 'log-info'
  }
}

onMounted(() => {
  // 初始化
  addLog('info', '工作流编辑器已就绪')
})
</script>

<style scoped>
.workflow-editor {
  height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: #f5f7fa;
}

.toolbar {
  background-color: #ffffff;
  border-bottom: 1px solid #e4e7ed;
  padding: 10px 20px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.toolbar-form {
  display: flex;
  align-items: center;
  gap: 10px;
}

.main-content {
  flex: 1;
  display: flex;
  padding: 20px;
  gap: 20px;
  overflow: hidden;
}

.node-library {
  width: 200px;
  background-color: #ffffff;
  border-radius: 4px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  overflow: hidden;
  display: flex;
  flex-direction: column;
}

.node-library h3 {
  margin: 0;
  padding: 15px;
  background-color: #f0f2f5;
  border-bottom: 1px solid #e4e7ed;
  font-size: 14px;
  font-weight: 600;
}

.node-list {
  flex: 1;
  overflow-y: auto;
}

.node-category {
  border-bottom: 1px solid #e4e7ed;
}

.category-title {
  padding: 8px 15px;
  background-color: #f5f7fa;
  font-weight: 600;
  font-size: 13px;
  color: #666;
}

.node-item {
  padding: 8px 15px;
  cursor: move;
  transition: background-color 0.2s;
  border-bottom: 1px solid #f0f0f0;
}

.node-item:hover {
  background-color: #e6f7ff;
}

.workflow-canvas {
  flex: 1;
  background-color: #ffffff;
  border-radius: 4px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  display: flex;
  flex-direction: column;
  position: relative;
}

.workflow-canvas h3 {
  margin: 0;
  padding: 15px;
  background-color: #f0f2f5;
  border-bottom: 1px solid #e4e7ed;
  font-size: 14px;
  font-weight: 600;
}

.canvas-content {
  flex: 1;
  position: relative;
  background-color: #fafafa;
  background-image: 
    linear-gradient(0deg, transparent 24%, rgba(255, 255, 255, .5) 25%, rgba(255, 255, 255, .5) 26%, transparent 27%, transparent 74%, rgba(255, 255, 255, .5) 75%, rgba(255, 255, 255, .5) 76%, transparent 77%, transparent),
    linear-gradient(90deg, transparent 24%, rgba(255, 255, 255, .5) 25%, rgba(255, 255, 255, .5) 26%, transparent 27%, transparent 74%, rgba(255, 255, 255, .5) 75%, rgba(255, 255, 255, .5) 76%, transparent 77%, transparent);
  background-size: 50px 50px;
  overflow: auto;
}

.node-box {
  position: absolute;
  width: 150px;
  height: 80px;
  background-color: #e6f7ff;
  border: 2px solid #1890ff;
  border-radius: 4px;
  cursor: move;
  transition: all 0.2s;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  padding: 10px;
}

.node-box:hover {
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.15);
}

.node-box.selected {
  border-color: #52c41a;
  background-color: #f6ffed;
}

.node-header {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.node-name {
  font-size: 14px;
  font-weight: 600;
  color: #333;
}

.node-index {
  font-size: 12px;
  color: #666;
}

.node-actions {
  display: flex;
  justify-content: flex-end;
}

.property-panel {
  width: 300px;
  background-color: #ffffff;
  border-radius: 4px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  display: flex;
  flex-direction: column;
}

.property-panel h3 {
  margin: 0;
  padding: 15px;
  background-color: #f0f2f5;
  border-bottom: 1px solid #e4e7ed;
  font-size: 14px;
  font-weight: 600;
}

.node-properties {
  padding: 15px;
  overflow-y: auto;
}

.property-empty {
  padding: 40px 20px;
  text-align: center;
}

.log-output {
  height: 200px;
  background-color: #ffffff;
  border-top: 1px solid #e4e7ed;
  display: flex;
  flex-direction: column;
}

.log-output h3 {
  margin: 0;
  padding: 10px 20px;
  background-color: #f0f2f5;
  border-bottom: 1px solid #e4e7ed;
  font-size: 14px;
  font-weight: 600;
}

.log-content {
  flex: 1;
  padding: 10px 20px;
  overflow-y: auto;
  font-family: 'Courier New', monospace;
  font-size: 12px;
  line-height: 1.4;
}

.log-time {
  color: #999;
  margin-right: 10px;
}

.log-success {
  color: #52c41a;
}

.log-error {
  color: #f5222d;
}

.log-info {
  color: #1890ff;
}
</style>