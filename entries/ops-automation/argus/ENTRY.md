---
record_type: entry-record
id: argus
name_zh: "Argus Windows 现代任务管理器"
name_en: "Argus — A Modern Windows Task Manager in Rust & GPUI"
summary_zh: "Rust + GPUI Kit 重写的 Windows 任务管理器：直调原生接口，页面切换 28–52 ms、冷启动 739 ms；按应用 / 进程树 / 分布查看，CPU 温度与功耗、磁盘 SMART、30 天历史回溯、文件占用与端口排查，另带只读本机 MCP。"
summary_en: "A fast, modern Windows task manager built with Rust and GPUI: process trees, CPU temperature and power, SMART, 30-day history, file and port inspection, plus opt-in read-only local MCP access."
category: ops-automation
mode: deploy
tags: [monitoring, windows, rust, task-manager, mcp, desktop-app]
languages: [rust, typescript, javascript]
doc_languages: [zh, en]
license: AGPL-3.0
homepage: https://argustask.com
repo: https://github.com/Ray-lea/Argus
tier: standard
scope: ecosystem
ecosystem_group: desktop-system
metrics:
  stars: 46295
  pushed_at: "2026-12-31T15:23:42Z"
  checked_at: "2026-12-31"
  archived: false
related: [xiaotang-daozai, arke]
aliases: [Argus, argustask, Ray-lea-Argus]
added_at: "2026-12-22"
updated_at: "2027-01-01"
risk_notes: "许可：AGPL-3.0-or-later（GitHub API 返回 AGPL-3.0；README 与 LICENSE 声明或更高版本），个人与内部使用无额外义务，修改后对外提供网络服务须开放修改版源码。平台：Windows 10 22H2（19045）及以上 / Windows 11，x64 与 ARM64，需支持 DirectX 11 的显卡与驱动。权限分层：常规权限即可查看全部进程；特权服务、管理员运行与 AI 访问按需开启。CPU 温度与功耗依赖可选内核传感器（官方 PawnIO 签名驱动），开启会安装驱动并扩大系统面，不需要时保持关闭。AI 访问（本机 MCP）默认关闭，开启后本机 AI 客户端可只读查询进程、性能、历史、服务与启动项——注意模型会把查询结果带出本机。破坏性操作（结束进程 / 服务、禁用启动项、调整优先级）可能影响系统稳定，操作前确认。隐私：README 声明无使用遥测、广告追踪与自动崩溃上报，设置、历史（默认保留 30 天）与诊断日志留本机；自动更新、驱动下载与外部服务按隐私策略联网。数据：性能对比（页面切换 28–52 ms、冷启动 739 ms 等）为上游自测，硬件与系统版本不同结果会变。版本：2026-10-12 创建，当前 v0.9.2（2026-12-21），迭代快。"
---

# Argus Windows 现代任务管理器

> Rust + GPUI Kit 重写的 Windows 任务管理器。上游：[Ray-lea/Argus](https://github.com/Ray-lea/Argus) · 许可证：AGPL-3.0-or-later · 官网：[argustask.com](https://argustask.com) · [文档](https://argustask.com/docs/) · [使用指南](https://github.com/Ray-lea/Argus/blob/main/docs/guide/README.md)

## 这是什么

Argus 是 Ray-lea 开源的 Windows 任务管理器替代品，用 Rust 直接调用 Windows 原生接口，界面基于 GPUI Kit 原生组件构建（非 WebView / Electron）。项目名取自希腊神话的百眼巨人 Argus Panoptes。

- **快**：README 同机对比系统任务管理器——页面切换与排序 28–52 ms（系统 127–871 ms）、冷启动 739 ms（系统 2970 ms）；电脑繁忙时差距更大
- **进程**：按应用 / 进程树 / 列表 / 分布查看，搜索、排序、结束进程树、多选批量操作、调优先级与 CPU 核心亲和性；进程检查（句柄、模块、线程）；标出 32 位、未签名、未响应与疑似资源泄漏
- **性能**：CPU 每核心利用率、频率、温度与功耗（需开启内核传感器）、内存、磁盘 SMART 健康、显卡与网络速率
- **历史回溯**：默认保留 30 天资源历史；选时间范围后点曲线上任意时刻，查看当时最忙的进程
- **排查工具**：拖入文件 / 文件夹列出占用它的进程；按端口查连接与所属进程并可断开
- **服务与启动项**：启停 / 删除服务、改启动类型；启用 / 禁用 / 删除启动项；启动页含非系统计划任务
- **桌面常驻**：托盘图标显示 CPU 占用，桌面与任务栏监控读数；全局 `Ctrl+Alt+Esc` 显示 / 隐藏窗口
- **替换任务管理器**：可替换系统任务管理器并响应 `Ctrl+Shift+Esc`；运行新任务可选五种身份；可重启资源管理器
- **AI 访问（MCP）**：本机 AI 客户端可经 MCP 只读查询进程、性能、历史、服务与启动项，默认关闭
- **界面**：Mica 材质，跟随系统强调色与深浅主题，支持 14 种界面语言；应用内更新分稳定版 / 测试版通道

## 怎么部署运行

```powershell
# 路线一：安装版或免安装版（Windows 10 22H2+ / Windows 11，x64 与 ARM64）
#   从 GitHub Releases 或官网下载页获取最新版
#   https://github.com/Ray-lea/Argus/releases/latest
#   https://argustask.com/download/

# 路线二：从源码构建（仓库根目录，PowerShell）
#   前置：Rust stable MSVC 工具链（1.100+）、Node.js 26.15+（或 24.24+ LTS）与 pnpm 12.30.1、
#        Visual Studio Build Tools（含“使用 C++ 的桌面开发”）
.\start.bat           # 开发模式：Rust 与资源修改后自动编译重启
.\start.bat build     # 发布构建：生成 target\release\argus.exe
```

## 怎么用

- 安装版直接安装；免安装版解压即用。首次运行常规权限即可查看全部进程，遇到特权操作再按需提权
- `Ctrl+1` … `Ctrl+9` 切换页面，`Ctrl+Tab` / `Ctrl+Shift+Tab` 翻页，`Ctrl+F` 搜索当前页；`Enter` 打开详细信息
- `Alt+E` 或 `Delete` 结束进程（`Shift+Delete` 跳过确认）；`Ctrl+Alt+Esc` 全局显示 / 隐藏窗口
- CPU 温度 / 功耗：在设置中开启内核传感器（安装官方 PawnIO 签名驱动）
- 想把历史记录交给 AI 排查：在 **设置 → AI 访问** 开启本机 MCP（只读），再让支持 MCP 的客户端接入
- 完整按键在「设置 → 快捷键 → 查看快捷键」；启动页、服务页与连接页可做进一步排查

## 注意事项

- **许可**：AGPL-3.0-or-later；个人与公司内部使用无额外义务，修改后对外提供网络服务须开放修改版源码
- **系统要求**：Windows 10 22H2（19045）及以上 / Windows 11，x64 与 ARM64，需 DirectX 11 显卡与驱动
- **权限与驱动**：常规权限足够看全部进程；内核传感器（PawnIO 驱动）、管理员特权与 AI 访问都是可选项，开启前评估边界
- **破坏性操作**：结束进程 / 服务、禁用启动项、调整优先级会影响系统稳定性，确认后再执行
- **隐私与联网**：README 声明无遥测、广告追踪与自动崩溃上报；设置 / 历史 / 日志留本机，自动更新与驱动下载会联网
- **数据为上游自测**：任务管理器对比数字来自上游 README，硬件与系统差异会导致不同结果
- **版本较新**：2026-10-12 创建，当前 v0.9.2（2026-12-21），路线图仍在扩展硬件传感器与快捷键能力
