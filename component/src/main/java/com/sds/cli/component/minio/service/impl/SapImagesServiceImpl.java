package com.sds.cli.component.minio.service.impl;

import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.sds.cli.component.minio.entity.SapImages;
import com.sds.cli.component.minio.mapper.SapImagesMapper;
import com.sds.cli.component.minio.service.SapImagesService;
import org.springframework.stereotype.Service;

import java.util.Arrays;
import java.util.List;

/**
 * 图片记录表(SapImages)服务实现类
 *
 * @author hxq
 * @since 2025-08-25 10:26:16
 */
@Service
public class SapImagesServiceImpl extends ServiceImpl<SapImagesMapper, SapImages> implements SapImagesService {

    @Override
    public List<SapImages> getList(SapImages sapImages) {
        return this.list();
    }
    
     @Override
    public SapImages getInfo(Integer id) {
        return this.getById(id);
    }

    @Override
    public boolean add(SapImages sapImages) {
        return this.save(sapImages);
    }

    @Override
    public boolean edit(SapImages sapImages) {
        return this.updateById(sapImages);
    }

    @Override
    public boolean remove(Integer[] ids) {
        return this.removeByIds(Arrays.asList(ids));
    }
}
