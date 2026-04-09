package com.sds.cli.workflow.domain;

import java.util.Date;
import com.fasterxml.jackson.annotation.JsonFormat;
import com.sds.cli.common.annotation.Excel;
import com.sds.cli.common.core.domain.BaseEntity;

/**
 * 工作流执行记录对象 wf_execution
 * 
 * @author wyt
 */
public class WorkflowExecution extends BaseEntity
{
    private static final long serialVersionUID = 1L;

    /** 执行ID */
    private Long executionId;

    /** 工作流ID */
    @Excel(name = "工作流ID")
    private Long workflowId;

    /** 执行名称 */
    @Excel(name = "执行名称")
    private String executionName;

    /** 状态：0-待执行 1-执行中 2-成功 3-失败 4-已取消 */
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

    /** 执行结果JSON */
    @Excel(name = "执行结果JSON")
    private String result;

    /** 执行日志 */
    @Excel(name = "执行日志")
    private String logs;

    /** 错误信息 */
    @Excel(name = "错误信息")
    private String errorMessage;

    public void setExecutionId(Long executionId) 
    {
        this.executionId = executionId;
    }

    public Long getExecutionId() 
    {
        return executionId;
    }

    public void setWorkflowId(Long workflowId) 
    {
        this.workflowId = workflowId;
    }

    public Long getWorkflowId() 
    {
        return workflowId;
    }

    public void setExecutionName(String executionName) 
    {
        this.executionName = executionName;
    }

    public String getExecutionName() 
    {
        return executionName;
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

    public void setResult(String result) 
    {
        this.result = result;
    }

    public String getResult() 
    {
        return result;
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
}
