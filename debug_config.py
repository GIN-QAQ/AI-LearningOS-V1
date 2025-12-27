#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
调试配置信息
"""

import os
import sys

# 添加当前目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import BACKEND_HOST, BACKEND_PORT, BACKEND_URL, get_config_summary

# 检查环境变量
print("=== 环境变量检查 ===")
for key in os.environ:
    if key.startswith(('BACKEND_', 'OPENAI_')):
        print(f"{key} = {os.environ[key]}")

# 检查配置
print("\n=== 配置信息 ===")
print(f"BACKEND_HOST = {BACKEND_HOST}")
print(f"BACKEND_PORT = {BACKEND_PORT}")
print(f"BACKEND_URL = {BACKEND_URL}")

# 打印完整配置摘要
print("\n=== 配置摘要 ===")
config_summary = get_config_summary()
for key, value in config_summary.items():
    print(f"{key} = {value}")
