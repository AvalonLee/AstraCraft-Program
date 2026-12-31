---
record_type: entry-record
id: smooth
name_zh: "Smooth Windows 11 桌面壳层"
name_en: "Smooth — A Rust Shell for Windows 11"
summary_zh: "Rust 编写的 Windows 11 桌面壳层：玻璃岛栏 + 中央胶囊面板，一个程序替换任务栏、开始菜单、Alt+Tab 与快速设置——窗口预览拖拽、剪贴板与截图暂存、待办 / 日历 / 天气、AI 额度与 Agent 提醒，崩溃后自动恢复任务栏。"
summary_en: "Rust shell for Windows 11 replacing taskbar, Start, Alt+Tab and quick settings with glass islands and a pill: clipboard, screenshots, to-dos, calendar, AI limits, auto taskbar restore."
category: ops-automation
mode: deploy
tags: [windows, rust, desktop-app, monitoring, clipboard, launcher]
languages: [rust, python, html, shell]
doc_languages: [en, pl]
license: GPL-3.0
homepage: https://github.com/fursonek/smooth
repo: https://github.com/fursonek/smooth
tier: standard
scope: ecosystem
ecosystem_group: desktop-system
metrics:
  stars: 14018
  pushed_at: "2026-12-29T15:32:21Z"
  checked_at: "2026-12-31"
  archived: false
related: [argus, arke]
aliases: [Smooth, fursonek-smooth, smooth-shell]
added_at: "2026-12-26"
updated_at: "2027-01-01"
risk_notes: "许可：主程序 GPL-3.0（分发修改版需按 GPL 开源）；随仓的 motion / shapes / compose 三个 crate 另行以 MIT 或 Apache-2.0 授权；天气数据来自 Open-Meteo（CC BY 4.0）。授权范围：项目为独立开源项目，与 Microsoft 无关联。平台与成熟度：仅 Windows 11 x64，上游自述只在一个 Windows build（26300）上跑过，版本 0.5、明确标注早期（expect rough edges）；触屏、输入法、独占全屏游戏与 ARM64 完全未测试，电池 / 笔记本亮度 / 加入 Wi-Fi 等部分只用虚构数据验证。系统接管面：正式模式会隐藏任务栏并接管 Win / Win+A / Win+V / Alt+Tab 等按键，单项可在设置中交还 Windows；不修改系统文件、不向其他程序注入、无需管理员权限；有独立守护进程，Smooth 退出 / 崩溃 / 被杀（含进程树被杀）后恢复任务栏，运行不足一分钟的崩溃不自动重启；兜底命令 `smooth --restore`；`--try` 可与系统任务栏并排运行且不改任何设置。更新与联网：内置自更新，仅在点击 Update now 后安装，可在 Settings → About 关闭检查；默认每天数次向 GitHub 查询新版本（可关闭）；开启后才会联网的功能：天气（输入地名与坐标发往 Open-Meteo）、GitHub 活跃度（输入的公开用户名）、日历（添加的 .ics 地址）、AI 额度（自行添加的 https 地址）。无遥测、无账号；设置、待办、剪贴板历史与截图存本机 `%LOCALAPPDATA%\\Smooth`，密码管理器标记为私密的内容不进入剪贴板列表，剪贴板记录可整体关闭。AI 额度与 Agent 提醒：只读本机 T3 Code、Claude Code 状态行、Codex 等已有文件，Smooth 不登录任何服务；T3 Code 的 Agent 通知默认关闭，需手动开启。分发风险：smooth.exe 未签名，Windows SmartScreen 首次运行会告警；只从 GitHub Releases 或自建源码构建获取。性能数字（3.6 MB 程序、120–150 ms 启动、25–36 MB 私有内存、空闲 0.4–0.9% 单核）为上游在 Ryzen 7 9800X3D / Windows 11 26300 上的自测口径。已知限制：虚拟桌面与 Win+Tab 仍留给 Windows；夜间模式与投屏无公开接口，磁贴只打开系统页面；管理员程序在前台时 Windows 会拦截 Win 键与 Alt+Tab；通知区域图标经快速设置间接操作。迭代节奏：2026-12-24 创建，当前 v0.5.0（2026-12-25），发版非常频繁。"
---

# Smooth Windows 11 桌面壳层

> 玻璃岛栏 + 可伸展的胶囊面板，一个 Rust 原生程序替换任务栏、开始菜单、Alt+Tab 与快速设置。上游：[fursonek/smooth](https://github.com/fursonek/smooth) · 许可证：GPL-3.0（`motion` / `shapes` / `compose` 三个 crate 为 MIT 或 Apache-2.0）

## 这是什么

Smooth 是 2026-12-24 创建的 Windows 11 桌面壳层（shell），用 Rust 编写，直接绘制在 Windows 自身的合成器（compositor）上——没有浏览器引擎、没有后台服务、没有账号。上游自述处于 0.5 早期（"expect rough edges"），`smooth.exe --try` 可与系统任务栏并排试用且不改任何设置。

- **栏（bar）**：每类信息一个玻璃岛——应用、日期与天气、内存、处理器、磁盘、网络、AI 套餐额度、GitHub 活跃度、屏幕使用时间、壁纸。岛与应用可拖拽重排；图标在指针下放大；窗口悬停显示实时预览，且预览可直接拖到目标位置（`Esc` 还原）；需要你理会的程序变琥珀色。多屏显示、顶部或底部、始终居中；可自动隐藏（始终，或仅当窗口贴到栏边），触碰屏幕边缘即从指针两侧滑出。
- **音乐控制**：悬停播放器预览可上一首 / 暂停 / 下一首（能匹配到单一媒体会话时才显示；可在 Settings → Home panel → Music 关闭）。
- **胶囊面板（pill）**：居中显示当下重要的事——带实时波形的音乐、运行中的计时器、下一个日程、通知、音量变化、麦克风 / 摄像头占用、可复制的登录码。点击展开 home panel：播放器（可拖进度）、计时与专注模式、stash（最近复制的内容与拖到胶囊的文件，可再拖出到任意程序）、待办、通知、日历（"Dentist at 3 pm tomorrow" 即可建日程）。
- **剪贴板与截图**：`Win`+`V` 打开复制历史（文字、链接、颜色、文件与可预览的图片），输入搜索、方向键选择、`Enter` 粘贴回原处，常用项可长期保留；截图飞入胶囊暂存数秒，可直接拖进聊天或文件夹、指向它细看并标注，不理会则自动消失并留在列表里。
- **开始与搜索**：`Win` 打开——应用、Steam 游戏、设置、文件、算式与少量语义查询（`timer 10`、`yt lo-fi`、`gh rust`）及网页；右键应用可固定、以管理员运行、定位文件或卸载。
- **Alt+Tab**：显示实时窗口，可直接输入过滤、按数字跳转、`Delete` 关闭。
- **AI 套餐额度**：所有账号的限额汇成栏上的小标记，每个账号一个随用量排空的环，接近耗尽才醒目；点击查看每个限额的剩余、重置时间与按当前速度是否够用。数据取自本机现有程序保存的信息（T3 Code 的每个账号、Claude Code、Codex）或任何自定义 JSON 文件 / https 地址（Settings → AI limits → Something else）。
- **Agent 提醒**：多个 Agent 在 T3 Code 中工作时，胶囊提示某个 Agent 已完成 / 有问题 / 请求许可，点击打开对应会话（默认关闭，需在 Notifications 开启）。
- **快速设置**：Wi-Fi、蓝牙、声音输出、逐应用音量、亮度（含外接显示器）、电源模式、取色器、夜间模式，以及其它程序留在通知区域的图标（可固定到栏上）。
- **外观与可达性**：配色跟随壁纸，深 / 浅主题，界面语言英文与波兰语，全键盘操作，读屏名称与数值，Windows 关闭动画时不做动效；另有不弹跳的静音风格与三档速度。

## 怎么部署运行

```powershell
# 路线一：单文件发行版（Windows 11 x64，当前 v0.5.0）
#   从 GitHub Releases 下载 smooth.exe：
#   https://github.com/fursonek/smooth/releases/latest
.\smooth.exe --try       # 与系统任务栏并排试用：不接管按键、不改任何设置
.\smooth.exe             # 正式接管任务栏 / 开始 / Alt+Tab / 快速设置
.\smooth.exe --install   # 复制到程序目录并创建快捷方式（可在「已安装的应用」卸载）

# 路线二：从源码构建（需 Rust 工具链 + Visual Studio C++ 生成工具）
git clone https://github.com/fursonek/smooth.git
cd smooth
cargo build --release    # 产物在 target\release\smooth.exe

# 常用开关
.\smooth.exe --restore   # 兜底：恢复系统任务栏
.\smooth.exe --quit      # 退出
.\smooth.exe --uninstall # 卸载（或 Windows「已安装的应用」）
```

## 怎么用

| 按键 | 作用 |
|---|---|
| `Win` | 开始与搜索 |
| `Win`+`1`…`9` | 打开栏上的第 N 个应用（加 `Shift` 开新窗口） |
| `Win`+`A` | 快速设置 |
| `Win`+`B` | 聚焦快速设置里的第一个通知区域图标（方向键选择，`Shift`+`F10` 或菜单键打开菜单） |
| `Win`+`V` | 剪贴板历史（`Ctrl`+`Enter` 仅复制不粘贴，`Ctrl`+`P` 固定，`Ctrl`+`Tab` 只看图片 / 文字 / 文件） |
| `Alt`+`Tab` | 窗口切换（输入过滤、数字跳转、`Delete` 关闭） |

- 拖栏上的岛或应用即可重排；拖窗口预览可把窗口移到该位置（含另一块屏幕），`Esc` 放回；中键点应用默认开新窗口（可在 Settings → Bar → Apps 改为关闭其全部窗口）。
- 想让面板浮在栏上方而不挤动图标：打开 Settings → Bar → Floating panels；只让主屏显示栏：关闭 Settings → Bar → On every screen；栏在顶部时面板自动在下方展开。
- 固定通知区域图标：快速设置里「In the background」旁的 Pin icons，或 Settings → Bar → Tray icons；图标可整组拖动，放不下时点计数查看其余。
- 每个接管项（Win、Win+A、Win+V、Alt+Tab 等）都能在设置里交还给 Windows。
- 设置、待办与其余数据在 `%LOCALAPPDATA%\Smooth`，`config.toml` 可手工编辑。
- 自定义 AI 额度：Settings → AI limits → Something else 接收一个 JSON 文件路径或 https 地址，格式为 `{"name": ..., "windows": [{"label": ..., "used": 40, "of": 200, "resets_at": "2027-02-01", "minutes": 43200}]}`（`used` 未给 `of` 时为百分比），每几分钟重读一次。

## 注意事项

- **许可**：主程序 GPL-3.0，分发修改版需按 GPL 开源；`motion` / `shapes` / `compose` 三个 crate 单独以 MIT 或 Apache-2.0 授权；天气数据来自 Open-Meteo（CC BY 4.0）。项目与 Microsoft 无关联。
- **平台与成熟度**：仅 Windows 11 x64，上游自述只在一个 build（26300）上运行过；0.5 早期版本。触屏、输入法、独占全屏游戏、ARM64 完全未测试；电池、笔记本亮度、加入 Wi-Fi 等部分只用虚构数据验证。
- **任务栏一定能回来**：隐藏任务栏前先记录原状；独立守护进程在 Smooth 退出 / 崩溃 / 被杀（含进程树）时恢复任务栏并重启 Smooth（运行不足一分钟的崩溃除外）；不动系统文件、不注入其他程序、不需要管理员权限；终极兜底 `smooth.exe --restore`。先在 `--try` 模式下试用最稳妥。
- **自更新与联网**：内置更新只在点击 Update now 后安装，失败会回退旧版；默认每天数次向 GitHub 查询新版本，可在 Settings → About 关闭。天气（地名与坐标发往 Open-Meteo）、GitHub 活跃度（公开用户名）、日历（.ics 地址）、自定义 AI 额度 https 地址都只在手动开启后联网；无遥测、无账号。
- **本地数据**：设置、待办、剪贴板历史（含图片）与截图存 `%LOCALAPPDATA%\Smooth`，密码管理器标记为私密的内容不进入剪贴板列表，剪贴板记录可整体关闭；登录码只从本机通知中读取，不离开本机。
- **AI 额度与 Agent 提醒**：只读 T3 Code / Claude Code 状态行 / Codex 等本机已有文件，Smooth 不登录任何服务；T3 Code 的 Agent 通知默认关闭，需手动开启。
- **已知限制**：虚拟桌面与 Win+Tab 仍留给 Windows；夜间模式与投屏没有公开接口，对应磁贴只打开系统页面；有管理员程序在前台时，Windows 会拦截 Win 键与 Alt+Tab，行为回退为系统默认。
- **未签名**：`smooth.exe` 没有代码签名，首次运行 SmartScreen 会告警；只从 GitHub Releases 或自建源码获取。
- **性能为上游自测**：3.6 MB 单文件、启动到看见栏 120–150 ms、私有内存 25 MB（三屏 37 MB）、空闲 0.4–0.9% 单核（Ryzen 7 9800X3D / Windows 11 build 26300），硬件与系统不同结果会变。
- **迭代很快**：2026-12-24 创建、当前 v0.5.0（2026-12-25），功能与设置项变动频繁。
