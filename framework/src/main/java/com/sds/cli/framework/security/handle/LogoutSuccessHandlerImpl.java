package com.sds.cli.framework.security.handle;

import java.io.IOException;

import com.sds.cli.framework.manager.AsyncManager;
import com.sds.cli.framework.manager.factory.AsyncFactory;
import com.sds.cli.framework.web.service.TokenService;
import jakarta.servlet.ServletException;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.context.annotation.Configuration;
import org.springframework.security.core.Authentication;
import org.springframework.security.web.authentication.logout.LogoutSuccessHandler;
import com.alibaba.fastjson2.JSON;
import com.sds.cli.common.constant.Constants;
import com.sds.cli.common.core.domain.AjaxResult;
import com.sds.cli.common.core.domain.model.LoginUser;
import com.sds.cli.common.utils.MessageUtils;
import com.sds.cli.common.utils.ServletUtils;
import com.sds.cli.common.utils.StringUtils;

/**
 * 自定义退出处理类 返回成功
 * 
 * @author sds
 */
@Configuration
public class LogoutSuccessHandlerImpl implements LogoutSuccessHandler
{
    @Autowired
    private TokenService tokenService;

    /**
     * 退出处理
     * 
     * @return
     */
    @Override
    public void onLogoutSuccess(HttpServletRequest request, HttpServletResponse response, Authentication authentication)
            throws IOException, ServletException
    {
        LoginUser loginUser = tokenService.getLoginUser(request);
        if (StringUtils.isNotNull(loginUser))
        {
            String userName = loginUser.getUsername();
            // 删除用户缓存记录
            tokenService.delLoginUser(loginUser.getToken());
            // 记录用户退出日志
            AsyncManager.me().execute(AsyncFactory.recordLogininfor(userName, Constants.LOGOUT, MessageUtils.message("user.logout.success")));
        }
        ServletUtils.renderString(response, JSON.toJSONString(AjaxResult.success(MessageUtils.message("user.logout.success"))));
    }
}
