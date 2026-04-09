package com.sds.cli.component.message.controller;

import com.sds.cli.common.core.controller.BaseController;
import com.sds.cli.common.core.domain.AjaxResult;
import com.sds.cli.common.core.page.TableDataInfo;
import com.sds.cli.common.utils.SecurityUtils;
import com.sds.cli.component.message.entity.Message;
import com.sds.cli.component.message.service.MessageService;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.*;

import java.util.List;


@Controller
@CrossOrigin
@RequestMapping("/api/message")
public class MessageController extends BaseController {
    private static final Logger log = LoggerFactory.getLogger(MessageController.class);

    @Autowired
    private MessageService messageService;




    /**
     * 获取未读消息列表
     */
    @GetMapping("/unread")
    public TableDataInfo<Message> getUnreadMessages() {
        Long userId = SecurityUtils.getUserId(); // 从 SecurityUtils 获取
        List<Message> messages = messageService.getUnreadMessages(userId);
        return getDataTable(messages);
    }


    /**
     * 获取所有消息列表
     */
    @GetMapping("/all")
    public TableDataInfo<Message> getAllMessages() {
        Long userId = SecurityUtils.getUserId(); // 从 SecurityUtils 获取
        List<Message> messages = messageService.getAllMessages(userId);
        return getDataTable(messages);
    }

    @PostMapping("/read/{id}")
    public AjaxResult markAsRead(@PathVariable Long id) {
        messageService.markAsRead(id);
        return AjaxResult.success();
    }

    @PostMapping("/read/all")
    public AjaxResult markAllAsRead() {
        Long userId = SecurityUtils.getUserId();
        messageService.markAllAsRead(userId);
        return AjaxResult.success();
    }


}
