package com.sds.cli.component.minio.controller;

import com.sds.cli.common.core.controller.BaseController;
import com.sds.cli.common.core.domain.AjaxResult;
import com.sds.cli.common.core.page.TableDataInfo;
import com.sds.cli.component.minio.entity.SapFileRecord;
import com.sds.cli.component.minio.service.SapFileRecordService;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import jakarta.annotation.Resource;
import org.springframework.web.bind.annotation.*;

import java.util.List;

/**
 * 文件记录表(SapFileRecord)Controller
 *
 * @author wlj
 * @since 2025-08-19 14:36:29
 */
@RestController
@RequestMapping("/sapFileRecord")
@Tag(name = "文件记录表管理")
public class SapFileRecordController extends BaseController {

    @Resource
    private SapFileRecordService sapFileRecordService;

    /**
     * 查询文件记录表列表
     */
    @Operation(summary = "查询文件记录表列表")
    @GetMapping("/list")
    public TableDataInfo<SapFileRecord> list(SapFileRecord sapFileRecord) {
        startPage();
        List<SapFileRecord> list = sapFileRecordService.getList(sapFileRecord);
        return getDataTable(list);
    }

    /**
     * 获取文件记录表详细信息
     */
    @Operation(summary = "获取文件记录表详细信息")
    @GetMapping(value = "/{id}")
    public AjaxResult getInfo(@PathVariable("id") Long id) {
        return success(sapFileRecordService.getInfo(id));
    }

    /**
     * 新增文件记录表
     */
    @Operation(summary = "新增文件记录表")
    @PostMapping
    public AjaxResult add(@RequestBody SapFileRecord sapFileRecord) {
        return toAjax(sapFileRecordService.add(sapFileRecord));
    }

    /**
     * 修改文件记录表
     */
    @Operation(summary = "修改文件记录表")
    @PutMapping
    public AjaxResult edit(@RequestBody SapFileRecord sapFileRecord) {
        return toAjax(sapFileRecordService.edit(sapFileRecord));
    }

    /**
     * 删除文件记录表
     */
    @Operation(summary = "删除文件记录表")
    @DeleteMapping("/{ids}")
    public AjaxResult remove(@PathVariable Long[] ids) {
        return toAjax(sapFileRecordService.remove(ids));
    }
}

