---
record_type: entry-record
id: paperclip
name_zh: "Paperclip 管理 AI Agent 团队的开源公司控制台"
name_en: "Paperclip — The Open-Source App to Manage AI Agent Teams"
summary_zh: "MIT 开源自托管的 AI Agent 团队编排平台：把 Claude Code、Codex、Cursor、Gemini CLI、OpenCode、OpenClaw 等编成有组织架构、目标、预算、审批与心跳的「公司」；内置任务线程、技能工作室、定时任务、连接器 / MCP 网关与成本硬停。"
summary_en: "MIT self-hosted orchestration for AI agent teams: org charts, goals, budgets, approvals and heartbeats for Claude Code, Codex, Cursor, OpenClaw and more, plus tasks, skills and MCP."
category: agent-infra
mode: deploy
tags: [ai-agent, multi-agent, self-hosted, mcp, project-management, codex]
languages: [typescript, javascript, rust]
doc_languages: [en]
license: MIT
homepage: https://paperclip.ing
repo: https://github.com/paperclipai/paperclip
docs_url: https://docs.paperclip.ing
tier: standard
metrics:
  stars: 123798
  pushed_at: "2026-12-23T05:12:53Z"
  checked_at: "2026-12-23"
  archived: false
related: [orca, openworker, openbot, kaneo]
aliases: [Paperclip, paperclipai, paperclipai-paperclip]
added_at: "2026-12-23"
updated_at: "2026-12-23"
risk_notes: "MIT 许可（Paperclip Labs, Inc.），可商用。默认遥测开启：收集匿名使用数据，声明不含个人信息、issue 内容、提示词、文件路径与密钥，私有仓库引用会加每安装盐值哈希；可用 `PAPERCLIP_TELEMETRY_DISABLED=1`、`DO_NOT_TRACK=1`、`CI=true` 或配置 `telemetry.enabled: false` 关闭。OpenTelemetry 服务端追踪与 Sentry 错误监控均为可选开启（分别由 `OTEL_EXPORTER_OTLP_ENDPOINT`、`SENTRY_DSN_FRONTEND` / `SENTRY_DSN_BACKEND` 启用），Sentry 有默认采集范围，启用前先读 `doc/observability.md`。部署暴露面：Quickstart 默认 trusted local 回环模式；对局域网 / Tailnet 开放须显式选择 `--bind lan` / `--bind tailnet`（认证 / 私有模式），生产建议自有 Postgres 或 Docker 并自行配置 TLS / SSO / RBAC，不要无认证直接暴露。Agent 会真实执行：替你跑 Claude Code / Codex 等 Agent，可执行命令、改代码、访问工作区并调用已连接服务与公司密钥——连接网关动作分 Allowed / Ask first / Off，托管 GitHub 操作可用责任人身份，务必按最小权限配置连接、密钥范围、审批关口与预算。预算硬停基于已记录花费，用量上报与在途任务可能延迟暂停。公司导出包会省略被引用的密钥值，但普通环境变量明文与本地路径可能残留，分享前审查。依赖与平台：Node.js 24.11+、pnpm 9.15+；本地 Claude / Codex 订阅登录需 Python 3 与对应 CLI（Docker 镜像已含）；源码开发默认构建 Rust 原生 Runner（可设 `PAPERCLIP_RUNNER_BINARY` 用预编译版）。Agent Chat、Databases & Records 与聊天 / 邮件连接器等标记 experimental；云托管与桌面端仍在路线图。项目 2026-03-02 创建，当前 v2026.1221.0（2026-12-22），迭代频繁。"
---

# Paperclip 管理 AI Agent 团队的开源公司控制台

> 如果 OpenClaw 是员工，Paperclip 就是公司。上游：[paperclipai/paperclip](https://github.com/paperclipai/paperclip) · 许可证：MIT · 官网：[paperclip.ing](https://paperclip.ing) · [文档](https://docs.paperclip.ing)

## 这是什么

Paperclip 是 Paperclip Labs 开源的 Node.js 服务 + React UI，用一套「公司」模型来编排 AI Agent 团队：定目标、搭组织架构、给 Agent 分角色与预算、让它们按心跳接活、审核产出并追踪成本。它不训练模型、不做 Agent 框架，也不限定单一供应商——接的是你已有的 Claude Code、Codex、Cursor（含 Cloud）、Gemini CLI、OpenCode、OpenClaw、Hermes、Grok Build、Kimi Code、GitHub Copilot、Google Antigravity，以及任何能收心跳的自定义进程、HTTP 端点或外部 adapter 包。

- **四根支柱**：Agentic 任务管理（任务、审批与复核关口）、Org Chart（人与 Agent 混编的角色 / 汇报线 / 权限边界）、Agent 员工培训（Skill Studio、共享技能、评测与保存的测试用例、技能版本历史与回滚）、Agentic OS（跨供应商运行时、沙箱与 MCP、SSO / GRC / RBAC 与成本控制）
- **任务与心跳**：任务线程保存对话、计划、阻塞、文件与运行历史；原子 checkout 与执行锁防止重复认领；Agent 在分到活、收到追问或定时心跳时唤醒，支持阻塞依赖与项目 / 目标关联（上下文沿目标链路上传）
- **治理与成本**：公司 / Agent / 项目 / 目标级预算，花费追踪、阈值告警与超限自动暂停；审批流与复核阶段、配置变更留痕可回滚、Agent 暂停 / 调岗 / 终止
- **连接与权限**：GitHub、Notion、Railway 等连接器与自有 MCP server，工具网关动作分 Allowed / Ask first / Off；共享连接可按人 / Agent 授权，托管 GitHub 操作可走在职责任人身份
- **更多能力**：多组织隔离（一套部署多公司各自数据）、Routines 定时 / Webhook / API 触发任务、现成团队模板、公司包导出导入（剥离被引用的密钥值）、Artifacts 文档批注、Skill Studio 与技能商店、Agent Chat（实验）、Databases & Records（实验）
- **插件与可观测**：实例级插件系统（进程外 worker、能力门控宿主服务、任务调度与 UI 扩展）；可选 OpenTelemetry 追踪与 Sentry 错误监控

## 怎么部署运行

```bash
# 路线一：本机一键（需 Node.js 24.11+；数据与配置留在本机，内嵌 PostgreSQL 自动创建）
npx paperclipai@latest onboard --yes

# Quickstart 默认 trusted local 回环模式；要开放到局域网 / Tailnet 时显式选认证模式：
npx paperclipai@latest onboard --yes --bind lan
# 或：npx paperclipai@latest onboard --yes --bind tailnet

# 路线二：隔离试用（不装服务、不建首个任务，只读前台运行并初始化 CEO Agent）
ANTHROPIC_API_KEY=... npx paperclipai test-drive
OPENAI_API_KEY=... npx paperclipai test-drive --harness codex

# 路线三：源码运行（需 Node.js 24.11+、pnpm 9.15+；UI 与 API 在 http://localhost:3100）
git clone https://github.com/paperclipai/paperclip.git
cd paperclip
pnpm install
pnpm dev
```

私有 npm registry 导致 `E404` 时，用 `npx --registry https://registry.npmjs.org paperclipai@latest onboard --yes` 强制走公共源。源码开发默认还会构建 Rust 原生 Paperclip Runner（可设 `PAPERCLIP_RUNNER_BINARY` 指向预编译版）；`test-drive` 每次未指定 `--data-dir` 会建独立临时目录并保留，`--no-browser` 可不自动开浏览器。

## 怎么用

- 打开实例（默认 `http://localhost:3100`），按 onboard / Quickstart 引导设定第一个业务目标并雇佣 Agent；每个 Agent 可选自己的模型与 harness
- 已有实例用 `npx paperclipai configure` 改配置；重跑 `onboard` 会保留已有配置；生产部署按[部署模式](https://docs.paperclip.ing/reference/deploy/deployment-modes/)与 Docker 指南接自有 Postgres
- 在项目里建任务并分配给 Agent：Agent 按心跳认领，你在任务线程看计划、阻塞、评论与产物，在审批页处理复核关口与预算告警
- 连接器与 MCP：在 Apps & Connections 把网关动作设为 Allowed / Ask first / Off，按人 / Agent 控制可用范围；Skills 页可装技能、用保存的输入测试并回滚版本
- 自动化：Routines 用 cron / Webhook / API 触发周期性任务；多公司用组织切换与公司边界隔离
- 开发常用命令：`pnpm dev:mobile`（手机预览 :3101）、`pnpm typecheck`、`pnpm test`（Vitest）、`pnpm test:e2e`（Playwright）、`pnpm db:migrate`

## 注意事项

- **许可**：MIT（Paperclip Labs, Inc.）；可商用
- **默认遥测开启**：匿名使用遥测可用 `PAPERCLIP_TELEMETRY_DISABLED=1`、`DO_NOT_TRACK=1`、`CI=true` 或配置 `telemetry.enabled: false` 关闭；OTel 与 Sentry 均为可选开启，Sentry 有默认采集集，启用前读 `doc/observability.md`
- **部署暴露面**：Quickstart 默认本机回环；对局域网 / Tailnet 或公网开放前先选认证模式并配 TLS、SSO / RBAC，不要无认证暴露
- **Agent 会真实操作**：Agent 可执行命令、改代码、调用已连接服务并使用公司密钥；按最小权限配置连接、密钥范围、审批与预算，重要仓库先限定可写范围
- **预算与审批不是实时保险**：硬停基于已记录花费，上报延迟与在途任务可能延后暂停；复核与审批关口需要人工处理
- **导出包要审**：公司导出会省略被引用的密钥值，但普通环境变量明文与本地路径可能残留，分享前检查
- **依赖与平台**：Node.js 24.11+、pnpm 9.15+；本地 Claude / Codex 订阅登录需 Python 3 与对应 CLI（Docker 镜像已含）；源码开发默认构建 Rust 原生 Runner
- **实验与路线图**：Agent Chat、Databases & Records 及聊天 / 邮件连接器为 experimental；云托管与桌面端仍在路线图
- **规模与节奏**：2026-03-02 创建，当前 v2026.1221.0（2026-12-22），仓库约 675 MB，功能迭代快
