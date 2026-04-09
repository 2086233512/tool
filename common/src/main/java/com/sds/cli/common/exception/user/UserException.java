package com.sds.cli.common.exception.user;

import com.sds.cli.common.exception.base.BaseException;

/**
 * 用户信息异常类
 * 
 * @author sds
 */
public class UserException extends BaseException
{
    private static final long serialVersionUID = 1L;

    public UserException(String code, Object[] args)
    {
        super("user", code, args, null);
    }
}
