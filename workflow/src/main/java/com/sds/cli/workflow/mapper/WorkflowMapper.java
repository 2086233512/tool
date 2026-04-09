package com.sds.cli.workflow.mapper;

import com.baomidou.mybatisplus.core.mapper.BaseMapper;
import com.sds.cli.workflow.domain.Workflow;
import org.apache.ibatis.annotations.Mapper;

/**
 * 工作流Mapper接口
 * 
 * @author wyt
 */
@Mapper
public interface WorkflowMapper extends BaseMapper<Workflow>
{

}
