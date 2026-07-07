#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
第 5 题：函数与参数
SRE 场景：写一个解析 Nginx access 日志行的函数
"""

# 位置参数、默认参数、关键字参数
def parse_log_line(line, level="INFO", timestamp=None):
    """
    解析日志行
    :param line: 日志内容
    :param level: 日志级别，默认 INFO
    :param timestamp: 时间戳
    :return: 解析结果字典
    """
    if timestamp is None:
        import datetime
        timestamp = datetime.datetime.now().isoformat()

    return {
        "ts": timestamp,
        "level": level,
        "msg": line.strip()
    }


# *args 可变位置参数
def summarize_logs(*lines, prefix="[LOG]"):
    """汇总多条日志"""
    print(f"=== 日志汇总 ({len(lines)} 条) ===")
    for i, line in enumerate(lines, 1):
        print(f"{prefix} #{i}: {line}")


# **kwargs 可变关键字参数
def make_config(**kwargs):
    """生成配置字典"""
    config = {"version": "1.0"}
    config.update(kwargs)
    return config


# 调用示例
print("=== 单条日志 ===")
log1 = parse_log_line("服务启动成功")
print(log1)

log2 = parse_log_line("数据库连接失败", level="ERROR")
print(log2)

print("\n=== 多条日志 ===")
summarize_logs("服务启动", "收到请求", "返回 200", prefix=">>>")

print("\n=== 配置生成 ===")
config = make_config(host="0.0.0.0", port=8080, debug=True)
print(config)

# 类型提示（Python 3.5+）
def check_service(url: str, timeout: int = 5) -> dict:
    """健康检查（类型提示版）"""
    return {
        "url": url,
        "timeout": timeout,
        "status": "checked"
    }

print("\n=== 类型提示 ===")
print(check_service("https://example.com", timeout=10))
