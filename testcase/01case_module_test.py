import allure
import pytest
from business_logic.insert_module import AddTemplate


@pytest.mark.ERP
@allure.epic("ERP")
@allure.feature("customer")
@allure.story("考核模板")
@allure.severity("normal")
@pytest.mark.run(order=1)
class TestCustomerAll:

    @allure.title("编辑考核模板")
    def test_case_01(self, login_fix):
        # 实例化页面对象
        add_template = AddTemplate(login_fix)
        # 新增考核模板
        add_template.add_template()
