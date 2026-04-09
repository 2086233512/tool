package com.sds.cli.component.message.service;


import com.baomidou.mybatisplus.extension.service.IService;
import com.sds.cli.component.message.entity.SysMessage;

import java.util.List;

/**
 * 系统消息主表（内容唯一存储）(SysMessage)Service接口
 *
 * @author gyw
 * @since 2026-01-30 16:07:59
 */
public interface SysMessageService extends IService<SysMessage> {

    /**
     * 查询系统消息主表（内容唯一存储）列表
     */
    List<SysMessage> getList(SysMessage sysMessage);

     /**
     * 查询系统消息主表（内容唯一存储）详细信息
     */
    SysMessage getInfo(Long id);

    /**
     * 新增系统消息主表（内容唯一存储）
     */
    boolean add(SysMessage sysMessage);

    /**
     * 修改系统消息主表（内容唯一存储）
     */
    boolean edit(SysMessage sysMessage);

    /**
     * 批量删除系统消息主表（内容唯一存储）
     */
    boolean remove(Long[] ids);
}

