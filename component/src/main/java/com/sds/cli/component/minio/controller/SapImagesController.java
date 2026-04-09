package com.sds.cli.component.minio.controller;

import com.sds.cli.common.core.controller.BaseController;
import com.sds.cli.common.core.domain.AjaxResult;
import com.sds.cli.component.minio.entity.SapImages;
import com.sds.cli.component.minio.service.SapImagesService;
import com.sds.cli.common.core.page.TableDataInfo;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import jakarta.annotation.Resource;
import org.springframework.web.bind.annotation.*;

import java.util.List;

/**
 * 图片记录表(SapImages)Controller
 *
 * @author hxq
 * @since 2025-08-25 10:26:16
 */
@RestController
@RequestMapping("/sapImages")
@Tag(name = "图片记录表管理")
public class SapImagesController extends BaseController {

    @Resource
    private SapImagesService sapImagesService;

    /**
     * 查询图片记录表列表
     */
    @Operation(summary = "查询图片记录表列表")
    @GetMapping("/list")
    public TableDataInfo<SapImages> list(SapImages sapImages) {
        startPage();
        List<SapImages> list = sapImagesService.getList(sapImages);
        return getDataTable(list);
    }

    /**
     * 获取图片记录表详细信息
     */
    @Operation(summary = "获取图片记录表详细信息")
    @GetMapping(value = "/{id}")
    public AjaxResult getInfo(@PathVariable("id") Integer id) {
        return success(sapImagesService.getInfo(id));
    }

    /**
     * 新增图片记录表
     */
    @Operation(summary = "新增图片记录表")
    @PostMapping
    public AjaxResult add(@RequestBody SapImages sapImages) {
        return toAjax(sapImagesService.add(sapImages));
    }

    /**
     * 修改图片记录表
     */
    @Operation(summary = "修改图片记录表")
    @PutMapping
    public AjaxResult edit(@RequestBody SapImages sapImages) {
        return toAjax(sapImagesService.edit(sapImages));
    }

    /**
     * 删除图片记录表
     */
    @Operation(summary = "删除图片记录表")
    @DeleteMapping("/{ids}")
    public AjaxResult remove(@PathVariable Integer[] ids) {
        return toAjax(sapImagesService.remove(ids));
    }
}

