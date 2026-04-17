---
name: deploy-long-running-agent
description: |
  Deploy a complete long-running AI coding agent workspace from a PRD document.
  Use this skill whenever the user wants to set up an autonomous multi-session AI coding pipeline,
  mentions "auto coding agent", "long running agent", "CLAUDE.md workflow", or asks to scaffold
  a project for iterative AI development based on a PRD or spec.
  Also trigger when the user says things like "turn this PRD into an agent project",
  "help me build a task-driven AI coding harness", or references SamuelQZQ / Anthropic long-running agents.
  Also trigger when the user wants to UPDATE an existing agent workspace with new PRD requirements.

  ## Usage Examples

  **Create from scratch:**
  ```
  "帮我把 PRD.md 部署成自动编程 Agent 工作区"
  "将这个产品需求文档转为 AI 编码 Agent 项目"
  "用 SamuelQZQ 的方法给我的 PRD 搭一套自动化开发环境"
  ```

  **Update existing workspace:**
  ```
  "在这个已有项目上追加新 PRD 的需求"
  "给现有 Agent 项目添加新功能模块"
  "更新 task.json 加入这些新需求"
  ```

  After the skill finishes scaffolding, it will present a native Claude Code choice
  for how to start development (Manual / Semi-Auto / Full-Auto). Do not proceed
  with task execution until the user explicitly selects a mode.
---------------------------------------------------------------------------------------------------------

# Deploy Long-Running Agent Workspace

This skill reads a Product Requirements Document (PRD) and scaffolds or updates a workspace for long-running autonomous AI coding using the "artifacts over context compaction" methodology (inspired by SamuelQZQ's auto-coding-agent-demo and Anthropic's "Effective Harnesses for Long-Running Agents").

## Core Philosophy

Instead of relying on LLM context compression to remember state across sessions, this methodology uses **environment artifacts**:

- `CLAUDE.md` — fixed workflow rules (system prompt)
- `task.json` — structured task list (single source of truth)
- `progress.txt` — human-readable session logs
- `init.sh` — standardized environment recovery
- `git commit` — code change history

Each new Claude Code session starts with a **clean context window**, reads these artifacts, and completes **exactly one task**.

## Inputs

The user should provide:

1. **Path to a PRD file** (markdown or text)
2. **Target directory name** (optional; defaults to a slug derived from the product name)

If the user does not explicitly provide both, ask for the PRD path before proceeding.

## Mode Detection

Before starting, check if the target directory already exists and contains a valid agent workspace (look for `CLAUDE.md`, `task.json`, `init.sh`).

- **If NO existing workspace** → Enter **Create Mode** (Steps 1–10)
- **If existing workspace IS FOUND** → Enter **Update Mode** (Steps 11–14)

Report which mode was detected to the user.

---

## CREATE MODE — Build from Scratch

### Step 1: Read and analyze the PRD

Read the PRD file thoroughly. Extract:

- Product name and description
- Target users and positioning
- Tech stack (language, framework, database, external APIs, etc.)
- Feature list with priorities (P0/P1/P2)
- MVP scope
- Data models / schemas
- API requirements
- Notification / integration requirements
- Any special constraints (rate limits, auth methods, etc.)

### Step 2: Detect tech stack

Based on the PRD, determine the primary stack. Use these signals:

- **Python**: mentions Python, FastAPI, Django, Flask, pandas, pytest, APScheduler, SQLite, PostgreSQL, httpx, requests
- **Node.js / Next.js**: mentions Next.js, React, TypeScript, npm, Express, Prisma, Tailwind
- **Go**: mentions Go, Gin, Echo, GORM
- **Java / Spring**: mentions Java, Spring Boot, Maven
- **Rust**: mentions Rust, Actix, Tokio
- **Other**: generic web, mobile, etc.

Store this decision; it will shape `init.sh`, `CLAUDE.md`, and directory structure.

### Step 3: Create target directory and basic structure

Create the target directory and subdirectories based on the stack. Typical structure:

**Python backend:**

```
project-name/
├── api/
├── core/
├── notify/
├── storage/
├── utils/
├── data/
└── tests/
```

**Next.js full-stack:**

```
project-name/
├── src/
│   ├── app/
│   ├── components/
│   └── lib/
├── supabase/
└── tests/
```

**Generic:**

```
project-name/
├── src/
├── tests/
└── docs/
```

Create empty `__init__.py` or `index.ts` placeholder files as needed.

### Step 4: Generate `architecture.md`

Write a comprehensive architecture document including:

1. **Project Overview** — what the product does
2. **Tech Stack Table** — layer-by-layer choices
3. **System Architecture Diagram** — Mermaid flowchart
4. **Core Business Process Diagrams** — Mermaid flowcharts for key user flows
5. **Data Model** — ER diagram (Mermaid) + table definitions
6. **API Design** — method, path, description tables
7. **External Service Integration** — endpoints, auth, request/response examples
8. **Configuration Design** — key config fields
9. **Notification / Message Templates** — if applicable

Use concrete details from the PRD. Do not make up endpoint URLs or API keys unless the PRD provides them.

### Step 5: Generate `task.json`

Convert the PRD feature list into **5–15 executable tasks**, ordered by dependency:

1. **Project scaffold** — dependencies, config templates, directory structure
2. **External API / client modules** — wrappers for third-party APIs
3. **Data layer** — database schemas, migrations, models, CRUD
4. **Core business logic** — domain services, analyzers, schedulers
5. **Integration layer** — notifications, webhooks, exports
6. **Entry point / orchestration** — main.py, server startup, scheduler registration
7. **Testing** — unit tests, integration tests
8. **Final polish** — linting, end-to-end validation, documentation

Each task must be a JSON object:

```json
{
  "id": 1,
  "title": " concise task title",
  "description": "what this task accomplishes",
  "steps": [
    "specific verifiable step 1",
    "specific verifiable step 2",
    "specific verifiable step 3"
  ],
  "passes": false
}
```

Rules:

- `steps` should be concrete enough that an AI agent can verify them
- foundational tasks (scaffold, DB, auth) come before feature tasks
- `passes` is always `false` initially
- IDs must be sequential starting from 1

### Step 6: Generate `CLAUDE.md`

This is the **Agent Workflow Bible**. It must include:

1. **Project Context** — one-line summary
2. **Mandatory Agent Workflow** — 6 steps:
   - Step 1: Initialize Environment (`./init.sh`)
   - Step 2: Select Next Task (`task.json`, `passes: false`)
   - Step 3: Implement the Task
   - Step 4: Test Thoroughly (stack-specific commands)
   - Step 5: Update `progress.txt`
   - Step 6: Commit Changes (all in one commit)
3. **Blocking Issues Section** — when to stop, what NOT to do (no fake commits, no marking passes true)
4. **Project Structure** — directory map
5. **Commands** — stack-specific dev/test/build commands
6. **Coding Conventions** — stack-specific style rules
7. **Key Rules** — one task per session, test before commit, never remove tasks

Tailor testing commands to the detected tech stack:

- **Python**: `python -m pytest tests/`, `python -m py_compile`, `ruff check .`, `mypy`
- **Node.js**: `npm run lint`, `npm run build`, `npm test`, browser tests with Playwright
- **Go**: `go test ./...`, `go build`, `go vet`
- **Java**: `./mvnw test`, `./mvnw compile`

### Step 7: Generate `init.sh`

Write a bash script that:

- Checks required language/runtime version
- Installs dependencies (creates venv / runs npm install / go mod download)
- Starts dev server if needed
- Checks for `.env` and warns if missing
- Runs a quick syntax/compilation check
- Handles Windows (Git Bash/msys) vs Unix path differences for virtual envs

Make `init.sh` executable (`chmod +x init.sh`).

### Step 8: Generate automation scripts

Read the bundled templates from `assets/run-automation.sh.template` and `assets/run-automation.ps1.template`. Adapt them for the current project by replacing ALL placeholders:

- Replace `[PROJECT_NAME]` with the actual product name from the PRD
- Replace `[TEST_COMMANDS]` with stack-specific test commands (e.g., `python -m pytest tests/` for Python, `npm test` for Node.js, `go test ./...` for Go)
- Remove any stack-specific references that do not match the detected tech stack

Save both files to the target directory and make `run-automation.sh` executable.

### Step 9: Generate remaining scaffold files

**`.env.example`**

- All API keys, tokens, webhook URLs, database URLs mentioned in the PRD
- Section comments for readability

**`README.md`**

- Project title and one-line description
- Core features bullet list
- Quick start (run `./init.sh`, configure `.env`, start development)
- Test command

**`QUICKSTART.md`**

- Environment requirements
- Unzip / clone instructions
- `./init.sh` → `cp .env.example .env` → `git init` → start agent workflow
- All three run modes (manual, semi-auto, full-auto) with platform-specific commands
- Windows users get `.\run-automation.ps1 -Runs 10`
- Linux/macOS/Git Bash users get `./run-automation.sh 10`

**`TECH-NOTES.md`**

- Explain the long-running agent methodology
- Why artifacts beat context compaction
- The role of `CLAUDE.md`, `task.json`, `progress.txt`, `git`
- Reference links with real URLs:
  - SamuelQZQ's project: `https://github.com/SamuelQZQ/auto-coding-agent-demo`
  - Anthropic article: `https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents`

**`progress.txt`**

- Header comment only: `# Progress Log`

**`main.py`** **/** **`index.ts`** **/** **`main.go`** **stub**

- A minimal runnable entry point that prints "\[Project] initialized, waiting for full implementation"

**`config.py`** **/** **`config.ts`** **/** **`config.go`** **stub**

- A minimal configuration dataclass/struct with placeholders for key env vars

### Step 10: Package into a zip file

Create a zip archive of the target directory, excluding any virtual environments or cache files.

Report the final file path to the user.

---

## UPDATE MODE — Incremental PRD Changes

If an existing agent workspace is detected (contains `CLAUDE.md`, `task.json`, `init.sh`), follow these steps instead of creating from scratch.

### Step 11: Read existing workspace state

Read the current files to understand what's already done:
- `task.json` — note which tasks have `passes: true` vs `passes: false`
- `progress.txt` — understand development history
- `architecture.md` — understand current architecture
- `CLAUDE.md` — understand existing workflow rules

### Step 12: Read the new/updated PRD

Read the new PRD and identify what's **new or changed** compared to the existing workspace:

- New features not in current `task.json`
- Changed requirements for existing features
- New external APIs or integrations
- Tech stack changes

**DO NOT** modify tasks that are already `passes: true`. Those are considered completed.

### Step 13: Merge task.json

Update `task.json` following these rules:

1. **Keep all existing tasks** with their current `passes` status
2. **Append new tasks** at the end with the next sequential IDs
3. **Mark modified tasks** (requirements changed) as `passes: false` even if they were previously `passes: true`
4. **Preserve completed work** — do not delete or renumber existing tasks

Example merge:

```json
{
  "project": "My Project",
  "tasks": [
    // Existing tasks preserved
    { "id": 1, "title": "Scaffold", ..., "passes": true },
    { "id": 2, "title": "Auth", ..., "passes": true },
    { "id": 3, "title": "Old Feature", ..., "passes": false },
    // NEW tasks appended
    { "id": 4, "title": "New Feature from PRD", ..., "passes": false },
    { "id": 5, "title": "Another New Feature", ..., "passes": false }
  ]
}
```

### Step 14: Update affected files

Only update files that are affected by the PRD changes:

- **`architecture.md`** — add new components, APIs, data models
- **`CLAUDE.md`** — update if tech stack or testing commands changed
- **`init.sh`** — add new dependencies if needed
- **`.env.example`** — add new environment variables
- **`README.md`** — update feature list
- **`QUICKSTART.md`** — update if workflow changed
- **`progress.txt`** — append a note: `## [Date] - PRD Update: [description]`

Do NOT touch `run-automation.sh`, `run-automation.ps1`, or `TECH-NOTES.md` unless their content is directly affected.

---

## AFTER BUILD / UPDATE — User Execution Guide

Whether in Create Mode or Update Mode, after all files are generated or updated, **DO NOT start executing tasks automatically**. Instead, **use the AskUserQuestion tool** to present the user with a native Claude Code choice interface.

### Required Action

Call the `AskUserQuestion` tool with a single-select question offering three development modes:

**Question**: `Agent Workspace Ready — How do you want to start development?`

**Options**:

1. **Manual Mode (Recommended for first 1-2 tasks)**
   - Description: `Start an interactive Claude Code session. You confirm each tool call. Best for verifying the Agent understands your project.`
   - Preview: `claude\nThen: "请按照 CLAUDE.md 中的工作流，完成 task.json 中的下一个任务。"`

2. **Semi-Auto Mode (Recommended after tasks are flowing)**
   - Description: `Non-interactive print mode. AI executes tool calls without confirmation. Faster, but review commits carefully.`
   - Preview: `claude -p --dangerously-skip-permissions`

3. **Full-Auto Mode (Unattended loop — use when away)**
   - Description: `Run the automation script that loops N times, starting a fresh Claude Code process each iteration.`
   - Preview: `Linux/macOS/Git Bash: ./run-automation.sh 10\nWindows PowerShell: .\run-automation.ps1 -Runs 10`

**Rules**:
- Wait for the user's answer via AskUserQuestion before doing anything else.
- If the user selects Manual Mode, do NOT execute `claude` yourself. Just tell them the command.
- If the user selects Semi-Auto Mode, do NOT execute `claude -p` yourself. Just tell them the command.
- If the user selects Full-Auto Mode, do NOT execute the script yourself. Just tell them the command.
- If the user does not select any option, **stop here** and let them decide later.

---

## Output Checklist

Before finishing, verify that the target directory contains:

- [ ] `architecture.md`
- [ ] `task.json` (valid JSON, 5–15 tasks for create mode; properly merged for update mode)
- [ ] `CLAUDE.md`
- [ ] `init.sh` (executable)
- [ ] `run-automation.sh` (executable)
- [ ] `run-automation.ps1`
- [ ] `.env.example`
- [ ] `README.md`
- [ ] `QUICKSTART.md`
- [ ] `TECH-NOTES.md`
- [x] `progress.txt`
- [ ] Basic project directory structure
- [ ] A runnable stub entry point
- [ ] A zip file of the entire workspace (create mode only)

## Important Notes

- Do NOT assume the user wants a Next.js app if the PRD says Python. Match the PRD exactly.
- Do NOT invent fake API endpoint URLs or keys. Use placeholders like `your_api_key_here`.
- If the PRD lacks detail on a topic (e.g., database schema), infer a reasonable minimal design and document it.
- The goal is a **ready-to-use agent harness**, not a fully implemented product. The AI will write the actual code in subsequent sessions.
- **NEVER start executing tasks without explicit user consent.** Always present the three-mode choice and wait.
