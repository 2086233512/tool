package com.sds.cli.component.message.controller;


import com.sds.cli.common.core.controller.BaseController;
import com.sds.cli.common.core.domain.AjaxResult;
import com.sds.cli.common.core.page.TableDataInfo;
import com.sds.cli.component.message.entity.SysMessageUser;
import com.sds.cli.component.message.service.SysMessageUserService;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import jakarta.annotation.Resource;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.web.bind.annotation.*;

import java.util.List;

/**
 * 消息-用户关联表（独立阅读状态）(SysMessageUser)Controller
 *
 * @author gyw
 * @since 2026-01-30 16:08:38
 */
@RestController
@RequestMapping("/Message/SysMessageUser")
@Tag(name = "消息-用户关联表（独立阅读状态）管理")
public class SysMessageUserController extends BaseController {

    @Resource
    private SysMessageUserService sysMessageUserService;

    /**
     * 查询消息-用户关联表（独立阅读状态）列表
     */
    @Operation(summary = "查询消息-用户关联表（独立阅读状态）列表")
//    @PreAuthorize("@ss.hasPermi('cli:SysMessageUser:list')")
    @GetMapping("/list")
    public TableDataInfo<SysMessageUser> list(SysMessageUser sysMessageUser) {
        startPage();
        List<SysMessageUser> list = sysMessageUserService.getList(sysMessageUser);
        return getDataTable(list);
    }

    /**
     * 获取消息-用户关联表（独立阅读状态）详细信息
     */
    @Operation(summary = "获取消息-用户关联表（独立阅读状态）详细信息")
    //    @PreAuthorize("@ss.hasPermi('cli:SysMessageUser:query')")
    @GetMapping(value = "/{id}")
    public AjaxResult getInfo(@PathVariable("id") Long id) {
        return success(sysMessageUserService.getInfo(id));
    }

    /**
     * 新增消息-用户关联表（独立阅读状态）
     */
    @Operation(summary = "新增消息-用户关联表（独立阅读状态）")
    //    @PreAuthorize("@ss.hasPermi('cli:SysMessageUser:add')")
    @PostMapping
    public AjaxResult add(@RequestBody SysMessageUser sysMessageUser) {
        return toAjax(sysMessageUserService.add(sysMessageUser));
    }

    /**
     * 修改消息-用户关联表（独立阅读状态）
     */
    @Operation(summary = "修改消息-用户关联表（独立阅读状态）")
    //    @PreAuthorize("@ss.hasPermi('cli:SysMessageUser:edit')")
    @PutMapping
    public AjaxResult edit(@RequestBody SysMessageUser sysMessageUser) {
        return toAjax(sysMessageUserService.edit(sysMessageUser));
    }

    /**
     * 删除消息-用户关联表（独立阅读状态）
     */
    @Operation(summary = "删除消息-用户关联表（独立阅读状态）")
    //    @PreAuthorize("@ss.hasPermi('cli:SysMessageUser:remove')")
    @DeleteMapping("/{ids}")
    public AjaxResult remove(@PathVariable Long[] ids) {
        return toAjax(sysMessageUserService.remove(ids));
    }
}

