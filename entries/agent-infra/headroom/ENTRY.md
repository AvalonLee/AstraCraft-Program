---
record_type: entry-record
id: headroom
name_zh: "Headroom Agent 上下文压缩层（库 / 代理 / MCP）"
name_en: "Headroom — Context Compression Layer for AI Agents"
summary_zh: "在工具输出、日志、RAG 片段、文件与对话历史到达 LLM 前就地压缩：SmartCrusher 压 JSON、CodeCompressor 压源码 AST、Kompress-v2 压长文，CCR 本地保留原文按需取回；提供 Python / TS 库、本地代理、wrap 一行接入与 MCP server。"
summary_en: "Compresses tool outputs, logs, RAG chunks, files and history before they reach the LLM: JSON, code AST and prose compressors, locally cached originals via CCR, library/proxy/MCP."
category: agent-infra
mode: connect
tags: [token-optimization, mcp, context-engineering, ai-agent, proxy, prompt-engineering]
languages: [python, typescript, rust]
doc_languages: [en]
license: Apache-2.0
homepage: https://docs.headroomlabs.ai/docs
repo: https://github.com/headroomlabs-ai/headroom
tier: standard
metrics:
  stars: 82194
  pushed_at: "2026-12-17T01:58:58Z"
  checked_at: "2026-12-17"
  archived: false
related: [caveman, tencentdb-agent-memory]
aliases: [Headroom, headroom-ai, headroomlabs]
added_at: "2026-12-17"
updated_at: "2026-12-17"
risk_notes: "默认开启匿名遥测信标：上报压缩比、计数、provider / 模型 ID、OS 与架构，不上报提示词、补全、代码或文件路径；用 `HEADROOM_BEACON=off`、`HEADROOM_TELEMETRY=off`、`DO_NOT_TRACK=1` 或 `HEADROOM_OFFLINE=1` 关闭；代理启动时每天最多查一次 PyPI 更新（`HEADROOM_UPDATE_CHECK=off` 可关）。`headroom wrap claude|codex|cursor|...` 会启动本地代理并改写对应 Agent 配置（如 `~/.claude.json`），用 `headroom unwrap <tool>` 撤销；wrap 的代理在无流量后约 15 分钟自动退出（`HEADROOM_WRAP_ORPHAN_GRACE_SECONDS` 可调），常驻用 `headroom deploy` / `headroom install apply`；`--code-memory serena` 会额外装 Serena 并注册为 MCP。压缩收益均为上游自测：4 个场景省 21–57% 输入 token、重复 JSON 数组与日志 90%+、散文几乎不压缩、单次压缩 < 1ms；准确率基准称置信区间内无显著差异（TruthfulQA +0.03 上游亦承认不可判定为提升），未独立复现。压缩对原文有损，但 CCR 本地缓存原文可按需 retrieve，注意 TTL 与本地存储占用。环境：Python 3.11+；`[all]` 不含框架适配器（按需 `[langchain]` / `[agno]` / `[strands]` 等）；原生 wheel 覆盖 Windows / Linux x86_64·aarch64 / macOS，但 Intel macOS 无预编译 ONNX Runtime（需 `brew install onnxruntime` 并配 `ORT_STRATEGY=system` 等环境变量）；x86 主机跑 ONNX 特性需 AVX2，否则回退。企业 SSL 中间人网络安装可能需先装 Rust 或配 `HEADROOM_CA_BUNDLE` / `HEADROOM_TLS_STRICT=0`。开源版是框架，团队级能力由付费的 Headroom Enterprise 提供。2026-01-07 创建、82k star、迭代很快。"
---

# Headroom Agent 上下文压缩层（库 / 代理 / MCP）

> 让 Agent 少读点 token，答案不变。上游：[headroomlabs-ai/headroom](https://github.com/headroomlabs-ai/headroom) · 许可证：Apache-2.0 · 文档：[docs.headroomlabs.ai](https://docs.headroomlabs.ai/docs)

## 这是什么

Headroom 是一个**在上下文进入 LLM 前做压缩的本地层**：工具输出、日志、RAG 片段、文件、图片与对话历史先经过它，再发给模型，从而少花输入 token。它不改变你的应用或 Agent 的工作方式，提供四种接入形态：

| 形态 | 怎么用 | 适合 |
|---|---|---|
| Python 库 | `from headroom import compress; compress(messages, model=...)` | 自己拼提示词的应用 |
| TypeScript SDK | `npm install headroom-ai`（`await compress(messages, { model })`） | TS 应用（配合本地代理） |
| 本地代理 | `headroom proxy --port 8787` | 任何语言 / 客户端零改码接入 |
| Agent wrap | `headroom wrap <agent>`（claude / codex / cursor / copilot / aider 等） | 编码 Agent 一行接上，`headroom unwrap` 撤销 |
| MCP server | `headroom mcp serve` / `headroom mcp install` | MCP 客户端拿 `headroom_compress` / `headroom_retrieve` / `headroom_stats` |

压缩流水线：**CacheAligner**（标记会破坏 KV-cache 前缀的易变内容，不改写提示词）→ **ContentRouter**（识别内容类型）→ **SmartCrusher**（JSON：按字段方差保留异常值、首尾边界）／**CodeCompressor**（Python / JS / TS / Go / Rust / Java / C/C++ / C# / PHP 的 AST 压缩）／**Kompress-v2-base**（HuggingFace 长文模型）→ **CCR** 可逆缓存（原文留在本地，模型需要时调 `headroom_retrieve` 取回）。

- **其他能力**：跨 Agent 共享记忆（Claude / Codex / Gemini / Grok，自动去重）、`headroom learn`（挖掘失败会话并生成改正记录到 `CLAUDE.local.md` / `AGENTS.md` 等）、输出 token 缩减、`SharedContext` 多 Agent 传上下文
- **集成面**：Anthropic / OpenAI SDK 包装、Vercel AI SDK middleware、LiteLLM callback、LangChain、Agno、Strands、ASGI middleware 等
- **本地运行**：压缩在你自己机器上做，不把提示词或文件内容发给 Headroom 服务器（模型请求仍按你的配置发往所选 provider）

## 怎么接入

前置：Python 3.11+（原生命令需要）；TypeScript SDK 需 Node。

```bash
# 安装 CLI / 代理（[all] 含代理、图像、MCP 等，但不含各框架适配器）
pip install "headroom-ai[all]"
uv tool install --python 3.13 "headroom-ai[all]"      # 推荐：隔离环境里的 headroom 命令
npm install headroom-ai                                # 仅 TypeScript SDK（不含 CLI）

# 持久的本地代理部署（可选，另有 headroom install apply 可选持久服务 / 计划任务 / Docker）
headroom deploy
```

```python
from headroom import compress
from openai import OpenAI

messages = [{"role": "user", "content": "Analyze these results"}]
result = compress(messages, model="gpt-4o")        # 生成压缩后的 messages
client = OpenAI()
client.chat.completions.create(model="gpt-4o", messages=result.messages)
print(result.tokens_saved, result.compression_ratio)
```

MCP 客户端（Claude Desktop / Cursor / Codex 等）：

```json
{
  "mcpServers": {
    "headroom": { "command": "/Users/you/.local/bin/headroom", "args": ["mcp", "serve"] }
  }
}
```

> 桌面客户端通常拿不到交互式 shell 的 PATH，`command` 要写 `command -v headroom` 给出的绝对路径，否则 `headroom` 起不来。

## 怎么用

```bash
# 包一层编码 Agent（自动起本地代理并配置该 Agent 走压缩）
headroom wrap claude
headroom wrap codex
headroom unwrap claude          # 撤销 wrap 写入的配置

# 或直接起代理，任意客户端把 base URL 指过来
headroom proxy --port 8787

# 体检、看节省与仪表盘
headroom doctor
headroom savings
headroom perf
headroom dashboard

# 失败会话学习（默认写 gitignore 的 CLAUDE.local.md，可 --target CLAUDE.md / AGENTS.md / GEMINI.md）
headroom learn
```

- 离线 / 纯本地：`HEADROOM_OFFLINE=1`；纯库调用不联网、无需 Key
- `headroom wrap` 是会话级的：代理在无流量约 15 分钟后自行退出；要跨重启常驻，用 `headroom deploy` / `headroom install apply`
- 什么时候**不该用**：短对话、散文类内容省得很少（低于 `min_input_words` 阈值的块原样返回）；若所用 provider 的原生压缩已覆盖需求且不需要可逆与跨 Agent 记忆，可不接
- 完整配置与环境变量见上游 `docs/`（Architecture / CCR / Configuration / Proxy / MCP）

## 注意事项

- **默认遥测**：匿名信标会上报压缩比、计数、provider / 模型 ID、OS 与架构（不含提示词、补全、代码、文件路径）；用 `HEADROOM_BEACON=off` / `HEADROOM_TELEMETRY=off` / `DO_NOT_TRACK=1` 关闭。
- **会改 Agent 配置**：`headroom wrap` 会写对应 Agent 配置（如 `~/.claude.json`）并起本地代理，`headroom unwrap` 撤销。
- **收益是上游自测**：4 个场景省 21–57% 输入 token、重复 JSON / 日志 90%+、散文几乎不省；准确率基准「无显著差异」（TruthfulQA +0.03 也不能说明提升），未独立复现。
- **压缩有损但可逆**：原文缓存在本机 CCR（按 TTL），需注意本地存储占用与可检索性；敏感数据取回时模型仍能看到原文。
- **安装坑**：Python 3.11+；`[all]` 不含框架适配器；Intel macOS 无预编译 ONNX Runtime，需按 README 用系统 onnxruntime；x86 无 AVX2 会回退非 ONNX 路径；SSL 中间人网络可能需先装 Rust 或配 `HEADROOM_CA_BUNDLE`。
- **商业分层**：开源版是框架，团队级省 token / 本地部署 / 归因能力属付费的 Headroom Enterprise；2026-01 创建、82k star、迭代快。
