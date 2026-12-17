---
record_type: entry-record
id: freehand
name_zh: "Freehand 微软极简 Bash 编码 Agent 运行器"
name_en: "Freehand — A Minimal Bash-Only Agent Harness"
summary_zh: "微软研究院把「苦涩的教训」搬进 Agent harness：对前沿模型只给约 200 词运行说明、一个 bash 工具与自管上下文，另有上下文 / 成本 / 耗时仪表；五个基准 × 三个模型家族上得分最高、成本最低，附终端、Web 与桌面端。"
summary_en: "Microsoft Research's minimal agent harness: a ~200-word runtime prompt, one bash tool, model-managed context and a token/cost/timer meter; top score, lowest cost on five benchmarks."
category: agent-infra
mode: deploy
tags: [ai-agent, cli, terminal-agent, agent-harness, prompt-engineering, codex]
languages: [python, typescript]
doc_languages: [en, zh]
license: MIT
homepage: https://microsoft.github.io/FreeHand/
repo: https://github.com/microsoft/FreeHand
tier: standard
metrics:
  stars: 12675
  pushed_at: "2026-12-17T02:05:02Z"
  checked_at: "2026-12-17"
  archived: false
related: [orca, deepseek-ai-deepseek-harness, openbot]
aliases: [Freehand, FreeHand, microsoft-freehand]
added_at: "2026-12-17"
updated_at: "2026-12-17"
risk_notes: "Alpha 阶段：2026-11-17 创建、两周冲到 12.7k star，接口与配置仍在变。安全模型必须先看清——**没有沙箱，也没有逐动作确认**：模型发出的命令以你的用户权限运行，可读写你的文件、网络、环境变量与凭据；上游建议对不信任代码用容器或 VM（docs/container.md）。数据面：无遥测，仅连接你选的模型服务与配置的 MCP（Web / 桌面端回复里公开网页链接会向 Google favicon 服务加载站点图标）；仓库内容视为不可信输入，AGENTS.md 与项目技能只在受信任目录加载。平台：仅 macOS 与 Linux（WSL2 可跑 CLI 与 Web），原生 Windows「coming soon」；桌面端为 beta，macOS / Linux 预览安装包未签名（macOS 需 `xattr -cr` 清隔离属性），Linux 桌面端仅 x64。基准均为上游自测（五基准 × GPT-6-astra / Claude Opus 5.5 / Gemini 4 Carbon 共 11 组配置，称比一线 harness 高 5.1 分、成本低 45%），论文 arXiv:2612.02442 与代码未独立复现；作者明确只对前沿模型有优势——弱模型（GPT-6 Sol、Sonnet 5.5、DeepSeek V4.1 Flash）下 Codex / Claude Code / DeepSeek Harness 反而更高分。模型需自备：ChatGPT Plus/Pro 订阅登录，或 API Key 接 OpenAI / Anthropic / Bedrock / Azure / Vertex / GitHub Copilot（实验）/ 任意 OpenAI 兼容网关，费用自负。自动压缩默认关闭（由模型自管上下文，可选开启），实现改编自 pi；`freehand acp` 经 ACP 暴露给编辑器，另有桌面端与 Web UI。"
---

# Freehand 微软极简 Bash 编码 Agent 运行器

> 给前沿模型一个 shell、自己的记忆和一块仪表，其余全由模型决定。上游：[microsoft/FreeHand](https://github.com/microsoft/FreeHand) · 许可证：MIT · 项目页：[microsoft.github.io/FreeHand](https://microsoft.github.io/FreeHand/)

## 这是什么

Freehand 是微软研究院开源的**编码 Agent 运行器（harness）**，把「苦涩的教训」落到 harness 设计：主流 harness 给模型写长系统提示、预置 20+ 工具和固定超时与自动压缩；Freehand 只保留三样，其余交给模型自己判断。

| 决策 | 典型 harness | Freehand |
|---|---|---|
| 任务策略 | 规则、流程与提醒写进系统提示 | 约 200 词纯描述性运行说明，无规则 |
| 用什么工具 | 数十个预置工具 | 一个 `bash` 工具，其余由模型自己拼 |
| 单条命令跑多久 | 固定超时与轮询间隔 | 模型为每条命令设超时，可后台跑 |
| 上下文留什么 | 固定阈值自动压缩 | 模型运行时自行剪裁历史 |

- **模型前置成本极低**：任务开始前模型只看到约 0.35K token 与一个工具；每轮结束后附带仪表——上下文大小、token（含缓存占比）、成本与已用时间
- **三端共用会话**：终端（默认交互 / `-p` 无头）、浏览器（`freehand web`）与桌面端（beta），会话与设置互通，一边开一边续
- **百搭模型**：`freehand login` 走 ChatGPT Plus/Pro 订阅，或 `freehand login openai | anthropic | bedrock | azure | vertex | copilot`，或任意 OpenAI 兼容网关（OpenAI / Anthropic / Bedrock / Azure OpenAI / Vertex AI / GitHub Copilot / LiteLLM 等）；会话中 `/model` 即切模型与供应商
- **人类侧功能齐全**：流式 Markdown、打断、会话续跑、逐轮撤销（per-turn undo）、HTML 导出；`freehand acp` 通过 ACP v1 暴露给编辑器与本地客户端
- **同系列（AgentOpt）**：SkillLens / SkillOpt / Resource2Skill / EnvOpt / EvalOpt 与 Freehand 一起覆盖技能、环境、评测器与 harness

## 怎么部署运行

支持 macOS 与 Linux（Windows 原生尚未支持；可走 WSL2）。Python 3.10+。

```bash
# 路线一：官方一键脚本（自动装 uv 与独立 Python 3.12；执行前先读脚本）
curl -LsSf https://raw.githubusercontent.com/microsoft/FreeHand/main/install.sh | sh

# 路线二：PyPI
pip install freehand-ai
# 或：uv tool install --python 3.13 freehand-ai
freehand update            # 之后升级

# 路线三：从仓库装成独立工具
git clone https://github.com/microsoft/FreeHand.git && cd FreeHand
uv sync --extra dev
uv run pyflakes src tests && uv run pytest -q
```

桌面端（beta，可选；未签名预览包在 Releases，macOS 需先清隔离属性）：

```bash
xattr -cr /Applications/Freehand.app       # 仅 macOS 未签名 DMG 首次打开前使用
# 或从源码构建（Node 22.12+）
cd FreeHand/desktop && npm install && npm run app
```

## 怎么用

```bash
freehand login                       # 默认：Continue with ChatGPT（Plus/Pro）；或 freehand login openai | anthropic
cd your/project
freehand                             # 在该目录开交互会话
freehand -c                          # 续跑此目录上一次会话
freehand -p "fix the failing test"   # 无头：活动信息写 stderr，最终总结写 stdout
freehand web                         # 同一批会话的浏览器界面
```

- 首次接入 Anthropic / Bedrock / Azure / 顶点 AI 等：按 README「Models and providers」先 `pip install 'freehand-ai[vertex]'` 之类的可选依赖，再 `freehand login <provider>`；连接自建网关的方式是 `freehand --provider openai-chat --api-base <url> --api-key-env <VAR>`
- 想回到固定阈值自动压缩：**Settings → Context** 或在 `config.json` 打开（默认关闭，保留为保底只在上下文超出模型窗口时触发）
- 完整命令、键盘操作与配置见上游 `docs/usage.md`、`docs/config.md`；基准复现见 `docs/benchmarks.md`

## 注意事项

- **没有沙箱，也没有确认弹窗**：命令以你的权限执行，可触达文件、网络与环境变量；不信任的代码请在容器或 VM 中运行（`docs/container.md`）。
- **项目仍属 Alpha**：2026-11-17 创建、两周 12.7k star，v0.x 接口与配置会变。
- **只对前沿模型有优势**：上游实测弱模型下传统 harness 更高分——用 Sonnet 5.5 / GPT-6 Sol / DeepSeek V4.1 Flash 时先对照 Codex / Claude Code。
- **基准是上游自测**：11 组配置、arXiv:2612.02442，未见独立复现；「高 5.1 分、便宜 45%」等数字按论文口径理解。
- **平台与签名**：仅 macOS / Linux（原生 Windows 未出）；桌面端 beta 且安装包未签名（macOS 需 `xattr -cr`）。
- **模型费用自负**：订阅或 API Key 自备；Auto compaction 默认关，需你或模型自己管理上下文。
