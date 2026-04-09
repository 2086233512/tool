package com.sds.cli.workflow.service;

import com.baomidou.mybatisplus.extension.service.IService;
import com.sds.cli.workflow.domain.Workflow;

import java.util.List;

/**
 * 工作流Service接口
 * 
 * @author wyt
 */
public interface IWorkflowService extends IService<Workflow>
{
    /**
     * 查询工作流
     * 
     * @param id 工作流主键
     * @return 工作流
     */
    public Workflow selectWorkflowById(Long id);

    /**
     * 查询工作流列表
     * 
     * @param workflow 工作流
     * @return 工作流集合
     */
    public List<Workflow> selectWorkflowList(Workflow workflow);

    /**
     * 新增工作流
     * 
     * @param workflow 工作流
     * @return 结果
     */
    public int insertWorkflow(Workflow workflow);

    /**
     * 修改工作流
     * 
     * @param workflow 工作流
     * @return 结果
     */
    public int updateWorkflow(Workflow workflow);

    /**
     * 批量删除工作流
     * 
     * @param ids 需要删除的工作流主键
     * @return 结果
     */
    public int deleteWorkflowByIds(Long[] ids);

    /**
     * 删除工作流信息
     * 
     * @param id 工作流主键
     * @return 结果
     */
    public int deleteWorkflowById(Long id);
}
