# -*- coding:utf-8 -*-
# @Time : 2025/7/7 21:33
# @Author: Azure
# @File: index_page.py
"""
    ERP页面首页元素变量层
"""
from dataclasses import dataclass


@dataclass
class IndexPage:
    # 采购模块
    username = ["id", "loginName"]
