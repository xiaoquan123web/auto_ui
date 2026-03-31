import pytest
import allure
from business_logic.base_data_module import CustomerManage
from case_keys.tools_key import ToolsKey

# @pytest.mark.ERP
# @allure.epic("ERP")
# @allure.feature("customer")
# @allure.story("客户模块全流程测试")
# @allure.severity("normal")
# @pytest.mark.run(order=2)
class TestCustomerAll:

    @allure.title("增删改查客户")
    def test_case_01(self, login_fix):
        # 实例化页面对象
        cut_process = CustomerManage(login_fix)
        # 调用零售出库页面对象里面的方法
        cutname = ToolsKey.faker_data("name")
        cut_process.add_customer(cutname, "10086100861")
