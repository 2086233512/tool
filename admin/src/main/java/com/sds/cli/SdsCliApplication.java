package com.sds.cli;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.autoconfigure.jdbc.DataSourceAutoConfiguration;

/**
 * 启动程序
 *
 * @author sds
 */
@SpringBootApplication(scanBasePackages = "com.sds.cli", exclude = { DataSourceAutoConfiguration.class })
public class SdsCliApplication
{
    public static void main(String[] args)
    {
        SpringApplication.run(SdsCliApplication.class, args);
        System.out.println("项目已启动！");
    }
}
