package com.sds.cli.workflow.service.impl;

import java.util.List;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.baomidou.mybatisplus.core.toolkit.Wrappers;
import com.sds.cli.common.utils.StringUtils;
import com.sds.cli.workflow.domain.WorkflowNodeExecution;
import com.sds.cli.workflow.mapper.WorkflowNodeExecutionMapper;
import com.sds.cli.workflow.service.IWorkflowNodeExecutionService;

/**
 * 节点执行记录Service业务层处理
 * 
 * @author wyt
 */
@Service
public class WorkflowNodeExecutionServiceImpl extends ServiceImpl<WorkflowNodeExecutionMapper, WorkflowNodeExecution> implements IWorkflowNodeExecutionService
{
    @Autowired
    private WorkflowNodeExecutionMapper workflowNodeExecutionMapper;

    /**
     * 查询节点执行记录
     * 
     * @param nodeExecutionId 节点执行记录主键
     * @return 节点执行记录
     */
    @Override
    public WorkflowNodeExecution selectWorkflowNodeExecutionByNodeExecutionId(Long nodeExecutionId)
    {
        return workflowNodeExecutionMapper.selectById(nodeExecutionId);
    }

    /**
     * 查询节点执行记录列表
     * 
     * @param workflowNodeExecution 节点执行记录
     * @return 节点执行记录
     */
    @Override
    public List<WorkflowNodeExecution> selectWorkflowNodeExecutionList(WorkflowNodeExecution workflowNodeExecution)
    {
        LambdaQueryWrapper<WorkflowNodeExecution> wrapper = Wrappers.lambdaQuery();
        if (StringUtils.isNotNull(workflowNodeExecution.getExecutionId()))
        {
            wrapper.eq(WorkflowNodeExecution::getExecutionId, workflowNodeExecution.getExecutionId());
        }
        if (StringUtils.isNotNull(workflowNodeExecution.getStatus()))
        {
            wrapper.eq(WorkflowNodeExecution::getStatus, workflowNodeExecution.getStatus());
        }
        if (StringUtils.isNotEmpty(workflowNodeExecution.getNodeType()))
        {
            wrapper.eq(WorkflowNodeExecution::getNodeType, workflowNodeExecution.getNodeType());
        }
        wrapper.orderByAsc(WorkflowNodeExecution::getSortOrder);
        return workflowNodeExecutionMapper.selectList(wrapper);
    }

    /**
     * 新增节点执行记录
     * 
     * @param workflowNodeExecution 节点执行记录
     * @return 结果
     */
    @Override
    public int insertWorkflowNodeExecution(WorkflowNodeExecution workflowNodeExecution)
    {
        return workflowNodeExecutionMapper.insert(workflowNodeExecution);
    }

    /**
     * 修改节点执行记录
     * 
     * @param workflowNodeExecution 节点执行记录
     * @return 结果
     */
    @Override
    public int updateWorkflowNodeExecution(WorkflowNodeExecution workflowNodeExecution)
    {
        return workflowNodeExecutionMapper.updateById(workflowNodeExecution);
    }

    /**
     * 批量删除节点执行记录
     * 
     * @param nodeExecutionIds 需要删除的节点执行记录主键
     * @return 结果
     */
    @Override
    public int deleteWorkflowNodeExecutionByNodeExecutionIds(Long[] nodeExecutionIds)
    {
        return workflowNodeExecutionMapper.deleteBatchIds(java.util.Arrays.asList(nodeExecutionIds));
    }

    /**
     * 删除节点执行记录信息
     * 
     * @param nodeExecutionId 节点执行记录主键
     * @return 结果
     */
    @Override
    public int deleteWorkflowNodeExecutionByNodeExecutionId(Long nodeExecutionId)
    {
        return workflowNodeExecutionMapper.deleteById(nodeExecutionId);
    }
}
