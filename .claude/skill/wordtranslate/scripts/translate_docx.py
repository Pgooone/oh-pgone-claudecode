#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Word文档XML翻译脚本
提取document.xml中的中文文本，使用术语表翻译，然后替换
"""

import re
import json
import os
import sys
from collections import OrderedDict

# 术语对照表（从术语对照表.md解析）
TERM_MAP = {
    # 测试用例字段
    "测试": "Test",
    "用例": "Test Case",
    "用例描述": "Test Case Description",
    "前置条件": "Prerequisites",
    "步骤": "Step",
    "预期结果": "Expected Result",
    "实际结果": "Actual Result",
    "优先级": "Priority",
    "结论": "Conclusion",
    "备注": "Remarks",
    "任务": "Task",
    "时间": "Time",
    "场景": "Scenario",
    "需求": "Requirement",
    "要点": "Key Point",

    # 测试结果状态
    "通过": "Pass",
    "成功": "Success",
    "失败": "Failed",
    "正常": "Normal",
    "运行正常": "Running Normally",
    "符合预期": "Meets Expectations",
    "状态": "Status",
    "错误": "Error",
    "异常": "Exception",
    "有效": "Valid",
    "失效": "Invalid",
    "过期": "Expired",

    # 界面操作
    "点击": "Click",
    "选择": "Select",
    "输入": "Enter",
    "修改": "Modify",
    "删除": "Delete",
    "添加": "Add",
    "更新": "Update",
    "启动": "Start",
    "重启": "Restart",
    "验证": "Verify",
    "检查": "Check",
    "触发": "Trigger",
    "执行": "Execute",
    "发起": "Initiate",
    "返回": "Return",
    "进入": "Enter",
    "导入": "Import",
    "导出": "Export",
    "保存": "Save",
    "恢复": "Restore",
    "备份": "Backup",
    "同步": "Synchronize",
    "发送": "Send",
    "收到": "Receive",
    "连接": "Connect",
    "等待": "Wait",
    "禁止": "Prohibit",
    "启用": "Enable",
    "停止": "Stop",
    "查看": "View",
    "展示": "Display",
    "过滤": "Filter",
    "校对": "Verify",

    # 界面元素
    "页面": "Page",
    "菜单": "Menu",
    "按钮": "Button",
    "窗口": "Window",
    "弹出窗口": "Popup Window",
    "导航树": "Navigation Tree",
    "左侧导航树": "Left Navigation Tree",
    "右上角": "Top Right Corner",
    "列表": "List",
    "表格": "Table",
    "对话框": "Dialog Box",
    "主菜单": "Main Menu",
    "功能页面": "Function Page",
    "登录页面": "Login Page",

    # 系统模块
    "系统": "System",
    "设备模型管理": "Device Model Management",
    "设备模型定义": "Device Model Definition",
    "设备访问角色定义": "Device Access Role Definition",
    "设备访问角色维护": "Device Access Role Maintenance",
    "设备档案维护": "Device Archive Maintenance",
    "设备虚拟组管理": "Device Virtual Group Management",
    "密钥管理": "Key Management",
    "根密钥管理": "Root Key Management",
    "任务监控": "Task Monitoring",
    "任务周期管理": "Task Cycle Management",
    "告警事件管理": "Alarm Event Management",
    "日志审计": "Log Audit",
    "权限管理": "Permission Management",
    "组织机构": "Organization",
    "用户管理": "User Management",
    "角色管理": "Role Management",
    "多语言管理": "Multi-language Management",
    "系统管理": "System Management",
    "执行方案定义": "Execution Plan Definition",
    "档案同步": "Archive Synchronization",
    "手工同步": "Manual Synchronization",
    "模拟器": "Simulator",

    # 密钥相关
    "秘钥": "Key",
    "密钥": "Key",
    "密钥更新": "Key Update",
    "秘钥更新": "Key Update",
    "即刻密钥更新": "Immediate Key Update",
    "计划密钥更新": "Scheduled Key Update",
    "密钥恢复": "Key Recovery",
    "根密钥": "Root Key",
    "秘钥域": "Key Field",
    "密钥备份": "Key Backup",
    "全量恢复": "Full Recovery",
    "部分恢复": "Partial Recovery",
    "定期备份": "Scheduled Backup",
    "自动备份": "Automatic Backup",
    "KMS系统": "KMS System",

    # 设备相关
    "设备": "Device",
    "电表": "Meter",
    "设备档案": "Device Archive",
    "电表档案": "Meter Archive",
    "设备模型": "Device Model",
    "设备访问角色": "Device Access Role",
    "服务器": "Server",
    "虚拟机": "Virtual Machine",
    "模拟设备": "Simulated Device",
    "电表模拟器": "Meter Simulator",
    "设备安全信息": "Device Security Information",
    "产品类别": "Product Category",
    "型号": "Model Number",
    "厂商": "Manufacturer",
    "安全策略": "Security Policy",

    # 部署架构
    "双机集群部署": "Dual-node Cluster Deployment",
    "单机部署": "Single-node Deployment",
    "集群部署": "Cluster Deployment",
    "宕机": "Crash",
    "负载均衡": "Load Balancing",
    "负载转移": "Failover",
    "任务接管": "Task Takeover",
    "高可用": "High Availability",
    "故障转移": "Failover",

    # 通讯与接口
    "通讯": "Communication",
    "通讯测试": "Communication Test",
    "接口": "Interface",
    "系统接口": "System Interface",
    "回调": "Callback",
    "请求": "Request",
    "回复": "Response",
    "异步": "Asynchronous",
    "同步返回错误": "Synchronous Error Return",
    "不在线": "Offline",

    # 数据与配置
    "数据": "Data",
    "数据库": "Database",
    "后台数据库": "Backend Database",
    "配置": "Configuration",
    "参数": "Parameter",
    "对象": "Object",
    "档案": "Archive",
    "文件": "File",
    "备份文件": "Backup File",
    "明文": "Plaintext",
    "加密": "Encryption",
    "编号": "Number",
    "记录": "Record",
    "逻辑对象": "Logical Object",
    "虚拟组": "Virtual Group",

    # 性能测试
    "压力测试": "Stress Test",
    "性能测试": "Performance Test",
    "负载均衡测试": "Load Balancing Test",
    "效率": "Efficiency",
    "及时率": "Timeliness Rate",
    "数据采集及时率": "Data Collection Timeliness Rate",
    "完整率": "Completeness Rate",
    "实抄点数": "Actual Reading Points",
    "定抄": "Scheduled Reading",
    "电表定抄": "Meter Scheduled Reading",

    # 其他常用
    "流程": "Process",
    "处理流程": "Processing Workflow",
    "方案": "Plan",
    "周期方案": "Cycle Plan",
    "计划": "Plan",
    "用户": "User",
    "角色": "Role",
    "权限": "Permission",
    "组织": "Organization",
    "功能": "Function",
    "操作": "Operation",
    "结果": "Result",
    "信息": "Information",
    "日志": "Log",
    "审计": "Audit",
    "告警": "Alarm",
    "手工": "Manual",
    "自动": "Automatic",
    "立即": "Immediately",
    "即刻": "Immediately",
    "定期": "Scheduled",
    "确认": "Confirm",
    "取消": "Cancel",
    "模拟": "Simulate",
    "长时间": "Long Time",
    "一致": "Consistent",
    "对比": "Compare",
    "根据": "According to",
    "然后": "Then",
    "如果": "If",
    "是否": "Whether",

    # 补充术语
    "目录": "Table of Contents",
    "环境": "Environment",
    "版本": "Version",
    "描述": "Description",
    "数量": "Quantity",
    "初始化": "Initialize",
    "后": "After",
    "的": "",
    "与": "and",
    "未": "Not",
    "被": "by",
    "其中": "Among",
    "情形": "Scenario",
    "提供": "Provide",
    "活动": "Active",
    "效率": "Efficiency",
    "运行": "Running",
    "参数": "Parameter",
    "导入": "Import",
    "导出": "Export",
    "同步": "Synchronization",
    "报告": "Report",
    "概要": "Summary",
    "定义": "Definition",
    "维护": "Maintenance",
    "监控": "Monitoring",
    "事件": "Event",
    "管理": "Management",
    "组": "Group",
    "虚拟": "Virtual",
    "单机": "Single-node",
    "双机": "Dual-node",
    "集群": "Cluster",
    "宕机": "Crash",
    "恢复": "Recovery",
    "重启": "Restart",
    "接管": "Takeover",
    "返回": "Return",
    "连接": "Connection",
    "收到": "Received",
    "错误": "Error",
    "上": "on",
    "不": "Not",
    "在": "in",
}

def contains_chinese(text):
    """检查文本是否包含中文字符"""
    if not text:
        return False
    for char in text:
        if '\u4e00' <= char <= '\u9fff':
            return True
    return False

def translate_text(text, term_map):
    """翻译文本，使用术语表替换"""
    if not text or not contains_chinese(text):
        return text

    result = text

    # 按长度降序排序，优先匹配长词组
    sorted_terms = sorted(term_map.keys(), key=len, reverse=True)

    for cn_term in sorted_terms:
        if cn_term in result:
            en_term = term_map[cn_term]
            result = result.replace(cn_term, en_term)

    # 如果还有剩余中文，保留原样（可能是专有名词）
    return result

def extract_texts_from_xml(xml_path):
    """从XML中提取所有<w:t>标签的文本"""
    print(f"正在读取XML文件: {xml_path}")

    with open(xml_path, 'r', encoding='utf-8') as f:
        content = f.read()

    print(f"文件大小: {len(content)} 字符")

    # 匹配<w:t>和<w:t xml:space="preserve">标签
    pattern = r'<w:t(?:\s+[^>]*)?>([^<]*)</w:t>'
    matches = list(re.finditer(pattern, content))

    print(f"找到 {len(matches)} 个文本元素")

    # 提取包含中文的文本
    chinese_texts = []
    for match in matches:
        text = match.group(1)
        if contains_chinese(text):
            chinese_texts.append({
                'original': text,
                'start': match.start(),
                'end': match.end(),
                'full_match': match.group(0)
            })

    print(f"其中包含中文的文本: {len(chinese_texts)} 个")

    return content, chinese_texts

def create_translation_mapping(chinese_texts, term_map):
    """创建翻译映射表"""
    mapping = OrderedDict()

    for item in chinese_texts:
        original = item['original']
        if original not in mapping:
            translated = translate_text(original, term_map)
            mapping[original] = translated

    return mapping

def replace_texts_in_xml(content, mapping):
    """在XML内容中替换文本"""
    result = content

    # 按长度降序排序，避免短词替换影响长词
    sorted_items = sorted(mapping.items(), key=lambda x: len(x[0]), reverse=True)

    for original, translated in sorted_items:
        # 构建替换模式，保持标签属性
        # 匹配 <w:t>原文</w:t> 或 <w:t xml:space="preserve">原文</w:t>
        escaped_original = re.escape(original)

        # 简单替换（假设原文在<w:t>标签中）
        pattern = rf'(<w:t(?:\s+[^>]*)?>){escaped_original}(</w:t>)'
        replacement = f'\\g<1>{translated}\\g<2>'

        result = re.sub(pattern, replacement, result)

    return result

def save_translation_report(mapping, output_path):
    """保存翻译报告"""
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("# 翻译映射报告\n\n")
        f.write(f"总翻译条目: {len(mapping)}\n\n")
        f.write("| 原文 | 译文 |\n")
        f.write("|------|------|\n")

        for original, translated in mapping.items():
            # 转义表格字符
            orig_esc = original.replace('|', '\\|').replace('\n', '<br>')
            trans_esc = translated.replace('|', '\\|').replace('\n', '<br>')
            f.write(f"| {orig_esc} | {trans_esc} |\n")

    print(f"翻译报告已保存: {output_path}")

def main():
    """主函数"""
    # 路径设置
    base_dir = os.path.dirname(os.path.abspath(__file__))
    xml_path = os.path.join(base_dir, 'unpacked', 'word', 'document.xml')
    output_xml_path = os.path.join(base_dir, 'unpacked', 'word', 'document_translated.xml')
    report_path = os.path.join(base_dir, 'translation_report.md')
    mapping_path = os.path.join(base_dir, 'translation_mapping.json')

    # 检查文件是否存在
    if not os.path.exists(xml_path):
        print(f"错误: 找不到文件 {xml_path}")
        print("请确保Word文档已解压到unpacked/目录")
        sys.exit(1)

    # 步骤1: 提取文本
    print("=" * 50)
    print("步骤1: 提取中文文本")
    print("=" * 50)
    content, chinese_texts = extract_texts_from_xml(xml_path)

    if not chinese_texts:
        print("未找到中文文本，无需翻译")
        sys.exit(0)

    # 显示部分样本
    print("\n中文文本样本（前20个）:")
    for i, item in enumerate(chinese_texts[:20], 1):
        print(f"{i}. {item['original']}")

    # 步骤2: 创建翻译映射
    print("\n" + "=" * 50)
    print("步骤2: 创建翻译映射")
    print("=" * 50)
    mapping = create_translation_mapping(chinese_texts, TERM_MAP)
    print(f"创建了 {len(mapping)} 条翻译映射")

    # 保存映射为JSON
    with open(mapping_path, 'w', encoding='utf-8') as f:
        json.dump(dict(mapping), f, ensure_ascii=False, indent=2)
    print(f"翻译映射已保存: {mapping_path}")

    # 保存翻译报告
    save_translation_report(mapping, report_path)

    # 步骤3: 替换XML中的文本
    print("\n" + "=" * 50)
    print("步骤3: 替换XML中的文本")
    print("=" * 50)
    translated_content = replace_texts_in_xml(content, mapping)

    # 保存翻译后的XML
    with open(output_xml_path, 'w', encoding='utf-8') as f:
        f.write(translated_content)
    print(f"翻译后的XML已保存: {output_xml_path}")

    print("\n" + "=" * 50)
    print("翻译完成!")
    print("=" * 50)
    print(f"\n下一步: 使用pack脚本重新打包docx文件")
    print(f"命令: python scripts/office/pack.py unpacked/ KMS_V1.1.1_CM_Test_Report_EN.docx")

if __name__ == '__main__':
    main()
