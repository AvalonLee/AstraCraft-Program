---
record_type: entry-record
id: anthropics-office-skills
name_zh: "Anthropic 官方 Agent Skills 仓库（文档技能 + 技能规范）"
name_en: "anthropics/skills — Official Agent Skills & Document Skills"
summary_zh: "Anthropic 官方 Agent Skills 仓库，两个消费面合为一条：document-skills 四件套（docx 生成编辑 / pdf 读写合并 / pptx 演示稿 / xlsx 表格）生产级可安装；同仓与规范页定义了 SKILL.md 结构与按需三级加载的开放技能格式。source-available 非开源，仅链接不转载。"
summary_en: "Anthropic's official Agent Skills repo: installable document skills (docx, pdf, pptx, xlsx) plus the SKILL.md structure and on-demand loading defined by the Agent Skills spec."
category: business-office
mode: install
tags: [office, document-generation, docx, pdf, pptx, xlsx, agent-skills, skill-md]
languages: [markdown, python]
doc_languages: [en]
license: LicenseRef-Anthropic-Source-Available
homepage: https://github.com/anthropics/skills
repo: https://github.com/anthropics/skills
tier: watch
metrics:
  stars: 207647
  pushed_at: "2026-12-04T17:29:03Z"
  checked_at: "2026-12-13"
  archived: false
related: [officecli, toolknit-desktop]
aliases: [anthropics-office-skills, office-skills, Agent Skills 规范, agent-skills-spec, Agent Skills Specification, agentskills]
risk_notes: "两个消费面合并为一条（2026-12-13）：原 business-office/anthropics-office-skills 与 meta-skillcraft/agent-skills-spec 指向同一上游仓库，按「重复收录」规范合并，后者内容并入本条目。协议为 source-available（非开源）：README 明示 docx / pdf / pptx / xlsx 四个技能限制再分发，仅可本地克隆自用，不得转载进公开仓库；仓库整体无根 LICENSE 文件（GitHub 识别为 UNKNOWN，2026-12-13 复核），按「协议未声明默认观察」规范归 watch。同仓其他技能（如 skill-creator、algorithmic-art 等）多为 Apache-2.0，许可与原四件套不同，取用前逐个确认。技能规范本身是活的标准，官方页 https://agentskills.io/specification 始终最新，本仓库刻意不冻结副本；规范页与仓库均未标注许可证，引用前自行确认授权。本仓库不包含该项目的任何源码，仅提供导航与安装指引。"
added_at: "2026-08-10"
updated_at: "2026-12-13"
---

# Anthropic 官方 Agent Skills 仓库（文档技能 + 技能规范）

> 一个仓库、两个消费面：可直接装的**文档技能四件套**，和写技能时对照的**开放格式规范**。
> 上游：[anthropics/skills](https://github.com/anthropics/skills) · 规范：[agentskills.io/specification](https://agentskills.io/specification) · 许可证：source-available（非开源）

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

文档技能为 **source-available（非开源）**，禁止再分发——只在**本地自用**时获取：

```bash
# 稀疏检出文档技能子目录（体积小）
git clone --depth 1 --filter=blob:none --sparse https://github.com/anthropics/skills /tmp/office-skills
cd /tmp/office-skills
git sparse-checkout set skills/document-skills

# 复制到你的 agent 技能目录（仅本地使用，勿再分发）
cp -r skills/document-skills/* ~/.claude/skills/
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

- **许可限制再分发**：可本地克隆、阅读并按其条款自用；**不可**把源码提交进公开仓库或未经许可转载，边界以上游 LICENSE 全文为准。
- **协议不可机读**：仓库无根 LICENSE，GitHub 报 UNKNOWN，故整条按观察档收录；同仓不同技能的许可还各不相同。
- **规范是活标准**：本库不冻结副本，始终指向官方最新版；规范页与仓库均未标注许可证，引用前自行确认授权。
- **合并说明**：本条目由 `business-office/anthropics-office-skills` 与 `meta-skillcraft/agent-skills-spec` 合并而成（原两条同指一个上游），旧 id 已收进别名，若你此前引用过 `agent-skills-spec` 链接，请改用本条目。
- 本仓库不包含该项目的任何源码，仅提供导航与安装指引。
