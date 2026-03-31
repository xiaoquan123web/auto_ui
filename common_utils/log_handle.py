# -*- coding:utf-8 -*-
# @Time : 2025/6/12 19:42
# @Author: Azure
# @File: log_handle.py
import os

from loguru import logger

from config.inform_settings import LOG_LEVEL, RunConfig
from config.path_config import LOG_DIR


def capture_all_logs(level=LOG_LEVEL):
    logger.info("""
     _   _ ___      _   _   _ _____ ___ _____ _____ ____ _____ 
    | | | |_ _|    / \ | | | |_   _/ _ \_   _| ____/ ___|_   _|
    | | | || |    / _ \| | | | | || | | || | |  _| \___ \ | |  
    | |_| || |   / ___ \ |_| | | || |_| || | | |___ ___) || |  
     \___/|___| /_/   \_\___/  |_| \___/ |_| |_____|____/ |_| 
          Starting      ...     ...     ...
        """)
    log_path = os.path.join(LOG_DIR, "runtime_{time}_all.log")
    if level:
        # 设置生成日志文件，utf-8编码，每天0点切割，zip压缩，保留10天，异步写入
        logger.add(
            sink=log_path,
            level=LOG_LEVEL.upper(),
            rotation="00:00",
            retention="3 days",
            compression="zip",
            encoding="utf-8",
            enqueue=True,
            format="[{time:YYYY-MM-DD HH:mm:ss}] [ERP] [{level}] -> [{module}.{function} line:{line}] : {message}",
        )
    else:
        logger.add(
            sink=log_path,
            rotation="00:00",
            retention="3 days",
            compression="zip",
            encoding="utf-8",
            enqueue=True,
            format="[{time:YYYY-MM-DD HH:mm:ss}] [ERP] [{level}] -> [{module}.{function} line:{line}] : {message}",
        )
