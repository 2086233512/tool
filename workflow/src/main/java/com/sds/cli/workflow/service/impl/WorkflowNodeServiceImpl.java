package com.sds.cli.workflow.service.impl;

import java.util.List;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.baomidou.mybatisplus.core.toolkit.Wrappers;
import com.sds.cli.common.utils.StringUtils;
import com.sds.cli.workflow.domain.WorkflowNode;
import com.sds.cli.workflow.mapper.WorkflowNodeMapper;
import com.sds.cli.workflow.service.IWorkflowNodeService;

/**
 * 工作流节点Service业务层处理
 * 
 * @author wyt
 */
@Service
public class WorkflowNodeServiceImpl extends ServiceImpl<WorkflowNodeMapper, WorkflowNode> implements IWorkflowNodeService
{
    @Autowired
    private WorkflowNodeMapper workflowNodeMapper;

    /**
     * 查询工作流节点
     * 
     * @param id 工作流节点主键
     * @return 工作流节点
     */
    @Override
    public WorkflowNode selectWorkflowNodeById(Long id)
    {
        return workflowNodeMapper.selectById(id);
    }

    /**
     * 查询工作流节点列表
     * 
     * @param workflowNode 工作流节点
     * @return 工作流节点
     */
    @Override
    public List<WorkflowNode> selectWorkflowNodeList(WorkflowNode workflowNode)
    {
        LambdaQueryWrapper<WorkflowNode> wrapper = Wrappers.lambdaQuery();
        if (StringUtils.isNotEmpty(workflowNode.getNodeName()))
        {
            wrapper.like(WorkflowNode::getNodeName, workflowNode.getNodeName());
        }
        if (StringUtils.isNotEmpty(workflowNode.getCategory()))
        {
            wrapper.eq(WorkflowNode::getCategory, workflowNode.getCategory());
        }
        if (StringUtils.isNotNull(workflowNode.getStatus()))
        {
            wrapper.eq(WorkflowNode::getStatus, workflowNode.getStatus());
        }
        return workflowNodeMapper.selectList(wrapper);
    }

    /**
     * 新增工作流节点
     * 
     * @param workflowNode 工作流节点
     * @return 结果
     */
    @Override
    public int insertWorkflowNode(WorkflowNode workflowNode)
    {
        return workflowNodeMapper.insert(workflowNode);
    }

    /**
     * 修改工作流节点
     * 
     * @param workflowNode 工作流节点
     * @return 结果
     */
    @Override
    public int updateWorkflowNode(WorkflowNode workflowNode)
    {
        return workflowNodeMapper.updateById(workflowNode);
    }

    /**
     * 批量删除工作流节点
     * 
     * @param ids 需要删除的工作流节点主键
     * @return 结果
     */
    @Override
    public int deleteWorkflowNodeByIds(Long[] ids)
    {
        return workflowNodeMapper.deleteBatchIds(java.util.Arrays.asList(ids));
    }

    /**
     * 删除工作流节点信息
     * 
     * @param id 工作流节点主键
     * @return 结果
     */
    @Override
    public int deleteWorkflowNodeById(Long id)
    {
        return workflowNodeMapper.deleteById(id);
    }
}
