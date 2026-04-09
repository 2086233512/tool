"""
浏览器自动化示例
使用 Selenium 控制浏览器
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time


def create_driver(headless=False):
    """创建浏览器驱动"""
    options = webdriver.ChromeOptions()
    
    if headless:
        options.add_argument('--headless')  # 无头模式
    
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--start-maximized')  # 最大化窗口
    
    # 自动下载并管理 ChromeDriver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    
    return driver


def demo_baidu_search():
    """演示：百度搜索"""
    print("=== 百度搜索演示 ===")
    
    driver = create_driver()
    
    try:
        # 打开百度
        driver.get("https://www.baidu.com")
        print("已打开百度")
        
        # 等待搜索框加载
        wait = WebDriverWait(driver, 10)
        search_box = wait.until(
            EC.presence_of_element_located((By.ID, "kw"))
        )
        
        # 输入搜索内容
        search_query = "Python 自动化教程"
        search_box.send_keys(search_query)
        print(f"已输入搜索词: {search_query}")
        
        # 点击搜索按钮
        search_button = driver.find_element(By.ID, "su")
        search_button.click()
        print("已点击搜索")
        
        # 等待结果加载
        time.sleep(3)
        
        # 获取搜索结果标题
        results = driver.find_elements(By.CSS_SELECTOR, "h3.t")
        print(f"\n找到 {len(results)} 个搜索结果:")
        
        for i, result in enumerate(results[:5], 1):
            try:
                title = result.text
                link = result.find_element(By.TAG_NAME, "a").get_attribute("href")
                print(f"{i}. {title}")
                print(f"   链接: {link}\n")
            except:
                continue
        
        print("按 Enter 键关闭浏览器...")
        input()
        
    finally:
        driver.quit()


def demo_auto_login():
    """演示：自动登录（示例代码，需要替换为真实网站）"""
    print("=== 自动登录演示 ===")
    print("注意：这是一个示例框架，需要替换为真实的登录页面")
    
    driver = create_driver()
    
    try:
        # 打开登录页面（请替换为真实的登录URL）
        # driver.get("https://example.com/login")
        
        # 示例代码：
        # username_input = driver.find_element(By.ID, "username")
        # password_input = driver.find_element(By.ID, "password")
        # login_button = driver.find_element(By.ID, "login-btn")
        # 
        # username_input.send_keys("your_username")
        # password_input.send_keys("your_password")
        # login_button.click()
        
        print("自动登录示例代码已准备")
        print("请根据实际网站修改选择器和凭证")
        
    finally:
        driver.quit()


def demo_data_extraction():
    """演示：数据抓取"""
    print("=== 数据抓取演示 ===")
    
    driver = create_driver()
    
    try:
        # 示例：抓取新闻标题（以新浪新闻为例）
        driver.get("https://news.sina.com.cn/")
        print("已打开新浪新闻")
        
        time.sleep(3)
        
        # 获取新闻标题
        news_items = driver.find_elements(By.CSS_SELECTOR, "a")
        
        print("\n抓取到的新闻标题（前10条）:")
        count = 0
        for item in news_items:
            try:
                title = item.text.strip()
                if title and len(title) > 10 and count < 10:
                    print(f"{count + 1}. {title}")
                    count += 1
            except:
                continue
        
        print("\n按 Enter 键关闭浏览器...")
        input()
        
    finally:
        driver.quit()


def demo_form_filling():
    """演示：自动填写表单"""
    print("=== 表单自动填写演示 ===")
    
    driver = create_driver()
    
    try:
        # 使用一个测试表单网站
        driver.get("https://httpbin.org/forms/post")
        print("已打开测试表单页面")
        
        time.sleep(2)
        
        # 填写表单字段
        try:
            # 根据实际页面元素填写
            # 这里只是示例结构
            
            # 填写文本字段
            # text_field = driver.find_element(By.NAME, "custname")
            # text_field.send_keys("张三")
            
            # 选择下拉菜单
            # select = Select(driver.find_element(By.NAME, "size"))
            # select.select_by_visible_text("large")
            
            # 点击单选按钮
            # radio = driver.find_element(By.CSS_SELECTOR, "input[type='radio'][value='1']")
            # radio.click()
            
            # 勾选复选框
            # checkbox = driver.find_element(By.CSS_SELECTOR, "input[type='checkbox'][value='topping']")
            # checkbox.click()
            
            # 点击提交
            # submit_button = driver.find_element(By.CSS_SELECTOR, "input[type='submit']")
            # submit_button.click()
            
            print("表单填写示例代码已准备")
            print("请根据实际表单修改元素选择器和数据")
            
        except Exception as e:
            print(f"表单操作出错: {e}")
        
        print("\n按 Enter 键关闭浏览器...")
        input()
        
    finally:
        driver.quit()


def demo_screenshot_full_page():
    """演示：网页截图"""
    print("=== 网页截图演示 ===")
    
    driver = create_driver()
    
    try:
        url = input("请输入要截图的网址 (默认: https://www.baidu.com): ").strip()
        if not url:
            url = "https://www.baidu.com"
        
        driver.get(url)
        print(f"已打开: {url}")
        
        time.sleep(3)
        
        # 截图
        filename = f"webpage_{int(time.time())}.png"
        driver.save_screenshot(filename)
        print(f"已保存截图: {filename}")
        
    finally:
        driver.quit()


if __name__ == "__main__":
    print("=" * 50)
    print("浏览器自动化演示")
    print("=" * 50)
    
    print("\n请选择要演示的功能：")
    print("1. 百度搜索")
    print("2. 自动登录框架")
    print("3. 数据抓取")
    print("4. 表单自动填写")
    print("5. 网页截图")
    print("0. 退出")
    
    choice = input("\n请输入选项 (0-5): ").strip()
    
    if choice == "1":
        demo_baidu_search()
    elif choice == "2":
        demo_auto_login()
    elif choice == "3":
        demo_data_extraction()
    elif choice == "4":
        demo_form_filling()
    elif choice == "5":
        demo_screenshot_full_page()
    else:
        print("退出程序")
