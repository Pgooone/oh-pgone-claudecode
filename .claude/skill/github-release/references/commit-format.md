# Commit Message 规范

## 格式

```
<版本号>: <简短描述>

- 变更点 1
- 变更点 2

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>
```

## 示例

```
v0.1.1: 添加 marketplace 配置，支持脚手架标准化分发

- 新增 .claude/settings.json：默认 hooks 配置
- 新增 .claude/plugins/marketplace.json：marketplace 定义
- 新增 .claude/plugins/plugin.json：插件元数据
- 更新 ROADMAP.md：新增 v0.1.1 补丁版条目

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>
```

## 注意事项

- 使用中文撰写
- 版本号与 git tag 保持一致
- 变更点使用 `- ` 开头的列表格式
- 不要使用 `git add .` 避免意外提交敏感文件
