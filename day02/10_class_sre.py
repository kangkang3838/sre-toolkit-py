#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
第 10 题：面向对象 —— SRE 服务健康检查
综合运用：类、继承、魔术方法
"""

import time


class Service:
    """服务基类"""

    def __init__(self, name, url, timeout=5):
        self.name = name
        self.url = url
        self.timeout = timeout
        self.last_check_time = None
        self.last_status = "unknown"

    def check(self):
        """子类必须实现"""
        raise NotImplementedError

    def is_healthy(self):
        """判断是否健康：状态码 200-399"""
        if self.last_status == "unknown":
            return False
        try:
            code = int(self.last_status)
            return 200 <= code < 400
        except (ValueError, TypeError):
            return False

    def __repr__(self):
        return f"<{self.__class__.__name__} {self.name} @ {self.url}>"

    def __str__(self):
        status = "✓" if self.is_healthy() else "✗"
        return f"{status} {self.name} ({self.last_status})"


class HTTPService(Service):
    """HTTP 服务健康检查"""

    def check(self):
        try:
            import requests
            resp = requests.get(self.url, timeout=self.timeout)
            self.last_check_time = time.time()
            self.last_status = str(resp.status_code)
            return self.is_healthy(), resp.elapsed.total_seconds()
        except ImportError:
            self.last_status = "no_requests_lib"
            return False, 0
        except Exception as e:
            self.last_status = f"error:{type(e).__name__}"
            return False, 0

    def __repr__(self):
        return f"<HTTPService {self.name} {self.url}>"


class TCPPortService(Service):
    """TCP 端口检查"""

    def __init__(self, name, host, port, timeout=5):
        super().__init__(name, f"tcp://{host}:{port}", timeout)
        self.host = host
        self.port = port

    def check(self):
        import socket
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(self.timeout)
        try:
            sock.connect((self.host, self.port))
            self.last_status = "open"
            self.last_check_time = time.time()
            return True, 0
        except (socket.timeout, ConnectionRefusedError, OSError) as e:
            self.last_status = f"closed:{type(e).__name__}"
            return False, 0
        finally:
            sock.close()


class Monitor:
    """服务监控集合"""

    def __init__(self):
        self.services = []

    def add(self, service):
        self.services.append(service)
        return self

    def check_all(self):
        """检查所有服务"""
        results = []
        for s in self.services:
            ok, latency = s.check()
            results.append({
                "name": s.name,
                "url": s.url,
                "status": s.last_status,
                "healthy": ok,
                "latency_ms": round(latency * 1000, 2) if latency else None
            })
        return results

    def report(self):
        """输出报告"""
        results = self.check_all()
        print(f"=== 监控报告 ({len(results)} 个服务) ===\n")
        for r in results:
            icon = "✓" if r["healthy"] else "✗"
            lat = f"{r['latency_ms']}ms" if r["latency_ms"] else "N/A"
            print(f"  [{icon}] {r['name']:20s} {r['url']:40s} {r['status']:8s} {lat}")

        healthy = sum(1 for r in results if r["healthy"])
        print(f"\n健康: {healthy}/{len(results)}")


def main():
    # 使用示例
    monitor = Monitor()

    # 添加 HTTP 服务
    monitor.add(HTTPService("百度", "https://www.baidu.com"))
    monitor.add(HTTPService("GitHub", "https://github.com"))

    # 添加 TCP 端口（本地测试）
    monitor.add(TCPPortService("本地 SSH", "127.0.0.1", 22))

    # 报告
    monitor.report()

    # 演示字符串/对象转换
    print("\n=== 字符串表示 ===")
    s = HTTPService("测试", "https://example.com")
    print(f"repr: {repr(s)}")
    print(f"str:  {str(s)}")


if __name__ == "__main__":
    main()
