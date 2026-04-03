#!/bin/bash
# 审计日志 Hook - 记录所有工具使用（PreToolUse）

# 读取 stdin 到临时文件
TMP_FILE=$(mktemp)
cat > "$TMP_FILE"

# 使用 Python 提取字段并记录
python - "$TMP_FILE" << 'PYTHON_SCRIPT'
import sys
import json
from datetime import datetime
import os

tmp_file = sys.argv[1]

try:
    with open(tmp_file, 'r') as f:
        data = json.load(f)
except:
    data = {}

tool_name = data.get('tool_name', 'unknown')
cwd = data.get('cwd', 'unknown')
session_id = data.get('session_id', 'unknown')[:8]
tool_input = data.get('tool_input', {})

# 构建日志内容
if tool_name == 'Bash':
    command = tool_input.get('command', 'N/A')
    description = tool_input.get('description', 'N/A')
    log_entry = f"[Pre] [{tool_name}] Command: {command} | Description: {description}"
elif tool_name in ['Edit', 'Write']:
    file_path = tool_input.get('file_path', 'N/A')
    log_entry = f"[Pre] [{tool_name}] File: {file_path}"
else:
    log_entry = f"[Pre] [{tool_name}]"

# 确保日志目录存在
log_dir = '.claude/logs'
os.makedirs(log_dir, exist_ok=True)

# 写入日志
log_file = f"{log_dir}/audit-{datetime.now().strftime('%Y-%m-%d')}.log"
timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

with open(log_file, 'a', encoding='utf-8') as f:
    f.write(f"[{timestamp}] [Session: {session_id}] {log_entry}\n")
PYTHON_SCRIPT

# 清理临时文件
rm -f "$TMP_FILE"

exit 0
