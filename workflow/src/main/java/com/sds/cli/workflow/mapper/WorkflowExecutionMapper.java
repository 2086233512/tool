package com.sds.cli.workflow.mapper;

import java.util.List;
import com.sds.cli.workflow.domain.WorkflowExecution;
import com.baomidou.mybatisplus.core.mapper.BaseMapper;

/**
 * 工作流执行记录Mapper接口
 * 
 * @author wyt
 */
public interface WorkflowExecutionMapper extends BaseMapper<WorkflowExecution>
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
     * 删除工作流执行记录
     * 
     * @param executionId 工作流执行记录主键
     * @return 结果
     */
    public int deleteWorkflowExecutionByExecutionId(Long executionId);

    /**
     * 批量删除工作流执行记录
     * 
     * @param executionIds 需要删除的数据主键集合
     * @return 结果
     */
    public int deleteWorkflowExecutionByExecutionIds(Long[] executionIds);
}
