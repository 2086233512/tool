package com.sds.cli.component.minio.service;

import com.baomidou.mybatisplus.extension.service.IService;
import com.sds.cli.component.minio.entity.SapImages;

import java.util.List;

/**
 * 图片记录表(SapImages)Service接口
 *
 * @author hxq
 * @since 2025-08-25 10:26:16
 */
public interface SapImagesService extends IService<SapImages> {

    /**
     * 查询图片记录表列表
     */
    List<SapImages> getList(SapImages sapImages);
    
     /**
     * 查询图片记录表详细信息
     */
    SapImages getInfo(Integer id);

    /**
     * 新增图片记录表
     */
    boolean add(SapImages sapImages);

    /**
     * 修改图片记录表
     */
    boolean edit(SapImages sapImages);

    /**
     * 批量删除图片记录表
     */
    boolean remove(Integer[] ids);
}

