#!/bin/bash
# GitHub Release 工具依赖检测脚本

echo "=== 检测发布工具依赖 ==="

ALL_OK=true

# 检测 git
if command -v git &> /dev/null; then
    echo "[OK] git: $(git --version)"
else
    echo "[缺失] git 未安装"
    echo "  安装指引:"
    echo "    Windows: winget install Git.Git"
    echo "    macOS:   brew install git"
    echo "    Linux:   sudo apt install git"
    ALL_OK=false
fi

# 检测 gh
if command -v gh &> /dev/null; then
    echo "[OK] gh: $(gh --version | head -1)"
else
    echo "[缺失] GitHub CLI (gh) 未安装"
    echo "  安装指引:"
    echo "    Windows: winget install GitHub.cli"
    echo "    macOS:   brew install gh"
    echo "    Linux:   https://github.com/cli/cli#installation"
    ALL_OK=false
fi

# 检测 gh 认证
if command -v gh &> /dev/null; then
    if gh auth status &> /dev/null; then
        echo "[OK] gh: 已认证"
    else
        echo "[警告] gh 未认证，请运行: gh auth login"
        ALL_OK=false
    fi
fi

# 检测是否在 git 仓库中
if git rev-parse --is-inside-work-tree &> /dev/null; then
    echo "[OK] 当前目录是 git 仓库"
else
    echo "[缺失] 当前目录不是 git 仓库"
    ALL_OK=false
fi

echo "========================"

if [ "$ALL_OK" = true ]; then
    echo "所有依赖检测通过，可以开始发布流程。"
    exit 0
else
    echo "存在缺失依赖，请先安装后重试。"
    exit 1
fi
