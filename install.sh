#!/bin/bash

echo "=== dprint 安装脚本 ==="

# 检查Python版本
python_version=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
echo "Python版本: $python_version"

# 安装依赖（处理SSL问题）
echo "正在安装依赖..."
pip install --trusted-host pypi.org --trusted-host pypi.python.org --trusted-host files.pythonhosted.org Pillow pdf2image

# 构建包
echo "正在构建包..."
python setup.py sdist bdist_wheel

# 安装包
echo "正在安装dprint..."
pip install dist/dprint-1.0.0-py3-none-any.whl

echo "=== 安装完成 ==="
echo "现在可以使用以下命令:"
echo "  dprint --help"
echo "  dprint -i /path/to/pdfs -o output"
