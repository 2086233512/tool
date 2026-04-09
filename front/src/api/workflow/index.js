import request from '@/utils/request'

// 工作流相关API
export function getWorkflowList(params) {
  return request({
    url: '/workflow/workflow/list',
    method: 'get',
    params
  })
}

export function getWorkflowById(id) {
  return request({
    url: `/workflow/workflow/${id}`,
    method: 'get'
  })
}

export function createWorkflow(data) {
  return request({
    url: '/workflow/workflow',
    method: 'post',
    data
  })
}

export function updateWorkflow(data) {
  return request({
    url: '/workflow/workflow',
    method: 'put',
    data
  })
}

export function deleteWorkflow(ids) {
  return request({
    url: `/workflow/workflow/${ids}`,
    method: 'delete'
  })
}

export function executeWorkflow(id) {
  return request({
    url: `/workflow/workflow/execute/${id}`,
    method: 'post'
  })
}

// 工作流节点相关API
export function getWorkflowNodeList(params) {
  return request({
    url: '/workflow/node/list',
    method: 'get',
    params
  })
}

export function getWorkflowNodeById(id) {
  return request({
    url: `/workflow/node/${id}`,
    method: 'get'
  })
}

export function createWorkflowNode(data) {
  return request({
    url: '/workflow/node',
    method: 'post',
    data
  })
}

export function updateWorkflowNode(data) {
  return request({
    url: '/workflow/node',
    method: 'put',
    data
  })
}

export function deleteWorkflowNode(ids) {
  return request({
    url: `/workflow/node/${ids}`,
    method: 'delete'
  })
}

// 工作流执行记录相关API
export function getWorkflowExecutionList(params) {
  return request({
    url: '/workflow/execution/list',
    method: 'get',
    params
  })
}

export function getWorkflowExecutionById(id) {
  return request({
    url: `/workflow/execution/${id}`,
    method: 'get'
  })
}

export function createWorkflowExecution(data) {
  return request({
    url: '/workflow/execution',
    method: 'post',
    data
  })
}

export function updateWorkflowExecution(data) {
  return request({
    url: '/workflow/execution',
    method: 'put',
    data
  })
}

export function deleteWorkflowExecution(ids) {
  return request({
    url: `/workflow/execution/${ids}`,
    method: 'delete'
  })
}