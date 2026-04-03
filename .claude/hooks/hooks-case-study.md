# Claude Code Hooks 案例教程：审计日志系统

## 目录结构示例

```
项目根目录/
└── .claude/
    ├── settings.json          # 配置文件：定义何时触发哪些 hooks
    ├── settings.local.json    # 本地覆盖配置（gitignored，可选）
    └── hooks/                 # 所有 hook 脚本存放目录
        ├── pre-bash-firewall.sh    # PreToolUse: 阻止危险命令
        ├── pre-edit-protect.sh     # PreToolUse: 保护敏感文件
        ├── post-edit-format.sh     # PostToolUse: 自动格式化
        └── audit-log.sh            # 审计日志记录
```

## 配置文件 `.claude/settings.json`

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
          }
        ]
      },
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "bash .claude/hooks/pre-edit-protect.sh"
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
          }
        ]
      }
    ]
  }
}
```

## Hook 脚本基本结构

每个脚本都需要以下要素：

```bash
#!/bin/bash
# 脚本注释说明

# 1. 从 stdin 读取 JSON 输入
read -r INPUT

# 2. 使用 jq 解析需要的字段
TOOL_NAME=$(echo "$INPUT" | jq -r '.tool_name')
COMMAND=$(echo "$INPUT" | jq -r '.tool_input.command // empty')
FILE_PATH=$(echo "$INPUT" | jq -r '.tool_input.file_path // empty')

# 3. 你的业务逻辑
# ...

# 4. 返回退出码
# 0 = 允许/正常
# 2 = 阻止操作（仅 PreToolUse）
# 1 = 错误但继续
exit 0
```

## 必备依赖

Hook 脚本依赖 `jq` 解析 JSON：

```bash
# macOS
brew install jq

# Ubuntu/Debian
sudo apt-get install jq

# Windows (Git Bash / WSL)
winget install jqlang.jq
```

## 权限设置

创建脚本后必须赋予执行权限：

```bash
chmod +x .claude/hooks/*.sh
```

## 快速开始完整示例

```bash
# 1. 创建目录
mkdir -p .claude/hooks

# 2. 创建配置文件
cat > .claude/settings.json << 'EOF'
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "bash .claude/hooks/safety-check.sh"
          }
        ]
      }
    ]
  }
}
EOF

# 3. 创建 hook 脚本
cat > .claude/hooks/safety-check.sh << 'EOF'
#!/bin/bash
read -r INPUT
COMMAND=$(echo "$INPUT" | jq -r '.tool_input.command')

if echo "$COMMAND" | grep -qE "^rm -rf /"; then
    echo "阻止危险命令: $COMMAND" >&2
    exit 2
fi
exit 0
EOF

# 4. 赋予权限
chmod +x .claude/hooks/safety-check.sh
```

## 测试 Hook 脚本

不启动 Claude Code，直接测试脚本：

```bash
# 模拟输入测试
echo '{"tool_name":"Bash","tool_input":{"command":"ls -la"}}' | bash .claude/hooks/safety-check.sh
echo $?  # 查看退出码

# 测试阻止场景
echo '{"tool_name":"Bash","tool_input":{"command":"rm -rf /"}}' | bash .claude/hooks/safety-check.sh
echo $?  # 应该返回 2
```
