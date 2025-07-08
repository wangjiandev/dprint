#!/usr/bin/env python3
"""Build script for dprint package."""

import os
import subprocess
import sys
from pathlib import Path


def run_command(cmd, description):
    """运行命令并处理错误"""
    print(f"正在{description}...")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"错误: {description}失败")
        print(f"错误信息: {result.stderr}")
        sys.exit(1)
    print(f"✓ {description}完成")
    return result.stdout


def main():
    """主函数"""
    print("=== dprint 打包工具 ===")

    # 检查必要文件
    required_files = [
        "main.py",
        "pyproject.toml",
        "setup.py",
        "requirements.txt",
        "README.md",
    ]
    for file in required_files:
        if not os.path.exists(file):
            print(f"错误: 缺少必要文件 {file}")
            sys.exit(1)

    # 清理旧的构建文件
    print("清理旧的构建文件...")
    for pattern in ["build/", "dist/", "*.egg-info/"]:
        if os.path.exists(pattern):
            run_command(f"rm -rf {pattern}", "清理")

    # 构建包
    run_command("python setup.py sdist bdist_wheel", "构建包")

    # 检查构建结果
    dist_dir = Path("dist")
    if dist_dir.exists():
        files = list(dist_dir.glob("*"))
        print(f"\n构建完成！生成的文件:")
        for file in files:
            print(f"  - {file}")
    else:
        print("错误: 构建失败，没有生成dist目录")
        sys.exit(1)

    print("\n=== 安装说明 ===")
    print("要安装此包，请运行:")
    print("  pip install dist/dprint-1.0.0.tar.gz")
    print("\n或者安装wheel包:")
    print("  pip install dist/dprint-1.0.0-py3-none-any.whl")

    print("\n=== 使用说明 ===")
    print("安装后，可以使用以下命令:")
    print("  dprint -i /path/to/pdfs -o output")
    print("  dprint --help")


if __name__ == "__main__":
    main()
