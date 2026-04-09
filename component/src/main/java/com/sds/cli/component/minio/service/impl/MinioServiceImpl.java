package com.sds.cli.component.minio.service.impl;

import com.sds.cli.component.minio.response.FileDownloadResponse;
import com.sds.cli.component.minio.response.FileUploadResponse;
import com.sds.cli.component.minio.service.IMinioService;
import com.sds.cli.component.minio.util.MinioUtil;
import io.minio.messages.Item;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.util.StringUtils;
import org.springframework.web.multipart.MultipartFile;

import java.io.InputStream;
import java.net.URLEncoder;
import java.nio.charset.StandardCharsets;
import java.util.List;

/**
 * MinIO 文件服务实现类
 */
@Slf4j
@Service
@RequiredArgsConstructor
public class MinioServiceImpl implements IMinioService {
    
    private final MinioUtil minioUtil;
    
    @Override
    public FileUploadResponse uploadFile(MultipartFile file, String bucketName) {
        try {
            // 参数验证
            if (file == null || file.isEmpty()) {
                throw new IllegalArgumentException("上传文件不能为空");
            }
            
            // 执行上传
            String fileUrl = StringUtils.hasText(bucketName) ? 
                    minioUtil.uploadFile(file, bucketName) : 
                    minioUtil.uploadFile(file);
            
            // 构建响应
            FileUploadResponse response = new FileUploadResponse();
            response.setFileName(file.getOriginalFilename());
            response.setFileUrl(fileUrl);
            response.setFileSize(file.getSize());
            response.setContentType(file.getContentType());
            response.setBucketName(bucketName);
            response.setUploadTime(System.currentTimeMillis());
            
            log.info("文件上传成功：{}", file.getOriginalFilename());
            return response;
            
        } catch (Exception e) {
            log.error("文件上传失败：{}", e.getMessage(), e);
            throw new RuntimeException("文件上传失败：" + e.getMessage(), e);
        }
    }
    
    @Override
    public FileDownloadResponse downloadFile(String bucketName, String fileName) {
        try {
            // 参数验证
            if (!StringUtils.hasText(bucketName) || !StringUtils.hasText(fileName)) {
                throw new IllegalArgumentException("存储桶名称和文件名不能为空");
            }
            
            // 获取文件流
            InputStream inputStream = minioUtil.downloadFile(bucketName, fileName);
            byte[] bytes = inputStream.readAllBytes();
            
            // 编码文件名
            String encodedFileName = URLEncoder.encode(fileName, StandardCharsets.UTF_8);
            
            // 构建响应
            FileDownloadResponse response = new FileDownloadResponse();
            response.setFileName(fileName);
            response.setEncodedFileName(encodedFileName);
            response.setFileBytes(bytes);
            response.setContentLength(bytes.length);
            
            // 根据文件扩展名设置 Content-Type
            String contentType = getContentTypeByFileName(fileName);
            response.setContentType(contentType);
            
            log.info("文件下载成功：{}", fileName);
            return response;
            
        } catch (Exception e) {
            log.error("文件下载失败：{}", e.getMessage(), e);
            throw new RuntimeException("文件下载失败：" + e.getMessage(), e);
        }
    }
    
    @Override
    public boolean deleteFile(String bucketName, String fileName) {
        try {
            // 参数验证
            if (!StringUtils.hasText(bucketName) || !StringUtils.hasText(fileName)) {
                throw new IllegalArgumentException("存储桶名称和文件名不能为空");
            }
            
            boolean success = minioUtil.deleteFile(bucketName, fileName);
            
            if (success) {
                log.info("文件删除成功：{}/{}", bucketName, fileName);
            } else {
                log.warn("文件删除失败：{}/{}", bucketName, fileName);
            }
            
            return success;
            
        } catch (Exception e) {
            log.error("文件删除异常：{}", e.getMessage(), e);
            return false;
        }
    }
    
    @Override
    public List<Item> listFiles(String bucketName, String prefix) {
        try {
            // 参数验证
            if (!StringUtils.hasText(bucketName)) {
                throw new IllegalArgumentException("存储桶名称不能为空");
            }
            
            // 设置默认前缀
            if (prefix == null) {
                prefix = "";
            }
            
            List<Item> files = minioUtil.listFiles(bucketName, prefix);
            log.info("获取文件列表成功，共{}个文件", files.size());
            
            return files;
            
        } catch (Exception e) {
            log.error("获取文件列表失败：{}", e.getMessage(), e);
            throw new RuntimeException("获取文件列表失败：" + e.getMessage(), e);
        }
    }
    
    @Override
    public String getPresignedUrl(String bucketName, String fileName, int expires) {
        try {
            // 参数验证
            if (!StringUtils.hasText(bucketName) || !StringUtils.hasText(fileName)) {
                throw new IllegalArgumentException("存储桶名称和文件名不能为空");
            }
            
            if (expires <= 0 || expires > 7 * 24 * 3600) { // 最大7天
                throw new IllegalArgumentException("过期时间必须在1秒到7天之间");
            }
            
            String url = minioUtil.getPresignedUrl(bucketName, fileName, expires);
            log.info("获取预签名URL成功：{}", fileName);
            
            return url;
            
        } catch (Exception e) {
            log.error("获取预签名URL失败：{}", e.getMessage(), e);
            throw new RuntimeException("获取预签名URL失败：" + e.getMessage(), e);
        }
    }
    
    /**
     * 检查是否为允许的文件类型
     */
    private boolean isAllowedContentType(String contentType) {
        if (!StringUtils.hasText(contentType)) {
            return false;
        }
        
        // 定义允许的文件类型
        String[] allowedTypes = {
            "image/jpeg", "image/png", "image/gif", "image/webp",
            "application/pdf", "application/msword", 
            "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            "application/vnd.ms-excel",
            "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            "text/plain", "text/csv", "application/octet-stream"
        };
        
        for (String allowedType : allowedTypes) {
            if (contentType.startsWith(allowedType)) {
                return true;
            }
        }
        
        return false;
    }
    
    /**
     * 根据文件名获取 Content-Type
     */
    private String getContentTypeByFileName(String fileName) {
        if (!StringUtils.hasText(fileName)) {
            return "application/octet-stream";
        }
        
        String extension = fileName.substring(fileName.lastIndexOf(".") + 1).toLowerCase();
        
        return switch (extension) {
            case "jpg", "jpeg" -> "image/jpeg";
            case "png" -> "image/png";
            case "gif" -> "image/gif";
            case "pdf" -> "application/pdf";
            case "doc" -> "application/msword";
            case "docx" -> "application/vnd.openxmlformats-officedocument.wordprocessingml.document";
            case "xls" -> "application/vnd.ms-excel";
            case "xlsx" -> "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet";
            case "txt" -> "text/plain";
            case "csv" -> "text/csv";
            default -> "application/octet-stream";
        };
    }
}