package com.sds.cli.workflow.domain;

import java.util.Date;
import com.fasterxml.jackson.annotation.JsonFormat;
import com.sds.cli.common.annotation.Excel;
import com.sds.cli.common.core.domain.BaseEntity;

/**
 * 节点执行记录对象 wf_node_execution
 * 
 * @author wyt
 */
public class WorkflowNodeExecution extends BaseEntity
{
    private static final long serialVersionUID = 1L;

    /** 节点执行ID */
    private Long nodeExecutionId;

    /** 执行ID */
    @Excel(name = "执行ID")
    private Long executionId;

    /** 节点ID */
    @Excel(name = "节点ID")
    private String nodeId;

    /** 节点类型 */
    @Excel(name = "节点类型")
    private String nodeType;

    /** 节点名称 */
    @Excel(name = "节点名称")
    private String nodeName;

    /** 状态：0-待执行 1-执行中 2-成功 3-失败 */
    @Excel(name = "状态")
    private Integer status;

    /** 开始时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss")
    @Excel(name = "开始时间", width = 30, dateFormat = "yyyy-MM-dd HH:mm:ss")
    private Date startTime;

    /** 结束时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss")
    @Excel(name = "结束时间", width = 30, dateFormat = "yyyy-MM-dd HH:mm:ss")
    private Date endTime;

    /** 执行时长(毫秒) */
    @Excel(name = "执行时长(毫秒)")
    private Long duration;

    /** 输入参数 */
    @Excel(name = "输入参数")
    private String inputParams;

    /** 输出数据 */
    @Excel(name = "输出数据")
    private String outputData;

    /** 执行日志 */
    @Excel(name = "执行日志")
    private String logs;

    /** 错误信息 */
    @Excel(name = "错误信息")
    private String errorMessage;

    /** 执行顺序 */
    @Excel(name = "执行顺序")
    private Integer sortOrder;

    public void setNodeExecutionId(Long nodeExecutionId) 
    {
        this.nodeExecutionId = nodeExecutionId;
    }

    public Long getNodeExecutionId() 
    {
        return nodeExecutionId;
    }

    public void setExecutionId(Long executionId) 
    {
        this.executionId = executionId;
    }

    public Long getExecutionId() 
    {
        return executionId;
    }

    public void setNodeId(String nodeId) 
    {
        this.nodeId = nodeId;
    }

    public String getNodeId() 
    {
        return nodeId;
    }

    public void setNodeType(String nodeType) 
    {
        this.nodeType = nodeType;
    }

    public String getNodeType() 
    {
        return nodeType;
    }

    public void setNodeName(String nodeName) 
    {
        this.nodeName = nodeName;
    }

    public String getNodeName() 
    {
        return nodeName;
    }

    public void setStatus(Integer status) 
    {
        this.status = status;
    }

    public Integer getStatus() 
    {
        return status;
    }

    public void setStartTime(Date startTime) 
    {
        this.startTime = startTime;
    }

    public Date getStartTime() 
    {
        return startTime;
    }

    public void setEndTime(Date endTime) 
    {
        this.endTime = endTime;
    }

    public Date getEndTime() 
    {
        return endTime;
    }

    public void setDuration(Long duration) 
    {
        this.duration = duration;
    }

    public Long getDuration() 
    {
        return duration;
    }

    public void setInputParams(String inputParams) 
    {
        this.inputParams = inputParams;
    }

    public String getInputParams() 
    {
        return inputParams;
    }

    public void setOutputData(String outputData) 
    {
        this.outputData = outputData;
    }

    public String getOutputData() 
    {
        return outputData;
    }

    public void setLogs(String logs) 
    {
        this.logs = logs;
    }

    public String getLogs() 
    {
        return logs;
    }

    public void setErrorMessage(String errorMessage) 
    {
        this.errorMessage = errorMessage;
    }

    public String getErrorMessage() 
    {
        return errorMessage;
    }

    public void setSortOrder(Integer sortOrder) 
    {
        this.sortOrder = sortOrder;
    }

    public Integer getSortOrder() 
    {
        return sortOrder;
    }
}
