---
record_type: entry-record
id: freefall
name_zh: "Freefall 语音与屏幕 Agent（macOS）"
name_en: "Freefall — Voice & Screen Agent for macOS"
summary_zh: "开源版 OpenAI Skydive 替代：对着 Mac 说话，它看屏幕、挪光标并替你点击输入。任意模型（OpenAI / Anthropic / Gemini / OpenRouter / 本地 Ollama / ChatGPT 订阅经 Codex CLI），规划模型逐行出指令、快决策模型判风险；发送、删除、付款与输密码前先确认，Esc 两次随时停。"
summary_en: "Open-source OpenAI Skydive alternative for macOS: talk and it watches your screen, moves the pointer and clicks. Any model, one command per line streamed, risky steps gated by confirmation."
category: agent-infra
mode: deploy
tags: [ai-agent, computer-use, voice, mcp, desktop-app, local-first]
languages: [python, swift]
doc_languages: [en]
license: MIT
homepage: https://freefall.run
repo: https://github.com/walidboulanouar/freefall
tier: standard
metrics:
  stars: 20690
  pushed_at: "2026-12-16T21:40:52Z"
  checked_at: "2026-12-17"
  archived: false
related: [browser-use, openbot, orca]
aliases: [Freefall, freefall-run]
added_at: "2026-12-17"
updated_at: "2026-12-17"
risk_notes: "平台范围要先看清：主路线是 macOS 14+ 的 Apple Silicon，Intel Mac 明确不支持（v0.2.0 的 DMG 仅 Apple silicon）；Windows（未签名 MSI）与 Linux（X11 / Wayland 的 AppImage）只是 preview，官方自述仍需真机打磨。DMG 未用 Apple Developer ID 签名，首次打开要在 System Settings > 隐私与安全性点 Open Anyway；一键脚本 `curl ... | sh` 属远端脚本，执行前先读脚本与仓库。隐私面：运行期间会把屏幕帧、按住说话键时的语音与目标应用的辅助功能文本发给所选的模型供应商（无遥测，计时日志只落本机 runs/）；不想外传就设 Private mode（只读所选应用、其余涂黑）或改用本地模型（Ollama / LM Studio / vLLM）。代打风险：默认 Background 模式不动鼠标、可在别的应用里同时干活，Drive 模式须在设置中显式开启；发送邮件 / 删除 / 付款 / 输入凭据前会先询问，其余操作不逐条确认（可在 Settings > Safety 关闭全部确认，不建议）；按 Esc 两次（一秒内）随时停止，移动鼠标或打字可抢占，但 Background 模式下由用户自己判断。Live mode 是 preview，会持续把语音与约每秒一帧的屏幕流给实时模型，且 OpenAI Realtime 后端尚未对真实 API 验证；`freefall mcp` 的 HTTP 模式绑 127.0.0.1 并要求 bearer token，拿到令牌的客户端即可看屏与代操作，勿外泄。2026-12-15 才创建、两天即 20k star，当前 v0.2.0，接口与能力仍在快速变化。"
---

# Freefall 语音与屏幕 Agent（macOS）

> 说话，它就动手：开源版 OpenAI Skydive。上游：[walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) · 许可证：MIT · 官网：[freefall.run](https://freefall.run)

## 这是什么

Freefall 是 macOS 上的**语音 + 屏幕原生 Agent**（菜单栏应用 + Python brain）：按住说话快捷键说出需求，它持续看你的屏幕，把需求拆成逐行指令并直接替你点击、输入、滚动、拖拽。它与「浏览器 Agent」的区别在于操作的是**整台 Mac 上任意应用**，而模型可由你自选。

- **任意模型，一个字符串决定**：`vendor:model` 选规划模型（OpenAI、Anthropic、Gemini、OpenRouter、Ollama、LM Studio、vLLM 或任意 OpenAI 兼容服务），也可以免 API Key 直接用已登录的 ChatGPT 订阅（经 Codex CLI）；另有快速决策模型处理「这句话是对我说的吗 / 这步做完了吗 / 这个动作有风险吗」等有界判断（OpenAI Decisions、任意提供商结构化输出、TypeSafe 或离线启发式）
- **流式执行**：规划模型一行一个命令（`click` / `type` / `press` / `drag` / `scroll` …），每写完一行就过安全闸门并立即执行，不必等整段计划
- **四种输入模式**（应用内切换）：
  | 模式 | 行为 |
  |---|---|
  | Dry-run | 只规划并显示会点哪里，不下手 |
  | Background（默认） | 在目标应用里操作，你的鼠标指针不挪位 |
  | Drive | 真实接管鼠标键盘，需在设置里显式开启 |
  | Guide | 只解释、指位置、画标注，从不动手 |
- **无模型的即时指令**：`scroll down`、`next tab`、`zoom in`、`press cmd+t`、`click`、`type hello`、`open Safari`，以及滚屏后的 `again` / `a little more`，毫秒级执行且同样过安全闸门
- **连续屏幕 + 语音**：ScreenCaptureKit 捕获（只发送发生变化的帧、时间戳、多显示器与 Retina 感知）；麦克风或 WAV 文件输入，`--voice-file` 可离线跑；`--stt whisper-local` 把语音转写留在本机 Whisper server（只连字面 127.0.0.1 / ::1）
- **说话回复（默认关闭）**：Settings > Voice 打开后，回复边生成边在本机朗读；也支持 OpenAI 语音
- **安全与可观测**：每条动作前过安全闸门（规则 + 风险 + 确认）；六段计时（观测 / 传输 / 推理 / 派发 / 应用响应 / 反馈）以 JSONL 落本机 `runs/`；`freefall replay runs/` 回放耗时表
- **给其他 Agent 用（MCP）**：`freefall mcp` 暴露 9 个工具（`freefall_observe` / `freefall_run_task` / `freefall_act` / `freefall_decide` / `freefall_point` / `freefall_stop` 等），Claude Code、Codex、Cursor 可借同一安全闸门看屏、派任务、发指令
- **Live mode（preview）**：一个实时多模态模型持续听你、看屏、在说话时就用工具行动；`gemini-live:<model>`（默认）或 `openai-realtime:<model>`

## 怎么部署运行

前置：macOS 14 或更高 + Apple Silicon（Intel 不支持）；从源码构建需 `xcode-select --install` 的命令行工具与 Python 3.11+（或 [uv](https://docs.astral.sh/uv/)）。

```bash
# 路线一：一键脚本（校验 SHA-256 后才安装，无需 sudo）
curl -fsSL https://walidboulanouar.github.io/freefall/install.sh | sh

# 路线二：DMG 下载（首次打开需在 System Settings > 隐私与安全性点 Open Anyway）
# https://github.com/walidboulanouar/freefall/releases/latest/download/Freefall-macOS.dmg

# 路线三：从源码构建（Python brain + Freefall.app 一条命令，无需 Xcode）
git clone https://github.com/walidboulanouar/freefall && cd freefall
make app                 # 频繁重建可用 make app-stable 固定签名，避免权限反复失效
open app/build/Freefall.app
```

只要命令行、不要桌面应用：

```bash
make brain-only                               # 只建 .venv 里的 brain
make demo                                     # 无 Key 的脚本化演示
make doctor                                   # 用大白话列出缺什么、怎么修

# 免 Key 试一下命令行（fake:demo 离线脚本模型）
freefall run --provider fake:demo --decider local --text hi

# 真实模型：规划 + 决策
export OPENROUTER_API_KEY=...
freefall run --dry-run --text "search for Jev in the browser" \
  --provider openrouter:anthropic/claude-haiku-5.5 --decider openai:gpt-6-luna
freefall run --live     --text "search for Jev in the browser" \
  --provider openrouter:anthropic/claude-haiku-5.5 --decider openai:gpt-6-luna
```

接入其他 Agent（MCP / stdio）；必须由你自己先配好 provider 的 Key 环境变量：

```bash
claude mcp add freefall -- freefall mcp
# HTTP 模式（本机 127.0.0.1:8766，必须带 Bearer token）
export FREEFALL_MCP_TOKEN=$(openssl rand -hex 32)
freefall mcp --http 127.0.0.1:8766
```

## 怎么用

1. **首次启动**：onboarding 依次申请四项权限——屏幕录制、辅助功能、麦克风、（必要时）输入监控；可以先用 **Demo** 模型（无 Key、不联网）走一遍 dry run；也可以 `freefall run --provider fake:demo --decider local --text hi`。
2. **自检**：`freefall doctor` 报告权限、能看到的 Key（只看名称不看值）、当前模型与「哪些模型能应答」；`freefall doctor --ping` 会向各提供商发一次短请求（可能产生费用，只测单个模型加 `--ping-spec gemini:<模型>`）。
3. **说话 / 打字**：按住 ⌃Space（多键盘布局的 Mac 默认 ⌃⇧Space）说需求，松手即开始；或在菜单栏弹窗里输入。Esc 两次（一秒内）立即停止并释放按键。
4. **确认模型**：先用 `--dry-run` 或 Dry-run 模式确认计划落点，再开 `--live` 或 Drive 模式；命令行的 `--live` 启动前会要求一次确认，且必须能监听到 Esc 才肯启动。
5. **本地语音**：`freefall run --voice-file hola.wav --stt whisper-local --stt-language es`；等价于应用内 Settings > Voice > "Voice stays on this Mac"（要求本机先跑 whisper.cpp 的 whisper-server，模型不随包附带）。
6. **给应用写规则**：`freefall notes add Mail "Sign emails with 'Best, Sam'"`，仅当该应用处于前台时随请求发送，且不能关闭确认；上限 10 个应用 × 5 条，存于 `~/.freefall/app-notes.json`。
7. **回放与量化**：`freefall replay runs/` 看六段耗时；`freefall bench` 测采集与提供商延迟；`freefall bench live` 对比 Live 与规划循环。

## 注意事项

- **macOS-only 主路线**：macOS 14+、Apple Silicon。Intel Mac 明确不支持；Windows / Linux 只是 preview（Windows MSI 未签名、Linux AppImage）。
- **未用开发者 ID 签名**：首次打开被 Gatekeeper 拦截；升级/重建后屏幕录制等权限可能静默失效，需 `make app-stable` 固定本地签名并重授权限。
- **它真的会动手**：默认 Background 模式只对目标应用生效但不会等你逐条点击；发送、删除、支付与凭据输入会先问，其余不逐条确认。不确定时留在 Dry-run / Guide 或随时 Esc 两次。
- **隐私边界由你选**：默认看整块屏幕并把帧、语音、辅助功能文本发给所选模型供应商；密码字段值永不被读取。要收敛改 Private mode（只选一个应用）或本地模型，此时没有任何遥测。
- **Live mode 是 preview**：持续上传语音与约每秒一帧的屏幕；对 OpenAI Realtime 的实际 API 尚未验证，先在非敏感任务上试。
- **MCP 权限等同本机操作权**：HTTP 模式绑定 127.0.0.1 且需要 bearer token；拿到 token 的客户端可以看屏图并下达动作，按最小范围共享。
- **项目极新**：2026-12-15 创建、两天内冲到 20k star 与 3.7k fork、v0.2.0；路线图列有签名公证、更多 MCP 工具与基准测试，接口和默认值仍可能变。
