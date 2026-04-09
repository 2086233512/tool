package com.sds.cli.component.minio.entity;

import com.baomidou.mybatisplus.annotation.*;
import com.sds.cli.common.core.domain.BaseEntity;
import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;
import lombok.EqualsAndHashCode;

/**
 * 图片记录表(SapImages)实体类
 *
 * @author hxq
 * @since 2025-08-25 10:26:16
 */
@Data
@EqualsAndHashCode(callSuper = true)
@TableName("sap_images")
@Schema(description = "图片记录表")
public class SapImages extends BaseEntity {
    
    /**
     * 主键ID
     */                            
    @TableId(type = IdType.AUTO)    
    @Schema(description = "主键ID")
    private Integer id;
    
    /**
     * 图片业务类型
     */                        
    @Schema(description = "图片业务类型")
    private String bizType;
    
    /**
     * 存储桶名称
     */                        
    @Schema(description = "存储桶名称")
    private String bucketName;
    
    /**
     * MinIO对象名（UUID生成，带路径）
     */                        
    @Schema(description = "MinIO对象名（UUID生成，带路径）")
    private String objectName;
    
    /**
     * 用户上传时的原始图片名
     */                        
    @Schema(description = "用户上传时的原始图片名")
    private String originalName;
    
    /**
     * 图片后缀，如jpg、pdf
     */                        
    @Schema(description = "图片后缀，如jpg、pdf")
    private String fileSuffix;
    
    /**
     * MIME类型
     */                        
    @Schema(description = "MIME类型")
    private String contentType;
    
    /**
     * 图片大小，单位字节
     */                        
    @Schema(description = "图片大小，单位字节")
    private Long fileSize;
    
    /**
     * 访问URL（可选，存预签名或反向代理地址）
     */                        
    @Schema(description = "访问URL（可选，存预签名或反向代理地址）")
    private String url;
    
    /**
     * 状态：1=正常，0=已删除
     */                        
    @Schema(description = "状态：1=正常，0=已删除")
    private Integer status;
    
}
