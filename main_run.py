# -*- coding:utf-8 -*-
# @Time : 2023/1/11 10:01

# @File: main_run.py
import argparse
import pytest
from loguru import logger
from case_keys.allure_key import AllureReportBeautiful
from common_utils.files_handle import copy_file
from common_utils.log_handle import capture_all_logs
from common_utils.platform_handle import PlatformHandle
from common_utils.send_result_handle import send_result
from config.global_vars import ENV_VARS
from config.inform_settings import RunConfig
from config.path_config import *


def generate_allure_report():
    """
    通过allure生成html测试报告，并对报告进行美化
    """
    # ----------------START: 判断运行的平台，是linux还是windows，执行不同的allure命令----------------
    plat = PlatformHandle()
    allure_path = os.path.join(LIB_DIR, [i for i in os.listdir(LIB_DIR) if i.startswith("allure")][0], "bin")
    cmd = plat.allure[1].format(os.path.join(allure_path, plat.allure[0]), ALLURE_RESULTS_DIR, ALLURE_HTML_DIR)
    os.popen(cmd).read()

    # ----------------START: 美化allure测试报告 ------------------------------------------
    # 设置打开的 Allure 报告的浏览器窗口标题文案
    AllureReportBeautiful(allure_html_path=ALLURE_HTML_DIR).set_windows_title(
        new_title=ENV_VARS["common"]["project_name"])
    # 修改Allure报告Overview的标题文案

    AllureReportBeautiful(allure_html_path=ALLURE_HTML_DIR).set_report_name(
        new_name=ENV_VARS["common"]["report_title"])

    # 在allure-html报告中往widgets/environment.json中写入环境信息
    env_info = ENV_VARS["common"]
    env_info["run_env"] = env_info["host"]
    AllureReportBeautiful(allure_html_path=ALLURE_HTML_DIR).set_report_env_on_html(
        env_info=env_info)
    # ----------------END: 美化allure测试报告 ------------------------------------------
    # ----------------START: 压缩allure测试报告，方便后续发送压缩包------------------------------------------
    # 复制http_server.exe以及双击打开Allure报告.bat，以便windows环境下，直接打开查看allure html报告
    allure_config_path = os.path.join(CONF_DIR, "allure_config")
    copy_file(src_file_path=os.path.join(allure_config_path,
                                         [i for i in os.listdir(allure_config_path) if i.endswith(".exe")][0]),
              dest_dir_path=ALLURE_HTML_DIR)
    copy_file(src_file_path=os.path.join(allure_config_path,
                                         [i for i in os.listdir(allure_config_path) if i.endswith(".bat")][0]),
              dest_dir_path=ALLURE_HTML_DIR)

    attachment_path = os.path.join(REPORT_DIR, f'autotest_report.zip')
    # cp报告环境文件
    copy_file(env_path, ALLURE_RESULTS_DIR)
    # zip_file(in_path=ALLURE_HTML_DIR, out_path=attachment_path)
    # ----------------END: 压缩allure测试报告，方便后续发送压缩包------------------------------------------
    return ALLURE_HTML_DIR, attachment_path


def run(m, driver_type):
    try:
        # ------------------------ 捕获日志----------------------------
        capture_all_logs()
        # ------------------------ 设置全局变量 ------------------------
        # 设置当前运行的浏览器驱动类型
        RunConfig.driver_type = driver_type

        logger.debug(f"命令行参数传递的驱动类型：{RunConfig.driver_type}")
        # ------------------------ pytest执行测试用例 ------------------------
        arg_list = ["-v", f"--maxfail={RunConfig.max_fail}", f"--reruns={RunConfig.rerun}",
                    f"--reruns-delay={RunConfig.reruns_delay}"]

        arg_list.append(f"-m {m}")
        logger.debug(f"命令行参数传递的用例标签：{m}")

        # 指定allure报告的路径
        arg_list.extend([f'--alluredir={ALLURE_RESULTS_DIR}', '--clean-alluredir'])

        pytest.main(args=arg_list)

        report_path, attachment_path = generate_allure_report()
        # ------------------------ 发送测试结果 ------------------------
        send_result(report_path=report_path, attachment_path=attachment_path)
        # logger.debug('发送测试报告成功')
    except Exception as e:
        raise e


if __name__ == '__main__':
    # 定义命令行参数
    parser = argparse.ArgumentParser(description="框架主入口")
    parser.add_argument("-m", default=None, help="选择需要运行的用例：python.ini配置的标签名称")
    parser.add_argument("-env", default="test", help="选择需要运行的用例：python.ini配置的标签名称")
    parser.add_argument("-driver", default="chrome-headless", nargs='*',
                        help="浏览器驱动类型配置，支持如下类型：chrome,edge,chrome-headless")
    args = parser.parse_args()
    run(m='ERP', driver_type="chrome")
    # run(m='ERP', driver_type="chrome")
    # run(m='debug', driver_type="chrome")

"""
pytest相关参数：以下也可通过pytest.ini配置
     --reruns: 失败重跑次数
     --reruns-delay 失败重跑间隔时间
     --count: 重复执行次数
    -v: 显示错误位置以及错误的详细信息
    -s: 等价于 pytest --capture=no 可以捕获print函数的输出
    -q: 简化输出信息
    -m: 运行指定标签的测试用例
    -x: 一旦错误，则停止运行
    --maxfail: 设置最大失败次数，当超出这个阈值时，则不会在执行测试用例
    "--reruns=3", "--reruns-delay=2"
    -s：这个选项表示关闭捕获输出，即将输出打印到控制台而不是被 pytest 截获。这在调试测试时很有用，因为可以直接查看打印的输出。

    --cache-clear：这个选项表示在运行测试之前清除 pytest 的缓存。缓存包括已运行的测试结果等信息，此选项可用于确保重新执行所有测试。

    --capture=sys：这个选项表示将捕获标准输出和标准错误输出，并将其显示在 pytest 的测试报告中。

    --self-contained-html：这个选项表示生成一个独立的 HTML 格式的测试报告文件，其中包含了所有的样式和资源文件。这样，您可以将该文件单独保存，在没有其他依赖的情况下查看测试结果。

    --reruns=0：这个选项表示在测试失败的情况下不重新运行测试。如果设置为正整数，例如 --reruns=3，会在测试失败时重新运行测试最多 3 次。

    --reruns-delay=5：这个选项表示重新运行测试的延迟时间，单位为秒。默认情况下，如果使用了 --reruns 选项，pytest 会立即重新执行失败的测试。如果指定了 --reruns-delay，pytest 在重新运行之前会等待指定的延迟时间。

    -p no:faulthandler 是 pytest 的命令行选项之一，用于禁用 pytest 插件 faulthandler。

    faulthandler 是一个 pytest 插件，它用于跟踪和报告 Python 进程中的崩溃和异常情况。它可以在程序遇到严重错误时打印堆栈跟踪信息，并提供一些诊断功能。

    使用 -p no:faulthandler 选项可以禁用 faulthandler 插件的加载和运行。这意味着 pytest 将不会使用该插件来处理和报告崩溃和异常情况。如果您确定不需要 faulthandler 插件的功能，或者遇到与其加载有关的问题，可以使用这个选项来禁用它。

    请注意，-p no:faulthandler 选项只会禁用 faulthandler 插件，其他可能存在的插件仍然会正常加载和运行。如果您想禁用所有插件，可以使用 -p no:all 选项。

 allure相关参数：
    –-alluredir这个选项用于指定存储测试结果的路径
"""
