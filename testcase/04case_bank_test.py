# -*- coding:utf-8 -*-
# @Time : 2025/7/26 21:39
# @Author: Azure
# @File: test_case01.py
import allure
import pytest
from business_logic.bank_module import BankManage
from case_keys.tools_key import ToolsKey
from element.all_page import BankPage


# @pytest.mark.ERP
# @pytest.mark.debug
# @allure.epic("ERP")
# @allure.feature("Bank")
# @allure.story("bank 模块全流程UI测试")
# @allure.severity("normal")
# @pytest.mark.run(order=4)
class TestCase01:

    @allure.title("增删改查仓库操作")
    @pytest.mark.debug
    def test_case_curd_bank(self, login_fix):
        bank = BankManage(login_fix)

        bank_name = str(ToolsKey.random_number(5)) + "拼多多仓库"
        new_bank_name = ToolsKey.faker_data("name") + "的仓库"

        with allure.step("新增仓库"):
            bank.add_bank(bank_name, ToolsKey.faker_data("address"))
            with allure.step("查询仓库是否存在"):
                bank.search_bank(BankPage.bank_text, bank_name, expect=bank_name)

        with allure.step("编辑仓库"):
            bank.edit_bank(new_bank_name)
            with allure.step("查询仓库名字是否是编辑过后的"):
                bank.search_bank(BankPage.bank_text, new_bank_name, expect=new_bank_name)

        with allure.step("删除仓库"):
            bank.delete_bank(new_bank_name)
            with allure.step("查询仓库是否已删除"):
                bank.search_bank(BankPage.res_name, new_bank_name, not_exist=True)

    # @pytest.mark.skip()
    @allure.title("禁用和启用仓库操作")
    def test_case_disable_enable_bank(self, login_fix):
        bank = BankManage(login_fix)

        bank_name = str(ToolsKey.random_number(5)) + "拼多多仓库"

        with allure.step("新增仓库"):
            bank.add_bank(bank_name, ToolsKey.faker_data("address"))
            with allure.step("查询仓库是否存在"):
                bank.search_bank(BankPage.bank_text, bank_name, expect=bank_name)

        with allure.step("禁用仓库"):
            bank.disable_bank(bank_name)
            with allure.step("查询仓库是否已禁用"):
                bank.search_bank(BankPage.status, search_name=bank_name, expect="禁用")

        with allure.step("启用仓库"):
            bank.enable_bank(bank_name)
            with allure.step("查询仓库是否已启用"):
                bank.search_bank(BankPage.status, search_name=bank_name, expect="启用")
