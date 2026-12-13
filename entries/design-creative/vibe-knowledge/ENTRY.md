---
record_type: entry-record
id: vibe-knowledge
name_zh: "Vibe 知识大赏知识短片管线（44 套风格）"
name_en: "vibe-knowledge — Knowledge Short-Film Pipeline"
summary_zh: "把「一个知识点」做成有旁白、每句有出处的精品知识短片的 Claude Code 技能：选题 → 查证 facts.md → 写旁白 → 配音 → three.js 逐帧成片 → 1080p60 质检 → 发布包，内置 44 套风格、6 种母版与基础 / 增强两档制作。"
summary_en: "A Claude Code skill turning one knowledge point into a source-cited narrated short film: fact sheet, script, voice-over, three.js render, 1080p60 QC and publish pack, 44 styles."
category: design-creative
mode: install
tags: [short-video, explainer, tts, agent-skills, storyboard]
languages: [javascript, python]
doc_languages: [zh, en]
license: MIT
homepage: https://github.com/andyhuo520/vibe-knowledge
repo: https://github.com/andyhuo520/vibe-knowledge
tier: watch
metrics:
  stars: 1170
  pushed_at: "2026-10-28T15:30:54Z"
  checked_at: "2026-12-13"
  archived: false
related: [vibe-knowledge-film, huashu-art-motion]
aliases: [vibe-knowledge, Vibe 知识大赏, 知识大赏]
added_at: "2026-12-13"
updated_at: "2026-12-13"
risk_notes: "MIT。必须同时装两个技能目录（vibe-knowledge 本体 + ai-teardown 渲染引擎），只装一个跑不起来。渲染环境需自建 venv（numpy / scipy / pillow / playwright 与 chromium-headless-shell）并设 CINE_PY 指向它，另需 ffmpeg；OCR 质检走 macOS 自带 Vision、依赖 swiftc，跨平台能力上游未声明，Windows / Linux 需自行评估。配音用小米 MiMo，密钥只放 MIMO_API_KEY 环境变量或 ~/.config/ai-teardown/mimo.env，不要写进项目文件；默认音色是仓库自带的 AI 合成声（非真人），克隆音色仅限本人或已获授权的声音。增强档依赖第三方 Renoise MCP（约 8 积分 / 段，付费服务），基础档为 0 积分代码生成。内置 BGM 是强制项：混音时会按片长自动裁剪补齐，别的整段配乐会被停用。2026-10-28 创建后同日最后推送，此后无更新，维护状态待观察。"
---

# Vibe 知识大赏知识短片管线（44 套风格）

> 一个知识点 → 一条有旁白、每句有出处的精品知识短片。上游：[andyhuo520/vibe-knowledge](https://github.com/andyhuo520/vibe-knowledge) · 许可证：MIT

## 这是什么

一套**端到端的知识短片生产管线**，以 Claude Code 技能形式分发：不是「给模型一句提示词等出片」，而是把选题、查证、写稿、配音、逐帧渲染、质检、发布包串成有确认关口的流程。

- **三段确认**：① 选题 + 母版 + 时长 + 风格 + 档位；② 旁白稿与分镜（增强档附镜头清单和报价）；③ 成片与发布包
- **每句有出处**：中间产物 `facts.md` 要求所有数字、人名、年份、引文都有来源，说法有分歧时并列两说
- **44 套风格 / 8 个家族**：东方、暗场概念、游戏、剪辑与纪实、明亮流行、图解与设计、印刷与纸、电影感；`recommend.py` 会按选题推荐 3 套
- **6 种母版**：猜谜概念片、两难选择片、痛点原理片、一条主线片、闯关片、六面轮转片
- **两档制作**：基础档 0 积分（由模型手写 SVG 分层插画、粒子、数据组件）；增强档只把代码做不好的镜头交给 Renoise 生图，同一份 `film.js` 两档通用
- **渲染与质检**：three.js 逐帧录制到 1080p60，接触表 + OCR 回读对照 facts.md + 响度 + 冻结检测 + BGM 检测

## 怎么安装

```bash
git clone https://github.com/andyhuo520/vibe-knowledge.git
cp -R vibe-knowledge/skills/vibe-knowledge vibe-knowledge/skills/ai-teardown ~/.claude/skills/

# 渲染用 Python 环境（ai-teardown 的 cine 引擎）
python3 -m venv ~/.venvs/cine && ~/.venvs/cine/bin/pip install numpy scipy pillow playwright
~/.venvs/cine/bin/python -m playwright install chromium-headless-shell
export CINE_PY=~/.venvs/cine/bin/python

# 另需 ffmpeg；配音密钥
export MIMO_API_KEY=<你的小米 MiMo Key>
```

两个技能目录都要装：`vibe-knowledge` 是本体，`ai-teardown` 提供 cine 渲染引擎、建工作区与配音脚本。

## 怎么用

1. 在 Claude Code 里直接下需求，例如「做一期知识大赏：为什么假账总被数字 1 出卖？」。
2. 第一次使用会打开本地「风格图鉴」，介绍母版、风格与档位；按提示确认时长（速览 / 精讲 / 标准 / 深挖）与档位。
3. 过第一道确认（选题与风格）→ 看 `facts.md` 查证结果 → 过第二道确认（旁白稿与分镜）才允许生成。
4. 配音默认用仓库自带 AI 音色；要换自己的声音用 `new_film.py --voice-ref 你的录音.wav`（仅限本人或已授权声音）。
5. 成片后看第三道确认：接触表与 OCR 回读是否与 facts.md 一致，再取发布包（标题、话题、简介、封面）。
6. 想要更「好看」的镜头再开增强档，接 Renoise MCP，先报价后生成。

## 注意事项

- **两个技能目录缺一不可**，只装 `vibe-knowledge` 会缺渲染引擎。
- **环境偏重且偏 macOS**：venv + playwright + ffmpeg 必备；OCR 质检依赖 macOS Vision 与 `swiftc`，其他平台需自行解决。
- **密钥管理**：MiMo Key 只走环境变量或 `~/.config/ai-teardown/mimo.env`，不要写进项目文件。
- **音色合规**：默认音色是 AI 合成非真人；克隆功能仅限本人或已获授权声音。
- **增强档是付费第三方**：Renoise 约 8 积分 / 段，基础档 0 积分纯代码。
- **BGM 强制**：缺 BGM 会被自动裁剪补齐，自定义整段配乐会被停用。
- **维护状态**：2026-10-28 创建后同日最后一次推送，之后无更新，故按观察档收录。
