from time import sleep
import allure
from element.all_page import *


class VendorManage:
    def __init__(self, login_key):
        # 实例化ui和api关键字
        self.wk = login_key

    with allure.step("流程代码路径：%s" % __file__):
        pass

    def goto_vendor(self):
        # 衔接用例时保证稳定性 点击进入供应商模块
        self.wk.refresh()
        self.wk.force_click(VendorPage.base_info)
        self.wk.force_click(VendorPage.ven_module)

    @allure.step("新增供应商")
    def add_vendor(self, vendor_name, mobile, email):
        self.goto_vendor()
        # 点击新增
        self.wk.force_click(VendorPage.add_button)

        # 输入供应商名
        self.wk.input(VendorPage.add_name, vendor_name)
        self.wk.input(VendorPage.add_mobile, mobile)
        self.wk.input(VendorPage.add_email, email)
        # 这里必须使用强制点击
        self.wk.force_click(VendorPage.add_save)
        sleep(1)
        # 对新增的供应商进行断言
        self.search_vendor(vendor_name)

    @allure.step("编辑供应商")
    def edit_vendor(self, vendor_name, mobile, email, new_name=None):
        self.goto_vendor()

        # 查询需要编辑的供应商
        self.search_vendor(vendor_name)

        # 点击编辑
        self.wk.force_click(VendorPage.edit_vendor)
        if new_name:
            # 输入供应商名
            self.wk.input(VendorPage.add_name, new_name)

        self.wk.input(VendorPage.add_mobile, mobile)
        self.wk.input(VendorPage.add_email, email)
        # 这里必须使用强制点击
        self.wk.force_click(VendorPage.add_save)
        sleep(1)

    @allure.step("查询供应商")
    def search_vendor(self, vendor_name):
        self.goto_vendor()
        # 断言存在或者断言不存在
        self.wk.input_enter(VendorPage.search_button, vendor_name)
        self.wk.assert_text(VendorPage.search_result, vendor_name)

    @allure.step("删除供应商")
    def delete_vendor(self, vendor_name):
        self.goto_vendor()

        # self.wk.input_enter(VendorPage.search_button, vendor_name)
        self.search_vendor(vendor_name)

        self.wk.force_click(VendorPage.search_result_box, 0)

        self.wk.force_click(VendorPage.delete_vendor)

        self.wk.force_click(VendorPage.delete_vendor_sure)

        # 断言元素是否不存在
        self.wk.assert_element_disappear(VendorPage.search_result)

    @allure.step("禁用供应商")
    def disable_vendor(self, vendor_name):
        self.goto_vendor()

        # 查询需要禁用的供应商
        self.search_vendor(vendor_name)

        sleep(1)
        self.wk.force_click(VendorPage.search_result_box2)

        self.wk.force_click(VendorPage.disable_vendor)

        self.wk.force_click(VendorPage.delete_vendor_sure)

        sleep(1)
        self.wk.assert_text(VendorPage.disable_text_el, "禁用")


class VipManage:
    pass
