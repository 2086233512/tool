package com.sds.cli.workflow.mapper;

import com.baomidou.mybatisplus.core.mapper.BaseMapper;
import com.sds.cli.workflow.domain.WorkflowNode;
import org.apache.ibatis.annotations.Mapper;

/**
 * 工作流节点Mapper接口
 * 
 * @author wyt
 */
@Mapper
public interface WorkflowNodeMapper extends BaseMapper<WorkflowNode>
{

}
