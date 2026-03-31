import pytest
import allure
from business_logic.vendor_module import VendorManage
from case_keys.tools_key import ToolsKey


# @pytest.mark.ERP
# @allure.epic("ERP")
# @allure.feature("vendor")
# @allure.story("供应商模块全流程测试")
# @allure.severity("normal")
# @pytest.mark.run(order=3)
class TestVendorAll:

    # @allure.title("增查删供应商")
    # def test_case_01(self, login_fix):
    #     # 实例化页面对象
    #     process = VendorManage(login_fix)
    #
    #     # 调用零售出库页面对象里面的方法
    #     vendorname = ToolsKey.faker_data("company")
    #
    #     process.add_vendor(vendorname, "10086100862", "test@163.com")
    #     process.delete_vendor(vendorname)

    @allure.title("增删改查供应商")
    def test_case_02(self, login_fix):
        # 实例化页面对象
        process = VendorManage(login_fix)

        # 调用零售出库页面对象里面的方法
        vendorname = ToolsKey.faker_data("company")
        vendorname_new = ToolsKey.faker_data("company") + "test增查改查供应商"

        #
        process.add_vendor(vendorname, "10086100862", "test@163.com")
        process.edit_vendor(vendorname, "10086100862", "test@163.com", vendorname_new)
        process.search_vendor(vendorname_new)

        process.disable_vendor(vendorname_new)

        process.delete_vendor(vendorname_new)

    # @allure.title("增查改查删除供应商")
    # def test_case_03(self, login_fix):
    #     # 实例化页面对象
    #     process = VendorManage(login_fix)
    #
    #     # 调用零售出库页面对象里面的方法
    #     vendorname = ToolsKey.faker_data("company")
    #     vendorname_new = ToolsKey.faker_data("company") + "test增查改查删除供应商"
    #
    #     process.add_vendor(vendorname, "10086100862", "test@163.com")
    #     process.edit_vendor(vendorname, "10086100862", "test@163.com", vendorname_new)
    #     process.search_vendor(vendorname_new)
    #
    #     process.delete_vendor(vendorname_new)

    # @allure.title("增查改查禁用供应商")
    # def test_case_04(self, login_fix):
    #     # 实例化页面对象
    #     process = VendorManage(login_fix)
    #
    #     # 调用零售出库页面对象里面的方法
    #     vendorname = ToolsKey.faker_data("company")
    #
    #     process.add_vendor(vendorname, "10086100862", "test@163.com")
    #     process.edit_vendor(vendorname, "10086100862", "test@163.com", "20250716测试用户")
    #     process.search_vendor("20250716测试用户")
    #     process.disable_vendor("20250716测试用户")
