#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
第 3 题：字典与遍历
SRE 场景：服务器状态管理
"""

servers = {
    "web01": {"ip": "10.0.1.10", "status": "up", "cpu": 23.5},
    "web02": {"ip": "10.0.1.11", "status": "up", "cpu": 67.8},
    "web03": {"ip": "10.0.1.12", "status": "down", "cpu": 0.0},
    "db01":  {"ip": "10.0.2.10", "status": "up", "cpu": 45.2},
    "db02":  {"ip": "10.0.2.11", "status": "up", "cpu": 89.1},
}

# 基本操作
print(f"服务器总数: {len(servers)}")
print(f"web01 IP: {servers['web01']['ip']}")

# 安全的取值（key 不存在不报错）
print(f"\n不存在的主机: {servers.get('web99', {}).get('ip', 'N/A')}")

# 遍历 keys
print("\n=== 所有主机名 ===")
for name in servers:
    print(f"  - {name}")

# 遍历 items
print("\n=== 详细信息 ===")
for name, info in servers.items():
    print(f"  {name}: IP={info['ip']}, status={info['status']}, cpu={info['cpu']}%")

# 过滤 down 的服务器
print("\n=== 故障服务器 ===")
for name, info in servers.items():
    if info["status"] == "down":
        print(f"  [DOWN] {name} ({info['ip']})")

# 找出高负载 (> 70%)
print("\n=== 高负载服务器 (CPU > 70%) ===")
high_cpu = {n: i for n, i in servers.items() if i["cpu"] > 70}
for name, info in high_cpu.items():
    print(f"  [HIGH] {name}: {info['cpu']}%")

# 添加新服务器
servers["cache01"] = {"ip": "10.0.3.10", "status": "up", "cpu": 12.0}
print(f"\n添加 cache01 后总数: {len(servers)}")

# 统计
total = len(servers)
up = sum(1 for s in servers.values() if s["status"] == "up")
down = total - up
print(f"\n总计: {total} 台, UP: {up}, DOWN: {down}")
