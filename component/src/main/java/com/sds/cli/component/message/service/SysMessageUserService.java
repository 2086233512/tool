package com.sds.cli.component.message.service;


import com.baomidou.mybatisplus.extension.service.IService;
import com.sds.cli.component.message.entity.SysMessageUser;

import java.util.List;

/**
 * 消息-用户关联表（独立阅读状态）(SysMessageUser)Service接口
 *
 * @author gyw
 * @since 2026-01-30 16:08:38
 */
public interface SysMessageUserService extends IService<SysMessageUser> {

    /**
     * 查询消息-用户关联表（独立阅读状态）列表
     */
    List<SysMessageUser> getList(SysMessageUser sysMessageUser);

     /**
     * 查询消息-用户关联表（独立阅读状态）详细信息
     */
    SysMessageUser getInfo(Long id);

    /**
     * 新增消息-用户关联表（独立阅读状态）
     */
    boolean add(SysMessageUser sysMessageUser);

    /**
     * 修改消息-用户关联表（独立阅读状态）
     */
    boolean edit(SysMessageUser sysMessageUser);

    /**
     * 批量删除消息-用户关联表（独立阅读状态）
     */
    boolean remove(Long[] ids);
}

