package com.sds.cli.component.message.entity;

import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableField;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;
import com.baomidou.mybatisplus.extension.handlers.JacksonTypeHandler;
import com.fasterxml.jackson.annotation.JsonFormat;

import com.sds.cli.common.core.domain.BaseEntity;
import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;
import lombok.EqualsAndHashCode;

import java.util.Date;
import java.util.Map;

/**
 * 系统消息主表（内容唯一存储）(SysMessage)实体类
 *
 * @author gyw
 * @since 2026-01-30 16:07:59
 */
@Data
@EqualsAndHashCode(callSuper = true)
@TableName("sys_message")
@Schema(description = "系统消息主表（内容唯一存储）")
public class SysMessage extends BaseEntity {

    /**
     * 主键ID
     */
    @TableId(type = IdType.AUTO)
    @Schema(description = "主键ID")
    private Long id;
    /**
     * 业务唯一ID（UUID，用于外部引用/分布式）
     */
    @Schema(description = "业务唯一ID（UUID，用于外部引用/分布式）")
    private String bizMessageId;
    /**
     * 消息标题
     */
    @Schema(description = "消息标题")
    private String title;
    /**
     * 消息内容
     */
    @Schema(description = "消息内容")
    private String content;
    /**
     * 类型：TASK,ALERT,NOTICE,SYSTEM
     */
    @Schema(description = "类型：TASK,ALERT,NOTICE,SYSTEM")
    private String type;
    /**
     * 发送人ID（系统消息为NULL）
     */
    @Schema(description = "发送人ID（系统消息为NULL）")
    private Long senderId;
    /**
     * 业务扩展数据：{"task_id":123, "jump_url":"/task/123"}
     */
    @TableField(value = "biz_data", typeHandler = JacksonTypeHandler.class)
    @Schema(description = "业务扩展数据：{\"task_id\":123, \"jump_url\":\"/task/123\"}")
    private Map<String, Object> bizData;
    /**
     * 发送范围：SINGLE-单人, GROUP-指定组, ALL-全站
     */
    @Schema(description = "发送范围：SINGLE-单人, GROUP-指定组, ALL-全站")
    private String sendScope;
    /**
     * 消息发送时间
     */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss")
    @Schema(description = "消息发送时间")
    private Date sendTime;
    /**
     * 消息过期时间（自动归档）
     */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss")
    @Schema(description = "消息过期时间（自动归档）")
    private Date expireTime;
    /**
     * 删除标志（0代表存在 2代表删除）
     */
    @Schema(description = "删除标志（0代表存在 2代表删除）")
    private String delFlag;
}
