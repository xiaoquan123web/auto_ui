# -*- coding:utf-8 -*-
# @Time : 2023/1/10 19:46

# @File: all_page.py
from dataclasses import dataclass

"""
    ERP页面元素变量层
    用dataclass类变量的形式去管理元素 方法
"""


@dataclass
class LoginPage:
    # 自动登录
    auto_login = ["xpath", '/html/body/div/div/div[2]/div[1]/div/div[17]/div[2]/div/div[4]/div[3]/div/div']
    # 点击
    click = ["xpath", '/html/body/div/div/div[2]/div[1]/div/div[17]/div[2]/div/div[4]/div[1]/div/div[1]/div']
    # 再次点击
    again_click = ["xpath", '//*[@id="root"]/div/div[2]/div[1]/div/div[7]/div/div/div[4]']
    # 断言
    login_text = ["xpath", '//*[@id="app"]/div[1]/div/div[2]/div/div/div[1]/div[1]/div[1]/div[1]']

@dataclass
class ModulePage:
    # 点击管理
    management_button = ["xpath", '//*[@id="app"]/div[1]/div/div[1]/div[1]/div[1]/div/div[4]/div[1]']
    # 点击创建考核模板
    create_assess_template = ["xpath", '//*[@id="app"]/div[1]/div/div[2]/div/div/div/div/div[1]/div[1]/div[3]/div/div[1]/button/span']
    # 考核周期
    assess_cycle = ["xpath", '//*[@id="app"]/div[1]/div/div/div/div/div[2]/div[1]/div[2]/div/div/div[1]/div/span']





@dataclass
class RetailPage:
    """采购页面元素"""
    # 零售管理
    module = ["xpath", "//span[@title='零售管理']"]
    Buyer = ["text", "零售出库"]
    # 新增按钮
    add = ["css", ".ant-btn-primary>span"]  # 1
    member_drop = ["xpath", '//div[@id="organId"]/div/div/div[1]']  # 1
    member_drop_1 = ["css", '.ant-select-dropdown-menu-item-active']  # 1
    sure = ["css", ".ant-modal-footer>button:nth-child(3)"]

    # 条码输入框
    detail = ["css", '.ant-btn-icon-only']  # 2
    list_detail = ["xpath", '//*[@id="billModal"]/div/div[2]/div[2]/div/div/div/div[2]/label']  # 3
    good_name = ["xpath", '//input[@placeholder="请输入条码、名称、助记码等查询"]']
    good_name_list7 = ["xpath",
                       '/html/body/div[7]/div/div[2]/div/div[2]/div[2]/div[1]/div/div/div/div/div/div/div/div/table/tbody/tr/td[1]/span/label/span']
    good_name_list6 = ["xpath",
                       '/html/body/div[6]/div/div[2]/div/div[2]/div[2]/div[1]/div/div/div/div/div/div/div/div/table/tbody/tr/td[1]/span/label/span']
    good_name_list5 = ["xpath",
                       '/html/body/div[5]/div/div[2]/div/div[2]/div[2]/div[1]/div/div/div/div/div/div/div/div/table/tbody/tr/td[1]/span/label/span']
    good_name_list4 = ["xpath",
                       '/html/body/div[4]/div/div[2]/div/div[2]/div[2]/div[1]/div/div/div/div/div/div/div/div/table/tbody/tr/td[1]/span/label/span']
    good_name_list3 = ["xpath",
                       '/html/body/div[3]/div/div[2]/div/div[2]/div[2]/div[1]/div/div/div/div/div/div/div/div/table/tbody/tr/td[1]/span/label/span']
    # good_name_list1 = ["xpath",'//div[@id="app"]/../div[7]/div/div[2]/div/div/div[2]/div/div/div/div/div/div/div/div/div/table/tbody/tr/td/span/label/span']
    frame_sure = ["css", '.ant-modal-footer>div>button:nth-child(2)']
    good_stock = ["xpath", '//*[@id="billModal"]/div[1]/div[2]/div[2]/div/div[2]/div/div[14]/span']
    # 查询按钮
    search = ["css", ".ant-btn-primary>span"]  # 0
    # 查询出库单输入框
    search_goods = ["xpath", '//input[@placeholder="请输入条码、名称、助记码、规格、型号等信息"]']


@dataclass
class PurchasePage:
    """采购页面元素"""
    # 采购模块
    module = ["xpath", "//span[@title='采购管理']"]
    Buyer = ["text", "采购订单"]
    # 新增按钮
    add = ["css", ".ant-card>div>div>button"]
    # 供应商搜索框
    gys_drop = ["xpath", '//div[@id="organId"]/div/div/div[1]']
    # 供应商搜索结果1
    gys_drop_1 = ["css", '.ant-select-dropdown-menu-item-active']
    # 条码选择框
    detail = ["css", '.ant-btn-icon-only']  # 3
    list_detail = ["xpath", '//*[@id="billModal"]/div/div[2]/div[2]/div/div/div/div[2]/label']  # 3
    # 条码名称输入框
    tm_name = ["xpath", '//div[@id="_jet-7ypk7a-tbody"]/div/div/div[4]/span/div/span/div/div/div/div[1]']  # 3
    tm_name_list1 = ["xpath",
                     '/html/body/div[4]/div/div[2]/div/div[2]/div[2]/div/div/div/div/div/div/div/div/div/table/tbody/tr/td[1]/span/label/span']  # 3
    tm_name_list2 = ["xpath",
                     '/html/body/div[5]/div/div[2]/div/div[2]/div[2]/div/div/div/div/div/div/div/div/div/table/tbody/tr/td[1]/span/label/span']  # 3
    tm_name_niput = ["xpath",
                     '//input[@placeholder="请输入条码、名称、助记码等查询"]']  # 3
    # 商品名称
    pro_name = ["css", '.ant-select-dropdown-menu-item-selected']  # 2
    # 商品的金额
    pro_unit = ["xpath", '//*[@id="billModal"]/div/div[2]/div[2]/div/div/div/div[20]/label/input']
    pro_price = ["xpath", '//*[@id="billModal"]/div/div[2]/div[2]/div/div/div/div[21]/label/input']
    # 支付定金
    # pro_price = ["xpath", '//input[@placeholder="请输入支付订金"]']  # input
    # 保存
    sure = ["css", '.ant-modal-footer>button:nth-child(3)']  # input
    frame_sure = ["css", '.ant-modal-footer>div>button:nth-child(2)']  # input 2


@dataclass
class CustomerPage:
    """客户页面元素"""
    # 客户管理
    module = ["xpath", "//span[@title='基础资料']"]
    cust_module = ["text", "客户信息"]
    add_button = ["xpath", '//span[text()="新增"]']
    add_name = ["xpath", '//input[@placeholder="请输入名称"]']
    add_mobile = ["xpath", '//input[@placeholder="请输入手机号码"]']
    add_save = ["xpath", '//span[text()="保 存"]']


@dataclass
class VendorPage:
    """供应商页面元素"""
    # 客户管理
    base_info = ["xpath", "//span[@title='基础资料']"]
    ven_module = ["text", "供应商信息"]
    add_button = ["xpath", '//span[text()="新增"]']
    add_name = ["xpath", '//input[@placeholder="请输入名称"]']
    add_mobile = ["xpath", '//input[@placeholder="请输入手机号码"]']
    add_email = ["xpath", '//input[@placeholder="请输入电子邮箱"]']
    add_save = ["xpath", '//span[text()="保 存"]']

    search_button = ["xpath", '//input[@placeholder="请输入名称查询"]']
    search_result = ["xpath", '//a[text() = "编辑"]/../../../td[4]']
    search_result_box = ["xpath", '//a[text() = "编辑"]/../../../td/span/label']
    search_result_box2 = ["xpath", '//a[text() = "编辑"]/../../../td/span/label/span']
    disable_text_el = ["xpath", '//a[text() = "编辑"]/../../../td[13]/span']

    delete_vendor = ["xpath", '//a[text()="删除"]']
    edit_vendor = ["xpath", '//a[text()="编辑"]']
    disable_vendor = ["xpath", '//span[text()="禁用"]']
    delete_vendor_sure = ["xpath", '//span[text()="确 定"]']



@dataclass
class BankPage:
    # 银行模块
    base_info = ["xpath", "//span[@title='基础资料']"]
    bank_module = ["xpath", "//a[@title='仓库信息']"]
    add_button = ["css", ".table-operator > button:nth-child(1)"]
    add_bank_name = ["xpath", '//input[@placeholder="请输入仓库名称"]']
    add_bank_address = ["xpath", '//input[@placeholder="请输入仓库地址"]']
    query_name = ["xpath", '//input[@placeholder="请输入仓库名称查询"]']
    add_save = ["xpath", '//span[text()="保 存"]']
    delete = ["xpath", '//a[text()="删除"]']
    # 断言
    bank_text = ["css", '.ant-table-tbody>tr>td:nth-child(4)']

    # 仓库搜索结果名字
    res_name= ["css selector", '.ant-table-tbody>tr>td:nth-child(4)']

    # 编辑按钮
    edit_button = ["xpath", '//a[text()="编辑"]']

    # 删除确定
    delete_confirm = ["css", '.ant-btn-primary.ant-btn-sm']

    delete_sure = ["xpath", '//span[text()="确 定"]']

    # 勾选结果
    res_line = ["css", ".ant-checkbox-wrapper"]

    # 禁用
    disable = ["xpath", '//span[text()="禁用"]']

    # 启用
    enable = ["xpath", '//span[text()="启用"]']

    # 状态结果
    status = ["css", '.ant-table-tbody>tr>td:nth-child(11)>span']
