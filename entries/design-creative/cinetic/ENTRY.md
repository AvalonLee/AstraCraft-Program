---
record_type: entry-record
id: cinetic
name_zh: "Cinetic Studio 编码 Agent 电影级动态设计技能"
name_en: "Cinetic — Motion Design & Launch Films for Coding Agents"
summary_zh: "面向编码 Agent 的电影级动态设计技能：给一段 brief，它替你写脚本、绘动画、按音乐卡点并检查导出，产出可放映成片与可改源码；含 Studio 3.1（字内嵌视频、路径文字、按人声卡词）与 Cinetic 2 Remotion 套件。"
summary_en: "Motion design skill for coding agents: turn a brief into a scored, edited launch film or product demo, delivered with editable source. Includes Studio 3.1 and a Remotion kit."
category: design-creative
mode: install
tags: [motion-design, video-production, remotion, agent-skills, claude-code, codex, product-video, skill]
languages: [python, typescript, javascript, html]
doc_languages: [en]
license: MIT
homepage: https://github.com/Leonxlnx/cinetic
repo: https://github.com/Leonxlnx/cinetic
tier: standard
metrics:
  stars: 15600
  pushed_at: "2026-12-26T18:28:23Z"
  checked_at: "2026-12-29"
  archived: false
related: [remotion-skills, video-shotcraft, huashu-art-motion]
aliases: [Cinetic, Cinetic Studio, Cinetic 2, cinetic-studio, Leonxlnx/cinetic]
added_at: "2026-12-29"
updated_at: "2026-12-29"
risk_notes: "许可：仓库与技能包为 MIT；Studio 音效目录链接到各自条款的录音，背景音乐、音效、字体与第三方素材须逐项核对授权并在成片中按需署名，上游明确成片及其第三方素材不在技能包许可内。依赖：Studio 本地工具需 Python 3.10+ 与 FFmpeg（libx264 + ffprobe），绘图 / 音频 / 审片工具另装 numpy、scipy、skia-python、uharfbuzz、opencv-python-headless；Canvas 逐帧导出可选 Python Playwright + 本地 Chromium；旧 Cinetic 2 Remotion 套件需 Node 22+、ffmpeg 6+，首次渲染自动下载 Remotion 无头 Chromium，且 Remotion 本体对达到规模的公司需购买公司许可。联网与数据：安装经 npx / 插件市场联网拉取 GitHub，Remotion 套件装后可离线但获取音效、音乐与 Logo 需联网；brief、参考片与私有素材会交给所选编码 Agent 与模型，避免把账号、个人信息与未授权素材剪进成片。质量与成熟度：成片质量取决于 Agent 与模型，上游 field tests 为编辑评审而非胜率或基准；2026-09-28 创建，当前 v3.1.0（2026-12-26），开放 issue 约 81 个，渲染 1080p60 成片需较强的本地 CPU / GPU 资源。"
---

# Cinetic Studio 编码 Agent 电影级动态设计技能

> 把一段 brief 交给编码 Agent，产出带配乐、音效与可改源码的发布片 / 功能演示 / 动态图形。上游：[Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) · 许可证：MIT · 版本：v3.1.0（2026-12-26）

## 这是什么

Cinetic 是 Leon Lin（Leonxlnx）为编码 Agent 做的**动态设计技能（motion design skill）**，2026-09-28 首发，当前 v3.1.0。它不是视频模板，而是一套「导演方法 + 本地工具 + 检查流程」：给 Agent 一段发布、功能更新或科普的 brief，它负责写脚本、用代码绘制并动画化画面、对齐音乐与音效、检查导出文件，交付**可直接播放的成片 + 可继续修改的源码**。

仓库同时提供两套技能，按用途选择：

| 技能 | 适用 | 要点 |
|---|---|---|
| `skills/cinetic-studio`（Studio 3.1） | 新片、发布片、动态图形、视觉科普、产品广告 | 渲染器无关的便携文件夹：导演指南 + Python 本地工具，不强制 Remotion |
| `skills/cinetic`（Cinetic 2 Remotion kit） | 已有 React / Remotion 项目、`frames.mjs` 工作流 | Node 22+ / ffmpeg 6+ / Remotion 4，含脚手架与动效库 |

Studio 3.1 的能力面：

- **导演与叙事**：`references/motion-design.md`（图形叙事、用单个词句驱动画面）、`launch.md`（实体产品 / 实拍广告）、`directing.md`（真实软件走查与功能演示）、`effects.md`（九种合成转场与节奏检查）、`type-and-vfx.md`（动态字体、遮罩、镜头与特效）；默认 1920×1080 / 60fps，给出 16–22 秒单功能、20–28 秒更新、22–32 秒发布片、25–38 秒视觉文章的时长参考。
- **v3.1 新增**：把运动镜头嵌进单词内部、让文字沿路径 / 弯曲插画排列、按人声录音逐词卡点（`assets/phrasing.html` 节奏编辑器）；四个可离线播放的交互研究（`assets/studies.html`：Palette / Time zones / Undo / Stagger）；把 Canvas 绘图逐帧导出静帧或无声 MP4（`canvas_movie.py`，可选 Playwright）；九种合成效果的离线播放器（`fx_preview.py --html`）。
- **本地工具链**：`graphic.py` / `kinetic.py` / `lettering.py`（字形测量、轮廓对齐、路径文字）、`sound.py` / `rhythm.py` / `stage.py`（试听配乐、等响对比、混音与交付）、`review.py` / `study.py` / `tempo.py`（逐帧审片、节奏低谷定位、导出校验）、`graphic_study.py` / `launch_study.py`（8 秒色彩研究、14 秒 Threadway 发布示例）。
- **示例与自测**：`examples/jump`（改一个 `ink` 颜色即可重渲染的「Jump」）、`examples/launch`（发布片拆解与时间点）、`examples/loop`（4 秒无缝循环）；`evals/studio.py` 在隔离副本中自测合成、字幕、音频对比、编码与导出审查；`docs/studio.md` 为完整现场指南。
- **Agent 接入**：Agent Skills 格式的 `SKILL.md`，同时提供 Claude Code 与 Codex CLI 插件市场入口（`plugin.json` / `.claude-plugin/marketplace.json`），以及 Releases 里的 `cinetic-studio.zip` / `cinetic-studio.skill` 下载。

## 怎么安装

```bash
# 方式一：skills CLI（推荐，安装当前默认分支的 Studio）
npx skills add Leonxlnx/cinetic --skill cinetic-studio

# 需要旧版 Remotion 套件（React / Remotion 项目）时追加
npx skills add Leonxlnx/cinetic --skill cinetic

# 方式二：Claude Code 插件（含 Studio 与 Cinetic 2 Remotion kit）
# 在 Claude Code 里逐条执行：
#   /plugin marketplace add Leonxlnx/cinetic
#   /plugin install cinetic@cinetic

# 方式三：Codex CLI 插件
codex plugin marketplace add Leonxlnx/cinetic
codex plugin add cinetic@cinetic

# 方式四：手动 / 离线
#   把仓库里的 skills/cinetic-studio 整个文件夹复制到你的技能目录并保持目录名不变；
#   或从 https://github.com/Leonxlnx/cinetic/releases/latest 下载
#   cinetic-studio.zip / cinetic-studio.skill 解压到技能目录。

# 运行本地绘制 / 音频 / 审片工具所需依赖（Python 3.10+，另需 FFmpeg 含 libx264 与 ffprobe）
python -m pip install numpy scipy skia-python uharfbuzz opencv-python-headless
# 可选：Canvas 逐帧导出还需 Playwright 与本地 Chromium
# 旧 Cinetic 2 Remotion 套件：Node 22+、ffmpeg 6+，首次渲染自动下载 Remotion 无头 Chromium
```

## 怎么用

1. **发一个 brief**：在已装技能的编码 Agent（Claude Code、Codex 等）里点名 `$cinetic-studio`，写清受众、时长、语言、比例、交付要求与可用素材。例如：

```text
Use $cinetic-studio to make a 20-second feature film for our translator.
Show how the same invitation changes when you write to a friend instead of a new client.
Deliver the movie with music, sound effects, credits and editable source.
```

2. **先看离线研究再开工（可选）**：用浏览器打开安装目录里的 `skills/cinetic-studio/assets/studies.html`，按 `1`–`4` 切换四个动效研究、按 `Space` 播放暂停、方向键逐帧查看；`assets/phrasing.html` 可加载自己的录音 / 字体，把词拖到波形位置比较两版时序，再「Save HTML」或「Copy Python」带进成片。
3. **渲染与改片**：成片与工程输出到技能目录之外的独立目录；先出静帧 / 半尺寸预览确认调色与节奏，再渲染终片。渲染器可自选——Studio 的本地 Python 工具不绑定 Remotion，也可用你现有的渲染管线（参见 `references/tools.md`）。
4. **审片与交付**：按技能的审片清单检查时长、解码帧、色彩、寻址、音频电平（Web 建议约 −15 至 −14 LUFS、真峰值低于 −1 dBTP）与转场衔接；交付时先给可播放影片，再给可编辑源码 / 重建路径、精简 credits 与素材边界说明。
5. **旧项目**：已有 React / Remotion 工程时改用 `cinetic` 技能与 `kit/`，按 `docs/setup.md` 用 `frames.mjs` 出图、渲染、局部渲染与混音。

## 注意事项

- **许可分层**：仓库与技能包 MIT；但 Studio 的音乐 / 音效目录只是链接到各自来源，录音、字体、品牌素材各有自己的许可，发布前必须逐个核对是否允许剪辑、同步与分发，并按需在成片里署名；上游明确成片及其第三方素材不属于技能包许可范围。
- **本地依赖**：Studio 的 Python 工具需 Python 3.10+ 与 FFmpeg（libx264、ffprobe），绘图 / 音频 / 审片工具还要 `numpy`、`scipy`、`skia-python`、`uharfbuzz`、`opencv-python-headless`；Canvas 逐帧导出可选 Python Playwright + Chromium。旧 Cinetic 2 套件需 Node 22+、ffmpeg 6+ 与 Remotion（首次渲染下载无头 Chromium）；Remotion 对达到规模的公司需购买许可。
- **Agent 与素材边界**：brief、参考片段与私有素材会发送给所选编码 Agent 及其模型；上游要求把账号与个人信息排除在画面之外，私有素材与声音不得进入可再分发交付物，虚构内容、真实录屏与重建画面需在交付说明中如实标注。
- **质量判断**：成片质量取决于所用 Agent 与模型；`docs/studio-previews.md` 的 field tests 是编辑评审与修订记录，不构成任何模型的胜率或基准；技能会给出严格的版式、节奏与审片规则，但最终审美仍需人工验收。
- **资源消耗**：默认 1920×1080 / 60fps 渲染对 CPU / GPU、内存与磁盘占用较高；渲染长片应分段、限制并发并保留上一次可用导出。
- **更新频率**：2026-09-28 创建，当前 v3.1.0（2026-12-26），版本迭代快，技能目录结构与参考文档会随版本变化；开放 issue 约 81 个。
