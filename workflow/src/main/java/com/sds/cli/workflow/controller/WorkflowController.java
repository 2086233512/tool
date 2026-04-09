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
import com.sds.cli.workflow.domain.Workflow;
import com.sds.cli.workflow.service.IWorkflowService;
import com.sds.cli.workflow.utils.PythonExecutor;
import com.sds.cli.common.utils.StringUtils;
import com.alibaba.fastjson2.JSONArray;
import com.alibaba.fastjson2.JSONObject;
import java.util.Map;
import java.util.HashMap;
import java.util.List;
import java.util.ArrayList;

/**
 * 工作流Controller
 * 
 * @author wyt
 */
@RestController
@RequestMapping("/workflow/workflow")
public class WorkflowController extends BaseController
{
    @Autowired
    private IWorkflowService workflowService;

    /**
     * 查询工作流列表
     */
    @PreAuthorize("@ss.hasPermi('workflow:workflow:list')")
    @GetMapping("/list")
    public TableDataInfo list(Workflow workflow)
    {
        startPage();
        List<Workflow> list = workflowService.selectWorkflowList(workflow);
        return getDataTable(list);
    }

    /**
     * 导出工作流列表
     */
    @PreAuthorize("@ss.hasPermi('workflow:workflow:export')")
    @Log(title = "工作流", businessType = BusinessType.EXPORT)
    @PostMapping("/export")
    public void export(HttpServletResponse response, Workflow workflow)
    {
        List<Workflow> list = workflowService.selectWorkflowList(workflow);
        ExcelUtil<Workflow> util = new ExcelUtil<Workflow>(Workflow.class);
        util.exportExcel(response, list, "工作流数据");
    }

    /**
     * 获取工作流详细信息
     */
    @PreAuthorize("@ss.hasPermi('workflow:workflow:query')")
    @GetMapping(value = "/{id}")
    public AjaxResult getInfo(@PathVariable Long id)
    {
        return success(workflowService.selectWorkflowById(id));
    }

    /**
     * 新增工作流
     */
    @PreAuthorize("@ss.hasPermi('workflow:workflow:add')")
    @Log(title = "工作流", businessType = BusinessType.INSERT)
    @PostMapping
    public AjaxResult add(@Validated @RequestBody Workflow workflow)
    {
        int rows = workflowService.insertWorkflow(workflow);
        if (rows > 0)
        {
            return success(workflow);
        }
        return error("新增工作流失败");
    }

    /**
     * 修改工作流
     */
    @PreAuthorize("@ss.hasPermi('workflow:workflow:edit')")
    @Log(title = "工作流", businessType = BusinessType.UPDATE)
    @PutMapping
    public AjaxResult edit(@Validated @RequestBody Workflow workflow)
    {
        return toAjax(workflowService.updateWorkflow(workflow));
    }

    /**
     * 删除工作流
     */
    @PreAuthorize("@ss.hasPermi('workflow:workflow:remove')")
    @Log(title = "工作流", businessType = BusinessType.DELETE)
    @DeleteMapping("/{ids}")
    public AjaxResult remove(@PathVariable Long[] ids)
    {
        return toAjax(workflowService.deleteWorkflowByIds(ids));
    }

    /**
     * 执行工作流
     */
    @PreAuthorize("@ss.hasPermi('workflow:workflow:execute')")
    @Log(title = "执行工作流", businessType = BusinessType.OTHER)
    @PostMapping("/execute/{id}")
    public AjaxResult execute(@PathVariable Long id)
    {
        try
        {
            System.out.println("========== 开始执行工作流, ID: " + id + " ==========");
            
            // 获取工作流信息
            Workflow workflow = workflowService.selectWorkflowById(id);
            if (workflow == null)
            {
                System.out.println("错误: 工作流不存在");
                return error("工作流不存在");
            }
            
            System.out.println("工作流名称: " + workflow.getWorkflowName());
            System.out.println("节点配置: " + workflow.getNodes());
            
            // 执行工作流
            Map<String, Object> result = executeWorkflow(workflow);
            
            System.out.println("========== 工作流执行成功 ==========");
            return success(result);
        }
        catch (Exception e)
        {
            System.out.println("========== 工作流执行异常 ==========");
            e.printStackTrace();
            return error("工作流执行失败: " + e.getMessage());
        }
    }
    
    /**
     * 执行工作流逻辑
     */
    private Map<String, Object> executeWorkflow(Workflow workflow) throws Exception
    {
        Map<String, Object> result = new HashMap<>();
        List<Map<String, Object>> nodeResults = new ArrayList<>();
        
        // 解析节点配置
        String nodesJson = workflow.getNodes();
        if (StringUtils.isEmpty(nodesJson))
        {
            throw new Exception("工作流节点配置为空");
        }
        
        JSONArray nodes = JSONArray.parseArray(nodesJson);
        
        // 执行每个节点
        for (int i = 0; i < nodes.size(); i++)
        {
            JSONObject node = nodes.getJSONObject(i);
            Map<String, Object> nodeResult = executeNode(node);
            nodeResults.add(nodeResult);
        }
        
        result.put("workflowId", workflow.getWorkflowId());
        result.put("workflowName", workflow.getWorkflowName());
        result.put("nodeResults", nodeResults);
        result.put("success", true);
        
        return result;
    }
    
    /**
     * 执行单个节点
     */
    private Map<String, Object> executeNode(JSONObject node) throws Exception
    {
        Map<String, Object> result = new HashMap<>();
        
        String nodeType = node.getString("type");
        String nodeName = node.getString("name");
        
        System.out.println("---------- 执行节点: " + nodeName + " (" + nodeType + ") ----------");
        
        // 节点类型映射：前端类型 -> Python类型
        Map<String, String> nodeTypeMapping = new HashMap<>();
        nodeTypeMapping.put("browser_open", "open_browser");
        nodeTypeMapping.put("browser_search", "navigate_to");
        nodeTypeMapping.put("browser_click", "click_element");
        nodeTypeMapping.put("browser_input", "input_text");
        
        // 转换节点类型
        String pythonNodeType = nodeTypeMapping.getOrDefault(nodeType, nodeType);
        System.out.println("节点类型映射: " + nodeType + " -> " + pythonNodeType);
        
        // 兼容前端的 parameters 字段和后端期望的 data 字段
        JSONObject data = null;
        if (node.containsKey("parameters"))
        {
            data = node.getJSONObject("parameters");
        }
        else if (node.containsKey("data"))
        {
            data = node.getJSONObject("data");
        }
        
        // 清理参数：去除反引号、多余空格等
        if (data != null)
        {
            for (String key : data.keySet())
            {
                Object value = data.get(key);
                if (value instanceof String)
                {
                    String strValue = (String) value;
                    // 去除反引号
                    strValue = strValue.replace("`", "");
                    // 去除首尾空格
                    strValue = strValue.trim();
                    data.put(key, strValue);
                }
            }
        }
        
        System.out.println("节点参数: " + (data != null ? data.toJSONString() : "null"));
        
        result.put("nodeType", nodeType);
        result.put("nodeName", nodeName);
        
        try
        {
            // 构建参数
            Map<String, Object> params = new HashMap<>();
            if (data != null)
            {
                if (data.containsKey("url"))
                {
                    params.put("url", data.getString("url"));
                }
                if (data.containsKey("text"))
                {
                    params.put("text", data.getString("text"));
                }
                if (data.containsKey("query"))
                {
                    params.put("query", data.getString("query"));
                }
                if (data.containsKey("by"))
                {
                    params.put("by", data.getString("by"));
                }
                if (data.containsKey("selector"))
                {
                    params.put("selector", data.getString("selector"));
                }
            }
            
            System.out.println("传递给Python的参数: " + params);
            
            // 执行Python脚本
            String scriptPath = "d:/Demo/GitHub/tool/automation-scripts/nodes/execute_node.py";
            System.out.println("Python脚本路径: " + scriptPath);
            
            // 构建命令，包含节点类型作为参数
            String[] command = {"python", scriptPath, pythonNodeType};
            System.out.println("执行命令: " + String.join(" ", command));
            
            PythonExecutor.PythonExecutionResult execResult = PythonExecutor.executeScript(command, params);
            
            System.out.println("Python执行结果 - 成功: " + execResult.isSuccess());
            System.out.println("Python标准输出: " + execResult.getStdout());
            System.out.println("Python错误输出: " + execResult.getStderr());
            
            result.put("success", execResult.isSuccess());
            result.put("output", execResult.getStdout());
            result.put("error", execResult.getStderr());
            
            if (!execResult.isSuccess())
            {
                result.put("message", execResult.getErrorMessage());
            }
        }
        catch (Exception e)
        {
            result.put("success", false);
            result.put("message", "节点执行失败: " + e.getMessage());
        }
        
        return result;
    }
}
