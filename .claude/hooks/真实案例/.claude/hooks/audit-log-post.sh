#!/bin/bash
TMP_FILE=$(mktemp)
cat > "$TMP_FILE"
python - "$TMP_FILE" << 'PYTHON_SCRIPT'
import sys, json, os
from datetime import datetime

tmp_file = sys.argv[1]
try:
    with open(tmp_file, 'r') as f:
        data = json.load(f)
except:
    data = {}

tool_name = data.get('tool_name', 'unknown')
session_id = data.get('session_id', 'unknown')[:8]
tool_input = data.get('tool_input', {})

if tool_name == 'Bash':
    command = tool_input.get('command', 'N/A')
    log_entry = f"[Post] [{tool_name}] Command executed: {command}"
elif tool_name in ['Edit', 'Write']:
    file_path = tool_input.get('file_path', 'N/A')
    log_entry = f"[Post] [{tool_name}] File modified: {file_path}"
else:
    log_entry = f"[Post] [{tool_name}] Completed"

log_dir = '.claude/logs'
os.makedirs(log_dir, exist_ok=True)
log_file = f"{log_dir}/audit-{datetime.now().strftime('%Y-%m-%d')}.log"
timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

with open(log_file, 'a', encoding='utf-8') as f:
    f.write(f"[{timestamp}] [Session: {session_id}] {log_entry}\n")

print(f"[OK] Logged to: {log_file}")
PYTHON_SCRIPT
rm -f "$TMP_FILE"
exit 0
