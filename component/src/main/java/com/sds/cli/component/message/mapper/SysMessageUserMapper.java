package com.sds.cli.component.message.mapper;


import com.baomidou.mybatisplus.core.mapper.BaseMapper;
import com.sds.cli.component.message.entity.SysMessageUser;
import org.apache.ibatis.annotations.Mapper;

/**
 * 消息-用户关联表（独立阅读状态）(SysMessageUser)Mapper接口
 *
 * @author gyw
 * @since 2026-01-30 16:08:38
 */
@Mapper
public interface SysMessageUserMapper extends BaseMapper<SysMessageUser> {

}

