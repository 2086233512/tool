package com.sds.cli.component.message.entity;

import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;
import com.fasterxml.jackson.annotation.JsonFormat;

import com.sds.cli.common.core.domain.BaseEntity;
import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;
import lombok.EqualsAndHashCode;

import java.util.Date;

/**
 * 消息-用户关联表（独立阅读状态）(SysMessageUser)实体类
 *
 * @author gyw
 * @since 2026-01-30 16:08:38
 */
@Data
@EqualsAndHashCode(callSuper = true)
@TableName("sys_message_user")
@Schema(description = "消息-用户关联表（独立阅读状态）")
public class SysMessageUser extends BaseEntity {


    @TableId(type = IdType.AUTO)
    @Schema(description = "${column.comment}")
    private Long id;
    /**
     * 关联sys_message.id
     */
    @Schema(description = "关联sys_message.id")
    private Long messageId;
    /**
     * 接收用户ID
     */
    @Schema(description = "接收用户ID")
    private Long userId;
    /**
     * 0-未读,1-已读
     */
    @Schema(description = "0-未读,1-已读")
    private Integer isRead;
    /**
     * 阅读时间
     */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss")
    @Schema(description = "阅读时间")
    private Date readTime;
    /**
     * 用户侧逻辑删除（如用户手动删除）
     */
    @Schema(description = "用户侧逻辑删除（如用户手动删除）")
    private Integer isDeleted;
    /**
     * 删除标志（0代表存在 2代表删除）
     */
    @Schema(description = "删除标志（0代表存在 2代表删除）")
    private String delFlag;
}
