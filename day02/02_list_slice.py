#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
第 2 题：列表与切片
SRE 场景：分析最近 7 天接口响应时间
"""

latencies = [120, 95, 230, 88, 310, 76, 145]  # 单位：ms
days = ["周一", "周二", "周三", "周四", "周五", "周六", "周日"]

# 基础操作
print(f"共 {len(latencies)} 天数据")
print(f"第一天延迟: {latencies[0]} ms")
print(f"最后一天延迟: {latencies[-1]} ms")
print(f"周五延迟: {latencies[4]} ms")

# 切片 [start:end:step]
print("\n=== 切片 ===")
print(f"前 3 天: {latencies[:3]}")
print(f"后 3 天: {latencies[-3:]}")
print(f"中间: {latencies[2:5]}")
print(f"反转: {latencies[::-1]}")

# 列表方法
print("\n=== 统计 ===")
print(f"最大: {max(latencies)} ms")
print(f"最小: {min(latencies)} ms")
print(f"平均: {sum(latencies)/len(latencies):.1f} ms")
print(f"排序后: {sorted(latencies)}")

# 找出异常（> 200ms）
print("\n=== 异常天数 ===")
for i, lat in enumerate(latencies):
    if lat > 200:
        print(f"  {days[i]}: {lat} ms  [WARNING] 超过 200ms")

# 添加新一天数据
latencies.append(180)
print(f"\n添加后: {latencies}")

# 删除第一天
latencies.pop(0)
print(f"删除第一天: {latencies}")
