#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
第 9 题：模块导入与包
演示 Python 模块的几种导入方式
"""

# 1. 标准库导入
import os
import sys
import json
from collections import Counter
from datetime import datetime, timedelta

print("=== 标准库 ===")
print(f"当前时间: {datetime.now()}")
print(f"1 小时后: {datetime.now() + timedelta(hours=1)}")
print(f"Python 路径: {sys.executable}")

# 2. 第三方库导入
import requests

print(f"\n=== 第三方库 ===")
print(f"requests 版本: {requests.__version__}")

# 3. from import
from requests.exceptions import RequestException, Timeout

# 4. 别名
import json as j

print(f"\n=== 别名导入 ===")
data = {"name": "sre", "version": "0.1"}
print(f"JSON: {j.dumps(data, ensure_ascii=False)}")

# 5. 自定义模块（用 __name__ 演示）
print(f"\n=== __name__ 演示 ===")
print(f"当前模块名: {__name__}")
print(f"当前文件: {__file__}")

# 6. 包导入示例（结构）
print(f"\n=== 包结构 ===")
print("""
推荐的项目包结构:
myproject/
├── mypackage/
│   ├── __init__.py        # 包标识
│   ├── module_a.py
│   └── subpackage/
│       ├── __init__.py
│       └── module_b.py
├── main.py
└── tests/
    └── test_module_a.py
""")

# 7. 动态导入
import importlib

print("=== 动态导入演示 ===")
math_module = importlib.import_module("math")
print(f"动态加载 math.pi: {math_module.pi:.4f}")
