---
record_type: entry-record
id: open-3d-skills
name_zh: "Open 3D Skills 网页 3D 与动效技能集"
name_en: "Open 3D Skills — Nine Agent Skills for 3D & Animated Websites"
summary_zh: "九个给编码 Agent 的 3D 网页与动效技能：three.js 代码搭实时场景、滚动驱动短片、透明视频、跟随光标的角色绑定、机器爆炸图、产品快剪、AI 动图规划，以及无头浏览器自检与 60fps 帧级录屏；一条 npx 命令装入 Claude Code / Codex / Cursor / Gemini CLI 等宿主。"
summary_en: "Nine agent skills for 3D and animated websites: code-built three.js scenes, scroll films, transparent video, cursor rigs, exploded views, product reels, browser QA and 60 fps capture."
category: design-creative
mode: install
tags: [3d-modeling, motion-design, agent-skills, threejs, video-production, skill-pack]
languages: [javascript, python]
doc_languages: [en]
license: MIT
homepage: https://github.com/Moh4696/open-3d-skills
repo: https://github.com/Moh4696/open-3d-skills
tier: standard
metrics:
  stars: 774
  pushed_at: "2026-11-30T17:25:54Z"
  checked_at: "2026-12-17"
  archived: false
related: [huashu-art-motion, vibe-knowledge-film, remotion-skills]
aliases: [Open 3D Skills, open3d-skills]
added_at: "2026-12-17"
updated_at: "2026-12-17"
risk_notes: "仓库文案与工具数自相矛盾：README 正文与徽章写 nine / 9 个技能，仓库描述仍写 Eight，实际 `skills/` 下是 9 个目录，以目录为准。脚本依赖不轻：`npx skills` 要 Node 22.20+；Python 3.9+ 需装 Playwright / Pillow / NumPy / OpenCV（`pip install -r requirements.txt` 后 `python3 -m playwright install chromium webkit`）与 PATH 里的 ffmpeg。九个技能里有四个需要自备任意一家的图像或视频生成服务与 Key：scroll-film / motion-assets / alpha-cutout / cursor-rig，会产生外部费用且素材会发给所选服务；其余五个不需要生成服务。`curl ... install.sh | bash` 是远端脚本，会 clone 到 `~/.open-3d-skills` 并软链到各 Agent 目录，执行前先读一遍；带 `--uninstall` 可撤销。技能声明不偷装东西、不保存 API Key，但 skill 只给指令，实际出片靠本机浏览器与生成服务。2026-10-31 创建、最后推送 2026-11-30，迭代较快。"
---

# Open 3D Skills 网页 3D 与动效技能集

> 让编码 Agent 用代码做出 3D 网页、滚动短片与产品 reel。上游：[Moh4696/open-3d-skills](https://github.com/Moh4696/open-3d-skills) · 许可证：MIT

## 这是什么

一套 **九个面向编码 Agent 的 3D / 动效技能**（每个技能就是带 `SKILL.md` 的普通目录，兼容任何 Agent Skills 宿主）。所有技法都先在真实站点里用过、脚本在真实素材上跑过，主路线是「用代码建 3D」，而不是加载模型文件。

| 技能 | 做什么 | 自带 |
|---|---|---|
| `threejs-scene` | 用代码搭实时 3D 站点（建筑、车辆、机器、风景）：天空与太阳预设混合、柔和贴合阴影、AO、Bloom、实例化、轮廓放样、着色器补丁、镜头飞行、画质分档 | 60fps 起步场景 + 灯光 / 几何 / 着色器 / 性能笔记 |
| `scroll-film` | 由生成片段做滚动驱动短片：首尾帧串联、字幕停留、手机版、加载顺序、减弱动效 | `scroll-film.js` 引擎、帧 / 视频预处理脚本、接缝检查 |
| `motion-assets` | 规划与生成 AI 图片与片段而不烧钱：先出资产清单（提示词 + 成本）、统一视觉、按能力选模型、限流与日志 | 循环点检查修复、外扩图贴回工具 |
| `alpha-cutout` | 从按键色底板素材做透明视频：逐帧底板测量、边缘去混色、输出涵盖 Safari | 底板生成、抠像（叠加 alpha MP4、VP9 alpha、WebP 帧）、WebGL alpha 播放器 |
| `cursor-rig` | 画出来的角色扭头跟随光标：同一固定身体上的姿态网格 + 实时眨眼 | 绑定生成（对齐、等步、补间）与弹簧驱动的 canvas 播放器 |
| `exploded-view` | 解释机器如何运转：分阶段爆炸、透视、剖切、带引线的标注、拾取 | `explode.js` + 电机演示 |
| `render-reel` | 快速「3D 工序感」产品 reel：一模型穿过珊瑚色灯箱、单色棚拍 + 镜面地板、外观切换、自绘线框碎成尘再凝固，按参考片逐拍对时 | `reel.js` 套件 + 读参考视频出对照表 / 剪辑点 / 节奏图的脚本 |
| `site-check` | 用无头 Chromium 与 WebKit 在三种尺寸下检查 3D / 动效页：帧时、draw call、报错、空白画布、溢出、减弱动效 | 出报告与对照表的检查器、支持 Range 的本地服务 |
| `frame-capture` | 用虚拟时钟对任意页面做帧精确的 60fps 录屏；可出带标注的并排 / 叠放对比 | 录制器、对比构建器、本地服务 |

## 怎么安装

前置：Node **22.20+**（`npx skills` CLI 要求）。技能本身只是说明文件，但脚本另需 Python 3.9+ 与下列依赖。

```bash
# 主路线：npx skills 交互选择要装的技能与目标 Agent（Claude Code / Codex / Cursor / Gemini CLI / OpenCode / Antigravity 等）
npx skills add Moh4696/open-3d-skills

# 非交互：全部技能、全局、所有 Agent
npx skills add Moh4696/open-3d-skills -g -y

# 只装某一个技能 / 之后升级
npx skills add Moh4696/open-3d-skills --skill threejs-scene
npx skills update

# 不用 Node 的 shell 安装器（克隆到 ~/.open-3d-skills 后软链进检测到的各 Agent；支持 --copy / --uninstall / 指定技能）
curl -fsSL https://raw.githubusercontent.com/Moh4696/open-3d-skills/main/install.sh | bash
```

其他宿主：

```bash
# Claude Code 插件市场
/plugin marketplace add Moh4696/open-3d-skills
/plugin install open-3d-skills@open-3d-skills

# Codex 插件市场
codex plugin marketplace add Moh4696/open-3d-skills
codex plugin add open-3d-skills@open-3d-skills

# Gemini CLI 扩展
gemini extensions install https://github.com/Moh4696/open-3d-skills
```

运行时依赖（到一个能跑脚本的仓库根目录执行）：

```bash
python3 --version              # 需要 3.9+
pip install -r requirements.txt
python3 -m playwright install chromium webkit
ffmpeg -version                # 需在 PATH 中
```

## 怎么用

四步流水线，可整体交给 Agent，也可单点调用：

1. **规划** ── `motion-assets`：写出概念、资产清单、每条提示词与成本，**等你确认后才花钱**。
2. **制作** ── 用 `threejs-scene` 建能实时交互的部分；用 `scroll-film` / `alpha-cutout` / `cursor-rig` 把生成片段变成页面动效；用 `exploded-view` 拆机器、用 `render-reel` 按参考片节奏剪产品 reel。
3. **自检** ── `site-check` 在真实浏览器（Chromium + WebKit × 三种尺寸）逐状态取图，遇报错、空白画布、手机布局破损即判失败。
4. **交付** ── `frame-capture` 把结果录成顺滑 60fps 视频，并生成前后对比图。

典型指令（交给已装技能的 Agent）：

```text
用 open-3d-skills 给这个产品页做一个 threejs-scene 实时 3D 场景，
再写一条 4 秒的 render-reel 产品短片；完成后用 site-check 检查三种尺寸并导出 60fps 录屏。

只调用 exploded-view：把这个电机的层级改成“外壳抬起 → 端盖/风扇/转子沿轴滑出 → 外壳转透视 → 复位”。
```

- 模块是纯 ES Module，与 React / Vue / Svelte 无关都能用；`exploded-view` 也支持加载 GLB 模型
- 每个技能互相引用但可单独安装（`--skill <name>`）
- 与同作者的 [Cinematic Skill](https://github.com/Moh4696/cinematic-skill) 等技能配合时，由 `motion-assets` 供图

## 注意事项

- **自相矛盾的文案**：README 写「nine agent skills」，仓库描述仍写「Eight」；以 `skills/` 下 9 个目录为准。
- **一半技能需要生成服务**：`scroll-film`、`motion-assets`、`alpha-cutout`、`cursor-rig` 本质是处理 AI 生成的图片 / 视频 / 片段，需自备任意一家生成服务与 Key；`threejs-scene`、`exploded-view`、`render-reel`、`site-check`、`frame-capture` 无需生成服务。
- **环境偏重**：Node 22.20+、Playwright 双内核浏览器、FFmpeg 三样缺一不可；Windows 上 shell 安装器请加 `--copy` 或改用 `npx skills`。
- **远端安装脚本**：`curl ... | bash` 会克隆到 `~/.open-3d-skills` 并写入多个 Agent 的技能目录，先读脚本内容再执行；`--uninstall` 可清理。
- **素材与版权**：生成或复刻的素材来自第三方模型与你的自有素材，最终成片的版权与商用合规需自行确认。
- **维护状态**：2026-10-31 创建、最后推送 2026-11-30（约 2 周无更新），774 star；单人作者维护，`npx skills` 首次使用后建议记下版本。
