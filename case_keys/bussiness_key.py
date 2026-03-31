# -*- coding:utf-8 -*-
# @Time : 18/07/2023 3:48 pm
# @File: bussiness_key.py
# 标准库导入
import allure
# 本地应用/模块导入
from loguru import logger
from element.all_page import *
from case_keys.allure_key import allure_step_log

"""
业务里面比较常用，重复度比较高的 比如说表格输入；
"""


class BussinessKey:

    @allure.step('前置登录流程')
    def portal_login(self, wk, LOGIN_URL, USERNAME, PASSWD):
        # 使用不定长表达式解这个list
        allure_step_log("打开登录页面", logger.info)
        wk.open(LOGIN_URL)

        allure_step_log(f"断言当前是否已经登录了", logger.info)
        try:
            wk.assert_text(LoginPage.login_text, "欢迎您，测试用户")
            allure_step_log(f"当前已经登录", logger.info)
        except Exception:
            allure_step_log("输入账户", logger.info)
            wk.input_enter(LoginPage.username, USERNAME)

            allure_step_log("输入密码", logger.info)
            wk.input_enter(LoginPage.password, PASSWD)

            allure_step_log("点击登陆", logger.info)
            wk.input_enter(LoginPage.add, "9999")

            allure_step_log(f"断言登录后首页是否有预期页面", logger.info)
            try:
                wk.assert_text(LoginPage.login_text, "欢迎您，测试用户")
                allure_step_log(f"登录成功", logger.success)
            except Exception:
                allure_step_log(f"页面没刷新完全", logger.error)
