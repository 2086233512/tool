package com.sds.cli.component.message.util;

import com.sds.cli.common.utils.DateUtils;
import com.sds.cli.common.utils.SecurityUtils;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Component;
import org.springframework.web.servlet.mvc.method.annotation.SseEmitter;

import java.io.IOException;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.Executors;
import java.util.concurrent.ScheduledExecutorService;
import java.util.concurrent.TimeUnit;

/**
 * SSE 连接管理工具类
 */
@Component
public class SseEmitterUtils {

    private static final Logger log = LoggerFactory.getLogger(SseEmitterUtils.class);

    // 心跳间隔（毫秒）
    private static final long HEARTBEAT_INTERVAL = 25000; // 25秒心跳

    // 设置一个较大的超时时间，但通过心跳保持连接
    private static final long SSE_EMITTER_TIMEOUT = 30 * 60 * 1000L; // 30分钟

    // 使用 ConcurrentHashMap 存储用户连接（线程安全）
    private static final Map<String, SseEmitter> emitterMap = new ConcurrentHashMap<>();


    // 定时任务执行器
    private final ScheduledExecutorService heartbeatScheduler = Executors.newScheduledThreadPool(1);

    public SseEmitterUtils() {
        // 启动心跳任务
        startHeartbeatTask();
    }

    /**
     * 开始心跳任务
     */
    private void startHeartbeatTask() {
        heartbeatScheduler.scheduleAtFixedRate(this::sendHeartbeat, 0, HEARTBEAT_INTERVAL, TimeUnit.MILLISECONDS);
    }

    /**
     * 发送心跳消息
     */
    private void sendHeartbeat() {
        for (Map.Entry<String, SseEmitter> entry : emitterMap.entrySet()) {
            try {
                SseEmitter emitter = entry.getValue();
                // 发送心跳消息，保持连接活跃
                emitter.send(SseEmitter.event()
                        .name("heartbeat")
                        .data(DateUtils.getTime()));
            } catch (Exception e) {
                log.debug("发送心跳失败，关闭连接: {}", entry.getKey());
                closeConnection(entry.getKey());
            }
        }
    }

    /**
     * 创建并返回 SseEmitter
     */
    public static SseEmitter connect(String userId) {
        try {
            // 1. 创建 SseEmitter，设置超时时间（30秒）
            SseEmitter emitter = new SseEmitter(SSE_EMITTER_TIMEOUT);

            // 2. 将连接存入 map
            emitterMap.put(userId, emitter);

            // 3. 注册事件监听器
            registerCallbacks(userId, emitter);

            // 发送初始连接确认消息
            emitter.send(SseEmitter.event()
                    .name("connect")
                    .data("用户建立SSE连接成功 " + userId));

            log.info("用户 {} 建立SSE连接成功", userId);

            return emitter;
        } catch (Exception e) {
            throw new RuntimeException("创建SSE连接失败", e);
        }
    }

    /**
     * 推送消息给指定用户
     */
    public static void sendMessage(String userId, String message) {
        if (userId == null || userId.isEmpty()){
            userId = String.valueOf(SecurityUtils.getUserId());
        }
        SseEmitter emitter = emitterMap.get(userId);
        if (emitter != null && !emitter.toString().isEmpty()) {
            try {
                emitter.send(SseEmitter.event().data(message));
                log.debug("向用户 {} 推送消息: {}", userId, message);
            } catch (Exception e) {

                logError("推送消息失败: " + userId, e);
                closeConnection(userId);
            }
        } else {
            log.warn("用户 {} 不在线，无法推送消息", userId);
        }
    }

    /**
     * 推送命名事件给指定用户
     */
    public void sendEvent(String userId, String eventName, String data) {
        SseEmitter emitter = emitterMap.get(userId);
        if (emitter != null) {
            try {
                emitter.send(SseEmitter.event()
                        .name(eventName)
                        .data(data));
                log.debug("向用户 {} 推送事件 {}: {}", userId, eventName, data);
            } catch (Exception e) {
                logError("推送事件失败: " + userId, e);
                closeConnection(userId);
            }
        } else {
            log.warn("用户 {} 不在线，无法推送事件", userId);
        }
    }


    /**
     * 关闭连接
     */
    private static void closeConnection(String userId) {
        SseEmitter emitter = emitterMap.remove(userId);
        if (emitter != null) {
            try {
                emitter.complete();
            } catch (Exception e) {
                log.warn("关闭SSE连接时发生异常: {}", userId, e);
            }
            log.info("关闭用户 {} 的SSE连接", userId);
        }
    }

    /**
     * 外部调用关闭用户连接的公共方法
     */
    public void closeUserConnection(String userId) {
        closeConnection(userId);
        logInfo("用户主动关闭连接: " + userId);
    }


    /**
     * 检查用户是否在线
     */
    public boolean isUserOnline(String userId) {
        SseEmitter emitter = emitterMap.get(userId);
        return emitter != null;
    }

    /**
     * 获取当前连接数
     */
    public int getConnectedCount() {
        return emitterMap.size();
    }

    /**
     * 广播消息给所有连接的用户
     */
    public void broadcastMessage(String message) {
        for (Map.Entry<String, SseEmitter> entry : emitterMap.entrySet()) {
            try {
                entry.getValue().send(SseEmitter.event().data(message));
            } catch (IOException e) {
                log.error("广播消息失败: " + entry.getKey(), e);
                closeConnection(entry.getKey());
            }
        }
    }

    /**
     * 广播命名事件给所有连接的用户
     */
    public void broadcastEvent(String eventName, String data) {
        for (Map.Entry<String, SseEmitter> entry : emitterMap.entrySet()) {
            try {
                entry.getValue().send(SseEmitter.event()
                        .name(eventName)
                        .data(data));
            } catch (IOException e) {
                log.error("广播事件失败: " + entry.getKey(), e);
                closeConnection(entry.getKey());
            }
        }
    }

    /**
     * 注册回调事件
     */
    private static void registerCallbacks(String userId, SseEmitter emitter) {
        // 连接关闭时移除连接
        emitter.onCompletion(() -> {
            closeConnection(userId);
            logInfo("SSE连接关闭: " + userId);
        });

        // 发生错误时移除连接
        emitter.onError((throwable) -> {
            logError("SSE连接出错: " + userId, throwable);
            closeConnection(userId);
        });

        // 连接超时时移除连接
        emitter.onTimeout(() -> {
            closeConnection(userId);
            logInfo("SSE连接超时: " + userId);
        });
    }

    /**
     * 日志输出（简化版）
     */
    private static void logInfo(String msg) {
        log.info("[SSE] {}", msg);
    }

    private static void logError(String msg, Throwable e) {
        log.error("[SSE] {}", msg, e);
    }


}
