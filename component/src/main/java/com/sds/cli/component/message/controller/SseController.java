package com.sds.cli.component.message.controller;

import com.sds.cli.common.core.domain.AjaxResult;
import com.sds.cli.common.utils.SecurityUtils;
import com.sds.cli.component.message.util.SseEmitterUtils;
import jakarta.annotation.Resource;
import jakarta.servlet.http.HttpServletResponse;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.http.MediaType;
import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.servlet.mvc.method.annotation.SseEmitter;

@Controller
@RequestMapping("/api/sse")
public class SseController {

    @Resource
    private SseEmitterUtils sseEmitterUtils;

    private static final Logger log = LoggerFactory.getLogger(SseController.class);

    // ==================== 新增 SSE 接口 ====================
    @GetMapping(value = "/connect/{userId}",produces = MediaType.TEXT_EVENT_STREAM_VALUE)
    public SseEmitter connect(@PathVariable String userId, HttpServletResponse resp) {
        resp.setContentType("text/event-stream");
        resp.setCharacterEncoding("utf-8");
        resp.setHeader("Cache-Control", "no-cache"); // 禁止浏览器缓存SSE事件流，避免数据重复/延迟
        resp.setHeader("Connection", "keep-alive"); // 强制保持TCP长连接，符合SSE长连接特性
        resp.setHeader("Access-Control-Allow-Origin", "*"); // 允许所有域名跨域访问该接口
        resp.setHeader("X-Accel-Buffering", "no"); // 防止代理缓冲
        if (userId == null || userId.isEmpty()){
            userId = String.valueOf(SecurityUtils.getUserId());
        }
        log.info("用户 {} 建立SSE连接", userId);
//        return SseEmitterUtils.connect(userId);
        try {
            SseEmitter emitter = SseEmitterUtils.connect(userId);
            log.info("用户 {} SSE连接建立成功", userId);
            return emitter;
        } catch (Exception e) {
            log.error("用户 {} 建立SSE连接失败", userId, e);
            throw e;
        }
    }

    /**
     * 关闭指定用户的SSE连接
     */
    @PostMapping("/disconnect/{userId}")
    @ResponseBody
    public AjaxResult disconnect(@PathVariable String userId) {
        try {
            sseEmitterUtils.closeUserConnection(userId);
            log.info("用户 {} SSE连接已关闭", userId);
            return AjaxResult.success("SSE连接关闭成功");
        } catch (Exception e) {
            log.error("关闭用户 {} SSE连接失败", userId, e);
            return AjaxResult.error("关闭SSE连接失败：" + e.getMessage());
        }
    }


    @PostMapping("/send/{userId}")
    @ResponseBody
    public AjaxResult sendTestMessage(@PathVariable String userId, @RequestBody String content) {
        try {
            SseEmitterUtils.sendMessage(userId, content);
            return AjaxResult.success("消息已推送");
        } catch (Exception e) {
            return AjaxResult.error("推送失败：" + e.getMessage());
        }
    }

    /**
     * 获取当前连接的用户数量
     */
    @GetMapping("/connected-count")
    @ResponseBody
    public AjaxResult getConnectedCount() {
        try {
            int count = sseEmitterUtils.getConnectedCount();
            return AjaxResult.success("当前连接数：" + count, count);
        } catch (Exception e) {
            return AjaxResult.error("获取连接数失败：" + e.getMessage());
        }
    }

    /**
     * 检查用户是否在线
     */
    @GetMapping("/is-online/{userId}")
    @ResponseBody
    public AjaxResult isUserOnline(@PathVariable String userId) {
        try {
            boolean online = sseEmitterUtils.isUserOnline(userId);
            return AjaxResult.success("用户在线状态", online);
        } catch (Exception e) {
            return AjaxResult.error("检查用户在线状态失败：" + e.getMessage());
        }
    }

    /**
     * 广播消息给所有连接的用户
     */
    @PostMapping("/broadcast")
    @ResponseBody
    public AjaxResult broadcastMessage(@RequestBody String content) {
        try {
            sseEmitterUtils.broadcastMessage(content);
            return AjaxResult.success("广播消息已发送");
        } catch (Exception e) {
            return AjaxResult.error("广播消息失败：" + e.getMessage());
        }
    }
}
