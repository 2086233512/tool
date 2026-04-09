package com.sds.cli.workflow.domain;

import java.util.Date;
import com.fasterxml.jackson.annotation.JsonFormat;
import com.sds.cli.common.annotation.Excel;
import com.sds.cli.common.core.domain.BaseEntity;

/**
 * 节点模板对象 wf_node_template
 * 
 * @author wyt
 */
public class WorkflowNodeTemplate extends BaseEntity
{
    private static final long serialVersionUID = 1L;

    /** 模板ID */
    private Long templateId;

    /** 模板名称 */
    @Excel(name = "模板名称")
    private String templateName;

    /** 节点类型 */
    @Excel(name = "节点类型")
    private String nodeType;

    /** 分类 */
    @Excel(name = "分类")
    private String category;

    /** 描述 */
    @Excel(name = "描述")
    private String description;

    /** 参数配置 */
    @Excel(name = "参数配置")
    private String paramsConfig;

    /** 图标 */
    @Excel(name = "图标")
    private String icon;

    /** 状态：1-启用 0-禁用 */
    @Excel(name = "状态")
    private Integer status;

    public void setTemplateId(Long templateId) 
    {
        this.templateId = templateId;
    }

    public Long getTemplateId() 
    {
        return templateId;
    }

    public void setTemplateName(String templateName) 
    {
        this.templateName = templateName;
    }

    public String getTemplateName() 
    {
        return templateName;
    }

    public void setNodeType(String nodeType) 
    {
        this.nodeType = nodeType;
    }

    public String getNodeType() 
    {
        return nodeType;
    }

    public void setCategory(String category) 
    {
        this.category = category;
    }

    public String getCategory() 
    {
        return category;
    }

    public void setDescription(String description) 
    {
        this.description = description;
    }

    public String getDescription() 
    {
        return description;
    }

    public void setParamsConfig(String paramsConfig) 
    {
        this.paramsConfig = paramsConfig;
    }

    public String getParamsConfig() 
    {
        return paramsConfig;
    }

    public void setIcon(String icon) 
    {
        this.icon = icon;
    }

    public String getIcon() 
    {
        return icon;
    }

    public void setStatus(Integer status) 
    {
        this.status = status;
    }

    public Integer getStatus() 
    {
        return status;
    }
}
