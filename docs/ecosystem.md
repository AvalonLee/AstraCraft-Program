# 周边好物 · 效率基建（副清单）

<!--
  ⚠️ 本文件由 scripts/gen_index.py 自动生成，请勿手动编辑。
-->

这里收录**非 AI 核心的优质周边开源项目**：系统桌面工具、开发运维周边、前端 UI 与动效基建、通用资源索引。

- 副清单条目（frontmatter `scope: ecosystem`）**不参与主库分类计数、不进入 `site/data/skills.json`、不参与「天工精选」推荐器**。
- 条目文件仍保留在原目录路径下（不移动、不删除），点击名称可阅读完整中文导读与上手说明；副清单不使用 `core/standard/watch` 评级。
- 主库 AI / Agent 精选索引见 [INDEX.md](../INDEX.md)。

当前共 **25** 个周边条目，分 4 个子类：

## 桌面与系统工具（7）

| 名称 | 消费方式 | 协议 | Stars | 简介 | 上游 |
|---|---|---|---:|---|---|
| [OpenCut 开源视频剪辑器（CapCut 替代）](../entries/design-creative/opencut/ENTRY.md) | 部署运行 | MIT | 101,444 | 面向 web、桌面与移动端的免费开源视频剪辑器，定位 CapCut 替代品；主仓库正以 Rust 核心 + 插件优先架构重写，规划中的能力包括 Editor API、第三方插件一等公民、内置 MCP 服务、headless 批量渲染与编辑器内脚本标签页。 | [GitHub](https://github.com/OpenCut-app/editor) |
| [Argus Windows 现代任务管理器](../entries/ops-automation/argus/ENTRY.md) | 部署运行 | AGPL-3.0 | 46,295 | Rust + GPUI Kit 重写的 Windows 任务管理器：直调原生接口，页面切换 28–52 ms、冷启动 739 ms；按应用 / 进程树 / 分布查看，CPU 温度与功耗、磁盘 SMART、30 天历史回溯、文件占用与端口排查，另带只读本机 MCP。 | [GitHub](https://github.com/Ray-lea/Argus) |
| [OpenScreen 开源录屏演示工具](../entries/design-creative/openscreen/ENTRY.md) | 部署运行 | MIT | 40,025（已归档） | Screen Studio 的免费开源替代：录屏 + 自动缩放跟随光标 + 自定义光标主题 + 本地离线字幕 + 运动模糊 + 时间线标注，导出 MP4 / GIF 多比例多分辨率；100% 免费（个人和商用）、无订阅、无水印、无付费墙。上游已正式归档（GitHub Archived 只读），社区 fork 由核心贡献者继续维护。 | [GitHub](https://github.com/siddharthvaddem/openscreen) |
| [Arke 高性能 Windows 文件资源管理器](../entries/business-office/arke/ENTRY.md) | 部署运行 | AGPL-3.0 | 33,606 | Rust + GPUI 写的 Windows 文件资源管理器：列表、排序、缩略图、搜索、复制与删除都在 UI 线程之外，20,011 个文件复制 22.2 s、整目录进回收站 0.2 s、全盘找文件 3.4 s；带标签侧栏、双栏对照、Quick Look、本地文件名索引与布局编辑器。 | [GitHub](https://github.com/Koimsurai/Arke) |
| [TailRemote 0.5 MB 原生远程桌面（Tailscale / 局域网）](../entries/ops-automation/tailremote/ENTRY.md) | 部署运行 | AGPL-3.0 | 20,789 | 以约 0.5 MB 原生宿主替代上百 MB 的 Electron 远程桌面：macOS / Windows / Linux Wayland 采集并硬件编码 HEVC，经 WebRTC P2P 走 Tailscale 或局域网，任意浏览器打开链接或扫码即可最高 120fps 操控；自带虚拟显示器与远程解锁。 | [GitHub](https://github.com/LewisOrton/tailremote) |
| [Smooth Windows 11 桌面壳层](../entries/ops-automation/smooth/ENTRY.md) | 部署运行 | GPL-3.0 | 14,018 | Rust 编写的 Windows 11 桌面壳层：玻璃岛栏 + 中央胶囊面板，一个程序替换任务栏、开始菜单、Alt+Tab 与快速设置——窗口预览拖拽、剪贴板与截图暂存、待办 / 日历 / 天气、AI 额度与 Agent 提醒，崩溃后自动恢复任务栏。 | [GitHub](https://github.com/fursonek/smooth) |
| [岛仔 Daozai 桌面信息岛](../entries/business-office/xiaotang-daozai/ENTRY.md) | 部署运行 | MIT | 3,038 | Rust + egui 构建的 Windows 桌面信息岛：贴在屏幕顶部收起为一条小刘海，展开即音乐歌词、邮件验证码、日程提醒、待办、饮水专注与 AI 额度圆环，重要信息轻轻出现、不打断手头的事。 | [GitHub](https://github.com/Renly1994/xiaotang-daozai) |

## 通用开发与运维工具（6）

| 名称 | 消费方式 | 协议 | Stars | 简介 | 上游 |
|---|---|---|---:|---|---|
| [Sherlock 用户名跨平台检索](../entries/research-intel/sherlock/ENTRY.md) | 接入 Agent | MIT | 124,845 | 开源 OSINT 用户名检索 CLI：输入一个用户名，批量核查 400+ 社交网站是否存在同名账号，无需登录、无需 API Key；支持 CSV / XLSX / JSON 输出、站点白名单、代理与超时控制，是账号足迹排查的事实标准工具。 | [GitHub](https://github.com/sherlock-project/sherlock) |
| [Plane 开源项目管理平台](../entries/business-office/plane/ENTRY.md) | 部署运行 | AGPL-3.0 | 64,884 | 开源的 Jira / Linear / ClickUp 替代品：工作项、周期（Sprint）、模块、看板与甘特图、项目文档与收件箱分诊一体，API 与 Webhook 齐全；自托管提供 Docker Compose 与 Kubernetes 两种部署并带实例管理面板（God Mode），另有云服务版。Django + Next.js 构建。 | [GitHub](https://github.com/makeplane/plane) |
| [芋道 ruoyi-vue-pro 快速开发平台](../entries/dev-engineering/ruoyi-vue-pro/ENTRY.md) | 部署运行 | MIT | 41,250 | 芋道出品的 Spring Boot 快速开发平台（RuoYi-Vue 全新 Pro 版）：RBAC 动态权限、数据权限、SaaS 多租户、Flowable 工作流、三方登录、支付、短信、商城、CRM、ERP、AI 大模型、IoT 等模块开箱即用；提供 JDK8 / 17 / 25 三条分支与代码生成器，支持 MySQL、Oracle、PostgreSQL 及达梦等国产数据库。 | [GitHub](https://github.com/YunaiV/ruoyi-vue-pro) |
| [RSCode 用 Rust 重写的 VS Code](../entries/dev-engineering/rscode/ENTRY.md) | 部署运行 | Apache-2.0 | 17,252 | 用 Rust + GPUI 重写 Visual Studio Code 1.151.0 的桌面编辑器：沿用 VS Code 设置、快捷键与扩展（扩展原样跑在 Bun 扩展宿主，默认 Open VSX 画廊），内置 17 套语言包，有意去掉 AI 功能、微软服务与遥测；覆盖 macOS / Linux / Windows。 | [GitHub](https://github.com/rokartur/rscode) |
| [TREK 自托管旅行规划](../entries/ops-automation/trek/ENTRY.md) | 部署运行 | AGPL-3.0 | 16,699 | 自托管实时协作旅行规划器：日计划拖拽排线（OSRM 路由 + 2-opt 优化）、Leaflet/Mapbox/MapLibre 地图、16 种预订类型（航班/火车多段 + 4,045 内置机场时区）、费用分摊与多币种、打包清单、旅行日志、GPX/KML 导入导出、PWA 支持、SSO/Passkey/TOTP MFA，内置 AI 解析与 MCP addon。 | [GitHub](https://github.com/liketrek/TREK) |
| [ClickStack 开源可观测性平台（原 HyperDX）](../entries/ops-automation/clickstack/ENTRY.md) | 部署运行 | MIT | 10,201 | ClickHouse 官方开源的统一可观测性平台（原 HyperDX）：在任意 ClickHouse 集群上把日志、指标、链路追踪、会话回放与错误收进一处，内置 OpenTelemetry 采集、全文与属性检索、告警与仪表盘，另带终端 TUI/CLI。 | [GitHub](https://github.com/ClickHouse/ClickStack) |

## 前端 UI 与动效基建（11）

| 名称 | 消费方式 | 协议 | Stars | 简介 | 上游 |
|---|---|---|---:|---|---|
| [shadcn/ui 组件库](../entries/design-creative/shadcn-ui/ENTRY.md) | 装进 Agent | MIT | 132,146 | 把组件源码复制进你自己项目的前端组件库：基于 React + Tailwind CSS，可访问性默认值齐全，代码归你所有、可随意改，是 AI 编码时代事实上的 UI 底座，经 CLI 一条命令安装。 | [GitHub](https://github.com/shadcn-ui/ui) |
| [Anime.js 动画引擎](../entries/design-creative/animejs/ENTRY.md) | 接入 Agent | MIT | 76,798 | 轻量多用途 JavaScript 动画引擎：用统一 API 驱动 CSS、SVG、DOM 属性与 JavaScript 对象；V4 提供模块化时间轴、弹簧缓动、滚动、拖拽、文本拆分、WAAPI 与 Three.js 适配，适合界面、图表和创意页面动效。 | [GitHub](https://github.com/juliangarnier/anime) |
| [Astryx 设计系统](../entries/design-creative/astryx/ENTRY.md) | 接入 Agent | MIT | 38,394 | Meta 八年打磨的开源 React 19 设计系统：150+ 可访问组件、7 主题、agent-ready CLI（能力清单 + typed JSON + 稳定错误码），`astryx init` 自动写入 AGENTS.md；内置 StyleX 但不锁定样式，Tailwind / CSS 原生覆盖。 | [GitHub](https://github.com/meta/astryx) |
| [GSAP 动画平台](../entries/design-creative/gsap/ENTRY.md) | 接入 Agent | LicenseRef-GSAP-Standard-No-Charge | 33,491 | 高性能 JavaScript 动画库：统一驱动 CSS、SVG、Canvas、WebGL 与通用对象的时间轴动画，内置 ScrollTrigger、Flip、MotionPath 等插件，适合交互页面、数据可视化和产品演示的动效实现。 | [GitHub](https://github.com/greensock/GSAP) |
| [HeroUI React 组件库](../entries/design-creative/heroui/ENTRY.md) | 装进 Agent | Apache-2.0 | 31,509 | 前身 NextUI 的现代 React 组件库：可访问性走 React Aria、样式走 Tailwind CSS v4 纯 CSS，89 个组件以 npm 包发布，v3 去掉 Provider 包裹与运行时 CSS，配 CLI、MCP 与 Agent 技能。 | [GitHub](https://github.com/heroui-inc/heroui) |
| [Animate UI 动效组件库](../entries/design-creative/animate-ui/ENTRY.md) | 装进 Agent | LicenseRef-MIT-Commons-Clause | 5,746 | 给 shadcn/ui 组件一键加动效的 Radix/Base UI/React Aria 动画基元库：换一行 import 就有 Motion 弹簧动效，附带 CLI codemod、Vue 版本与 Agent 技能，让现有组件原地「活」起来。 | [GitHub](https://github.com/imskyleen/animate-ui) |
| [Libraries.dev AI 界面效果库](../entries/design-creative/libraries-dev/ENTRY.md) | 装进 Agent | MIT | 5,710 | 一组零运行时依赖的 React「AI 界面效果」小包（光束边框、思考球、机器人头像、液态模糊、语音波形等），配教 Agent 何时该用哪种效果的技能与 CLI，代码 MIT、模型文件另有许可。 | [GitHub](https://github.com/Jakubantalik/Libraries.dev) |
| [sc-datav 3D 地图可视化大屏](../entries/design-creative/sc-datav/ENTRY.md) | 部署运行 | Apache-2.0 | 2,645 | 基于 Three.js + React 19 + ECharts 的 3D 数据可视化大屏模板：精确呈现四川省地理轮廓，带动画飞线、侧边扫光、柱状 / 折线图联动与 Leva 实时调参；Vite 构建、autofit 自适应，可直接作为省市级 3D 大屏项目起点。 | [GitHub](https://github.com/knight-L/sc-datav) |
| [beUI 动效组件库](../entries/design-creative/beui/ENTRY.md) | 装进 Agent | MIT | 2,340 | 109 个动效 React 组件的 shadcn 兼容注册表：motion 驱动的动效块、区块、Agent 组件、图表与博彩组件，一条 `npx shadcn add @beui/...` 拷源码进项目，另有 Agent 技能与托管 MCP。 | [GitHub](https://github.com/starc007/ui-components) |
| [BoardUI 智能体界面设计系统](../entries/design-creative/boardui/ENTRY.md) | 装进 Agent | MIT | 1,756 | 面向 Agent 产品的 React 设计系统：聊天、思考态、Agent 日志、输入框与仪表盘表格卡片同属一套视觉语言，69 个免费组件以源码拷进项目，自带可用的 AI 聊天首页与 MCP / Agent 技能接入。 | [GitHub](https://github.com/BoardUI/boardui) |
| [Bencho 交互动效块与界面音效](../entries/design-creative/bencho/ENTRY.md) | 装进 Agent | MIT | 277 | 四十余个可直接拷进项目的 React 交互动效块（悬停、拖拽、滑动、按压、输入、选择六类）配约 30 个零素材合成的界面音效，一个单文件播放；无 npm 包，复制目录即用（上游计数不一致：仓库描述为 41 块 / 24 音效，README 为 43 块 / 30 音效）。 | [GitHub](https://github.com/cabralorenzo/bencho) |

## 通用资源与索引（1）

| 名称 | 消费方式 | 协议 | Stars | 简介 | 上游 |
|---|---|---|---:|---|---|
| [Public APIs 免费 API 合集](../entries/dev-engineering/public-apis/ENTRY.md) | 阅读参考 | MIT | 507,541 | GitHub 星标最高的免费 API 合集：50+ 分类、约 2400 条公开 API 索引，每条标注是否需要认证、HTTPS 与 CORS；附带可搜索官网、免 Key 列表、实时状态页与给 Agent 用的 MCP 服务列表，找外部数据源先从这里查。 | [GitHub](https://github.com/public-apis/public-apis) |

---

由 `scripts/gen_index.py` 生成 · 最后更新 2026-12-31 · 副清单共 25 个条目
