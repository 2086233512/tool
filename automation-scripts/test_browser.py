"""
浏览器测试脚本
功能：测试浏览器是否正常启动并显示
"""
from browser_auto import BrowserAuto
import time

def test_browser():
    print("测试浏览器启动...")
    
    # 创建浏览器实例（非无头模式）
    browser = BrowserAuto(headless=False)
    browser.start()
    
    if browser.driver:
        print("✅ 浏览器启动成功！")
        
        # 打开百度
        browser.open("https://www.baidu.com")
        time.sleep(3)  # 等待页面加载
        print(f"✅ 已打开百度，页面标题: {browser.get_title()}")
        
        # 等待用户查看
        print("浏览器已打开，请查看。按回车键关闭...")
        input()
        
        # 关闭浏览器
        browser.quit()
        print("✅ 浏览器已关闭")
    else:
        print("❌ 浏览器启动失败")

if __name__ == "__main__":
    test_browser()
