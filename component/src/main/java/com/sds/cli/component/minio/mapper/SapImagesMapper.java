package com.sds.cli.component.minio.mapper;

import com.baomidou.mybatisplus.core.mapper.BaseMapper;
import com.sds.cli.component.minio.entity.SapImages;
import org.apache.ibatis.annotations.Mapper;

/**
 * 图片记录表(SapImages)Mapper接口
 *
 * @author hxq
 * @since 2025-08-25 10:26:16
 */
@Mapper
public interface SapImagesMapper extends BaseMapper<SapImages> {

}

