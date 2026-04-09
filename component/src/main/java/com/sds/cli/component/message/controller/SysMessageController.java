package com.sds.cli.component.message.controller;

import com.sds.cli.common.core.controller.BaseController;
import com.sds.cli.common.core.domain.AjaxResult;
import com.sds.cli.common.core.page.TableDataInfo;
import com.sds.cli.component.message.entity.SysMessage;
import com.sds.cli.component.message.service.SysMessageService;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import jakarta.annotation.Resource;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.web.bind.annotation.*;

import java.util.List;

/**
 * 系统消息主表（内容唯一存储）(SysMessage)Controller
 *
 * @author gyw
 * @since 2026-01-30 16:07:59
 */
@RestController
@RequestMapping("/Message/SysMessage")
@Tag(name = "系统消息主表（内容唯一存储）管理")
public class SysMessageController extends BaseController {

    @Resource
    private SysMessageService sysMessageService;

    /**
     * 查询系统消息主表（内容唯一存储）列表
     */
    @Operation(summary = "查询系统消息主表（内容唯一存储）列表")
//    @PreAuthorize("@ss.hasPermi('cli:SysMessage:list')")
    @GetMapping("/list")
    public TableDataInfo<SysMessage> list(SysMessage sysMessage) {
        startPage();
        List<SysMessage> list = sysMessageService.getList(sysMessage);
        return getDataTable(list);
    }

    /**
     * 获取系统消息主表（内容唯一存储）详细信息
     */
    @Operation(summary = "获取系统消息主表（内容唯一存储）详细信息")
//    @PreAuthorize("@ss.hasPermi('cli:SysMessage:query')")
    @GetMapping(value = "/{id}")
    public AjaxResult getInfo(@PathVariable("id") Long id) {
        return success(sysMessageService.getInfo(id));
    }

    /**
     * 新增系统消息主表（内容唯一存储）
     */
    @Operation(summary = "新增系统消息主表（内容唯一存储）")
//    @PreAuthorize("@ss.hasPermi('cli:SysMessage:add')")
    @PostMapping
    public AjaxResult add(@RequestBody SysMessage sysMessage) {
        return toAjax(sysMessageService.add(sysMessage));
    }

    /**
     * 修改系统消息主表（内容唯一存储）
     */
    @Operation(summary = "修改系统消息主表（内容唯一存储）")
//    @PreAuthorize("@ss.hasPermi('cli:SysMessage:edit')")
    @PutMapping
    public AjaxResult edit(@RequestBody SysMessage sysMessage) {
        return toAjax(sysMessageService.edit(sysMessage));
    }

    /**
     * 删除系统消息主表（内容唯一存储）
     */
    @Operation(summary = "删除系统消息主表（内容唯一存储）")
//    @PreAuthorize("@ss.hasPermi('cli:SysMessage:remove')")
    @DeleteMapping("/{ids}")
    public AjaxResult remove(@PathVariable Long[] ids) {
        return toAjax(sysMessageService.remove(ids));
    }
}

