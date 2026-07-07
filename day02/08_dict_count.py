#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
第 8 题：Counter 统计
SRE 场景：日志分析、错误码统计、IP 访问量统计
"""

from collections import Counter

# 模拟 Nginx access log 中的状态码
status_codes = [
    200, 200, 200, 200, 200, 200, 200, 200, 200,  # 9 个 200
    200, 200, 200, 200, 200, 200, 200,             # 7 个
    301,                                                # 1 个 301
    404, 404, 404,                                      # 3 个 404
    500, 500                                            # 2 个 500
]

# Counter 统计
counter = Counter(status_codes)
print("=== 状态码统计 ===")
for code, count in sorted(counter.items()):
    print(f"  {code}: {count} 次")

# most_common
print("\n=== Top 3 ===")
for code, count in counter.most_common(3):
    print(f"  {code}: {count} 次")

# 总数 / 比例
total = sum(counter.values())
print(f"\n总请求数: {total}")
print(f"成功率 (200): {counter[200] / total * 100:.1f}%")
print(f"错误率 (5xx): {counter[500] / total * 100:.1f}%")

# === IP 访问统计 ===
ips = [
    "10.0.1.10", "10.0.1.10", "10.0.1.11", "10.0.1.12",
    "10.0.1.10", "10.0.1.10", "10.0.1.11", "10.0.1.13"
]
ip_counter = Counter(ips)
print("\n=== IP 访问次数 ===")
for ip, count in ip_counter.most_common():
    print(f"  {ip}: {count} 次")

# === 单词统计 ===
text = "the quick brown fox jumps over the lazy dog the the"
word_counter = Counter(text.split())
print("\n=== 文本词频 ===")
for word, count in word_counter.most_common():
    print(f"  {word}: {count} 次")

# === Counter 运算 ===
c1 = Counter(a=3, b=1)
c2 = Counter(a=1, b=2)
print(f"\n=== Counter 运算 ===")
print(f"c1: {dict(c1)}")
print(f"c2: {dict(c2)}")
print(f"加法 c1+c2: {dict(c1 + c2)}")
print(f"减法 c1-c2: {dict(c1 - c2)}")
print(f"交集 c1&c2: {dict(c1 & c2)}")
