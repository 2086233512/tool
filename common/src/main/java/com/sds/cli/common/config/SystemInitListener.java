package com.sds.cli.common.config;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.CommandLineRunner;
import org.springframework.core.io.ClassPathResource;

import org.springframework.stereotype.Component;

import java.io.FileWriter;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.text.SimpleDateFormat;
import java.util.Date;

@Component
public class SystemInitListener implements CommandLineRunner {

    @Value("${trial.config.path:trial-config.properties}")
    private String configPath;

    @Override
    public void run(String... args) throws Exception {
        // 使用ClassPathResource来检查文件是否存在
        ClassPathResource classPathResource = new ClassPathResource(configPath);
        if (!classPathResource.exists()) {
            // 如果类路径下不存在配置文件，则创建它
            generateTrialConfig();
        } else {
            // 如果文件存在，无需操作
            System.out.println("试用期配置文件已存在: " + configPath);
        }
    }

    private void generateTrialConfig() throws IOException {
        // 获取当前工作目录
        String userDir = System.getProperty("user.dir");
        // 尝试在resources目录下创建文件
        Path configFilePath = Paths.get(userDir, "admin", "src", "main", "resources", configPath);
        Files.createDirectories(configFilePath.getParent());

        SimpleDateFormat sdf = new SimpleDateFormat("yyyy-MM-dd HH:mm:ss");
        String currentTime = sdf.format(new Date());

        // 关键修改2：生成Properties格式内容，点分隔层级，驼峰命名startTime
        String content = "# 试用功能自动生成配置\n" +
                "trial.enabled=true\n" +
                "trial.startTime=" + currentTime + "\n" +  // 匹配TrialConfig的startTime变量
                "trial.duration=365";

        try (FileWriter writer = new FileWriter(configFilePath.toFile())) {
            writer.write(content);
        }
        System.out.println("试用期配置文件已创建: " + configFilePath.toString());
    }
}
