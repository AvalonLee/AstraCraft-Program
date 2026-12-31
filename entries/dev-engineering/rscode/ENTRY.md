---
record_type: entry-record
id: rscode
name_zh: "RSCode 用 Rust 重写的 VS Code"
name_en: "RSCode — Visual Studio Code, Rebuilt in Rust"
summary_zh: "用 Rust + GPUI 重写 Visual Studio Code 1.151.0 的桌面编辑器：沿用 VS Code 设置、快捷键与扩展（扩展原样跑在 Bun 扩展宿主，默认 Open VSX 画廊），内置 17 套语言包，有意去掉 AI 功能、微软服务与遥测；覆盖 macOS / Linux / Windows。"
summary_en: "VS Code 1.151.0 rebuilt in Rust with GPUI: keep your settings, shortcuts and extensions on a Bun extension host, with 17 language packs and no AI, Microsoft services or telemetry."
category: dev-engineering
mode: deploy
tags: [software-engineering, developer-tools, rust, vscode, desktop-app, cli]
languages: [rust, typescript, javascript]
doc_languages: [en]
license: Apache-2.0
homepage: https://rscode.app
repo: https://github.com/rokartur/rscode
tier: standard
scope: ecosystem
ecosystem_group: dev-tools
metrics:
  stars: 17252
  pushed_at: "2026-12-31T15:48:03Z"
  checked_at: "2026-12-31"
  archived: false
related: [orca, openworker]
aliases: [RSCode, rscode, rokartur-rscode]
added_at: "2026-12-22"
updated_at: "2027-01-01"
risk_notes: "许可：Apache-2.0（本仓移植部分），源自 Microsoft VS Code（MIT，NOTICE.txt 保留），第三方声明随包分发；与 Microsoft 无关联，Visual Studio Code 为 Microsoft 商标。下载渠道：仅 GitHub Releases 与 `rscode.app`；`rscode.dev` 与 `rscode.org` 与本项目无关（上游明确警告）。安装脚本 `https://rscode.app/install` 由 Python 3.10+ 执行并经 `curl` 下发，属远端脚本，运行前先阅读。平台能力边界：覆盖率账本记录 442 个部分，419 个与 VS Code 1.151.0 对齐、23 个仍有缺口（webview、editor/browser 等）、156 个有意不做（AI 功能、Microsoft 服务、遥测、远程与隧道）；扩展在 Bun 扩展宿主运行，兼容性以账本为准。构建差异：Linux 预览版无内置更新器，AppImage / tar.gz 需 WebKitGTK 4.1、GTK3、OpenSSL 3 且 WebView 依赖 X11；Windows 构建 workflow 当前暂停、由维护者手动运行，早期安装包未签名，SmartScreen 可能提示；macOS 应用与 Windows User Setup 自动更新，便携 ZIP 指向最新下载。性能、成本与翻译覆盖数字均为上游自测。项目 2026-11-25 创建，当前 v1.151.0.5（2026-12-21），活跃但年轻。"
---

# RSCode 用 Rust 重写的 VS Code

> 沿用 VS Code 的设置、快捷键与扩展，内核换成 Rust + GPUI。上游：[rokartur/rscode](https://github.com/rokartur/rscode) · 许可证：Apache-2.0 · 官网：[rscode.app](https://rscode.app)

## 这是什么

RSCode 是 Artur Rok（rokartur）发起的移植项目：把 Visual Studio Code 1.151.0 的 workbench、编辑器与服务用 Rust + GPUI 重新实现，同时保留 VS Code 使用习惯——设置、快捷键与扩展均可沿用，扩展原样运行在 Bun 之上的 VS Code 扩展宿主里。

- **兼容进度可审计**：`port/ledger.md` 逐项追踪 442 个部分——419 个与上游 1:1 对齐、23 个仍有缺口、156 个有意不做；整体 659 / 683 项完成
- **有意去掉的功能**：AI 功能、Microsoft 服务、遥测、远程与隧道（remote and tunnels）按设计不实现，无微软账号依赖
- **扩展生态**：默认 **Open VSX** 画廊（可添加其他画廊为 store）；扩展跑在 VS Code 的扩展宿主（Bun 1.4.5）上
- **语言包**：内置 / 校验 17 套语言包（含简体中文 `zh-cn`、繁體中文 `zh-tw`、日本語、한국어、Deutsch、Français、Español、Русский 等），5,439 / 5,623 条英文消息有对应翻译
- **全平台**：macOS（Homebrew）、Windows（WinGet / Scoop / User Setup / 便携 ZIP）、Linux（APT / DNF / AppImage / DEB / RPM / Flatpak / Snap / Nix）
- **与 VS Code 的形态差异**：原生渲染，不含 Electron、浏览器 DOM 层与原版测试基础设施；性能对比见上游 release notes（自测）

## 怎么部署运行

```bash
# 路线一：交互式安装脚本（自动识别系统与架构；需 curl 与 Python 3.10+，先读脚本再执行）
# macOS / Linux
curl -fsSL https://rscode.app/install | python3 -I -

# Windows PowerShell
curl.exe -fsSL https://rscode.app/install | py -3 -I -

# 路线二：包管理器
brew install --cask rscode            # macOS（Homebrew）
scoop bucket add extras               # Windows（Scoop）
scoop install extras/rscode
nix run github:rokartur/rscode        # Linux（Nix）
```

Linux 另有 DEB / RPM 包（`sudo apt install ./RSCode-*.deb`、`sudo dnf install ./RSCode-*.rpm`）与 AppImage / tar.gz；Windows 用户也可从 Releases 下载 User Setup 或便携 ZIP。

## 怎么用

- 首次启动可导入 VS Code 设置；快捷键、命令面板与 VS Code 保持一致
- 安装扩展：默认在 Open VSX 搜索，也可在设置里添加其他画廊作为 store；扩展在 Bun 扩展宿主中原样运行
- 切换界面语言：安装 / 启用对应语言包（如简体中文 `zh-cn`、繁體中文 `zh-tw`）后在命令面板选择显示语言
- 需要源码构建：按 README 先检出 `microsoft/vscode` 1.151.0 分支并编译为 `upstream/`，再安装 `cargo-gc` 0.2.0、Bun 1.4.5、Node.js 24 与 Zig 0.17，依次执行 `bun port/tools/build/build-exthost` 与 `cargo gc build --release -p app`
- 覆盖范围与遗留缺口以 `port/ledger.md` 为准；CI 在 macOS / Linux 运行账本、覆盖率与 `cargo test --workspace`

## 注意事项

- **许可与商标**：本仓移植部分 Apache-2.0，源自 Microsoft VS Code（MIT，`NOTICE.txt` 保留）；与 Microsoft 无关联，Visual Studio Code 是 Microsoft 商标
- **只从官方渠道下载**：GitHub Releases 与 `rscode.app`；`rscode.dev` 与 `rscode.org` 与本项目无关
- **不是 100% 复刻**：23 个部分仍有缺口（如 `workbench/contrib/webview`、`editor/browser`）；AI 功能、远程、隧道与 Microsoft 服务不提供
- **平台差异**：Linux 预览版没有内置更新器，WebView 需 X11，AppImage / tar.gz 需 WebKitGTK 4.1、GTK3、OpenSSL 3；Windows 构建 workflow 目前暂停并由手动触发，早期安装包未签名，SmartScreen 可能告警；macOS 应用与 Windows User Setup 支持自动更新
- **安装脚本为远端执行**：`curl … | python3 -` 会下载并执行安装逻辑，运行前先阅读脚本
- **项目年轻**：2026-11-25 创建，当前 v1.151.0.5（2026-12-21），性能、成本与覆盖率均为上游自测数据
