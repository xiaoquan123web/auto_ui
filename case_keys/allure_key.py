# -*- coding:utf-8 -*-
# @Time : 8/06/2023 1:59 pm
# @File: allure_key.py
import os
import allure
import json

from loguru import logger


def allure_step_log(step: str, level=None):
    """
    无附件的操作步骤
    :param step: 步骤名称
    :return:
    """
    with allure.step(step):
        pass
    if level:
        level(step)
    else:
        logger.debug(step)


# @allure.step("动态描述信息")
def dynamic_description(uri, _type, ini_result, act_result, other=None):
    """
    :param uri: url
    :param _type: 请求方法
    :param ini_result: 预期结果
    :param act_result: 时间结果
    :param other: 描述
    :return: 整体描述
    """
    desc = "<font color='blue'>请求URL:</font>{}<Br/>" \
           "<font color='blue'>请求类型:</font>{}<Br/>" \
           "<font color='blue'>期望结果:</font>{}<Br/>" \
           "<font color='blue'>实际结果:</font>{}<Br/>" \
           "<font color='blue'>用例描述:</font>{}<Br/>" \
        .format(uri, _type, ini_result, act_result, other)
    # 动态生成描述信息
    allure.dynamic.description(desc)
    return desc


class AllureReportBeautiful:
    """
    美化allure测试报告
    """

    def __init__(self, allure_html_path=None, allure_results_path=None):
        """
        @param allure_results_path: allure保存测试结果集目录
        @param allure_html_path: allure生成的html报告的目录
        """
        self.allure_html_path = allure_html_path
        self.allure_results_path = allure_results_path

    # 设置报告窗口的标题
    def set_windows_title(self, new_title):
        """
        设置打开的 Allure 报告的浏览器窗口标题文案
        @param new_title:  需要更改的标题文案 【 原文案为：Allure Report 】
        @return:
        """
        report_title_filepath = os.path.join(self.allure_html_path, "index.html")
        # 定义为只读模型，并定义名称为: f
        with open(report_title_filepath, 'r+', encoding="utf-8") as f:
            # 读取当前文件的所有内容
            all_the_lines = f.readlines()
            f.seek(0)
            f.truncate()
            # 循环遍历每一行的内容，将 "Allure Report" 全部替换为 → new_title(新文案)
            for line in all_the_lines:
                f.write(line.replace("Allure Report", new_title))
            # 关闭文件
            f.close()

    def set_report_name(self, new_name):
        """
        修改Allure报告Overview的标题文案
        @param new_name:  需要更改的标题文案 【 原文案为：ALLURE REPORT 】
        @return:
        """
        title_filepath = os.path.join(self.allure_html_path, "widgets", "summary.json")
        # 读取summary.json中的json数据，并改写reportName
        with open(title_filepath, 'rb') as f:
            # 加载json文件中的内容给params
            params = json.load(f)
            # 修改内容
            params['reportName'] = new_name
            # 将修改后的内容保存在dict中
            new_params = params
        # 往summary.json中，覆盖写入新的json数据
        with open(title_filepath, 'w', encoding="utf-8") as f:
            json.dump(new_params, f, ensure_ascii=False, indent=4)

    def set_report_env_on_results(self, env_info):
        """
        在allure-results报告的根目录下生成一个写入了环境信息的文件：environment.properties(注意：不能放置中文，否则会出现乱码)
        @param env_info:  需要写入的环境信息
        @return:
        """

        with open(os.path.join(self.allure_results_path, "environment.properties"), 'w', encoding="utf-8") as f:
            for k, v in env_info.items():
                f.write('{}={}\n'.format(k, v))

    def set_report_env_on_html(self, env_info: dict):
        """
         在allure-html报告中往widgets/environment.json中写入环境信息,
            格式参考如下：[{"values":["Auto Test Report"],"name":"report_title"},{"values":["autotestreport_"]]
        """
        envs = []
        for k, v in env_info.items():
            envs.append({
                "name": k,
                "values": [v]
            })
        with open(os.path.join(self.allure_html_path, "widgets", "environment.json"), 'w', encoding="utf-8") as f:
            json.dump(envs, f, ensure_ascii=False, indent=4)

    # def allure_logo_change(allure_path, logo_path):
    """
    修改allure的logo
    步骤：
    1. 进入‘allure-x.x.x\config’ 目录，打开 ‘allure.yml’ 文件，在最下面增加一行 ‘- custom-logo-plugin ' ， 特别要注意层级关系。
    2. 复制logo到‘allure-x.x.x\plugins\custom-logo-plugin\static’ 文件夹
    3. 修改‘allure-x.x.x\plugins\custom-logo-plugin\static\styles.css’  文件 来配置logo，参考如下：
    .side-nav__brand {
      background: url('logo.svg') no-repeat left center !important;
      margin-left: 10px;
      height: 65px;
      width: 150px;
      background-size: contain !important;
    }
    .side-nav__brand span{
        display: none;
    }
    @param allure_path:  logo绝对路径
    @param logo_path:  logo绝对路径
    """
    # TODO 后续支持通过代码实现修改
    pass

# if __name__ == '__main__':
# a = AllureFileClean().get_case_count()
# print(a)
