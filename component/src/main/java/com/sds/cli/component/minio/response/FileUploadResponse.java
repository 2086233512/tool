package com.sds.cli.component.minio.response;

import lombok.Data;

/**
 * 文件上传响应
 */
@Data
public class FileUploadResponse {
    
    /**
     * 文件名
     */
    private String fileName;
    
    /**
     * 文件访问URL
     */
    private String fileUrl;
    
    /**
     * 文件大小
     */
    private Long fileSize;
    
    /**
     * 文件类型
     */
    private String contentType;
    
    /**
     * 存储桶名称
     */
    private String bucketName;
    
    /**
     * 上传时间
     */
    private Long uploadTime;
}