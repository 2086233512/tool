package com.sds.cli.component.message.entity;

import com.baomidou.mybatisplus.annotation.FieldFill;
import com.baomidou.mybatisplus.annotation.TableField;
import com.baomidou.mybatisplus.annotation.TableName;
import lombok.Data;

import java.util.Date;

@Data
@TableName("sys_message")
public class Message {

    private Long id;

    private String messageId;

    private String title;

    private String content;

    private String type;

    private String data; // JSON 字符串

    private Long senderId;

    private Long receiverId;

    private String status;

    @TableField(fill = FieldFill.DEFAULT)
    private Date createTime;

    @TableField(fill = FieldFill.DEFAULT)
    private Date updateTime;

    private Integer isDeleted;

    // 构造函数
    public Message() {
        this.isDeleted = 0;
    }
}
