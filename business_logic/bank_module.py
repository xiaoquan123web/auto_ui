# -*- coding:utf-8 -*-
# @Time : 2025/7/26 23:30
# @Author: Azure
# @File: bank_module.py
from time import sleep
from loguru import logger
from element.all_page import BankPage


class BankManage:
    def __init__(self, wk):
        self.wk = wk

    def bank_refresh(self):
        self.wk.refresh()
        sleep(1)
        self.wk.force_click(BankPage.base_info)
        self.wk.force_click(BankPage.bank_module)

    def add_bank(self, bank_name, bank_address):
        self.bank_refresh()

        self.wk.locator_show_wait(BankPage.add_button).click()

        self.wk.input(BankPage.add_bank_name, bank_name)
        self.wk.input(BankPage.add_bank_address, bank_address)

        # 确定
        self.wk.force_click(BankPage.add_save)
        sleep(1)

    def search_bank(self, assert_el, search_name, not_exist=None, expect=None):
        self.bank_refresh()

        sleep(1)
        self.wk.input_enter(BankPage.query_name, search_name)
        sleep(1)
        if not_exist:
            # 断言不存在 TODO
            self.wk.assert_element_disappear(assert_el)
        else:
            # 断言存在
            self.wk.assert_text(assert_el, expect)

    def edit_bank(self, new_bank_name):
        self.bank_refresh()

        self.wk.locator_show_wait(BankPage.edit_button).click()

        self.wk.input(BankPage.add_bank_name, new_bank_name)

        # 确定
        self.wk.force_click(BankPage.add_save)
        sleep(1)

    def delete_bank(self, new_bank_name):
        self.bank_refresh()

        # 查询
        self.search_bank(BankPage.res_name, new_bank_name, expect=new_bank_name)

        self.wk.locator_show_wait(BankPage.delete).click()

        # 确定
        self.wk.locator_show_wait(BankPage.delete_confirm).click()

    # 禁用仓库
    def disable_bank(self, new_bank_name):
        self.bank_refresh()

        logger.info(f"查询仓库名称然后禁用")
        self.search_bank(BankPage.res_name, new_bank_name, expect=new_bank_name)

        self.wk.locator_show_wait(BankPage.res_line).click()
        # 禁用
        self.wk.force_click(BankPage.disable)

        self.wk.force_click(BankPage.delete_sure)

    # 启用仓库
    def enable_bank(self, new_bank_name):
        self.bank_refresh()

        logger.info(f"查询仓库名称然后启用")
        self.search_bank(BankPage.res_name, new_bank_name, expect=new_bank_name)

        self.wk.locator_show_wait(BankPage.res_line).click()

        # 启用
        self.wk.force_click(BankPage.enable)

        self.wk.force_click(BankPage.delete_sure)
