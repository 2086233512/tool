package com.sds.cli.common.config;

import com.sds.cli.common.utils.StringUtils;
import lombok.Data;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.context.annotation.PropertySource;
import org.springframework.stereotype.Component;

import java.text.ParseException;
import java.text.SimpleDateFormat;
import java.util.Calendar;
import java.util.Date;
import java.util.Locale;
import java.util.TimeZone;

@Component
@ConfigurationProperties(prefix = "trial")
@PropertySource(value = "classpath:trial-config.properties", ignoreResourceNotFound = true)
@Data
public class TrialConfig {

    private static final SimpleDateFormat STANDARD_FORMAT = new SimpleDateFormat("yyyy-MM-dd HH:mm:ss");
    private static final SimpleDateFormat TOSTRING_FORMAT = new SimpleDateFormat("EEE MMM dd HH:mm:ss zzz yyyy", Locale.ENGLISH);

    static {
        // 明确设置为中国标准时间，避免时区转换错误
        STANDARD_FORMAT.setTimeZone(TimeZone.getTimeZone("Asia/Shanghai"));
        TOSTRING_FORMAT.setTimeZone(TimeZone.getTimeZone("Asia/Shanghai"));
    }


    private boolean enabled;
    private String startTime; // 格式：yyyy-MM-dd HH:mm:ss
    private int duration;


    public boolean isExpired() {
        if (!enabled || StringUtils.isEmpty(startTime)) {
            return false;
        }
        try {
            Date startDate;
            // 先尝试标准格式解析
            try {
                startDate = STANDARD_FORMAT.parse(startTime);
            } catch (ParseException e1) {
                // 标准格式失败，尝试解析 Date.toString() 格式
                startDate = TOSTRING_FORMAT.parse(startTime);
            }
            //计算试用过期时间
            Calendar calendar = Calendar.getInstance();
            calendar.setTime(startDate);
            calendar.add(Calendar.DAY_OF_YEAR, duration);
            Date expireDate = calendar.getTime();
            return new Date().after(expireDate);
        } catch (ParseException e) { // 精准捕获解析异常，而非所有Exception
            return false;
        }
    }
}
