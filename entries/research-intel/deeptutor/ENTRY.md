---
record_type: entry-record
id: deeptutor
name_zh: "DeepTutor 终身个性化 AI 学习工作台"
name_en: "DeepTutor — Lifelong Personalized Tutoring Workspace"
summary_zh: "港大 HKUDS 开源的 Agent 原生学习工作台：把苏格拉底式辅导、深度研究、多引擎 RAG 知识库、交互式活书、掌握路径、沉浸阅读与题库练习收进一处，带可审计 L1/L2/L3 记忆、IM 伙伴、CLI/SDK 与桌面端，可自托管并接入任意模型。"
summary_en: "HKUDS open-source agent-native learning workspace: tutoring, deep research, RAG knowledge bases, living books, mastery paths, reading, practice, auditable memory, IM partners, CLI/SDK and desktop."
category: research-intel
mode: deploy
tags: [education, rag, ai-agent, multi-agent, memory, research, self-hosted, cli]
languages: [python, typescript]
doc_languages: [en, zh]
license: Apache-2.0
homepage: https://deeptutor.info
docs_url: https://docs.deeptutor.info
repo: https://github.com/HKUDS/DeepTutor
tier: standard
metrics:
  stars: 69527
  pushed_at: "2026-12-28T03:31:53Z"
  checked_at: "2026-12-28"
  archived: false
related: [weknora, learn-from-materials, assafelovic-gpt-researcher]
aliases: [DeepTutor, HKUDS/DeepTutor, deeptutor]
added_at: "2026-12-28"
updated_at: "2026-12-28"
risk_notes: "许可：Apache-2.0（仓库另含 THIRD_PARTY_NOTICES，再分发须留意第三方组件声明）。费用与联网：模型、嵌入、检索、语音与生图生视频均使用自备供应商密钥并按供应商计费；对话、附件、知识库内容会发给所选模型/搜索/解析服务，YouTube/Bilibili 字幕、GitHub 仓库、文档站抓取等在启用对应功能时联网。凭证与数据：运行时配置（含供应商凭据）在 data/user/settings/，对话、记忆、知识库与上传材料同在运行时目录，整份 data/ 属敏感数据，备份或迁移前须停机并妥善保管；默认单用户、认证关闭，启用多用户后首注册用户为管理员，Learner 账号带监护人控制。执行面：内置 exec 工具、CLI Apps（CLI-Anything 目录）、MCP Services、插件与 Partners 可执行真实命令或调用外部工具，需按最小权限配置；EduHub / ClawHub 社区技能虽经安全门（安全裁定、解压校验、去除强制常驻标记），仍应审阅后再装。客户端：桌面端为 Preview，Windows 构建未签名会触发 SmartScreen；容器部署默认只绑定 127.0.0.1:3782。维护节奏：2025-12-28 创建，当前 v1.7.7（2026-12-13），更新非常频繁，仓库开放 issue 约 640 个；官方声明不提供付费在线产品。"
---

# DeepTutor 终身个性化 AI 学习工作台

> 把辅导、研究、知识库、活书、刷题与记忆收进一处，可自托管的 Agent 原生学习工作台。上游：[HKUDS/DeepTutor](https://github.com/HKUDS/DeepTutor) · 许可证：Apache-2.0 · 论文：[arXiv 2604.26962](https://arxiv.org/abs/2604.26962) · 文档：[deeptutor.info](https://deeptutor.info)

## 这是什么

DeepTutor 是香港大学数据智能实验室（HKUDS）开源的**终身个性化 AI 学习工作台**（agent-native learning workspace），2025-12-29 首发，当前 v1.7.7（2026-12-13），文档站 [deeptutor.info](https://deeptutor.info)。它不是单一聊天框，而是以同一套 Agent 运行时把五种消费面接在一起的 Web / 桌面应用与 CLI：

- **Home**：Chat（单一 agent loop，按需调用 `brainstorm`、`web_search`、`paper_search`、`zotero_search`、`reason`、`geogebra_analysis` 等工具，并可接知识库 RAG 与附件）、Ask Questions、Quiz、Visualize、Video Lesson、Research、Solve，以及选中文段即开的 **Little Tutor** 侧栏；Task Board、Calendar（`.ics` 导出）与 Learning notebook（分页 / 块编辑，导入 Word / Markdown / PDF 文本，导出 Markdown / Word / Anki 闪卡，Dito 逐段讨论）。
- **Learning**：Book（由知识库 / 收藏 / 题库 / 对话生成带测验、闪卡、时间线、交互 HTML、动画、概念图等块的可编辑「活书」）、Mastery Path（把学习目标拆成知识点图与掌握证据）、Immersive Reading（在文档 / 网页 / 视频 / 音频旁学习，带来源定位与引用）、Practice（错题与间隔复习）。
- **Resources**：Chat History、Favorites、Learning journal、Question Bank 与 **Knowledge Center**。知识库可选检索引擎：**LlamaIndex**（默认，向量 + BM25 混合，可选 cross-encoder 重排与 FAISS 索引）、**PageIndex**（推理式检索，页码引用）、**GraphRAG**、**LightRAG**、外接 LightRAG Server、WeKnora、腾讯 IMA、MarginNote 4、Kiwix ZIM、链接的 Obsidian 库；也支持 GitHub 仓库与文档站定时同步、链接本地文件夹、版本化索引与 `deeptutor kb eval` 检索评分。解析引擎可选 Text-only、MinerU、Docling、Tika、markitdown、PyMuPDF4LLM、LiteParse。
- **Partners**：持久化同伴（自带 `SOUL.md`、模型策略、工具权限、私有或绑定的工作区），支持 Partner Groups，以及飞书、Telegram、Slack、Discord、钉钉、QQ/NapCat、企业微信、WhatsApp、Zulip、Mattermost、Matrix、Mochat、Microsoft Teams 等 IM 渠道（视安装的 extras 与凭据而定）。
- **Personalization**：My Agents（把 Claude Code、Codex、Grok CLI、Antigravity、Kimi、opencode、MiMo Code、Hermes、OpenClaw、DeepSeek Harness 或 ACP Agent 作为子代理现场咨询，并导入 ChatGPT / Claude Code / Codex 历史对话）、Personas、Skills（`SKILL.md`，可从 EduHub 与 ClawHub 导入）、MCP Services、CLI Apps（CLI-Anything 目录）、Memory 与 Settings。记忆是**文件化的三层可审计系统**（L1 事件轨迹、L2 分面事实、L3 跨面综合，配 Memory Graph 证据边），不是黑箱向量库。
- **CLI / SDK**：同一 `deeptutor` 二进制既可交互 REPL，也可 `deeptutor run <capability> <message> --format json` 输出 NDJSON 供其他 Agent 驱动；仓库根 `SKILL.md` 与 `docs-for-dev/AGENT_SETUP.md` 专供外部 Agent 读取并配置本机实例。
- **部署形态**：Docker 一体化镜像（端口 3782）、PyPI `deeptutor[full]`（Python 3.11–3.14 + Node.js 20.9+）、仅 CLI 核心包、Open DeepTutor 桌面端（macOS Apple Silicon / Intel、Windows x64、Linux x64，Preview）与源码运行（Node.js 22 LTS）。技术栈为 Python 后端 + Next.js / React / TypeScript 前端 + SQLite 与文件存储。

## 怎么部署运行

```bash
# 路线一：Docker 一体化（最快，无需本机 Python / Node）
docker run --rm --name deeptutor \
  -p 127.0.0.1:3782:3782 \
  -v deeptutor-data:/app/data \
  ghcr.io/hkuds/deeptutor:latest
# 打开 http://127.0.0.1:3782

# 路线二：PyPI 完整 Web 应用 + CLI（Python 3.11–3.14，Node.js 20.9+）
mkdir -p my-deeptutor && cd my-deeptutor
python -m pip install -U "deeptutor[full]"
deeptutor init      # 向导：端口、LLM 供应商，可选 embedding / search
deeptutor start     # 同时启动后端与前端，默认 http://127.0.0.1:3782，Ctrl+C 停止

# 路线三：仅 CLI 核心（无需 Node.js / 前端）
mkdir -p my-deeptutor && cd my-deeptutor
python -m pip install -U deeptutor
deeptutor init --cli
deeptutor chat

# 路线四：桌面端（Preview）
#   从 https://github.com/HKUDS/DeepTutor/releases/latest 下载对应安装包：
#   macOS Apple Silicon / Intel 用 DMG 拖入「应用程序」；Windows x64 用 Setup.exe 或便携 ZIP；
#   Linux x64 用 AppImage 或 .deb。首次启动自动在回环地址起后端与前端。

# 路线五：源码（跟随 dev，Python 3.11–3.14，Node.js 22 LTS）
git clone --branch dev https://github.com/HKUDS/DeepTutor.git
cd DeepTutor
python3 -m venv .venv && source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements/full.txt
python -m pip install -e . --no-deps
( cd web && npm ci --legacy-peer-deps )
deeptutor init
deeptutor start --dev
```

启动后先在 **Settings → Providers** 与 **Language models** 配好模型；知识库 RAG 需再配 embedding，搜索、语音、生图生视频按需配置。运行时数据默认落在启动目录的 `data/`，也可用 `DEEPTUTOR_HOME` 或 `deeptutor start --home <目录>` 指定。

## 怎么用

1. **建工作区**：每个学科 / 项目一个 Content Workspace，Home / Learning / Resources 随工作区切换，Partners 与 Personalization 跨工作区复用。
2. **配知识库**：在 Resources → Knowledge Center 新建（上传文档）、链接已有索引或连接 Kiwix / Obsidian / GitHub / 文档站 / IMA / MarginNote 4，再在对话或活书里挂载；不同知识库可分别选 LlamaIndex、PageIndex、GraphRAG、LightRAG 等引擎。
3. **开始学习**：Chat 里直接提问并 `@` 引用知识库 / 收藏 / 题库 / 书籍；切到 Quiz、Research、Solve、Mastery Path、Immersive Reading 等能力做针对性任务；选中回答片段可开 Little Tutor 追问。
4. **让 Agent 替你配置或调用**：把仓库 `SKILL.md` 与 `docs-for-dev/AGENT_SETUP.md` 交给能执行终端命令的编码 Agent，让它完成安装、配置并运行 `deeptutor doctor --format json` 验证；外部程序则用 CLI：

```bash
# 单次能力调用，NDJSON 事件流（每行带 session_id）
deeptutor run deep_solve "Find d/dx[sin(x^2)]" --tool reason --format json

# 状态化会话串联多轮，再在同一 session 上继续出题
SID=$(deeptutor run deep_research "Survey 2026 papers on RAG" \
  --config mode=report --config depth=standard --format json \
  | jq -r 'select(.type=="done").session_id')
deeptutor run deep_question "Quiz me on that survey" --session "$SID" --format json

# 知识库技能与健康检查
deeptutor kb list
deeptutor skill search "socratic tutor"        # 默认搜 EduHub
deeptutor skill install clawhub:git-release-notes@1.0.1
deeptutor doctor --online --format json
```

5. **多用户（可选）**：默认单用户、认证关闭。需要共享部署时改 `data/user/settings/auth.json` 开启认证并重启，首个在 `/register` 注册的用户成为管理员，再经 `/admin/users` 建用户并分配模型、知识库、技能、工具与代码执行权限。

## 注意事项

- **许可**：Apache-2.0，可商用；再分发或二次开发须遵循仓库 `LICENSE` 与 `THIRD_PARTY_NOTICES.md` 中的第三方声明。
- **费用与联网**：DeepTutor 本身不含模型，所有 LLM、embedding、搜索、语音、生图生视频均走自备供应商密钥计费；对话内容、附件与知识库文档会发送给所选供应商，启用 YouTube / Bilibili 字幕、GitHub、文档站抓取、IM 渠道时相应联网。
- **数据与凭据**：运行时配置（含供应商凭据）在 `data/user/settings/`；对话、记忆、知识库索引、上传材料与日志都在运行时目录，整份 `data/` 属敏感数据，备份或迁移前应停止服务并妥善保管；`.env` 不会被读取，配置以 `data/user/settings/*.json` 为准。
- **默认单用户**：认证默认关闭、服务默认只监听 `127.0.0.1:3782`；对外开放或共享部署前务必开启认证并置于反向代理 / TLS 之后，不要把未鉴权端口暴露到公网。
- **执行面与插件**：内置 `exec` 工具、CLI Apps、MCP Services、插件与 Partners 可执行真实命令或调用外部工具，需按最小权限配置并审阅授权；EduHub / ClawHub 社区技能虽经过安全门（安全裁定、解压路径与大小校验、剥离强制常驻标记），安装前仍建议自行审阅。
- **版本与状态**：更新非常频繁（约每周数个 release），当前 v1.7.7（2026-12-13），2025-12-28 创建、约 6.9 万 star、开放 issue 约 640 个；从 1.6.15 及更早升级需先停服务、备份运行时目录并卸载旧 `deeptutor-cli` 包。
- **桌面端为 Preview**：Windows 构建未签名，首次运行会出现 SmartScreen 告警；Manim 动画需要另装独立 Python 环境（`DEEPTUTOR_MANIM_PYTHON`）及 FFmpeg / TeX。
- **官方口径**：项目由 HKUDS 实验室与社区以完全开源形式维护，官方声明目前没有付费在线产品；README 中的赞助商链接为赞助露出，非官方服务。
