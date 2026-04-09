"""
小红书作品发布自动化
功能：打开指定网页，复制链接，然后发布到小红书
"""
import time
from browser_auto import BrowserAuto
from mouse_controller import MouseController


class XiaoHongShuPublisher:
    """小红书发布器"""

    def __init__(self, headless: bool = False):
        """
        初始化发布器

        Args:
            headless: 是否使用无头模式
        """
        self.browser = BrowserAuto(headless=headless)
        self.mouse = MouseController()

    def open_and_copy_url(self, url: str) -> str:
        """
        打开网页并复制链接

        Args:
            url: 要打开的网页URL

        Returns:
            复制的URL
        """
        print(f"\n=== 打开网页: {url} ===")
        self.browser.start()
        
        try:
            # 打开网页
            self.browser.open(url)
            time.sleep(3)  # 等待页面加载

            # 获取当前URL
            current_url = self.browser.get_url()
            print(f"当前页面URL: {current_url}")

            # 复制URL到剪贴板
            import pyperclip
            pyperclip.copy(current_url)
            print("已复制链接到剪贴板")

            return current_url
        except Exception as e:
            print(f"打开网页时出错: {e}")
            return None

    def publish_to_xiaohongshu(self, url: str, title: str = "分享一个好网站", content: str = "推荐给大家！"):
        """
        发布到小红书

        Args:
            url: 要分享的URL
            title: 作品标题
            content: 作品内容

        Returns:
            是否发布成功
        """
        print("\n=== 发布到小红书 ===")

        try:
            # 打开小红书网页版
            print("打开小红书网页版...")
            self.browser.open("https://creator.xiaohongshu.com/")
            time.sleep(5)  # 等待登录页面加载

            # 提示用户登录
            print("\n请在浏览器中登录小红书")
            print("登录完成后请按 Enter 键继续...")
            input()

            # 等待登录完成
            time.sleep(3)

            # 点击"发布笔记"按钮
            print("查找发布按钮...")
            
            # 尝试不同的选择器（小红书界面可能会变化）
            publish_buttons = [
                ("css_selector", "button[class*='publish']"),
                ("css_selector", ".publish-btn"),
                ("xpath", "//button[contains(text(), '发布')]"),
                ("xpath", "//span[contains(text(), '发布')]/parent::button")
            ]

            publish_clicked = False
            for by, value in publish_buttons:
                if self.browser.click(by, value, timeout=10):
                    publish_clicked = True
                    print("已点击发布按钮")
                    break

            if not publish_clicked:
                print("未找到发布按钮，请手动点击")
                print("点击完成后按 Enter 键继续...")
                input()

            # 等待发布界面加载
            time.sleep(5)

            # 输入标题
            print("输入标题...")
            title_selectors = [
                ("css_selector", "input[placeholder*='标题']"),
                ("css_selector", ".title-input"),
                ("xpath", "//input[@placeholder='请输入标题']")
            ]

            title_filled = False
            for by, value in title_selectors:
                if self.browser.input_text(by, value, title):
                    title_filled = True
                    break

            if not title_filled:
                print("未找到标题输入框，请手动输入")
                print("输入完成后按 Enter 键继续...")
                input()

            # 输入内容
            print("输入内容...")
            content_selectors = [
                ("css_selector", "textarea[placeholder*='内容']"),
                ("css_selector", ".content-input"),
                ("xpath", "//textarea[@placeholder='分享你的心得...']")
            ]

            content_filled = False
            for by, value in content_selectors:
                if self.browser.input_text(by, value, f"{content}\n\n{url}"):
                    content_filled = True
                    break

            if not content_filled:
                print("未找到内容输入框，请手动输入")
                print("输入完成后按 Enter 键继续...")
                input()

            # 等待内容加载
            time.sleep(3)

            # 点击发布按钮
            print("点击发布按钮...")
            final_publish_buttons = [
                ("css_selector", "button[class*='submit']"),
                ("css_selector", ".publish-submit"),
                ("xpath", "//button[contains(text(), '发布笔记')]"),
                ("xpath", "//span[contains(text(), '发布')]/parent::button")
            ]

            final_publish_clicked = False
            for by, value in final_publish_buttons:
                if self.browser.click(by, value, timeout=10):
                    final_publish_clicked = True
                    print("已点击最终发布按钮")
                    break

            if not final_publish_clicked:
                print("未找到最终发布按钮，请手动点击")
                print("发布完成后按 Enter 键继续...")
                input()

            # 等待发布完成
            time.sleep(5)
            print("\n发布完成！")
            return True

        except Exception as e:
            print(f"发布时出错: {e}")
            return False
        finally:
            # 保持浏览器打开，让用户查看结果
            print("\n任务完成，浏览器将保持打开状态")
            # self.browser.quit()  # 不关闭浏览器，让用户查看

    def run(self, url: str, title: str = "分享一个好网站", content: str = "推荐给大家！"):
        """
        完整运行流程

        Args:
            url: 要分享的网页URL
            title: 作品标题
            content: 作品内容

        Returns:
            是否成功
        """
        print("=" * 60)
        print("小红书作品发布自动化")
        print("=" * 60)

        # 1. 打开网页并复制链接
        copied_url = self.open_and_copy_url(url)
        if not copied_url:
            print("获取链接失败")
            return False

        # 2. 发布到小红书
        success = self.publish_to_xiaohongshu(copied_url, title, content)

        return success


# 便捷函数
def publish_xiaohongshu(url: str, title: str = "分享一个好网站", content: str = "推荐给大家！"):
    """
    快速发布到小红书

    Args:
        url: 要分享的网页URL
        title: 作品标题
        content: 作品内容

    Returns:
        是否成功
    """
    publisher = XiaoHongShuPublisher()
    return publisher.run(url, title, content)


if __name__ == "__main__":
    print("小红书发布自动化工具")
    print("=" * 60)

    # 示例1: 使用默认参数
    print("\n示例1: 分享Python官网")
    print("-" * 40)
    url = input("请输入要分享的网页URL: ").strip()
    if not url:
        url = "https://www.python.org/"

    title = input("请输入作品标题 (默认: 分享一个好网站): ").strip() or "分享一个好网站"
    content = input("请输入作品内容 (默认: 推荐给大家！): ").strip() or "推荐给大家！"

    print(f"\n分享链接: {url}")
    print(f"标题: {title}")
    print(f"内容: {content}")

    confirm = input("\n确认发布？ (y/n): ").strip().lower()
    if confirm == 'y':
        success = publish_xiaohongshu(url, title, content)
        if success:
            print("发布成功！")
        else:
            print("发布失败，请检查错误信息")
    else:
        print("已取消发布")

    print("\n使用方法:")
    print("1. 脚本会打开指定网页并复制链接")
    print("2. 自动打开小红书创作者平台")
    print("3. 提示你登录小红书账号")
    print("4. 自动填写标题和内容（包含链接）")
    print("5. 点击发布按钮")
    print("\n注意:")
    print("- 由于小红书界面可能会变化，部分步骤可能需要手动操作")
    print("- 登录过程需要你手动完成")
    print("- 发布后请检查作品是否成功发布")
