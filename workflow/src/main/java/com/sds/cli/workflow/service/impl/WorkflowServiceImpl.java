package com.sds.cli.workflow.service.impl;

import java.util.List;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.baomidou.mybatisplus.core.toolkit.Wrappers;
import com.sds.cli.common.utils.StringUtils;
import com.sds.cli.workflow.domain.Workflow;
import com.sds.cli.workflow.mapper.WorkflowMapper;
import com.sds.cli.workflow.service.IWorkflowService;

/**
 * 工作流Service业务层处理
 * 
 * @author wyt
 */
@Service
public class WorkflowServiceImpl extends ServiceImpl<WorkflowMapper, Workflow> implements IWorkflowService
{
    @Autowired
    private WorkflowMapper workflowMapper;

    /**
     * 查询工作流
     * 
     * @param id 工作流主键
     * @return 工作流
     */
    @Override
    public Workflow selectWorkflowById(Long id)
    {
        return workflowMapper.selectById(id);
    }

    /**
     * 查询工作流列表
     * 
     * @param workflow 工作流
     * @return 工作流
     */
    @Override
    public List<Workflow> selectWorkflowList(Workflow workflow)
    {
        LambdaQueryWrapper<Workflow> wrapper = Wrappers.lambdaQuery();
        if (StringUtils.isNotEmpty(workflow.getWorkflowName()))
        {
            wrapper.like(Workflow::getWorkflowName, workflow.getWorkflowName());
        }
        if (StringUtils.isNotNull(workflow.getStatus()))
        {
            wrapper.eq(Workflow::getStatus, workflow.getStatus());
        }
        return workflowMapper.selectList(wrapper);
    }

    /**
     * 新增工作流
     * 
     * @param workflow 工作流
     * @return 结果
     */
    @Override
    public int insertWorkflow(Workflow workflow)
    {
        return workflowMapper.insert(workflow);
    }

    /**
     * 修改工作流
     * 
     * @param workflow 工作流
     * @return 结果
     */
    @Override
    public int updateWorkflow(Workflow workflow)
    {
        return workflowMapper.updateById(workflow);
    }

    /**
     * 批量删除工作流
     * 
     * @param ids 需要删除的工作流主键
     * @return 结果
     */
    @Override
    public int deleteWorkflowByIds(Long[] ids)
    {
        return workflowMapper.deleteBatchIds(java.util.Arrays.asList(ids));
    }

    /**
     * 删除工作流信息
     * 
     * @param id 工作流主键
     * @return 结果
     */
    @Override
    public int deleteWorkflowById(Long id)
    {
        return workflowMapper.deleteById(id);
    }
}
