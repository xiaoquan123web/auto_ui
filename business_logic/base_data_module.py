from time import sleep
import allure
from element.all_page import *


class CustomerManage:
    def __init__(self, login_key):
        # 实例化ui和api关键字
        self.wk = login_key

    with allure.step("流程代码路径：%s" % __file__):
        pass

    def pass_customer(self):
        # 衔接用例时保证稳定性
        self.wk.refresh()
        self.wk.force_click(CustomerPage.module)
        self.wk.force_click(CustomerPage.cust_module)

    @allure.step("新增客户")
    def add_customer(self, cust_name, mobile):
        # ======================测试步骤=====================
        self.pass_customer()
        # 点击新增
        self.wk.force_click(CustomerPage.add_button)

        # 输入客户名
        self.wk.input_enter(CustomerPage.add_name, cust_name)
        self.wk.input_enter(CustomerPage.add_mobile, mobile)
        # 这里必须使用强制点击
        self.wk.force_click(CustomerPage.add_save)

    @allure.step("新增客户")
    def search_customer(self, cust_name, mobile):
        # TODO
        pass


class VipManage:
    pass
