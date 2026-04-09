package com.sds.cli.workflow.service;

import com.baomidou.mybatisplus.extension.service.IService;
import com.sds.cli.workflow.domain.WorkflowExecution;

import java.util.List;

/**
 * 工作流执行记录Service接口
 * 
 * @author wyt
 */
public interface IWorkflowExecutionService extends IService<WorkflowExecution>
{
    /**
     * 查询工作流执行记录
     * 
     * @param executionId 工作流执行记录主键
     * @return 工作流执行记录
     */
    public WorkflowExecution selectWorkflowExecutionByExecutionId(Long executionId);

    /**
     * 查询工作流执行记录列表
     * 
     * @param workflowExecution 工作流执行记录
     * @return 工作流执行记录集合
     */
    public List<WorkflowExecution> selectWorkflowExecutionList(WorkflowExecution workflowExecution);

    /**
     * 新增工作流执行记录
     * 
     * @param workflowExecution 工作流执行记录
     * @return 结果
     */
    public int insertWorkflowExecution(WorkflowExecution workflowExecution);

    /**
     * 修改工作流执行记录
     * 
     * @param workflowExecution 工作流执行记录
     * @return 结果
     */
    public int updateWorkflowExecution(WorkflowExecution workflowExecution);

    /**
     * 批量删除工作流执行记录
     * 
     * @param executionIds 需要删除的工作流执行记录主键
     * @return 结果
     */
    public int deleteWorkflowExecutionByIds(Long[] executionIds);

    /**
     * 删除工作流执行记录信息
     * 
     * @param executionId 工作流执行记录主键
     * @return 结果
     */
    public int deleteWorkflowExecutionById(Long executionId);
}
