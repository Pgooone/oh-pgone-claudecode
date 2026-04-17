# deploy-long-running-agent Skill 制作历程

## 背景与动机

2026年4月，我们在开发 CS2 饰品价格波动监控系统时，接触到了 SamuelQZQ 的 `auto-coding-agent-demo` 项目。该项目展示了如何让 AI 自动编程持续运行 10 小时，核心方法论来自 Anthropic 的文章《Effective Harnesses for Long-Running Agents》。

我们的目标是：**把这套经过验证的方法论封装成一个可复用的 Claude Code Skill**，让任何人给任意 PRD 都能一键生成完整的 AI 自动编程工作区。

---

## 核心方法论

### 为什么上下文压缩不够？

Anthropic 原文明确指出：

> "Compaction isn't sufficient... even with compaction, which doesn't always pass perfectly clear instructions to the next agent."

LLM 的上下文压缩机制是有损的，无法可靠地在多个 session 之间传递复杂项目的状态。SamuelQZQ 的解决方案是**彻底绕开压缩**，用环境产物（artifacts）来传递状态：

| 产物 | 作用 |
|------|------|
| `CLAUDE.md` | 固定工作流规则，类似系统提示词 |
| `task.json` | 结构化任务清单，单一事实来源 |
| `progress.txt` | 人类可读的 session 日志 |
| `init.sh` | 标准化环境恢复脚本 |
| `git commit` | 代码变更历史作为技术记忆 |

每个新 Claude Code session 启动时，读取这些文件即可恢复现场，**不需要依赖对话历史**。

---

## Skill 设计与实现

### 第一阶段：方法论研究

我们首先深入研究了 SamuelQZQ 的仓库和 Anthropic 原文：

- **SamuelQZQ 项目**: https://github.com/SamuelQZQ/auto-coding-agent-demo
  - 10 小时实验，31 个任务，所有 commit 由 AI 完成
  - 绑死在 Next.js + Playwright 前端项目
  - 只有 bash 自动化脚本

- **Anthropic 文章**: https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
  - 提出 Initializer Agent + Coding Agent 双组件架构
  - 强调 "artifacts over compaction"
  - 但未提供完整的工程化模板

**关键发现**：SamuelQZQ 学到了精髓（用产物替代压缩），但他的项目是**具体项目的 repo**，不是通用工具。这正是我们 skill 要填补的空白。

### 第二阶段：Python 项目落地验证

我们以 CS2 饰品监控（Python 后端）作为第一个验证案例，手动实践了完整流程：

1. 写 `architecture.md` — 系统架构 + Mermaid 图
2. 拆 `task.json` — 10 个可执行任务
3. 写 `CLAUDE.md` — 针对 Python 的 Agent 工作流
4. 写 `init.sh` — 自动创建 venv + 安装依赖
5. 写 `run-automation.sh` + `run-automation.ps1` — 双平台自动化
6. 补充 `.env.example`、`README.md`、`QUICKSTART.md`、`TECH-NOTES.md`

在实践过程中发现了多个工程问题：
- Windows PowerShell 的 `Start-Process` 不支持 `MemoryStream` 作为 stdin
- PowerShell 不允许 stdout 和 stderr 指向同一个文件
- 旧版 PowerShell 不支持 `` `e `` ANSI 转义序列
- `task.json` 可能是数组格式而非对象格式

这些问题都被逐一解决，最终验证了整个流程在 Windows + PowerShell 环境下可行。

### 第三阶段：封装为 Skill

使用 `skill-creator` 将上述流程封装为可复用的 skill。

#### Skill 核心能力

1. **技术栈自动检测** — 从 PRD 中提取 Python/Node.js/Go/Java/Rust 等关键词
2. **Create Mode** — 从零生成完整工作区（Step 1–10）
3. **Update Mode** — 在已有工作区上追加新 PRD 需求（Step 11–14）
4. **双平台自动化脚本** — bash + PowerShell，带 `[PROJECT_NAME]` 和 `[TEST_COMMANDS]` 占位符替换
5. **原生选择界面** — 使用 `AskUserQuestion` 工具让用户选择开发模式

#### Update Mode 设计

这是 SamuelQZQ 原项目没有的功能。当检测到已有工作区时：
- 保留所有 `passes: true` 的已完成任务
- 在末尾追加新任务（ID 连续递增）
- 标记需求变更的任务为 `passes: false`
- 只更新受影响的文件

### 第四阶段：修复通用化问题

在 skill 审查过程中发现了关键问题：

**问题 1：模板层硬编码**
- `run-automation.sh.template` 里写了 `Project: CS2 Monitor`
- `run-automation.ps1.template` 里写了 `pytest` / `py_compile`
- 这会导致生成任意项目时都带上 CS2 残留

**修复**：全部替换为占位符 `[PROJECT_NAME]` 和 `[TEST_COMMANDS]`，由 skill 根据 PRD 动态填充。

**问题 2：TECH-NOTES.md 缺少真实 URL**
- 原文只写了 "Reference links to SamuelQZQ project and Anthropic article"
- 没有给出可点击的链接

**修复**：写入真实 URL：
- `https://github.com/SamuelQZQ/auto-coding-agent-demo`
- `https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents`

**问题 3：缺少用户执行引导**
- 生成完文件后，直接结束，没有告诉用户下一步怎么开始
- 容易让用户困惑

**修复**：在 SKILL.md 的 description 和 AFTER BUILD 部分明确写入使用示例和 AskUserQuestion 选择界面。

---

## 测试与验证

使用 `skill-creator` 的 eval 系统进行了 4 组对比测试：

| 测试 | 配置 | 通过率 | 关键发现 |
|------|------|--------|----------|
| CS2 Monitor (Python) | with skill | **100%** (7/7) | 生成完整，无残留 |
| CS2 Monitor (Python) | without skill | 71% (5/7) | baseline 的 init.sh 用了 `#!/usr/bin/env bash`，CLAUDE.md 缺少关键词 |
| Todo App (Node.js) | with skill | **100%** (3/3) | 正确检测 Node.js + MongoDB |
| Todo App (Node.js) | without skill | 100% (3/3) | 任务数更多但断言少，区分度不够 |

**结论**：with-skill 的输出更标准化，不会因为缺少明确指令而出现格式差异。

---

## 经验教训

### 做得好的

1. **抓住了方法论精髓** — 用产物替代压缩，这是 Anthropic 文章的核心，skill 完全遵循
2. **工程化增强** — Windows 支持、多技术栈、迁移文档、占位符机制
3. **Update Mode** — 填补了原项目的空白，支持增量更新
4. **测试覆盖** — 用 with/without skill 对比验证了 skill 的实际价值

### 可以改进的

1. **模板硬编码** — 初期把 CS2 残留写进了模板，这是典型的"从具体案例抽象到通用工具"时的疏忽
2. **URL 遗漏** — TECH-NOTES.md 只提名字不给链接，对读者不友好
3. **评估粒度** — Todo baseline 断言太少，无法充分区分 skill 和 baseline 的差异
4. **无图形化评审** — eval-viewer 的 `generate_review.py` 在 Windows 环境下有编码问题，最终使用了 `--static` 生成 HTML

---

## 使用方式

### 从零创建

```bash
claude
# "帮我把 PRD.md 部署成自动编程 Agent 工作区"
# "将这个产品需求文档转为 AI 编码 Agent 项目"
# "用 SamuelQZQ 的方法给我的 PRD 搭一套自动化开发环境"
```

### 增量更新

```bash
claude
# "在这个已有项目上追加新 PRD 的需求"
# "给现有 Agent 项目添加新功能模块"
# "更新 task.json 加入这些新需求"
```

Skill 生成完文件后，会弹出 Claude Code 原生选择界面，让用户选择：
- **Manual Mode** — 交互式，逐一手动确认
- **Semi-Auto Mode** — `claude -p`，自动执行无需确认
- **Full-Auto Mode** — `./run-automation.sh 10` 无人值守循环

---

## 参考链接

- SamuelQZQ auto-coding-agent-demo: https://github.com/SamuelQZQ/auto-coding-agent-demo
- Anthropic Effective Harnesses: https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
