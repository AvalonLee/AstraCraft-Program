---
record_type: entry-record
id: tailremote
name_zh: "TailRemote 0.5 MB 原生远程桌面（Tailscale / 局域网）"
name_en: "TailRemote — 0.5 MB Native Remote Desktop over Tailscale & LAN"
summary_zh: "以约 0.5 MB 原生宿主替代上百 MB 的 Electron 远程桌面：macOS / Windows / Linux Wayland 采集并硬件编码 HEVC，经 WebRTC P2P 走 Tailscale 或局域网，任意浏览器打开链接或扫码即可最高 120fps 操控；自带虚拟显示器与远程解锁。"
summary_en: "A ~0.5 MB native remote-desktop host for macOS, Windows and Linux Wayland: hardware HEVC over P2P WebRTC across Tailscale or LAN, viewed from any browser at up to 120fps, with virtual displays."
category: ops-automation
mode: deploy
tags: [self-hosted, remote-desktop, webrtc, tailscale, p2p, cli]
languages: [c, c++, swift, python]
doc_languages: [en, zh]
license: AGPL-3.0
homepage: https://tailremote.com
repo: https://github.com/LewisOrton/tailremote
tier: standard
scope: ecosystem
ecosystem_group: desktop-system
metrics:
  stars: 20789
  pushed_at: "2026-12-31T10:38:18Z"
  checked_at: "2026-12-31"
  archived: false
related: [argus, arke]
aliases: [TailRemote, tailremote, LewisOrton-tailremote]
added_at: "2026-12-22"
updated_at: "2027-01-01"
risk_notes: "AGPL-3.0：个人与内部使用无额外义务，修改后向他人提供网络服务须开源修改版；项目为 opinionated 开源（外部 PR 自动关闭，问题走 Issue）。远程控制属高危能力：被控端一旦启动，访问到 7443 端口且持有 Tailnet 访问权的设备即可操控桌面，务必用 Tailscale ACL / 防火墙限制来源；受限 ACL 下需同时放行 `tcp:7443`（Web UI）与临时 UDP（WebRTC 媒体），否则 ICE 会卡在 checking。macOS 13+ 仅 Apple Silicon（Intel 不支持），首次使用必须授予「屏幕录制」与「辅助功能」；Windows 10/11 x64；Linux 仅 Wayland（Arch x86_64、Ubuntu / Debian amd64 / arm64，完整矩阵见 `linux/README.md`）。Virtual display / 远程解锁依赖本机后台 helper（Linux 另需虚拟显示支持），能绕过锁屏与 UAC 提示，仅在可信设备上启用。体积、延迟与吞吐对比（如 TailRTC vs libwebrtc、TailHTTP vs 第三方库）均为上游自测并托管在自有基准仓库，需按自己的网络与设备复测；项目 2026-12-02 创建、当前 v2.4.0（2026-12-21），更新频繁。"
---

# TailRemote 0.5 MB 原生远程桌面（Tailscale / 局域网）

> 约 0.5 MB 的原生宿主 + 任意浏览器观看，P2P WebRTC 最高 120fps。上游：[LewisOrton/tailremote](https://github.com/LewisOrton/tailremote) · 许可证：AGPL-3.0 · 官网：[tailremote.com](https://tailremote.com) · [文档](https://tailremote.com/docs)

## 这是什么

TailRemote 是 Lewis Orton 开源的远程桌面宿主：放弃 Electron 与云端中转，用约 0.5 MB 的原生程序在被控机做屏幕采集与硬件 HEVC 编码，经自研纯 C 的 `TailRTC`（精简 WebRTC 栈）通过 Tailscale WireGuard 隧道或局域网 P2P 直连，观看端只需任意浏览器打开链接或扫二维码。

- **零框架原生宿主**：macOS 用 AppKit + ScreenCaptureKit + VideoToolbox；Windows 用 Win32 / Direct2D / DXGI + NVENC / AMF / QuickSync；Linux（Wayland）用 C11 + PipeWire + VA-API；无 WebView、无 FFmpeg、不捆绑运行时 DLL
- **体积取向**：macOS `.dmg` 约 0.57 MB、Windows 安装器约 0.53 MB、Linux 包约 0.30 MB；自研 `TailHTTP` / `TailOpus` 取代第三方 HTTP 与音频库，上游以 500 KB 为发布包上限跟踪
- **性能对比（上游自测）**：与 Google `libwebrtc` 对比，1440p120 HEVC 稳态 p99 11.7 ms（对比 87.3 ms）、4K60 p99 23.9 ms（151.2 ms）、3% 丢包 + 80 ms RTT 下 39.6 fps（4.8 fps）
- **虚拟显示器与远程解锁**：macOS / Windows / Linux 可建 HiDPI 虚拟显示器；Windows 提供一键签名的虚拟显示驱动；可选本地后台 helper 用于远程解锁锁屏与应答 UAC
- **桌面与触屏**：浏览器内以无边框窗口运行；手机 / 平板提供本地光标、悬浮触控、单手握持拖动、修饰键适配、Maxxing / Data Saver 码率模式与拖拽文件传输
- **原生 App 与 CLI**：iPad、Android、桌面与 Steam Deck（Steam）有原生客户端；`tailremote` CLI 提供纯文本输出，供人类与 Agent 使用（官方另发布 `SKILL.md`）

## 怎么部署运行

```bash
# 路线一：交给 Agent 安装（读取官方 SKILL.md 后在本机安装）
#   Read https://tailremote.com/SKILL.md and install TailRemote on this machine.

# 路线二：macOS 13+（Apple Silicon）下载 dmg（约 0.57 MB）
curl -fL -o TailRemote-arm64.dmg https://github.com/LewisOrton/tailremote/releases/latest/download/TailRemote-arm64.dmg
open TailRemote-arm64.dmg          # 将 TailRemote.app 拖入 /Applications，再授予“屏幕录制”与“辅助功能”

# 路线三：Windows 10/11 x64 单文件安装器（约 0.53 MB）
curl -fL -o TailRemote-windows-x64-setup.exe https://github.com/LewisOrton/tailremote/releases/latest/download/TailRemote-windows-x64-setup.exe
# 运行安装器；另有便携 zip（TailRemote-windows-x64.zip）

# 路线四：Linux（Wayland）从 Releases 取 Arch .pkg.tar.zst 或 Ubuntu/Debian .deb 安装后启用服务
systemctl --user enable --now tailremote-host.service

# 启动 / 查看状态（macOS、Windows、Linux）
tailremote start        # Linux 用：tailremote up
tailremote status       # 输出 URL、显示器、权限、活动会话与对端
```

## 怎么用

- 在被控端安装宿主：macOS 拖入 `/Applications` 并授予屏幕录制 / 辅助功能；Windows 运行单文件安装器；Linux 安装包后启用 `tailremote-host.service`
- 在 Tailscale Admin Console 打开 **HTTPS Certificates**；或切到 **LAN / VPN** 模式接入 Headscale、NetBird、ZeroTier 或自定义 WireGuard
- 观看端在任意浏览器打开 `https://<machine>.ts.net:7443`，或扫宿主界面二维码；iPad / Android / 桌面也可装原生 App
- CLI 常用：`tailremote start`、`tailremote status`、`tailremote display add --width 1920 --height 1080 --hidpi`、`tailremote wake <peer|mac>`、`tailremote stop`（Linux 分别用 `up` 与 `systemctl --user stop tailremote-host.service`）
- 交给 Agent：让它读取 `https://tailremote.com/SKILL.md`，按说明完成安装与启动

## 注意事项

- **许可**：AGPL-3.0；修改后对外提供网络服务须开源修改版。外部 PR 自动关闭，缺陷与需求走 Issue
- **网络前提**：Tailscale 模式下观看端也必须能访问该 Tailnet；受限 ACL / 防火墙需放行 `tcp:7443` 与临时 UDP（WebRTC），否则 ICE 停在 checking
- **访问面即操控权**：能访问 7443 的 Tailnet 设备即可操控桌面；请用 ACL 限制来源，并保持系统锁屏与账号口令
- **平台**：macOS 13+ 仅 Apple Silicon；Windows 10/11 x64；Linux 仅 Wayland（Arch / Ubuntu / Debian）；不支持 Intel Mac
- **远程解锁 helper**：可绕过锁屏与 UAC，属高权限能力；只在可信设备开启，不需要时停用
- **较新的项目与自测数据**：2026-12-02 创建，当前 v2.4.0（2026-12-21）；性能与体积数据来自上游自测，建议在自己的网络与设备上复测
- **下载渠道**：GitHub Releases、官网与官方 R2 镜像（`dl.tailremote.com`）；不提供云端中转服务器，无供应商账号体系
