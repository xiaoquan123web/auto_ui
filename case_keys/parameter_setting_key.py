# -*- coding:utf-8 -*-
# @Time : 14/06/2023 10:19 pm
# @File: parameter_setting_key.py
import base64
from loguru import logger
from string import Template
import re


# 定义一个base64加密函数
def b64_encode(data) -> str:
    encode_data = str(data)
    encryption_data = str(base64.b64encode(encode_data.encode('utf-8')), 'utf-8')
    logger.info('正在加密数据')
    return encryption_data


# 定义一个base64解码函数
def b64_decode(data) -> str:
    decryption_data = base64.b64decode(data)
    decryption_data = str(decryption_data, 'utf-8')
    logger.info('正在解密数据')
    return decryption_data


def data_handle(obj, source):
    """
    递归处理字典、列表中的字符串，将${}占位符替换成source中的值
    """
    obj = eval_data_process(obj)
    if isinstance(obj, str):
        # 寻找${}， 在source中找到对应的关键字进行替换，如obj=${user_id}, 去寻找source中对应键user_id的值（假设user_id=1），使得obj=1
        obj = Template(obj).safe_substitute(source)
        # 寻找${python表达式}， 将Python表达式eval得出其具体值
        for func in re.findall('\\${(.*?)}', obj):
            obj = obj.replace('${%s}' % func, func)
            obj = eval_data_process(obj)
            return obj
        return eval_data_process(obj)
    elif isinstance(obj, list):
        for index, item in enumerate(obj):
            obj[index] = data_handle(item, source)
        return obj

    elif isinstance(obj, dict):
        for key, value in obj.items():
            obj[key] = data_handle(value, source)
        return obj

    else:
        return obj


# 将"[1,2,3]" 或者"{'k':'v'}" -> [1,2,3], {'k':'v'}
def eval_data(data):
    """
    执行一个字符串表达式，并返回其表达式的值
    """
    try:
        if hasattr(eval(data), "__call__"):
            return data
        else:
            return eval(data)
    except Exception:
        return data


def eval_data_process(data):
    """
    将数据中的字符串表达式处理后更新其值为表达式
    """
    # 如果目标数据是字符串，直接尝试eval
    if isinstance(data, str):
        data = eval_data(data)
    # 如果目标数据是列表，遍历列表的每一个数据，再用递归的方法处理每一个item
    if isinstance(data, list):
        for index, item in enumerate(data):
            data[index] = eval_data_process(eval_data(item))
    # 如果目标数据是字典，遍历字典的每一个值，再用递归的方法处理每一个value
    elif isinstance(data, dict):
        for key, value in data.items():
            data[key] = eval_data_process(eval_data(value))
    return data
