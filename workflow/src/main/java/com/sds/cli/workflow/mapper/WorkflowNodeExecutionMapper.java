package com.sds.cli.workflow.mapper;

import java.util.List;
import com.sds.cli.workflow.domain.WorkflowNodeExecution;
import com.baomidou.mybatisplus.core.mapper.BaseMapper;

/**
 * 节点执行记录Mapper接口
 * 
 * @author wyt
 */
public interface WorkflowNodeExecutionMapper extends BaseMapper<WorkflowNodeExecution>
{
    /**
     * 查询节点执行记录
     * 
     * @param nodeExecutionId 节点执行记录主键
     * @return 节点执行记录
     */
    public WorkflowNodeExecution selectWorkflowNodeExecutionByNodeExecutionId(Long nodeExecutionId);

    /**
     * 查询节点执行记录列表
     * 
     * @param workflowNodeExecution 节点执行记录
     * @return 节点执行记录集合
     */
    public List<WorkflowNodeExecution> selectWorkflowNodeExecutionList(WorkflowNodeExecution workflowNodeExecution);

    /**
     * 新增节点执行记录
     * 
     * @param workflowNodeExecution 节点执行记录
     * @return 结果
     */
    public int insertWorkflowNodeExecution(WorkflowNodeExecution workflowNodeExecution);

    /**
     * 修改节点执行记录
     * 
     * @param workflowNodeExecution 节点执行记录
     * @return 结果
     */
    public int updateWorkflowNodeExecution(WorkflowNodeExecution workflowNodeExecution);

    /**
     * 删除节点执行记录
     * 
     * @param nodeExecutionId 节点执行记录主键
     * @return 结果
     */
    public int deleteWorkflowNodeExecutionByNodeExecutionId(Long nodeExecutionId);

    /**
     * 批量删除节点执行记录
     * 
     * @param nodeExecutionIds 需要删除的数据主键集合
     * @return 结果
     */
    public int deleteWorkflowNodeExecutionByNodeExecutionIds(Long[] nodeExecutionIds);
}
