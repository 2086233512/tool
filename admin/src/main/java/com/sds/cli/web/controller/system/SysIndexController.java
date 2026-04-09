package com.sds.cli.web.controller.system;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import com.sds.cli.common.config.SdsConfig;
import com.sds.cli.common.utils.StringUtils;

/**
 * 首页
 *
 * @author sds
 */
@RestController
public class SysIndexController
{
    /** 系统基础配置 */
    @Autowired
    private SdsConfig sdsConfig;

    /**
     * 访问首页，提示语
     */
    @RequestMapping("/")
    public String index()
    {
        return StringUtils.format("欢迎使用{}后台管理框架，当前版本：v{}，请通过前端地址访问。", sdsConfig.getName(), sdsConfig.getVersion());
    }
}
