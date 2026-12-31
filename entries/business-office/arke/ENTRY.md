---
record_type: entry-record
id: arke
name_zh: "Arke 高性能 Windows 文件资源管理器"
name_en: "Arke — A Fast Windows File Explorer in Rust & GPUI"
summary_zh: "Rust + GPUI 写的 Windows 文件资源管理器：列表、排序、缩略图、搜索、复制与删除都在 UI 线程之外，20,011 个文件复制 22.2 s、整目录进回收站 0.2 s、全盘找文件 3.4 s；带标签侧栏、双栏对照、Quick Look、本地文件名索引与布局编辑器。"
summary_en: "A GPU-rendered Windows file explorer built with Rust and GPUI: all listing, search and file operations off the UI thread, tabs, split view, Quick Look, local filename index and a layout editor."
category: business-office
mode: deploy
tags: [desktop-app, windows, rust, productivity, file-management, cli]
languages: [rust, powershell]
doc_languages: [en, zh]
license: AGPL-3.0
homepage: https://github.com/Koimsurai/Arke
repo: https://github.com/Koimsurai/Arke
docs_url: https://github.com/Koimsurai/Arke/blob/main/docs/README.md
tier: standard
scope: ecosystem
ecosystem_group: desktop-system
metrics:
  stars: 33606
  pushed_at: "2026-12-31T04:33:49Z"
  checked_at: "2026-12-31"
  archived: false
related: [argus, xiaotang-daozai, toolknit-desktop]
aliases: [Arke, Koimsurai-Arke, arke-file-manager]
added_at: "2026-12-22"
updated_at: "2027-01-01"
risk_notes: "许可：AGPL-3.0；个人与公司内部使用无额外义务，分发修改版或修改后对外提供网络服务须开源（README FAQ 明确说明）。下载渠道（重要）：官方仅 GitHub Releases、Koimsurai 的 Scoop bucket 与 SourceForge 镜像；README 点名 `arke-explorer.com` 与 `github.com/arke-file-explorer` 传播恶意软件，第三方下载站文件与官方不一致。签名：Windows exe 未做商业代码签名，SmartScreen / 杀毒软件可能对新版本告警或拦截（部分杀软会直到放行才允许新版本，Arke 检测更新失败会回滚旧版）；每次发布附 SHA-256 与 VirusTotal 扫描，可用 `gh attestation verify arke-<version>.exe -R Koimsurai/Arke` 校验构建来源。系统改动可逆：仅在你要求时写入注册表 / 文件（安装器、可选搜索服务、可选「Open folders in Arke」设置），均可在设置 › 关于与更新 › Remove Arke from this PC 撤销；不主动请求管理员权限。平台：Windows 10 / 11（x64 与 ARM64）；Linux 仅为 release candidate 预览（X11 / Wayland，x86_64 / ARM64，安装到主目录免 root，`curl | sh`），macOS 尚无日期；约 1.0 前不接受外部 PR、不内置插件、不做默认浏览器或读写对话框注入。隐私：无遥测，仅检查 GitHub 新版本（可关）、下载更新与访问你打开的网络位置。数据：性能对比为上游同机 README 自测，受杀毒软件与硬件影响。版本：2026-11-08 创建，当前 v0.14.1（2026-12-20）。"
---

# Arke 高性能 Windows 文件资源管理器

> Rust + GPUI 写的 Windows 文件资源管理器，不卡顿。上游：[Koimsurai/Arke](https://github.com/Koimsurai/Arke) · 许可证：AGPL-3.0 · [文档](https://github.com/Koimsurai/Arke/blob/main/docs/README.md)

## 这是什么

Arke 是 Koimsurai 开源的 Windows 文件资源管理器替代品，用 Rust + GPUI（Zed 的 UI 框架）写成单 exe：列表、排序、缩略图、搜索与文件操作都放在 UI 线程之外，离线网络共享或十万文件的目录也不会冻结界面。

- **性能（上游同机对比文件资源管理器）**：复制 20,011 个小文件 22.2 s（资源管理器 208.1 s）、整目录 20,011 个文件进回收站 0.2 s（22.0 s）、全盘找文件 3.4 s（90 s 无结果）、解压 10,019 个文件 7.7 s（120.2 s）
- **文件操作**：多文件并行复制、可逐项暂停的任务、撤销 / 重做、批量重命名、文件置物架（shelf）、整目录一步进回收站
- **视图**：详细信息、列表、图标、列、Photos（照片按原比例显示、按年月分组）；每个文件夹记住自己的视图、排序、分组与列
- **搜索**：边输入边搜，可限定当前文件夹或整机，按类型 / 大小 / 日期筛选，支持搜文件内容；本地磁盘文件名索引（ReFS 130 万项约 10.2 s）
- **多文件夹**：垂直侧栏标签页、工作区、同步浏览或对比内容的双栏视图
- **Quick Look**：空格预览图片、相机 RAW、PDF、Office、Markdown、代码、压缩包、视频与音频
- **Places**：离线快速失败的网络共享（并发小文件）、OneDrive 状态、手机、SFTP、WebDAV / FTP（实验）、zip / 7z / tar / RAR
- **系统集成**：可选接管「用 Arke 打开文件夹」；脚本与启动器可通过集成 API 调用；全键盘可达与可改键位，经 NVDA 屏幕阅读器检查
- **克制与安全**：默认无遥测、无账号、无广告；不内置插件，不默认向其他程序注入代码；其他程序的 shell 扩展在独立进程运行，崩溃不会带倒 Arke
- **外观**：布局编辑器（直接拖拽工具栏按钮与侧栏区）、明 / 暗 / 深灰主题、强调色、背景着色或图片；14 种界面语言

## 怎么部署运行

```bash
# 路线一：安装版或便携版（Windows 10 / 11，x64 与 ARM64）
#   安装版：arke-setup.exe / arke-arm64-setup.exe（当前用户安装，无需管理员批准）
#   便携版：arke.exe / arke-arm64.exe（单文件，任意目录运行）
#   从 GitHub Releases 获取并核对 SHA-256：
#   https://github.com/Koimsurai/Arke/releases/latest

# 路线二：Linux 预览版（release candidate；X11 / Wayland，x86_64 / ARM64；安装到主目录，免 root）
curl -fsSL https://github.com/Koimsurai/Arke/releases/latest/download/install.sh | sh
```

## 怎么用

Windows 上用 Scoop（自动跟随更新）：

```bash
scoop bucket add arke https://github.com/Koimsurai/scoop-bucket
scoop install arke/arke
```

- 首次运行若 SmartScreen / 杀毒软件提示：核对 SHA-256，或用 `gh attestation verify arke-<version>.exe -R Koimsurai/Arke` 校验构建来源后放行
- 快捷键：空格 Quick Look、`Ctrl+F` 搜索等，完整列表见 `docs/keyboard.md`；搜索语法与筛选见 `docs/search.md`
- 想接管系统：在设置中开启「Open folders in Arke」；想做双栏对比或工作区，右键标签或拖拽到双栏
- 卸载与还原：**设置 › 关于与更新 › Remove Arke from this PC**，可移除注册表键、文件与可选服务（详见 `docs/system-changes.md`）

## 注意事项

- **许可**：AGPL-3.0；个人与公司内部使用无额外义务，分发修改版或修改后对外提供网络服务须开源
- **只从官方渠道下载**：GitHub Releases、Koimsurai 的 Scoop bucket 与 SourceForge 镜像；**`arke-explorer.com` 与 `github.com/arke-file-explorer` 传播恶意软件**，第三方下载站文件与官方不一致
- **未做商业代码签名**：exe 没有 Windows 代码签名，SmartScreen 与杀毒软件可能对新版本告警或拦截；自动更新只安装本项目密钥签名的文件，被杀毒软件拦截时回滚旧版
- **系统改动可逆**：安装器、可选搜索服务与「Open folders in Arke」设置会写注册表 / 文件，均可在卸载或关闭时还原；不主动申请管理员权限
- **平台与阶段**：Windows 10 / 11（x64 与 ARM64）；Linux 仅 release candidate 预览（X11 / Wayland，安装脚本为 `curl | sh`）；macOS 尚无日期；1.0 前不接受外部 PR、不内置插件
- **数据为上游自测**：性能对比来自 README 同机测试，受杀毒软件、硬件与文件类型影响
- **版本**：2026-11-08 创建，当前 v0.14.1（2026-12-20），更新频繁
