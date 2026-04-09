package com.sds.cli.component.minio.mapper;

import com.baomidou.mybatisplus.core.mapper.BaseMapper;
import com.sds.cli.component.minio.entity.SapFileRecord;
import org.apache.ibatis.annotations.Mapper;

/**
 * 文件记录表(SapFileRecord)Mapper接口
 *
 * @author wlj
 * @since 2025-08-19 14:36:30
 */
@Mapper
public interface SapFileRecordMapper extends BaseMapper<SapFileRecord> {

}

