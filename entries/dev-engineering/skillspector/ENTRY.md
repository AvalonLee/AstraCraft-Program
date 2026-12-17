---
record_type: entry-record
id: skillspector
name_zh: "SkillSpector AI Agent 技能安全扫描器"
name_en: "SkillSpector — Security Scanner for AI Agent Skills"
summary_zh: "NVIDIA 开源的 Agent 技能安全扫描器：安装前查提示注入、数据外泄、提权、供应链、过度代理、MCP 工具投毒等 17 类 71 种漏洞模式；静态 + 可选 LLM 两阶段分析，0–100 风险分，输出 Terminal / JSON / Markdown / SARIF，可 CLI、Docker、MCP 接入。"
summary_en: "NVIDIA's security scanner for AI agent skills: 71 vulnerability patterns in 17 categories, static plus optional LLM analysis, 0-100 risk score, SARIF output, CLI, Docker and MCP server."
category: dev-engineering
mode: connect
tags: [security, agent-skills, mcp, cli, claude-code, prompt-engineering]
languages: [python]
doc_languages: [en]
license: Apache-2.0
homepage: https://docs.nvidia.com/skills/scanning-agent-skills
repo: https://github.com/NVIDIA/SkillSpector
tier: standard
metrics:
  stars: 29907
  pushed_at: "2026-12-16T23:55:16Z"
  checked_at: "2026-12-17"
  archived: false
related: [guard-skills, open-code-review]
aliases: [SkillSpector, skillspector, SkillSpector MCP]
added_at: "2026-12-17"
updated_at: "2026-12-17"
risk_notes: "数据外发：LLM 分析默认开启，会把可分析的文件内容（含 DSSE 载荷与可读签名元数据）发给 `SKILLSPECTOR_PROVIDER` 指定的端点；要纯本地用 `--no-llm`（仅静态分析）。即便 `--no-llm`，SC4 供应链检查仍默认把依赖包名与版本发往 OSV.dev 查 CVE（不发文件内容），可用 `SKILLSPECTOR_OSV_DB_PATH` 走本地快照。定位边界：静态 + 可选 LLM 语义，高召回、中等精度，会有误报（用 baseline / fingerprint 抑制）；它不执行被扫描技能，自身也不是沙箱、不隔离你最终安装的技能；不解析图片文字、不查加密或编译内容，非英文内容可能漏报；不验证签名 / 证书链 / 透明日志 / 签名者身份。MCP server：`skillspector mcp` 需 `skillspector[mcp]`；HTTP 传输**无认证**，只允许绑回环（127.0.0.1 / ::1），HTTP 下自动拒绝本地路径与 file:// URL，远端访问须自加认证反向代理；stdio 传输存在上游已知 initialize 挂起 issue #199。环境：Python 3.12 / 3.13（yara-python 4.5.4 无 3.14 / 3.15 预编译 wheel，需本地 C 工具链编译）；Windows WDAC 环境可能拦截未签名 `.pyd`（ormsgpack / yara-python），改用 WSL、Docker 或申请白名单。上游研究口径（31,132 个技能子集里 26.1% 有漏洞、5.2% 疑似恶意）为论文结论，未独立复现。2026-03-21 创建，持续活跃。"
---

# SkillSpector AI Agent 技能安全扫描器

> 装技能前先问一句：这玩意儿安全吗？上游：[NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) · 许可证：Apache-2.0 · 文档：[docs.nvidia.com/skills/scanning-agent-skills](https://docs.nvidia.com/skills/scanning-agent-skills)

## 这是什么

SkillSpector 是 NVIDIA 开源的 **AI Agent 技能安全扫描器**（也是 NVIDIA Verified Skills 流水线的扫描环节）：对 Claude Code / Codex CLI / Gemini CLI 等用的技能目录、`SKILL.md`、Git 仓库、URL、zip 包或单个文件做安装前体检，给出风险分与处置建议。

- **71 种漏洞模式、17 个类别**：提示注入、数据外泄、提权、供应链、过度代理、输出处理、系统提示泄露、记忆投毒、工具误用、流氓 Agent、反拒绝、触发器滥用、危险代码（AST）、污点追踪、YARA 签名、MCP 最小权限、MCP 工具投毒
- **两阶段分析**：阶段一静态（正则 + AST 行为分析 + YARA + OSV.dev 漏洞查询）；阶段二可选 LLM 语义评估（确认的发现只升不降；模型未确认的标 `llm-unconfirmed`，原始确定性发现始终保留在报告里）
- **风险分与输出**：0–100 分 + 严重级 + 建议；Terminal / JSON / Markdown / SARIF（SARIF 可接 CI/IDE），`--report FORMAT=PATH` 可一次多写
- **批与扫**：`--recursive` 扫集合的每个子技能；`contrib.batch_scan.batch_scan` 批量扫；基线支持按 glob / fingerprint 抑制已知误报
- **MCP server**：一个 `scan_skill(target, use_llm, output_format, include_report)` 工具，把扫描变成 Agent 的运行时门禁；也可装成 Pi / OpenCode 扩展
- **来源**：基于论文《Agent Skills in the Wild》的分析口径（42,447 个技能，其中 31,132 个做了漏洞统计）

## 怎么接入

前置：Python 3.12 或 3.13（建议用 uv / pipx 隔离环境，避免装进系统 Python）。

```bash
# PyPI 路线
python -m pip install --upgrade skillspector
python -m pip install --upgrade 'skillspector[mcp]'      # 需要 MCP server 时加装

# uv 路线（从 Git 安装）
uv tool install --python 3.13 git+https://github.com/NVIDIA/skillspector.git
uv tool install --python 3.13 'skillspector[mcp] @ git+https://github.com/NVIDIA/skillspector.git'

# 或克隆后安装
git clone https://github.com/NVIDIA/skillspector.git && cd skillspector
uv venv --python 3.13 .venv && source .venv/bin/activate
make install

skillspector --version
```

Docker（免装 Python；`make docker-build` 后使用）：

```bash
docker run --rm -v "$PWD/my-skill:/scan:ro" skillspector scan /scan --no-llm
```

MCP 客户端（Claude Code / Codex / Cursor 等）：

```bash
# stdio 传输
claude mcp add skillspector -- skillspector mcp

# 本机回环 HTTP 传输（无认证，只许绑 127.0.0.1 / ::1；远端须自加认证代理）
skillspector mcp --transport http --host 127.0.0.1 --port 8000
```

## 怎么用

```bash
# 基本扫描（默认带 LLM 语义分析；需先配置 provider 与 Key）
skillspector scan ./my-skill/
export SKILLSPECTOR_PROVIDER=anthropic ANTHROPIC_API_KEY=sk-ant-...
skillspector scan ./my-skill/

# 纯静态、不把内容发出本机
skillspector scan ./my-skill/ --no-llm

# 指定 provider / 模型（也支持 openai / bedrock / azure_openai / minimax / nv_build / gemini / ollama / openai_compatible 与本地 CLI）
export SKILLSPECTOR_PROVIDER=openai OPENAI_API_KEY=...
export SKILLSPECTOR_MODEL=gpt-5.2
skillspector scan ./my-skills/ --recursive --no-llm --format json --report markdown=report.md --report sarif=report.sarif

# 扫描对象可以是目录 / SKILL.md / Git URL / zip
skillspector scan https://github.com/user/my-skill
skillspector scan ./my-skill.zip

# 基线：先接受当前发现，之后只报新增
# （按上游「Suppressing False Positives (baseline)」一节生成基线文件后）
skillspector scan ./my-skill/ --baseline ./skillspector-baseline.yaml
```

- LLM 阶段不配置也能跑（仅静态，结果会标注未用 LLM，低分不代表完整扫描）
- 依赖包漏洞查询 SC4 默认走 OSV.dev，可设 `SKILLSPECTOR_OSV_DB_PATH` 用本地快照
- CI / 斜杠命令：`--fail-on-incomplete` 可让不完整范围直接失败；OpenCode 用 `/skillspector` 命令，Pi 用对应扩展
- 完整 provider 表、结构化输出方法与输出字段见 README

## 注意事项

- **默认会把技能内容发给 LLM 端点**（LLM 分析默认开启）——涉密 / 未公开技能用 `--no-llm`；SC4 默认向 OSV.dev 发依赖名与版本。
- **是扫描器不是沙箱**：高召回、中等精度，会误报；不执行被扫描代码，也不在你安装后隔离它。
- **盲区**：图片里的文字、加密 / 编译内容、非英文内容，以及运行时行为（纯静态）都覆盖不到；不验证签名与证书链。
- **HTTP MCP 无认证**：仅回环 + 自动拒绝本地路径；不要直接暴露公网，需加认证反代。
- **环境坑**：Python 3.14/3.15 装 yara-python 需本地编译；WDAC 管理的 Windows 可能被拦未签名 `.pyd`（改 WSL / Docker）。
- **数据口径**：26.1% 有漏洞、5.2% 疑似恶意来自上游论文，未独立复现；29.9k star，2026-03 创建、持续更新。
