package com.sds.cli.workflow.controller;

import java.util.List;
import jakarta.servlet.http.HttpServletResponse;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.validation.annotation.Validated;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import com.sds.cli.common.annotation.Log;
import com.sds.cli.common.core.controller.BaseController;
import com.sds.cli.common.core.domain.AjaxResult;
import com.sds.cli.common.core.page.TableDataInfo;
import com.sds.cli.common.enums.BusinessType;
import com.sds.cli.common.utils.poi.ExcelUtil;
import com.sds.cli.workflow.domain.WorkflowExecution;
import com.sds.cli.workflow.service.IWorkflowExecutionService;

/**
 * 工作流执行记录Controller
 * 
 * @author wyt
 */
@RestController
@RequestMapping("/workflow/execution")
public class WorkflowExecutionController extends BaseController
{
    @Autowired
    private IWorkflowExecutionService workflowExecutionService;

    /**
     * 查询工作流执行记录列表
     */
    @PreAuthorize("@ss.hasPermi('workflow:execution:list')")
    @GetMapping("/list")
    public TableDataInfo list(WorkflowExecution workflowExecution)
    {
        startPage();
        List<WorkflowExecution> list = workflowExecutionService.selectWorkflowExecutionList(workflowExecution);
        return getDataTable(list);
    }

    /**
     * 导出工作流执行记录列表
     */
    @PreAuthorize("@ss.hasPermi('workflow:execution:export')")
    @Log(title = "工作流执行记录", businessType = BusinessType.EXPORT)
    @PostMapping("/export")
    public void export(HttpServletResponse response, WorkflowExecution workflowExecution)
    {
        List<WorkflowExecution> list = workflowExecutionService.selectWorkflowExecutionList(workflowExecution);
        ExcelUtil<WorkflowExecution> util = new ExcelUtil<WorkflowExecution>(WorkflowExecution.class);
        util.exportExcel(response, list, "工作流执行记录数据");
    }

    /**
     * 获取工作流执行记录详细信息
     */
    @PreAuthorize("@ss.hasPermi('workflow:execution:query')")
    @GetMapping(value = "/{executionId}")
    public AjaxResult getInfo(@PathVariable Long executionId)
    {
        return success(workflowExecutionService.selectWorkflowExecutionByExecutionId(executionId));
    }

    /**
     * 新增工作流执行记录
     */
    @PreAuthorize("@ss.hasPermi('workflow:execution:add')")
    @Log(title = "工作流执行记录", businessType = BusinessType.INSERT)
    @PostMapping
    public AjaxResult add(@Validated @RequestBody WorkflowExecution workflowExecution)
    {
        return toAjax(workflowExecutionService.insertWorkflowExecution(workflowExecution));
    }

    /**
     * 修改工作流执行记录
     */
    @PreAuthorize("@ss.hasPermi('workflow:execution:edit')")
    @Log(title = "工作流执行记录", businessType = BusinessType.UPDATE)
    @PutMapping
    public AjaxResult edit(@Validated @RequestBody WorkflowExecution workflowExecution)
    {
        return toAjax(workflowExecutionService.updateWorkflowExecution(workflowExecution));
    }

    /**
     * 删除工作流执行记录
     */
    @PreAuthorize("@ss.hasPermi('workflow:execution:remove')")
    @Log(title = "工作流执行记录", businessType = BusinessType.DELETE)
    @DeleteMapping("/{executionIds}")
    public AjaxResult remove(@PathVariable Long[] executionIds)
    {
        return toAjax(workflowExecutionService.deleteWorkflowExecutionByIds(executionIds));
    }
}
