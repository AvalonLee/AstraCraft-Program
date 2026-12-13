---
record_type: entry-record
id: huashu-art-motion
name_zh: "花叔 Art in Motion 艺术动画 Skill"
name_en: "huashu-art-motion — Art in Motion"
summary_zh: "花叔开源的「用代码让画动起来」技能：36 种艺术风格、9 种解说动画语法、8 类参数化片段，把名画、壁画、像素场景做成会动的影片，附旁白影片的参考工程与全风格样片下载。"
summary_en: "Huashu's art-in-motion skill: 36 art styles, 9 explainer animation grammars and 8 parameterized clip types that animate paintings and pixel worlds in code, with reference narrated films."
category: design-creative
mode: install
tags: [motion-design, explainer, agent-skills, video-production, image-generation]
languages: [javascript]
doc_languages: [en, zh]
license: MIT
homepage: https://www.huasheng.ai/skills/huashu-art-motion/
repo: https://github.com/alchaincyf/huashu-art-motion
tier: standard
metrics:
  stars: 8654
  pushed_at: "2026-12-11T09:10:16Z"
  checked_at: "2026-12-13"
  archived: false
related: [huashu-design, huashu-skills, vibe-knowledge-film]
aliases: [huashu-art-motion, Art in Motion, 艺术动画, 花叔动画]
added_at: "2026-12-13"
updated_at: "2026-12-13"
risk_notes: "MIT。技能正文与多数参考文档是中文：README 提供英 / 印尼 / 日文导读，但装进 Agent 的技能本体不做翻译，非中文 Agent 需先说明语言偏好。出片仍要编码 Agent + 无头浏览器 + ffmpeg，具体依赖与命令以技能内文档为准，本仓库不复述。示例片中的名画取自 The Met Open Access 的 CC0 原件，逐帧重绘由代码生成；若替换为自有或第三方素材，版权与商用授权需自行确认。9 号语法「presenter-led finance explainers」只给语法卡与代码快照，需自带人物素材才能跑通。2026-10-06 创建、2026-12-11 更新至 v1.3.2，发版活跃（6 个 release）。"
---

# 花叔 Art in Motion 艺术动画 Skill

> 35+ 种艺术风格 × 9 种解说语法，让静态的画在代码里动起来。上游：[alchaincyf/huashu-art-motion](https://github.com/alchaincyf/huashu-art-motion) · 许可证：MIT · 指南：[huasheng.ai](https://www.huasheng.ai/skills/huashu-art-motion/)

## 这是什么

花叔（alchaincyf）开源的艺术动画技能，主线是「**用代码让画动起来**」：不给视频模型喂提示词，而是让编码 Agent 按风格规范写出可逐帧渲染的画面，因此风格稳定、可复现、不烧生成额度。

- **36 种艺术风格**：从 4 万年前洞穴壁画到 8-bit 像素，同一场景换风格不换构图；每套风格有配色、笔触与镜头语言规范
- **9 种解说动画语法**：白板（讲关系最合适）、Vox 式（图形与信息拼贴）、长卷穿越等，每种都配可跑的样片
- **8 类参数化片段**：把常用镜头做成可调参数的片段，避免每次从零写
- **参考工程**：随仓库给出带旁白的完整影片代码快照，以及全风格 demo（MP4 可从 Release v1.0.0 下载）
- **被外部复用**：开源设计工作台 Open Design 的 motion-design 技能把它作为设计源收录（保留 MIT 与上游链接）

## 怎么安装

```bash
# 官方推荐：一行装进 Agent 技能目录
npx skills add alchaincyf/huashu-art-motion

# 或手动：克隆到 Claude Code / Codex 的技能目录
git clone https://github.com/alchaincyf/huashu-art-motion.git ~/.claude/skills/huashu-art-motion
```

装好后在 Claude Code / Codex 里直接派活；出片所需的浏览器与 ffmpeg 等环境，按技能内的说明准备。

## 怎么用

1. 说清要动的画与讲述目标（哪张画 / 哪个场景、想讲什么关系、要多长）。
2. 让 Agent 选风格与语法：参考风格总览图，或指定某一套（如凡高式的笔触方向取自原画的 structure tensor）。
3. 先要一段短样片确认风格，再放全片；旁白影片按「语法 + 参数化片段」拼装。
4. 需要现成参考时，直接拉 Release v1.0.0 的样片与仓库里的 demo 工程对照。
5. 中文指南与样式索引见 [huasheng.ai 技能页](https://www.huasheng.ai/skills/huashu-art-motion/)。

## 注意事项

- **技能本体是中文**：README 有多语种导读，但装进 Agent 的说明与参考文档不翻译。
- **环境仍需自备**：编码 Agent + 无头浏览器 + ffmpeg；依赖清单以技能内文档为准。
- **素材版权**：示例名画是 The Met Open Access 的 CC0 原件、由代码重绘；换成自有素材时授权自负。
- **一套语法要自带素材**：presenter-led finance explainers 只给语法与代码快照，缺人物素材跑不起来。
- **活跃维护**：2026-10-06 创建、2026-12-11 更新至 v1.3.2，共 6 个 release。
