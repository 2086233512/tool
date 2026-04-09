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
 * 工作流节点表 wyt_workflow_node
 * 
 * @author wyt
 */
@Data
@EqualsAndHashCode(callSuper = true)
@TableName("wyt_workflow_node")
@Schema(description = "工作流节点表")
public class WorkflowNode extends BaseEntity
{
    private static final long serialVersionUID = 1L;

    /** 节点ID */
    @TableId(type = IdType.AUTO)
    @Excel(name = "节点ID", cellType = ColumnType.NUMERIC)
    @Schema(description = "节点ID")
    private Long nodeId;

    /** 节点类型 */
    @Excel(name = "节点类型")
    @Schema(description = "节点类型")
    private String nodeType;

    /** 节点名称 */
    @Excel(name = "节点名称")
    @Schema(description = "节点名称")
    private String nodeName;

    /** 节点类别 */
    @Excel(name = "节点类别")
    @Schema(description = "节点类别")
    private String category;

    /** 节点描述 */
    @Excel(name = "节点描述")
    @Schema(description = "节点描述")
    private String description;

    /** 参数定义（JSON格式） */
    @Excel(name = "参数定义")
    @Schema(description = "参数定义（JSON格式）")
    private String parameters;

    /** Python脚本路径 */
    @Excel(name = "Python脚本路径")
    @Schema(description = "Python脚本路径")
    private String pythonPath;

    /** 状态（0正常 1停用） */
    @Excel(name = "状态", readConverterExp = "0=正常,1=停用")
    @Schema(description = "状态（0正常 1停用）")
    private String status;
}
