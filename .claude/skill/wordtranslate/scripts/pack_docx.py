#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
将unpacked目录重新打包为docx文件
"""

import os
import zipfile
import sys

def pack_docx(source_dir, output_file):
    """将解压的Word目录重新打包为docx文件"""

    print(f"正在打包: {source_dir} -> {output_file}")

    # 确保输出目录存在
    output_dir = os.path.dirname(output_file)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # 创建新的docx文件 (ZIP格式)
    with zipfile.ZipFile(output_file, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(source_dir):
            for file in files:
                file_path = os.path.join(root, file)
                # 计算相对路径
                arcname = os.path.relpath(file_path, source_dir)
                print(f"  添加: {arcname}")
                zipf.write(file_path, arcname)

    print(f"\n打包完成: {output_file}")

    # 验证文件
    file_size = os.path.getsize(output_file)
    print(f"文件大小: {file_size:,} 字节 ({file_size/1024:.1f} KB)")

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))

    # 使用翻译后的XML替换原始文档
    xml_dir = os.path.join(base_dir, 'unpacked')
    output_file = os.path.join(base_dir, 'KMS_V1.1.1_CM_Test_Report_EN.docx')

    # 检查源目录
    if not os.path.exists(xml_dir):
        print(f"错误: 找不到目录 {xml_dir}")
        print("请确保Word文档已解压到unpacked/目录")
        sys.exit(1)

    # 检查翻译后的XML文件
    translated_xml = os.path.join(xml_dir, 'word', 'document_translated.xml')
    original_xml = os.path.join(xml_dir, 'word', 'document.xml')

    if os.path.exists(translated_xml):
        print("发现翻译后的XML文件，正在替换...")
        # 备份原文件
        if os.path.exists(original_xml):
            backup_xml = os.path.join(xml_dir, 'word', 'document_backup.xml')
            if not os.path.exists(backup_xml):
                os.rename(original_xml, backup_xml)
                print(f"已备份原文件: document_backup.xml")
        # 替换为翻译后的文件
        os.rename(translated_xml, original_xml)
        print("已替换为翻译后的XML")

    # 打包
    pack_docx(xml_dir, output_file)

    print("\n" + "=" * 50)
    print("翻译完成！")
    print("=" * 50)
    print(f"输出文件: {output_file}")
    print("\n您可以用Word打开此文件查看翻译结果。")

if __name__ == '__main__':
    main()
