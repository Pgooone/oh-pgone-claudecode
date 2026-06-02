# Oh-Pgone-ClaudeCode

> **中文本地化 Claude Code 生态构建计划**
> 
> 让 AI 编程助手从"可用"变为"好用"，从"工具"变为"伙伴"

---

## 🌟 项目愿景

本项目致力于打造一套完整的中文本地化 **Claude Code 增强生态**，借鉴 [everything-claude-code](https://github.com/affaan-m/everything-claude-code) 的优秀架构，同时针对中文开发者习惯、国内企业场景和合规要求进行深度优化。

### 核心理念

```
┌─────────────────────────────────────────────────────────────┐
│                    分层架构设计                              │
├─────────────────────────────────────────────────────────────┤
│  Layer 3: Tools (工具层)                                     │
│           AgentShield │ CostGuard │ GitHelper │ AutoFormat  │
├─────────────────────────────────────────────────────────────┤
│  Layer 2: Application (应用层)                               │
│           Agents │ Skills │ Commands │ Workflows            │
├─────────────────────────────────────────────────────────────┤
│  Layer 1: Foundation (基础层)                                │
│           Hooks │ Memory │ Security │ Core Engine           │
└─────────────────────────────────────────────────────────────┘
```

---

## 📁 项目结构

```
oh-pgone-claudecode/
├── .claude/                          # Claude Code 配置目录
│   ├── CLAUDE.md                     # 全局规则（中文输出）
│   ├── ROADMAP.md                    # 开发路线图
│   │
│   ├── core/                         # 【核心引擎】
│   │   ├── engine/                   # 核心处理引擎
│   │   ├── router/                   # 模型路由系统
│   │   └── scheduler/                # 任务调度器
│   │
│   ├── hooks/                        # 【生命周期钩子】
│   │   ├── active/                   # 已激活的 hooks
│   │   │   ├── audit-log.sh          # 审计日志 (PreToolUse)
│   │   │   ├── audit-log-post.sh     # 审计日志 (PostToolUse)
│   │   │   └── README.md             # Hooks 文档
│   │   ├── archive/                  # 归档的 hooks
│   │   └── templates/                # Hook 模板
│   │
│   ├── skill/                        # 【技能库】
│   │   ├── docx/                     # Word 文档处理
│   │   ├── find-skills/              # 技能查找
│   │   ├── web-access/               # 网页访问
│   │   ├── wordtranslate/            # Word 翻译
│   │   ├── stop-notification/        # Stop 音频通知
│   │   ├── deploy-long-running-agent/# 长时自动编程 Agent 工作区部署
│   │   ├── spec-to-prd/              # 规格/招标文档 → 需求工件流水线
│   │   └── templates/                # Skill 模板
│   │
│   ├── agents/                       # 【智能体】
│   │   ├── core/                     # 核心 Agents
│   │   ├── workflow/                 # 工作流 Agents
│   │   ├── vertical/                 # 垂直领域 Agents
│   │   └── security/                 # 安全相关 Agents
│   │
│   ├── commands/                     # 【斜杠命令】
│   │   ├── dev/                      # 开发命令
│   │   ├── ops/                      # 运维命令
│   │   ├── analysis/                 # 分析命令
│   │   └── utils/                    # 工具命令
│   │
│   ├── memory/                       # 【记忆系统】
│   │   ├── short-term/               # 短期记忆（会话级）
│   │   ├── long-term/                # 长期记忆（项目级）
│   │   └── patterns/                 # 模式提取
│   │
│   ├── security/                     # 【安全体系】
│   │   ├── auditor/                  # 审计器
│   │   ├── scanner/                  # 扫描器
│   │   └── policies/                 # 安全策略
│   │
│   ├── plugins/                      # 【插件管理】
│   │   ├── cache/                    # 插件缓存
│   │   ├── marketplaces/             # 市场配置
│   │   └── data/                     # 插件数据
│   │
│   ├── docs/                         # 【文档】
│   │   ├── guides/                   # 使用指南
│   │   ├── api/                      # API 文档
│   │   └── examples/                 # 示例代码
│   │
│   └── tests/                        # 【测试】
│       ├── unit/                     # 单元测试
│       ├── integration/              # 集成测试
│       └── e2e/                      # 端到端测试
│
└── README.md                         # 本文件
```

---

## ✨ 功能特性

### 🔧 已完成功能

#### 1. 审计日志系统 (Audit Logging)
- ✅ **PreToolUse Hook**: 操作前记录
- ✅ **PostToolUse Hook**: 操作后记录
- ✅ **按日期分割**: 自动归档
- ✅ **会话追踪**: 完整的操作链路

```
[2026-04-03 19:06:56] [Session: abc123de] [Pre] [Bash] Command: ls -la
[2026-04-03 19:06:56] [Session: abc123de] [Pre] [Edit] File: src/main.js
[2026-04-03 19:06:56] [Session: abc123de] [Post] [Write] File modified: README.md
```

#### 2. Stop 音频通知 (Stop Notification)
- ✅ **Stop Hook 音频反馈**: Claude 完成回复后自动播放通知音
- ✅ **跨平台配置**: Windows / macOS / Linux 示例全覆盖
- ✅ **Skill 化封装**: 提供可复用的 `stop-notification` Skill

#### 4. Spec-to-PRD 需求工件流水线 (Spec to PRD Pipeline)
- ✅ **五工件流水线**: 结构化解析 → 双语术语表 → 技术分析 → 忠实翻译 → 需求 PRD
- ✅ **全链路追溯**: PRD 需求可追溯到源文档章节，开放问题贯穿全链
- ✅ **多文档类型**: 支持规格书、招标书/RFP、合同、数据手册等
- ✅ **标准化格式**: FR-AREA-NN 需求 ID、四列术语表、风险登记表、追溯矩阵
- ✅ **量化验证**: 3 组测试用例，With Skill 通过率 100%（26/26），较基线提升 23%

#### 3. 长时自动编程 Agent 部署 (Deploy Long-Running Agent)
- ✅ **PRD 转 Agent 工作区**: 读取 PRD 一键生成完整的 AI 自动编程环境
- ✅ **Create + Update 双模式**: 从零创建或在已有项目上增量追加需求
- ✅ **多技术栈支持**: Python / Node.js / Go / Java / Rust 自动检测
- ✅ **双平台自动化**: Bash + PowerShell 无人值守循环脚本
- ✅ **原生选择界面**: 使用 Claude Code AskUserQuestion 让用户选择开发模式
- ✅ **方法论**: 基于 SamuelQZQ 本土化实践 + Anthropic 官方文章

### 🚧 开发中功能

#### 2. 核心引擎 (Core Engine)
- 🔄 **NanoClaw 路由**: 智能模型选择
- 🔄 **任务调度**: 子 Agent 并行编排
- 🔄 **Session 管理**: 生命周期控制

#### 3. 记忆系统 (Memory System)
- 🔄 **短期记忆**: 上下文缓存
- 🔄 **长期记忆**: 持久化存储
- 🔄 **模式提取**: 自动学习 (Instincts)

#### 4. 安全体系 (Security)
- 🔄 **AgentShield**: 配置审计
- 🔄 **策略引擎**: 危险操作拦截
- 🔄 **合规检查**: 企业级安全

---

## 🚀 快速开始

### 安装

```bash
# 克隆项目
git clone https://github.com/yourusername/oh-pgone-claudecode.git

# 进入目录
cd oh-pgone-claudecode

# 设置执行权限（Windows Git Bash）
chmod +x .claude/hooks/active/*.sh

# 将 .claude 目录链接到你的项目（或使用全局配置）
ln -s "$(pwd)/.claude" /path/to/your/project/.claude
```

### 使用审计日志

配置完成后，所有 Claude Code 操作将自动记录到 `.claude/logs/audit-YYYY-MM-DD.log`。

查看日志：
```bash
cat .claude/logs/audit-$(date +%Y-%m-%d).log
```

---

## 📖 文档

| 文档 | 说明 |
|-----|------|
| [ROADMAP.md](.claude/ROADMAP.md) | 开发路线图和迭代计划 |
| [hooks/README.md](.claude/hooks/README.md) | Hooks 使用指南 |
| [hooks-case-study.md](.claude/hooks/hooks-case-study.md) | Hooks 案例教程 |
| [claude-code-hooks-guide.md](.claude/hooks/claude-code-hooks-guide.md) | 完整 Hooks 指南 |
| [skill/stop-notification](.claude/skill/stop-notification/SKILL.md) | Stop 音频通知 Skill |
| [skill/spec-to-prd](.claude/skill/spec-to-prd/SKILL.md) | 规格/招标文档 → 需求工件流水线 Skill |
| [skill/deploy-long-running-agent/SKILL.md](.claude/skill/deploy-long-running-agent/SKILL.md) | 长时自动编程 Agent 部署 Skill |
| [skill/deploy-long-running-agent/JOURNEY.md](.claude/skill/deploy-long-running-agent/JOURNEY.md) | Skill 制作历程与经验总结 |

---

## 🎯 借鉴与差异

### 参考 everything-claude-code

本项目在以下方面借鉴了 [everything-claude-code](https://github.com/affaan-m/everything-claude-code) 的优秀实践：

| 功能 | ECC 实现 | 本项目差异化 |
|-----|---------|-------------|
| **架构设计** | 分层架构 | 保持一致 |
| **AgentShield** | 1282 测试，102 规则 | 增加中文合规 |
| **Continuous Learning** | Instincts 系统 | 中文代码习惯 |
| **Token Optimization** | CostGuard | 国内模型适配 |
| **Skills System** | 119+ Skills | 中文场景专用 |
| **Memory** | 跨会话持久化 | 企业隐私保护 |
| **NanoClaw** | 路由系统 | 混合云部署 |

### 中文本地化特色

1. **语言优化**: 针对中文开发习惯优化 Skills
2. **文档中文**: 所有文档均为中文编写
3. **合规适配**: 符合国内企业安全合规要求
4. **模型兼容**: 支持国内主流大模型

---

## 📅 开发路线图

| 版本 | 目标 | 预计时间 |
|-----|------|---------|
| v0.1.0 | ✅ 基础架构 + Hooks 审计 | 已完成 |
| v0.1.1 | ✅ 脚手架可用性（Marketplace 配置） | 已完成 |
| v0.2.0 | 🚧 核心引擎 + 记忆系统 | 2-3 周 |
| v0.3.0 | 📅 20+ Skills | 3-4 周 |
| v0.4.0 | 📅 10+ Agents | 4-6 周 |
| v1.0.0 | 📅 企业级功能 | 长期规划 |

详细规划见 [ROADMAP.md](.claude/ROADMAP.md)

---

## 🤝 贡献指南

### 如何贡献

1. **Fork 项目**
2. **创建分支**: `git checkout -b feature/your-feature`
3. **提交更改**: `git commit -am 'Add some feature'`
4. **推送分支**: `git push origin feature/your-feature`
5. **创建 Pull Request**

### 贡献方向

- 🌟 **中文 Skills**: 开发中文场景专用技能
- 🔒 **安全规则**: 完善安全审计规则库
- 📚 **文档改进**: 补充使用案例和教程
- 🐛 **Bug 修复**: 修复已知问题
- 💡 **新功能**: 实现路线图中的功能

---

## 📄 许可证

[MIT](LICENSE)

---

## 🙏 致谢

- [everything-claude-code](https://github.com/affaan-m/everything-claude-code) - 优秀的架构参考
- [Claude Code](https://claude.ai/code) - Anthropic 的官方工具
- [Anthropic](https://www.anthropic.com) - 创造 Claude

---

## 📞 联系方式

- **GitHub Issues**: [提交问题](https://github.com/yourusername/oh-pgone-claudecode/issues)
- **Discussions**: [参与讨论](https://github.com/yourusername/oh-pgone-claudecode/discussions)

---

**🌟 如果这个项目对你有帮助，请给个 Star！**
