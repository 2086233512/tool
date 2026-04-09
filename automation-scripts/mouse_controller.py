"""
鼠标键盘控制器
功能：封装 PyAutoGUI 提供简洁的鼠标键盘操作接口
"""
import pyautogui
import time
from typing import Tuple, Optional


class MouseController:
    """鼠标键盘控制器类"""

    def __init__(self, pause: float = 0.1, failsafe: bool = True):
        """
        初始化控制器

        Args:
            pause: 操作间隔时间（秒）
            failsafe: 是否启用安全模式（鼠标移到屏幕左上角停止）
        """
        pyautogui.PAUSE = pause
        pyautogui.FAILSAFE = failsafe
        self.screen_width, self.screen_height = pyautogui.size()

    def get_screen_size(self) -> Tuple[int, int]:
        """获取屏幕尺寸"""
        return self.screen_width, self.screen_height

    def get_position(self) -> Tuple[int, int]:
        """获取当前鼠标位置"""
        return pyautogui.position()

    def move_to(self, x: int, y: int, duration: float = 0.5):
        """
        移动鼠标到指定位置

        Args:
            x: 目标X坐标
            y: 目标Y坐标
            duration: 移动持续时间
        """
        pyautogui.moveTo(x, y, duration=duration)

    def move_rel(self, x_offset: int, y_offset: int, duration: float = 0.5):
        """
        相对移动鼠标

        Args:
            x_offset: X轴偏移量
            y_offset: Y轴偏移量
            duration: 移动持续时间
        """
        pyautogui.moveRel(x_offset, y_offset, duration=duration)

    def click(self, x: Optional[int] = None, y: Optional[int] = None, button: str = "left"):
        """
        鼠标点击

        Args:
            x: 点击位置X坐标，None表示当前位置
            y: 点击位置Y坐标，None表示当前位置
            button: 鼠标按钮 (left/right/middle)
        """
        pyautogui.click(x, y, button=button)

    def double_click(self, x: Optional[int] = None, y: Optional[int] = None):
        """双击鼠标"""
        pyautogui.doubleClick(x, y)

    def right_click(self, x: Optional[int] = None, y: Optional[int] = None):
        """右键点击"""
        pyautogui.rightClick(x, y)

    def drag_to(self, x: int, y: int, duration: float = 0.5, button: str = "left"):
        """拖拽到指定位置"""
        pyautogui.dragTo(x, y, duration=duration, button=button)

    def drag_rel(self, x_offset: int, y_offset: int, duration: float = 0.5, button: str = "left"):
        """相对拖拽"""
        pyautogui.dragRel(x_offset, y_offset, duration=duration, button=button)

    def scroll(self, amount: int, x: Optional[int] = None, y: Optional[int] = None):
        """
        滚轮滚动

        Args:
            amount: 滚动量，正数向上，负数向下
            x: 滚动位置X坐标
            y: 滚动位置Y坐标
        """
        pyautogui.scroll(amount, x, y)

    def typewrite(self, text: str, interval: float = 0.01):
        """
        输入文字

        Args:
            text: 要输入的文字
            interval: 每个字符间隔时间
        """
        pyautogui.typewrite(text, interval=interval)

    def press(self, key: str):
        """
        按下单个键

        Args:
            key: 键名，如 'enter', 'esc', 'tab' 等
        """
        pyautogui.press(key)

    def hotkey(self, *keys: str):
        """
        按下组合键

        Args:
            *keys: 要按下的键，如 'ctrl', 'c'
        """
        pyautogui.hotkey(*keys)

    def screenshot(self, filename: Optional[str] = None, region: Optional[Tuple[int, int, int, int]] = None):
        """
        截图

        Args:
            filename: 保存文件名，None则返回图像对象
            region: 截图区域 (left, top, width, height)

        Returns:
            PIL.Image 对象（如果filename为None）
        """
        if region:
            screenshot = pyautogui.screenshot(region=region)
        else:
            screenshot = pyautogui.screenshot()

        if filename:
            screenshot.save(filename)
            return filename
        return screenshot

    def locate_on_screen(self, image_path: str, confidence: float = 0.9) -> Optional[Tuple[int, int, int, int]]:
        """
        在屏幕上查找图像位置

        Args:
            image_path: 要查找的图像路径
            confidence: 匹配置信度（0-1）

        Returns:
            找到的位置 (left, top, width, height)，未找到返回None
        """
        try:
            return pyautogui.locateOnScreen(image_path, confidence=confidence)
        except:
            return None

    def click_image(self, image_path: str, confidence: float = 0.9) -> bool:
        """
        点击屏幕上的图像

        Args:
            image_path: 要点击的图像路径
            confidence: 匹配置信度

        Returns:
            是否点击成功
        """
        location = self.locate_on_screen(image_path, confidence)
        if location:
            center = pyautogui.center(location)
            self.click(center.x, center.y)
            return True
        return False

    def wait_and_click(self, image_path: str, timeout: float = 10, confidence: float = 0.9) -> bool:
        """
        等待图像出现并点击

        Args:
            image_path: 要等待的图像路径
            timeout: 超时时间（秒）
            confidence: 匹配置信度

        Returns:
            是否成功点击
        """
        start_time = time.time()
        while time.time() - start_time < timeout:
            if self.click_image(image_path, confidence):
                return True
            time.sleep(0.5)
        return False

    def open_application(self, app_name: str, wait_time: float = 2):
        """
        打开应用程序

        Args:
            app_name: 应用程序名称，如 'notepad', 'calc', 'chrome'
            wait_time: 等待应用启动时间
        """
        self.hotkey('win', 'r')
        time.sleep(0.3)
        self.typewrite(app_name)
        self.press('enter')
        time.sleep(wait_time)


# 便捷函数（无需实例化直接使用）
def click(x: int, y: int, button: str = "left"):
    """点击指定位置"""
    controller = MouseController()
    controller.click(x, y, button)


def typewrite(text: str, interval: float = 0.01):
    """输入文字"""
    controller = MouseController()
    controller.typewrite(text, interval)


def hotkey(*keys: str):
    """按下组合键"""
    controller = MouseController()
    controller.hotkey(*keys)


def screenshot(filename: Optional[str] = None):
    """截图"""
    controller = MouseController()
    return controller.screenshot(filename)


def open_app(app_name: str, wait_time: float = 2):
    """打开应用"""
    controller = MouseController()
    controller.open_application(app_name, wait_time)


if __name__ == "__main__":
    # 演示用法
    print("鼠标控制器演示")
    print("=" * 40)

    controller = MouseController()

    # 显示屏幕信息
    width, height = controller.get_screen_size()
    print(f"屏幕尺寸: {width} x {height}")

    x, y = controller.get_position()
    print(f"当前鼠标位置: ({x}, {y})")

    print("\n可用的方法:")
    print("- move_to(x, y): 移动到指定位置")
    print("- click(x, y): 点击")
    print("- typewrite(text): 输入文字")
    print("- hotkey('ctrl', 'c'): 组合键")
    print("- screenshot('img.png'): 截图")
    print("- open_app('notepad'): 打开应用")
