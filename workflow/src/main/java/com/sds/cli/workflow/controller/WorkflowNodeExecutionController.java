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
import com.sds.cli.workflow.domain.WorkflowNodeExecution;
import com.sds.cli.workflow.service.IWorkflowNodeExecutionService;

/**
 * 节点执行记录Controller
 * 
 * @author wyt
 */
@RestController
@RequestMapping("/workflow/nodeExecution")
public class WorkflowNodeExecutionController extends BaseController
{
    @Autowired
    private IWorkflowNodeExecutionService workflowNodeExecutionService;

    /**
     * 查询节点执行记录列表
     */
    @PreAuthorize("@ss.hasPermi('workflow:nodeExecution:list')")
    @GetMapping("/list")
    public TableDataInfo list(WorkflowNodeExecution workflowNodeExecution)
    {
        startPage();
        List<WorkflowNodeExecution> list = workflowNodeExecutionService.selectWorkflowNodeExecutionList(workflowNodeExecution);
        return getDataTable(list);
    }

    /**
     * 导出节点执行记录列表
     */
    @PreAuthorize("@ss.hasPermi('workflow:nodeExecution:export')")
    @Log(title = "节点执行记录", businessType = BusinessType.EXPORT)
    @PostMapping("/export")
    public void export(HttpServletResponse response, WorkflowNodeExecution workflowNodeExecution)
    {
        List<WorkflowNodeExecution> list = workflowNodeExecutionService.selectWorkflowNodeExecutionList(workflowNodeExecution);
        ExcelUtil<WorkflowNodeExecution> util = new ExcelUtil<WorkflowNodeExecution>(WorkflowNodeExecution.class);
        util.exportExcel(response, list, "节点执行记录数据");
    }

    /**
     * 获取节点执行记录详细信息
     */
    @PreAuthorize("@ss.hasPermi('workflow:nodeExecution:query')")
    @GetMapping(value = "/{nodeExecutionId}")
    public AjaxResult getInfo(@PathVariable Long nodeExecutionId)
    {
        return success(workflowNodeExecutionService.selectWorkflowNodeExecutionByNodeExecutionId(nodeExecutionId));
    }

    /**
     * 新增节点执行记录
     */
    @PreAuthorize("@ss.hasPermi('workflow:nodeExecution:add')")
    @Log(title = "节点执行记录", businessType = BusinessType.INSERT)
    @PostMapping
    public AjaxResult add(@Validated @RequestBody WorkflowNodeExecution workflowNodeExecution)
    {
        return toAjax(workflowNodeExecutionService.insertWorkflowNodeExecution(workflowNodeExecution));
    }

    /**
     * 修改节点执行记录
     */
    @PreAuthorize("@ss.hasPermi('workflow:nodeExecution:edit')")
    @Log(title = "节点执行记录", businessType = BusinessType.UPDATE)
    @PutMapping
    public AjaxResult edit(@Validated @RequestBody WorkflowNodeExecution workflowNodeExecution)
    {
        return toAjax(workflowNodeExecutionService.updateWorkflowNodeExecution(workflowNodeExecution));
    }

    /**
     * 删除节点执行记录
     */
    @PreAuthorize("@ss.hasPermi('workflow:nodeExecution:remove')")
    @Log(title = "节点执行记录", businessType = BusinessType.DELETE)
    @DeleteMapping("/{nodeExecutionIds}")
    public AjaxResult remove(@PathVariable Long[] nodeExecutionIds)
    {
        return toAjax(workflowNodeExecutionService.deleteWorkflowNodeExecutionByNodeExecutionIds(nodeExecutionIds));
    }
}
