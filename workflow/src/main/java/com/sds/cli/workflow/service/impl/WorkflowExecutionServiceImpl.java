package com.sds.cli.workflow.service.impl;

import java.util.List;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.baomidou.mybatisplus.core.toolkit.Wrappers;
import com.sds.cli.common.utils.StringUtils;
import com.sds.cli.workflow.domain.WorkflowExecution;
import com.sds.cli.workflow.mapper.WorkflowExecutionMapper;
import com.sds.cli.workflow.service.IWorkflowExecutionService;

/**
 * 工作流执行记录Service业务层处理
 * 
 * @author wyt
 */
@Service
public class WorkflowExecutionServiceImpl extends ServiceImpl<WorkflowExecutionMapper, WorkflowExecution> implements IWorkflowExecutionService
{
    @Autowired
    private WorkflowExecutionMapper workflowExecutionMapper;

    /**
     * 查询工作流执行记录
     * 
     * @param executionId 工作流执行记录主键
     * @return 工作流执行记录
     */
    @Override
    public WorkflowExecution selectWorkflowExecutionByExecutionId(Long executionId)
    {
        return workflowExecutionMapper.selectById(executionId);
    }

    /**
     * 查询工作流执行记录列表
     * 
     * @param workflowExecution 工作流执行记录
     * @return 工作流执行记录
     */
    @Override
    public List<WorkflowExecution> selectWorkflowExecutionList(WorkflowExecution workflowExecution)
    {
        LambdaQueryWrapper<WorkflowExecution> wrapper = Wrappers.lambdaQuery();
        if (StringUtils.isNotNull(workflowExecution.getWorkflowId()))
        {
            wrapper.eq(WorkflowExecution::getWorkflowId, workflowExecution.getWorkflowId());
        }
        if (StringUtils.isNotNull(workflowExecution.getStatus()))
        {
            wrapper.eq(WorkflowExecution::getStatus, workflowExecution.getStatus());
        }
        if (StringUtils.isNotEmpty(workflowExecution.getExecutionName()))
        {
            wrapper.like(WorkflowExecution::getExecutionName, workflowExecution.getExecutionName());
        }
        wrapper.orderByDesc(WorkflowExecution::getCreateTime);
        return workflowExecutionMapper.selectList(wrapper);
    }

    /**
     * 新增工作流执行记录
     * 
     * @param workflowExecution 工作流执行记录
     * @return 结果
     */
    @Override
    public int insertWorkflowExecution(WorkflowExecution workflowExecution)
    {
        return workflowExecutionMapper.insert(workflowExecution);
    }

    /**
     * 修改工作流执行记录
     * 
     * @param workflowExecution 工作流执行记录
     * @return 结果
     */
    @Override
    public int updateWorkflowExecution(WorkflowExecution workflowExecution)
    {
        return workflowExecutionMapper.updateById(workflowExecution);
    }

    /**
     * 批量删除工作流执行记录
     * 
     * @param executionIds 需要删除的工作流执行记录主键
     * @return 结果
     */
    @Override
    public int deleteWorkflowExecutionByIds(Long[] executionIds)
    {
        return workflowExecutionMapper.deleteBatchIds(java.util.Arrays.asList(executionIds));
    }

    /**
     * 删除工作流执行记录信息
     * 
     * @param executionId 工作流执行记录主键
     * @return 结果
     */
    @Override
    public int deleteWorkflowExecutionById(Long executionId)
    {
        return workflowExecutionMapper.deleteById(executionId);
    }
}
