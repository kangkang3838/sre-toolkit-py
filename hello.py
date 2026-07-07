#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SRE Python 工具集 - 快速启动脚本
"""

__version__ = "0.1.0"
__author__ = "kangkang3838"

import sys
import platform


def main():
    print("=" * 50)
    print("Hello, SRE!")
    print(f"Python 版本: {sys.version}")
    print(f"运行平台: {platform.system()} {platform.release()}")
    print(f"本工具版本: {__version__}")
    print("=" * 50)


if __name__ == "__main__":
    main()
