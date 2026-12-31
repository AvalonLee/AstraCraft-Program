---
record_type: entry-record
id: agenterm
name_zh: "Agenterm 远程电脑 Agent 协助"
name_en: "Agenterm — Remote Computer Assistance for AI Agents"
summary_zh: "通过 MCP 与轻量 Rust CLI 让 AI Agent 协助操作远程电脑的 Apache-2.0 自托管服务：Agent 发邀请、目标机授权、经 WebSocket 中继终端会话，支持多设备与 P2P 文件传输，无需目标机配 SSH 或第二套模型账号。"
summary_en: "Self-hosted remote assistance for AI agents: an MCP server plus a lightweight Rust CLI that runs and streams terminal tasks on another computer after one authorized connection, with no SSH needed."
category: agent-infra
mode: deploy
tags: [mcp, self-hosted, docker, cli, ai-agent, security]
languages: [go, rust, python]
doc_languages: [en, zh]
license: Apache-2.0
homepage: https://agenterm.net
docs_url: https://github.com/Heming9/agenterm/tree/main/docs
repo: https://github.com/Heming9/agenterm
tier: standard
metrics:
  stars: 109
  pushed_at: "2026-12-29T16:55:38Z"
  checked_at: "2026-12-31"
  archived: false
related: [tailremote]
aliases: [Agenterm, Heming9/agenterm]
added_at: "2026-12-31"
updated_at: "2026-12-31"
risk_notes: "许可：Apache-2.0（可商用，须保留许可与署名声明）。权限与隐私：连接即授予目标电脑当前用户的完整终端权限，只向信任的人授权；Agent、服务端与目标客户端都能看到命令与输出，会话中不要传输密码或机密，断开无法撤销已完成操作；安装器与下载会做 SHA-256 校验。托管服务：README 明示管理访问当前无需认证、按邀请创建者 IP 限制在线设备数，敏感场景应自托管。自托管：Compose 必须提供 .env 中的 AGENTERM_PUBLIC_URL 与 .secrets/management-key 文件，否则起不来；默认绑定 127.0.0.1:8080，容器 read_only + cap_drop ALL；重启或重建容器会断开设备并清空内存会话；公开部署须用反向代理终止 TLS 并转发 WebSocket。客户端：临时连接空闲 5 分钟断开（执行命令期间不计时），持久连接保留缓存凭据直到主动断开；Linux CLI 基于 Ubuntu 24.04 构建，需要兼容 glibc 与 OpenSSL；Windows 仅支持简单交互输入，全屏终端程序可能不可用。维护状态：2026-10-30 创建，当前 v0.22.8（2026-12-29），所有 Release 均标预发布，2 位贡献者；投稿人仅核验了托管端点可返回工具列表，未跑完整远程会话；本条目尚未做端到端实测。"
---

# Agenterm 远程电脑 Agent 协助

> 通过一条授权命令，让 AI Agent 经 MCP 协助操作远程电脑终端。上游：[Heming9/agenterm](https://github.com/Heming9/agenterm) · 许可证：Apache-2.0 · 托管服务：[agenterm.net](https://agenterm.net)

## 这是什么

Agenterm 是面向 AI Agent 的开源远程协助工具（服务端 Go + 目标机 Rust CLI，另有 Python 构建脚本与嵌入式组件），由 Heming9 维护。它要解决的是「Agent 想帮另一台电脑排障，但那台电脑没有 SSH，也没配置 Agent 与模型账号」：Agent 通过 MCP（Streamable HTTP）连接 Agenterm 服务端并创建邀请；目标电脑的用户打开邀请短链或运行连接命令，启动约 1 MB 的 Rust CLI 并核对授权；授权后目标机主动外连服务端，服务端经 WebSocket 在 Agent 与目标机 shell 之间中继命令与输出。目标端支持 macOS / Linux / Windows，可选 P2P 文件传输（服务端只做信令），官方另提供托管服务 `https://agenterm.net/mcp`。它提供的是**终端协助**，不是远程桌面。

## 怎么部署运行

```bash
# 路线一：Docker Compose 自托管（Linux / macOS，需 Docker、Docker Compose 与 OpenSSL）
git clone https://github.com/Heming9/agenterm.git
cd agenterm
install -m 600 .env.example .env        # 必填：把 AGENTERM_PUBLIC_URL 改为 Agent 与目标电脑都能访问的地址
install -d -m 700 .secrets
(umask 077 && openssl rand -hex 24 > .secrets/management-key)
chmod 444 .secrets/management-key
docker compose up -d --build
docker compose logs -f server            # 日志会打印 MCP URL；管理密钥即 .secrets/management-key 的内容
curl -f http://127.0.0.1:8080/healthz    # 健康检查

# 路线二：直接运行发布二进制（在 GitHub Releases 下载对应平台的 agenterm-server）
# chmod +x agenterm-server && ./agenterm-server -listen 0.0.0.0:8080 -public-url http://SERVER_IP:8080
# 首次启动会在终端显示 MCP URL 与管理密钥；单设备邀请短链需加 -enable-short-code

# 路线三：systemd 常驻（Linux），步骤见上游 docs/deployment.md
```

Compose 部署默认监听 `127.0.0.1:8080`，由宿主机反向代理终止 TLS（需同时转发 HTTP 与 WebSocket 并保留前缀）；在同一可信局域网直连可把 `.env` 的 `AGENTERM_BIND_ADDRESS` 改为 `0.0.0.0`。健康检查在容器启动后的 90 秒内处于 `start_period`，期间未通过属正常现象。

## 怎么用

1. **把 MCP 接入 Agent**：自托管使用日志打印的 MCP 地址，并把管理密钥作为 HTTP Bearer 凭据；托管服务可直接添加 `https://agenterm.net/mcp`：

```bash
codex mcp add agenterm --url https://agenterm.net/mcp
claude mcp add --transport http --scope user agenterm https://agenterm.net/mcp
```

2. **让 Agent 发邀请**：告诉 Agent 要协助哪台电脑，让它创建邀请；把邀请短链（形如 `https://agenterm.net/c/xxxxxx`）或目标系统对应的连接命令私下发给对方，不要连管理密钥一起发。
3. **目标机授权**：对方打开链接，按页面指引运行或下载 Rust CLI，核对服务地址后在 CLI 中批准临时或持久连接；对方可随时查看命令与输出，并按 `Ctrl+C` 断开。
4. **执行与收尾**：保持 Agent 对话活跃（设备上线不会唤醒已结束的会话），直接交代任务；需要传文件时让 Agent 调用 `p2p_transfer_start` 发起点对点传输（一次一个文件）；结束后关闭或断开客户端。完整工具列表见上游 `docs/mcp-tools.zh-CN.md`。

## 注意事项

- **许可**：Apache-2.0，可商用，再分发须保留许可与署名声明。
- **权限与隐私**：连接即授予目标机当前用户的完整终端权限，只对信任的人授权；Agent、服务端与目标客户端都能看到命令与输出，勿在会话中暴露密码与密钥；断开无法撤销已执行的操作。
- **托管服务**：README 明示管理访问当前无需认证、按邀请创建者 IP 限制在线设备数；试用或敏感环境建议自托管并置于 TLS 之后。
- **自托管细节**：Compose 必须提供 `AGENTERM_PUBLIC_URL` 与 `.secrets/management-key` 文件，否则起不来；默认绑定 `127.0.0.1:8080`，容器 `read_only` + `cap_drop: ALL`；重启或重建容器会断连并清空内存会话。
- **客户端行为**：临时连接空闲 5 分钟断开（执行命令期间不计时），持久连接保留缓存凭据直到主动断开；断线后 10 分钟内可用恢复凭据重连且不重放命令；Windows 仅支持简单交互输入，全屏终端程序可能不可用；Linux CLI 需兼容 glibc 与 OpenSSL（Ubuntu 24.04 构建）。
- **版本与维护**：2026-10-30 创建，当前 v0.22.8（2026-12-29），所有 Release 均标为预发布；2 位贡献者；投稿人仅核验了托管端点能返回工具列表，未跑完整远程会话；本条目也尚未做端到端实测。
