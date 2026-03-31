# -*- coding:utf-8 -*-
# @Time : 2023/1/4 15:29

# @File: locator_key.py
import os
# import allure
from time import sleep
from loguru import logger
from selenium.webdriver import ActionChains
from case_keys.allure_key import allure_step_log
from selenium.webdriver.common.keys import Keys
from selenium.common import NoSuchElementException, TimeoutException, WebDriverException
from selenium.webdriver.support.select import Select
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec


class WebKeys:
    # 构造方法，用于接收driver对象

    def __init__(self, driver):
        self.driver = driver
        logger.debug(f'当前wk运行driver是{driver}')
        # 显示等待最大等待15秒，轮询判断是否成立为默认0.5
        self.wait = WebDriverWait(self.driver, 8)

    # ------------------------ START: 元素定位操作------------------------ #
    # 用JS显示定位的地方，方便确认定位位置
    def locator_station(self, ele):
        self.driver.execute_script(
            "arguments[0].setAttribute('style',arguments[1]);",
            ele,
            "border: 2px solid blue"  # 边框，green绿色
        )

    def locator_show_wait(self, locator: list, num: int = None) -> WebElement:
        """
        显示等待定位元素或元素列表可见
        :param locator: 包含定位方式和定位值
        :param num: 是否有下标
        :return: 定位到的元素或元素列表
        """
        # 简写映射为Selenium支持的标准写法
        by_map = {
            "css": "css selector",
            "xpath": "xpath",
            "id": "id",
            "name": "name",
            "class": "class name",
            "tag": "tag name",
            "text": "link text",
            "link_text": "partial link text"
        }

        by, value = locator
        by = by_map.get(by.lower(), by)  # 转换为标准定位方式

        allure_step_log(f"正在使用 {by} 方法定位 {value} 元素")

        try:
            self.wait.until(ec.visibility_of_element_located((by, value)))

            # 返回单个元素或列表中的某个元素
            if num is not None:
                element = self.driver.find_elements(by, value)[num]
            else:
                element = self.driver.find_element(by, value)

            self.locator_station(element)
            return element

        except NoSuchElementException as e:
            allure_step_log(f"页面定位元素:{value}定位失败, 错误信息：{e}", logger.error)
            raise e

    def force_click(self, locator: list, num: int = None) -> None:
        """
        强制点击元素
        :param locator: 定位器列表，包含定位方式和定位值
        :param num: 是否有下标
        :return: None
        """
        # 使用locator_show_wait方法定位元素
        element = self.locator_show_wait(locator, num)

        if element:
            # 使用JavaScript执行点击操作
            self.driver.execute_script("arguments[0].click();", element)
            allure_step_log(f"强制点击元素 {locator}", logger.info)
        else:
            logger.error(f"无法定位元素 {locator}")
            raise NoSuchElementException(f"无法定位元素 {locator}")

    def locators_show_wait(self, locator: list) -> WebElement:
        """
        显示等待定位元素或元素列表可见
        :param locator: 定位器列表，包含定位方式和定位值
        :return: 定位到的元素或元素列表
        """
        allure_step_log(f"正在使用{locator[0]}方法定位 {locator[1]} 等元素", logger.info)
        try:
            # 显示等待当前元素列表可见(S)
            self.wait.until(ec.visibility_of_all_elements_located(locator))
            element = self.driver.find_elements(*locator)
            for el in element:
                self.locator_station(el)
            return element
        except NoSuchElementException as e:
            logger.error(f"页面定位元素:{locator[1]}定位失败, 错误信息：{e}")
            raise e

    # 获取定位到的元素列表的长度
    def len_elements(self, locator: list) -> int:
        locate = self.locators_show_wait(*locator)
        count = len(locate)
        return count

    # ------------------------ START: text/断言操作------------------------ #
    # 获取指定元素的文本
    def get_text(self, locator: list) -> str:
        try:
            text = self.locator_show_wait(locator).text
            allure_step_log(f'正在获取文本: {text}', logger.info)
        except Exception as e:
            logger.error(f"页面定位获取文本失败, 错误信息：{e}")
            raise e
        return text

    # 断言文本信息 元素里面的文本是实际结果，预期结果expect
    def assert_text(self, locator: list, expect: str) -> bool:
        """
        断言元素在指定时间内消失（带超时等待）
        :param locator: 元素定位器
        :param expect: 预期结果
        :return: 如果元素消失返回True，否则抛出AssertionError
        """
        reality = self.get_text(locator)

        allure_step_log(f"断言: {expect} == {reality}", logger.info)
        try:
            # 比对预期结果和实际结果
            assert expect == str(reality)
            allure_step_log('断言成功')
            return True
        except AssertionError:
            allure_step_log(f'断言失败{expect} 不等于 {reality}', logger.error)
            raise

    # 断言元素消失（带超时等待） 存在bug 需要兼容上面自定义的八大元素定位，TODO
    def assert_element_disappear(self, locator: list) -> bool:
        """
        断言元素在指定时间内消失（带超时等待）
        :param locator: 元素定位器
        :return: 如果元素消失返回True，否则抛出AssertionError
        """
        try:
            # 使用显式等待判断元素消失
            self.wait.until_not(ec.presence_of_element_located(tuple(locator)))
            allure_step_log(f"断言成功：定位器：{locator}", logger.info)
            return True

        except TimeoutException:
            # 元素未在指定时间内消失
            try:
                element = self.driver.find_element(*locator)
                reality = element.text if element.is_displayed() else "元素存在但不可见"
                allure_step_log(
                    f"断言失败 文本内容：'{reality}'",
                    logger.error
                )
            except NoSuchElementException:
                allure_step_log(
                    f"断言失败：元素在仍存在（DOM中存在但不可见）",
                    logger.error
                )

            raise AssertionError(f"元素消失：定位器 {locator}")

        except Exception as e:
            logger.error(f"元素消失检查异常：{e}")
            raise

    def scroll_one_page(self):
        """
        滑动屏幕向下翻一页（按当前视窗高度滚动）
        适用于：所有浏览器和驱动版本
        """
        # 获取当前窗口高度
        window_height = self.driver.execute_script("return window.innerHeight")

        self.driver.execute_script(f"window.scrollBy(0, {window_height})")

    # ------------------------ START: handles/iframe操作------------------------ #

    # 切换句柄
    def switch_handles(self, page=False, index=-1):
        handles = self.driver.window_handles
        # 如果name为ture即关闭之前的页面
        if page:
            self.driver.close()
            # 切换到原始页面，n=0,  切换到第二个页面n =1，  依次类推,切换最新打开的页面，n = -1
        self.driver.switch_to.window(handles[index])
        allure_step_log(f'正在切换到句柄页{index}', logger.info)

    # 切换iframe
    def switch_frame(self, value, locator=None):
        if locator:
            self.driver.switch_to.frame(self.locator_show_wait(locator))
        else:
            self.driver.switch_to.frame(value)
        allure_step_log(f'正在切换iframe', logger.info)

        # 切换default窗体 从iframe切换回正常窗体

    def switch_default(self):
        self.driver.switch_to.default_content()

    # ------------------------ START: input/上传文件操作 ------------------------ #
    def input_file(self, locator: list, file: str, content=None) -> None:
        """
        上传文件到指定的元素
        Args:
            locator (list): 元素定位方式、表达式
            file (str): 文件路径
            content (str, optional): 文件内容，如果不为空则将内容写入文件，默认为 None
        """
        try:
            if content:
                # 如果内容不为空，则将内容写入文件
                with open(file, 'w') as fw:
                    fw.write(content)
                    print('成功生成文件')
            # 强制等待二秒，等待上传控件加载
            sleep(2)
            # 找到元素并上传文件
            self.locator_show_wait(locator).send_keys(file)
            allure_step_log(f'正在上传文件', logger.info)
        except Exception as e:
            logger.error('上传文件失败，查看文件路径' + str(e))
            raise e

    def input(self, locator: list, txt: str, clear=None) -> None:
        """
        定位元素并输入，默认清理再输入，可选输入后点击Enter
        Args:
            locator (list): 元素定位方式、表达式
            txt (str): 要输入的文本
            clear (bool, optional): 是否清空输入框，默认为 None
        """
        allure_step_log(f"输入{txt}")
        el = self.locator_show_wait(locator)
        if clear:
            el.send_keys(txt)
        # 默认清理后再输入
        else:
            el.clear()
            el.send_keys(txt)

    def js_force_input(self, locator: list, text: str) -> None:
        """
        强制通过 JavaScript 输入内容（跳过常规交互，直接操作 DOM）

        :param locator: 定位器列表，格式为 [by, value]（例如 ["xpath", "//input"]）
        :param text: 要输入的文本
        """
        try:
            # 定位元素
            element = self.locator_show_wait(locator)

            # 记录操作日志
            allure_step_log(f"强制输入内容: {text}", logger.info)

            # 通过 JavaScript 设置值并触发事件
            self.driver.execute_script(
                """
                // 设置值
                arguments[0].value = arguments[1];

                // 触发 input 事件（确保框架监听生效）
                arguments[0].dispatchEvent(new Event('input', { bubbles: true }));

                // 触发 change 事件（根据页面需要可选）
                arguments[0].dispatchEvent(new Event('change', { bubbles: true }));

                // 可选：触发 blur 事件（某些验证在失焦时触发）
                arguments[0].dispatchEvent(new Event('blur'));
                """,
                element,
                text
            )

            # 可选：验证输入是否成功
            current_value = element.get_attribute('value')
            if current_value != text:
                logger.warning(f"强制输入可能未生效！当前值: {current_value}，预期值: {text}")

        except Exception as e:
            logger.error(f"强制输入失败！定位器: {locator}, 错误: {str(e)}")
            raise RuntimeError(f"JS强制输入操作失败: {str(e)}") from e

    def input_enter(self, locator, txt) -> None:
        allure_step_log(f"输入{txt}")
        el = self.locator_show_wait(locator)
        el.clear()
        el.send_keys(txt + Keys.ENTER)

    # ------------------------ START: Select列表操作 ------------------------ #
    # 选项文本
    def select_by_text(self, locator: list, text: str) -> None:
        try:
            select_element = self.locator_show_wait(locator)
            select_object = Select(select_element)
            select_object.select_by_visible_text(text)
            allure_step_log(f"使用文本{text}定位下拉框", logger.info)
        except Exception as e:
            logger.error("下拉框选择失败：" + str(e))
            raise e

    # select列表元素选择
    def select_drop_down_box(self, locator: list, n: str or int) -> None:
        try:
            select_element = self.locator_show_wait(locator)
            select_object = Select(select_element)
            # 如果n为str，使用选项value定位方法
            if n is str:
                select_object.select_by_value(n)
            else:
                # 如果n不为str，使用选项索引定位方法
                select_object.select_by_index(n)
            allure_step_log(f"使用{n}定位下拉框", logger.info)
        except Exception as e:
            logger.error("下拉框选择失败：" + str(e))
            raise e

    # ------------------------ START: 浏览器操作 ------------------------ #、
    # 打开浏览器
    def open(self, url):
        allure_step_log(f"打开{url}地址", logger.info)
        self.driver.get(url)

    # 获取网页title
    def get_page_title(self):
        return self.driver.title

    # 关闭浏览器
    def close(self):
        self.driver.quit()

    # 刷新浏览器
    def refresh(self):
        self.driver.refresh()
        sleep(1)

    def back_with_wait(self, timeout=10):
        """安全返回上一页（含页面加载等待）"""
        previous_url = self.driver.current_url  # 记录当前URL用于验证
        self.driver.back()
        try:
            WebDriverWait(self.driver, timeout).until(
                ec.url_changes(previous_url)
            )
            allure_step_log(f"成功返回前序页面，当前URL：{self.driver.current_url}", logger.info)
        except TimeoutException:
            allure_step_log("页面未在限定时间内加载完成", logger.warning)
        return self

    def delete_cookies(self):
        self.driver.delete_all_cookies()  # 删除所有 Cookies
        # 清理 localStorage 和 sessionStorage
        self.driver.execute_script("window.localStorage.clear();")
        self.driver.execute_script("window.sessionStorage.clear();")
        allure_step_log("删除所有cookies成功", logger.debug)

    # ------------------------ START: JS事件 ------------------------ #
    def execute_js(self, js, *args):
        """
        执行javascript脚本
        js: 元组形式参数
        """
        self.driver.execute_script(js, *args)
        return self

    # ------------------------ START: 鼠标事件：双击，悬停，拖动，松开，按下键------------------------ #

    def double_click(self, locator):
        """
        鼠标双击
        :param locator:
        :return:
        """
        try:
            elem = self.locator_show_wait(locator)
            action = ActionChains(self.driver)
            action.double_click(elem).perform()
            return self
        except NoSuchElementException as e:
            print("未找到元素:{}".format(e))
            raise e

    def drag_and_drop(self, start_locator, end_locator):
        """鼠标拖动"""
        elem_start = self.locator_show_wait(start_locator)
        elem_end = self.locator_show_wait(end_locator)
        action = ActionChains(self.driver)
        action.double_click((elem_start, elem_end)).perform()
        return self

    def hover(self, locator):
        """鼠标悬停"""
        el = self.locator_show_wait(locator)
        action = ActionChains(self.driver)
        action.move_to_element(el).perform()
        return self

    ''' ctrl+c
        ActionChains(self.driver).key_down(Keys.CONTROL).send_keys('c').key_up(Keys.CONTROL).perform()
        ActionChains(self.driver).key_down(Keys.ENTER).perform()
    '''

    def keyDown(self, key):
        """键位操作 按下键位"""
        ActionChains(self.driver).key_down(eval(f"Keys.{key}")).perform()

    def keyUp(self, key):
        """松开键"""
        ActionChains(self.driver).key_up(eval(f"Keys.{key}")).perform()

    # ------------------------ START: tools------------------------ #
    def screenshot(self, path, filename):
        """
         截图
        :param path: 文件保存的目录
        :param filename: 截图文件名
        :return:
        """
        file_path = os.path.join(path, filename)
        self.driver.save_screenshot(file_path)
        return self

    def get_element_attribute(self, locator: list, attribute: str):
        """
        获取元素的属性值
        """
        try:
            elem = self.locator_show_wait(locator)
            return elem.get_attribute(attribute)
        except NoSuchElementException as e:
            print("未找到元素:{}".format(e))
            raise e
