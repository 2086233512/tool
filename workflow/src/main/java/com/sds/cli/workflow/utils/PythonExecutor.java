package com.sds.cli.workflow.utils;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.Map;

/**
 * Python 脚本执行工具类
 * 
 * @author wyt
 */
public class PythonExecutor
{
    /**
     * 执行 Python 脚本
     * 
     * @param scriptPath Python 脚本路径
     * @param params 传递给脚本的参数
     * @return 执行结果
     */
    public static PythonExecutionResult executeScript(String scriptPath, Map<String, Object> params)
    {
        return executeScript(new String[]{"python", scriptPath}, params);
    }
    
    /**
     * 执行 Python 脚本（带命令参数）
     * 
     * @param command 命令数组，包含 python 命令、脚本路径和其他参数
     * @param params 传递给脚本的参数
     * @return 执行结果
     */
    public static PythonExecutionResult executeScript(String[] command, Map<String, Object> params)
    {
        PythonExecutionResult result = new PythonExecutionResult();
        ProcessBuilder processBuilder = null;
        
        try
        {
            // 构建命令
            processBuilder = new ProcessBuilder();
            
            // 设置命令
            processBuilder.command(command);
            
            // 设置Python环境变量，确保UTF-8编码
            Map<String, String> env = processBuilder.environment();
            env.put("PYTHONIOENCODING", "utf-8");
            env.put("PYTHONUNBUFFERED", "1");
            // 设置Windows控制台编码为UTF-8
            env.put("PYUTF8", "1");
            
            // 设置工作目录为automation-scripts目录（重要！）
            String scriptPath = command.length > 1 ? command[1] : "";
            if (scriptPath.contains("automation-scripts"))
            {
                int index = scriptPath.indexOf("automation-scripts");
                String workDir = scriptPath.substring(0, index + "automation-scripts".length());
                processBuilder.directory(new java.io.File(workDir));
                System.out.println("设置Python工作目录: " + workDir);
            }
            
            // 将参数转换为环境变量
            if (params != null && !params.isEmpty())
            {
                for (Map.Entry<String, Object> entry : params.entrySet())
                {
                    env.put("WF_PARAM_" + entry.getKey(), 
                            entry.getValue() != null ? entry.getValue().toString() : "");
                }
            }
            
            // 启动进程
            Process process = processBuilder.start();
            
            // 读取所有字节，然后尝试不同编码解码
            byte[] stdoutBytes = readAllBytes(process.getInputStream());
            byte[] stderrBytes = readAllBytes(process.getErrorStream());
            
            // Windows兼容：先用GBK解码（Windows控制台默认编码）
            String stdout = decodeWithFallback(stdoutBytes, "GBK", "UTF-8");
            String stderr = decodeWithFallback(stderrBytes, "GBK", "UTF-8");
            
            // 等待进程结束
            int exitCode = process.waitFor();
            
            result.setExitCode(exitCode);
            result.setStdout(stdout);
            result.setStderr(stderr);
            result.setSuccess(exitCode == 0);
            
            if (exitCode != 0)
            {
                result.setErrorMessage("Python 脚本执行失败，退出码: " + exitCode);
            }
        }
        catch (IOException e)
        {
            result.setSuccess(false);
            result.setErrorMessage("IO 错误: " + e.getMessage());
            result.setStderr(e.getMessage());
        }
        catch (InterruptedException e)
        {
            Thread.currentThread().interrupt();
            result.setSuccess(false);
            result.setErrorMessage("执行被中断: " + e.getMessage());
        }
        
        return result;
    }
    
    /**
     * 读取所有字节到内存
     */
    private static byte[] readAllBytes(java.io.InputStream inputStream) throws IOException
    {
        java.io.ByteArrayOutputStream buffer = new java.io.ByteArrayOutputStream();
        byte[] data = new byte[1024];
        int nRead;
        while ((nRead = inputStream.read(data, 0, data.length)) != -1)
        {
            buffer.write(data, 0, nRead);
        }
        return buffer.toByteArray();
    }
    
    /**
     * 用指定编码解码，失败则用备用编码
     */
    private static String decodeWithFallback(byte[] bytes, String firstEncoding, String fallbackEncoding)
    {
        try
        {
            return new String(bytes, firstEncoding);
        }
        catch (Exception e)
        {
            try
            {
                return new String(bytes, fallbackEncoding);
            }
            catch (Exception e2)
            {
                return new String(bytes);
            }
        }
    }
    
    /**
     * Python 执行结果封装类
     */
    public static class PythonExecutionResult
    {
        private boolean success;
        private int exitCode;
        private String stdout;
        private String stderr;
        private String errorMessage;
        
        public boolean isSuccess()
        {
            return success;
        }
        
        public void setSuccess(boolean success)
        {
            this.success = success;
        }
        
        public int getExitCode()
        {
            return exitCode;
        }
        
        public void setExitCode(int exitCode)
        {
            this.exitCode = exitCode;
        }
        
        public String getStdout()
        {
            return stdout;
        }
        
        public void setStdout(String stdout)
        {
            this.stdout = stdout;
        }
        
        public String getStderr()
        {
            return stderr;
        }
        
        public void setStderr(String stderr)
        {
            this.stderr = stderr;
        }
        
        public String getErrorMessage()
        {
            return errorMessage;
        }
        
        public void setErrorMessage(String errorMessage)
        {
            this.errorMessage = errorMessage;
        }
    }
}
