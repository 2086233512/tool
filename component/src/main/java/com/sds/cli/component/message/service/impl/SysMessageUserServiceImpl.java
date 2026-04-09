package com.sds.cli.component.message.service.impl;

import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.sds.cli.common.utils.DateUtils;
import com.sds.cli.common.utils.QueryUtils;
import com.sds.cli.common.utils.SecurityUtils;
import com.sds.cli.common.utils.StringUtils;
import com.sds.cli.component.message.entity.SysMessageUser;
import com.sds.cli.component.message.mapper.SysMessageUserMapper;
import com.sds.cli.component.message.service.SysMessageUserService;
import org.springframework.stereotype.Service;

import java.util.Arrays;
import java.util.Date;
import java.util.List;

/**
 * 消息-用户关联表（独立阅读状态）(SysMessageUser)服务实现类
 *
 * @author gyw
 * @since 2026-01-30 16:08:38
 */
@Service
public class SysMessageUserServiceImpl extends ServiceImpl<SysMessageUserMapper, SysMessageUser> implements SysMessageUserService {

    @Override
    public List<SysMessageUser> getList(SysMessageUser sysMessageUser) {
        LambdaQueryWrapper<SysMessageUser> queryWrapper = new LambdaQueryWrapper<>();
        // 创建者
        queryWrapper.like(StringUtils.isNotBlank(sysMessageUser.getCreateBy()), SysMessageUser::getCreateBy, sysMessageUser.getCreateBy());
        // 创建时间范围查询
        QueryUtils.handleDateRangeQuery(sysMessageUser, queryWrapper, SysMessageUser::getCreateTime, "beginCreateTime", "endCreateTime");

        // 更新者
        queryWrapper.like(StringUtils.isNotBlank(sysMessageUser.getUpdateBy()), SysMessageUser::getUpdateBy, sysMessageUser.getUpdateBy());
        // 更新时间范围查询
        QueryUtils.handleDateRangeQuery(sysMessageUser, queryWrapper, SysMessageUser::getUpdateTime, "beginUpdateTime", "endUpdateTime");

        // 备注
        queryWrapper.like(StringUtils.isNotBlank(sysMessageUser.getRemark()), SysMessageUser::getRemark, sysMessageUser.getRemark());
        return this.list(queryWrapper);
    }

     @Override
    public SysMessageUser getInfo(Long id) {
        return this.getById(id);
    }

    @Override
    public boolean add(SysMessageUser sysMessageUser) {
         // 获取当前登录用户名
        String currentUsername = SecurityUtils.getUsername();

        // 设置创建人和修改人
        sysMessageUser.setCreateBy(currentUsername);
        sysMessageUser.setUpdateBy(currentUsername);

        // 设置创建时间和修改时间（可选，如果数据库配置了自动生成可以省略）
        Date now = DateUtils.getNowDate();
        sysMessageUser.setCreateTime(now);
        sysMessageUser.setUpdateTime(now);

        return this.save(sysMessageUser);
    }

    @Override
    public boolean edit(SysMessageUser sysMessageUser) {

        // 获取当前登录用户名
        String currentUsername = SecurityUtils.getUsername();
        // 仅更新修改人
        sysMessageUser.setUpdateBy(currentUsername);
        // 仅更新修改时间（可选，如果数据库配置了自动生成可以省略）
        Date now = DateUtils.getNowDate();
        sysMessageUser.setUpdateTime(now);

        return this.updateById(sysMessageUser);
    }

    @Override
    public boolean remove(Long[] ids) {
        return this.removeByIds(Arrays.asList(ids));
    }
}
