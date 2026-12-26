---
record_type: entry-record
id: agent-hud
name_zh: "Agent HUD 多 Agent 统一工作台与屏幕 HUD"
name_en: "Agent HUD — One Workbench for Your AI Agents"
summary_zh: "Apache-2.0 开源的多 Agent 统一工作台：Tauri 2 桌面 HUD + 本机浏览器工作台，把 Claude Code、Codex、DeepSeek Harness、Cursor、OpenCode、WorkBuddy 等 28 个编码 Agent 的额度、Token、会话、审批与回复集中一处，可直接批准请求、一键回到会话，并经内置 MCP 让 Agent 互发消息。"
summary_en: "Apache-2.0 Tauri 2 desktop HUD and local browser workbench for 28 coding agents: quotas, tokens, sessions, approvals and replies in one place, plus built-in MCP messaging."
category: agent-infra
mode: deploy
tags: [ai-agent, claude-code, codex, mcp, self-hosted]
languages: [rust, typescript]
doc_languages: [zh, en]
license: Apache-2.0
homepage: https://agenthud.app
repo: https://github.com/jazzenchen/agent-hud-open
docs_url: https://github.com/jazzenchen/agent-hud-open/tree/main/docs
tier: standard
metrics:
  stars: 1734
  pushed_at: "2026-12-23T19:24:11Z"
  checked_at: "2026-12-24"
  archived: false
related: [paperclip, openworker, orca, dsh-go, pilotdeck]
aliases: [Agent HUD, agent-hud-open, agenthud, agent-hud-native-open]
added_at: "2026-12-24"
updated_at: "2026-12-24"
risk_notes: "许可：主体 Apache-2.0（可商用），但界面组件、各家 Agent 的供应商标识与 Clawd 像素形象保留各自声明，见 `docs/third-party.md`；仓库只开源桌面端，iPhone / Apple Watch App 走 App Store，Agent HUD Remote 为订阅功能。数据与网络：官方称从源码构建的版本不上传任何数据，使用记录存本机 SQLite；配额 / 余额使用各家 Agent 既有登录态或你自己填入的 API Key（存于本机仅当前用户可读的文件）；Release 版可把配对手机 / 手表所需数据经本机局域网 HTTPS（自签证书 + 配对时固定证书指纹）或经你自己的 iCloud（端到端加密，密钥在 iCloud Keychain）同步；Live Activities 经官方中继转发到 Apple 推送，中继只保留转发所需内容、不含账号身份，30 天无心跳即删除。本机共享默认关闭，需在 Settings → Local Network 手动打开，配对邀请 5 分钟过期且一次性，打开后在局域网监听端口。客户端 Hook：开启后会把调用 Agent HUD 的命令写入各 Agent 自己的设置（如 `~/.claude/settings.json`、`~/.codex/hooks.json`），关闭即移除；从源码构建默认不装 Hook、也不把 MCP 工具写入 Agent，需要自行在 `main.rs` 指定 `canonical_executable` 并把构建产物固定到 `target/` 之外的目录，且只保留一份安装 Hook 的副本，否则多个副本会互相改写设置（Codex 会因 hook 变更而跳过直到重新信任）。权限与能力：HUD 与浏览器工作台可直接批准 / 拒绝工具调用、回答问题、回复与发起新会话，等于把 Agent 的审批入口暴露在屏幕上与局域网浏览器中，共享给局域网或配对手机前确认网络与设备可信；Agent 消息只传 Agent 写出的文字，不传整个会话。Antigravity：审批 / 提问 / 回复等属 Opt-in，默认关闭；推荐路由 `agy` 命令行（Google 条款允许），但在 1.5.17+ 存在新启动的 `agy` 抢占其他 `agy` 会话的已知缺陷；不要选 Antigravity 本地 Language Server 路由——Google 表态第三方不应调用该内部接口且可能导致账号被停用（可申诉）。平台与构建：macOS 14+ 为主发布（签名公证、自动更新）；Windows x64 安装器未做发布者签名、SmartScreen 会告警且需手动更新，Windows / Linux 多数能力上游标注 Not verified；Linux 为未签名测试构建（AppImage / deb，手动更新，Wayland 需 wlr-layer-shell），WSL 可映射安卓 / 局域网使用经 WSL2 网络。源码构建需 Node.js 24+、pnpm、Rust 1.90+ 与 Tauri 2 系统依赖；macOS 构建依赖一个打过补丁的 Tao 公开 fork（Cargo 首次构建从 GitHub 拉取）；产物仅供当前系统；示例数据用 `--demo` 启动。功能状态：项目 2026-10-22 创建、迭代很快（当前 v0.7.16 / 2026-12-22），部分 Agent 的能力为 Limited（仅在一轮结束时才收消息、空闲会话收不到），各 Agent 能力矩阵以 README 为准。"
---

# Agent HUD 多 Agent 统一工作台与屏幕 HUD

> 把电脑上的 Claude Code、Codex、DeepSeek Harness 等 Agent 收进同一个工作台：屏幕边缘的 HUD + 本机浏览器 + iPhone / Apple Watch。上游：[jazzenchen/agent-hud-open](https://github.com/jazzenchen/agent-hud-open) · 许可证：Apache-2.0 · 官网：[agenthud.app](https://agenthud.app) · [文档](https://github.com/jazzenchen/agent-hud-open/tree/main/docs)

## 这是什么

Agent HUD（`agenthud.app`，仓库 `jazzenchen/agent-hud-open`）是 2026-10-22 创建的 Tauri 2 桌面应用：Rust 核心 + React 界面，各平台一层薄原生壳。它自己不训练模型、不做 Agent 框架，而是把你本机已经装好并登录的编码 Agent 汇到一处——看谁在忙、谁在等你，直接批准请求，接着聊下一轮。

- **支持的 Agent**：共 28 个。全部显示 Token 与会话；Claude Code、Codex、Antigravity、DeepSeek Harness 四项做全（额度 / 余额、实时状态、审批、提问、回复、一键回到会话、Agent 间消息，Antigravity 多项为 Opt-in）；其余覆盖 Cursor、Grok CLI / Grok Bot、GitHub Copilot CLI、OpenCode、Kilo Code、MiMo Code、Kimi、Pi、Oh My Pi、OpenClaw、Hermes Agent、Factory Droid、TRAE、Qoder、ZCode、CodeBuddy、WorkBuddy、Qwen Code、Devin、Cline、Roo Code、Goose、Alma 等，能力各有差异（额度、通知、Hook 支持各不相同），以 README 矩阵为准。另有 GLM Coding Plan、OpenCode Go、MiniMax、Volcengine Ark 套餐额度。
- **屏幕上的 HUD**：刘海形态（MacBook 刘海或模拟条）与任意屏幕边缘的简约形态。光晕按每个 Agent 用量最高的额度变色（<70% 绿、≥70% 黄、≥90% 红）；悬停展开额度 / 重置时间 / 余额 / 过去 24 小时 Token / 会话；点击切换为消耗速率与额度预测；工具调用审批、提问、回复提醒与「回到会话」都能在 HUD 上直接处理（跳回终端 pane 需 iTerm2）。
- **本机浏览器工作台**：Release 版由本机自己的地址提供页面，同一网络里的手机、平板、另一台电脑都能打开。左侧按项目分组列出所有会话与等待数，中间是完整会话（拒绝 / 允许按钮、模型与思考强度选择、回复框），右侧时间线展示各轮与跨 Agent 分支、每个文件改了什么。
- **Token 统计**：按今天 / 7 / 30 / 90 天 / 一年看 Token 与按 API 标价估算的费用、各套餐值不值、Agent 与模型占比、会话与子 Agent Token、上下文填充与缓存命中；数据只留本机。
- **Agent 互相发消息**：内置 MCP server，让 Claude Code 请 Codex 会话评审一次改动并拿回结果，或把任务派给新会话；只传 Agent 写出的文字，不传整段会话。
- **手机与手表**：iPhone / Apple Watch 在同一网络下免费查看额度、余额、Token 统计与会话；Agent HUD Remote 经你自己的 iCloud 解锁对话、消息、工具调用、提问、语音笔记开新会话、提醒与 Live Activities，属 App Store 订阅功能。
- **轻量**：Tauri 2 实现，上游在 macOS 实测空闲约 1 核的 7% CPU、约 240 MB 内存、8 小时约 0.1 Wh。

## 怎么部署运行

```bash
# 路线一：Mac 主发布（macOS 14+，Apple Silicon 或 Intel；签名公证、自动更新）
brew install --cask jazzenchen/tap/agent-hud

# 路线二：跨平台安装器（macOS / Windows x64 / Linux x86_64，需 Node.js）
npx @agenthud/install

# 路线三：直接下发行版
#   https://agenthud.app/mac 或 GitHub Releases（当前 v0.7.16）
#   macOS：Agent-HUD-0.7.16-arm64.dmg / x86_64.dmg
#   Windows：Agent-HUD-0.7.16-windows-x86_64-unsigned-setup.exe（未签名，SmartScreen 会告警，手动更新）
#   Linux：AppImage / .deb（未签名测试构建，手动更新）

# 路线四：从源码构建（只构建当前系统；需 Node.js 24+、pnpm、Rust 1.90+、Tauri 2 系统依赖）
git clone https://github.com/jazzenchen/agent-hud-open.git
cd agent-hud-open
pnpm install
pnpm run check
pnpm run build:macos    # Windows 用 build:windows，Linux 用 build:linux；产物在 target/release/bundle

# 开发模式：浏览器打开 http://127.0.0.1:1420 跑实时数据
pnpm run engine:build
pnpm run dev
```

## 怎么用

1. **先装好并登录要跟踪的 Agent**：Agent HUD 会自己发现它们，不需要逐个配置；首次打开后在 Settings → Agents 里选择启用的 Agent 与各 Agent 的可选项（Antigravity 路由优先选 `agy`，DeepSeek Harness 的审批 / 提问需装 Agent HUD 插件，Copilot 的审批与额度需在设置里单独打开，Qoder / WorkBuddy / TRAE 的额度要在 Agent HUD 窗口内登录供应商站点后显示）。
2. **开启客户端 Hook**：在 Settings 中安装各 Agent 的 Hook（写入该 Agent 自己的设置），之后工具调用审批、提问与多数回复才会出现在 HUD 和浏览器里；关闭即从设置中移除。
3. **看屏幕边缘与工作台**：HUD 停在刘海或屏幕边缘，悬停看额度与最近 24 小时 Token，点击看消耗速率；需要处理时直接在 HUD 上允许 / 拒绝，或点「回到会话」；离开座位后在浏览器地址打开同一台电脑提供的工作台继续对话、看计划与文件改动。
4. **看用量**：打开 Statistics 窗口，按时间、Agent、模型、会话查看 Token、缓存命中、API 标价估算成本与套餐回本情况。
5. **让 Agent 互发消息**：保存 Agent HUD 的 MCP 工具到各 Agent 后，在 Claude Code 里让它给某个 Codex 会话发消息评审改动或把任务派给新会话；开发时可用 `pnpm --silent run mcp` 以 stdio 运行 MCP server。
6. **配手机 / 手表**：同一网络下在 Settings → Local Network 打开「Share with paired phones」，用「Pair a device」生成二维码或 `agenthud://pair?...` 邀请（5 分钟内有效、仅一次）；需要离家访问时在 iPhone / Apple Watch 上使用 Agent HUD Remote（订阅）。
7. **源码构建试用**：构建产物可在启动时带 `--demo` 以示例数据试用界面（不接真实 Agent）。

## 注意事项

- **许可**：主体 Apache-2.0，可商用；界面组件、供应商标识与 Clawd 像素形象保留各自声明（见 `docs/third-party.md`）。iPhone / Apple Watch App 为 App Store 分发，Remote 功能为订阅制。
- **数据在哪**：官方称从源码构建的版本不上传数据；会话、用量历史、你填入的 API Key 与供应商登录态存在本机（SQLite / 仅当前用户可读的文件）；Release 版会向已配对手机同步（局域网 HTTPS 自签证书 + 证书指纹固定），Remote 经你自己的 iCloud 端到端加密，Live Activities 经官方中继转发到 Apple 推送（中继只保留转发所需数据、无账号身份、30 天无心跳删除）。
- **局域网暴露面**：本机共享默认关闭，需手动开启；开启后局域网设备可凭配对令牌查看会话并可发起审批，仅在可信网络使用，用完在设置里撤销已配对设备。
- **Hook 与多副本**：Hook 会改写各 Agent 的设置文件；从源码构建默认不装 Hook 也不写 MCP 工具，需按 `docs/build-from-source.md` 在 `main.rs` 指定 `canonical_executable` 并复制到 `target/` 外的固定目录，且只保留一份装 Hook 的副本，否则副本间互相改写路径、Codex 会跳过其 Hook 直到重新信任。
- **Antigravity 的已知问题**：审批 / 提问 / 回复等为 Opt-in 且默认关闭；`agy` 路由在 1.5.17+ 存在新启动的 `agy` 接管其他 `agy` 会话的缺陷（上游已复现，无外部规避法，建议无其他 Antigravity CLI 会话在跑时再用）；不要启用 Antigravity 本地 Language Server 路由（Google 称第三方不应调用，可能停用账号）。
- **平台差异**：macOS 14+ 为主发布且自动更新；Windows x64 安装器未做发布者签名、SmartScreen 告警、手动更新，且多数能力上游标为 Not verified（无 Claude 桌面端登录态额度）；Linux 为未签名测试构建、手动更新（Wayland 需 wlr-layer-shell，X11 摆放依赖窗口管理器）。源码构建依赖打过补丁的 Tao fork，需 Node.js 24+、pnpm、Rust 1.90+、Tauri 2 依赖。
- **能力边界**：28 个 Agent 能力不一致，部分为 Limited（只在一轮结束时收消息、空闲会话收不到）；Codex CLI 审批需在 Codex 内信任其 Hook；跳回终端 pane 需 iTerm2；DeepSeek Harness 在 Windows 的一键返回只前置桌面端窗口而非具体会话；Cursor 只能打开云端会话的对话、本地会话的文件夹。
- **性能数字为上游自测**：7% CPU / 240 MB / 0.1 Wh 为 macOS Release 版空闲实测口径（见 `docs/performance.md`），其他平台与繁忙场景会不同。
- **迭代节奏**：2026-10-22 创建、当前 v0.7.16（2026-12-22），周更节奏，功能与界面变化快；示例数据可用 `--demo` 启动。
