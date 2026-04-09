package com.sds.cli.component.message.mapper;


import com.baomidou.mybatisplus.core.mapper.BaseMapper;
import com.sds.cli.component.message.entity.SysMessage;
import org.apache.ibatis.annotations.Mapper;

/**
 * 系统消息主表（内容唯一存储）(SysMessage)Mapper接口
 *
 * @author gyw
 * @since 2026-01-30 16:07:59
 */
@Mapper
public interface SysMessageMapper extends BaseMapper<SysMessage> {

}

