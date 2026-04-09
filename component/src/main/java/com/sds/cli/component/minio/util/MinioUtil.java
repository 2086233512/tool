package com.sds.cli.component.minio.util;

import com.sds.cli.component.minio.config.MinioProperties;
import io.minio.*;
import io.minio.http.Method;
import io.minio.messages.Bucket;
import io.minio.messages.DeleteError;
import io.minio.messages.DeleteObject;
import io.minio.messages.Item;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Component;
import org.springframework.util.StringUtils;
import org.springframework.web.multipart.MultipartFile;

import java.io.ByteArrayInputStream;
import java.io.InputStream;
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;
import java.util.ArrayList;
import java.util.List;
import java.util.UUID;
import java.util.concurrent.TimeUnit;

/**
 * MinIO 工具类
 */
@Slf4j
@Component
@RequiredArgsConstructor
public class MinioUtil {
    
    private final MinioClient minioClient;
    private final MinioProperties minioProperties;
    
    /**
     * 检查存储桶是否存在
     *
     * @param bucketName 存储桶名称
     * @return 是否存在
     */
    public boolean bucketExists(String bucketName) {
        try {
            return minioClient.bucketExists(BucketExistsArgs.builder()
                    .bucket(bucketName)
                    .build());
        } catch (Exception e) {
            log.error("检查存储桶是否存在失败：{}", e.getMessage());
            return false;
        }
    }
    
    /**
     * 创建存储桶
     *
     * @param bucketName 存储桶名称
     * @return 是否创建成功
     */
    public boolean createBucket(String bucketName) {
        try {
            if (!bucketExists(bucketName)) {
                minioClient.makeBucket(MakeBucketArgs.builder()
                        .bucket(bucketName)
                        .build());
                log.info("存储桶创建成功：{}", bucketName);
            }
            return true;
        } catch (Exception e) {
            log.error("创建存储桶失败：{}", e.getMessage());
            return false;
        }
    }
    
    /**
     * 获取所有存储桶
     *
     * @return 存储桶列表
     */
    public List<Bucket> getAllBuckets() {
        try {
            return minioClient.listBuckets();
        } catch (Exception e) {
            log.error("获取存储桶列表失败：{}", e.getMessage());
            return new ArrayList<>();
        }
    }
    
    /**
     * 删除存储桶
     *
     * @param bucketName 存储桶名称
     * @return 是否删除成功
     */
    public boolean removeBucket(String bucketName) {
        try {
            minioClient.removeBucket(RemoveBucketArgs.builder()
                    .bucket(bucketName)
                    .build());
            log.info("存储桶删除成功：{}", bucketName);
            return true;
        } catch (Exception e) {
            log.error("删除存储桶失败：{}", e.getMessage());
            return false;
        }
    }
    
    /**
     * 上传文件
     *
     * @param file 文件
     * @return 文件访问URL
     */
    public String uploadFile(MultipartFile file) {
        return uploadFile(file, minioProperties.getBucketName());
    }
    
    /**
     * 上传文件到指定存储桶
     *
     * @param file       文件
     * @param bucketName 存储桶名称
     * @return 文件访问URL
     */
    public String uploadFile(MultipartFile file, String bucketName) {
        try {
            // 检查并创建存储桶
            createBucket(bucketName);
            
            // 生成文件名
            String fileName = generateFileName(file.getOriginalFilename());
            
            // 上传文件
            minioClient.putObject(PutObjectArgs.builder()
                    .bucket(bucketName)
                    .object(fileName)
                    .stream(file.getInputStream(), file.getSize(), -1)
                    .contentType(file.getContentType())
                    .build());
            
            log.info("文件上传成功：{}/{}", bucketName, fileName);
            return getFileUrl(bucketName, fileName);
        } catch (Exception e) {
            log.error("文件上传失败：{}", e.getMessage());
            throw new RuntimeException("文件上传失败", e);
        }
    }
    
    /**
     * 上传字节数组
     *
     * @param bytes       字节数组
     * @param fileName    文件名
     * @param contentType 内容类型
     * @return 文件访问URL
     */
    public String uploadBytes(byte[] bytes, String fileName, String contentType) {
        return uploadBytes(bytes, fileName, contentType, minioProperties.getBucketName());
    }
    
    /**
     * 上传字节数组到指定存储桶
     *
     * @param bytes       字节数组
     * @param fileName    文件名
     * @param contentType 内容类型
     * @param bucketName  存储桶名称
     * @return 文件访问URL
     */
    public String uploadBytes(byte[] bytes, String fileName, String contentType, String bucketName) {
        try {
            createBucket(bucketName);
            
            String generatedFileName = generateFileName(fileName);
            
            minioClient.putObject(PutObjectArgs.builder()
                    .bucket(bucketName)
                    .object(generatedFileName)
                    .stream(new ByteArrayInputStream(bytes), bytes.length, -1)
                    .contentType(contentType)
                    .build());
            
            log.info("字节数组上传成功：{}/{}", bucketName, generatedFileName);
            return getFileUrl(bucketName, generatedFileName);
        } catch (Exception e) {
            log.error("字节数组上传失败：{}", e.getMessage());
            throw new RuntimeException("字节数组上传失败", e);
        }
    }
    
    /**
     * 下载文件
     *
     * @param bucketName 存储桶名称
     * @param fileName   文件名
     * @return 文件流
     */
    public InputStream downloadFile(String bucketName, String fileName) {
        try {
            return minioClient.getObject(GetObjectArgs.builder()
                    .bucket(bucketName)
                    .object(fileName)
                    .build());
        } catch (Exception e) {
            log.error("文件下载失败：{}", e.getMessage());
            throw new RuntimeException("文件下载失败", e);
        }
    }
    
    /**
     * 删除文件
     *
     * @param bucketName 存储桶名称
     * @param fileName   文件名
     * @return 是否删除成功
     */
    public boolean deleteFile(String bucketName, String fileName) {
        try {
            minioClient.removeObject(RemoveObjectArgs.builder()
                    .bucket(bucketName)
                    .object(fileName)
                    .build());
            log.info("文件删除成功：{}/{}", bucketName, fileName);
            return true;
        } catch (Exception e) {
            log.error("文件删除失败：{}", e.getMessage());
            return false;
        }
    }
    
    /**
     * 批量删除文件
     *
     * @param bucketName 存储桶名称
     * @param fileNames  文件名列表
     * @return 删除失败的文件列表
     */
    public List<String> deleteFiles(String bucketName, List<String> fileNames) {
        List<String> failedFiles = new ArrayList<>();
        try {
            List<DeleteObject> objects = fileNames.stream()
                    .map(DeleteObject::new)
                    .toList();
            
            Iterable<Result<DeleteError>> results = minioClient.removeObjects(
                    RemoveObjectsArgs.builder()
                            .bucket(bucketName)
                            .objects(objects)
                            .build());
            
            for (Result<DeleteError> result : results) {
                DeleteError error = result.get();
                failedFiles.add(error.objectName());
                log.error("文件删除失败：{}, 错误：{}", error.objectName(), error.message());
            }
        } catch (Exception e) {
            log.error("批量删除文件失败：{}", e.getMessage());
            failedFiles.addAll(fileNames);
        }
        return failedFiles;
    }
    
    /**
     * 获取文件列表
     *
     * @param bucketName 存储桶名称
     * @param prefix     前缀
     * @return 文件列表
     */
    public List<Item> listFiles(String bucketName, String prefix) {
        List<Item> files = new ArrayList<>();
        try {
            Iterable<Result<Item>> results = minioClient.listObjects(
                    ListObjectsArgs.builder()
                            .bucket(bucketName)
                            .prefix(prefix)
                            .recursive(true)
                            .build());
            
            for (Result<Item> result : results) {
                files.add(result.get());
            }
        } catch (Exception e) {
            log.error("获取文件列表失败：{}", e.getMessage());
        }
        return files;
    }
    
    /**
     * 获取文件预签名URL（用于临时访问）
     *
     * @param bucketName 存储桶名称
     * @param fileName   文件名
     * @param expires    过期时间（秒）
     * @return 预签名URL
     */
    public String getPresignedUrl(String bucketName, String fileName, int expires) {
        try {
            return minioClient.getPresignedObjectUrl(
                    GetPresignedObjectUrlArgs.builder()
                            .method(Method.GET)
                            .bucket(bucketName)
                            .object(fileName)
                            .expiry(expires, TimeUnit.SECONDS)
                            .build());
        } catch (Exception e) {
            log.error("获取预签名URL失败：{}", e.getMessage());
            throw new RuntimeException("获取预签名URL失败", e);
        }
    }
    
    /**
     * 获取文件信息
     *
     * @param bucketName 存储桶名称
     * @param fileName   文件名
     * @return 文件信息
     */
    public StatObjectResponse getFileInfo(String bucketName, String fileName) {
        try {
            return minioClient.statObject(StatObjectArgs.builder()
                    .bucket(bucketName)
                    .object(fileName)
                    .build());
        } catch (Exception e) {
            log.error("获取文件信息失败：{}", e.getMessage());
            throw new RuntimeException("获取文件信息失败", e);
        }
    }
    
    /**
     * 生成文件名
     *
     * @param originalFilename 原始文件名
     * @return 生成的文件名
     */
    private String generateFileName(String originalFilename) {
        String datePath = LocalDateTime.now().format(DateTimeFormatter.ofPattern("yyyy/MM/dd"));
        String uuid = UUID.randomUUID().toString().replace("-", "");
        String extension = "";
        
        if (StringUtils.hasText(originalFilename) && originalFilename.contains(".")) {
            extension = originalFilename.substring(originalFilename.lastIndexOf("."));
        }
        
        return datePath + "/" + uuid + extension;
    }
    
    /**
     * 获取文件访问URL
     *
     * @param bucketName 存储桶名称
     * @param fileName   文件名
     * @return 文件访问URL
     */
    private String getFileUrl(String bucketName, String fileName) {
        return minioProperties.getEndpoint() + "/" + bucketName + "/" + fileName;
    }
}