---
record_type: entry-record
id: openopc
name_zh: "AutoSwarm 多 Agent 统一协作平台（原 OpenOPC）"
name_en: "AutoSwarm — Unify All Your Agents"
summary_zh: "港大 HKUDS 出品，把碎片化异构 Agent 统一成一支协作团队：按能力挑 Agent、共享上下文与记忆、并行执行、验证并综合结果；可调 Codex / Claude Code / Cursor / Kimi Code 等 13 种引擎，另有 AutoSwarm Desk 桌面端（Windows / macOS）。"
summary_en: "HKU HKUDS project turning fragmented heterogeneous agents into one coordinated team: capability-based selection, shared context, parallel runs, verified synthesis, 13 engines."
category: agent-infra
mode: deploy
tags: [ai-agent, multi-agent, framework, memory, self-hosted, codex, claude-code, digital-employee]
languages: [python, typescript]
doc_languages: [en, zh]
license: MIT
homepage: https://github.com/HKUDS/AutoSwarm
repo: https://github.com/HKUDS/AutoSwarm
tier: standard
metrics:
  stars: 2766
  pushed_at: "2026-12-13T12:56:46Z"
  checked_at: "2026-12-13"
  archived: false
related: [orca, pilotdeck, openbot]
aliases: [AutoSwarm, OpenOPC, opc, AI-Native Company]
risk_notes: "仓库已由 OpenOPC 更名为 AutoSwarm（HKUDS/OpenOPC 会重定向到 HKUDS/AutoSwarm），本条目沿用 openopc 作为稳定 id，检索请按 AutoSwarm。定位已从「个人 AI 原生公司运行时」转为「把多个异构 Agent 统一成协作团队」，旧的组织自建 / 自运行 / 自成长叙事与 Company Mode 描述可能已不适用，以当前 README 与 desktop/README 为准。LLM 与各 Agent 自身的调用费用自担（LiteLLM / OpenRouter 兼容配置）；外部 agent（Codex / Claude Code / Cursor 等）的审批与沙箱设置独立于 AutoSwarm 的权限体系，需在各自 harness 里分别配置；工作区信任绑定配置指纹，改安全相关 YAML 后需重新授权；渠道入站默认拒绝，需显式白名单。桌面端为 Windows / macOS（Apple silicon 与 Intel 分开打包），Linux 走源码。"
added_at: "2026-09-05"
updated_at: "2026-12-13"
---

# AutoSwarm 多 Agent 统一协作平台（原 OpenOPC）

> 你不需要再多一个 Agent，你需要的是让手上所有 Agent 像一支队伍那样干活。上游：[HKUDS/AutoSwarm](https://github.com/HKUDS/AutoSwarm) · 许可证：MIT · 港大数据智能实验室（HKUDS）出品

## 这是什么

AutoSwarm 解决的是一个很具体的摩擦：不同 Agent 各有所长（编码、研究、浏览、办公、写作、Computer Use、社媒），但各自带着自己的上下文、记忆、工具流与数据生态，用户被迫在多个界面之间来回切换、重复喂信息、手工拼结果。

它做的事是**把碎片化的 Agent 统一成一支协作团队**：给一次任务，它按能力挑选合适的 Agent、在 Agent 之间共享上下文与记忆、串起互补的工具与工作流、打通数据与生态、并行执行、协调各方对齐，最后验证并综合成一个完整答案。

- **可调引擎**：Codex、Claude Code、OpenCode、Cursor、GitHub Copilot CLI、Meta Muse Code、CodeBuddy、Hermes、Nanobot、DeepSeek Harness、Grok Build、Kimi Code、WorkSwarm
- **AutoSwarm Desk**：桌面端形态，一个私人工作区里统一协调 Agent、共享上下文、审阅审批、跟踪进度（Windows / macOS，Apple silicon 与 Intel 分别打包）
- **有论文支撑**：仓库挂了 arXiv 论文与中英文 README，可与论文对照实现
- **跨平台**：Windows / macOS / Linux；桌面应用覆盖 Windows 与 macOS，Linux 走源码

> 说明：本条目 id 沿用 `openopc`（仓库原名）以保持既有链接稳定，项目现名 AutoSwarm。

## 怎么部署运行

```bash
# 路线一：桌面端（推荐给个人使用）
#   Windows : https://github.com/HKUDS/AutoSwarm/releases/latest/download/AutoSwarm-Desk-Setup.exe
#   macOS   : AutoSwarm-Desk-mac-arm64.dmg（Apple silicon）/ AutoSwarm-Desk-mac-x64.dmg（Intel）

# 路线二：源码运行（Linux / 自定义环境，Python >= 3.10，推荐 uv）
git clone https://github.com/HKUDS/AutoSwarm.git
cd AutoSwarm
uv venv --python 3.12 && source .venv/bin/activate   # Windows 用 .venv\Scripts\activate
uv pip install -e .

# 可选：浏览器类工具需要 Chromium
uv run python -m playwright install chromium

# 初始化配置 / 记忆 / 技能 / 工作区，然后填入模型 Key
uv run opc init
# 编辑 .opc/config/llm_config.yaml（LiteLLM / OpenRouter 兼容）

# 启动本地界面
uv run opc ui
```

Windows PowerShell 与开发构建细节见上游 README；CLI 前缀与命令在更名后如有调整，以仓库当前文档为准。

## 怎么用

1. **一次性描述任务**，让 AutoSwarm 自己决定挑哪几个 Agent、怎么分工与并行，而不是你手工拆给不同工具。
2. **让上下文流动**：观察它如何把前一个 Agent 的产出与记忆交给下一个，避免重复交代背景。
3. **盯审批与结果**：在桌面端或界面里审阅需要人类确认的步骤，最后接收综合后的答案而不是一堆碎片输出。
4. **接自己的 Agent**：把已登录的 Codex / Claude Code / Cursor / Kimi Code 等纳入可调度清单，按能力标签区分用途。
5. **需要复现研究结论**时对照 arXiv 论文与中英文 README 的机制说明。

## 注意事项

- **已改名转型**：`HKUDS/OpenOPC` → `HKUDS/AutoSwarm`，定位从「个人 AI 原生公司」转为「多 Agent 统一协作」。旧的组织自建 / 自运行 / 自成长叙事、Company Mode 与像素办公室 UI 是否仍保留以当前仓库为准。
- **许可证 MIT**：可自由使用、修改与分发。
- **费用自担**：所有模型调用按 API 计费，多 Agent 并行会显著抬高 token 消耗；各外部 Agent 自身的订阅/额度另算。
- **权限各自为政**：外部 Agent 的审批与沙箱独立于 AutoSwarm 的权限体系，需在各自 harness 里单独收紧。
- **桌面端平台差异**：Windows / macOS 有安装包，Linux 走源码；首次使用需配置模型 Key 与工作区信任。
- **渠道默认拒绝**：接飞书 / Slack / Telegram 等渠道时入站发件人默认全拒，需显式加白名单。
