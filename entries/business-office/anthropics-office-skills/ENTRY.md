---
record_type: entry-record
id: anthropics-office-skills
name_zh: "Anthropic 官方 Agent Skills 仓库（文档技能 + 技能规范）"
name_en: "anthropics/skills — Official Agent Skills & Document Skills"
summary_zh: "Anthropic 官方 Agent Skills 仓库，两个消费面合为一条：document-skills 四件套（docx 生成编辑 / pdf 读写合并 / pptx 演示稿 / xlsx 表格，现已开源为 Apache-2.0）生产级可安装；同仓与规范页定义了 SKILL.md 结构与按需三级加载的开放技能格式。"
summary_en: "Anthropic's official Agent Skills repo: installable document skills (docx, pdf, pptx, xlsx) plus the SKILL.md structure and on-demand loading defined by the Agent Skills spec."
category: business-office
mode: install
tags: [office, document-generation, docx, pdf, pptx, xlsx, agent-skills, skill-md]
languages: [markdown, python]
doc_languages: [en]
license: Apache-2.0
homepage: https://github.com/anthropics/skills
repo: https://github.com/anthropics/skills
tier: standard
metrics:
  stars: 213962
  pushed_at: "2026-12-22T19:50:01Z"
  checked_at: "2026-12-31"
  archived: false
related: [officecli, toolknit-desktop]
aliases: [anthropics-office-skills, office-skills, Agent Skills 规范, agent-skills-spec, Agent Skills Specification, agentskills]
risk_notes: "许可重大更新（2026-12-31 核实）：上游 README 明示四个文档技能已改为 Apache-2.0 开源，skills/docx、pdf、pptx、xlsx 四个 LICENSE.txt 均为同一 Apache-2.0 文件（条目原 source-available 与 watch 已更正为 Apache-2.0 / standard）。仓库根目录仍无统一 LICENSE（GitHub API 报 UNKNOWN，已登记人工复核证据 skills/docx/LICENSE.txt），取用其他技能时逐个看子目录协议。技能规范页 https://agentskills.io/specification 为持续更新的活标准，本库不冻结副本。上游官方声明这些技能用于演示与教育目的，关键业务场景使用前请在自有环境充分测试。"
added_at: "2026-08-10"
updated_at: "2026-12-31"
---

# Anthropic 官方 Agent Skills 仓库（文档技能 + 技能规范）

> 一个仓库、两个消费面：可直接装的**文档技能四件套**，和写技能时对照的**开放格式规范**。
> 上游：[anthropics/skills](https://github.com/anthropics/skills) · 规范：[agentskills.io/specification](https://agentskills.io/specification) · 许可证：Apache-2.0（文档四件套）

## 这是什么

`anthropics/skills` 是 Anthropic 官方维护的 Agent Skills 仓库，对本库读者有两条价值路径：

**一、可直接安装的文档技能（`document-skills/`）**——生产级实现，Claude.ai / Claude Code 等官方场景常用：

- **docx**：Word 文档生成与编辑
- **pdf**：PDF 阅读、合并、拆分
- **pptx**：PowerPoint 演示稿生成
- **xlsx**：Excel 表格处理

**二、技能格式规范**——由 Anthropic 发起、社区共建的开放技能格式标准：一个文件夹放一份 `SKILL.md`（name / description 等 frontmatter + 指令正文，配 scripts / references / assets 目录），智能体运行时按需加载获得某项专门能力。它回答的是「怎么把给智能体的专业知识与工作流打包成可版本化、可跨产品复用的资产」。

> 同一仓库里的其他技能（如 `skill-creator`、`algorithmic-art` 等）多为 Apache-2.0，与四个文档技能的 source-available 条款不同，取用前逐个看 LICENSE。

## 怎么安装

文档四件套现为 **Apache-2.0 开源**，目录已平铺为 `skills/{docx,pdf,pptx,xlsx}`（原 `skills/document-skills` 路径已不存在）：

```bash
# 稀疏检出四个文档技能目录
git clone --depth 1 --filter=blob:none --sparse https://github.com/anthropics/skills.git /tmp/office-skills
cd /tmp/office-skills
git sparse-checkout set skills/docx skills/pdf skills/pptx skills/xlsx

# 按需复制到技能目录（例如 Claude Code / WorkBuddy）
mkdir -p ~/.claude/skills
cp -r skills/docx skills/pdf skills/pptx skills/xlsx ~/.claude/skills/
```

在 Claude Code 中也可走官方插件市场安装：

```text
/plugin marketplace add anthropics/skills
/plugin install document-skills@anthropic-agent-skills
```

规范不需要安装，直接读权威最新版：

```bash
# 在线阅读（推荐，始终最新）
#   https://agentskills.io/specification

# 需要本地离线快照时（个人阅读用，勿回传本仓库）
git clone --depth 1 --filter=blob:none --sparse https://github.com/anthropics/skills /tmp/agent-skills-spec
cd /tmp/agent-skills-spec && git sparse-checkout set spec
```

## 怎么用

- **用文档技能**：在对话里直接派活，例如「用 docx 技能把这份大纲生成 Word 文档」「用 xlsx 技能把这份 CSV 整理成表格」。
- **写自己的 skill**：按规范的 `SKILL.md` frontmatter 字段与目录结构组织技能包；本仓库 `docs/skill-spec-cheatsheet.md` 提供字段速查与常见偏差对照。
- **自查**：`description` 必须同时写清「做什么」与「何时用」，否则 Agent 判断不出加载时机。

## 注意事项

- **许可证 Apache-2.0**：docx / pdf / pptx / xlsx 四个文档技能已开源为 Apache-2.0（2026-12-31 核对四个 LICENSE.txt 均为同一 Apache-2.0 文件），可商用与再分发；仓库无根 LICENSE，其他子目录技能逐个核对其自带协议。
- **目录路径更新**：原 `skills/document-skills` 已拆分为 `skills/docx`、`skills/pdf`、`skills/pptx`、`skills/xlsx`，旧教程中的 sparse-checkout 路径需同步更新。
- **规范是活标准**：本库不冻结副本，始终指向官方最新版；规范页与仓库均未标注许可证，引用前自行确认授权。
- **合并说明**：本条目由 `business-office/anthropics-office-skills` 与 `meta-skillcraft/agent-skills-spec` 合并而成（原两条同指一个上游），旧 id 已收进别名，若你此前引用过 `agent-skills-spec` 链接，请改用本条目。
- 本仓库不包含该项目的任何源码，仅提供导航与安装指引。
