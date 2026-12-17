---
record_type: entry-record
id: harness-anything
name_zh: "Harness Anything 闭源软件 CLI 操控集"
name_en: "Harness Anything — CLI Harnesses for Closed-Source Apps"
summary_zh: "面向 AI Agent 的 Windows 闭源软件操控集：用 CLI 经 COM 自动化驱动 WPS / Microsoft Office、Zotero、Photoshop 与 Illustrator，内含 47 个 WPS 命令、27 个学术技能与 WPS PPT 生成引擎。"
summary_en: "Windows CLI harnesses that let AI agents drive closed-source desktop apps via COM: WPS / MS Office, Zotero, Photoshop and Illustrator, plus a WPS PPT generation engine."
category: business-office
mode: connect
tags: [office, cli, ai-agent, pptx, docx, xlsx, skill-pack]
languages: [python]
doc_languages: [zh, en]
license: MIT
homepage: https://github.com/yb2460/harness-anything
repo: https://github.com/yb2460/harness-anything
docs_url: https://github.com/yb2460/harness-anything/blob/master/README_CN.md
tier: standard
metrics:
  stars: 3508
  pushed_at: "2026-10-09T17:59:28Z"
  checked_at: "2026-12-17"
  archived: false
related: [officecli, anthropics-office-skills, monkeycode]
aliases: [Harness Anything, cli-anything-wps, cli-anything-zotero, cli-anything-photoshop]
risk_notes: "仅 Windows：靠 COM 自动化操控本机已安装的 WPS / Microsoft Office、Zotero、Photoshop、Illustrator（均为闭源付费或需单独安装），macOS / Linux 不可用。CLI 会直接驱动真实桌面软件并读写你的文档 / 文献库，先在副本上验证；上游指出 WPS COM 进程不会自动退出、需清理，部分 VBA 方法在 WPS 与 MS Office 行为不同。打包与文档多处不一致：根 setup.py 只注册 cli-anything-wps 命令（Zotero 需 `python -m cli_anything.zotero`，且 README 所写 `zotero/agent-harness` 路径不存在）；Illustrator harness 的 setup.py 是 PowerPoint 遗留副本（声明 cli-anything-powerpoint 并引用不存在的 cli_anything.powerpoint），按 README 安装不可用，包目录也未对齐 cli_anything.illustrator；上游 README 安装命令仍指向旧仓名 yb2460/cli-anything-wps（GitHub 重定向）。Zotero 可选接 OpenAI 分析时会把文献内容发给所选供应商。2026-05-27 创建、最后推送 2026-10-09，无版本标签，58 个单测仅覆盖 WPS 核心；属早期合集，使用前先核对自己要用的子项目。"
added_at: "2026-12-17"
updated_at: "2026-12-17"
---

# Harness Anything 闭源软件 CLI 操控集

> 把 WPS / Office、Zotero、Photoshop 等闭源桌面软件经 COM 封装成 Agent 可调用的 CLI。上游：[yb2460/harness-anything](https://github.com/yb2460/harness-anything) · 许可证：MIT

## 这是什么

Harness Anything 是 yb2460 在 Windows 上做的一组「闭源软件 CLI harness」合集，沿用 [CLI-Anything](https://github.com/HKUDS/CLI-Anything) 的 7 阶段 harness 方法论：既然闭源软件没有开源 API，就通过 Windows COM 自动化接口把它们包成 CLI 命令（多数支持 `--json` 输出、REPL 交互、会话持久化与撤销/重做），交给 AI Agent 调用。

仓库目前包含：

- **cli-anything-wps（cli_anything/wps）**：主力子项目，47 个 CLI 命令经 COM 操控 WPS Office（也支持按文档改 ProgID 指向 Microsoft Office）——Writer 段落 / 标题 / 列表 / 表格 / 图片 / 查找替换 / 字体样式，Calc 工作表 / 单元格 / 公式 / 合并 / 批量填充，Impress 幻灯片增删改 / 文本框 / 形状 / 背景 / 导出；支持 DOCX / XLSX / PPTX / PDF / TXT / HTML / CSV / RTF 导出，内置 PPT 设计系统（4 套预设、14 种布局、5 维质量审查）。
- **cli-anything-zotero（cli_anything/zotero）**：Zotero 7 本地文献库 CLI，读 SQLite 清单、走 connector 写路径导入 RIS / BibTeX / JSON 并附带 PDF，支持检索、导出 BibTeX / CSL JSON、生成 LLM 上下文与 27 个学术 Skill（search / research / writing / review / visualization / analysis / pipeline 七类），可选调 OpenAI 做分析。
- **photoshop-harness / illustrator-harness**：面向 Adobe Photoshop 与 Illustrator 的 COM harness，命令组覆盖 project / document / layer / shape / text / export 等（Illustrator 打包有缺陷，见「注意事项」）。
- **WPS PPT 生成引擎（WPS/ppt-engine）与高校招生 PPT 案例**：路径无关的 `pptengine` 引擎，代码或 JSON 驱动生成 PPT，PIL 自生成素材、PyMuPDF 落盘校验，并内置规避 7 个 WPS COM 已知坑；`WPS/` 下另有十余所高校的模板与数据示例。

项目 2026-05-27 创建，最后推送 2026-10-09，未打版本标签。

## 怎么接入

前置：Windows 10/11 + Python 3.10+ + pywin32，并按需安装对应桌面软件（WPS Office 2019+ / Microsoft Office 2016+ / Zotero 7+ / Adobe Photoshop 2023+）。从当前仓库安装即可（上游 README 的 `yb2460/cli-anything-wps` 是旧仓名，会重定向）：

```bash
# 1) 安装 WPS / Office CLI（根 setup.py 会注册 cli-anything-wps 命令）
pip install "git+https://github.com/yb2460/harness-anything.git"
cli-anything-wps --help

# 快速示例：新建 Writer 文档、写内容、导出 PDF
cli-anything-wps document new --type writer --name "年度报告" -o report.json
cli-anything-wps --project report.json writer add-paragraph -t "这是 AI 自动生成的报告。"
cli-anything-wps --project report.json export render report.pdf -p pdf

# 2) Zotero CLI（同一安装包内，用模块方式调用；需先开启 Zotero Local API）
python -m cli_anything.zotero --json app enable-local-api
python -m cli_anything.zotero --json collection list
python -m cli_anything.zotero --json item find "machine learning" --limit 5

# 3) Photoshop harness（需 Adobe Photoshop 2023+）
git clone https://github.com/yb2460/harness-anything.git
cd harness-anything/photoshop-harness/agent-harness
pip install -e .
cli-anything-photoshop project new banner.psd -w 1920 -h 1080

# 4) WPS PPT 生成引擎示例（在有 WPS 的 Windows 上运行）
cd harness-anything/WPS/ppt-engine && pip install -r requirements.txt
cd examples && python build_demo.py        # 产出 out/demo.pptx
```

## 怎么用

- **交给 Agent 解析**：多数命令加 `--json` 输出结构化结果；WPS 命令用 `--project <状态文件>` 在多次调用间共享文档状态，并支持 REPL（直接运行 `cli-anything-wps`）与最多 50 步撤销/重做。
- **WPS 办公三件套**：`document new --type writer|calc|impress` 起步，再按组件调命令（如 `writer add-heading` / `writer add-table`、`calc` 单元格与公式、`impress` 幻灯片与形状），最后 `export render <文件> -p docx|xlsx|pptx|pdf|...`。
- **Zotero 学术流**：`import file paper.ris --collection <KEY>` 导入并带附件，`item find` / `collection find` 找文献，`collection` 与 `notes` 读笔记，导出 BibTeX / CSL JSON 给下游工具；学术技能通过 skills 子命令调用（如 `skills list`、`skills pipeline ...`）。
- **PPT 引擎**：用 `Deck` + `el.*` 原语写页面，或用 `slides.json` 声明式描述页面；内置校验检查文本溢出并逐页渲染。
- **Photoshop**：`project` / `document` / `layer` / `selection` / `image` / `text` / `export` / `filter` 命令组覆盖建文档、调图层、加文字与导出 PNG / JPEG / WebP / PSD。

## 注意事项

- **Windows 专属**：全部依赖 COM，仅支持 Windows 10/11；MS Office 支持是上游按 ProgID 兼容性说明的用法，未作为主路径测试。
- **会动真实文档**：CLI 直接操控已安装的桌面软件并读写本机文件 / Zotero 文献库，先在副本或测试目录验证；WPS COM 进程可能残留，批量跑完注意清理；Zotero 的实验性 SQLite 写入仅限本地用户库，操作前备份 `zotero.sqlite`。
- **打包不一致（重要）**：根安装只注册 `cli-anything-wps`；Zotero 用 `python -m cli_anything.zotero`；Illustrator harness 当前不可按 README 安装（`setup.py` 是 PowerPoint 遗留副本，包目录与 import 路径不匹配），需自行修包；上游 README 的若干安装路径（如 `zotero/agent-harness`）是旧结构。
- **学术技能计数**：上游标称 27 个学术 Skill，分类明细相加为 26 个，以仓库实际为准。
- **维护状态**：2026-05-27 创建、最后推送 2026-10-09，无 release / 版本标签，单作者维护，测试覆盖以 WPS 核心的 58 个单测为主；采集时已约两个月无更新。
- **许可证**：MIT，可商用；WPS / Office / Adobe / Zotero 等被驱动软件仍受各自商业许可约束。
