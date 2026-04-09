package com.sds.cli.component.minio.service;

import com.sds.cli.component.minio.response.FileDownloadResponse;
import com.sds.cli.component.minio.response.FileUploadResponse;
import io.minio.messages.Item;
import org.springframework.web.multipart.MultipartFile;

import java.util.List;

/**
 * MinIO 文件服务接口
 */
public interface IMinioService {
    
    /**
     * 上传文件
     *
     * @param file 文件
     * @param bucketName 存储桶名称（可选）
     * @return 文件上传响应
     */
    FileUploadResponse uploadFile(MultipartFile file, String bucketName);
    
    /**
     * 下载文件
     *
     * @param bucketName 存储桶名称
     * @param fileName 文件名
     * @return 文件流和文件信息
     */
    FileDownloadResponse downloadFile(String bucketName, String fileName);
    
    /**
     * 删除文件
     *
     * @param bucketName 存储桶名称
     * @param fileName 文件名
     * @return 是否删除成功
     */
    boolean deleteFile(String bucketName, String fileName);
    
    /**
     * 获取文件列表
     *
     * @param bucketName 存储桶名称
     * @param prefix 前缀
     * @return 文件列表
     */
    List<Item> listFiles(String bucketName, String prefix);
    
    /**
     * 获取预签名URL
     *
     * @param bucketName 存储桶名称
     * @param fileName 文件名
     * @param expires 过期时间（秒）
     * @return 预签名URL
     */
    String getPresignedUrl(String bucketName, String fileName, int expires);
}