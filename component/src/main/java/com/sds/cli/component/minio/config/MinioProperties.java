package com.sds.cli.component.minio.config;

import lombok.Data;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.stereotype.Component;

/**
 * MinIO 配置属性
 */
@Data
@Component
@ConfigurationProperties(prefix = "minio")
public class MinioProperties {
    
    /**
     * MinIO 服务端点
     */
    private String endpoint;
    
    /**
     * 访问密钥
     */
    private String accessKey;
    
    /**
     * 秘密密钥
     */
    private String secretKey;
    
    /**
     * 默认存储桶名称
     */
    private String bucketName;
    
    /**
     * 连接超时时间（毫秒）
     */
    private Long connectTimeout = 10000L;
    
    /**
     * 写入超时时间（毫秒）
     */
    private Long writeTimeout = 60000L;
    
    /**
     * 读取超时时间（毫秒）
     */
    private Long readTimeout = 10000L;
}