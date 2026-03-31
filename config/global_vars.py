# -*- coding: utf-8 -*-
# @Time : 2023/07/25 10:43

# @File: o_datainfo.py

# 定义一个全局变量，用于存储运行过程中相关数据
GLOBAL_VARS = {}

ENV_VARS = {
    "common": {
        "report_title": "UIAUTO REPORT",
        "project_name": "AUTOTEST",
        "tester": "Azure",
        "department": "AZURE",
        "host": "azure2025.natapp1"
    },
    "test":{
        "host": "http://azure2025.natapp.cc/dashboard/analysis",
        "test_cap": "satge测试用户"
    },
    "stage": {
        "host": "https://azure2025.natapp1.cc/dashboard/analysis",
        "test_cap": "satge测试用户"
    },

}
# 登录页链接
# LOGIN_URL = 'http://azure2025.natapp1.cc'
LOGIN_URL = 'https://login.dingtalk.com/oauth2/challenge.htm?redirect_uri=https%3A%2F%2Fapp58778.eapps.dingtalkcloud.com%2Fv2%2Findex.html%23%2Flogin%3FcorpId%3Dding8b3d719c932b311dacaaa37764f94726&response_type=code&client_id=suiteiohfa4dejqxq65ig&scope=openid&prompt=consent'
# LOGIN_URL = 'http://192.168.31.150:8080'
# 用户名
USERNAME = "jsh"
# 密码
PASSWD = "jsh0123"
CODE = "041123"
