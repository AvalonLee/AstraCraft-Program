---
record_type: entry-record
id: openworker
name_zh: "OpenWorker 桌面 AI 协作工作台与 Harness SDK"
name_en: "OpenWorker — Desktop AI Coworker & Agent Harness SDK"
summary_zh: "吴恩达团队的本地优先桌面 AI 协作工作台与 Agent Harness SDK：用自备或本地模型完成研究、写作、代码审查与跨工具任务，带审批分级、审计记录与 OpenShell 沙箱，另附终端 Agent 团队 CLI。"
summary_en: "Local-first desktop AI coworker and agent harness SDK: bring your own model to research, write and review code across connectors, with approval tiers, audit trails and OpenShell sandboxing."
category: agent-infra
mode: deploy
tags: [ai-agent, multi-agent, mcp, cli, framework, self-hosted]
languages: [python, rust, typescript]
doc_languages: [en]
license: MIT
homepage: https://openworker.com
repo: https://github.com/andrewyng/openworker
docs_url: https://github.com/andrewyng/openworker/tree/main/docs
tier: standard
metrics:
  stars: 23741
  pushed_at: "2026-12-17T05:43:48Z"
  checked_at: "2026-12-17"
  archived: false
related: [orca, openbot, freehand]
aliases: [OpenWorker, OpenWorker Desktop, WorkerBots, openworker-harness-sdk]
risk_notes: "桌面端处 open beta（最新 release v0.3.1，2026-10-05），SDK 处 0.1.0-beta.7 活跃开发期，API 仍在变且官方明确暂不接受 SDK PR；Windows 安装包尚未代码签名（SmartScreen 会告警），macOS 已签名公证并自动更新。本地优先但不等于离线：提示词、文件与工具结果会发给你选择的模型供应商（可用 Ollama / LM Studio / llama.cpp / vLLM 本地模型）；连接器 OAuth 握手由官方小型云服务代理，可免登录改用自建凭据。Agent 默认以你的用户权限执行命令与文件操作，OpenShell 沙箱需手动开启、并非默认强制；自动批准模式依赖 reviewer 模型判断，属判断而非保证，高风险 / 不可逆操作才强制人工确认，仍建议先用低权限与测试目录；Slack @OpenWorker 与定时任务会自动跑任务，注意最小授权；终端 Agent 团队 WorkerBots 的本地 Agent 同样以你的权限运行，仅在你信任的文件夹使用，并先提交要让 worker 看到的文件。桌面端依赖 Python 3.10+ / Node 20+ / Rust（从源码构建）；不含模型额度，费用按自备 API Key 或订阅计。"
added_at: "2026-12-17"
updated_at: "2026-12-17"
---

# OpenWorker 桌面 AI 协作工作台与 Harness SDK

> 吴恩达团队的本地优先 AI 同事：桌面端 + Agent Harness SDK + 终端 Agent 团队。上游：[andrewyng/openworker](https://github.com/andrewyng/openworker) · 许可证：MIT · 官网：[openworker.com](https://openworker.com)

## 这是什么

OpenWorker 是 Andrew Ng 团队开源的 AI 协作工具，2026-07-20 创建，包含三个部分：

- **OpenWorker Desktop App（open beta）**：本地运行的 AI coworker，用来做研究、写报告 / 文档 / 表格、审查代码、处理跨工具任务；自选云端模型（OpenAI / Anthropic / Google Gemini / OpenRouter 等）或本地模型（Ollama / LM Studio / llama.cpp / vLLM）；内置 25+ 连接器（GitHub、Slack、邮件、日历等）与 MCP 工具接入；可以把任务从 Slack 里 `@OpenWorker` 委派，支持定时重复任务、专业技能包（先发安全类），并带审批、审计与可选沙箱的治理架构。
- **OpenWorker harness SDK**：把自己的桌面 / Web / 本地应用接上 Agent 能力——npm 包 `@openworkerai/harness-sdk`（TypeScript，管理 Rust 引擎子进程）或把 Rust 引擎嵌入进程内；负责 agent loop、工具调用、审批、流式输出与持久会话，并可扩展子 Agent、多 Agent 团队、OpenShell 沙箱与可观测性。配套 builder skill 可让 Claude Code / Codex / Cursor / Copilot 等编码 Agent 直接生成接入 SDK 的应用。
- **WorkerBots 终端（owteams）**：终端里的 Agent 团队，Lead 把需求拆成工单，多个 worker 并行开发并在本地 Git 分支集成，带 Work board 看板；可 `owteams serve` 托管到远端并用浏览器看板。

治理是 OpenWorker 的设计核心：硬底线（危险与不可逆操作永远人工确认，全自动模式也不降级）、逐级审批（默认每次审批 → 沉淀为常驻规则 → 配置白名单；自动批准时由 reviewer 模型放行常规操作并升级不确定项，连续拒绝触发熔断）、逐调用审计（记录谁批准、模型判断依据），以及可选的 NVIDIA OpenShell 沙箱（每个 Agent 一个 Linux 容器，只挂载会话文件夹与网络白名单；macOS 用系统沙箱，Windows 用隐藏本地账户）。本地优先：agent loop、对话、连接器令牌与模型密钥存在本机，唯一云组件是连接器 OAuth 握手代理。

## 怎么部署运行

```bash
# 桌面端（open beta，最新 release v0.3.1）
#   macOS 12+（Apple Silicon，已签名公证、支持自动更新）：
#   https://download.openworker.com/mac
#   Windows 10/11 x64（尚未代码签名，SmartScreen 会告警、支持自动更新）：
#   https://download.openworker.com/windows

# 终端 Agent 团队 WorkerBots（需 Node.js 20+ 与 Git）
npm install -g @openworkerai/agent-teams-cli@beta
owteams

# 在自有应用里接入 harness SDK（TypeScript；也可内嵌 Rust 引擎）
npm install @openworkerai/harness-sdk

# 让编码 Agent 按 SDK 生成应用（builder skill）
npx @openworkerai/openworker-harness-builder --agent claude --project .

# 从源码运行桌面端（Python 3.10+ / Node 20+ / Rust；Windows 在 Git Bash 或 WSL 执行）
git clone https://github.com/andrewyng/openworker.git && cd openworker
bash packaging/setup_dev_env.sh
.venv/bin/python -m coworker.server.run --cwd ~/some/project --port 8765
cd surfaces/gui && npm install && npm run dev   # 浏览器 UI；Tauri 桌面壳改用 npm run tauri dev
```

## 怎么用

1. **桌面端起步**：打开应用 → Settings → Models & Keys 接入模型（自带 Key 或 Ollama 本地模型）→ 选一个工作文件夹 → 用自然语言提任务，在工具活动流里逐项审阅并批准待确认操作。
2. **接工具与派活**：按需连接 GitHub / Slack / 邮件 / 日历等连接器或添加 MCP 工具；在 Slack 里 `@OpenWorker` 把任务派到本机执行并把回复发回线程；用定时任务做晨报、周报等重复工作。
3. **用 SDK 建应用**：`Harness.start()` → `setModelProvider()` → `createAgent()` → `agent.newSession()` → `session.run()`；让编码 Agent 用 builder skill 按示例生成应用，再按需加子 Agent、团队、OpenShell 沙箱。
4. **开始沙箱与审批策略**：在设置里开启 OpenShell / 系统沙箱，按任务敏感度调整审批级别；用审计记录核对每次工具调用的批准来源与理由。
5. **终端 Agent 团队**：`owteams` 启动 Lead 会话，让它拆工单并分派给 worker；输入 `/board` 或用 `owteams serve` 在浏览器看板跟进、用 `@work-N` 给工单留言。

## 注意事项

- **早期状态**：桌面端是 open beta（v0.3.1，2026-10-05 发布），harness SDK 为 0.1.0-beta.7 且活跃开发，官方明确暂缓接收 SDK PR；接口与功能变化快，锁定版本使用。
- **安装包签名**：Windows 构建未签名，SmartScreen 会拦截提示；macOS 已签名公证。
- **本地优先不等于离线**：任务内容会发给所选模型供应商；连接器 OAuth 握手走官方代理服务，不接受可改用手建凭据 / API Key，免登录也能用。
- **权限与沙箱**：Agent 以你的用户权限执行命令与写文件，sandbox 需要手动开启而非默认开启；自动批准由 reviewer 模型判断，只是判断不是保证，硬底线与审计记录才是兜底。先用低权限账号与测试目录，重要数据另做备份。
- **WorkerBots 本地风险**：Lead 与 worker 在本机运行命令，只在你信任的文件夹里用，已有项目先提交好需要被看到的文件。
- **模型费用**：不自带额度，按自备 API Key 或订阅计费。
- **许可证**：MIT，允许商用；模型中转与第三方连接器另有各自条款。
