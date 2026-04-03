# Claude Code 审计日志 Hooks 实战项目

本项目演示如何在实际项目中搭建 Claude Code 的审计日志系统，记录所有 AI 助手的操作行为。

---

## 项目背景

在使用 Claude Code 进行开发时，我们希望：
- 记录所有执行过的命令（用于审计和回溯）
- 追踪文件修改历史
- 了解 AI 在项目中做了哪些操作

因此搭建了这个审计日志系统。

---

## 文件结构说明

```
项目根目录/
├── .claude/                          # Claude Code 配置目录（必须放在项目根目录）
│   ├── settings.json                 # Hooks 主配置文件
│   ├── hooks/                        # 所有 Hook 脚本存放目录
│   │   ├── audit-log.sh             # PreToolUse Hook：操作前记录
│   │   └── audit-log-post.sh        # PostToolUse Hook：操作后记录
│   └── logs/                         # 日志输出目录（自动生成）
│       └── audit-2026-04-03.log     # 按日期分割的日志文件
│
├── README.md                         # 本说明文档
├── hooks-case-study.md              # Hooks 案例教程
└── claude-code-hooks-guide.md       # 完整 Hooks 使用指南
```

---

## 每个文件的作用

### 1. `.claude/settings.json`

**位置**：项目根目录下的 `.claude/` 文件夹内

**作用**：告诉 Claude Code 在什么时候触发哪些脚本

**为什么放在这里**：
- Claude Code 会自动读取项目根目录 `.claude/settings.json` 中的配置
- 这是项目级的配置，只影响当前项目

**内容解释**：
```json
{
  "hooks": {
    "PreToolUse": [                    // 在工具执行前触发
      {
        "matcher": ".*",              // 匹配所有工具（正则表达式）
        "hooks": [
          {
            "type": "command",
            "command": "bash .claude/hooks/audit-log.sh"  // 执行的脚本
          }
        ]
      }
    ],
    "PostToolUse": [                   // 在工具执行后触发
      {
        "matcher": ".*",
        "hooks": [
          {
            "type": "command",
            "command": "bash .claude/hooks/audit-log-post.sh"
          }
        ]
      }
    ]
  }
}
```

---

### 2. `.claude/hooks/audit-log.sh`

**位置**：`.claude/hooks/` 目录下

**作用**：在 Claude 执行任何工具**之前**记录操作信息

**为什么需要它**：
- 记录操作意图（在操作执行前捕获）
- 即使操作失败，也有记录可查
- 可以扩展为操作前的权限检查

**工作原理**：
```bash
# 1. Claude Code 将操作信息以 JSON 格式通过 stdin 传入
# 2. 脚本读取并解析这个 JSON
# 3. 提取关键信息：工具名、命令、文件路径等
# 4. 写入日志文件
```

**接收的数据示例**：
```json
{
  "tool_name": "Bash",
  "tool_input": {
    "command": "ls -la",
    "description": "List files"
  },
  "cwd": "/home/user/project",
  "session_id": "abc123def456"
}
```

**产生的日志**：
```
[2026-04-03 19:06:56] [Session: abc123de] [Pre] [Bash] Command: ls -la | Description: List files
```

---

### 3. `.claude/hooks/audit-log-post.sh`

**位置**：`.claude/hooks/` 目录下

**作用**：在 Claude 执行任何工具**之后**记录操作结果

**为什么需要它**：
- 确认操作已完成
- 可以记录操作结果和输出
- 用于后续的分析和反馈

**与 PreToolUse 的区别**：
| 特性 | PreToolUse | PostToolUse |
|-----|------------|-------------|
| 触发时机 | 工具执行前 | 工具执行后 |
| 能否阻止操作 | ✅ 可以 | ❌ 不能 |
| 主要用途 | 验证、拦截 | 记录、反馈 |

**产生的日志**：
```
[2026-04-03 19:06:56] [Session: abc123de] [Post] [Write] File modified: README.md
```

---

### 4. `.claude/logs/audit-YYYY-MM-DD.log`

**位置**：`.claude/logs/` 目录下（自动生成）

**作用**：存储所有审计日志记录

**为什么是自动生成**：
- 脚本执行时会自动创建 `logs` 目录
- 按日期分割文件，便于管理和归档

**日志格式**：
```
[时间戳] [会话ID] [Pre/Post] [工具名] 详细信息
```

**示例日志文件内容**：
```
[2026-04-03 19:06:56] [Session: abc123de] [Pre] [Bash] Command: ls -la | Description: List files
[2026-04-03 19:06:56] [Session: abc123de] [Pre] [Edit] File: src/main.js
[2026-04-03 19:06:56] [Session: abc123de] [Post] [Write] File modified: README.md
```

---

## Hooks 是如何工作的

### 工作流程图

```
用户发送请求
     ↓
Claude Code 决定使用工具
     ↓
┌─────────────────────────────────────┐
│  PreToolUse Hook 触发               │
│  └─> audit-log.sh 执行              │
│      └─> 记录操作意图到日志         │
└─────────────────────────────────────┘
     ↓
实际工具执行（如 Bash/Edit/Write）
     ↓
┌─────────────────────────────────────┐
│  PostToolUse Hook 触发              │
│  └─> audit-log-post.sh 执行         │
│      └─> 记录操作完成到日志         │
└─────────────────────────────────────┘
     ↓
返回结果给用户
```

### 数据流向

```
Claude Code
    │  1. 发送 JSON 数据到 stdin
    ▼
Hook 脚本 (audit-log.sh)
    │  2. 读取 stdin
    │  3. 解析 JSON
    │  4. 提取关键信息
    ▼
日志文件 (.claude/logs/audit-YYYY-MM-DD.log)
    │  5. 追加写入
    ▼
持久化存储
```

---

## 技术实现细节

### 为什么使用 Python 解析 JSON？

在 Windows 环境下：
- `jq` 命令行工具可能未安装
- 但 Python 通常已安装
- Python 的 `json` 模块更可靠

脚本中的处理方式：
```bash
# 将 stdin 写入临时文件
TMP_FILE=$(mktemp)
cat > "$TMP_FILE"

# 用 Python 解析
python - "$TMP_FILE" << 'PYTHON_SCRIPT'
import sys, json
tmp_file = sys.argv[1]
with open(tmp_file, 'r') as f:
    data = json.load(f)
# ... 处理逻辑
PYTHON_SCRIPT

# 清理临时文件
rm -f "$TMP_FILE"
```

### 按日期分割日志的好处

1. **便于管理**：每天一个文件，不会无限增长
2. **快速定位**：根据日期快速找到特定时间的操作
3. **方便归档**：旧日志可以压缩或移动到备份存储

---

## 如何使用本项目

### 1. 克隆/复制到目标项目

将 `.claude/` 目录复制到你的项目根目录：

```bash
cp -r /path/to/this/project/.claude /your/project/
```

### 2. 确保脚本有执行权限

```bash
chmod +x .claude/hooks/*.sh
```

### 3. 验证安装

```bash
# 手动测试 Hook
echo '{"tool_name":"Bash","tool_input":{"command":"ls"},"session_id":"test123"}' | bash .claude/hooks/audit-log.sh

# 查看日志
cat .claude/logs/audit-$(date +%Y-%m-%d).log
```

### 4. 启动 Claude Code

在项目目录中启动 Claude Code，所有操作将自动记录。

---

## 扩展和定制

### 修改监控范围

当前配置监控所有工具 (`"matcher": ".*"`)，可以改为只监控特定工具：

```json
{
  "matcher": "Bash|Write",    // 只监控 Bash 和 Write 工具
  // 或
  "matcher": "Edit",          // 只监控文件编辑
}
```

### 添加更多日志字段

修改脚本，记录更多信息：

```python
# 在 audit-log.sh 的 Python 部分添加
cwd = data.get('cwd', 'unknown')
user = data.get('user', 'unknown')  # 如果有用户信息
```

### 添加过滤规则

在 PreToolUse 中添加危险命令拦截：

```python
if tool_name == 'Bash':
    command = tool_input.get('command', '')
    if 'rm -rf /' in command:
        print("危险命令被拦截！")
        sys.exit(2)  # 退出码 2 阻止操作
```

---

## 故障排查

### Hook 没有触发？

1. 检查文件路径：`.claude/settings.json` 必须在项目根目录
2. 检查脚本权限：`chmod +x .claude/hooks/*.sh`
3. 检查 JSON 语法：`cat .claude/settings.json | python -m json.tool`

### 日志文件为空？

1. 手动测试脚本是否正常工作
2. 检查是否有写权限
3. 查看 Claude Code 输出中是否有错误信息

### Windows 下的编码问题？

脚本中已使用 `encoding='utf-8'` 避免中文乱码，如有问题请检查系统编码设置。

---

## 总结

| 文件 | 位置 | 作用 | 产生原因 |
|-----|------|------|---------|
| `settings.json` | `.claude/` | 配置 Hooks | 告诉 Claude Code 何时触发脚本 |
| `audit-log.sh` | `.claude/hooks/` | 操作前记录 | 捕获操作意图 |
| `audit-log-post.sh` | `.claude/hooks/` | 操作后记录 | 确认操作完成 |
| `audit-YYYY-MM-DD.log` | `.claude/logs/` | 存储日志 | 持久化审计记录 |

这个系统让我们可以：
- ✅ 追踪所有 AI 操作
- ✅ 审计文件修改历史
- ✅ 回溯问题操作
- ✅ 分析使用模式
