---
record_type: entry-record
id: hypit
name_zh: "Hypit 病毒视频克隆引擎"
name_en: "Hypit — Clone Any Viral Video with AI Agents"
summary_zh: "给 AI Agent 一套做视频的语言与系统：丢进一条爆款视频，Agent 把画面、字幕、B-roll 与特效整体复刻成可复用工作流（以词为锚而非时间码），一条命令产出上百变体；不接生成模型也能用代码渲字幕、动效与画面。"
summary_en: "A video language and system for AI agents: drop in a viral video, the agent clones the whole workflow word-anchored instead of timecoded, shipping 100 variants in one command."
category: design-creative
mode: install
tags: [video-production, short-video, agent-skills, cli, motion-design]
languages: [typescript]
doc_languages: [en, zh]
license: LicenseRef-Hypit-Modified-Apache-2.0
homepage: https://hypit.ai
repo: https://github.com/hypit-ai/hypit
tier: standard
metrics:
  stars: 33195
  pushed_at: "2026-12-13T03:19:37Z"
  checked_at: "2026-12-13"
  archived: false
related: [vibe-knowledge-film, pixelle-video]
aliases: [hypit, Hypit, SVML]
added_at: "2026-12-13"
updated_at: "2026-12-13"
risk_notes: "协议为「Apache-2.0 + 附加条件」的自定义许可（GitHub 识别为 NOASSERTION）：自有组织内部使用（含为你的客户做商业项目）与单租户自托管部署均免费，但①把功能以多租户 SaaS / 托管服务形式提供给第三方、②带商业收益地再分发（无论独立还是嵌入产品打包），都须获 Hypit.AI 书面授权；分叉修改后发布须沿用同一许可且不得用于商业收益。不得移除 CLI、运行报告与产物清单里的名称 / LOGO / 版权信息（不向终端用户暴露这些界面的用法不受限）。用 Hypit 产出的视频、音频、图像与清单归使用者所有，许可不对其附加条件；但经第三方模型生成的素材另受该服务商条款约束。需 Node 22.15+ 与 pnpm 10.33；CLI 未发布到 npm registry，仅 GitHub Release 提供 hypit-hypit-*.tgz，首次使用由 Agent 检查并准备可执行文件。生成模型是可选项：纯代码渲字幕与动效可零生成费用；一旦接 Seedance / GPT Image 等服务即按各自计费（官方示例片总成本约 1.15 美元）。2026-07-29 创建、2026-12-13 仍在推送，当前 v0.3.8、pre-1.0，语言与接口会变。"
---

# Hypit 病毒视频克隆引擎

> 一条命令，上百变体：把爆款视频克隆成可复用的工作流。上游：[hypit-ai/hypit](https://github.com/hypit-ai/hypit) · 许可证：Apache-2.0 + 附加条件 · 官网：[hypit.ai](https://hypit.ai)

## 这是什么

Hypit 给编码 Agent（Claude Code、Codex 等）一套**做视频的语言与系统**，核心动作是「克隆」：把一条已有视频丢进去，Agent 把它的素材、字幕、B-roll 与特效整体复刻成可反复运行的工作流，再一条命令派生上百个变体。

- **以词为锚，不以时间码为锚**：编辑点在文字上而不是秒数上，换文案、换语言、换人物时不用重排时间轴
- **自带语言与编译器**：SVML（标记语言）+ DSL + 编译到 FFmpeg 的链路，仓库同时带插件系统与 monorepo
- **克隆只是入口**：也可以从模板起步，或直接描述想要的视频让 Agent 从零写工作流
- **生成模型可选**：字幕、动效与代码渲染画面可以完全不用生成模型就出片；要更强的画面再接 Seedance / GPT Image 等服务
- **并行渲染**：官方示例用 64 个无头 Chromium 进程并发渲一条 20 秒片
- **示例覆盖 UGC 与播客**：`examples/ranking-football`、`examples/podcast` 均附生成源文件（`reference.svml`）与运行说明

## 怎么安装

```bash
# 装技能（推荐，全局）
npx skills add hypit-ai/hypit -g

# 首次使用时 Agent 会检查 Hypit 可执行文件并协助准备；
# 如需手动获取，从 GitHub Release 取 tgz（未发布到 npm registry）：
#   https://github.com/hypit-ai/hypit/releases

# 源码构建（可选）：Node 22.15+ / pnpm 10.33
git clone https://github.com/hypit-ai/hypit.git
cd hypit && pnpm install
```

视频工程可以放在任意目录，不要求与技能目录同级。

## 怎么用

1. 装好技能后，把参考视频或「想要的视频」直接描述给 Agent，让它产出 `reference.svml` 工作流。
2. 先跑一条看效果，再改变量：换旁白、换榜单、换出镜人物，一次生成上百个变体。
3. 需要更强画面时再接生成服务（Seedance / GPT Image 等），并在提示里说明服务名与 API 文档，让 Agent 配置通道。
4. 想零生成费用时，只让工作流编译字幕、动效与代码渲染画面。
5. 参考官方 Quickstart 与 develop 指南，以及 `examples/` 下的完整案例。

## 注意事项

- **协议不是纯 Apache-2.0**：附加条件限制「多租户 SaaS 化」与「带商业收益的再分发」，两种情况都需书面授权；改名、去 LOGO 也被禁止。商用前务必读全文。
- **产出物归你**：视频、音频、图像与清单版权归使用者，许可不附加条件；但第三方模型生成的素材另受其条款约束。
- **Node 门槛偏高**：Node 22.15+、pnpm 10.33。
- **不在 npm**：CLI 只从 GitHub Release 的 tgz 获取，别按 `npm i hypit` 找。
- **成本可为零也可不低**：不接生成模型零生成费用；接了按服务商计费，官方示例片约 1.15 美元。
- **早期阶段**：2026-07-29 创建、v0.3.8、pre-1.0，语言与接口会变，锁定版本使用。
