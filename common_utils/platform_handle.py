# -*- coding: utf-8 -*-
# @Time : 2023/07/25 11:44
# @Desc:  跨平台的支持allure，用于生成allure测试报告
import platform
import os
from typing import Text


class PlatformHandle:
    """跨平台的支持allure, webdriver"""

    @property
    def allure(self):
        if platform.system() == "Windows":
            cmd = "allure.bat"
            # 生成测试报告 --clean 覆盖路径，将上次的结果覆盖掉
            cmd2 = "{} generate {} -o {} --clean"
        else:
            cmd = "allure"
            # 生成测试报告 --clean 覆盖路径，将上次的结果覆盖掉
            cmd2 = "sudo {} generate {} -o {} --clean"
        return cmd, cmd2


def root_path():
    """ 获取 根路径 """
    path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return path


def ensure_path_sep(path: Text and str) -> Text:
    """兼容 windows 和 linux 不同环境的操作系统路径 """
    if "/" in path:
        path = os.sep.join(path.split("/"))

    if "\\" in path:
        path = os.sep.join(path.split("\\"))

    return root_path() + path


if __name__ == '__main__':
    plat = PlatformHandle()
    res = plat.allure[0]
    print(res)
    # a = ensure_path_sep('case_keys')
    a = root_path()
    print(a)
