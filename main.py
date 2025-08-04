"""dprint 脚本主模块:PDF转图片并合并工具"""

import os
import math
import argparse
import sys
from PIL import Image
from pdf2image import convert_from_path


def merge_pdf2image(
    input_files: list[str], output_dir: str, layout=(4, 2), dpi=200, didi=False
):
    """
    合并多个PDF文件,每页A4显示1个PDF页面,缩小50%,靠左上角
    """
    # 创建输出目录
    os.makedirs(output_dir, exist_ok=True)

    images_all = []
    for input_file in input_files:
        print(f"正在处理: {input_file}")
        images = convert_from_path(input_file, dpi=dpi)
        images_all.extend(images)

    if didi:
        images_all = [
            im.crop((0, 0, im.width, im.height // 2 - 40)) for im in images_all
        ]

    # 总数
    total_images = len(images_all)
    print(f"总共 {total_images} 页")

    # 计算每个合并图片包含的页数
    rows, cols = layout
    pages_per_image = rows * cols

    # 计算需要多少个合并图片
    num_merged_images = math.ceil(total_images / pages_per_image)

    # 获取单页图片尺寸
    single_page_width, single_page_height = images_all[0].size

    # 添加间距
    spacing = 160  # 间距像素

    # 计算合并后图片的尺寸（包含间距）
    merged_width = single_page_width * cols + spacing * (cols - 1)
    merged_height = single_page_height * rows + spacing * (rows - 1)

    for i in range(num_merged_images):
        # 创建新的空白图片
        merged_image = Image.new("RGB", (merged_width, merged_height), "white")
        # 计算当前合并图片的页码范围
        start_idx = i * pages_per_image
        end_idx = min((i + 1) * pages_per_image, len(images_all))
        for j in range(start_idx, end_idx):
            # 计算当前页在合并图片中的位置
            position_in_image = j - start_idx
            row = position_in_image // cols
            col = position_in_image % cols

            # 计算粘贴位置（包含间距）
            x = col * (single_page_width + spacing)
            y = row * (single_page_height + spacing)

            # 将单页图片粘贴到合并图片中
            merged_image.paste(images_all[j], (x, y))
        # 保存合并后的图片
        output_path = os.path.join(output_dir, f"merged_{i+1}.png")
        merged_image.save(output_path)
        print(f"已保存: {output_path}")
    print(f"转换完成,共生成 {num_merged_images} 张合并图片。")


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description="PDF转图片并合并工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  python main.py -i /path/to/pdfs -o output
  python main.py -i /path/to/pdfs -o output --layout 2 4 --dpi 300
  python main.py -i /path/to/pdfs -o output --rows 3 --cols 2
  python main.py -i /path/to/pdfs -o output --didi
        """,
    )

    parser.add_argument(
        "-i", "--input", required=True, help="输入文件夹路径,包含PDF文件"
    )

    parser.add_argument("-o", "--output", required=True, help="输出文件夹路径")

    parser.add_argument(
        "--layout",
        nargs=2,
        type=int,
        default=[4, 2],
        metavar=("ROWS", "COLS"),
        help="布局设置：行数 列数 (默认: 4 2)",
    )

    parser.add_argument("--rows", type=int, help="行数 (与 --cols 一起使用)")

    parser.add_argument("--cols", type=int, help="列数 (与 --rows 一起使用)")

    parser.add_argument("--dpi", type=int, default=200, help="DPI设置 (默认: 200)")

    parser.add_argument(
        "--didi", type=bool, default=False, help="是否裁剪下半部分(滴滴的发票有问题)"
    )

    args = parser.parse_args()

    # 检查输入路径
    if not os.path.exists(args.input):
        print(f"错误: 输入路径不存在: {args.input}")
        sys.exit(1)

    # 获取布局设置
    if args.rows and args.cols:
        layout = (args.rows, args.cols)
    else:
        layout = tuple(args.layout)

    # 获取输入文件夹中的所有PDF文件
    input_files = []
    for f in os.listdir(args.input):
        if f.lower().endswith(".pdf"):
            input_files.append(os.path.join(args.input, f))

    if not input_files:
        print(f"错误: 在 {args.input} 中没有找到PDF文件")
        sys.exit(1)

    print(f"找到 {len(input_files)} 个PDF文件")
    print(f"布局设置: {layout[0]}行 x {layout[1]}列")
    print(f"DPI设置: {args.dpi}")

    # 执行转换
    merge_pdf2image(input_files, args.output, layout, args.dpi, args.didi)


if __name__ == "__main__":
    main()
