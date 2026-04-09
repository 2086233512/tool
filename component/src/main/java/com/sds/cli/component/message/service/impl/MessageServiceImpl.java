package com.sds.cli.component.message.service.impl;

import com.baomidou.mybatisplus.core.conditions.update.UpdateWrapper;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.sds.cli.component.message.entity.Message;
import com.sds.cli.component.message.mapper.MessageMapper;
import com.sds.cli.component.message.service.MessageService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class MessageServiceImpl extends ServiceImpl<MessageMapper, Message> implements MessageService {

    @Autowired
    private MessageMapper messageMapper;

    @Override
    public List<Message> getUnreadMessages(Long userId) {
        return messageMapper.selectUnreadByReceiverId(userId);
    }

    @Override
    public List<Message> getAllMessages(Long userId) {
        return messageMapper.selectAllByReceiverId(userId);
    }

    @Override
    public void markAsRead(Long messageId) {
        Message message = new Message();
        message.setId(messageId);
        message.setStatus("READ");
        messageMapper.updateById(message);
    }

    @Override
    public void markAllAsRead(Long userId) {
        messageMapper.update(null,
                new UpdateWrapper<Message>()
                        .eq("receiver_id", userId)
                        .eq("status", "UNREAD")
                        .set("status", "READ"));
    }
}
