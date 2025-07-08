#!/usr/bin/env python3
"""Setup script for dprint package."""

from setuptools import setup, find_packages

if __name__ == "__main__":
    setup(
        name="dprint",
        version="1.0.0",
        description="PDF转图片并合并工具",
        long_description=open("README.md").read(),
        long_description_content_type="text/markdown",
        author="Wang Jian",
        author_email="wangjian0504@gmail.com",
        url="https://github.com/wangjian0504/dprint",
        packages=find_packages(),
        install_requires=[
            "Pillow>=9.0.0",
            "pdf2image>=3.0.0",
        ],
        entry_points={
            "console_scripts": [
                "dprint=main:main",
            ],
        },
        python_requires=">=3.8",
        classifiers=[
            "Development Status :: 4 - Beta",
            "Intended Audience :: Developers",
            "License :: OSI Approved :: MIT License",
            "Programming Language :: Python :: 3",
            "Programming Language :: Python :: 3.8",
            "Programming Language :: Python :: 3.9",
            "Programming Language :: Python :: 3.10",
            "Programming Language :: Python :: 3.11",
            "Programming Language :: Python :: 3.12",
            "Programming Language :: Python :: 3.13",
        ],
        keywords=["pdf", "image", "merge", "convert"],
    )
