package com.sds.cli.common.core.domain;

import com.baomidou.mybatisplus.core.handlers.MetaObjectHandler;
import com.sds.cli.common.utils.SecurityUtils;
import org.apache.ibatis.reflection.MetaObject;
import org.springframework.stereotype.Component;

import java.util.Date;

@Component
public class BaseEntityHandler implements MetaObjectHandler {
    
    @Override
    public void insertFill(MetaObject metaObject) {
        // 获取当前用户
        String currentUser = SecurityUtils.getUsername();
        Date now = new Date();
        
        // 自动填充创建信息
        this.strictInsertFill(metaObject, "createBy", String.class, currentUser);
        this.strictInsertFill(metaObject, "createTime", Date.class, now);
        this.strictInsertFill(metaObject, "updateBy", String.class, currentUser);
        this.strictInsertFill(metaObject, "updateTime", Date.class, now);
    }
    
    @Override
    public void updateFill(MetaObject metaObject) {
        // 获取当前用户
        String currentUser = SecurityUtils.getUsername();
        Date now = new Date();
        
        // 自动填充更新信息
        this.strictUpdateFill(metaObject, "updateBy", String.class, currentUser);
        this.strictUpdateFill(metaObject, "updateTime", Date.class, now);
    }
}