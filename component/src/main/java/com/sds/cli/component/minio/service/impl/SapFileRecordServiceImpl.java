package com.sds.cli.component.minio.service.impl;

import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.sds.cli.component.minio.entity.SapFileRecord;
import com.sds.cli.component.minio.mapper.SapFileRecordMapper;
import com.sds.cli.component.minio.service.SapFileRecordService;
import org.springframework.stereotype.Service;

import java.util.Arrays;
import java.util.List;

/**
 * 文件记录表(SapFileRecord)服务实现类
 *
 * @author wlj
 * @since 2025-08-19 14:36:30
 */
@Service
public class SapFileRecordServiceImpl extends ServiceImpl<SapFileRecordMapper, SapFileRecord> implements SapFileRecordService {

    @Override
    public List<SapFileRecord> getList(SapFileRecord sapFileRecord) {
        return this.list();
    }
    
     @Override
    public SapFileRecord getInfo(Long id) {
        return this.getById(id);
    }

    @Override
    public boolean add(SapFileRecord sapFileRecord) {
        return this.save(sapFileRecord);
    }

    @Override
    public boolean edit(SapFileRecord sapFileRecord) {
        return this.updateById(sapFileRecord);
    }

    @Override
    public boolean remove(Long[] ids) {
        return this.removeByIds(Arrays.asList(ids));
    }
}
