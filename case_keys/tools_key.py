# -*- coding:utf-8 -*-
# @Time : 8/06/2023 4:15 pm

# @File: tools_key.py
import random
import time
from faker import Faker
from loguru import logger


class ToolsKey:

    # 生成随机数据封装
    @classmethod
    def faker_data(cls, data: str) -> str:
        """
        :param data:    fake.name()#随机生成姓名;  fake.address() #随机生成地址  fake.phone_number()#随机生成电话号码;
        fake.pystr() #随机生成字符串   fake.email()#随机生成邮箱地址;   fake.ssn() # 随机生成身份证
        :return: testdata
        """
        fake = Faker(locale='zh_CN')
        try:
            random_result = getattr(fake, data)()
            logger.debug(f'生成随机数据成功{random_result}')
            return str(random_result)
        except Exception as e:
            logger.error("造随机数据失败：" + str(e))

    # 生成时间
    @classmethod
    def format_time(cls, time_format: str) -> str:
        # format传值参考 "%Y%m%d%H%M%S"
        try:
            timestr = time.strftime(time_format)
            logger.debug(f'生成时间成功{timestr}')
            return timestr
        except Exception as e:
            logger.error("生成时间成功：" + str(e))
            raise ValueError('日期格式错误, 需要传入得格式类似 "%Y-%m-%d %H:%M:%S" ') from e

    # 获取时间戳
    @classmethod
    def time_stamp(cls) -> int:
        """
        :return: 获取精确毫秒时间戳,13位
        """
        millis = int(round(time.time() * 1000))
        logger.debug(f"获取时间戳{millis}")
        return millis

    # 随机几位数
    @classmethod
    def random_number(cls, data_len: int = None) -> int:
        number = None
        try:
            len_dict = {1: [1, 9], 2: [10, 99], 3: [100, 999], 4: [1000, 9999], 5: [10000, 99999], 6: [100000, 999999]}
            if data_len in len_dict:
                number = random.randint(*len_dict[data_len])
            else:
                number = random.randint(10000, 90000)
            logger.debug('生成随机几位数成功')
        except Exception as e:
            logger.debug(f'生成随机数失败：' + str(e))
        return number


def timestamp_strftime(timestamp, style="%Y-%m-%d %H:%M:%S"):
    """
    将时间戳转换为指定格式日期
    """
    try:
        if isinstance(timestamp, str):
            timestamp = eval(timestamp)
        return time.strftime(style, time.localtime(float(timestamp / 1000)))
    except Exception as e:
        return f"timestamp或者style格式错误：{e}"
