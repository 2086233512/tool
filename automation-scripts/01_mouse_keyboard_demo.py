"""
PyAutoGUI 鼠标键盘自动化示例
功能：演示如何控制鼠标和键盘操作
"""
import pyautogui
import time

# 安全设置：鼠标移到屏幕角落会触发异常停止
pyautogui.FAILSAFE = True

# 设置操作间隔（秒）
pyautogui.PAUSE = 0.5


def get_screen_info():
    """获取屏幕信息"""
    width, height = pyautogui.size()
    print(f"屏幕分辨率: {width} x {height}")
    return width, height


def get_mouse_position():
    """获取当前鼠标位置"""
    x, y = pyautogui.position()
    print(f"当前鼠标位置: ({x}, {y})")
    return x, y


def demo_mouse_operations():
    """演示鼠标操作"""
    print("\n=== 鼠标操作演示 ===")
    print("3秒后开始演示，请将鼠标移到你想要的位置...")
    time.sleep(3)
    
    # 获取当前位置
    current_x, current_y = get_mouse_position()
    
    # 1. 移动鼠标到指定位置
    print("1. 移动鼠标到屏幕中心")
    screen_w, screen_h = get_screen_info()
    center_x, center_y = screen_w // 2, screen_h // 2
    pyautogui.moveTo(center_x, center_y, duration=1)
    
    # 2. 相对移动
    print("2. 相对移动鼠标（向右100，向下100）")
    pyautogui.moveRel(100, 100, duration=0.5)
    
    # 3. 点击操作
    print("3. 鼠标点击演示")
    pyautogui.click()  # 单击
    time.sleep(0.5)
    pyautogui.doubleClick()  # 双击
    time.sleep(0.5)
    pyautogui.rightClick()  # 右键
    
    # 4. 拖拽
    print("4. 拖拽演示")
    pyautogui.moveTo(center_x, center_y, duration=0.5)
    pyautogui.dragRel(200, 0, duration=1)
    
    # 5. 滚动
    print("5. 滚轮滚动")
    pyautogui.scroll(500)  # 向上滚动
    time.sleep(0.5)
    pyautogui.scroll(-500)  # 向下滚动
    
    print("鼠标操作演示完成！")


def demo_keyboard_operations():
    """演示键盘操作"""
    print("\n=== 键盘操作演示 ===")
    print("3秒后开始，请确保有文本输入框...")
    time.sleep(3)
    
    # 1. 输入文字
    print("1. 输入文字")
    pyautogui.typewrite("Hello, 这是自动输入的文字！", interval=0.1)
    time.sleep(1)
    
    # 2. 按特定键
    print("2. 按回车键")
    pyautogui.press('enter')
    time.sleep(0.5)
    
    # 3. 组合键
    print("3. 组合键：Ctrl+A (全选)")
    pyautogui.hotkey('ctrl', 'a')
    time.sleep(0.5)
    
    print("4. 组合键：Ctrl+C (复制)")
    pyautogui.hotkey('ctrl', 'c')
    time.sleep(0.5)
    
    print("5. 组合键：Ctrl+V (粘贴)")
    pyautogui.hotkey('ctrl', 'v')
    
    print("键盘操作演示完成！")


def demo_screenshot():
    """演示截图功能"""
    print("\n=== 截图演示 ===")
    
    # 全屏截图
    screenshot = pyautogui.screenshot()
    screenshot.save('screenshot_full.png')
    print("已保存全屏截图: screenshot_full.png")
    
    # 区域截图
    region_screenshot = pyautogui.screenshot(region=(0, 0, 300, 400))
    region_screenshot.save('screenshot_region.png')
    print("已保存区域截图: screenshot_region.png")


def demo_image_recognition():
    """演示图像识别（需要提前准备图片）"""
    print("\n=== 图像识别演示 ===")
    print("注意：此功能需要提前截取目标图片保存为 target.png")
    print("演示如何找到屏幕上的图像并点击")
    
    try:
        # 在屏幕上查找图像位置
        location = pyautogui.locateOnScreen('target.png', confidence=0.9)
        if location:
            print(f"找到图像位置: {location}")
            center = pyautogui.center(location)
            pyautogui.click(center)
            print(f"已点击图像中心: {center}")
        else:
            print("未找到图像")
    except Exception as e:
        print(f"图像识别出错: {e}")


def practical_example_open_notepad():
    """实用示例：打开记事本并输入内容"""
    print("\n=== 实用示例：打开记事本 ===")
    
    # 按Win+R打开运行
    pyautogui.hotkey('win', 'r')
    time.sleep(0.5)
    
    # 输入notepad
    pyautogui.typewrite('notepad', interval=0.05)
    time.sleep(0.5)
    
    # 按回车打开
    pyautogui.press('enter')
    time.sleep(1)
    
    # 输入内容
    pyautogui.typewrite("""这是一个自动化的示例！
当前时间: """ + time.strftime("%Y-%m-%d %H:%M:%S"), interval=0.01)
    
    print("记事本已打开并输入内容！")


if __name__ == "__main__":
    print("=" * 50)
    print("PyAutoGUI 自动化演示脚本")
    print("=" * 50)
    print("\n安全提示：")
    print("- 将鼠标快速移到屏幕左上角可紧急停止")
    print("- 每个操作之间有0.5秒间隔")
    print("- 运行前请确保没有重要操作正在进行")
    
    # 获取屏幕信息
    get_screen_info()
    
    # 选择要演示的功能
    print("\n请选择要演示的功能：")
    print("1. 鼠标操作演示")
    print("2. 键盘操作演示")
    print("3. 截图演示")
    print("4. 图像识别演示（需要target.png）")
    print("5. 实用示例：打开记事本")
    print("6. 全部演示")
    print("0. 退出")
    
    choice = input("\n请输入选项 (0-6): ").strip()
    
    if choice == "1":
        demo_mouse_operations()
    elif choice == "2":
        demo_keyboard_operations()
    elif choice == "3":
        demo_screenshot()
    elif choice == "4":
        demo_image_recognition()
    elif choice == "5":
        practical_example_open_notepad()
    elif choice == "6":
        demo_mouse_operations()
        demo_keyboard_operations()
        demo_screenshot()
        practical_example_open_notepad()
    else:
        print("退出程序")
