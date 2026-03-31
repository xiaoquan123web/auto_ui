# -*- coding:utf-8 -*-
# @Time : 2025/7/26 23:30
# @Author: Azure
# @File: bank_module.py

import allure
from element.all_page import BankPage, ModulePage


class AddTemplate:
    def __init__(self, login_key):
        # 实例化ui和api关键字
        self.wk = login_key

    @allure.step("新增考核任务")
    def add_template(self):
        self.wk.locator_show_wait(ModulePage.management_button).click()
        self.wk.force_click(ModulePage.create_assess_template)
        self.wk.input(ModulePage.assess_cycle,)
