# -*- coding:utf-8 -*-
# @Time : 2023/1/10 19:59

# @File: bussiness_key.py
# 标准库导入
import pytest
import allure
import time
from loguru import logger

from case_keys.allure_key import allure_step_log
# 本地应用/模块导入
from case_keys.bussiness_key import BussinessKey
from case_keys.locator_key import WebKeys
from case_keys.get_driver_key import GetDriver
from config.global_vars import *
from config.inform_settings import RunConfig
from case_keys.tools_key import ToolsKey
from element.all_page import LoginPage


# ------------------------------------- START: 配置浏览器驱动 ---------------------------------------#

#
@pytest.fixture(scope='session')
def init_drivers():
    global driver

    logger.debug(f"此时的driver类型:{RunConfig.driver_type}")
    driver = GetDriver(driver_type=RunConfig.driver_type)._init_driver()
    RunConfig.drivers = driver

    wk = WebKeys(driver)
    yield wk
    # 用例结束之后 我才会执行
    time.sleep(3)
    wk.close()
    logger.debug(f'关闭{driver}浏览器')


# ------------------------------------- END: 配置浏览器驱动 ---------------------------------------
# @pytest.fixture(scope='session')
# def key_fix():
#     """
#     定义全局变量，供后续的fixture继承时使用
#     """
#     tk = ToolsKey()  # 随机数据
#     bk = BussinessKey()
#     yield tk, bk


@pytest.fixture(scope='session')
def login_fix(init_drivers):
    wk = init_drivers
    allure_step_log("打开登录页面", logger.info)
    wk.open(LOGIN_URL)

    allure_step_log(f"断言当前是否已经登录了", logger.info)
    try:
        allure_step_log("点击登录", logger.info)
        wk.force_click(LoginPage.again_click)
        allure_step_log("再一次点击登录", logger.info)
        wk.force_click(LoginPage.again_click)
        wk.assert_text(LoginPage.login_text, "待办事项")
        allure_step_log(f"当前已经登录", logger.info)
    except Exception:
        allure_step_log(f"点击自动登录", logger.info)
        wk.force_click(LoginPage.auto_login)
        allure_step_log("点击账号登录", logger.info)
        wk.force_click(LoginPage.click)
        allure_step_log("点击登录", logger.info)
        wk.force_click(LoginPage.again_click)
        wk.force_click(LoginPage.again_click)
        allure_step_log(f"断言登录后首页是否有预期页面", logger.info)
        try:
            wk.assert_text(LoginPage.login_text, "待办事项")
            allure_step_log(f"登录成功", logger.success)
        except Exception:
            allure_step_log(f"页面没刷新完全", logger.error)
    yield wk


# ------------------------------------- START: pytest钩子函数处理---------------------------------------#

"""
    装饰器@pytest.hookimpl(hookwrapper=True)等价于 @pytest.mark.hookwrapper
    作用：
    a:可以获取测试用例的信息，比如用例函数的描述
    b.可以获取测试用例的执行结果，yield，返回一个result对象
"""


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport():
    # 获取测试用例的执行结果，yield，返回一个result对象
    outcome = yield
    """
        从result对象out获取调用结果的测试报告，返回一个report对象,
        report对象的属性
        包括when（steup, call, teardown三个值）、nodeid(测试用例的名字)、
        outcome(用例的执行结果，passed,failed)
    """
    report = outcome.get_result()

    # 仅仅获取用例call阶段和setup阶段
    if report.when == "call" or report.when == "setup":
        # 获取用例call执行结果为失败的情况
        xfail = hasattr(report, "wasxfail")
        if (report.skipped and xfail) or (report.failed and not xfail):
            # 添加allure报告截图
            with allure.step("添加失败截图"):
                logger.debug("出现错误，A    llure开始进行截图操作......")
                # 使用Allure自带的添加附件的方法，三个参数分别为：源文件、文件名、文件类型
                allure.attach(driver.get_screenshot_as_png(),
                              "用例失败截图", allure.attachment_type.PNG)


def pytest_terminal_summary(terminalreporter, config):
    """
    收集测试结果
    """
    _RERUN = len([i for i in terminalreporter.stats.get('rerun', []) if i.when != 'teardown'])
    try:
        # 获取pytest传参--reruns的值
        reruns_value = int(config.getoption("--reruns"))
        _RERUN = int(_RERUN / reruns_value)
    except Exception:
        reruns_value = "未配置--reruns参数"
        _RERUN = len([i for i in terminalreporter.stats.get('rerun', []) if i.when != 'teardown'])

    _PASSED = len([i for i in terminalreporter.stats.get('passed', []) if i.when != 'teardown'])
    _ERROR = len([i for i in terminalreporter.stats.get('error', []) if i.when != 'teardown'])
    _FAILED = len([i for i in terminalreporter.stats.get('failed', []) if i.when != 'teardown'])
    _SKIPPED = len([i for i in terminalreporter.stats.get('skipped', []) if i.when != 'teardown'])
    _XPASSED = len([i for i in terminalreporter.stats.get('xpassed', []) if i.when != 'teardown'])
    _XFAILED = len([i for i in terminalreporter.stats.get('xfailed', []) if i.when != 'teardown'])

    _TOTAL = terminalreporter._numcollected


    # 兼容不同版本的pytest：处理 _sessionstarttime 或 _session_start
    session_start = getattr(terminalreporter, '_sessionstarttime', None) or \
                    getattr(terminalreporter, '_session_start', None)

    # 处理不同类型的时间值（float 或 Instant 对象）
    if session_start is None:
        _TIMES = 0.0
    elif isinstance(session_start, (int, float)):
        _TIMES = time.time() - session_start
    else:
        # 处理 datetime 或 Instant 对象
        try:
            # 如果是 Instant 对象，尝试转换为时间戳
            _TIMES = time.time() - session_start.timestamp()
        except AttributeError:
            # 如果是 datetime 对象
            _TIMES = time.time() - session_start.timestamp() if hasattr(session_start, 'timestamp') else 0.0

    practical_run = _PASSED + _FAILED + _XPASSED + _XFAILED
    logger.success(f"\n======================================================\n"
                   "-------------测试结果--------------------\n"
                   f"用例总数: {_TOTAL}\n"
                   f"跳过用例数: {_SKIPPED}\n"
                   f"实际执行用例总数: {practical_run}\n"
                   f"通过用例数: {_PASSED}\n"
                   f"异常用例数: {_ERROR}\n"
                   f"失败用例数: {_FAILED}\n"
                   f"重跑的用例数(--reruns的值): {_RERUN}({reruns_value})\n"
                   f"意外通过的用例数: {_XPASSED}\n"
                   f"预期失败的用例数: {_XFAILED}\n\n"
                   "用例执行时长: %.2f" % _TIMES + " s\n")
    try:
        _RATE = _PASSED / practical_run * 100
        logger.success(
            f"\n用例成功率: %.2f" % _RATE + " %\n"
                                            "=====================================================")
    except ZeroDivisionError:
        logger.critical(
            f"用例成功率: 0.00 %\n"
            "=====================================================")
