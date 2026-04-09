package com.sds.cli.component.minio.service;

import com.baomidou.mybatisplus.extension.service.IService;
import com.sds.cli.component.minio.entity.SapFileRecord;

import java.util.List;

/**
 * 文件记录表(SapFileRecord)Service接口
 *
 * @author wlj
 * @since 2025-08-19 14:36:30
 */
public interface SapFileRecordService extends IService<SapFileRecord> {

    /**
     * 查询文件记录表列表
     */
    List<SapFileRecord> getList(SapFileRecord sapFileRecord);
    
     /**
     * 查询文件记录表详细信息
     */
    SapFileRecord getInfo(Long id);

    /**
     * 新增文件记录表
     */
    boolean add(SapFileRecord sapFileRecord);

    /**
     * 修改文件记录表
     */
    boolean edit(SapFileRecord sapFileRecord);

    /**
     * 批量删除文件记录表
     */
    boolean remove(Long[] ids);
}

