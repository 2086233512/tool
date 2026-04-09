package com.sds.cli.component.minio.response;

import lombok.Data;

/**
 * 文件下载响应
 */
@Data
public class FileDownloadResponse {
    
    /**
     * 文件名
     */
    private String fileName;
    
    /**
     * 编码后的文件名
     */
    private String encodedFileName;
    
    /**
     * 文件字节数组
     */
    private byte[] fileBytes;
    
    /**
     * 文件大小
     */
    private long contentLength;
    
    /**
     * 内容类型
     */
    private String contentType;
}