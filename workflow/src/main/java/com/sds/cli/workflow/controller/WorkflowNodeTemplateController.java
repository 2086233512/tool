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
import com.sds.cli.workflow.domain.WorkflowNodeTemplate;
import com.sds.cli.workflow.service.IWorkflowNodeTemplateService;

/**
 * 节点模板Controller
 * 
 * @author wyt
 */
@RestController
@RequestMapping("/workflow/nodeTemplate")
public class WorkflowNodeTemplateController extends BaseController
{
    @Autowired
    private IWorkflowNodeTemplateService workflowNodeTemplateService;

    /**
     * 查询节点模板列表
     */
    @PreAuthorize("@ss.hasPermi('workflow:nodeTemplate:list')")
    @GetMapping("/list")
    public TableDataInfo list(WorkflowNodeTemplate workflowNodeTemplate)
    {
        startPage();
        List<WorkflowNodeTemplate> list = workflowNodeTemplateService.selectWorkflowNodeTemplateList(workflowNodeTemplate);
        return getDataTable(list);
    }

    /**
     * 获取所有节点模板（不分页，用于节点库）
     */
    @GetMapping("/all")
    public AjaxResult getAll()
    {
        WorkflowNodeTemplate query = new WorkflowNodeTemplate();
        query.setStatus(1);
        List<WorkflowNodeTemplate> list = workflowNodeTemplateService.selectWorkflowNodeTemplateList(query);
        return success(list);
    }

    /**
     * 导出节点模板列表
     */
    @PreAuthorize("@ss.hasPermi('workflow:nodeTemplate:export')")
    @Log(title = "节点模板", businessType = BusinessType.EXPORT)
    @PostMapping("/export")
    public void export(HttpServletResponse response, WorkflowNodeTemplate workflowNodeTemplate)
    {
        List<WorkflowNodeTemplate> list = workflowNodeTemplateService.selectWorkflowNodeTemplateList(workflowNodeTemplate);
        ExcelUtil<WorkflowNodeTemplate> util = new ExcelUtil<WorkflowNodeTemplate>(WorkflowNodeTemplate.class);
        util.exportExcel(response, list, "节点模板数据");
    }

    /**
     * 获取节点模板详细信息
     */
    @PreAuthorize("@ss.hasPermi('workflow:nodeTemplate:query')")
    @GetMapping(value = "/{templateId}")
    public AjaxResult getInfo(@PathVariable Long templateId)
    {
        return success(workflowNodeTemplateService.selectWorkflowNodeTemplateByTemplateId(templateId));
    }

    /**
     * 新增节点模板
     */
    @PreAuthorize("@ss.hasPermi('workflow:nodeTemplate:add')")
    @Log(title = "节点模板", businessType = BusinessType.INSERT)
    @PostMapping
    public AjaxResult add(@Validated @RequestBody WorkflowNodeTemplate workflowNodeTemplate)
    {
        return toAjax(workflowNodeTemplateService.insertWorkflowNodeTemplate(workflowNodeTemplate));
    }

    /**
     * 修改节点模板
     */
    @PreAuthorize("@ss.hasPermi('workflow:nodeTemplate:edit')")
    @Log(title = "节点模板", businessType = BusinessType.UPDATE)
    @PutMapping
    public AjaxResult edit(@Validated @RequestBody WorkflowNodeTemplate workflowNodeTemplate)
    {
        return toAjax(workflowNodeTemplateService.updateWorkflowNodeTemplate(workflowNodeTemplate));
    }

    /**
     * 删除节点模板
     */
    @PreAuthorize("@ss.hasPermi('workflow:nodeTemplate:remove')")
    @Log(title = "节点模板", businessType = BusinessType.DELETE)
    @DeleteMapping("/{templateIds}")
    public AjaxResult remove(@PathVariable Long[] templateIds)
    {
        return toAjax(workflowNodeTemplateService.deleteWorkflowNodeTemplateByTemplateIds(templateIds));
    }
}
