"""dprint 脚本主模块：打印欢迎信息。"""

import os
import math
from PIL import Image
from pdf2image import convert_from_path


def merge_pdf2image(input_files: list[str], output_dir: str, layout=(4, 2), dpi=200):
    """
    合并多个PDF文件，每页A4显示1个PDF页面，缩小50%，靠左上角
    """
    # 创建输出目录
    os.makedirs(output_dir, exist_ok=True)

    images_all = []
    for input_file in input_files:
        images = convert_from_path(input_file, dpi=dpi)
        images_all.extend(images)

    # 总数
    total_images = len(images_all)

    # 计算每个合并图片包含的页数
    rows, cols = layout
    pages_per_image = rows * cols

    # 计算需要多少个合并图片
    num_merged_images = math.ceil(total_images / pages_per_image)

    # 获取单页图片尺寸
    single_page_width, single_page_height = images_all[0].size

    # 添加间距
    spacing = 20  # 间距像素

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
    print(f"转换完成，共生成 {num_merged_images} 张合并图片。")


def main():
    """打印欢迎信息。"""
    input_folder = "/Users/wangjian/Desktop/huochepiao"  # 包含要合并的PDF文件的文件夹
    output_dir = "output"

    # 获取输入文件夹中的所有PDF文件
    input_files = [
        os.path.join(input_folder, f)
        for f in os.listdir(input_folder)
        if f.lower().endswith(".pdf")
    ]
    merge_pdf2image(input_files, output_dir)


if __name__ == "__main__":
    main()
