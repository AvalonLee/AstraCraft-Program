---
record_type: entry-record
id: stanford-oval-storm
name_zh: "STORM 知识研究系统"
name_en: "STORM"
summary_zh: "斯坦福开源的主题研究与长篇知识文章生成系统，通过多视角检索组织有引用的内容。"
summary_en: "Stanford's open system for topic research and long-form knowledge writing using multi-perspective retrieval and citations."
category: research-intel
mode: deploy
tags: [research, search, multi-agent, writing]
languages: [python]
doc_languages: [zh, en]
license: MIT
homepage: https://github.com/stanford-oval/storm
repo: https://github.com/stanford-oval/storm
tier: watch
metrics:
  stars: 32112
  pushed_at: "2025-09-30T18:07:21Z"
  checked_at: "2026-12-31"
  archived: false
related: []
aliases: []
risk_notes: "停维降级观察：上游超过 180 天未推送（已降为 watch，不进推荐）；本条目只提供导航；安装会下载并运行第三方代码，执行前应复核上游 README、依赖、权限与许可证全文。"
added_at: "2026-08-27"
updated_at: "2026-12-31"
---

# STORM 知识研究系统（STORM）

## 这是什么

斯坦福开源的主题研究与长篇知识文章生成系统，通过多视角检索组织有引用的内容。 本条目是天工计划的目录记录，不包含或再分发上游源码。

## 怎么部署运行

先获取上游仓库，再严格按照其 README 选择与你环境匹配的安装方式：

```bash
git clone --depth 1 https://github.com/stanford-oval/storm.git
cd storm
```

## 怎么用

从上游 README 的快速开始、依赖和配置章节入手；涉及服务、云资源、模型或凭据时，先在隔离环境验证最小示例。

## 注意事项

- **上游超 12 个月未更新**：默认分支最后推送为 2025-09-30，距今已超一年无新提交；仓库未归档但维护活性低，采用前请评估依赖兼容性或社区分叉。
- 本条目只提供导航；安装会下载并运行第三方代码，执行前应复核上游 README、依赖、权限与许可证全文。
- 本条目的许可证标注来自自动上游核验，最终以上游 LICENSE 全文为准。

