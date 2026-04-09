package com.sds.cli.workflow.domain;

import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;
import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;
import lombok.EqualsAndHashCode;
import com.sds.cli.common.annotation.Excel;
import com.sds.cli.common.annotation.Excel.ColumnType;
import com.sds.cli.common.core.domain.BaseEntity;

/**
 * 工作流表 wyt_workflow
 * 
 * @author wyt
 */
@Data
@EqualsAndHashCode(callSuper = true)
@TableName("wyt_workflow")
@Schema(description = "工作流表")
public class Workflow extends BaseEntity
{
    private static final long serialVersionUID = 1L;

    /** 工作流ID */
    @TableId(type = IdType.AUTO)
    @Excel(name = "工作流ID", cellType = ColumnType.NUMERIC)
    @Schema(description = "工作流ID")
    private Long workflowId;

    /** 工作流名称 */
    @Excel(name = "工作流名称")
    @Schema(description = "工作流名称")
    private String workflowName;

    /** 工作流描述 */
    @Excel(name = "工作流描述")
    @Schema(description = "工作流描述")
    private String description;

    /** 节点配置（JSON格式） */
    @Excel(name = "节点配置")
    @Schema(description = "节点配置（JSON格式）")
    private String nodes;

    /** 连接关系（JSON格式） */
    @Excel(name = "连接关系")
    @Schema(description = "连接关系（JSON格式）")
    private String connections;

    /** 状态（0正常 1停用） */
    @Excel(name = "状态", readConverterExp = "0=正常,1=停用")
    @Schema(description = "状态（0正常 1停用）")
    private String status;
}
