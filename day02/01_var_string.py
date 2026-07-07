#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
第 1 题：变量与 f-string 格式化
SRE 场景：输出服务器基本信息
"""

# 定义变量
hostname = "web01"
ip = "10.0.1.10"
os_name = "CentOS 7"
cpu_usage = 23.5  # 百分比
uptime_days = 120


# 方法 1：f-string（推荐，Python 3.6+）
print("=== 方法 1：f-string ===")
print(f"主机名:     {hostname}")
print(f"IP 地址:    {ip}")
print(f"操作系统:   {os_name}")
print(f"CPU 使用率: {cpu_usage}%")
print(f"运行天数:   {uptime_days} 天")


# 方法 2：str.format()
print("\n=== 方法 2：str.format() ===")
print("主机 {} 的 IP 是 {}, CPU 使用率 {:.1f}%".format(
    hostname, ip, cpu_usage
))


# 方法 3：% 格式化（旧式写法，了解即可）
print("\n=== 方法 3：% 格式化 ===")
print("主机 %s, OS: %s" % (hostname, os_name))


# 数字格式化小技巧
print("\n=== 数字格式化 ===")
print(f"CPU: {cpu_usage:.1f}%")    # 保留 1 位小数
print(f"运行天数: {uptime_days:>5d} 天")  # 右对齐，宽度 5
print(f"运行天数: {uptime_days:<5d} 天")  # 左对齐
