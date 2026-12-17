# 变更日志

本文件记录 AstraCraft Program（天工计划）的条目增减与结构变更，按月倒序排列。
格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)。

变更类型：

- **新增** —— 新收录的条目
- **更新** —— 上游同步、协议重判、评级变化
- **移除** —— 因链接失效、上游删库、协议变更、安全问题而下架的条目
- **结构** —— 分类体系、模板、脚本、CI 的变更

---

## 2026-12

### 发布

- **发布（2026-12-14）**：评级调整批次经 PR #112 合入 `dev`、PR #113 发往 `main`；线上站点由 `deploy.yml` 自动发布（run 成功，`generated_at 2026-12-14T01:05:40Z`）。数据版本 `261214a`、共 **141** 条，`agent-infra/orca` 升 **主推（core）**，`research-intel/creatorhub` 维持常规（standard）。注：GitHub Pages 对 `data/*.json` 设 `Cache-Control: max-age=600`，发版后最多约 10 分钟仍可能读到旧版，核验请带 cache-buster 参数。
- **发布（2026-12-13）**：本日累计批次（新增 6 条 `sculta` / `vibe-knowledge-film` / `huashu-art-motion` / `vibe-knowledge` / `hypit` / `fishbone`，`creatorhub` 与 `design-studio` 重写更新，143 条全量上游核验刷新，`mediacrawler` 下架，`agent-skills-spec` 并入 `anthropics-office-skills`）经 PR #105–#109 合入 `dev`、PR #110 发往 `main`；线上站点由 `deploy.yml` 自动发布，数据版本 `261213j`，共 141 条。
- **发布（2026-12-12）**：3 个新条目（gamefactory-3a / OpenBot / Orca）经 PR #102 合入 `dev`、PR #103 发往 `main`；线上站点由 `deploy.yml` 自动发布，数据版本 `261203b`，共 137 条。同批发版附带 `docs/HANDOVER.md` 入库（交接快照由 105 条 / `261029e` 更新到 137 条 / `261203b`）。

### 更新

- **评级调整（2026-12-14）**：`agent-infra/orca` 由 standard 升 **core**（维护者裁定：上游核验 `verified`、`max_tier core`、health 100、MIT 协议清晰可商用、跨场景通用价值明确，满足主推四条标准；风险备注已补评级依据）；`research-intel/creatorhub` **维持 standard**（2026-12-13 已由 watch 升入该档，本轮确认不再下调，其非开源许可风险由 `risk_notes` 承载）。目录总数不变 **141**（数据版本 261214a）。
- **全量上游核验刷新（2026-12-13，数据版本 261213i）**：对全部 143 条条目跑 `verify_upstreams.py --refresh --entries`（带 `GITHUB_TOKEN`，约 26 分钟），并用 GraphQL 复核 143 个仓库的 stars / pushed_at / archived / license / description，回写 **141 条** metrics（`checked_at` 统一为 2026-12-13）。星数涨幅前列：REA 404k→498k、HyperFrames 74.0k→101.4k、Orca 152.3k→179.0k、Astryx 13.8k→36.1k、OpenMontage 72.5k→87.3k、CC Switch 149.4k→160.9k、Caveman 115.6k→126.5k、OpenMausBot 23.4k→32.1k。**四处协议以 LICENSE 原文重判**：`toolknit-desktop` PolyForm-NC → **MIT**（V3.3 / 2026-11-14 起放开，PDF 转 Word 引擎一并纳入 MIT，商标独占仍保留）、`staffdeck` AGPL-3.0 → **Apache-2.0**、`zenstory` MIT → **AGPL-3.0**（原标注与上游不符）、`codexplusplus` 保留 `AGPL-3.0-only`（上游 API 报 `AGPL-3.0`，同族）。**一处改名转型**：`agent-infra/openopc` 上游 `HKUDS/OpenOPC` → `HKUDS/AutoSwarm`，定位由「个人 AI 原生公司运行时」转为「把异构 Agent 统一成协作团队」，可调 13 种 Agent 引擎并新增 AutoSwarm Desk 桌面端；条目沿用 `openopc` 作为稳定 id，名称、摘要、正文与风险备注已重写。**一处停维**：`research-intel/mediacrawler` 上游已归档且 README 仅剩「已永久停止维护，所有历史代码已彻底删除」，条目标题与风险备注改为显著警示（不可再安装）、评级 standard → **watch**，是否按「上游删库」规范移出待维护者裁定。**归档复核**：`deepseek-pp`（最后推送 2026-08-13）、`openscreen` 仍为 archived，观察档维持。**描述校正**：`bencho` 块数由 46 改为「四十余块 + 约 30 音效」并注明上游计数自相矛盾（仓库描述 41/24 vs README 43/30）、`kaneo` 补甘特图与 GitHub 集成、`crawl4ai` 补「本仓为 Crawl4AI Cloud 托管服务的 Apache-2.0 核心爬虫」与云侧条款。**评级校正**：`gsap`、`remotion-skills` 由 core 下调为 standard——core 要求「协议清晰可商用（非 UNKNOWN）」，二者上游协议均无法机读（GSAP 为自定义 Standard License，remotion skills 仓库无 LICENSE）。**核验工具修复**：`scripts/verify_upstreams.py` 的 `_request_json` 增加对 `http.client.HTTPException` 与 `JSONDecodeError` 的重试（此前大 README 的 `IncompleteRead` 不被 OSError 分支捕获，导致 11 条被误判为 `E_UPSTREAM_UNREACHABLE` 并写入 stars=0 的占位快照）；`tests/test_catalog_expansion.py` 的归档判定改为同时看 `status` 与 `max_tier`（2026-11-03 政策调整后归档观察档条目为 `needs-review` + `max_tier: blocked`，原判定会 KeyError）。快照最终以 `git ls-remote` 取 head_sha + GraphQL 事实整体重建为**单套 id 键、143 条**（118 verified / 25 needs-review / 3 archived），避免了 `--merge` 反复 rekey 产生的 `owner-name` 重复记录。**发现既有缺陷（未自行处置）**：`business-office/anthropics-office-skills` 与 `meta-skillcraft/agent-skills-spec` 指向同一 repo `anthropics/skills`，属库内重复收录，待维护者决定合并或差异化。
- **更新（2026-12-13）· CreatorHub 扩为 11 平台并重判协议**：`research-intel/creatorhub` 由「五平台内容管理面板」更新为「11 平台 AI 创作与矩阵运营工作台」。新增能力：首页个性化推荐流采集与选题去重、作品播放量与点赞量滑动窗口增长监控及预警（飞书 / 钉钉 / Bark / Telegram / Webhook 推送）、字幕直读 / ASR 语音转写 / 视觉 OCR 三层文案提取与 AI 结构化拆解（融合高赞评论，导出 TXT / SRT / Markdown / Excel）、节点式 AI 生图生视频无限画布（原生接入即梦 Seedance / 海螺 H3 / 可灵 / 中转网关，含角色与场景资产库、FFmpeg GPU 编译与剪映草稿导出）、跨平台错峰矩阵群发与本地 / 平台双草稿箱、全平台聚合私信与先审后发自动评论、独立 Profile / 代理池 / AdsPower 指纹浏览器免扫码托管、可配置风控中心、全局流式 AI 助手与本地只读 MCP Server；平台覆盖由 5 个扩至抖音 / 小红书 / 海外小红书（RedNote 四域名隔离）/ 快手 / 视频号 / 哔哩哔哩 / TikTok / Instagram / X / Facebook / YouTube 共 11 个，统一支持增长监控、汇总预览库、文案拆解与视频二创群发。**协议重判**：`UNKNOWN` → `LicenseRef-CreatorHub-Source-Available-NC`（自定义源码公开非商业许可：个人非商业免费；商业场景与内部生产环境不收授权费但须先取得作者书面确认，范围限内部自用、不可转让转授权；禁止付费分发、打包倒卖、去版权换皮套壳分发与商业 SaaS / 付费代管封装；协议不授予商标与专利许可）。指标 3.4k → **5.0k★**、最后推送 2026-11-16 → 2026-12-13，最新 v0.12.0（2026-12-11）。**评级 watch → standard**——原观察依据「协议未声明」已消解，其他风险转由 risk_notes 承载。同批核对发现口径不符：README 徽章写「Windows x64 | macOS | Linux」，但 v0.12.0 的 Release 资产仍只有 Windows x64 安装包与增量包，macOS / Linux 实际只能源码运行，已写入风险备注。数据版本 261213f。
- **更新（2026-12-13）· Design Studio 跟随上游到 v0.6.1**：`design-creative/design-studio` 的安装指令由 `git clone --branch v0.2.0` 更正为 `--branch v0.6.1`——上游 `installing.md` 已把官方安装流程固定到 v0.6.1，原条目仍指旧版属实质错误（照抄会装到 2026-11-13 的旧快照）。指标 168 → **221★**、最后推送 2026-11-13 → 2026-12-05，累计 10 个 release（v0.3.x → v0.6.1）。评级维持 watch：仍是 pre-1.0，目录结构与工作流在变。数据版本 261213g。

### 移除

- **移除（2026-12-13）· MediaCrawler 下架**：按收录标准「上游删库 → 移除」，下架 `research-intel/mediacrawler`。上游仓库已归档且 README 仅剩「该项目已永久停止维护，所有历史代码已彻底删除」，所有 clone / 安装指令均已失效；条目同日曾先降为观察档并加显著警示，最终决定移出以免把读者引向死链。原上游：<https://github.com/NanmiCoder/MediaCrawler>。目录总数由 143 减至 **142**（数据版本 261213j）。同类替代：`research-intel/creatorhub`（11 平台采集与矩阵运营）、`research-intel/crawl4ai`（LLM 友好爬虫）。
- **合并移除（2026-12-13）· agent-skills-spec 并入 anthropics-office-skills**：`meta-skillcraft/agent-skills-spec` 与 `business-office/anthropics-office-skills` 指向同一上游仓库 `anthropics/skills`，属「重复收录」。按维护者裁定合并为一条，保留 business-office 条目作唯一载体（其主用途是可安装的文档技能，技能格式规范作为第二消费面并入正文与「怎么安装」小节）；原 `agent-skills-spec` 的 id 与「Agent Skills 规范」名称转为新条目的别名，旧链接失效，检索仍可命中。目录总数由 142 减至 **141**（数据版本 261213j）。

### 新增

- **Freefall 语音与屏幕 Agent（macOS）（2026-12-17）**：收录 `agent-infra/freefall`（MIT）。★20.7k、fork 3.7k 的 macOS 语音 + 屏幕原生 Agent，自称开源版 OpenAI Skydive：按住 ⌃Space 说话，它持续看屏并把需求拆成逐行指令（`click` / `type` / `press` / `drag` / `scroll`），写完一行执行一行；规划模型一个 `vendor:model` 字符串任选（OpenAI / Anthropic / Gemini / OpenRouter / Ollama / LM Studio / vLLM，或免 Key 借 ChatGPT 订阅走 Codex CLI），另有快速决策模型判「在对我说吗 / 做完了吗 / 有风险吗」。形态为菜单栏 app（Swift，macOS 14+ Apple Silicon）+ Python brain：Dry-run / Background（默认，不动指针）/ Drive / Guide 四模式，无模型即时指令（scroll down、next tab、zoom in、press cmd+t 等）毫秒级直出，`--stt whisper-local` 本机转写，`freefall mcp` 向 Claude Code / Codex / Cursor 暴露 9 个工具，Live mode 为 preview。安装：一键脚本 `curl -fsSL https://walidboulanouar.github.io/freefall/install.sh | sh`（校验 SHA-256、免 sudo）、DMG 或 `make app` 源码构建；CLI 含 `freefall doctor` / `run --dry-run` / `--live` / `replay` / `bench`。注意 macOS 14+ Apple Silicon（Intel 不支持），Windows MSI 未签名、Linux AppImage 仅为 preview；DMG 未用开发者 ID 签名；运行中屏幕帧 / 语音 / 目标应用辅助功能文本会发给所选模型供应商（无遥测；可切 Private mode 或本地模型）；发送 / 删除 / 付款 / 输密码前先确认，其余操作不逐条确认，Esc 两次即可停止；MCP HTTP 绑 127.0.0.1 并要求 bearer token；2026-12-15 创建、两天即 20k star、当前 v0.2.0。评级：常规。
- **Open 3D Skills 网页 3D 与动效技能集（2026-12-17）**：收录 `design-creative/open-3d-skills`（MIT）。★774、fork 94 的九个编码 Agent 技能：`threejs-scene`（代码搭实时 3D 站点，含 60fps 起步场景）、`scroll-film`（滚动驱动短片）、`motion-assets`（先出带成本清单的资产生成规划）、`alpha-cutout`（透明视频）、`cursor-rig`（光标跟随角色绑定）、`exploded-view`（机器爆炸图 / 透视 / 剖切 / 标注）、`render-reel`（按参考片对拍的产品快剪）、`site-check`（无头 Chromium + WebKit 三尺寸检查）、`frame-capture`（虚拟时钟 60fps 帧级录屏）。安装：`npx skills add Moh4696/open-3d-skills`（Node 22.20+），支持 `--skill` 单装、`-g -y` 全装与 `npx skills update`；另有 Claude Code / Codex 插件市场、Gemini CLI 扩展与 `install.sh`（clone 到 `~/.open-3d-skills` 后软链，支持 `--uninstall`）。脚本需 Python 3.9+（Playwright / Pillow / NumPy / OpenCV，需 `playwright install chromium webkit`）与 ffmpeg；`scroll-film` / `motion-assets` / `alpha-cutout` / `cursor-rig` 需自备任意图像或视频生成服务与 Key。注意仓库描述写 Eight 而 README 与 `skills/` 实为 9 个；`curl ... | bash` 为远端脚本；2026-10-31 创建、最后推送 2026-11-30。评级：常规。
- **cc-blender-skill Blender 3D 创作技能插件（2026-12-17）**：收录 `design-creative/cc-blender-skill`（MIT）。★255 的 Agent 技能插件（v1.4.0）：30 个可链式加载技能把自然语言需求变成 Blender Python，经官方 Blender Lab MCP（Blender ≥5.1 + 插件 + 独立 MCP 进程）或 ahujasid blender-mcp（Blender ≥4.0）执行；编排器 `text-to-blender` 按意图加载建模 / 材质 / 灯光 / 摄影机 / 渲染 / 动画 / 导出 / 线框转 3D / 参考图锁形重建等子技能，另有参考图校验分析（mask、IoU、SSIM、bbox、叠加图）、`quality-refinement-autoloop`、Unreal 碰撞导出预检与 Multires 笼烘焙。安装：clone 仓库后把 `plugin/skills/*` 软链进 `~/.agents/skills`（或项目级 `.agents/skills`，拒绝覆盖同名），Claude Code 步骤见 `plugin/skills/text-to-blender/references/agent-hosts.md`；图像辅助脚本需 Python 3.9+（opencv-python / numpy / scipy / Pillow）。注意必须先自备 Blender MCP 后端，仅启用插件不够；上游仅实测 Blender 5.1.1 + Codex 走通全量检查，Claude Code 发现 / 路由、Blender 4.x 与 Unreal 导入未验证；质量边界作者自述（造型审美、真人脸、细金属高光仍需人工）；仓库描述写 10 技能而 README 与 `plugin/skills/` 实为 30 个；2026-04-27 创建、最后推送 2026-10-12。评级：常规。
- **MifBlender Blender 的 MCP 工具服务器（2026-12-17）**：收录 `design-creative/mifblender`（LicenseRef-MifBlender-Source-Available-1.0，GitHub 识别 NOASSERTION，已登记 `verification/manual-review.json` 人工复核）。★372、fork 38 的 Blender MCP server + 插件（v1.5.6）：759 个带类型校验的 `bl_*` 工具覆盖建模、材质 / UV、绑定动画、仿真、渲染合成与网格质量检查，先校验参数、后回读结果、一次调用一步撤销，`bl_compare_to_reference` 渲染对照参考图打分；默认 lean 工具包（`find_tools` / `mif_call` / `run_python`），`MIF_TOOL_PACKS=blender` 或按 33 个包组合加载。接入：`uvx mifblender-mcp setup` 自动发现 Blender 与 Claude Code / Cursor / Codex / Windsurf / VS Code 等客户端并安装插件、写 MCP 配置，另有 Claude Code 插件市场；全程本机（插件只监听 127.0.0.1:8792，令牌存 `~/.mifbridge/blender_token`）。注意协议分层：插件 MIT，MCP server 为自定义源码可见许可（含商业均可免费使用，但不得出售或再许可，只能原样按许可渠道分享、不得发布修改版，非 OSI 开源），随附手册 CC BY-NC-ND 4.0；`run_python` 默认开启可在 Blender 内执行任意 Python（可取消 Allow run_python）；`bl_gen_*` 仅对接自建 ComfyUI（`MIF_GENERATIVE=off` 可关）；`MIF_HINTS` 默认开启会在成功回复附带付费产品 MifBridge 推广（固定 `?ref=`、无用户信息，可关）；Windows 多版本实测、macOS 仅贡献者冒烟、Linux 社区测试；仓库描述写 741 工具而 README / 徽章为 759；若系统包管理器提供 `mcp` 2.x 须用 pip / uvx 建独立环境；2026-11-09 创建、发版频繁，仍处早期。评级：**观察**（非开源许可 + 较新 + 默认 run_python）。本批次目录总数由 141 增至 **145**（数据版本 261217a；同批刷新 4 条上游核验快照，全部 verified——MifBlender 经人工复核）。
- **FishBone 个人开发者多项目管理工作台（2026-12-13）**：收录 `business-office/fishbone`（LicenseRef-FishBone-Non-Commercial-1.0）。★24、fork 4 的桌面多项目管理工作台（Electron 39 + React 19 + better-sqlite3）：把项目、灵感、需求、BUG、版本迭代与 Obsidian 知识库收进同一个窗口——项目按分类归档并带 `.fishbone/project.json` 标识（丢失可检测修复）、灵感池支持月历与标签筛选及一键转需求（保留溯源）、需求与 BUG 共用一套表格与抽屉（来源 / 优先级 / 严重程度 / 状态 / 分类 / 标签 / 版本 / 关联灵感与附件，分页排序筛选在数据层完成）、版本迭代走正式 / 内测 / 公测双通道并生成三段式更新说明、知识库直接绑定 Obsidian Vault（Markdown 预览编辑、`[[双链]]`、标题导航、HTML / PDF / Office 只读预览，只读不搬）、`⌘K` 全局搜索覆盖文档与任务。安装：从 Release 取安装包（macOS dmg / Windows NSIS 或 portable / Linux AppImage，自带 Electron 与 SQLite，终端用户无需 Node 与数据库），macOS 未签名需 `xattr -dr com.apple.quarantine`。**MCP**：本地 Streamable HTTP 端点只监听 `127.0.0.1`、需 Bearer 令牌，Claude Code / Codex / Cursor / DSH 共用同一 URL；默认「允许写入」关闭，收录提议走右上角确认浮窗（默认 5 秒倒计时自动确认，可调可关），删除类操作进 Vault 的 `.trash`，知识库权限可按文件 / 文件夹加禁止读写锁（文件夹锁继承子项、只约束 MCP），知识库工具一律用「项目 + 相对路径」不返回绝对路径。注意协议为 FishBone 非商业许可 v1.0（源码可见非 OSI 开源）：个人学习研究教学与非商业项目可免费使用修改分发并须完整保留协议与版权声明，在公司团队经营、生产交付、收费产品或服务、SaaS / 托管 / 外包交付、商业衍生产品中使用须事先取得作者书面授权，协议不授予商标与专利许可；Linux AppImage 上游标注「已配置目标、未在本仓库验证」；2026-11-27 创建、★24 社区极小，属早期项目。评级：**观察**（新收录 + 非开源协议 + 社区极小）。目录总数由 142 增至 **143**（数据版本 261213h）。
- **Vibe 知识大赏短片 Skill（2026-12-13）**：收录 `design-creative/vibe-knowledge-film`（MIT）。★2.0k、fork 165 的抖音「Vibe 知识大赏」短片生产技能：作者拆解市面爆款后归纳两条画风——`C` 夜曲（深色空间、连续缩放摄影机、图形点阵演示抽象机制，适合科学原理）与 `B` 寓言（三层视差插画舞台、色块角色，适合心理与行为逻辑）；给选题或写好的文案即出字幕稿与分镜表，先给 30 秒样片与关键帧拼图，确认节奏再出全片；引擎为 Canvas + JavaScript 逐帧绘制，驱动本机 Chrome 无头截帧、FFmpeg 压片并混音，音效按画面事件自动配，字体统一用 SIL OFL 开源字体。安装：`git clone` 进 `~/.claude/skills/vibe-knowledge-film` 后 `pip install -r requirements.txt`、`python -m playwright install`、`python engine/get_fonts.py`（字体不入库须联网拉一次），前置需本机已装 Chrome 与 ffmpeg；手动建工程走 `new_film.py <目录> --world C|B`，预览 `render.py --serve`，拼图 `render.py --sheet 16`。注意 LICENSE 末尾明确「参考片内容不在上述许可之内」，复刻所用爆款视频的版权不随 MIT 授予；只内置两套画风，题材不匹配时效果会打折；工程目录必须建在用户自己的项目里、不可建在 skill 目录内；2026-10-06 创建、2026-12-02 最后推送。评级：常规。目录总数由 138 增至 **139**（数据版本 261213b）。
- **花叔 Art in Motion 艺术动画 Skill（2026-12-13）**：收录 `design-creative/huashu-art-motion`（MIT）。★8.7k、fork 837 的「用代码让画动起来」技能：36 种艺术风格（4 万年前洞穴壁画到 8-bit 像素）+ 9 种解说动画语法（白板讲关系、Vox 式图形拼贴、长卷穿越等）+ 8 类参数化片段，同一场景换风格不换构图；不喂提示词给视频模型，而由编码 Agent 按风格规范逐帧写画面，风格稳定可复现、不烧生成额度；随仓库附带旁白的完整影片代码快照与全风格 demo（MP4 走 Release v1.0.0），凡高画布内笔触方向取自原画的 structure tensor，示例名画为 The Met Open Access 的 CC0 原件。安装：`npx skills add alchaincyf/huashu-art-motion`，或克隆到 `~/.claude/skills/`；出片仍需编码 Agent + 无头浏览器 + ffmpeg。注意技能正文与多数参考文档是中文（README 有英 / 印尼 / 日文导读但技能本体不翻译）；presenter-led finance explainers 只给语法卡与代码快照，需自带人物素材；换用自有素材时版权与商用授权自负。被 Open Design 的 motion-design 技能作为设计源收录（保留 MIT 与上游链接）。2026-10-06 创建、2026-12-11 更新至 v1.3.2（6 个 release）。评级：常规。目录总数由 139 增至 **140**（数据版本 261213c）。
- **Vibe 知识大赏知识短片管线（2026-12-13）**：收录 `design-creative/vibe-knowledge`（MIT）。★1.2k、fork 162 的端到端知识短片管线（Claude Code 技能）：一个知识点 → 一条有旁白、每句有出处的精品短片，流程为选题 → 查证 `facts.md`（数字 / 人名 / 年份 / 引文均须有来源、分歧并列两说）→ 写旁白 → MiMo 配音（逐字对齐 + 回读校验 + 人声后期）→ three.js 逐帧渲染 1080p60 → 质检（接触表、OCR 回读对照 facts.md、响度、冻结检测、BGM 检测）→ 发布包，中间设三道确认关口；内置 44 套风格 / 8 个家族（东方、暗场概念、游戏、剪辑纪实、明亮流行、图解设计、印刷与纸、电影感）、6 种母版（猜谜概念、两难选择、痛点原理、一条主线、闯关、六面轮转）与基础 / 增强两档（基础 0 积分纯代码 SVG 插画，增强只把关键镜头交 Renoise 生图，同一份 `film.js` 通用）。安装须同时装两个技能目录：`cp -R vibe-knowledge/skills/{vibe-knowledge,ai-teardown} ~/.claude/skills/`，并自建 venv（numpy / scipy / pillow / playwright + chromium-headless-shell）设 `CINE_PY`，另需 ffmpeg。注意 OCR 质检依赖 macOS 自带 Vision 与 `swiftc`，跨平台能力上游未声明；MiMo 密钥只放环境变量或 `~/.config/ai-teardown/mimo.env`，勿写进项目文件；默认音色为仓库自带 AI 合成声（非真人），克隆音色仅限本人或已授权声音；增强档依赖第三方 Renoise MCP（约 8 积分 / 段）；内置 BGM 为强制项，缺则按片长自动裁剪补齐、自定义整段配乐会被停用。2026-10-28 创建后同日最后推送、此后无更新，故按观察档收录。评级：**观察**（维护状态待观察）。目录总数由 140 增至 **141**（数据版本 261213d）。
- **Hypit 病毒视频克隆引擎（2026-12-13）**：收录 `design-creative/hypit`（LicenseRef-Hypit-Modified-Apache-2.0）。★33.2k、fork 3.9k 的「让 AI Agent 克隆爆款视频」系统：给 Agent 一套做视频的语言与系统，丢进一条病毒视频即把素材、字幕、B-roll 与特效整体复刻成可反复运行的工作流；核心创新是**以词为锚而非时间码为锚**，换文案 / 语言 / 人物无需重排时间轴；自带 SVML 标记语言 + DSL + 编译到 FFmpeg 的链路，另有插件系统与 monorepo；克隆只是入口，也可从模板起步或直接描述想要视频让 Agent 从零写工作流；生成模型可选——纯代码渲字幕 / 动效 / 画面可零生成费用，要更强画面再接 Seedance / GPT Image；官方示例用 64 个无头 Chromium 进程并发渲一条 20 秒片，`examples/` 覆盖 UGC 与播客并附 `reference.svml`。安装：`npx skills add hypit-ai/hypit -g`，首次使用时 Agent 检查并准备可执行文件；需 Node 22.15+ / pnpm 10.33。注意协议是「Apache-2.0 + 附加条件」的自定义许可（GitHub 识别 NOASSERTION）：自有组织内部使用（含为自有客户做的商业项目）与单租户自托管免费，但多租户 SaaS / 托管服务化、带商业收益的再分发均须获 Hypit.AI 书面授权，分叉后发布须沿用同一许可，且不得移除 CLI / 运行报告 / 清单中的名称、LOGO 与版权信息；产出物（视频 / 音频 / 图像 / 清单）归使用者，第三方模型生成素材另受其条款约束。CLI 未上 npm registry，仅 GitHub Release 提供 `hypit-hypit-*.tgz`。2026-07-29 创建、2026-12-13 仍在推送，v0.3.8 / pre-1.0。评级：常规。目录总数由 141 增至 **142**（数据版本 261213e）。
- **Sculta 面向 Agent 的纯 Rust 无头 3D 建模引擎（2026-12-13）**：收录 `agent-infra/sculta`（GPL-3.0）。★22.1k、fork 1.7k 的纯 Rust 无头 3D 实体建模引擎（原生约 1.7 MB / WASM 约 0.8 MB），明确对标 headless Blender + `bpy` 的 953 MB 桌面栈：声明式 `Sculta-Pipe` 管道语言（`box | bevel | shell | cut`）配语义选择器（`vertical` / `top_rim` / `sides`），双精度多面体网格内核 + BVH 局部化布尔 + 共面简化 + 保持环倒角 + Catmull-Clark 细分，另含 `pipe` / `loft` / 螺旋 `thread` / `sweep` / `text3d` / 线性与径向阵列；几何事实提取 `features(part)`（平面、孔、凸台、对称性、壁厚分位）、三维间隙 `clearance(a,b)`、二维截面 `section(part,z)`、确定性工艺 lint 与装配接触图；零 GPU 四视图 studio PNG（约 20–75 KB / 约 2.8 ms）与带尺寸标注的矢量 SVG 工程蓝图；导入 `.glb` / `.obj` / `.stl` 与 QEM 减面，导出 `.glb`（PBR + LSCM UV）、解析式 B-Rep ISO 10303-21 `.step` AP214、`.3mf` / `.stl` / `.obj` / `.svg` / `.png` 与导出专用 `.blend`（走可选 Blender bridge），并声明单位（`units("mm")`）；三种接入面为 `sculta` CLI、`sculta-mcp` 四工具 MCP 服务（`eval` / `inspect` / `tx` / `export`，schema 约 900 token）与 `sculta-3d` npm WASM 库，另有可选 `sculta-server` HTTP worker crate。安装：`npx -y sculta-3d`（需 Node ≥ 18，跨平台 WASM）、`cargo build --release`（原生，支持本地 load 与 inspect）、或 Linux x86_64 / aarch64 静态 musl 二进制。注意 GPL-3.0-or-later（v0.4.2 起从 Apache 改为 GPL），修改后分发须开源；2026-12-02 创建、收录时仅约 11 天，v0.4.6 / pre-1.0 发版频繁，锁定版本使用；README 的 77–89 倍加速、token 少 3.49 倍、通过率 95.5–100%、内存省 16–36 倍均为上游自测未独立复现；预编译二进制只有 Linux，macOS / Windows 需自建或走 WASM；仓库从 Forma 更名 Sculta，release 资产仍名 `forma-*`、README 所写 sandbox zip 名与实际资产不符；WASM 版不支持本地 `load()` 与 `inspect`；strict 模式布尔依赖工具位移时以 `SCULTA_BOOLEAN_APPROXIMATE` 退出（exit 3）且不写产物；上游 `docs/agent-setup.md` 会指导改写 MCP 客户端配置，执行前须逐条确认。评级：**观察**（新收录、pre-1.0 快速迭代，未做独立实测）。目录总数由 137 增至 **138**（数据版本 261213a）。
- **OpenBot 多 Agent 桌面工作台（2026-12-03）**：收录 `agent-infra/openbot`（PolyForm Noncommercial 1.0.0）。★13.8k、fork 1.3k 的本地优先多 Agent 桌面工作台：每个 Agent 独立工作区与持久会话，经 ACP 统一接管 Codex / Claude Code / Grok / OpenCode / Gemini（Antigravity CLI）/ Cursor / Cline / Kimi / Devin / GitHub Copilot / Mistral Vibe / Hermes 等 CLI，也支持自定义 OpenAI 兼容端点与 ACP Agent；FIFO 消息队列（暂停 / 恢复 / 崩溃安全持久化）、Agent 间消息与文件传输、带任务归属的共享频道、内嵌浏览器与可选 Computer Use（cua-driver）；按 Agent 监控上下文并在长会话前自动压缩；Agent 可把流程沉淀为本地 Skill 库，Marketplace 浏览团队技能，支持从 Grok Bot 导入；桌面安装包覆盖 macOS 13+ / Windows 10+ / Linux AppImage，另有 Ubuntu 常驻服务器（systemd）、Docker 镜像与 Nix 包，团队服务器可从 iPhone / 浏览器端（openbot.run/app）接入。注意 PolyForm Noncommercial 1.0.0 仅限非商业用途，商用须获授权；Agent 默认 `danger-full-access` + `approvalPolicy: never`，首次同意后不再逐操作确认，只跑可信任务；本地优先不等于离线，内容会发给所选模型供应商，账号 / 托管服务器 / 产品分析属官方云组件；Ubuntu 23.10+ / Debian 13 需 AppArmor profile；2026-08 创建、v0.82 每日发版。评级：常规。目录总数由 135 增至 **136**（数据版本 261203a）。
- **Orca 多 Bot Agent 编排 IDE（2026-12-03）**：收录 `agent-infra/orca`（MIT）。★152k、fork 9.8k 的开源 Agent IDE：在自己订阅上跑一队 Bot，支持任意 CLI Agent（官方列 30+ 种，Claude Code / Codex / Grok / Cursor / Copilot / OpenCode / Kimi 等），worktree 并行隔离，协调 Agent 拆分任务并启动 worker 汇总；Orca Bots 可从 Slack / Linear / GitHub 领活并交付已测试 PR，带计划任务与触发器，人格 / 记忆是可编辑的 `SOUL.md` / `MEMORY.md`；Diff 逐行批注回传 Agent，从 diff 起草提交与 PR；运行位置覆盖本地 / SSH / 自建 Remote Orca Server（`orca serve`）/ 云 VM，iOS / Android 手机端配对；Orca CLI 随桌面端安装并配官方 `orca-cli` 技能，另有插件市场。安装走官网下载、Homebrew（`brew install --cask stablyai/orca/orca`）或 AUR（`stably-orca-bin`）。注意不含模型额度，费用按你的订阅 / Key 计；Bot 接入 Slack / Linear / GitHub 会自动改代码提 PR，需最小权限授权；远程与云 VM 跑在自有账号上（官方不卖托管 VPS）；默认收集匿名使用数据可退出；2026-03 创建、每日发版（v1.4.287）。评级：常规。目录总数由 136 增至 **137**（数据版本 261203b）。

---

## 2026-11

### 发布

- **发布（2026-11-04）**：四条目收录批次（shadcn-ui / awesome-reverse-engineered / animate-ui / 岛仔 Daozai）、协议桶修复与上游归档核验政策调整经 PR #81–#83 合入 `dev`、PR #84 发往 `main`；线上站点由 `deploy.yml` 自动发布，数据版本 `261104a`，共 115 条。
- **发布（2026-11-06）**：五个新条目（BoardUI + HeroUI / beUI / Libraries.dev / Bencho 批次）经 PR #86/#87 合入 `dev`、PR #88 发往 `main`；线上站点由 `deploy.yml` 自动发布，数据版本 `261106b`，共 120 条。
- **发布（2026-11-07）**：BISHENG 收录经 PR #90 合入 `dev`、PR #91 发往 `main`；线上站点由 `deploy.yml` 自动发布，数据版本 `261106c`，共 121 条。
- **发布（2026-11-07 · README 修复）**：README 嵌套冲突标记清除、entries 徽章更正为 121，index-check 触发路径补 `README.md`，经 PR #93 合入 `dev`、PR #94 发往 `main`；线上站点由 `deploy.yml` 自动发布，数据版本不变 `261106c`，共 121 条。
- **发布（2026-11-16）**：13 个新条目（CreatorHub / Sherlock / MonkeyCode / Design Studio / PilotDeck / Public APIs / Claude Code Game Studios / Lightpanda / FreeToken / sc-datav / NovelToGame / 江山时序 / OpenMausBot）经 PR #96 合入 `dev`、PR #97 发往 `main`；线上站点由 `deploy.yml` 自动发布，数据版本 `261116m`，共 134 条。

### 结构

- **上游归档核验政策调整（2026-11-03）**：`upstream-refresh` 夜检自 2026-11-03 起连续失败，根因是 `deepseek-pp`（zhu1090093659/deepseek-pp）与 `openscreen`（siddharthvaddem/openscreen）两个上游仓库被作者归档，核验无条件判 `blocked`（E_REPO_ARCHIVED）并以非零退出。两条目 2026-10-28 已降为 `watch` 观察档且 risk_notes 注明。本次按「归档 → 降观察」的收录政策调整 `scripts/upstream_verify.py`：**条目已处观察档时，上游归档只记 needs-review 提醒，不再阻断夜检**；非观察档条目归档仍判 blocked。附回归测试锁定该分支。

### 新增

- **shadcn/ui 组件库（2026-11-03）**：收录 `design-creative/shadcn-ui`（MIT）。★127.2k 的「组件源码复制进你项目」前端组件库：React + Tailwind CSS，可访问性默认值齐全，无 npm 包、代码归使用者所有，CLI `npx shadcn@latest init / add` 按需添加，AI 编码时代事实上的 UI 底座。注意组件升级不自动、需手动同步。评级：常规。
- **awesome-reverse-engineered 逆向工程开源工具索引（2026-11-03）**：收录 `dev-engineering/awesome-reverse-engineered`（MIT，数据 CC0）。★1.15k、17,726 个逆向成果索引：游戏反编译、IoT/硬件、非官方 API 客户端、文件格式等 20 分类，带搜索站、Agent 技能（`npx skills add`）与 MCP 服务端，每晚自动刷新；关联 rea / reverse-skill。注意收录的是索引而非工具本体，非官方客户端合规自担。评级：常规。
- **Animate UI 动效组件库（2026-11-03）**：收录 `design-creative/animate-ui`（MIT + Commons Clause，`LicenseRef-MIT-Commons-Clause`）。★4.86k 的动效基元库：为 Radix UI / Base UI / React Aria（Vue 侧 reka-ui）提供 API 完全一致的 Motion 动画版，换 import 即生效；CLI codemod 一键动画化已装 shadcn/ui 组件，随仓库附 Agent 技能。注意 Commons Clause 禁止单独/打包转售组件本体；codemod 原地改写文件，先提交工作区或 `--dry-run` 预览。评级：常规。本批次经 PR #81 合入 `dev`，目录总数由 111 增至 **114**（数据版本 261103b）。

- **岛仔 Daozai 桌面信息岛（2026-11-04）**：收录 `business-office/xiaotang-daozai`（MIT）。★138 的 Rust + egui Windows 桌面信息岛：贴顶小刘海收展自如，聚合音乐歌词与媒体控制、邮件验证码一键复制、工作日历（飞书/钉钉/企业微信 CalDAV）与邮件日程、待办提醒、专注/饮水计时、文件置物架与 AI 额度圆环（Codex / Claude / Kimi / Grok / Gemini 多账号）；数据留本机、密码走 Windows 凭据管理器。注意未做商业代码签名，安装前用 SHA256SUMS 核对；钉钉/企业微信日历尚未完成真实账号验收；仅 Win10/11 x64。评级：常规。目录总数由 114 增至 **115**（数据版本 261104a）。
- **BoardUI 智能体界面设计系统（2026-11-06）**：收录 `design-creative/boardui`（MIT）。★1.03k 的面向 Agent 产品的 React 设计系统：聊天 / 思考态 / Agent 日志 / 输入框与仪表盘表格卡片同属一套视觉语言，69 个免费组件以源码进项目（`npx boardui add`），React Aria + Tailwind v4、400+ 语义令牌、明暗与 RTL 支持；仓库首页即可跑的 AI 聊天（BYO Key、服务端流式），自带 MCP 服务端、Agent 技能与 `AGENTS.md` 规则；关联 shadcn-ui / animate-ui。注意仓库自动生成、不接受 PR，首页聊天对拿到 URL 的人开放、须给 Key 设花费上限。评级：常规。目录总数由 115 增至 **116**（数据版本 261106a）。
- **HeroUI React 组件库（2026-11-06）**：收录 `design-creative/heroui`（Apache-2.0）。★31.1k、248 位贡献者，前身 NextUI：89 个组件走 npm 依赖模式，可访问性用 React Aria、样式用 Tailwind CSS v4 纯 CSS（v3 起免 Provider 包裹），最新稳定 v3.2.7；配 `heroui-cli` 脚手架 / 升级 / 体检、MCP 服务端、官方技能与 `AGENTS.md` 生成。注意硬约束 React 19 + Tailwind v4；v2→v3 破坏性变更大且不可共存；npm 残留 alpha/rc 标签。评级：常规。
- **beUI 动效组件库（2026-11-06）**：收录 `design-creative/beui`（MIT，仓库名 `starc007/ui-components`）。★1.93k 的动效件注册表：109 项分动效 / 区块 / Agent 组件 / 图表 / casino 五类、156 个可安装 slug，基于 motion 12，经 shadcn 兼容 registry 以 `npx shadcn@latest add @beui/<slug>` 拷源码进项目，另有 Agent 技能与托管 MCP。注意无 npm 版本可锁；casino 组件有合规风险；单人主导。评级：常规。
- **Libraries.dev AI 界面效果库（2026-11-06）**：收录 `design-creative/libraries-dev`（代码 MIT）。★4.61k 的 AI 界面效果 monorepo：`border-beam` / `thinking-orbs` / `liquid-gooey` / `voice-glow` 等 10 个已发布 npm 包，几乎零运行时依赖；配套 Agent 技能按等待时长（<2s / ≥2s / >3s）决定反馈效果，另有 CLI 与 MCP。注意 `.mfxl` 模型文件按 LICENSE-MODEL 另授权（免费仅非商业，商用发布需订阅）；Pro / MCP 后端不可自托管；单人维护、0 已关闭 Issue。评级：常规。
- **Bencho 交互动效块与界面音效（2026-11-06）**：收录 `design-creative/bencho`（MIT）。★87 的新项目：46 个按悬停 / 拖拽 / 滑动 / 按压 / 输入 / 选择分类的交互动效块，`cp -r` 目录即用、不用 Tailwind；附 24 个 Web Audio 现场合成音效（单文件 7.8KB、零音频素材）。注意单人维护、无 release / tag / CI、PR 实际不合并（仓库由 bencho.dev 生成）；Pro 块与品牌名不在 MIT 范围。评级：**观察**（新收录、维护证据不足）。本批次目录总数由 116 增至 **120**（数据版本 261106b）。
- **BISHENG 企业级 Agent 平台（2026-11-06）**：收录 `agent-infra/bisheng`（Apache-2.0）。★12.1k、fork 1.99k 的开源企业级一站式 Agent 平台（数据元素出品）：任务模式主 Agent 拆单 + 子 Agent 并行 + Human in the loop、交付报告/PPT/Excel/Word 且引用可溯源；工作流支持成环 / 并行 / 批量；知识空间权限细到单文件（RBAC + ReBAC），另有频道订阅、统一模型管理、评测、数据集与 SFT、可免费私有化的高精度文档解析，信创适配 MySQL 与达梦 DM8，桌面客户端基于 DSH 协同。注意官方要求 8 核 / 32 GB 且附带 ES / Milvus / Onlyoffice，首个注册用户即 admin；统计看板、SSO/LDAP、高可用属商业版。评级：常规。目录总数由 120 增至 **121**（数据版本 261106c）。
- **CreatorHub 多平台内容管理工作台（2026-11-16）**：收录 `research-intel/creatorhub`（无 LICENSE，UNKNOWN）。★3.4k、fork 671 的本地多平台内容管理工作台：一个 Web 面板管起抖音 / 小红书 / 快手 / 视频号 / TikTok 的账号登录、作品与评论监控、关键词采集、素材下载、发布与私信管理；Python + FastAPI + SQLite，浏览器侧用系统 Chrome/CDP 或 Patchright，登录态、数据库与媒体全部留本机，提供 Windows 安装包（v0.2.7）与 `start.cmd` / `start.sh` 源码启动，首次运行自动备好虚拟环境与浏览器组件，入口 `http://127.0.0.1:8000`。注意仓库未附许可证、默认保留所有权利，商用或二次分发前先与作者确认；采集与发布依赖真实登录态，平台风控可能导致失效、账号风险自担；视频号仅限本账号内容，TikTok 仅支持单视频发布、不支持图文与直播；macOS 安装包被上游标注 UNTESTED。评级：**观察**（按「新收录且协议未声明默认 watch」规范）。目录总数由 121 增至 **122**（数据版本 261116a）。
- **Sherlock 用户名跨平台检索（2026-11-16）**：收录 `research-intel/sherlock`（MIT）。★112k、fork 13k 的 OSINT 用户名检索 CLI：给一个用户名即批量核查 400+ 社交网络是否存在同名账号，无需登录与 API Key；支持多用户名、CSV / XLSX / JSON 输出、`--site` 站点白名单、`--proxy` 代理、`--timeout` 超时、`--browse` 打开命中页，默认拉取上游最新站点清单、`--local` 用内置 `data.json`；`pipx install sherlock-project` / Docker / `dnf install sherlock-project` 三条安装路径，最新 v0.16.2（PyPI 已核对）。注意 OSINT 双用途，仅限公开信息与合法授权场景，不得用于骚扰或人肉；同名账号可能属于不同的人，结果需人工复核；数百站点并发请求易触发限流，批量查询建议代理与超时；`--nsfw` 默认关闭；上游提示 ParrotOS 与 Ubuntu 24.04 的第三方包已损坏，改用 pipx / uv / pip 或 Docker。评级：常规。目录总数由 122 增至 **123**（数据版本 261116b）。
- **百智办公 MonkeyAI 团队 AI 工作台（2026-11-16）**：收录 `business-office/monkeycode`（AGPL-3.0）。★5.2k、fork 782 的长亭科技开源企业级 AI 办公平台（原 MonkeyCode）：自然语言派活，AI 直接交付 PPT / 文档 / 表格、编程与设计成果；企业管理面板统一管理模型、知识库、技能、专家、MCP 与规则，带权限审计、用量统计与计费；支持 Web / Windows / macOS / Linux 客户端，可私有化部署（官方一键脚本最低 1 核 1 GB，或 `monkeyai/` 下 Docker Compose：`.env` 配库密码与初始管理员，`docker compose up --build`，入口 `:8080`）。注意 AGPL-3.0 修改后对外供服务须开源；一键脚本为官方域名 `curl | bash`，执行前先审阅；首次启动才建初始管理员，之后移除 `.env` 初始凭据并改库密码、生产配 HTTPS；数据存本机但外部模型 / MCP 会收到内容；远程执行中转默认开启、`runtime` 卷含身份私钥需备份；云电脑与技术支持属付费版、免费版最多 10 席；云端执行环境仍待统一人工验收。评级：常规。目录总数由 123 增至 **124**（数据版本 261116c）。
- **Design Studio 本地原型沙盒（2026-11-16）**：收录 `design-creative/design-studio`（MIT）。★168（2026-10 创建）的开源本地原型沙盒：把文件夹交给 Codex / Claude Code / Cursor，Agent 按 `AGENTS.md` 与技能适配器产出可交互 React 原型、线框、Mermaid 图与 Excalidraw 画布，设计系统、产品上下文与 Markdown 决策文档同放一处；自带浏览器预览，支持 Personal / Team 本地模式、Git 协作与静态站发布；安装固定 release v0.2.0，Git + mise（Node 24 / pnpm 12）后 `pnpm install --frozen-lockfile && pnpm dev`。注意早期 beta、模块与安装流程仍会变；Studio 不自带编码 Agent，需自备 harness 与账号；接受 mise 信任前先审阅 `mise.toml`；发布站无内置登录，私密访问取决于托管平台；纯前端沙盒，接生产服务需额外开发。评级：**观察**（新收录且早期 beta）。目录总数由 124 增至 **125**（数据版本 261116d）。
- **PilotDeck 任务型 Agent 生产力平台（2026-11-16）**：收录 `agent-infra/pilotdeck`（AGPL-3.0）。★5.0k、fork 565 的 OpenBMB / 清华 THUNLP / ModelBest / AI9Stars 联合开源 Agent 操作系统：以 WorkSpace 隔离文件、记忆与技能，主打白盒可追溯记忆（可编辑 / pin / Dream Mode 整理并回滚）、按任务难度智能路由降本、Always-on 常驻后台执行；原生 MCP，插件体系含工具 / 技能 / 生命周期钩子 / 自定义记忆，Web UI / CLI / IM 前端一致；macOS / Linux 与 Windows PowerShell 一键安装（`pilotdeck`，入口 `:3001`）、源码 `corepack pnpm` 运行或 Docker Compose；配置写 `~/.pilotdeck/pilotdeck.yaml`，支持 OpenAI / Anthropic / Gemini / DeepSeek / Qwen / Kimi / MiniMax 与本地 Ollama。注意 AGPL-3.0 修改后对外供服务须开源；Node 硬约束 22.13+ 且 <23（`node:sqlite`）；一键脚本执行前先审阅；必须自备模型与 Key，常驻执行持续耗 token 需设预算；性能与降本为上游自报、未独立复现；迭代快。评级：常规。目录总数由 125 增至 **126**（数据版本 261116e）。
- **Public APIs 免费 API 合集（2026-11-16）**：收录 `dev-engineering/public-apis`（MIT，read 模式）。★499k、fork 56k、维护十年的免费 API 索引：50+ 分类约 2,400 条公开 API，每条标注 Auth / HTTPS / CORS，另附给 Agent 的 MCP Servers 表；上游 README 标注官方搜索站 publicapis.lol，支持按认证方式筛选、免 Key 专区与实时状态页；离线可 `curl` README 后用 `grep '^### '` 列分类、`grep '| No | Yes |'` 过滤免认证条目。注意索引条目会过期、下线、收费化或缩减额度，Auth / HTTPS / CORS 标注未必准确，接入前读官方文档与条款；免费不等于无限制；MIT 只覆盖清单，不覆盖各 API 数据与条款；README 含赞助内容。评级：主推。目录总数由 126 增至 **127**（数据版本 261116f）。
- **OpenMausBot 多 Bot 桌面 Agent 工作台（2026-11-16）**：收录 `agent-infra/openmausbot`（Apache-2.0，`enterprise/` 另授权）。★23.4k、fork 3.2k 的开源 Grok Bot 替代品：像聊天软件一样管理一队真实 Agent（本机 `claude` / `codex` / `grok` CLI），每个 Bot 独立人格、模型、记忆、电脑与已连接应用；本地 harness 服务 + `~/.openmausbot` 数据、审批卡、频道、Composio 500+ 应用、Boat 云电脑 / 本地 VM / 本机控制、定时与 Webhook 触发器、stdio MCP server、无界面 `openmausbot` CLI；桌面安装包覆盖 macOS 签名公证、Windows x64、Ubuntu 24.04 beta，源码需 Node 24 + pnpm。注意早期 v0.1.x 迭代快，Ubuntu beta、Wayland 禁本机控制、Windows 未签名；不自带模型需既有 CLI 登录，云电脑 / 应用 / 语音均为第三方付费服务；主机控制需显式开启并保留审批；CLI / 服务器模式部分密钥在 `config.json` 明文；与 xAI / Meta / OpenAI / Manus 无关联。评级：常规。目录总数由 127 增至 **128**（数据版本 261116g）。
- **Claude Code Game Studios 游戏工坊模板（2026-11-16）**：收录 `dev-engineering/claude-code-game-studios`（MIT）。★39.6k、fork 5.2k 的 Claude Code 游戏开发模板：克隆即得 49 个角色 Agent（制作人 / 设计 / 程序 / 美术 / 音频 / QA 等）与 99 个流程技能（`/start`、`/prototype`、`/next-step`、`/setup-engine`、`/create-stories`、`/cut` 等），从一轮提问、一页 `design/game-brief.md` 到 `prototypes/<name>/` 可玩浏览器游戏，自动无头浏览器验收并逐条核对简报；支持检查点回滚、调参面板、itch.io 分享版、长成 Vite + TS 工程、Web / Godot / Unity / Unreal 四引擎路线，`modes.rigor` 一键切换流程强度。注意只绑定 Claude Code；Python 3 与 Bash 是硬前提（缺失时设置静默回落 / hooks 全跳过）；必须从根目录启动，子目录会绕过 hooks 与 ask-first 权限；模板含 hooks / deny 规则，使用前读 `CLAUDE.md` 与 `.claude/settings.json`；每项目克隆一份、升级按 `UPGRADING.md` 手动合并；引擎路线尚未做对照测试。评级：常规。目录总数由 128 增至 **129**（数据版本 261116h）。
- **Lightpanda 轻量无头浏览器（2026-11-16）**：收录 `agent-infra/lightpanda`（AGPL-3.0）。★42.1k、fork 2.1k 的 Zig 从零重写无头浏览器：兼容 CDP 与 WebDriver BiDi，Puppeteer / Playwright 改连接地址即可驱动；官方自报基准 100 页内存 123MB vs 2GB、耗时 5s vs 46s；支持 HTML / Markdown / PNG / PDF / structured_data 抓取导出、代理、网络拦截、广告拦截、`--obey-robots`，另有内置 Agent 模式（多供应商 + PandaScript 无模型重放）、stdio / HTTP MCP 服务与官方 Agent Skill；稳定版 1.0.4，二进制覆盖 Linux x86_64 / aarch64 与 macOS，Docker 镜像暴露 CDP 9222。注意 AGPL-3.0 网络服务开源义务；Web 平台特性是子集，替换前先回归目标站点；无原生 Windows（仅 WSL2）；Linux 依赖 glibc（musl 不可用、arm64 要求 2.38+）；默认开遥测、默认不遵守 robots.txt；CDP / MCP 无内置鉴权勿公网暴露；Agent 模式会把页面内容发给模型供应商；性能数据为上游自报。评级：常规。目录总数由 129 增至 **130**（数据版本 261116i）。
- **FreeToken 边缘 MoE 推理引擎（2026-11-16）**：收录 `agent-infra/freetoken`（Apache-2.0）。★17.2k、fork 1.7k 的边缘 MoE 推理引擎（FlashML 出品，论文含 Song Han / Matei Zaharia / Ion Stoica 等）：GPU + CPU + 主机内存弹性协同，在游戏 PC 上跑 290B+ 开源 MoE；带宽自适应 CPU–GPU 协同、双缓冲 prefill、LRU 专家缓存、语义感知 KV 缓存、运行时弹性显存；支持 DeepSeek-V4.1-Flash / Qwen3.x / GLM-5.x / gpt-oss / Gemma-4 / MiniMax 等与 GGUF，暴露 OpenAI / Anthropic 兼容 API，`ft shell` 终端聊天、`ft launch` 一键接 Claude Code / Codex 等；桌面应用支持 Windows / Linux，CLI 需 Linux x86_64 + NVIDIA r580+（CUDA 13）与 Python 3.10+，`uv pip install "freetoken[accel]"` 后 `ft serve --model ...` 即可（默认 `127.0.0.1:1919`）。注意 CLI 仅 Linux、macOS 不支持、AMD WIP；权重数十至数百 GB，290B+ 依赖 offload，速度为主张未独立复现；引擎 Apache-2.0 但模型权重另有许可；服务无内置鉴权勿公网暴露；`ft launch` 会改写 Agent 配置（先 `--dry-run`）；项目迭代快、nightly 轮子需锁 URL。评级：常规。目录总数由 130 增至 **131**（数据版本 261116j）。
- **sc-datav 3D 地图可视化大屏（2026-11-16）**：收录 `design-creative/sc-datav`（Apache-2.0）。★2.6k、fork 504 的 3D 数据大屏模板：Three.js + React 19 + ECharts + D3-geo + GSAP，内置四川省地理轮廓与 demo0–demo3 四套页面，带动画飞线、侧边扫光、柱状 / 折线图联动、Leva 实时调参与 autofit 自适应；Vite（Rolldown）构建，Node 18+ / pnpm 8+，`pnpm install && pnpm dev` 即跑，构建产物可直接静态托管；配套 sat-hunter 生成轮廓贴图。注意只内置四川省，换省市需替换 GeoJSON / 轮廓 / 贴图；上游最后推送 2026-03（未归档、约 8 个月无更新）；图表为演示数据；3D + 多 ECharts 对低端设备有压力；地图数据可能另需审图与商用授权；hash 路由改 history 需同步 Vite base。评级：常规。目录总数由 131 增至 **132**（数据版本 261116k）。
- **NovelToGame 小说改编游戏技能集（2026-11-16）**：收录 `design-creative/novel-to-game`（MIT）。★1.1k、fork 150 的 5 技能合集（novel-game-analyze / game-design / game-build / game-qa / novel-to-game）：整本小说阅读并产出带章节引用的 `SOURCE_BIBLE`（事实分 immutable / adaptable / open / conflicted）、候选游戏方向与一击否决理由、概念 / 世界观 / 美术 / 玩法设计文档，按本机实际工具链（Three.js、Hunyuan3D、Blender、Canvas/WebGL、Godot/Unity）适配构建，最后做首次玩家盲测并留下覆盖 launch / render / input / coreLoop / outcome / restart 的 `qa/verification.json`；互动小说与互动影游为一等路线，语音可选；自带《西游记·三借芭蕉扇》与《金瓶梅·欲海账簿》（18+）两个可玩示例。安装：`npx skills add zenstory-ai/novel-to-game -g -y -a claude-code -s '*'`（Codex / Kimi Code 同理），调用 `/novel-to-game`，支持 quick 档。注意依赖自有 Agent 与模型额度、长流程耗 token；`-g` 全局安装；只能改编自有 / 授权小说，生成素材与配音授权自负；QA 只覆盖测过的环境。评级：常规。目录总数由 132 增至 **133**（数据版本 261116l）。
- **江山时序 中国历史交互地图（2026-11-16）**：收录 `research-intel/jiangshan-map`（GPL-3.0）。★6.3k、fork 704 的交互式中国历史地图集：战国（前 403 年）至当代，18 个历史时期、198 幅疆域快照，时间轴拖拽 + 多政权同屏 + 「Ghost Boundary」差异；点城市看 2,400 年政区沿革与在地事件，点人物看编号足迹与多人同途相逢，支持诗词 / 战役路线、地图猜城、`?year=&place=&person=` 深链与 `&embed=1` iframe 嵌入；另有零依赖 stdio MCP server（inspect_place / inspect_person / search_atlas）、Agent Skill、CLI 截图与 GeoJSON 导出。纯静态无构建：`python3 -m http.server 8000` 或 `docker compose up -d --build`（:8008）。注意疆域为近似示意、非权威边界；CHGIS 派生的郡 / 州 / 府图层禁止再分发，`--with-prefectures` 仅限本地学术非商用；GPL-3.0 修改分发需开源；古籍公版但现代译文可能另有版权；MCP / 截图读本地仓库且依赖本机 Chrome；静态站无鉴权。评级：常规。目录总数由 133 增至 **134**（数据版本 261116m）。
- **3AGameFactory 3A 游戏生成技能与资产框架（2026-11-17）**：收录 `design-creative/gamefactory-3a`（Apache-2.0）。★1.3k、fork 143 的 3A 游戏生成 Skill 与资产框架：Coding Agent 读 `agent_skills/setting_overview.md` 后先做章节规划与可玩白盒，再调用四层资产链路（`models/` → `operators/` → `pipeline/` → `agent_skills/`）生成图片与 T-pose、3D 物体与场景、动作、音频、CG 视频、玩法与 UI，落地 UE5 / Blender / Unity / Godot 4 / three.js 五引擎；模型可走云 API（Tripo / Meshy / Seedream / Seedance / SeedAudio / MiniMax）或本地权重（TRELLIS 2 / Qwen Image Edit / WorldMirror / Puppeteer + MoMask 等，需 GPU）；自带无 GPU 的 CPU 冒烟契约与「白盒 → QA → 实玩录像」验收流程。注意框架不含托管服务，需自备 Agent、模型额度与目标引擎；本地权重路线要 NVIDIA GPU + conda + CUDA 12.4，环境脚本以 bash 为主；云 API 按量计费、内容发给第三方；仓库创建于 2026-07、无 release / tag，README 预告重大改版；Apache-2.0 仅覆盖本仓库，第三方权重（如 Woosh 为 CC-BY-NC）与素材许可各异；演示为上游录制、未独立复现。评级：常规。目录总数由 134 增至 **135**（数据版本 261117a）。

---

## 2026-10

### 发布

- **发布（2026-10-28）**：本次重界定经 PR #56 合入 `dev`、PR #57 合入 `main`；线上站点由 `deploy.yml` 自动发布，数据版本 `261028c`，共 96 条。
- **发布（2026-10-29）**：三个新条目经 PR #62/#63/#64 合入 `dev`、PR #65 发往 `main`；线上站点由 `deploy.yml` 自动发布，数据版本 `261029c`，共 99 条。
- **发布（2026-10-29，第二次）**：六条目批次与核验快照刷新经 PR #67/#68 合入 `dev`、PR #69 发往 `main`；线上站点由 `deploy.yml` 自动发布，数据版本 `261029e`，共 105 条，九个新条目全部 `verified`。
- **发布（2026-10-29，第三次）**：新条目收录（#71）与建库期陈旧文件清理（#72）经 PR #71/#72 合入 `dev`、PR #73 发往 `main`；线上站点由 `deploy.yml` 自动发布，数据版本 `261029g`，共 106 条。
- **发布（2026-10-29，第四次）**：五条目批次（mythpen / we-article / rea / reverse-skill / pentagi）经 PR #75–#78 合入 `dev`、PR #79 发往 `main`；线上站点由 `deploy.yml` 自动发布，数据版本 `261029k`，共 111 条。

### 新增
- **reverse-skill 安全技能路由包（2026-10-29）**：收录 `dev-engineering/reverse-skill`（MIT）。★43.7k 的装给 AI 代码客户端的安全技能路由包：遇到 APK / 二进制 / 前端 JS 加密 / CTF / 渗透目标时按 44 条路由规则（R0–R45）导向正确方法论与工具链（jadx、Frida、IDA、BurpSuite 等），带 175 例回归基准、Windows / Ubuntu 跨平台 CI、按需自举工具链与自动进化经验库，支持 Claude Code / Codex / Cursor / Cline / Kiro。`git clone` 后按平台刷新工具索引即可挂载。注意双用途能力——工作流强制先经 scope.md 登记授权范围才可对目标动手，勿绕过；商业工具须自行合法取得；Windows 主场；上游 2026-09-22 后暂无推送。评级：常规。
- **PentAGI 自主渗透测试 Agent 系统（2026-10-29）**：收录 `dev-engineering/pentagi`（MIT）。★32.7k 的自托管全自主渗透测试多 Agent 系统（VXControl 出品）：自然语言描述目标即自动规划执行，隔离 Docker 沙箱内置 nmap / Metasploit / sqlmap 等 20+ 工具，10+ LLM 供应商与本地模型（Ollama / vLLM），pgvector 长期记忆、可选 Neo4j 知识图谱、REST / GraphQL API、Grafana 监控与 PDF 漏洞报告；交互式 installer 一键部署（2 vCPU / 4GB 起步）。注意攻击性安全工具、上游明示仅限授权测试，沙箱务必与生产环境网络隔离；installer 需 Docker socket 权限（root 等价，生产建议 rootless）；Enterprise 版（插件 / MCP / 客户级报告）为另售商业版。评级：常规。目录总数由 109 增至 **111**。
- **REA Agent 逆向工程工具链（2026-10-29）**：收录 `dev-engineering/rea`（MIT）。★404k 的「逆向万物」统一 MCP + CLI 工具链：`npx rea-agents setup` 一键接入 Claude Code / Codex / Cursor / Gemini CLI 等，本地分析原生二进制、JS/Electron 应用、.NET、APK 与设备、固件、GPU 代码对象、模型文件（GGUF/safetensors）、EVM 字节码等 30+ 类目标，结论带证据与局限；原生深度分析可接 Ghidra / IDA / Hopper / Kuna，还支持把 Web 会话录制导出为 RL 训练环境。注意逆向属双重用途能力——官方定位仅限合法研究与自有 / 授权目标，破解盗版不在授权范围；商业分析工具（IDA / JEB 等）须自行合法取得授权；运行时分析以当前用户权限执行目标进程，敏感目标建议沙箱。评级：常规。目录总数由 108 增至 **109**。
- **We-Article 公众号文章生成工作台（2026-10-29）**：收录 `writing-docs/we-article`（无 LICENSE，UNKNOWN）。★16 的公众号文章生成工作台：材料解读 → 选题与方向 → 写作大纲 → 文章正文四阶段 Agent 工作流（接入 DeepSeek），风格学习引擎把手工介入沉淀为个人文风，成稿一键排版推送公众号草稿箱，文章统计联动反哺；Node 自托管 Web 工作台（Node ≥ 22.12）。注意仓库未附许可证、默认保留所有权利（核验状态 needs-review / E_LICENSE_UNKNOWN），商用与二次分发前先与作者确认；推送与统计需公众号 API 权限；部署务必设置 APP_PASSWORD 与随机 SESSION_SECRET。评级：**观察**（按「新收录且协议未声明默认 watch」规范）。目录总数由 107 增至 **108**。
- **Mythpen AI 小说写作台（2026-10-29）**：收录 `writing-docs/mythpen`（GPL-3.0）。★74 的本地优先 AI 辅助小说写作桌面应用（Tauri 2 + React 19）：角色 / 关系 / 伏笔 / 爽点 / 世界观 / 时间线一体管理，AI 写作分六步引导与协作共写两种模式（OpenAI / Claude），TXT/EPUB 导书自动拆卷章并反向构建设定与叙事记忆，爽点看板规划打脸反转节拍，8 语言界面，数据存本机 SQLite（`~/.mythpen/`）无需云端。官网 / Releases 提供全平台安装包，源码构建需 Node ≥ 20 + pnpm ≥ 9（桌面模式另需 Rust）。注意 GPL-3.0 修改分发需开源；AI 导书会上传文本至所配服务商；项目尚处 v0.0.x 早期、迭代快。评级：常规。目录总数由 106 增至 **107**。
- **Background Removal JS 浏览器端抠图库（2026-10-29）**：收录 `design-creative/background-removal-js`（AGPL-3.0）。★7.4k 的 IMG.LY 开源抠图库：ONNX Runtime + ISNet 分割模型在浏览器 / Node.js 本地推理，图片不上传、无按张计费，`npm install @imgly/background-removal` 一行接入（浏览器包需 peer 依赖 onnxruntime-web@1.21.0，Node 端用独立包 background-removal-node），支持前景 / 背景 / 蒙版三种输出、WebGPU 加速与量化小模型，模型资产默认 IMG.LY CDN 托管、可自托管。注意 AGPL-3.0——闭源商业集成需购买授权或按协议开源；首次运行需从默认 CDN 下载约 40–80MB 模型；上游最后推送 2025-07、更新放缓但未归档。评级：常规。目录总数由 105 增至 **106**。
- **House Plan Designer 户型图设计器技能（2026-10-29）**：收录 `design-creative/house-plan-designer`（MIT）。★217 的 Agent Skill：一张户型图（图片 / PDF / CAD DXF）交给 Agent，自动量墙识图、补全门窗房间与家具水电，生成双击即开的单文件 HTML 装修设计器——2D 布置、3D 漫游、五类管线自动排布分开导出、光线追踪出图、导出国标 DXF 施工图，离线可用；也支持整套 CAD 布置图还原办公 / 商业楼层。注意上游建议不要用豆包等弱工具型模型跑满血流程，算量报价仅供参考。评级：常规。
- **WeDraft 公众号排版技能（2026-10-29）**：收录 `writing-docs/wedraft`（MIT）。★37 的小哈公社公众号 Markdown 排版工具：网页 / macOS / CLI / MCP / Skill 五形态共用排版核心，七款模板一键换风格、双向实时预览、复制前问题检查；AI 一句话排版成微信富文本，只管排版不自动发布。注意公开网页版为测试版（源码准备 0.2.0），安装器当前支持 macOS / Linux。评级：常规。
- **Slate（场记）短片制作与拉片工作台（2026-10-29）**：收录 `design-creative/slate`（MIT）。★51 的本地 Web 工作台：分镜 JSON 为唯一制作数据，制作线（剧本 → 角色 → 素材 → 分镜 → 镜头 → 三层视频）与拉片线（影片解构、台词 OCR/ASR、逐帧提取、深度动作）双主线，接本地 ComfyUI 与云端 API，数据全存本机。注意目前主要支持 Windows 本机部署，Python 需 uv 固定 3.12 锁文件，服务监听 0.0.0.0:8775 勿直接暴露公网。评级：常规。
- **BeefTV AI 原生视频创作工作台（2026-10-29）**：收录 `design-creative/beeftv`（BeefTV Source Available License 1.0）。★1.9k 的 AI 原生视频创作工作台：自由画布连接创意、模型与素材，Agent 贯通分镜到成片，Skills 市场扩展方法、工作流复用过程，桌面版（macOS / Windows）本地优先。注意非标准开源协议——个人 / 学习 / 组织内部使用（含交付创作成果）免费，对外提供托管 / API 服务需商务授权（GitHub 识别为 NOASSERTION，以 LICENSE 原文为准）。评级：常规。
- **芋道 ruoyi-vue-pro 快速开发平台（2026-10-29）**：收录 `dev-engineering/ruoyi-vue-pro`（MIT）。★40.1k 的 Spring Boot 快速开发平台（RuoYi-Vue 全新 Pro 版）：RBAC / 数据权限 / SaaS 多租户 / Flowable 工作流 / 支付 / 商城 / CRM / ERP / AI 大模型 / IoT 等模块开箱即用，代码生成器一键出前后端，JDK8 / 17 / 25 三条分支，支持达梦等国产数据库（信创）。注意完整版体量大，建议裁剪到精简版 yudao-boot-mini 起步。评级：常规。
- **Plane 开源项目管理平台（2026-10-29）**：收录 `business-office/plane`（AGPL-3.0）。★61.6k 的 Jira / Linear / ClickUp 开源替代：工作项、周期、模块、看板与甘特图、项目文档、收件箱分诊一体，API 与 Webhook 齐全；自托管提供 Docker Compose 与 Kubernetes 部署及实例管理面板 God Mode。注意 AGPL-3.0——修改后对外提供网络服务需开源修改版本。评级：常规。目录总数由 99 增至 **105**。
- **Answer me with HTML 网页讲解技能（2026-10-29）**：收录 `design-creative/answer-me-with-html`（MIT）。★4.6k 的 Agent Skill，让 Agent 用一页可读的 HTML 回答复杂问题：模型只写 Markdown 草稿，技能内置 CLI 约 50ms 渲染成带 SVG 图解、对比表格与时间线的单文件离线页面；上游基准显示写页 token 约为手写 HTML 的 1/8、约 2.6 倍速，一行可答的小问题仍返回一行回答，另支持 3Blue1Brown 风格讲解视频。`npx skills add QingYunA/answer-me-with-html` 一条命令装入，适配 Claude Code、Codex、Cursor、OpenCode、Pi、DeepSeek Harness。注意生成的页面落盘在 `~/.answer-me-with-html/pages/`（含提问与代码片段，注意隐私）；上游 2026-10-02 创建、迭代很快。评级：常规。目录总数由 96 增至 **97**。
- **GitNexus 代码知识图谱（2026-10-29）**：收录 `dev-engineering/gitnexus`（PolyForm Noncommercial 1.0.0）。把代码库静态分析成符号、调用、依赖与执行流的知识图谱，Agent 通过 MCP 工具（`query` / `impact` / `trace` 等）、CLI 或网页图浏览器查询，回答「谁调用这个函数」「改动影响什么」时有真实代码依据；`npx gitnexus analyze` 一条命令建索引，`setup` 支持 Claude Code、Cursor、Codex、Qoder 等编辑器。注意 PolyForm Noncommercial 仅限非商业用途；默认 `analyze` 会改写仓库内 AGENTS.md / CLAUDE.md 并注册 hooks（`--index-only` 可只建索引）。评级：常规。目录总数由 96 增至 **97**。
- **OpenCodeReview AI 代码审查 CLI（2026-10-29）**：收录 `dev-engineering/open-code-review`（Apache-2.0）。★48.8k 的阿里巴巴官方开源 AI 代码审查 CLI（Go 编写、npm 分发，内部验证两年后开源）：确定性流水线兜底文件选取、智能打包与规则匹配（内置 NPE、线程安全、XSS、SQL 注入等多语言规则集），LLM Agent 负责动态决策与上下文检索，产出行级精准评论；官方 AACR-Bench 基准显示同模型下精度与 F1 显著高于通用 Agent、token 约为其 1/9（召回率有意调低换低噪音）。`npm install -g @alibaba-group/open-code-review` 安装，`ocr config` 配置模型端点，支持工作区 / 分支区间 / 单提交评审与 `ocr scan` 全文件扫描、delegation 模式（无需配 LLM）与 Claude Code、Codex、Cursor、Kimi Code 集成。注意 diff 会发送到所配置的 LLM 服务商，涉密仓库先做合规评估。评级：常规。目录总数由 96 增至 **97**。
- **Onetake 一镜到底连贯动效视频技能（2026-10-28）**：收录 `design-creative/onetake`（PolyForm Noncommercial 1.0.0）。★3.4k 的 Claude Agent Skill，让 coding agent 拍「一镜到底」的产品发布影片与功能演示：全程一个连续镜头，每个节拍从上一拍自然生长，由连贯性 oracle 逐帧验收，解决 AI 生成视频「切幻灯片」式硬切；八步流程（解构参考 → 概念 → 分镜 → 素材/UI → 合成 → 渲染 → 音效 → 校验），产出 4K60 带真实 UI、运动模糊与音效。注意 PolyForm Noncommercial 仅限非商业用途（商用请用同类 Apache-2.0 条目 video-shotcraft）；依赖 Python 科学计算栈 + playwright + ffmpeg + Node；上游 2026-09-26 创建，尚属新项目。评级：常规。目录总数由 95 增至 **96**。

### 更新

- **上游指标全量刷新（2026-10-29）**：`verify_upstreams.py --refresh` 全量刷新 105 条的核验快照，九个新条目（gitnexus、answer-me-with-html、open-code-review、house-plan-designer、wedraft、slate、beeftv、ruoyi-vue-pro、plane）首次纳入快照并全部 `verified`（verified 总数 97）；九条的 frontmatter `metrics` 同步至快照最新值。beeftv（自定义 Source Available 协议，GitHub 返回 NOASSERTION）与 gitnexus（PolyForm，GitHub 不可机器识别）按规范登记人工复核清单，按证据文件 blob SHA 校验。`blocked` 维持 2 条（deepseek-pp、openscreen 已归档），`needs-review` 剩 6 条均为上游无许可声明的已知存量。
- **4 条许可证按上游更正（2026-10-28）**：全量核验发现 4 条声明与上游 LICENSE 不一致，已按上游现状更新——`agent-infra/caveman` 整仓改为 Apache-2.0（原 MIT + BSL-1.1 拆分，上游已整仓开源）、`design-creative/directors-console` 由专有改为 MIT、`design-creative/toonflow` 由 Apache-2.0 改为 MIT；`agent-infra/codexplusplus` 保留 AGPL-3.0-only 的精确写法，核验器改为把 GitHub 返回的旧别名 `AGPL-3.0` 视为同一协议，不再误报冲突。
- **2 条已归档条目降为观察（2026-10-28）**：`agent-infra/deepseek-pp`、`design-creative/openscreen` 上游仓库已归档，评级由常规降为观察（watch）；openscreen 使用建议改为其社区 fork。
- **20 条许可证人工复核（2026-10-28）**：逐条对照上游 LICENSE 与 README，更正 4 条错误声明——`agent-infra/cc-haha` 改为自定义 Community Source License 1.0（原文案误标 MIT）、`design-creative/huobao-canvas` 改为 CC BY-NC-SA 4.0（误标 MIT）、`design-creative/bigbanana-ai-director` 以 LICENSE 全文改为 BigBanana Community License 1.0、`business-office/toolknit-desktop` 改为 PolyForm Noncommercial 1.0.0（上游 2026-10-14 换协议，原 Apache-2.0 不再适用）；`meta-skillcraft/agent-skills-spec` 因规范页与仓库均无许可声明改为 UNKNOWN。其余 14 条声明与上游一致，另有 6 条上游确实没有许可声明（保持 UNKNOWN）；这些条目因上游许可不可机器识别而保留 needs-review。分类置信度误报通过补齐关键词（`self-hosted`、`web-crawler`）消除。
- **人工复核清单（2026-10-28）**：新增 `verification/manual-review.json`，把 14 条「声明已核实、上游许可不可机器识别」的条目提升为 `verified`，推荐范围由 74 条扩到 88 条；判定按证据文件（LICENSE / README）的 blob SHA 校验，条目声明或证据内容一变即失效并退回 `needs-review`。另将协议分桶文案「商用授权」改为「商用需授权」，避免被读成必须付费。
- **核验状态对账（2026-10-28）**：修复多个条目指向同一上游仓库（`anthropics/skills`）时状态互相覆盖的问题，站点改为按条目 id 对账。
- **推荐技能改为在线优先（2026-10-28）**：根 `SKILL.md` 从「默认离线、联网需用户同意」改为「先联网核对最终候选的上游状态（归档 / 最近推送 / 许可证）」，网络失败时回退本地 `skills.json` 并在结果顶部明确提示原因与数据日期；在线核验只读公开元数据，不 clone、不安装。
- **推荐口径收紧（2026-10-28）**：观察期（`tier: watch`）条目只进清单、不进推荐；`skills.json` 新增 `stars` 字段，推荐打分把 star 量级作为弱权重（≥1000 +1、<50 −1）。

### 结构

- **陈旧文件清理与悬空引用修复（2026-10-29）**：对 8 月建库期遗留文件做引用链排查后清理——
  - **删除一次性规划文档** `docs/superpowers/`（plans/specs 三份，描述的「五分类 + SKILL.md 模型」架构已被 2026-10-28 目录重新界定取代，且无任何引用）；
  - **删除无引用的孤儿 schema** `scripts/schema/installable-skill.schema.json`、`upstream-snapshot.schema.json`（校验只加载 `meta.schema.json`，两文件全库无代码引用）；
  - **删除一次性筛选产物** `verification/replacement-candidates.json`、`selection-report.json`（2026-08-27 候选筛选的输入/输出快照，结果已在 CHANGELOG 留档；`select_candidates.py` 与 `verify_upstreams.py --candidates` 工具链保留）；
  - **删除孤儿配置** `mlc_config.json`（markdown-link-check 的配置，死链检查实际用 lychee + `.lycheeignore`）；
  - **删除 8 个 `entries/*/.gitkeep`**（各分类均已有条目，占位文件失效）；
  - **修复悬空引用**：根 `SKILL.md` 与 `agent-skills-spec` 条目的 `related` 指向 2026-08-28 已下架的 `superpowers` 条目，已移除；`report-issue.yml` 示例路径改用现行条目；
  - **术语归位**：`license-policy.md`、`THIRD_PARTY_NOTICES.md`、`CODE_OF_CONDUCT.md` 中指代条目文件的旧称 `SKILL.md` 更正为 `ENTRY.md`（根目录 `SKILL.md` 本身的指称不受影响）；README 去掉过期的条目数硬编码。

- **预览站与仓库维护优化（2026-10-28）**：承接同日预览站体验修复后的维护项——
  - **星数单一来源**：条目正文移除手写星数（约 36 个文件），详情页由核验快照自动渲染「上游状态」行（stars · 核验日期 · 归档标记），刷新指标时不再需要逐条改正文；
  - **生成物瘦身**：详情页 `site/skills/*.html` 停止提交（已列入 .gitignore），由部署工作流生成，仅 `site/data/skills.json` 入库作为离线兜底；漂移检查 `--check` 相应只比对 skills.json；
  - **CI 补洞**：`index-check.yml` 触发路径补 `tests/**`、`verification/**`；`deploy.yml` Python 由 3.12 统一为 3.13；
  - **文档**：README / CONTRIBUTING 补本地预览方式（`python -m http.server -d site`）与生成物提交口径。
- **预览站体验修复（2026-10-28）**：详情页 Markdown 表格改为真表格渲染（此前 15 个含表格条目被渲染成一行管道符文本）；详情页顶部新增「上手命令」快捷区并支持一键复制（无命令条目自动隐藏）；列表卡片与详情页标注核验状态（待复核 / 暂不推荐）；首页筛选与搜索写进链接参数，刷新、后退、分享均可恢复；首页推荐区改「精选推荐」，`featured` 条目优先、由已核验且非观察期条目补位；详情页眉由写死的「Agent Skill」改为所属分类；清理约 9KB 无引用样式。
- **目录重新界定（2026-10-28）**：从「Agent Skill 索引」扩为「AI 开源项目索引」，收能被 Agent 安装、接入、部署运行或阅读参考的 AI 开源项目；明确不收模型权重、数据集、纯训练库与无使用路径的论文仓。**破坏性变更**：旧 `entries/**/SKILL.md` 路径失效，GitHub 不做重定向。
  - **条目文件改名**：96 个 `entries/**/SKILL.md` → `ENTRY.md`，消除“条目会被 Agent 当成技能注册”的歧义；根 `SKILL.md` 仍是唯一可安装技能。
  - **`kind` → `mode`**：消费方式四值 `install / connect / deploy / read`，单值主模式，判定顺序 install > deploy > connect > read；全部条目重标。
  - **正文小节按 mode 分标题**：怎么安装 / 怎么接入 / 怎么部署运行 / 怎么阅读。
  - **分类减法**：`dsh` 并入 `agent-infra`（保留 `dsh` 标签），移除空分类 `data-analytics`；一级分类由 10 个减为 8 个。
  - **机器契约**：`site/data/skills.json` 升级为对外契约，新增 `schema_version`、`dataset_version`、`mode`、`verification_status`、`health_score`、`checked_at`、`quickstart`、`source_url`；harness 不再需要 clone 仓库。
  - **推荐技能**：改为拉取单文件 `skills.json`；一份 skill 支持“推荐”与“清单”两种模式；只推 `verified` 条目。
  - **核验**：`verify_upstreams.py` 新增 `--entries`，覆盖全部条目；`verification/catalog.json` 退役。
  - **验收**：README 可复述边界；只拉 JSON 可完成筛选与上手；同画像在 `install` 与 `deploy` 下返回不同结果。

---

## 2026-09

### 新增
- **ToolKnit Desktop 本地文件工作台（2026-09-24）**：收录 `business-office/toolknit-desktop`（Apache-2.0）。★1.2k 的 Tauri 2 + Rust 本地优先文件工作台，三种工作方式（toolknit.com 网页端 / Windows 桌面端 / CLI + MCP），桌面端 12 类 68 项工具覆盖 PDF、PPT、图像、音视频、文本转写、AI 工作台与开发者工具。收录重点在于它把本地能力做成了 Agent 可验证契约：`@toolknit/cli` 输出 JSON、退出码分级（0/2/3/4/5/6）、要求显式输出路径、未给 `--overwrite` 绝不覆盖、临时文件原子发布、敏感输入不写日志；`toolknit mcp serve` 可直接挂进 Trae / Cursor / VS Code。注意 Apache-2.0 不授予名称与域名等品牌权利、toolknit.com 不在开源范围内，桌面端仅 Windows 且依赖 WebView2，CLI 侧图像与部分 AI 能力仍标 Planned。评级：常规。目录总数由 94 增至 **95**。
- **DooTask 开源任务管理与团队协作系统（2026-09-24）**：收录 `business-office/dootask`（AGPL-3.0）。★5.6k 的 PHP（Laravel）+ Vue 自托管任务管理系统：任务、看板、团队 IM、文件与流程一体，网页 / 桌面（electron）/ 移动多端同源，Docker Compose 部署并以 `./cmd` 统一运维（install / update / backup / https / port / mysql backup 等）。收录理由含 Agent 视角：默认分支 `pro` 自带 `AGENTS.md`、`CLAUDE.md` 与 `.claude/skills/` 下 5 个中文运维技能（install / update / backup / release / fix-permission），其中 install 技能采用「前置检查 → 单次确认 → 失败即停」的刚性流程。注意 AGPL-3.0 对外提供服务触发源码开放义务、默认分支为 pro、含 drawio 与 mobile 两个子模块。评级：常规。目录总数由 93 增至 **94**。
- **OpenCut 开源视频剪辑器（2026-09-19）**：收录 `design-creative/opencut`（MIT）。★89.8k 的 CapCut 开源替代（web / 桌面 / 移动）：主仓库正以 Rust 核心 + 插件优先架构重写，规划 Editor API、内置 MCP 服务与 headless 批量渲染；今天可用的仍是 opencut.app 上运行的 classic 版，其源码仓 `opencut-app/opencut-classic` 已于 2026-05-17 归档。本地跑主仓库需先装 proto + moon 工具链。评级：常规。
- **Pixelle-Video AI 全自动短视频引擎（2026-09-19）**：收录 `design-creative/pixelle-video`（Apache-2.0）。★28.2k 的中文全自动短视频引擎：输入主题即完成文案、AI 配图/视频、配音、BGM 与合成出片，提供 Streamlit WebUI、Docker 与 API；图像/视频/TTS 可换 ComfyUI 工作流、RunningHub 或 DashScope / Seedream / Seedance / Kling 直连，Windows 有免环境一键整合包。上游已从 `AIDC-AI` 迁至 `ATH-MaaS`（旧地址跳转），最近推送 2026-06-14。评级：常规。
- **video-use 用编码 Agent 剪视频（2026-09-19）**：收录 `design-creative/video-use`（MIT）。★25.1k 的 browser-use 团队作品：素材丢进文件夹、跟 Claude Code 说一句话拿回 `final.mp4`，自动去口水词与废片段、逐段调色、切点 30ms 音频淡变防爆音、按样式烧字幕、并行子 Agent 生成动画叠加层，并在展示预览前对每个切点做渲染自检。思路是给 LLM 结构化输入而非抽帧：读 ElevenLabs Scribe 的 word 级转录（约 12KB）+ 按需 `timeline_view` 合成图。硬依赖 ffmpeg 与 ElevenLabs API Key。评级：常规。
- **成峰视频剪辑 Codex 插件包（2026-09-19）**：收录 `design-creative/chengfeng-videocut-skills`（Apache-2.0）。★3.0k 的中文短视频剪辑 Codex Plugin 公开安装入口：插件向 Agent 提供方法与确认工具，Runtime / Studio 负责工程操作与工作台，README 明确「装插件、备 Runtime、出片」是三件事。按观察期收录：3.0k star 集中在本安装入口仓，软件本体 `chengfeng-videocut` 仅 11 star；当前为 Plugin 0.10.10 配套 Runtime v0.4.11 CLI-only 预发行，本轮不推进 stable，无 Bun 自动准备仅覆盖 macOS arm64，安装需 Node 18+ 与支持 `codex plugin` 的 Codex CLI。评级：观察（watch）。目录总数由 89 增至 **93**（四条同批）。
- **Claude Code Haha 桌面工作台（2026-09-11）**：收录 `agent-infra/cc-haha`（MIT）。★14.3k 的本地优先跨平台桌面端 Claude Code / Agent 工作台（TypeScript + Electron + React + Bun）：多会话、分支/Worktree、Diff 审阅、内置浏览器预览、权限审批、模型自选、MCP 管理、SubAgent 与动态 Workflow 编排、Computer Use、技能市场、H5 远程访问与多 IM 接入。评级：常规。目录总数由 87 增至 **88**。
- **DeepSeek++ 浏览器 Agent 工作台（2026-09-11）**：收录 `agent-infra/deepseek-pp`（Apache-2.0）。★1.8k 的 DeepSeek 网页版浏览器扩展（Chrome / Edge / Firefox，TypeScript）：侧边栏 Agent 工作台，支持 MCP 工具、长期记忆、Skills、多模态媒体分析、网页控制、保存项、产物下载、对话导出与定时自动化。评级：常规。目录总数由 88 增至 **89**（两条同批）。

- **Caveman Agent 省 Token 工具集（2026-09-09）**：收录 `agent-infra/caveman`（MIT + BSL-1.1 拆分）。★104.5k 的 meme 外壳、严肃内核 token 优化工具集（Go + Markdown）：MIT skill 压缩 Agent 输出（10 条真实 Claude API 基准平均 -65%，代码/命令/路径/错误信息不压缩，30+ Agent 可装，含 wenyan 文言模式）；本地 Go proxy 压缩 Agent 读取的输入流（54-run Claude Code 基准 -33.2%，18/18 精确答案通过，原内容本地 SQLite 备份可恢复）；配套 learn / trial / shrink / browse / mem / convert 等 CLI 动词与 5 个 MCP 工具。评级：常规。目录总数由 81 增至 **82**。
- **Emil Kowalski 设计与动效技能集（2026-09-08）**：收录 `design-creative/emilkowalski-skills`（MIT）。★36.2k 的面向设计师与工程师技能合集（12 个 SKILL.md）：动画构建（Web / React Native）、严格动画审查、全库审计、动效机会挖掘、动画词汇、Apple 设计原则转译、现代 Swift、UI 库选型、多版本原型切换与 Sonner toast 指南；`npx skills@latest add emilkowalski/skills` 一键安装。评级：常规。
- **Dembrandt 网站设计系统提取器（2026-09-08）**：收录 `design-creative/dembrandt`（MIT）。★3.4k 的 TypeScript CLI（Node 18+）：Playwright 渲染并读取 DOM 计算样式，一条命令提取任意网站的设计 token（颜色 / 字体 / 间距 / 圆角 / 阴影 / 动效 / 组件 / 断点），支持 W3C DTCG、DESIGN.md、Tailwind v4 `@theme`、WCAG 审计、GitHub Action 漂移门禁与内置 MCP（`dembrandt-mcp`）。评级：常规。目录总数由 79 增至 **81**（两条同批）。
- **Kaneo 开源极简项目管理平台（2026-09-08）**：收录 `agent-infra/kaneo`（MIT）。★9.0k 的极简自托管项目管理平台（TypeScript / React + Hono）：看板、Issue、项目与标签一体，官方反对"功能堆叠"；每个实例内置 HTTP MCP 端点 `/api/mcp` 并发布官方 `@kaneo/mcp`（npm stdio），Claude、Cursor 等 MCP 客户端可在对话中直接管理任务、项目与标签；支持 Docker Compose / Coolify / Helm 自托管。评级：常规。目录总数由 78 增至 **79**。
- **CC Switch 多 Agent 供应商切换器（2026-09-06）**：收录 `agent-infra/cc-switch`（MIT）。★131.3k 的跨平台桌面应用（Tauri 2）：统一管理 Claude Code、Codex、Gemini CLI、OpenCode、OpenClaw、Grok Build 与 Hermes 等 8 款 AI 编程工具的供应商切换、MCP/Skills/Prompts 同步、本地代理故障转移与用量统计；50+ 内置供应商预设一键导入，SQLite 原子写入。评级：主推（core）。目录总数由 76 增至 **78**。
- **Codex++ Codex 桌面增强器（2026-09-06）**：收录 `agent-infra/codexplusplus`（AGPL-3.0-only）。★30.3k 的 OpenAI Codex / ChatGPT 桌面应用外部启动器与管理工具（Tauri 2 / Rust）：通过 CDP 注入提供供应商切换（官方登录 / 混入 API / 纯 API / 聚合轮转）、协议转换、会话管理（批量删除 / Markdown 导出 / Token 统计）与界面增强（中文 / 插件市场 / 滚动恢复），不修改 app.asar。评级：常规。目录总数由 76 增至 **77**（与 CC Switch 同批合计增至 **78**）。
- **Hell Grind AIGC Skill（2026-09-05）**：收录 `design-creative/hell-grind-aigc-skill`（MIT）。受 Higgsfield《Hell Grind》95 分钟 AI 故事片生产结构启发的模型无关 AIGC 视频生产管理器：七层提示词架构、22 个按需加载方法模块、14 张 schema v2 项目表、六大失败分类稳定错误码、本地确定性提示词审计器和只读项目校验器（0 网络请求 0 数据库操作）。评级：常规。目录总数由 75 增至 **76**。
- **Crawl4AI LLM 友好爬虫（2026-09-05）**：收录 `research-intel/crawl4ai`（Apache 2.0）。★81.4k 的 GitHub 最多 star 开源 LLM 友好爬虫：网页 → 干净 LLM-ready Markdown（Fit Markdown 去噪），异步浏览器池、深度爬取 + 崩溃恢复 + prefetch、CLI + Docker 部署；爬取零 API Key。评级：主推（core）。目录总数由 74 增至 **75**。
- **MediaCrawler 自媒体爬虫（2026-09-05）**：收录 `research-intel/mediacrawler`（NON-COMMERCIAL LEARNING LICENSE，仅限学习）。★64.5k 的多平台自媒体采集工具：小红书 / 抖音 / 快手 / B 站 / 微博 / 贴吧 / 知乎的关键词搜索、帖子详情、二级评论、创作者主页全支持；Playwright 保留登录态免 JS 逆向，CDP 模式降低风控风险。评级：常规。目录总数由 73 增至 **74**。
- **OpenScreen 开源录屏工具（2026-09-05）**：收录 `design-creative/openscreen`（MIT）。★39.9k 的 Screen Studio 免费开源替代：自动缩放跟随光标、光标主题、本地离线字幕、运动模糊、时间线标注、MP4 / GIF 多比例导出；100% 免费商用无水印；已官宣即将归档，社区 fork 继续维护。评级：常规。目录总数由 72 增至 **73**。
- **PMAgent-Canvas 本地创作画布（2026-09-05）**：收录 `design-creative/promptcard-agentcanvas`（Apache 2.0）。面向 AIGC 创作者的本地桌面创作上下文：参考素材 / Prompt / 分镜 / Agent 对话 / 生成结果以项目资产沉淀；Seedream 5.0 Pro 图片生成、Doubao Seed 2.0 Agent 协作、全能参考式提示词编辑；Windows 开发预览（稳定基线 stable-2026-08-25）。评级：常规。目录总数由 71 增至 **72**。
- **Cowart Codex 无限画布（2026-09-05）**：收录 `design-creative/cowart`（MIT）。★5.8k 的 Codex 原生 tldraw 画布 widget 插件：AI 图片框按框生成、标注截图自动去痕修订、AI HTML 框生成可运行单文件、AI Slides 16:9 演示文稿；画布数据持久化到项目目录；遵循 Agent Plugins v1.0.0 规范。评级：常规。目录总数由 70 增至 **71**。
- **Voicebox 本地 AI 语音工作室（2026-09-05）**：收录 `design-creative/voicebox`（MIT）。★52.4k 的开源本地 AI 语音工作室（ElevenLabs + WisprFlow 替代）：零样本声音克隆、7 个 TTS 引擎 23 语言、全局热键听写、Stories 多轨编辑、内置 MCP server 让任何 Agent 开口说话；Tauri (Rust) 原生，100% 本地隐私。评级：主推（core）。目录总数由 69 增至 **70**。
- **Palmier Pro AI 视频剪辑（2026-09-05）**：收录 `design-creative/palmier-pro`（历史 GPLv3 / 当前二进制专有）。★14.3k 的 YC S24 macOS 原生视频剪辑器（Swift 从零构建，对标 Premiere Pro）：时间线上直接调用 Seedance / Kling / Nano Banana Pro 生成内容，MCP 让 Claude / Codex / Cursor 直接操作时间线。评级：常规。目录总数由 68 增至 **69**。
- **Meetily 隐私优先会议助手（2026-09-05）**：收录 `ops-automation/meetily`（MIT）。★30.4k 的 100% 本地 AI 会议助手：Parakeet / Whisper 实时转写（4 倍速）+ 说话人分离 + Ollama 本地摘要，零云端依赖；支持导入已有音频重转写、自定义 OpenAI 端点；macOS / Windows 桌面应用。评级：主推（core）。目录总数由 67 增至 **68**。
- **HyperFrames HTML 视频渲染（2026-09-05）**：收录 `design-creative/hyperframes`（Apache 2.0）。★44.1k 的 HeyGen 开源 HTML → 确定性 MP4 渲染框架：Agent 写 HTML + 可 seek 动画，20 个内置 skill 按需加载（产品发布视频 / 无脸解说 / PR-to-video 等），agent-first 设计区别于 Remotion 的 React 路线。评级：主推（core）。目录总数由 66 增至 **67**。
- **Humanizer-zh AI 写作去痕（2026-09-05）**：收录 `writing-docs/humanizer-zh`（MIT）。★16.7k 的 blader/humanizer 中文汉化版 Claude Code Skill：识别并修复 24 种 AI 写作痕迹（内容 / 语法 / 风格 / 填充词四大类），附中文 AI 高频词警示列表。评级：常规。目录总数由 65 增至 **66**。
- **Guizang PPT Skill 网页 PPT（2026-09-05）**：收录 `design-creative/guizang-ppt-skill`（AGPL-3.0）。★25.7k 的歸藏出品 Agent PPT 技能：单文件 HTML 横向翻页，双视觉系统（电子杂志 / 瑞士国际主义）+ 32 种锁定版式，GPT-Image 配图、多平台封面、演讲者模式。评级：主推（core）。目录总数由 64 增至 **65**。
- **CapCut Mate 剪映自动化（2026-09-05）**：收录 `design-creative/capcut-mate`（Apache 2.0）。★1.7k 的剪映草稿自动化 API（FastAPI）：创建草稿 / 添加素材 / 关键帧 / 字幕 / 云渲染，支持 Coze 插件一键导入与 n8n 工作流集成，让大模型具备剪映剪辑能力。评级：常规。目录总数由 63 增至 **64**。
- **OpenPencil AI 原生矢量设计工具（2026-09-05）**：收录 `design-creative/openpencil`（MIT）。★5.8k 的首个开源 AI 原生矢量设计工具：Prompt → Canvas 流式呈现、并发 Agent Teams 空间分解并行作画、Design-as-Code（.op 文件 JSON 可 diff）、MCP Server 一键接入 Claude Code / Codex、10+ 平台代码导出（React / Vue / SwiftUI / Flutter 等）。评级：主推（core）。目录总数由 62 增至 **63**。
- **Cangjie Skill 内容蒸馏（2026-09-05）**：收录 `meta-skillcraft/cangjie-skill`（MIT）。★9.5k 的内容蒸馏为 Agent Skills 框架：RIA-TV++ 七阶段流水线（Adler 分析 → 5 专项提取 → 三重验证 → 能力卡 → Zettelkasten 链接 → 压力测试 → 确定性编译），把书 / 长视频 / 播客蒸馏为可调用可组合的压力测试 Agent Skills；附 20+ 已蒸馏示例；支持 OpenClaw / Claude Code / DeepSeek Harness。评级：主推（core）。目录总数由 61 增至 **62**。
- **VoxCPM2 无 Tokenizer TTS（2026-09-05）**：收录 `design-creative/voxcpm`（Apache 2.0）。★36.7k 的 OpenBMB 2B tokenizer-free TTS：扩散自回归直接生成连续语音，30 语言（含 9 种中文方言）、自然语言 voice design、可控与终极克隆、48kHz 输出、RTF 低至 0.13（vLLM-Omni）；Apache 2.0 商用可用。评级：主推（core）。目录总数由 60 增至 **61**。
- **TREK 自托管旅行规划（2026-09-05）**：收录 `ops-automation/trek`（AGPL-3.0）。★13.2k 的自托管实时协作旅行规划器：日计划拖拽 + OSRM 路由 2-opt 排线、Leaflet/Mapbox/MapLibre 地图、16 种预订类型（4,045 内置机场免 key 时区解析）、费用分摊多币种、打包清单、GPX/KML 导入导出、PWA、SSO/Passkey/TOTP MFA、内置 AI 解析与 MCP addon。评级：常规。目录总数由 59 增至 **60**。
- **InfiniteTalk 无限长口播视频（2026-09-05）**：收录 `design-creative/infinitetalk`（Apache 2.0）。★7.8k 的 MeiGen-AI 音频驱动无限长口播视频生成：稀疏帧配音同时对齐唇形 + 头部 + 肢体 + 表情，支持 image-to-video 与 video-to-video；Gradio demo + ComfyUI 分支 + Wan2GP 低显存集成；后续演进为 LongCat-Video-Avatar 系列。评级：常规。目录总数由 58 增至 **59**。
- **Abogen 有声书生成器（2026-09-05）**：收录 `design-creative/abogen`（MIT）。★5.9k 的本地 TTS 工具：ePub / PDF / 文本 / Markdown / 字幕文件一键转高质量音频 + 同步字幕；基于 Kokoro-82M 本地推理（无 API 费用），支持 voice mixer、章节控制、队列批量、M4B 带章节输出。评级：常规。目录总数由 57 增至 **58**。
- **Astryx 设计系统（2026-09-05）**：收录 `design-creative/astryx`（MIT）。★12.8k 的 Meta 开源 React 19 设计系统：150+ 可访问组件、7 主题、深色模式、页面模板；agent-ready CLI 提供能力清单、typed JSON、稳定错误码，`astryx init` 自动写入 AGENTS.md / CLAUDE.md 让 Agent 即刻上手；内置 StyleX 但不锁定样式。评级：主推（core）。目录总数由 56 增至 **57**。
- **OfficeCLI AI Office 套件（2026-09-05）**：收录 `business-office/officecli`（Apache 2.0）。★29.9k 的 AI Agent 专用 Office 套件 CLI：单二进制（内嵌 .NET）无需安装 Office，读写编辑 Word / Excel / PowerPoint 三格式；内置渲染引擎（HTML / PNG / watch 实时预览）、350+ Excel 函数自动求值、OOXML 原生数据透视表、模板合并与 round-trip dump，MCP server 一键接入 Claude Code / Cursor。评级：主推（core）。目录总数由 55 增至 **56**。
- **OpenOPC 个人 AI 原生公司（2026-09-05）**：收录 `agent-infra/openopc`（MIT）。港大 HKUDS 出品的个人 AI 原生公司运行时：Self-Built 自动建组织、Self-Run 状态机驱动多角色 DAG 协作、Self-Grown 按角色归因学习沉淀组织记忆；支持 Codex / Claude Code / Cursor 等作为执行引擎，附像素风办公室 UI 与 10+ 消息渠道。评级：常规。目录总数由 54 增至 **55**。
- **AI Job Search 求职申请框架（2026-09-05）**：收录 `business-office/ai-job-search`（MIT）。★40.8k 的 Claude Code 求职申请框架：13 个斜杠命令覆盖建档、多门户职位抓取与批量评分、drafter-reviewer 流水线生成 LaTeX 定制 CV 与求职信（PDF 排版 + ATS 文本层双重校验）、面试准备与结果跟踪；作者实测 69 份申请拿到 offer。评级：主推（core）。目录总数由 53 增至 **54**。
- **AI MediaKit CLI 音视频工具箱（2026-09-05）**：收录 `design-creative/mediakit-cli`（MIT）。火山引擎 MediaKit 官方 CLI：兼容 FFmpeg 命令面，本地跑裁剪/拼接/字幕等 23 项剪辑操作，`--cloud` 一键切换云端 AI 能力（画质增强、字幕擦除、ASR、OCR、高光智剪、剧情线分析等），覆盖视频/图像/音频 80+ 原子能力与 5 个 Agent Skill。评级：常规。目录总数由 52 增至 **53**。
- **Browser Use 浏览器 Agent（2026-09-05）**：收录 `agent-infra/browser-use`（MIT）。让 AI Agent 像人一样操作浏览器的开源框架：支持页面导航、表单填写、数据提取、自定义工具与多种 LLM，可作为 Python 库嵌入自动化流程，也可通过 CLI/技能接入 Claude Code、Codex、Cursor 等编码 Agent。评级：主推。目录总数由 51 增至 **52**。
- **Anime.js 动画引擎（2026-09-05）**：收录 `design-creative/animejs`（MIT）。Julian Garnier 维护的轻量 JavaScript 动画引擎：统一驱动 CSS、SVG、DOM 属性与 JavaScript 对象，V4 提供模块化时间轴、弹簧缓动、滚动、拖拽、文本拆分、WAAPI 与可选 Three.js 适配。评级：主推。目录总数由 50 增至 **51**。
- **AiToEarn AI 内容营销智能体（2026-09-05）**：收录 `agent-infra/aitoearn`（MIT）。面向一人公司与创作者的 AI 内容营销平台：Agent 批量生成视频/图文，排期分发到抖音、小红书、TikTok、YouTube、X 等平台，并支持自动化互动、转化信号识别与 CPS/CPE/CPM 变现；提供 Web、MCP、OpenClaw 插件、Docker 自部署与 Electron 客户端。评级：常规。目录总数由 49 增至 **50**。
- **GSAP 动画平台（2026-09-05）**：收录 `design-creative/gsap`（Standard “no charge” license，LicenseRef 标注）。GreenSock 维护的高性能 JavaScript 动画框架：统一驱动 CSS、SVG、Canvas、WebGL 与通用对象的时间轴动画，内置 ScrollTrigger、Flip、MotionPath 等插件。评级：主推。目录总数由 48 增至 **49**。
- **StaffDeck 企业数字员工平台（2026-09-05）**：收录 `agent-infra/staffdeck`（AGPL-3.0）。OpenBMB 开源的企业数字员工平台：把业务经验、SOP、决策标准与知识库沉淀为可持续运行的数字员工，支持状态机流程、文档感知检索、MCP/HTTP 工具执行、长期记忆与审计。评级：常规。目录总数由 47 增至 **48**。
- **Skill Recorder 屏幕工作录制转技能（2026-09-05）**：收录 `meta-skillcraft/skill-recorder`（MIT）。微软开源的桌面应用：录制屏幕工作过程，用 GitHub Copilot CLI 重建为意图与有序步骤，再生成可复用 Skill 或定时 Automation，供 Scout / Copilot Cowork / Copilot Studio 使用。评级：常规。目录总数由 46 增至 **47**。
- **WeKnora 开源 LLM 知识平台（2026-09-05）**：收录 `agent-infra/weknora`（MIT）。腾讯开源的企业级 LLM 知识平台：把文档转成可检索 RAG、自主推理 Agent 与自维护 Wiki，支持多源知识库、MCP Server、DSH 插件、Agent Skills、Web/API/CLI/IM 渠道与私有化部署。评级：常规。目录总数由 45 增至 **46**。
- **Visual Skills AI 影像导演技能集（2026-09-05）**：收录 `design-creative/visual-skills`（CC BY 4.0）。面向 Agent 的电影级 AI 影像导演技能集，`video` 负责先做戏剧结构再生成 Seedance / Kling / Veo 提示词，`image` 负责 Nano Banana / GPT Image 的分镜与关键帧。评级：常规。目录总数由 44 增至 **45**。

---

### 更新
- **全量刷新上游指标（2026-09-24）**：对 77 个带 `metrics` 块的条目重新拉取 GitHub 数据，76 条更新 `stars` 与 `pushed_at`，`checked_at` 统一置为 2026-09-24。涨幅居前：`awesome-gpt-image-2` 19,916→33,475、`openmontage` 50,726→61,149、`hyperframes` 44,054→52,821、`money-printer-turbo` 116,792→125,471、`weknora` 21,375→29,644；另把 `anthropics-office-skills`、`agent-skills-spec`、`dashi-ppt-skill` 三条 `stars: null` 补成实际值。
- **两处上游已归档**：`design-creative/openscreen`（★39,966，末次推送 2026-06-17）与 `agent-infra/deepseek-pp`（★1,871，末次推送 2026-08-13）的 `metrics.archived` 由 false 改为 true。两者 tier 暂仍为 `standard`，是否按收录标准降为 `watch` 待维护者判定。
- **正文写死的星号同步刷新**：条目详情页与 `skills.json` 不同，正文里的星号是手写进散文的（如 `> 上游：… · 44.1k stars`），不随 `metrics` 自动更新。本次把 27 个条目「当前状态」语义的星号（标题行与「维护活跃」句）改到实测值，千位以下改用实际数字（如 `约 0.3k` → `约 331`）；明确标注「截至 <日期> 核验」的历史陈述保持原样不动。

## 2026-08

### 新增

- **ChatGPT Shortcut 提示词快捷指令库（2026-08-30）**：收录 `business-office/chatgpt-shortcut`（MIT）。★8.7k 的可检索提示词库网站（AiShort）：按职业/场景分类的现成提示词卡片，支持搜索、筛选与个人收藏库，配浏览器扩展与 Docker 自托管。注意其为网站形态、非 SKILL.md 项目，仅作提示词参考库收录。评级：常规。目录总数由 43 增至 **44**。
- **漫剧老李 AIGC 全流程 Skill（2026-08-30）**：收录 `design-creative/manju-laoli-skill`（MIT）。面向抖音 & 红果短剧/漫剧的工业化编剧与视听导演系统：五阶门控剧本、七维台词诊断、资产三视图锁、文武双模分镜、15 秒打戏 PREVIS、Seedance 三层解耦提示词与 P0~P2 质检门禁。测试版，评级：观察。目录总数由 42 增至 **43**。
- **口播视频动效工作室（2026-08-30）**：收录 `design-creative/video-talkcraft`（PolyForm Noncommercial 1.0.0）。video-shotcraft 系列口播篇：字级配音同步、78 张动效配方卡、七层反 PPT 镜头系统、三重验收，Remotion 渲染解说成片。评级：常规。目录总数由 41 增至 **42**。
- **Remotion 官方 Agent Skills（2026-08-29）**：收录 `design-creative/remotion-skills`（协议未标注，UNKNOWN），评级：主推（core）。Remotion（React 写视频的事实标准框架）官方维护的约 12 个 Agent Skills：建项目、标记最佳实践、Studio 预览、渲染、地图动画、字幕、SaaS 架构、文档检索与升级等，`npx skills add remotion-dev/skills` 一键安装。目录总数由 40 增至 **41**。
- **花叔设计 HTML 原生设计系统（2026-08-29）**：收录 `design-creative/huashu-design`（MIT），评级：**主推（core）并入选首页精选**。花叔旗舰设计技能（★23.6k，库内热度第一）：Agent 内一句话产出高保真原型、可编辑 PPTX 幻灯片、MP4/GIF 时间轴动画与印刷级信息图，内置三套逻辑设计顾问、60 种纯 CSS 风格库、品牌资产协议与 5 维专家评审，核心链路 100% 本地运行，跨 Claude Code/Codex/Cursor 等通用。目录总数由 39 增至 **40**。
- **花叔开源 Skills 总目录（2026-08-29）**：收录 `writing-docs/huashu-skills`（协议未标注，UNKNOWN）。花叔（alchaincyf）全部开源 Agent Skills 的总目录，52 个标准 SKILL.md 技能分三层：16 旗舰独立仓库 + 14 人物视角 + 22 内置轻量创作技能，覆盖选题/写作/审校/配图/分发流水线，附 AI Agent 安装协议与机器可读 skills.json。评级：常规。目录总数由 38 增至 **39**。
- **Open Storyboard Canvas 开源画布（2026-08-27）**：收录 `design-creative/open-storyboard-canvas`（MIT）。面向 AI 图片、视频与分镜创作的本地节点画布，含画布 Agent、导演台与多供应商管理。评级：常规。
- **AIMangaStudio（2026-08-27）**：收录 `design-creative/aimangastudio`（MIT）。利用 AI 制作漫画的工具，覆盖脚本创作、分镜设计与角色风格控制，导出 PNG/PDF。早期项目，评级：观察。
- **AIGC CANVAS 短剧生产工作台（2026-08-27）**：收录 `design-creative/aigc-line`（MIT）。面向完整 AI 短剧生产闭环的 Harness Engineering 桌面工作台。评级：常规。
- **影策 Open AI Canvas 影视创作工作台（2026-08-27）**：收录 `design-creative/open-ai-canvas`（MIT）。开源 AI 影视与短剧创作工作台，支持自部署与 Codex MCP。评级：常规。
- **Depth Studio 深度视频生成（2026-08-27）**：收录 `design-creative/depth-studio`（MIT）。把参考视频转换为时空一致的灰度深度视频，为 AI 视频工具提供空间引导（换角色、加角色、保持动作）。早期项目，评级：观察。
- **Karpathy 编码指南（2026-08-28）**：收录 `dev-engineering/andrej-karpathy-skills`（MIT）。将 Andrej Karpathy 关于 LLM 编码通病的观察提炼为「先思考、简洁优先、外科手术式改动、目标驱动执行」四条编码准则，支持 CLAUDE.md、Claude Code 插件与 Cursor 规则。评级：常规。
- 本次共新增 6 个条目，目录总数由 47 增至 53。

### 移除

- **人工筛选中剔除 15 个条目（2026-08-28）**：维护者人工复核后下架 15 个方向不符或分类重叠/协议受限的条目，目录总数由 53 减至 **38**。其中 `data-analytics` 与 `ops-automation` 两个分类因此整体清空，`meta-skillcraft` 的 core 主推 `superpowers` 一并下架。明细见文末「已移除条目存档」。

### 结构

- **目录格式与自动审核边界（2026-08-27）**：新增 `entry-record` 与 `installable-skill` 两种机器可校验格式；根目录推荐器是唯一可安装 Skill，`entries/**/SKILL.md` 仅作为目录数据。新增上游仓库、许可证、安装来源、分类置信度与健康分审核，确定性推荐初筛、离线回归测试和每周漂移报告。

- **新增 DSH 一级分类（2026-08-26）**：为收录 DeepSeek Harness（DSH）社区插件，新增一级分类 `dsh`
  （`entries/dsh/`，中文名「DSH 插件」）。同步更新 `scripts/schema/meta.schema.json` 的 `category`
  枚举、`scripts/_common.py` 的 `CATEGORIES` 字典、`README.md` 与 `docs/writing-skill-md.md` 的
  「九大分类」措辞（改为十大 / 一级分类）；`entries/dsh/README.md` 记录 DSH 定位、安装方式与 11 个
  插件子类。该分类当前为空，待后续以 `category: dsh` 收录具体插件条目。
- **新增在线预览静态站 + README 改版（2026-08-26）**：参照 awesome-design-md-cn 的项目形态，
  新增 `scripts/gen_site.py`（解析 `entries/**/SKILL.md` 自动生成 `site/data/skills.json` 与
  `site/skills/<id>.html` 详情页）；新增 `site/`（首页搜索 + 分类 / 标签 / 评级 / 协议 筛选 +
  卡片网格、`assets/style.css`、`assets/app.js`）；新增 `.github/workflows/deploy.yml`
  （push main 时自动生成并发布到 GitHub Pages `gh-pages`，在线地址
  [在线地址](https://avalonlee.github.io/AstraCraft-Program/)）；README 改写为 awesome-list 风格（徽章、什么是
  SKILL.md、每个 SKILL.md 里有什么、九大分类、在线预览入口），保留原有收录标准 / 协议 / 贡献 /
  下架等实质内容；`index-check.yml` 增加站点生成器校验任务。
- **设定调整：从「快照式收录」改为「轻量索引」**：不再收录上游源码快照——删除所有
  `src/`、`upstream.lock` 与 vendoring 工具链（`vendor.py` 移除）；每个条目只保留一个
  `SKILL.md`（frontmatter 元数据 + 介绍 + 安装指令），Agent 据此快速定位并安装对应
  skill 项目。脚本（validate/gen_index 改为解析 SKILL.md frontmatter）、docs、
  .gitignore/.gitattributes、CI 同步改写
- **仓库结构重组**：九大用途分类移入统一 `entries/` 大目录；文档类文件
  （CONTRIBUTING / CODE_OF_CONDUCT / CHANGELOG / THIRD_PARTY_NOTICES）统一移入 `docs/`；
  根目录仅保留 README / INDEX / LICENSE / LICENSE-CODE 等核心入口。脚本与 CI 同步适配
  新路径（`_common.py` 的发现路径与常量、`gen_index.py` 的链接前缀、
  `.gitignore` 白名单、`.gitattributes` linguist 规则）
- 仓库初始化：确立九大用途分类、三色协议分级、快照式 vendoring 机制
- 建立 `_template/` 条目脚手架（`meta.yml` / `upstream.lock` / `README.zh-CN.md` /
  `NOTES.zh-CN.md` / `GET-IT.md`）
- 建立 `scripts/` 工具链：`validate.py`（校验）、`gen_index.py`（索引生成）、
  `vendor.py`（快照拷贝）
- 建立 CI：`index-check.yml`（元数据校验 + INDEX 防脱节）、
  `link-check.yml`（PR 增量 + 每周全量死链检查）
- 确立双许可：原创文档 CC BY 4.0，`scripts/` 代码 MIT

### 修复

- **修复 `.gitattributes` 换行符陷阱**：原 `* text=auto eol=lf` 会把 vendored 的
  `src/` 在全新 checkout 时归一化成 LF，导致 `upstream.lock` 的 `content_hash`
  失配、`vendor.py --verify` 在 Linux CI runner 必然失败。改为对 `**/src/**` 设
  `-text`（git 不触碰换行符），仓库存上游原始字节；已 `git add --renormalize`
  让 superpowers/src 的 blob 回到 CRLF。同时修正了 `docs/vendoring-guide.md`
  里与之相反的错误说明。

### 新增

- **补齐五个空分类（2026-08-27）**：研发与代码、数据与分析、研究与信息获取、运维与自动化、DSH 插件各新增 5 个经自动核验的真实 GitHub 项目，目录总数由 22 增至 47。两个已归档首选项目由同分类后备 `microsoft/RD-Agent` 与 `PrefectHQ/prefect` 替换；两个无法机器识别许可证的数据技能条目降为 `watch`。

- `agent-infra/tencentdb-agent-memory` —— 腾讯云 Agent 团队级记忆中心（📦 vendored，
  MIT，A 级，standard 评级，未实测）
- `meta-skillcraft/agent-skills-spec` —— Agent Skills 开放规范（🔗 存根）
- `meta-skillcraft/superpowers` —— obra/superpowers 技能集（📦 vendored，MIT）
- `business-office/anthropics-office-skills` —— Anthropic Office 文档技能
  （🔗 存根，source-available 不可转载）
- `design-creative/awesome-design-md-cn` —— 中文 DESIGN.md 设计资源集
  （🔗 链接索引，基于 VoltAgent/awesome-design-md 中文本地化；上游未声明许可证，standard 评级）
- `design-creative/character-casting-studio-skill` —— 人物角色 Casting 工作室 Skill
  （🔗 链接索引，面向 Codex 的素材参考驱动写实人物角色生成；上游未声明许可证，standard 评级）
- `design-creative/cinema-dna-21x9x3` —— Cinema DNA 21:9×3 电影画面生成 Skill
  （🔗 链接索引，面向 Codex 的电影感三联叙事画面生成；上游未声明许可证，standard 评级）
- `design-creative/fantasy-life-force-portrait-photography` —— Fantasy 生命感人像摄影 Skill
  （🔗 链接索引，面向 Codex 的生命感人像摄影；上游未声明许可证，standard 评级）
- `writing-docs/zenstory` —— ZenStory AI 小说写作工作台
  （🔗 链接索引，React+FastAPI 多 Agent 小说写作工作台；MIT，standard 评级）
- `writing-docs/oh-story-claudecode` —— OH-Story 网文/小说写作 Skill 包
  （🔗 链接索引，Claude Code 网文写作 skill 包，13 个 skill；GitHub 识别 MIT，standard 评级）
- `writing-docs/drama-skills` —— Drama Skills AI 短剧创作技能合集
  （🔗 链接索引，Claude Code/Codex 短剧创作 skill 合集，10 个技能；MIT，standard 评级）
- `design-creative/awesome-gpt-image-2` —— GPT-Image2 工业级提示词引擎与模板库
  （🔗 链接索引，面向 GPT-Image2 的 Prompt-as-Code 提示词/模板库，530+ 案例、20+ 模板、自带 Agent Skill；MIT，standard 评级）
- `agent-infra/codex-taskboard` —— Codex Taskboard 本地任务看板
  （🔗 链接索引，本地优先 issue 看板 + taskctl CLI + 随附 Codex Skill；Apache-2.0，standard 评级）
- `writing-docs/dashi-ppt-skill` —— Dashi PPT Skill 大师 PPT
  （🔗 链接索引，面向职场的可编辑 PPT 生成 Skill，npx 安装，导出 HTML/PDF/PPTX；AGPL-3.0，standard 评级）
- `SKILL.md`（仓库根目录）—— 天工精选（AstraCraft Recommender）：本计划配套推荐技能，Agent 安装后依据项目描述与运行情况在本库做语义匹配并给出安装指引；每轮推荐 3 个标准化格式、本地数据超 7 天主动提示更新、推荐新项目仅限 GitHub 公开开源（CC-BY-4.0，standard 评级）。该技能作为仓库根目录**独立配套技能**存在，不纳入库目录条目计数（当前库目录 22 个），便于 Agent 直接抓取安装；2026-08-27 新增。配套地，README 与在线预览站首页同步增加「一句话装到你的 Agent」快捷安装指令（复制引导句发给 AI Agent 即可完成安装）。
- **安装机制修复（2026-08-27）**：根 `SKILL.md` 原「怎么安装」让 Agent `git clone` 整个仓库，导致 Agent 的技能扫描把 `entries/` 下 22 份库条目 `SKILL.md` 一并注册成 22 个技能（误装）。已改为「只下载根目录这一份 `SKILL.md` 单文件」安装，库数据拉取到与 skills 隔离的缓存目录（`~/.cache/astracraft-entries/`），并新增显式警告与「误装清理」指引；README / 首页安装引导句同步强调「只装根目录那一份」。

---

## 已移除条目存档

- **nimrodfisher-data-analytics-skills** — <https://github.com/nimrodfisher/data-analytics-skills> — 2026-08-28 — 人工筛选剔除
- **pymc-labs-python-analytics-skills** — <https://github.com/pymc-labs/python-analytics-skills> — 2026-08-28 — 人工筛选剔除
- **astronomer-agents** — <https://github.com/astronomer/agents> — 2026-08-28 — 人工筛选剔除
- **evidence-dev-evidence** — <https://github.com/evidence-dev/evidence> — 2026-08-28 — 人工筛选剔除
- **marimo-team-marimo** — <https://github.com/marimo-team/marimo> — 2026-08-28 — 人工筛选剔除
- **addyosmani-agent-skills** — <https://github.com/addyosmani/agent-skills> — 2026-08-28 — 人工筛选剔除
- **alirezarezvani-claude-skills** — <https://github.com/alirezarezvani/claude-skills> — 2026-08-28 — 人工筛选剔除
- **sickn33-antigravity-awesome-skills** — <https://github.com/sickn33/antigravity-awesome-skills> — 2026-08-28 — 人工筛选剔除
- **github-awesome-copilot** — <https://github.com/github/awesome-copilot> — 2026-08-28 — 人工筛选剔除
- **superpowers** — <https://github.com/obra/superpowers> — 2026-08-28 — 人工筛选剔除
- **ansible-ansible** — <https://github.com/ansible/ansible> — 2026-08-28 — 人工筛选剔除
- **dagu-org-dagu** — <https://github.com/dagu-org/dagu> — 2026-08-28 — 人工筛选剔除
- **kestra-io-kestra** — <https://github.com/kestra-io/kestra> — 2026-08-28 — 人工筛选剔除
- **prefecthq-prefect** — <https://github.com/PrefectHQ/prefect> — 2026-08-28 — 人工筛选剔除
- **pulumi-pulumi** — <https://github.com/pulumi/pulumi> — 2026-08-28 — 人工筛选剔除
- **mediacrawler** — <https://github.com/NanmiCoder/MediaCrawler> — 2026-12-13 — 上游永久停止维护并删除全部历史代码
- **agent-skills-spec** — 上游仓库 `anthropics/skills` 仍保留，内容已并入 `business-office/anthropics-office-skills`（故此处不登记 URL，避免阻塞该条目） — 2026-12-13 — 重复收录，合并为一条
