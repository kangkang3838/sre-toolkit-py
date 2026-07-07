#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
第 7 题：列表推导式
SRE 场景：处理监控数据
"""

# 原始数据：50 个接口的响应时间（ms）
import random
random.seed(42)

latencies = [random.randint(50, 500) for _ in range(50)]

print("=== 原始数据样本（前 10 个）===")
print(latencies[:10])

# 1. 过滤慢请求（> 200ms）
slow = [x for x in latencies if x > 200]
print(f"\n慢请求 (>200ms): {len(slow)} 个")
print(f"  样本: {slow[:10]}")

# 2. 把毫秒转秒
seconds = [x / 1000 for x in slow]
print(f"\n慢请求转秒: {[f'{s:.3f}' for s in seconds[:5]]}")

# 3. 标记状态
status = ["SLOW" if x > 200 else "FAST" for x in latencies]
print(f"\n状态分布: SLOW={status.count('SLOW')}, FAST={status.count('FAST')}")

# 4. 二维列表
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [n for row in matrix for n in row]
print(f"\n扁平化: {flat}")

# 5. 字典推导式
latency_status = {i: ("SLOW" if lat > 200 else "FAST") for i, lat in enumerate(latencies)}
slow_indexes = [i for i, s in latency_status.items() if s == "SLOW"]
print(f"\n慢请求索引（前 5）: {slow_indexes[:5]}")

# 6. 集合推导式（去重）
unique_buckets = {"SLOW" if x > 200 else "MEDIUM" if x > 100 else "FAST" for x in latencies}
print(f"\n所有状态类别: {unique_buckets}")

# 7. 带条件的复杂推导式
bucket_count = {
    "fast": len([x for x in latencies if x < 100]),
    "medium": len([x for x in latencies if 100 <= x <= 200]),
    "slow": len([x for x in latencies if x > 200])
}
print(f"\n分桶统计: {bucket_count}")
