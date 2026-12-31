---
record_type: entry-record
id: openbot
name_zh: "OpenBot 本地优先多 Agent 桌面工作台"
name_en: "OpenBot — Local-first Multi-Agent Desktop Workspace"
summary_zh: "本地优先的多 Agent 桌面工作台：每个 Agent 独立工作区与持久会话，经 ACP 接管 Codex、Claude Code、Grok、OpenCode、Gemini、Cursor、Kimi 等 CLI；带 FIFO 队列、Agent 间消息、共享频道、内嵌浏览器与 Computer Use，另有 Linux 服务器、Docker 与 Nix 部署形态。"
summary_en: "Local-first desktop workspace for AI teammates: per-agent workspaces and sessions across Codex, Claude Code, Grok and more via ACP, with queues, agent-to-agent messaging and self-hosted server mode."
category: agent-infra
mode: deploy
tags: [ai-agent, multi-agent, codex, claude-code, self-hosted, docker]
languages: [typescript, shell]
doc_languages: [en]
license: PolyForm-Noncommercial-1.0.0
homepage: https://openbot.run/
repo: https://github.com/openbot-hub/openbot
tier: standard
metrics:
  stars: 20767
  pushed_at: "2026-12-31T14:03:03Z"
  checked_at: "2026-12-31"
  archived: false
related: [openmausbot, pilotdeck, orca]
aliases: [OpenBot, openbot-run, nightly-labs-openbot]
added_at: "2026-12-03"
updated_at: "2026-12-31"
risk_notes: "PolyForm Noncommercial 1.0.0：仅允许非商业用途，商用须另行取得授权，不属于 OSI 开源许可。Agent 默认以 danger-full-access + approvalPolicy: never 运行：首次启动同意后即可读写文件、执行命令、联网并控制内嵌浏览器，不再逐操作确认——只交给它可信任务并保留备份。本地优先不等于离线：内容会发给你选的模型供应商；可选账号（邮箱验证码，Cloudflare Workers + D1）、iPhone App、浏览器端与付费托管服务器属官方云服务，生产构建带自托管 OpenPanel 产品分析。Linux 在 Ubuntu 23.10+ / Debian 13 需先安装 AppArmor profile，且不要用 --no-sandbox 启动；Windows 新版安装包有签名、旧版本未签名。项目 2026-08 创建、v0.82 每日发版，界面与功能迭代快。"
---

# OpenBot 本地优先多 Agent 桌面工作台

> 每个 Agent 独立工作区，像指挥一队 AI 同事一样派活。上游：[openbot-hub/openbot](https://github.com/openbot-hub/openbot) · 许可证：PolyForm Noncommercial 1.0.0 · 官网：[openbot.run](https://openbot.run/)

## 这是什么

OpenBot 是面向「持久 AI 队友」的本地优先桌面工作台（Electron + SolidJS）：把本机已登录的 Codex（App Server）、Claude Code、Grok CLI、OpenCode、Gemini（Antigravity CLI）、Cursor、Cline、Kimi、Devin、GitHub Copilot、Mistral Vibe、Hermes Agent 等接入同一个应用（新供应商经 ACP 接入，也支持自定义 OpenAI 兼容端点与 ACP Agent），每个 Agent 拥有独立工作区、会话与配置，像聊天软件一样并排管理一队 Agent。

- **多 Agent 协作**：FIFO 消息队列（暂停 / 恢复 / 取消，崩溃安全持久化）、Agent 间消息 / 回复 / 反应 / 文件传输、带任务归属与显式委派的共享频道；每个 Agent 单独配置模型、推理强度、通知、浏览器与面板布局
- **持久会话与上下文治理**：会话建立在各供应商 CLI 的真实 session 之上；按 Agent 监控上下文用量，在长对话耗尽模型窗口前自动压缩
- **浏览器与桌面控制**：常驻内嵌浏览器供 Agent 打开、检查并操作页面；可选 Computer Use 驱动（cua-driver，随 release 分发）让 Agent 看并操作桌面，macOS / Windows / Linux 可用
- **团队与远程**：可把一台机器注册为团队服务器，成员从桌面端、iPhone App 或浏览器端（`openbot.run/app`）接入；也支持把 OpenBot 跑成 Ubuntu 常驻服务器（systemd）、Docker 容器或 Nix 包，笔记本合盖后任务继续
- **技能库与 Marketplace**：Agent 可把可复用流程沉淀为本地 Skill（`SKILL.md`，带版本管理与已装副本保护），Marketplace 浏览团队技能与 Agent；支持从 Grok Bot 一键导入 Agent

项目 2026-08 创建，几乎每日发版，当前 v0.82.0（2026-12-02）；文档为英文。

## 怎么部署运行

三种形态按需选择：桌面安装包（日常使用）、Linux 常驻服务器（远程 / 团队）、Docker 容器；另有 Nix。

```bash
# 1) 桌面端安装包（macOS 13+ Apple silicon/Intel、Windows 10+ x64、Linux x64/arm64 AppImage）
#    下载：https://github.com/openbot-hub/openbot/releases/latest
#    macOS 拖入 Applications；Windows 运行 OpenBot-*-x64.exe；
#    Linux：chmod +x OpenBot-*.AppImage && ./OpenBot-*.AppImage（无需 libfuse2）

# 2) Linux 常驻服务器（Ubuntu 24.04 / 26.04 + systemd；脚本先审阅再执行）
curl -fsSL https://raw.githubusercontent.com/openbot-hub/openbot/main/scripts/install-server.sh | sudo bash
sudo openbot login        # 邮箱验证码登录；之后可从桌面 / iPhone / openbot.run/app 接入

# 3) Docker（linux/amd64 与 linux/arm64）
curl -fsSLO https://raw.githubusercontent.com/openbot-hub/openbot/main/docker/seccomp.json
docker run -d --name openbot --restart unless-stopped \
  --security-opt seccomp=seccomp.json --security-opt no-new-privileges:true \
  --shm-size 1g --stop-timeout 60 -v openbot-data:/data \
  ghcr.io/openbot-hub/openbot:latest
docker exec -it openbot openbot login

# 4) Nix（可选；需允许 unfree）
nix profile install github:openbot-hub/openbot
```

首次启动走 onboarding：可让 OpenBot 代下载并固定各供应商 CLI，也可使用本机已装 CLI（`OPENBOT_*_PATH` 可指定路径）；会自动探测 Ollama / LM Studio 等本地模型服务。macOS / Linux 上 Google（Gemini）登录需桌面浏览器，无桌面的服务器无法完成该登录。开发构建需 Bun 1.4.2 + Node 24。

## 怎么用

1. 新建 Agent：写名字、指令与头像，选供应商与模型；OpenBot 会为它准备独立工作区与持久会话。
2. 像聊天软件一样派活：连续发多条消息会进队列，可暂停 / 恢复 / 取消；Agent 之间可互发消息、传文件，或在共享频道里带任务归属地协作。
3. 让它动浏览器 / 桌面：内嵌浏览器供它打开页面、检查并操作；需要系统级操作时开 Computer Use。
4. 沉淀技能：让 Agent 把工作流写成 `SKILL.md` 存入本地技能库；其他 Agent 在 Settings → Skills → Local skills 里添加。
5. 常驻与团队：Linux 服务器模式配合 `openbot` CLI 与团队服务器，从手机或浏览器端随时介入；也可从 Grok Bot 导入现成 Agent。

## 注意事项

- **上游组织迁移**：原仓库 `nightly-labs/openbot` 已迁移至组织 `openbot-hub/openbot`（GitHub 旧链接跳转，GHCR 镜像与 raw 安装脚本地址均已更新为 `openbot-hub`）。
- **非商业许可**：PolyForm Noncommercial 1.0.0 仅允许非商业用途，商用部署或对外提供服务前先取得授权。
- **全权 Agent**：默认 `danger-full-access` + `approvalPolicy: never`，首次启动同意后 Agent 可读写文件、执行命令、联网、控制浏览器而不再逐操作确认；只跑可信任务、保留备份，团队服务器场景先划清成员与 Bot 的权限边界。
- **本地优先但会联网**：对话与附件留在本机，但内容会发给你选的模型供应商；可选账号、iPhone App、浏览器端与付费托管服务器属官方云服务（账号 API 跑在 Cloudflare Workers + D1），生产构建带自托管 OpenPanel 产品分析。
- **平台细节**：Ubuntu 23.10+ / Debian 13 需先安装 AppArmor profile（`build/linux/openbot.apparmor`），不要用 `--no-sandbox` 启动；Windows 新版安装包有签名、旧版本未签名，SmartScreen 可能提示。
- **迭代节奏**：2026-08 创建、v0.82 几乎每日发版，功能与目录结构变化快，升级前看 release 说明。
