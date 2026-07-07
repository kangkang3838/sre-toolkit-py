#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
第 4 题：四则运算计算器
SRE 场景：写一个 SRE 常用的快速数值计算工具
"""


def calc(a, b, op):
    """四则运算"""
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            raise ZeroDivisionError("除数不能为零")
        return a / b
    else:
        raise ValueError(f"不支持的运算符: {op}")


def main():
    # 测试用例
    print("=== 基础运算 ===")
    print(f"10 + 5 = {calc(10, 5, '+')}")
    print(f"10 - 5 = {calc(10, 5, '-')}")
    print(f"10 * 5 = {calc(10, 5, '*')}")
    print(f"10 / 5 = {calc(10, 5, '/')}")

    # 异常处理
    print("\n=== 异常场景 ===")
    try:
        calc(10, 0, "/")
    except ZeroDivisionError as e:
        print(f"[ERR] {e}")

    try:
        calc(10, 5, "%")
    except ValueError as e:
        print(f"[ERR] {e}")

    # SRE 实战场景：计算磁盘使用率
    print("\n=== SRE 实战：磁盘使用率 ===")
    total_gb = 500
    used_gb = 380
    usage = (used_gb / total_gb) * 100
    print(f"磁盘 {used_gb}GB / {total_gb}GB = {usage:.1f}%")
    if usage > 80:
        print("[ALERT] 磁盘使用率超过 80%!")

    # SRE 实战：内存使用率（相减）
    total_mem = 16384  # MB
    free_mem = 4096
    used_mem = calc(total_mem, free_mem, "-")
    mem_usage = (used_mem / total_mem) * 100
    print(f"内存 {used_mem}MB / {total_mem}MB = {mem_usage:.1f}%")


if __name__ == "__main__":
    main()
