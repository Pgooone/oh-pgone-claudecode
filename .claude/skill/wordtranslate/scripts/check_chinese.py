#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
检查Word文档中是否还有中文残留
"""

import re
import json
from collections import Counter
import sys

def extract_chinese_words(text):
    """提取文本中的所有中文字符组合"""
    chinese_pattern = re.compile(r'[\u4e00-\u9fff]+')
    return chinese_pattern.findall(text)

def check_residual_chinese(xml_path):
    """检查document.xml中的中文残留"""
    print(f"\n正在检查: {xml_path}")

    with open(xml_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 提取所有<w:t>标签中的文本
    text_pattern = re.compile(r'<w:t[^>]*>([^<]*)</w:t>')
    texts = text_pattern.findall(content)

    chinese_items = []
    all_chinese_words = []

    for i, text in enumerate(texts):
        if re.search(r'[\u4e00-\u9fff]', text):
            chinese_words = extract_chinese_words(text)
            all_chinese_words.extend(chinese_words)
            chinese_items.append({
                'index': i,
                'text': text,
                'chinese_words': chinese_words
            })

    # 统计中文字符频率
    word_counter = Counter(all_chinese_words)

    result = {
        'chinese_items': chinese_items,
        'word_frequency': dict(word_counter.most_common()),
        'total_items': len(chinese_items),
        'total_unique_words': len(word_counter)
    }

    # 打印摘要
    print(f"\n检查结果:")
    print(f"  文本元素总数: {len(texts)}")
    print(f"  中文残留元素: {result['total_items']}")
    print(f"  唯一中文词汇: {result['total_unique_words']}")

    if result['word_frequency']:
        print("\n=== 残留中文词汇 (前30) ===")
        for word, count in list(result['word_frequency'].items())[:30]:
            print(f"  {word}: {count}次")

    if chinese_items:
        print("\n=== 前10个包含中文的文本 ===")
        for item in chinese_items[:10]:
            print(f"  [{item['index']}] {item['text']}")
            print(f"      中文: {item['chinese_words']}")

    return result

if __name__ == '__main__':
    if len(sys.argv) < 2:
        xml_path = 'unpacked_final/word/document.xml'
    else:
        xml_path = sys.argv[1]

    result = check_residual_chinese(xml_path)

    # 保存报告
    report_path = 'chinese_final_check_report.json'
    with open(report_path, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print(f"\n报告已保存: {report_path}")

    # 返回退出码
    sys.exit(0 if result['total_items'] == 0 else 1)
