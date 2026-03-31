from time import sleep
import allure
from element.all_page import *


class RetailManage:
    def __init__(self, login_key):
        # 实例化ui和api关键字
        self.wk = login_key

    with allure.step("流程代码路径：%s" % __file__):
        pass

    def retail_out(self):
        # 衔接用例时保证稳定性
        self.wk.refresh()
        self.wk.force_click(RetailPage.module)
        self.wk.force_click(RetailPage.Buyer)

    @allure.step("输入关键字查询零售出库单")
    def retail_search(self, goods_name):
        # ======================测试步骤=====================
        self.retail_out()
        self.wk.input(RetailPage.search_goods, goods_name)
        # 这里必须使用强制点击
        self.wk.force_click(RetailPage.search, 0)

    @allure.step("新增零售出库单")
    def retail_add(self, retail_name):
        # ======================测试步骤=====================
        self.retail_out()
        self.wk.force_click(RetailPage.add, 1)
        self.wk.force_click(RetailPage.member_drop)
        self.wk.force_click(RetailPage.member_drop_1)
        self.wk.force_click(RetailPage.detail, 2)
        self.wk.input_enter(RetailPage.good_name, retail_name)
        sleep(1)
        try:
            self.wk.force_click(RetailPage.good_name_list6)
        except:
            try:
                self.wk.force_click(RetailPage.good_name_list5)
            except:
                try:
                    self.wk.force_click(RetailPage.good_name_list4)
                except:
                    try:
                        self.wk.force_click(RetailPage.good_name_list3)
                    except:
                        self.wk.force_click(RetailPage.good_name_list7)
        self.wk.force_click(RetailPage.frame_sure)
        # self.wk.input_enter(RetailPage.good_stock, stock)
        self.wk.force_click(RetailPage.list_detail)
        self.wk.force_click(RetailPage.sure)
        # 断言是否新增成功

    @allure.step("修改零售出库单")
    def retail_edit(self):
        pass

    @allure.step("删除零售出库单")
    def retail_delete(self):
        pass
