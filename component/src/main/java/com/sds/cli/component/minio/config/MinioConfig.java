package com.sds.cli.component.minio.config;

import io.minio.MinioClient;
import jakarta.annotation.Resource;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import okhttp3.OkHttpClient;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

import java.util.concurrent.TimeUnit;

/**
 * MinIO 配置类
 */
@Slf4j
@Configuration
@RequiredArgsConstructor
public class MinioConfig {

    @Resource
    private final MinioProperties minioProperties;
    
    @Bean
    public MinioClient minioClient() {
        try {
            // 创建 OkHttpClient 实例，设置超时时间
            OkHttpClient httpClient = new OkHttpClient.Builder()
                    .connectTimeout(minioProperties.getConnectTimeout(), TimeUnit.MILLISECONDS)
                    .writeTimeout(minioProperties.getWriteTimeout(), TimeUnit.MILLISECONDS)
                    .readTimeout(minioProperties.getReadTimeout(), TimeUnit.MILLISECONDS)
                    .build();
            
            // 创建 MinioClient 实例
            MinioClient client = MinioClient.builder()
                    .endpoint(minioProperties.getEndpoint())
                    .credentials(minioProperties.getAccessKey(), minioProperties.getSecretKey())
                    .httpClient(httpClient)
                    .build();
            
            log.info("MinIO 客户端初始化成功，端点：{}", minioProperties.getEndpoint());
            return client;
        } catch (Exception e) {
            log.error("MinIO 客户端初始化失败", e);
            throw new RuntimeException("MinIO 客户端初始化失败", e);
        }
    }
}
