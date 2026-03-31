# -*- coding: utf-8 -*-
# @Time : 2023/1/10 19:59
# @File: get_driver_key.py
import os
import subprocess

from selenium.common import WebDriverException
from selenium.webdriver.chrome.options import Options as CH_Options
from selenium.webdriver.firefox.options import Options as FF_Options
from selenium.webdriver.edge.options import Options as EDGE_Options
from loguru import logger
from selenium import webdriver
# selenium 4
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService

from config.path_config import CACHE_DIR

# playwright

# 配置驱动路径（根据实际情况修改）
DRIVER_PATHS = {
    "chrome": "C:/Users/hp/.cache/selenium/chromedriver-win64/chromedriver-win64/chromedriver.exe",
    "firefox": "C:/Users/hp/.cache/selenium/geckodriver/win64/0.36.0/geckodriver.exe",
    "edge": "C:/Users/hp/.cache/selenium/edgedriver_win64/msedgedriver.exe"
}


class GetDriver:
    def __init__(self, driver_type):
        valid_types = ["chrome", "firefox", "edge", "chrome-headless"]

        if driver_type not in valid_types:
            logger.error(f"不支持的浏览器类型：{driver_type}")
            raise ValueError(f"不支持浏览器类型，请使用以下类型：{valid_types}")

        self.driver_type = driver_type

    def _init_driver(self):
        """根据浏览器类型初始化对应的WebDriver"""
        if self.driver_type == "chrome":
            return self._init_chrome_driver()
        elif self.driver_type == "chrome-headless":
            return self._init_chrome_headless_driver()
        # elif self.driver_type == "firefox":
        #     return self._init_firefox_driver()
        # elif self.driver_type == "edge":
        #     return self._init_edge_driver()

    def _init_chrome_driver(self):
        options = CH_Options()
        # 核心防检测配置
        options.add_experimental_option("excludeSwitches", ["enable-automation", "enable-logging"])
        options.add_experimental_option('useAutomationExtension', False)
        prefs = {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False
        }
        options.add_experimental_option("prefs", prefs)
        # 性能优化参数
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-blink-features=AutomationControlled")

        # 资源控制参数
        options.add_argument("--blink-settings=imagesEnabled=false")
        options.add_argument("--disable-extensions")
        options.add_argument("--mute-audio")  # 静音
        options.add_argument(f"--user-data-dir={CACHE_DIR}")  # 使用预定义的缓存目录
        options.add_argument("--profile-directory=Default")  # 使用默认配置文件
        # 添加缓存优化参数
        options.add_argument("--disk-cache-size=104857600")
        # 日志控制
        options.add_argument("--log-level=3")

        # 使用预置的驱动路径
        driver = webdriver.Chrome(
            service=ChromeService(DRIVER_PATHS["chrome"]),
            options=options,
        )
        self._common_setup(driver)
        return driver

    def _init_chrome_headless_driver(self):
        options = CH_Options()
        # 使用新版无头模式
        options.add_argument('--headless')
        options.add_argument('--window-size=1920,1080')

        options.add_experimental_option("excludeSwitches", ["enable-automation", "enable-logging"])
        options.add_experimental_option('useAutomationExtension', False)
        prefs = {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False
        }
        options.add_experimental_option("prefs", prefs)

        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-blink-features=AutomationControlled")

        # 资源控制参数
        options.add_argument("--blink-settings=imagesEnabled=false")
        options.add_argument("--disable-extensions")
        options.add_argument("--mute-audio")  # 静音
        # options.add_argument(f"--user-data-dir={CACHE_DIR}")  # 使用预定义的缓存目录
        options.add_argument("--profile-directory=Default")  # 使用默认配置文件
        # 添加缓存优化参数
        options.add_argument("--disk-cache-size=104857600")
        # 日志控制
        options.add_argument("--log-level=3")

        # 使用预置的驱动路径
        driver = webdriver.Chrome(
            service=ChromeService(DRIVER_PATHS["chrome"]),
            options=options
        )

        # self._common_setup(driver)
        return driver

    # def _init_edge_driver(self):
    #     """优化版Edge浏览器驱动配置"""
    #     options = EDGE_Options()
    #
    #     # ======== 核心稳定性配置 ========
    #     options.add_experimental_option("excludeSwitches", ["enable-automation"])
    #     options.add_argument("--no-first-run")  # 跳过首次运行向导
    #
    #     # ======== 智能硬件加速配置 ========
    #     options.add_argument("--use-angle=gl")  # 启用OpenGL渲染
    #     options.add_argument("--enable-gpu-rasterization")  # GPU光栅化
    #     options.add_argument("--num-raster-threads=2")  # 渲染线程数
    #
    #     # ======== 进程优化配置 ========
    #     options.add_argument("--renderer-process-limit=3")  # 限制渲染进程数
    #     options.add_argument("--max-active-webgl-contexts=4")  # WebGL上下文限制
    #
    #     # ======== 网络性能优化 ========
    #     options.add_argument("--enable-quic")  # 启用QUIC协议
    #     options.add_argument("--disk-cache-size=104857600")  # 100MB磁盘缓存
    #     options.add_argument("--aggressive-cache-discard")  # 主动清理过期缓存
    #
    #     # ======== 内存优化配置 ========
    #     options.add_argument("--js-flags=--max-old-space-size=512")  # 限制JS堆内存
    #     options.add_argument("--disable-background-timer-throttling")  # 禁止后台节流
    #
    #     # ======== 稳定性增强配置 ========
    #     options.add_argument("--disable-features=CalculateNativeWinOcclusion")  # 窗口遮挡计算
    #     options.add_argument("--disable-component-update-in-background")  # 禁止后台更新
    #
    #     # ======== 智能资源控制 ========
    #     options.add_argument("--disable-background-networking")  # 后台网络请求
    #     options.add_argument("--disable-backgrounding-occluded-windows")  # 隐藏窗口资源释放
    #     options.add_argument("--disable-renderer-backgrounding")  # 保持渲染进程优先级
    #
    #     # ======== 服务配置优化 ========
    #     service = EdgeService(
    #         executable_path=DRIVER_PATHS["edge"],
    #         service_args=[
    #             '--log-level=INFO',
    #             '--allowed-ips=',
    #             '--allowed-origins='
    #         ],
    #         log_output=os.devnull  # 禁用日志输出
    #     )
    #
    #     try:
    #         driver = webdriver.Edge(service=service, options=options)
    #     except WebDriverException as e:
    #         logger.error(f"Edge启动失败: {str(e)}")
    #         raise
    #
    #     # ======== 后置性能调优 ========
    #     driver.set_page_load_timeout(30)  # 页面加载超时设置
    #     driver.set_script_timeout(15)  # 脚本执行超时
    #
    #     # 安全启用性能监控
    #     try:
    #         # 新版Edge需要先设置时间域
    #         driver.execute_cdp_cmd('Performance.setTimeDomain', {
    #             'timeDomain': 'timeTicks'  # 兼容性更好的参数
    #         })
    #         # 带参数启用性能监控
    #         enable_result = driver.execute_cdp_cmd('Performance.enable', {
    #             'timeDomain': 'timeTicks'
    #         })
    #         if not enable_result.get('result', False):
    #             logger.warning("性能监控未完全启用")
    #     except Exception as e:
    #         logger.error(f"性能监控初始化失败: {str(e)}")
    #
    #     self._common_setup(driver)
    #     return driver

    def _common_setup(self, driver):
        """通用浏览器设置"""
        driver.maximize_window()
        # driver.delete_all_cookies()




if __name__ == '__main__':
    #     # 初始化Chrome浏览器
    #     chrome_driver = GetDriver("chrome")._init_driver()
    #
    # 初始化Firefox浏览器
    chrome_driver = GetDriver("chrome")._init_driver()
