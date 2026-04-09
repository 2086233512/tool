package com.sds.cli.component.minio.controller;

import com.sds.cli.component.minio.response.FileDownloadResponse;
import com.sds.cli.component.minio.response.FileUploadResponse;
import com.sds.cli.component.minio.service.IMinioService;
import com.sds.cli.common.core.domain.R;
import io.minio.messages.Item;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.http.HttpHeaders;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import java.util.List;

/**
 * MinIO 文件管理控制器
 */
@Slf4j
@RestController
@RequestMapping("/api/minio")
@RequiredArgsConstructor
public class MinioController {
    
    private final IMinioService minioService;
    
    /**
     * 上传文件
     */
    @PostMapping("/upload")
    public R<FileUploadResponse> uploadFile(
            @RequestParam("file") MultipartFile file,
            @RequestParam(value = "bucketName", required = false) String bucketName) {
        
        FileUploadResponse response = minioService.uploadFile(file, bucketName);
        return R.ok(response);
    }
    
    /**
     * 下载文件
     */
    @GetMapping("/download")
    public ResponseEntity<byte[]> downloadFile(
            @RequestParam("bucketName") String bucketName,
            @RequestParam("fileName") String fileName) {
        
        FileDownloadResponse response = minioService.downloadFile(bucketName, fileName);
        
        return ResponseEntity.ok()
                .header(HttpHeaders.CONTENT_DISPOSITION, 
                       "attachment; filename=\"" + response.getEncodedFileName() + "\"")
                .contentType(MediaType.parseMediaType(response.getContentType()))
                .contentLength(response.getContentLength())
                .body(response.getFileBytes());
    }
    
    /**
     * 删除文件
     */
    @DeleteMapping("/delete")
    public R<String> deleteFile(
            @RequestParam("bucketName") String bucketName,
            @RequestParam("fileName") String fileName) {
        
        boolean success = minioService.deleteFile(bucketName, fileName);
        return success ? R.ok("文件删除成功") : R.fail("文件删除失败");
    }
    
    /**
     * 获取文件列表
     */
    @GetMapping("/list")
    public R<List<Item>> listFiles(
            @RequestParam("bucketName") String bucketName,
            @RequestParam(value = "prefix", required = false) String prefix) {
        
        List<Item> files = minioService.listFiles(bucketName, prefix);
        return R.ok(files);
    }
    
    /**
     * 获取预签名URL
     */
    @GetMapping("/presigned-url")
    public R<String> getPresignedUrl(
            @RequestParam("bucketName") String bucketName,
            @RequestParam("fileName") String fileName,
            @RequestParam(value = "expires", defaultValue = "3600") int expires) {
        
        String url = minioService.getPresignedUrl(bucketName, fileName, expires);
        return R.ok(url);
    }
}