# dprint - PDF 转图片并合并工具

一个用于将 PDF 文件转换为图片并合并的工具，支持自定义布局和 DPI 设置。

## 功能特性

- 将 PDF 文件转换为图片
- 支持自定义布局（行数 × 列数）
- 可调节 DPI 设置
- 自动添加图片间距
- 命令行界面，易于使用

## 安装

### 方法 1：从源码安装

```bash
# 克隆仓库
git clone https://github.com/yourusername/dprint.git
cd dprint

# 安装依赖
pip install -r requirements.txt

# 安装工具
pip install -e .
```

### 方法 2：直接运行

```bash
# 安装依赖
pip install Pillow pdf2image

# 直接运行
python main.py -i /path/to/pdfs -o output
```

## 使用方法

### 基本用法

```bash
# 基本转换
dprint -i /path/to/pdfs -o output

# 指定布局
dprint -i /path/to/pdfs -o output --layout 2 4

# 指定DPI
dprint -i /path/to/pdfs -o output --dpi 300
```

### 参数说明

- `-i, --input`: 输入文件夹路径，包含 PDF 文件
- `-o, --output`: 输出文件夹路径
- `--layout`: 布局设置，格式为"行数 列数"（默认: 4 2）
- `--rows`: 行数（与 --cols 一起使用）
- `--cols`: 列数（与 --rows 一起使用）
- `--dpi`: DPI 设置（默认: 200）

### 使用示例

```bash
# 将PDF文件夹转换为2行4列布局的图片
dprint -i /Users/wangjian/Desktop/huochepiao -o output --layout 2 4

# 使用3行2列布局，DPI为300
dprint -i /path/to/pdfs -o output --rows 3 --cols 2 --dpi 300

# 查看帮助
dprint --help
```

## 输出

工具会在指定的输出文件夹中生成合并后的图片文件，文件名格式为 `merged_1.png`、`merged_2.png` 等。

## 系统要求

- Python 3.8+
- 对于 pdf2image，需要安装 poppler：
  - macOS: `brew install poppler`
  - Ubuntu/Debian: `sudo apt-get install poppler-utils`
  - Windows: 下载 poppler 并添加到 PATH

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！
