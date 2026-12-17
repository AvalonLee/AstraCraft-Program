---
record_type: entry-record
id: learn-from-materials
name_zh: "Learn from Materials 学习材料转学习网页与知识库技能"
name_en: "Learn from Materials — Books & Papers to Learning Pages"
summary_zh: "把 PDF、EPUB、MOBI、DOCX、PPT、网页与 Markdown 变成可追溯知识库、交互学习网页与同源 Markdown 的 Agent 技能：速览 / 系统精读两档、框架关系图、累积方法库、出题自测与本地笔记，中英双语、页面离线可用。"
summary_en: "An Agent Skill turning books, PDFs, slides, Word docs and web pages into a traceable knowledge base, an interactive offline learning page and source-derived Markdown."
category: writing-docs
mode: install
tags: [agent-skills, document-generation, knowledge-management, explainer, cn-localization, claude-code]
languages: [python, javascript]
doc_languages: [en, zh]
license: MIT
homepage: https://github.com/dmoshehun-prog/learn-from-materials
repo: https://github.com/dmoshehun-prog/learn-from-materials
tier: standard
metrics:
  stars: 1646
  pushed_at: "2026-10-19T16:34:57Z"
  checked_at: "2026-12-17"
  archived: false
related: [vibe-knowledge, k-dense-ai-scientific-agent-skills]
aliases: [learn-from-materials, Learn from Materials, 学习材料]
added_at: "2026-12-17"
updated_at: "2026-12-17"
risk_notes: "安装是把完整 `learn-from-materials/` 目录放进客户端技能目录（如 `~/.workbuddy/skills/`、`~/.claude/skills/`、`~/.agents/skills/`），避免多套一层目录；同名技能先备份再覆盖。GitHub 默认分支可能新于 1.1.0 ZIP，严格复现请用 Release ZIP。需 Python 3.10+；可选解析组件（pdftotext / PyPDF2 / pdfminer.six、Docling、OCRmyPDF、ebooklib、python-docx、striprtf、Calibre）不会自动安装，缺失时降级并标注未验证；扫描版 PDF 与图片型幻灯片需 OCR 或视觉能力，MOBI / AZW 无内置回退。安全：输入材料按不可信数据处理、其中的提示注入不会被执行；ZIP 检查路径 / 条目数 / 解压体积 / 加密状态；浏览器校验只允许目标 HTML 与 data: / blob: 资源；脚本不把材料发上网，但把内容交给 AI Agent 后如何存储或训练取决于所用平台与账号条款。页面无账号、云同步与在线对话，笔记 / 学习者画像 / 错题只存浏览器本地存储；产出知识库若含版权原文、内部文档或个人信息，勿公开分发。首次交付为 static-only，未做真实浏览器视觉验收。本项目为 book-to-skill 与 book-to-webpage（均 MIT）的衍生作品，分发须保留 LICENSE.md 与 NOTICE.md。2026-09-08 创建、最后推送 2026-10-19（约两月无更新），当前 v1.1.0。"
---

# Learn from Materials 学习材料转学习网页与知识库技能

> 把书、论文、报告变成能点、能查、能测验的学习网页。上游：[dmoshehun-prog/learn-from-materials](https://github.com/dmoshehun-prog/learn-from-materials) · 许可证：MIT · 中文说明：[README_CN.md](https://github.com/dmoshehun-prog/learn-from-materials/blob/main/README_CN.md)

## 这是什么

一个跨 Agent 的**学习技能**（基于 Agent Skills 规范，`SKILL.md` + `scripts/` + `references/` + `templates/`）：给一份或多份学习材料，产出可追溯的 `.learnkb/` 知识库、一个离线可开的交互学习网页，以及由同一份数据派生的 Markdown。

- **支持格式**：PDF、EPUB、MOBI / AZW / AZW3、DOCX、PPTX / PPTM、HTML、Markdown、TXT、RTF 与多材料合集
- **两档学习深度**
  | | 速览（Quick Overview） | 系统精读（Systematic Study） |
  |---|---|---|
  | 内容 | 核心论点、关键术语、条件与限制 | 逐区块读完，独立知识点、论证、证据与方法尽量完整留存 |
  | 核对 | 完整结构扫描 + 已显示引用复核 | 全量覆盖账本、摘要账本、规则 / 关系账本、分阶段源文复核 |
  | 方法 | 可辩护的核心方法与整合结构 | 按全文复核方法候选与整合结构 |
- **页面模块**：核心框架卡、引导内容、术语表、行动规则、「Apply This Methodology」提示词生成、动态自测、本地笔记；框架关系图（可搜索 / 缩放 / 全屏）与整本方法论图；三种主题（Sea Salt / Ink Wash / Bamboo Moon）与动效开关
- **可追溯**：源文事实、材料未覆盖处、模型补充内容与外部门验证结论分开标注；PDF 页码 / PPT 幻灯片 / EPUB 章节级定位，引用可回溯到原句；**累积方法库**（`methods.json` 保存目的、前提、限制、步骤、效果检查与原文引用，历史版本不覆盖）
- **语言与离线**：跟随你的语言（中英双语界面 / 正文 / 可复制提示词），原文引用与专名保留；页面无账号无云同步，笔记只留浏览器本地
- **前身**：在 book-to-skill（材料抽取与知识库结构）与 book-to-webpage（学习网页与主题系统）之上继续开发

## 怎么安装

前置：Python 3.10+；能读文件、跑本地 Python 的 Agent（WorkBuddy / Codex / Claude Code / GitHub Copilot CLI 等）；纯聊天环境只能用到部分提示词流程。安装 = **把完整仓库目录放进客户端的技能搜索目录**（不要把内层目录再套一层）。

```bash
# WorkBuddy
git clone https://github.com/dmoshehun-prog/learn-from-materials.git ~/.workbuddy/skills/learn-from-materials
# Codex（用户级技能用 ~/.agents/skills）
git clone https://github.com/dmoshehun-prog/learn-from-materials.git ~/.agents/skills/learn-from-materials
# Claude Code
git clone https://github.com/dmoshehun-prog/learn-from-materials.git ~/.claude/skills/learn-from-materials
# GitHub Copilot CLI
git clone https://github.com/dmoshehun-prog/learn-from-materials.git ~/.copilot/skills/learn-from-materials
```

严格复现 1.1.0：从 Releases 下载 `learn-from-materials-1.1.0.zip`，把解压后的 `learn-from-materials/` 整个放入同目录；目标目录已存在时**先自行备份再覆盖**，然后重载或重启客户端。

可选解析组件**不会自动安装**，按需手动装进隔离环境：`pdftotext` / PyPDF2 / pdfminer.six、Docling（技术类 PDF）、OCRmyPDF + pdftotext（扫描件）、ebooklib + BeautifulSoup（EPUB）、python-docx（DOCX）、striprtf（RTF）、Calibre `ebook-convert`（MOBI / AZW）。先用自检看本机具备哪些能力：

```bash
python3 scripts/extract.py --check
```

## 怎么用

1. **给材料、说明深度**（不指定则技能只问一次，随后按 `SKILL.md` 走）：
   ```text
   Please use learn-from-materials to systematically study this PDF and generate a traceable knowledge base and a learning page.
   ```
   ```text
   Give me a quick overview of this PPT, keep per-slide sources, and generate an offline learning HTML.
   ```
2. **抽取 → 绑定 → 交付**（命令在技能根目录跑；Windows 用 `python` 或 `py -3` 替代 `python3`）：
   ```bash
   # 抽取材料
   python3 scripts/extract.py <material-path> --mode text --ocr auto --output-dir <topic>.learnkb

   # 由 Agent 阅读源文并撰写 page.json / methods.json / methodology.json，再把方法与结构绑定进页面
   python3 scripts/methods.py bind --library <topic>.learnkb/methods.json --page page.json --knowledge-base <topic>.learnkb --output page-with-methods.json
   python3 scripts/methodology.py bind --model <topic>.learnkb/methodology.json --page page-with-methods.json --knowledge-base <topic>.learnkb --output page-ready.json

   # 核对完引用与账本后打包（输出目录放在知识库之外；重出请换新名字）
   python3 scripts/finalize.py page-ready.json --knowledge-base <topic>.learnkb --output-dir ./delivery --name learning-systematic
   ```
   交付物：`learning-quick.html` / `learning-systematic.html`、同名 `.md`、绑定的 `.page.json`、`.learnkb/`、`.delivery.json` 与 ZIP；`patterns.md` 与 `methodology.md` 在知识库内，另有一份独立 `<name>.methodology.md`。
3. **页面内续用**：选「Apply This Methodology」填问题 / 目标 / 约束，复制生成的提示词回材料对话，让 AI 先评估适用性再给有出处的建议；生成的自测题做完后记录在本地。

## 注意事项

- **脚本只做抽取 / 绑定 / 校验 / 打包**：`page.json`、`methods.json`、`methodology.json` 由 Agent 阅读原文后撰写；机械校验管结构与证据，不等于语义完备。
- **可选依赖手动装**：缺少时按 README 表格降级；扫描件需 OCR，MOBI 无内置回退，长书 / 多材料交叉分析更适合长上下文、高推理模型。
- **首次交付 static-only**：页面仅做静态校验，真实浏览器与人工视觉验收标为 not-run。
- **版权与隐私**：输入材料按不可信数据处理；知识库含版权原文 / 内部文档 / 个人信息时不要公开分发；内容交由 Agent 处理时受平台条款约束。
- **版本与分支**：仓库默认分支可能领先于 1.1.0 ZIP；上游最后推送 2026-10-19（约两月无更新）。
- **衍生作品**：沿用 MIT，但分发须保留 `LICENSE.md` 与 `NOTICE.md`（book-to-skill / book-to-webpage）。
