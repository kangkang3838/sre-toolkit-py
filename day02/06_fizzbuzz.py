#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
第 6 题：FizzBuzz 经典面试题
要求：打印 1-100
  - 3 的倍数打印 "Fizz"
  - 5 的倍数打印 "Buzz"
  - 15 的倍数打印 "FizzBuzz"
  - 其他打印数字
"""


def fizzbuzz(n):
    if n % 15 == 0:
        return "FizzBuzz"
    elif n % 3 == 0:
        return "Fizz"
    elif n % 5 == 0:
        return "Buzz"
    else:
        return str(n)


def main():
    print("=== FizzBuzz 1-100 ===")
    results = []
    for i in range(1, 101):
        results.append(fizzbuzz(i))

    # 每行 10 个
    for i in range(0, 100, 10):
        print("  ".join(results[i:i+10]))

    # 计数验证
    fb_count = sum(1 for r in results if r == "FizzBuzz")
    f_count = sum(1 for r in results if r == "Fizz")
    b_count = sum(1 for r in results if r == "Buzz")
    num_count = sum(1 for r in results if r.isdigit())

    print(f"\n=== 验证 ===")
    print(f"FizzBuzz (15 倍数): {fb_count} 个（应为 6）")
    print(f"Fizz (3 倍数不含 15): {f_count} 个（应为 27）")
    print(f"Buzz (5 倍数不含 15): {b_count} 个（应为 14）")
    print(f"普通数字: {num_count} 个（应为 53）")
    print(f"总数: {fb_count + f_count + b_count + num_count}（应为 100）")


if __name__ == "__main__":
    main()
