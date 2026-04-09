package com.sds.cli.workflow.service.impl;

import java.util.List;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.baomidou.mybatisplus.core.toolkit.Wrappers;
import com.sds.cli.common.utils.StringUtils;
import com.sds.cli.workflow.domain.WorkflowNodeTemplate;
import com.sds.cli.workflow.mapper.WorkflowNodeTemplateMapper;
import com.sds.cli.workflow.service.IWorkflowNodeTemplateService;

/**
 * 节点模板Service业务层处理
 * 
 * @author wyt
 */
@Service
public class WorkflowNodeTemplateServiceImpl extends ServiceImpl<WorkflowNodeTemplateMapper, WorkflowNodeTemplate> implements IWorkflowNodeTemplateService
{
    @Autowired
    private WorkflowNodeTemplateMapper workflowNodeTemplateMapper;

    /**
     * 查询节点模板
     * 
     * @param templateId 节点模板主键
     * @return 节点模板
     */
    @Override
    public WorkflowNodeTemplate selectWorkflowNodeTemplateByTemplateId(Long templateId)
    {
        return workflowNodeTemplateMapper.selectById(templateId);
    }

    /**
     * 查询节点模板列表
     * 
     * @param workflowNodeTemplate 节点模板
     * @return 节点模板
     */
    @Override
    public List<WorkflowNodeTemplate> selectWorkflowNodeTemplateList(WorkflowNodeTemplate workflowNodeTemplate)
    {
        LambdaQueryWrapper<WorkflowNodeTemplate> wrapper = Wrappers.lambdaQuery();
        if (StringUtils.isNotEmpty(workflowNodeTemplate.getTemplateName()))
        {
            wrapper.like(WorkflowNodeTemplate::getTemplateName, workflowNodeTemplate.getTemplateName());
        }
        if (StringUtils.isNotEmpty(workflowNodeTemplate.getCategory()))
        {
            wrapper.eq(WorkflowNodeTemplate::getCategory, workflowNodeTemplate.getCategory());
        }
        if (StringUtils.isNotNull(workflowNodeTemplate.getStatus()))
        {
            wrapper.eq(WorkflowNodeTemplate::getStatus, workflowNodeTemplate.getStatus());
        }
        wrapper.orderByAsc(WorkflowNodeTemplate::getCategory)
               .orderByAsc(WorkflowNodeTemplate::getTemplateId);
        return workflowNodeTemplateMapper.selectList(wrapper);
    }

    /**
     * 新增节点模板
     * 
     * @param workflowNodeTemplate 节点模板
     * @return 结果
     */
    @Override
    public int insertWorkflowNodeTemplate(WorkflowNodeTemplate workflowNodeTemplate)
    {
        return workflowNodeTemplateMapper.insert(workflowNodeTemplate);
    }

    /**
     * 修改节点模板
     * 
     * @param workflowNodeTemplate 节点模板
     * @return 结果
     */
    @Override
    public int updateWorkflowNodeTemplate(WorkflowNodeTemplate workflowNodeTemplate)
    {
        return workflowNodeTemplateMapper.updateById(workflowNodeTemplate);
    }

    /**
     * 批量删除节点模板
     * 
     * @param templateIds 需要删除的节点模板主键
     * @return 结果
     */
    @Override
    public int deleteWorkflowNodeTemplateByTemplateIds(Long[] templateIds)
    {
        return workflowNodeTemplateMapper.deleteBatchIds(java.util.Arrays.asList(templateIds));
    }

    /**
     * 删除节点模板信息
     * 
     * @param templateId 节点模板主键
     * @return 结果
     */
    @Override
    public int deleteWorkflowNodeTemplateByTemplateId(Long templateId)
    {
        return workflowNodeTemplateMapper.deleteById(templateId);
    }
}
