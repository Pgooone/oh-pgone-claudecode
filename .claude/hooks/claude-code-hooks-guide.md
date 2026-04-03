# Claude Code Hooks 完全指南

## 什么是 Hooks

Hooks 是 Claude Code 的生命周期钩子，允许你在特定事件发生时自动执行 shell 命令。它们可以用来：
- **自动化工作流**（代码格式化、自动提交）
- **强制执行策略**（阻止危险命令、强制使用特定工具）
- **创建安全防护**（保护敏感文件、审计日志）

---

## Hooks 文件位置

### 1. 用户级配置（全局生效）
```
~/.claude/settings.json
```

### 2. 项目级配置（仅当前项目生效）
```
<项目根目录>/.claude/settings.json
```

### 3. 本地覆盖配置（不提交到 Git）
```
<项目根目录>/.claude/settings.local.json
```

### 4. Hooks 脚本存放位置（推荐）
```
<项目根目录>/.claude/hooks/
├── pre-bash-firewall.sh      # 阻止危险命令
├── pre-edit-protect.sh       # 保护敏感文件
├── post-edit-format.sh       # 自动格式化
└── post-edit-test.sh         # 自动运行测试
```

---

## Hooks 类型

| 事件 | 触发时机 | 能否阻止 | 主要用途 |
|------|---------|---------|---------|
| **PreToolUse** | 工具执行前 | ✅ 可以 | 安全门、验证、阻止危险命令 |
| **PostToolUse** | 工具执行后 | ❌ 不能 | 自动格式化、日志记录、运行测试 |

---

## 配置文件结构

### 基础配置模板

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "bash .claude/hooks/security-check.sh"
          }
        ]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "bash .claude/hooks/auto-format.sh"
          }
        ]
      }
    ]
  }
}
```

### 配置字段说明

| 字段 | 说明 | 示例值 |
|-----|------|--------|
| `matcher` | 匹配的工具名称，支持正则 | `"Bash"`, `"Edit\|Write"`, `".*"` |
| `type` | Hook 类型 | `"command"` |
| `command` | 执行的命令 | `"bash script.sh"` |

---

## Hook 脚本接收的数据

Hooks 通过 **stdin** 接收 JSON 格式的输入数据：

```json
{
  "session_id": "abc123",
  "hook_event_name": "PreToolUse",
  "tool_name": "Bash",
  "tool_input": {
    "command": "rm -rf node_modules",
    "description": "清理依赖"
  },
  "cwd": "/home/user/project",
  "transcript_path": "/path/to/transcript"
}
```

**PostToolUse** 还会额外包含 `tool_response` 字段：

```json
{
  "tool_response": {
    "filePath": "/path/to/file",
    "output": "命令输出内容"
  }
}
```

---

## 退出码含义

| 退出码 | 行为 |
|-------|------|
| `0` | 允许/正常 - 操作继续执行 |
| `2` | **阻止**（仅 PreToolUse）- stderr 消息会发送给 Claude |
| `1` 或其他非零值 | 非阻塞错误 - 显示给用户但操作继续 |

---

## PreToolUse 实战示例

### 1. 阻止危险命令（安全防火墙）

```bash
#!/bin/bash
# .claude/hooks/pre-bash-firewall.sh

read -r INPUT
COMMAND=$(echo "$INPUT" | jq -r '.tool_input.command')

# 定义危险命令模式
DANGEROUS_PATTERNS=(
    "^rm -rf /"
    "git reset --hard"
    "curl.*\|.*sh"
    "curl.*\|.*bash"
    "> /dev/sda"
    "dd if=.*of=/dev"
)

for pattern in "${DANGEROUS_PATTERNS[@]}"; do
    if echo "$COMMAND" | grep -qE "$pattern"; then
        echo "⚠️  已阻止危险命令: $COMMAND" >&2
        echo "💡 如需执行，请手动运行" >&2
        exit 2  # 退出码 2 阻止操作
    fi
done

exit 0
```

### 2. 强制使用特定包管理器

```bash
#!/bin/bash
# .claude/hooks/pre-bash-enforce-pnpm.sh

read -r INPUT
COMMAND=$(echo "$INPUT" | jq -r '.tool_input.command')

if echo "$COMMAND" | grep -qE "^npm (install|i|add|ci)"; then
    echo "❌ 请使用 pnpm 代替 npm" >&2
    echo "💡 建议命令: ${COMMAND/npm/pnpm}" >&2
    exit 2
fi

exit 0
```

### 3. 保护敏感文件

```bash
#!/bin/bash
# .claude/hooks/pre-edit-protect.sh

read -r INPUT
FILE_PATH=$(echo "$INPUT" | jq -r '.tool_input.file_path')

# 受保护的路径模式
PROTECTED_PATTERNS=(
    "\.env$"
    "\.env\."
    "\.git/"
    "package-lock\.json$"
    "yarn\.lock$"
    "pnpm-lock\.yaml$"
    "production\.conf"
    "^/etc/"
    "^/usr/"
    "\.ssh/"
    "\.aws/"
)

for pattern in "${PROTECTED_PATTERNS[@]}"; do
    if echo "$FILE_PATH" | grep -qE "$pattern"; then
        echo "🔒 受保护文件，禁止修改: $FILE_PATH" >&2
        exit 2
    fi
done

exit 0
```

### 4. 大文件删除确认

```bash
#!/bin/bash
# .claude/hooks/pre-bash-confirm-delete.sh

read -r INPUT
COMMAND=$(echo "$INPUT" | jq -r '.tool_input.command')

# 检查是否是删除目录
if [[ "$COMMAND" =~ rm[[:space:]]+-rf[[:space:]]+(.+) ]]; then
    TARGET="${BASH_REMATCH[1]}"
    if [ -d "$TARGET" ]; then
        SIZE=$(du -sh "$TARGET" 2>/dev/null | cut -f1)
        FILE_COUNT=$(find "$TARGET" -type f 2>/dev/null | wc -l)
        
        echo "⚠️  即将删除目录: $TARGET" >&2
        echo "📊 大小: $SIZE, 文件数: $FILE_COUNT" >&2
        echo "❓ 确定要删除吗? 输入 'yes' 确认:" >&2
        
        read -r CONFIRM
        if [ "$CONFIRM" != "yes" ]; then
            echo "❌ 操作已取消" >&2
            exit 2
        fi
    fi
fi

exit 0
```

---

## PostToolUse 实战示例

### 1. 自动格式化代码

```bash
#!/bin/bash
# .claude/hooks/post-edit-format.sh

read -r INPUT
FILE_PATH=$(echo "$INPUT" | jq -r '.tool_input.file_path')

# Python 文件使用 black
if [[ "$FILE_PATH" == *.py ]]; then
    if command -v black &> /dev/null; then
        black --quiet "$FILE_PATH"
        echo "✅ Python 文件已格式化: $FILE_PATH"
    fi
fi

# JavaScript/TypeScript 使用 Prettier
if [[ "$FILE_PATH" == *.js ]] || [[ "$FILE_PATH" == *.ts ]] || [[ "$FILE_PATH" == *.jsx ]] || [[ "$FILE_PATH" == *.tsx ]]; then
    if command -v npx &> /dev/null; then
        npx prettier --write "$FILE_PATH" --log-level silent
        echo "✅ JS/TS 文件已格式化: $FILE_PATH"
    fi
fi

# Go 文件使用 gofmt
if [[ "$FILE_PATH" == *.go ]]; then
    gofmt -w "$FILE_PATH"
    echo "✅ Go 文件已格式化: $FILE_PATH"
fi

# Rust 文件使用 rustfmt
if [[ "$FILE_PATH" == *.rs ]]; then
    rustfmt "$FILE_PATH"
    echo "✅ Rust 文件已格式化: $FILE_PATH"
fi
```

### 2. 自动运行测试

```bash
#!/bin/bash
# .claude/hooks/post-edit-test.sh

read -r INPUT
FILE_PATH=$(echo "$INPUT" | jq -r '.tool_input.file_path')

# 只针对测试文件运行
if [[ "$FILE_PATH" == *test* ]] || [[ "$FILE_PATH" == *spec* ]]; then
    echo "🧪 检测到测试文件修改，运行相关测试..."
    
    # 根据项目类型运行测试
    if [ -f "package.json" ]; then
        npm test -- --testPathPattern="$(basename "$FILE_PATH")" --passWithNoTests
    elif [ -f "pytest.ini" ] || [ -f "setup.py" ] || [ -f "pyproject.toml" ]; then
        pytest "$FILE_PATH" -v
    elif [ -f "Cargo.toml" ]; then
        cargo test
    elif [ -f "go.mod" ]; then
        go test ./...
    fi
fi
```

### 3. 检查 TODO 并提醒

```bash
#!/bin/bash
# .claude/hooks/post-edit-todo.sh

read -r INPUT
FILE_PATH=$(echo "$INPUT" | jq -r '.tool_input.file_path')

# 检查文件是否包含 TODO
if [ -f "$FILE_PATH" ]; then
    TODO_COUNT=$(grep -c "TODO\|FIXME\|XXX" "$FILE_PATH" 2>/dev/null || echo "0")
    
    if [ "$TODO_COUNT" -gt 0 ]; then
        echo "📝 提醒: $FILE_PATH 包含 $TODO_COUNT 个 TODO/FIXME 标记"
        grep -n "TODO\|FIXME\|XXX" "$FILE_PATH" | head -5
    fi
fi
```

### 4. 审计日志

```bash
#!/bin/bash
# .claude/hooks/audit-log.sh

read -r INPUT

LOG_FILE="$HOME/.claude/audit.log"
mkdir -p "$(dirname "$LOG_FILE")"

# 提取信息
TOOL_NAME=$(echo "$INPUT" | jq -r '.tool_name')
TIMESTAMP=$(date '+%Y-%m-%d %H:%M:%S')
CWD=$(echo "$INPUT" | jq -r '.cwd')

# 根据工具类型记录不同信息
case "$TOOL_NAME" in
    "Bash")
        COMMAND=$(echo "$INPUT" | jq -r '.tool_input.command // "N/A"')
        echo "[$TIMESTAMP] [Bash] $CWD: $COMMAND" >> "$LOG_FILE"
        ;;
    "Edit"|"Write")
        FILE_PATH=$(echo "$INPUT" | jq -r '.tool_input.file_path // "N/A"')
        echo "[$TIMESTAMP] [$TOOL_NAME] $CWD: $FILE_PATH" >> "$LOG_FILE"
        ;;
    *)
        echo "[$TIMESTAMP] [$TOOL_NAME] $CWD" >> "$LOG_FILE"
        ;;
esac
```

---

## 完整配置示例

### `.claude/settings.json`

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "bash .claude/hooks/pre-bash-firewall.sh"
          },
          {
            "type": "command",
            "command": "bash .claude/hooks/pre-bash-enforce-pnpm.sh"
          },
          {
            "type": "command",
            "command": "bash .claude/hooks/audit-log.sh"
          }
        ]
      },
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "bash .claude/hooks/pre-edit-protect.sh"
          },
          {
            "type": "command",
            "command": "bash .claude/hooks/audit-log.sh"
          }
        ]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "bash .claude/hooks/post-edit-format.sh"
          },
          {
            "type": "command",
            "command": "bash .claude/hooks/post-edit-todo.sh"
          }
        ]
      }
    ]
  }
}
```

---

## 重要注意事项

### ⚠️ 安全性

1. **不要将敏感信息硬编码在 hooks 中**
   - 使用环境变量存储敏感配置
   - 将 `.claude/settings.local.json` 添加到 `.gitignore`

2. **谨慎使用阻止功能**
   - 退出码 2 会阻止操作，确保错误信息清晰
   - 给 Claude 提供可执行的替代建议

3. **Hook 脚本也需要被保护**
   ```bash
   chmod 755 .claude/hooks/*.sh
   ```

### 🚀 性能

1. **保持 hooks 轻量**
   - 避免在 PreToolUse 中执行长时间操作
   - 如果需要复杂检查，考虑使用缓存

2. **异步执行**
   - PostToolUse 可以执行较重的任务（如测试）
   - 使用 `&` 后台执行非关键任务

### 🐛 调试

1. **测试脚本独立运行**
   ```bash
   echo '{"tool_name":"Bash","tool_input":{"command":"ls"}}' | bash .claude/hooks/your-hook.sh
   echo $?  # 查看退出码
   ```

2. **查看日志**
   - Hook 的 stderr 会显示在 Claude Code 界面
   - 使用日志文件记录调试信息

3. **临时禁用 hooks**
   - 重命名 `settings.json` 为 `settings.json.bak`
   - 或者使用 `.claude/settings.local.json` 覆盖配置

### 📝 维护

1. **版本控制**
   - 将通用的 hooks 提交到仓库
   - 个人偏好配置放在 `.claude/settings.local.json`

2. **文档化**
   - 为每个 hook 脚本添加注释
   - 记录添加 hook 的原因

3. **定期审查**
   - hooks 可能会过时
   - 项目变化时更新 matcher 规则

---

## 常见问题

### Q: Hook 没有生效？

1. 检查文件路径是否正确
2. 确认 JSON 语法无误
3. 检查脚本是否有执行权限
4. 查看 Claude Code 输出中是否有错误信息

### Q: 如何临时跳过某个 hook？

目前没有直接跳过单个 hook 的方法，可以：
- 临时重命名配置文件
- 在脚本开头添加条件判断

### Q: Hook 执行顺序是怎样的？

同一事件类型的 hooks 按照配置文件中定义的顺序依次执行。

### Q: 一个 hook 失败后，其他 hook 还会执行吗？

PreToolUse 中，如果某个 hook 返回退出码 2，后续 hooks 不会执行，操作被阻止。
其他情况下，hooks 会继续执行。

---

## 进阶技巧

### 条件 Hook（根据项目类型）

```bash
#!/bin/bash
# 根据项目类型执行不同操作

if [ -f "package.json" ]; then
    # Node.js 项目
    # ...
elif [ -f "requirements.txt" ] || [ -f "pyproject.toml" ]; then
    # Python 项目
    # ...
elif [ -f "Cargo.toml" ]; then
    # Rust 项目
    # ...
fi
```

### Hook 链（一个 hook 调用另一个）

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit",
        "hooks": [
          {
            "type": "command",
            "command": "bash -c '.claude/hooks/format.sh && .claude/hooks/lint.sh && .claude/hooks/test.sh'"
          }
        ]
      }
    ]
  }
}
```

---

## 参考资源

- [Claude Code Hooks 官方文档](https://code.claude.com/docs/en/hooks)
- [Claude Code Hooks 指南](https://code.claude.com/docs/en/hooks-guide)
