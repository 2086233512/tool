package com.sds.cli.workflow.service;

import com.baomidou.mybatisplus.extension.service.IService;
import com.sds.cli.workflow.domain.WorkflowNode;

import java.util.List;

/**
 * 工作流节点Service接口
 * 
 * @author wyt
 */
public interface IWorkflowNodeService extends IService<WorkflowNode>
{
    /**
     * 查询工作流节点
     * 
     * @param id 工作流节点主键
     * @return 工作流节点
     */
    public WorkflowNode selectWorkflowNodeById(Long id);

    /**
     * 查询工作流节点列表
     * 
     * @param workflowNode 工作流节点
     * @return 工作流节点集合
     */
    public List<WorkflowNode> selectWorkflowNodeList(WorkflowNode workflowNode);

    /**
     * 新增工作流节点
     * 
     * @param workflowNode 工作流节点
     * @return 结果
     */
    public int insertWorkflowNode(WorkflowNode workflowNode);

    /**
     * 修改工作流节点
     * 
     * @param workflowNode 工作流节点
     * @return 结果
     */
    public int updateWorkflowNode(WorkflowNode workflowNode);

    /**
     * 批量删除工作流节点
     * 
     * @param ids 需要删除的工作流节点主键
     * @return 结果
     */
    public int deleteWorkflowNodeByIds(Long[] ids);

    /**
     * 删除工作流节点信息
     * 
     * @param id 工作流节点主键
     * @return 结果
     */
    public int deleteWorkflowNodeById(Long id);
}
