package com.sds.cli.common.utils;


import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.baomidou.mybatisplus.core.toolkit.support.SFunction;
import com.sds.cli.common.core.domain.BaseEntity;
import org.apache.commons.lang3.StringUtils;

import java.util.Date;

/**
 * 查询工具类
 *
 * @author ruoyi
 */
public class QueryUtils {

    /**
     * 处理日期范围查询
     *
     * @param entity        BaseEntity对象，包含params参数
     * @param queryWrapper  LambdaQueryWrapper对象
     * @param fieldFunc     实体类字段函数
     * @param beginKey      开始时间参数名
     * @param endKey        结束时间参数名
     * @param <T>           实体类类型
     */
    public static <T> void handleDateRangeQuery(BaseEntity entity,
                                                LambdaQueryWrapper<T> queryWrapper,
                                                SFunction<T, Date> fieldFunc,
                                                String beginKey,
                                                String endKey) {
        if (entity.getParams() != null) {
            String beginTime = (String) entity.getParams().get(beginKey);
            String endTime = (String) entity.getParams().get(endKey);

            if (StringUtils.isNotBlank(beginTime)) {
                queryWrapper.ge(fieldFunc, DateUtils.parseDate(beginTime));
            }
            if (StringUtils.isNotBlank(endTime)) {
                queryWrapper.le(fieldFunc, DateUtils.parseDate(endTime));
            }
        }
    }
}
