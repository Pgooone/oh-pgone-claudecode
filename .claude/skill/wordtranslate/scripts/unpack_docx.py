#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Word文档解压脚本
将.docx文件解压为XML目录结构
"""

import os
import sys
import zipfile


def unpack_docx(docx_path, output_dir=None):
    """
    解压docx文件到指定目录

    Args:
        docx_path: docx文件路径
        output_dir: 输出目录，默认为docx文件名（不含扩展名）
    """
    if not os.path.exists(docx_path):
        print(f"错误: 文件不存在 {docx_path}")
        sys.exit(1)

    # 如果未指定输出目录，使用默认名称
    if output_dir is None:
        base_name = os.path.splitext(os.path.basename(docx_path))[0]
        output_dir = f"{base_name}_unpacked"

    # 创建输出目录
    os.makedirs(output_dir, exist_ok=True)

    print(f"正在解压: {docx_path}")
    print(f"输出目录: {output_dir}")

    # 解压docx文件（本质是ZIP）
    with zipfile.ZipFile(docx_path, 'r') as zip_ref:
        zip_ref.extractall(output_dir)

    print(f"解压完成!")
    print(f"\n关键文件位置:")
    print(f"  - 主文档内容: {output_dir}/word/document.xml")
    print(f"  - 文档样式: {output_dir}/word/styles.xml")
    print(f"  - 内容类型: {output_dir}/[Content_Types].xml")

    return output_dir


def main():
    """主函数"""
    if len(sys.argv) < 2:
        print("用法: python unpack_docx.py <docx文件路径> [输出目录]")
        print("\n示例:")
        print("  python unpack_docx.py report.docx")
        print("  python unpack_docx.py report.docx unpacked/")
        sys.exit(1)

    docx_path = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else None

    unpack_docx(docx_path, output_dir)


if __name__ == '__main__':
    main()
