"""
Browser automation tool
Encapsulates Selenium to provide simple browser operation interface
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.remote.webelement import WebElement
from typing import Optional, List, Dict, Any
import time
import os
import tempfile
import subprocess
import re


def get_chrome_version():
    """Detect installed Chrome version"""
    try:
        # Windows: Read from registry or file version
        import winreg
        
        # Try to read from registry
        try:
            key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Google\Chrome\BLBeacon")
            version, _ = winreg.QueryValueEx(key, "version")
            winreg.CloseKey(key)
            return version
        except:
            pass
        
        # Try alternative registry location
        try:
            key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe")
            chrome_path, _ = winreg.QueryValueEx(key, "")
            winreg.CloseKey(key)
            
            # Get file version
            if os.path.exists(chrome_path):
                result = subprocess.run(
                    ['powershell', f'(Get-Item "{chrome_path}").VersionInfo.FileVersion'],
                    capture_output=True, text=True
                )
                if result.returncode == 0 and result.stdout.strip():
                    return result.stdout.strip()
        except:
            pass
        
        # Fallback: Use common path
        chrome_paths = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
            os.path.expanduser(r"~\AppData\Local\Google\Chrome\Application\chrome.exe")
        ]
        
        for path in chrome_paths:
            if os.path.exists(path):
                result = subprocess.run(
                    ['powershell', f'(Get-Item "{path}").VersionInfo.FileVersion'],
                    capture_output=True, text=True
                )
                if result.returncode == 0 and result.stdout.strip():
                    return result.stdout.strip()
        
        return None
    except Exception as e:
        print(f"Warning: Could not detect Chrome version: {e}")
        return None


class BrowserAuto:
    """浏览器自动化类"""

    def __init__(self, headless: bool = False, browser: str = "chrome"):
        """
        初始化浏览器

        Args:
            headless: 是否使用无头模式（不显示浏览器窗口）
            browser: 浏览器类型 (chrome, edge, firefox)
        """
        self.headless = headless
        self.browser = browser
        self.driver: Optional[webdriver.Chrome] = None
        self.options = self._get_browser_options()
        self.service = self._get_browser_service()

    def _get_browser_options(self):
        """获取浏览器选项"""
        if self.browser == "chrome":
            options = webdriver.ChromeOptions()
            if self.headless:
                options.add_argument('--headless')
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--start-maximized')
            options.add_argument('--disable-gpu')
            options.add_argument('--ignore-certificate-errors')
            return options
        # 可以扩展其他浏览器
        return webdriver.ChromeOptions()

    def _get_browser_service(self):
        """Get browser service with automatic Chrome version detection"""
        temp_dir = tempfile.gettempdir()
        wdm_cache_dir = os.path.join(temp_dir, "webdriver_manager")
        os.makedirs(wdm_cache_dir, exist_ok=True)
        
        # Set environment variables
        os.environ["WDM_LOCAL"] = "1"
        os.environ["WDM_CACHE"] = wdm_cache_dir
        
        try:
            # Auto-detect Chrome version and download matching chromedriver
            chrome_version = get_chrome_version()
            print(f"Detected Chrome version: {chrome_version}")
            
            if chrome_version:
                from webdriver_manager.chrome import ChromeDriverManager
                return Service(ChromeDriverManager(driver_version=chrome_version).install())
            else:
                # Fallback to default (latest)
                from webdriver_manager.chrome import ChromeDriverManager
                return Service(ChromeDriverManager().install())
        except Exception as e:
            print(f"Warning: Could not download chromedriver automatically: {e}")
            
            # 尝试使用本地已存在的 chromedriver
            local_paths = [
                # .wdm 目录下的 chromedriver（webdriver-manager下载的）
                os.path.join(os.path.dirname(os.path.abspath(__file__)), '.wdm', 'drivers', 'chromedriver', 'win64', '146.0.7680.165', 'chromedriver-win32', 'chromedriver.exe'),
                os.path.join(os.path.dirname(os.path.abspath(__file__)), '.wdm', 'drivers', 'chromedriver', 'win64', '*', 'chromedriver-win32', 'chromedriver.exe'),
                # 系统PATH中的 chromedriver
                'chromedriver.exe',
                # Chrome安装目录
                r'C:\Program Files\Google\Chrome\Application\chromedriver.exe',
                r'C:\Program Files (x86)\Google\Chrome\Application\chromedriver.exe',
            ]
            
            import glob
            for path in local_paths:
                if '*' in path:
                    matches = glob.glob(path)
                    if matches:
                        path = matches[0]
                
                if os.path.exists(path):
                    print(f"Using local chromedriver: {path}")
                    return Service(path)
            
            # 如果都找不到，抛出异常
            raise Exception(
                f"Could not find or download chromedriver. "
                f"Please install it manually or check your network connection."
            )

    def start(self) -> 'BrowserAuto':
        """启动浏览器"""
        try:
            if self.browser == "chrome":
                self.driver = webdriver.Chrome(service=self.service, options=self.options)
            self.driver.implicitly_wait(10)
            return self
        except Exception as e:
            print(f"启动浏览器失败: {e}")
            return self

    def quit(self):
        """关闭浏览器"""
        if self.driver:
            try:
                self.driver.quit()
            except:
                pass
            finally:
                self.driver = None

    def __enter__(self):
        """上下文管理器入口"""
        return self.start()

    def __exit__(self, exc_type, exc_val, exc_tb):
        """上下文管理器出口"""
        self.quit()

    def open(self, url: str):
        """打开网页"""
        if self.driver:
            self.driver.get(url)

    def get_title(self) -> str:
        """获取页面标题"""
        if self.driver:
            return self.driver.title
        return ""

    def get_url(self) -> str:
        """获取当前URL"""
        if self.driver:
            return self.driver.current_url
        return ""

    def find_element(self, by: str, value: str, timeout: Optional[int] = None) -> Optional[WebElement]:
        """
        查找单个元素

        Args:
            by: 查找方式 (id, name, class_name, tag_name, css_selector, xpath, link_text, partial_link_text)
            value: 查找值
            timeout: 显式等待时间

        Returns:
            WebElement 或 None
        """
        if not self.driver:
            return None

        by_map = {
            'id': By.ID,
            'name': By.NAME,
            'class_name': By.CLASS_NAME,
            'tag_name': By.TAG_NAME,
            'css_selector': By.CSS_SELECTOR,
            'xpath': By.XPATH,
            'link_text': By.LINK_TEXT,
            'partial_link_text': By.PARTIAL_LINK_TEXT,
        }

        by_type = by_map.get(by, By.CSS_SELECTOR)

        try:
            if timeout:
                wait = WebDriverWait(self.driver, timeout)
                return wait.until(EC.presence_of_element_located((by_type, value)))
            return self.driver.find_element(by_type, value)
        except:
            return None

    def find_elements(self, by: str, value: str) -> List[WebElement]:
        """查找多个元素"""
        if not self.driver:
            return []

        by_map = {
            'id': By.ID,
            'name': By.NAME,
            'class_name': By.CLASS_NAME,
            'tag_name': By.TAG_NAME,
            'css_selector': By.CSS_SELECTOR,
            'xpath': By.XPATH,
        }
        by_type = by_map.get(by, By.CSS_SELECTOR)
        return self.driver.find_elements(by_type, value)

    def click(self, by: str, value: str, timeout: Optional[int] = None) -> bool:
        """
        点击元素

        Args:
            by: 查找方式
            value: 查找值
            timeout: 等待时间

        Returns:
            是否点击成功
        """
        element = self.find_element(by, value, timeout)
        if element:
            try:
                element.click()
                return True
            except:
                return False
        return False

    def input_text(self, by: str, value: str, text: str, clear_first: bool = True) -> bool:
        """
        输入文本

        Args:
            by: 查找方式
            value: 查找值
            text: 要输入的文本
            clear_first: 是否先清空

        Returns:
            是否输入成功
        """
        element = self.find_element(by, value)
        if element:
            try:
                if clear_first:
                    element.clear()
                element.send_keys(text)
                return True
            except:
                return False
        return False

    def get_text(self, by: str, value: str) -> Optional[str]:
        """获取元素文本"""
        element = self.find_element(by, value)
        return element.text if element else None

    def get_attribute(self, by: str, value: str, attribute: str) -> Optional[str]:
        """获取元素属性"""
        element = self.find_element(by, value)
        return element.get_attribute(attribute) if element else None

    def wait_for_element(self, by: str, value: str, timeout: int = 10) -> Optional[WebElement]:
        """等待元素出现"""
        return self.find_element(by, value, timeout)

    def wait_for_clickable(self, by: str, value: str, timeout: int = 10) -> Optional[WebElement]:
        """等待元素可点击"""
        if not self.driver:
            return None

        by_map = {
            'id': By.ID,
            'name': By.NAME,
            'class_name': By.CLASS_NAME,
            'css_selector': By.CSS_SELECTOR,
            'xpath': By.XPATH,
        }
        by_type = by_map.get(by, By.CSS_SELECTOR)

        try:
            wait = WebDriverWait(self.driver, timeout)
            return wait.until(EC.element_to_be_clickable((by_type, value)))
        except:
            return None

    def scroll_to(self, x: int, y: int):
        """滚动到指定位置"""
        if self.driver:
            self.driver.execute_script(f"window.scrollTo({x}, {y});")

    def scroll_to_element(self, by: str, value: str):
        """滚动到元素"""
        element = self.find_element(by, value)
        if element and self.driver:
            self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def execute_script(self, script: str, *args):
        """执行JavaScript"""
        if self.driver:
            return self.driver.execute_script(script, *args)
        return None

    def screenshot(self, filename: str):
        """页面截图"""
        if self.driver:
            self.driver.save_screenshot(filename)

    def get_cookies(self) -> List[Dict[str, Any]]:
        """获取所有Cookie"""
        if self.driver:
            return self.driver.get_cookies()
        return []

    def add_cookie(self, cookie: Dict[str, Any]):
        """添加Cookie"""
        if self.driver:
            self.driver.add_cookie(cookie)

    def refresh(self):
        """刷新页面"""
        if self.driver:
            self.driver.refresh()

    def back(self):
        """后退"""
        if self.driver:
            self.driver.back()

    def forward(self):
        """前进"""
        if self.driver:
            self.driver.forward()

    # ===== 常用网站快捷操作 =====

    def search_baidu(self, keyword: str) -> bool:
        """
        百度搜索

        Args:
            keyword: 搜索关键词

        Returns:
            是否搜索成功
        """
        if not self.driver:
            return False

        try:
            self.open("https://www.baidu.com")
            time.sleep(2)

            # 输入关键词
            if self.input_text("id", "kw", keyword):
                # 点击搜索按钮
                if self.click("id", "su"):
                    time.sleep(2)
                    return True
        except Exception as e:
            print(f"百度搜索失败: {e}")
        return False

    def get_baidu_results(self, limit: int = 10) -> List[Dict[str, str]]:
        """
        获取百度搜索结果

        Args:
            limit: 返回结果数量

        Returns:
            结果列表，每项包含title和url
        """
        results = []
        if not self.driver:
            return results

        try:
            elements = self.find_elements("css_selector", "h3.t")
            
            for element in elements[:limit]:
                try:
                    title = element.text
                    link = element.find_element(By.TAG_NAME, "a").get_attribute("href")
                    results.append({"title": title, "url": link})
                except:
                    continue
        except Exception as e:
            print(f"获取搜索结果失败: {e}")

        return results

    def login(self, url: str, username: str, password: str,
              username_selector: str, password_selector: str,
              submit_selector: str, by: str = "id") -> bool:
        """
        通用登录方法

        Args:
            url: 登录页面URL
            username: 用户名
            password: 密码
            username_selector: 用户名输入框选择器
            password_selector: 密码输入框选择器
            submit_selector: 提交按钮选择器
            by: 选择器类型

        Returns:
            是否登录成功
        """
        if not self.driver:
            return False

        try:
            self.open(url)
            time.sleep(1)

            # 输入用户名
            if not self.input_text(by, username_selector, username):
                return False

            # 输入密码
            if not self.input_text(by, password_selector, password):
                return False

            # 点击登录
            return self.click(by, submit_selector)
        except Exception as e:
            print(f"登录失败: {e}")
            return False


# 便捷函数
def search(keyword: str, engine: str = "baidu") -> List[Dict[str, str]]:
    """
    快速搜索函数

    Args:
        keyword: 搜索关键词
        engine: 搜索引擎 (baidu)

    Returns:
        搜索结果列表
    """
    with BrowserAuto() as browser:
        if engine == "baidu":
            browser.search_baidu(keyword)
            return browser.get_baidu_results()
        return []


def fetch_page(url: str, wait_time: float = 2) -> str:
    """
    获取页面内容

    Args:
        url: 页面URL
        wait_time: 等待时间

    Returns:
        页面标题
    """
    with BrowserAuto() as browser:
        browser.open(url)
        time.sleep(wait_time)
        return browser.get_title()


if __name__ == "__main__":
    print("浏览器自动化工具演示")
    print("=" * 40)

    print("\n示例1: 百度搜索")
    print("-" * 40)
    print("""
with BrowserAuto() as browser:
    browser.open("https://www.baidu.com")
    browser.input_text("id", "kw", "Python教程")
    browser.click("id", "su")
    results = browser.get_baidu_results()
    for r in results[:3]:
        print(r['title'])
""")

    print("\n示例2: 手动管理浏览器")
    print("-" * 40)
    print("""
browser = BrowserAuto()
browser.start()
browser.open("https://www.example.com")
title = browser.get_title()
print(f"页面标题: {title}")
browser.quit()
""")
