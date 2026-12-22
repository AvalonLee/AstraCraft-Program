---
record_type: entry-record
id: dsh-go
name_zh: "DSH Go 口袋 Agent 客户端（Android / iOS / 鸿蒙 / 桌面）"
name_en: "DSH Go — DeepSeek Harness & Coding Agents in Your Pocket"
summary_zh: "DeepSeek Harness 与多 Agent 的社区移动 / 桌面客户端：手机本机运行 DSH，也能经 SSH 或 DSH Remote 遥控电脑；同一界面切换 Claude Code、Codex、Gemini CLI、OpenCode 等 ACP Agent，带 Agent Hive 蜂巢协作、插件市场与 MCP 管理。"
summary_en: "Community client for DeepSeek Harness and other coding agents on Android, iOS, HarmonyOS, Windows and Linux: run DSH on-device or remotely, with Agent Hive, plugins and MCP management."
category: agent-infra
mode: deploy
tags: [ai-agent, deepseek-harness, multi-agent, mcp, codex, claude-code]
languages: [dart, kotlin, javascript, python]
doc_languages: [en, zh]
license: AGPL-3.0
homepage: https://github.com/ccch1mneyyy/dsh-Go
repo: https://github.com/ccch1mneyyy/dsh-Go
tier: standard
metrics:
  stars: 69001
  pushed_at: "2026-12-21T20:59:44Z"
  checked_at: "2026-12-22"
  archived: false
related: [ccch1mneyyy-dsh-tui, deepseek-ai-deepseek-harness, orca, openbot]
aliases: [DSH Go, dsh-go, dshgo, ccch1mneyyy-dsh-go]
added_at: "2026-12-22"
updated_at: "2026-12-22"
risk_notes: "非 DeepSeek 官方产品：ccch1mneyyy（DSH-TUI 作者）的社区客户端，与 DeepSeek 无隶属关系。许可分层：核心 AGPL-3.0，`sdk/` 与 `examples/` 为 MIT；名称、LOGO 与吉祥物不在 AGPL 范围内，发布修改版须换自有品牌并履行 AGPL 源码义务。平台与签名：Android 8.0+（arm64 APK，支持应用内更新）、iOS 15+（`*-ios-unsigned.ipa` 需自签）、HarmonyOS 7.0+ / API 26+（`*-ohos-unsigned.hap` 侧载）、Windows x64（zip，内置 Node 22 与 VC++ 运行时）、Linux x64（AppImage / tar.gz）；iOS 与鸿蒙包明确未签名。数据面：模型请求直连你配置的供应商并按供应商计价；默认开启匿名聚合统计（可在 Settings › Privacy and sharing 关闭，鸿蒙端始终关闭），声明不含提示词、聊天、密钥与文件。手机控制是真实设备权限：可选开启 Android 辅助功能 / Shizuku、iOS CoreDevice / XCTest、鸿蒙系统动作，密码与付款等敏感步骤默认拦截，误操作会影响真实账号与数据。项目 2026-10-25 创建、迭代快（当前 v2.2.0 / 2026-12-20），仓库体积约 1.2 GB；外部 PR 目前关闭，问题走 Issue。"
---

# DSH Go 口袋 Agent 客户端（Android / iOS / 鸿蒙 / 桌面）

> 把 DeepSeek Harness 和其他编码 Agent 装进口袋。上游：[ccch1mneyyy/dsh-Go](https://github.com/ccch1mneyyy/dsh-Go) · 许可证：AGPL-3.0（核心）/ MIT（`sdk/`、`examples/`）

## 这是什么

DSH Go 是 ccch1mneyyy（DSH-TUI 作者）开源的 DeepSeek Harness 社区客户端，覆盖 Android、iOS、HarmonyOS、Windows 与 Linux。手机端本机打包运行 DSH `0.3.0-rc.2`（Android 走 Ubuntu 环境，iOS 走 NodeMobile + 可选 Alpine，鸿蒙走 Node + 可选 Linux），也能连 SSH 或 DSHarness Remote 遥控已有电脑——被控机甚至不必安装 DSH。

- **多 Agent 同一个界面**：原生聊 DSH，也可切到 Claude Code、Codex、Antigravity、Gemini CLI、OpenCode、Qwen Code、Goose、Pi 与自定义 ACP Agent；在 **Model Channels** 填一次 API Key 即可供兼容 Agent 共用
- **本地或远程**：Android / iOS / 鸿蒙内置本地运行时；Windows / Linux 桌面端捆绑 Node 22 与加密局域网网关
- **Agent Hive 蜂巢协作**：把手机、Windows PC、Mac、Linux 服务器上的 Agent 摆到同一张蜂巢地图，平权协作；开房间后可选「Split work」共享任务板拆分任务，或「Think independently」各自独立作答，按席位设权限，命令集中排队审批
- **原生聊天**：运行中可插话或排队；同一会话可在原生 UI 与官方 Web UI 间切换；支持交互卡片、HTML 小应用、语音输入与实时语音通话
- **插件与 MCP**：内置插件市场，飞书 / 企业微信 / 钉钉 / Notion / Linear 连接器，原生 MCP server 管理（支持从 Codex 与 Claude Code 导入）
- **可选手机控制**：Android 辅助功能 / Shizuku、iOS CoreDevice / XCTest、鸿蒙系统动作；密码、付款等敏感步骤默认拦截
- **陪伴与外观**：Live2D Companion Room（记忆留在手机）、Porch 明信片、3D Whale Island，主题 / 宠物与 **Simple mode**（隐藏用不到的模块）
- 另有分享卡片、端到端加密网页回放、兼容 SillyTavern 的 **Tavern**；界面含简体中文、English、日本語、Русский、한국어、Español 6 种语言

## 怎么部署运行

```bash
# Android 8.0+：从 GitHub Releases 取 arm64 APK（支持应用内更新），或走官网下载页
#   https://github.com/ccch1mneyyy/dsh-go/releases/latest
#   https://go.chimneys.ai/download
# iOS 15.0+：下载 *-ios-unsigned.ipa 自签；或 macOS + Xcode 按 app/ios/README.md 从源码构建
# HarmonyOS 7.0+ / API 26+：下载 *-ohos-unsigned.hap 侧载（见 docs/design/harmonyos/first-device.md）

# Windows x64：下载 dsh-go-windows-x64-*.zip，解压后运行（内置 Node 22 与 VC++ 运行时）
# Linux x64：下载 dsh-go-linux-x64-*.AppImage，chmod +x 后直接运行；
#            或解压 tar.gz 后执行 ./dsh_go（可选 ./install-linux.sh 添加入口）

# 源码构建（Android，Linux x86_64 主机）
git clone https://github.com/ccch1mneyyy/dsh-go.git && cd dsh-go
bash tooling/setup-toolchain.sh && source tooling/env.sh
bash runtime/build-runtime.sh arm64-v8a
bash tooling/build-apk.sh -f arm64 --no-companion
```

首次启动可选 **This phone**（本机跑运行时）、**Remote host**（连远端主机）或 **Tavern only**（仅聊天）；后两者不装本地运行时。

## 怎么用

- 手机端：装 APK / 自签 IPA / 侧载 HAP 后打开，首次启动选 **This phone**；在 **Model Channels** 填模型供应商 API Key（或接自有兼容网关），即可对话或切换其他 ACP Agent
- 桌面端：Windows 解压 zip 运行；Linux 用 AppImage 或解压后 `./dsh_go`；首次启动用手机扫界面上的二维码经局域网配对
- 远程主机：会话里切到 SSH 或 DSHarness Remote，填主机信息即可，不改动被控机环境
- 多 Agent 协作：打开 **Agent Hive** 把各端 Agent 加入蜂巢并开房间，按席位分权限
- 不想看的模块：**Settings › Interface › Simple mode** 可隐藏 Companion Room、Tavern、宠物、Whale Island 与社区，不删除数据

## 注意事项

- **非官方客户端**：社区项目，与 DeepSeek 无隶属关系；核心 AGPL-3.0，`sdk/` 与 `examples/` 为 MIT，品牌与吉祥物不在 AGPL 范围内——分发修改版需换自有品牌并履行 AGPL 义务
- **模型流量与费用**：请求直连你配置的供应商，按其价格计费；默认开启匿名聚合统计（不含提示词、聊天、密钥与文件），可在 **Settings › Privacy and sharing** 关闭，鸿蒙端始终关闭
- **平台与签名**：iOS `*-ios-unsigned.ipa` 需自签，鸿蒙 `*-ohos-unsigned.hap` 需开发者签名侧载；Windows 包为 x64 zip，Linux 为 AppImage / tar.gz
- **手机控制是真实权限**：开启后 Agent 可代操作设备；密码 / 付款步骤默认拦截，请保持默认保护，只交给可信任务
- **项目较新且体积大**：2026-10-25 创建，当前 v2.2.0（2026-12-20），更新频繁；仓库约 1.2 GB，外部 PR 目前关闭，问题走 Issue
- **下载渠道**：认准 GitHub Releases 与 `go.chimneys.ai`；任何一键脚本执行前先阅读内容
