#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
统一运行器：修复 Windows 终端编码问题
"""
import sys
import os

if sys.platform.startswith('win'):
    sys.stdout.reconfigure(encoding='utf-8')


def main():
    if len(sys.argv) < 2:
        print("用法: python run.py <script.py>")
        sys.exit(1)

    script = sys.argv[1]
    if not os.path.exists(script):
        print(f"文件不存在: {script}")
        sys.exit(1)

    print(f"===== 运行: {script} =====\n")
    with open(script, 'r', encoding='utf-8') as f:
        code = f.read()

    # 跳过 docstring 中的 shebang/encoding 行
    lines = code.split('\n')
    start = 0
    for i, line in enumerate(lines):
        if line.startswith('"""') or line.startswith("'''"):
            for j in range(i + 1, len(lines)):
                if lines[j].endswith('"""') or lines[j].endswith("'''"):
                    start = j + 1
                    break
            break

    exec('\n'.join(lines[start:]), {'__name__': '__main__', '__file__': script})


if __name__ == "__main__":
    main()
