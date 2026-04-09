package com.sds.cli.workflow.service;

import com.baomidou.mybatisplus.extension.service.IService;
import com.sds.cli.workflow.domain.WorkflowNodeTemplate;

import java.util.List;

/**
 * 节点模板Service接口
 * 
 * @author wyt
 */
public interface IWorkflowNodeTemplateService extends IService<WorkflowNodeTemplate>
{
    /**
     * 查询节点模板
     * 
     * @param templateId 节点模板主键
     * @return 节点模板
     */
    public WorkflowNodeTemplate selectWorkflowNodeTemplateByTemplateId(Long templateId);

    /**
     * 查询节点模板列表
     * 
     * @param workflowNodeTemplate 节点模板
     * @return 节点模板集合
     */
    public List<WorkflowNodeTemplate> selectWorkflowNodeTemplateList(WorkflowNodeTemplate workflowNodeTemplate);

    /**
     * 新增节点模板
     * 
     * @param workflowNodeTemplate 节点模板
     * @return 结果
     */
    public int insertWorkflowNodeTemplate(WorkflowNodeTemplate workflowNodeTemplate);

    /**
     * 修改节点模板
     * 
     * @param workflowNodeTemplate 节点模板
     * @return 结果
     */
    public int updateWorkflowNodeTemplate(WorkflowNodeTemplate workflowNodeTemplate);

    /**
     * 批量删除节点模板
     * 
     * @param templateIds 需要删除的节点模板主键
     * @return 结果
     */
    public int deleteWorkflowNodeTemplateByTemplateIds(Long[] templateIds);

    /**
     * 删除节点模板信息
     * 
     * @param templateId 节点模板主键
     * @return 结果
     */
    public int deleteWorkflowNodeTemplateByTemplateId(Long templateId);
}
