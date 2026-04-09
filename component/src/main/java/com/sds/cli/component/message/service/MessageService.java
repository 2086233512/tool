package com.sds.cli.component.message.service;

import com.baomidou.mybatisplus.extension.service.IService;
import com.sds.cli.component.message.entity.Message;

import java.util.List;

public interface MessageService extends IService<Message> {

    List<Message> getUnreadMessages(Long userId);


    List<Message> getAllMessages(Long userId);


    /**
     * 标记消息为已读
     *
     * @param messageId 消息ID
     */
    void markAsRead(Long messageId);


    /**
     * 标记所有消息为已读
     *
     * @param userId 用户ID
     */
    void markAllAsRead(Long userId);
}
