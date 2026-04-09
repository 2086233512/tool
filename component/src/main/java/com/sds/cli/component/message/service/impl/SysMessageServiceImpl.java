package com.sds.cli.component.message.service.impl;

import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.sds.cli.common.utils.DateUtils;

import com.sds.cli.common.utils.QueryUtils;
import com.sds.cli.common.utils.SecurityUtils;
import com.sds.cli.common.utils.StringUtils;
import com.sds.cli.component.message.entity.SysMessage;
import com.sds.cli.component.message.mapper.SysMessageMapper;
import com.sds.cli.component.message.service.SysMessageService;
import org.springframework.stereotype.Service;

import java.util.Arrays;
import java.util.Date;
import java.util.List;

/**
 * 系统消息主表（内容唯一存储）(SysMessage)服务实现类
 *
 * @author gyw
 * @since 2026-01-30 16:07:59
 */
@Service
public class SysMessageServiceImpl extends ServiceImpl<SysMessageMapper, SysMessage> implements SysMessageService {

    @Override
    public List<SysMessage> getList(SysMessage sysMessage) {
        LambdaQueryWrapper<SysMessage> queryWrapper = new LambdaQueryWrapper<>();
        // 创建者
        queryWrapper.like(StringUtils.isNotBlank(sysMessage.getCreateBy()), SysMessage::getCreateBy, sysMessage.getCreateBy());
        // 创建时间范围查询
        QueryUtils.handleDateRangeQuery(sysMessage, queryWrapper, SysMessage::getCreateTime, "beginCreateTime", "endCreateTime");

        // 更新者
        queryWrapper.like(StringUtils.isNotBlank(sysMessage.getUpdateBy()), SysMessage::getUpdateBy, sysMessage.getUpdateBy());
        // 更新时间范围查询
        QueryUtils.handleDateRangeQuery(sysMessage, queryWrapper, SysMessage::getUpdateTime, "beginUpdateTime", "endUpdateTime");

        // 备注
        queryWrapper.like(StringUtils.isNotBlank(sysMessage.getRemark()), SysMessage::getRemark, sysMessage.getRemark());
        return this.list(queryWrapper);
    }

     @Override
    public SysMessage getInfo(Long id) {
        return this.getById(id);
    }

    @Override
    public boolean add(SysMessage sysMessage) {
         // 获取当前登录用户名
        String currentUsername = SecurityUtils.getUsername();

        // 设置创建人和修改人
        sysMessage.setCreateBy(currentUsername);
        sysMessage.setUpdateBy(currentUsername);

        // 设置创建时间和修改时间（可选，如果数据库配置了自动生成可以省略）
        Date now = DateUtils.getNowDate();
        sysMessage.setCreateTime(now);
        sysMessage.setUpdateTime(now);

        return this.save(sysMessage);
    }

    @Override
    public boolean edit(SysMessage sysMessage) {

        // 获取当前登录用户名
        String currentUsername = SecurityUtils.getUsername();
        // 仅更新修改人
        sysMessage.setUpdateBy(currentUsername);
        // 仅更新修改时间（可选，如果数据库配置了自动生成可以省略）
        Date now = DateUtils.getNowDate();
        sysMessage.setUpdateTime(now);

        return this.updateById(sysMessage);
    }

    @Override
    public boolean remove(Long[] ids) {
        return this.removeByIds(Arrays.asList(ids));
    }
}
