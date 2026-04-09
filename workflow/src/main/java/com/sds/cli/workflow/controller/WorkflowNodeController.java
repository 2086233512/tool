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
import com.sds.cli.workflow.domain.WorkflowNode;
import com.sds.cli.workflow.service.IWorkflowNodeService;

/**
 * 工作流节点Controller
 * 
 * @author wyt
 */
@RestController
@RequestMapping("/workflow/node")
public class WorkflowNodeController extends BaseController
{
    @Autowired
    private IWorkflowNodeService workflowNodeService;

    /**
     * 查询工作流节点列表
     */
    @PreAuthorize("@ss.hasPermi('workflow:node:list')")
    @GetMapping("/list")
    public TableDataInfo list(WorkflowNode workflowNode)
    {
        startPage();
        List<WorkflowNode> list = workflowNodeService.selectWorkflowNodeList(workflowNode);
        return getDataTable(list);
    }

    /**
     * 导出工作流节点列表
     */
    @PreAuthorize("@ss.hasPermi('workflow:node:export')")
    @Log(title = "工作流节点", businessType = BusinessType.EXPORT)
    @PostMapping("/export")
    public void export(HttpServletResponse response, WorkflowNode workflowNode)
    {
        List<WorkflowNode> list = workflowNodeService.selectWorkflowNodeList(workflowNode);
        ExcelUtil<WorkflowNode> util = new ExcelUtil<WorkflowNode>(WorkflowNode.class);
        util.exportExcel(response, list, "工作流节点数据");
    }

    /**
     * 获取工作流节点详细信息
     */
    @PreAuthorize("@ss.hasPermi('workflow:node:query')")
    @GetMapping(value = "/{id}")
    public AjaxResult getInfo(@PathVariable Long id)
    {
        return success(workflowNodeService.selectWorkflowNodeById(id));
    }

    /**
     * 新增工作流节点
     */
    @PreAuthorize("@ss.hasPermi('workflow:node:add')")
    @Log(title = "工作流节点", businessType = BusinessType.INSERT)
    @PostMapping
    public AjaxResult add(@Validated @RequestBody WorkflowNode workflowNode)
    {
        return toAjax(workflowNodeService.insertWorkflowNode(workflowNode));
    }

    /**
     * 修改工作流节点
     */
    @PreAuthorize("@ss.hasPermi('workflow:node:edit')")
    @Log(title = "工作流节点", businessType = BusinessType.UPDATE)
    @PutMapping
    public AjaxResult edit(@Validated @RequestBody WorkflowNode workflowNode)
    {
        return toAjax(workflowNodeService.updateWorkflowNode(workflowNode));
    }

    /**
     * 删除工作流节点
     */
    @PreAuthorize("@ss.hasPermi('workflow:node:remove')")
    @Log(title = "工作流节点", businessType = BusinessType.DELETE)
    @DeleteMapping("/{ids}")
    public AjaxResult remove(@PathVariable Long[] ids)
    {
        return toAjax(workflowNodeService.deleteWorkflowNodeByIds(ids));
    }
}
