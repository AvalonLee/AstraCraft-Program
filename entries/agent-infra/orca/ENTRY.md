---
record_type: entry-record
id: orca
name_zh: "Orca 多 Bot Agent 编排 IDE"
name_en: "Orca — Bots inside your agent IDE"
summary_zh: "在自己订阅上跑一队 Bot 的 Agent IDE：Claude Code、Codex、Grok 等任意 CLI Agent 可接入，worktree 并行、协调 Agent 拆任务给 worker，Bots 可在 Slack / Linear / GitHub 领活并交付 PR；桌面 / iOS / Android，支持 SSH、自建 Remote Server 与云 VM。"
summary_en: "Agent IDE for bot fleets on your own subscriptions: any CLI agent, parallel worktrees, coordinator/worker orchestration, Slack/Linear/GitHub bots shipping PRs, mobile apps, SSH, self-hosted runtime."
category: agent-infra
mode: deploy
tags: [ai-agent, multi-agent, codex, claude-code, git-worktree, cli]
languages: [typescript, swift]
doc_languages: [en, zh]
license: MIT
homepage: https://orca.dev
repo: https://github.com/stablyai/orca
tier: core
metrics:
  stars: 178967
  pushed_at: "2026-12-13T14:18:12Z"
  checked_at: "2026-12-13"
  archived: false
related: [openbot, pilotdeck, openmausbot]
aliases: [Orca, stably-orca, orca-ide]
added_at: "2026-12-03"
updated_at: "2026-12-14"
risk_notes: "评级 core（2026-12-14 维护者裁定）：上游核验 verified、max_tier core、health 100，MIT 协议清晰可商用，且为跨场景通用的多 Bot 编排 IDE，满足主推四条标准。MIT 许可，本体免费开源。不自带模型额度：Bot 与 Agent 消耗你自己的 Claude Code、Codex、Grok 等订阅或 API 额度，费用与条款按各供应商计。Orca Bots 可接入 Slack / Linear / GitHub 并自动改代码、提 PR——按最小权限授权仓库与频道，先读 Bot security 文档。远程模式（SSH、Remote Orca Server、按 workspace 的云 VM）都跑在你自己的机器或云账号上，官方不卖托管 VPS，云资源按你的供应商计费。桌面与移动端默认收集匿名使用数据，可退出（见 Privacy & Telemetry 文档）。2026-03 创建、每日发版（v1.4.287），支持列表与界面变化快；Windows 构建由 SignPath 赞助签名。"
---

# Orca 多 Bot Agent 编排 IDE

> 把自己的订阅变成一队 Bot：桌面、手机与远端运行时统一编排。上游：[stablyai/orca](https://github.com/stablyai/orca) · 许可证：MIT · 官网：[orca.dev](https://orca.dev)

## 这是什么

Orca 是 stablyai 开源的「Agent IDE」：在桌面端跑你自己的 Claude Code、Codex、Grok、Cursor、GitHub Copilot、OpenCode、Kimi 等任意 CLI Agent（凡是能在终端里跑的都能接，官方列出 30+ 种），围绕「一队 Bot」提供工作区、编排与交付能力。

- **并行 worktree**：每个任务一个隔离 worktree 与 Agent，多个 Agent 互不干扰地并排工作
- **编排**：把大任务交给协调 Agent，它自动拆分、在各自工作区启动 worker Agent，并把结果汇总回来
- **Bots**：在 Slack / Linear / GitHub 里 @ 它修 bug、处理 issue，回来收一个已测试的 PR；支持计划任务与触发器（PR 打开、检查失败、webhook），Bot 的人格与记忆是可直接编辑的 `SOUL.md` / `MEMORY.md`
- **评审闭环**：Diff 逐行批注并回传 Agent；从 diff 起草提交信息与 PR；失败的 CI / 评审意见也能发回 Agent 修复
- **随处运行**：本地桌面、SSH 主机、自建 Remote Orca Server 或按 workspace 起的云 VM；手机端（iOS / Android）接收「需要你」的通知并直接回复
- **Orca CLI 与插件**：CLI 随桌面端安装，worktree、worker、浏览器自动化、定时任务都能脚本化（Agent 可用官方 `orca-cli` 技能）；另有插件市场（主题 / 编辑器 / 面板）

项目 2026-03 创建，每日发版，当前 v1.4.287（2026-12-02）。

## 怎么部署运行

```bash
# 桌面端（macOS / Windows / Linux）：官网下载
#   https://orca.dev/download

# Homebrew（macOS；必须用全名，裸 `orca` 是无关的 Plotly cask）
brew install --cask stablyai/orca/orca

# Arch Linux（AUR）
yay -S stably-orca-bin

# 手机端：App Store / Google Play 安装 Orca，与桌面端配对

# 桌面端装好后：Settings → General → Orca CLI 注册 CLI；
# Agent 侧可安装官方技能：
npx skills add https://github.com/stablyai/orca --skill orca-cli

# 远端常驻：在自有机器上运行 orca serve（Remote Orca Server）
```

首次打开选择项目目录，按「本地 / SSH / Remote Server / 云 VM」选运行位置，再为 worktree 选择 Agent（Claude Code / Codex 等）开始会话。

## 怎么用

1. 新建 worktree + Agent，选 CLI 与模型；Usage 面板看各账号限额与重置时间，支持多账号切换。
2. 并行派活：多个 worktree 各跑一个 Agent；或交给协调 Agent 拆分任务、启动 worker 并汇总。
3. 收尾评审：在 Diff 里逐行批注发回 Agent，起草提交与 PR；把失败的 checks / 评审意见回传给 Agent 修复。
4. 接 Slack / Linear / GitHub 建 Bot，配计划与触发器，让它在你离开时持续处理任务。
5. 离开电脑时配对手机端盯进度、回复提问；跨机器把工作区切到 SSH / Remote Server / 云 VM。
6. 脚本与 Agent 自动化：用 `orca` CLI 创建 worktree、启动 worker、驱动浏览器与定时任务（详见 orca.dev/docs/cli）。

## 注意事项

- **自带订阅**：Orca 不含模型额度，Bot / Agent 花的是你的 Claude Code、Codex、Grok 等订阅或 API Key。
- **Bot 权限**：接入 Slack / Linear / GitHub 的 Bot 会自动改代码、提 PR——按最小权限授权，先读 Bot security 文档。
- **云资源自担**：SSH、Remote Orca Server、云 VM 都跑在你自己的机器 / 云账号上，官方不卖托管 VPS；资源费按你的供应商计。
- **遥测**：桌面与移动端默认收集匿名使用数据，可在设置中退出（见 Privacy & Telemetry）。
- **迭代节奏**：2026-03 创建、每日发版（v1.4.287，2026-12-02），支持列表与界面变化快；Windows 构建由 SignPath 赞助签名。
