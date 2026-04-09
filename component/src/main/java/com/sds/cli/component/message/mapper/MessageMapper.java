package com.sds.cli.component.message.mapper;

import com.baomidou.mybatisplus.core.mapper.BaseMapper;
import com.sds.cli.component.message.entity.Message;
import org.apache.ibatis.annotations.Mapper;

import java.util.List;

@Mapper
public interface MessageMapper extends BaseMapper<Message> {

    /**
     * 查询未读消息
     */
    List<Message> selectUnreadByReceiverId(Long receiverId);

    /**
     * 查询所有消息（含已读）
     */
    List<Message> selectAllByReceiverId(Long receiverId);
}
