# 贡献指南

AstraCraft Program（天工计划）是**轻量索引库**：每个条目只保存一个 `ENTRY.md`（介绍 + 上手指令），
不收录源码快照。因此贡献流程很简单，三条路径任选。

所有新增条目必须在 frontmatter 声明 `record_type: entry-record`。该文件是目录数据，不是可安装 Skill；本项目不收录上游源码，也禁止把条目自身作为安装目标。格式边界见 [catalog-format.md](catalog-format.md)。

先读这两份文档，能少走弯路：

- [收录标准](admission-criteria.md) —— 什么能收，什么不能收
- [如何编写 ENTRY.md](writing-skill-md.md) —— 条目文件的写法与 frontmatter

---

## 三条参与路径

### 路径一：推荐一个项目（最轻量）

不确定它能不能收？先开 Issue，用
[「推荐收录」模板](https://github.com/AvalonLee/AstraCraft-Program/issues/new?template=new-entry.yml)。
填仓库地址、你觉得它好在哪、大致属于哪个分类、拿到后怎么用。维护者会做初筛。

**适合**：你发现了好东西但没精力走完整流程。

### 路径二：直接提 PR 新增条目（推荐）

走完下面的「新增条目三步」，PR 里会自动带上 checklist，逐条勾选即可。

**适合**：你已经用过这个项目，能写清“是什么 + 怎么上手”。

### 路径三：报告问题

链接失效、内容有误、上游删库——开 Issue 用
[「报告问题」模板](https://github.com/AvalonLee/AstraCraft-Program/issues/new?template=report-issue.yml)。

**权利人下架请求**：如果你是某个被收录项目的著作权人，希望本仓库移除相关内容，
请开 Issue 或发邮件至 [avalonli@qq.com](mailto:avalonli@qq.com)。我们承诺 **7 日内处理**，无需法律文书，一句话说明即可。

---

## 新增条目三步

### 第 1 步：创建条目文件

```bash
# 在仓库根目录执行
mkdir -p entries/<分类>/<你的id>
touch entries/<分类>/<你的id>/ENTRY.md
```

`id` 规则：小写字母、数字、连字符；**必须等于目录名**；全局唯一。

八个一级分类：`writing-docs`、`dev-engineering`、`design-creative`、`research-intel`、
`ops-automation`、`business-office`、`agent-infra`、`meta-skillcraft`。

### 第 2 步：填内容

- **frontmatter**：必填字段见 [目录条目格式规范](catalog-format.md) 与 [写作指南](writing-skill-md.md)。
  最容易错的三处：`id` ≠ 目录名、`category` ≠ 一级目录名、`license` 留空。
- **`mode` 四选一**：`install` / `connect` / `deploy` / `read`。判定顺序 install > deploy > connect > read。
- **正文**：四节「是什么 / 怎么上手 / 怎么用 / 注意事项」。上手指令的小节名按 mode 写：
  「怎么安装 / 怎么接入 / 怎么部署运行 / 怎么阅读」，必须给可执行的代码块。
- 不要搬运上游源码，只给链接和指令。

### 第 3 步：本地校验

```bash
python scripts/validate.py          # frontmatter + mode/标题 + 去重
python scripts/gen_index.py         # 重新生成 INDEX.md
python scripts/gen_site.py          # 重新生成 site/data/skills.json
```

三条都过了再提 PR。CI 会跑同样的检查，本地先过能省一轮往返。

**记得把生成后的 `INDEX.md` 与 `site/data/skills.json` 一起提交**——CI 会重新渲染并 diff，不一致直接失败。
详情页 `site/skills/*.html` 由部署工作流在发布时生成，**不要提交**（已列入 .gitignore）。

本地预览站点：

```bash
python scripts/gen_site.py
python -m http.server -d site    # 浏览器开 http://localhost:8000
```

---

## PR 会被拒绝的常见原因

| 原因 | 说明 |
|---|---|
| `id` 与目录名不一致 | frontmatter 的 id 必须等于所在目录名 |
| `category` 与一级目录名不一致 | 分类必须与物理路径对应 |
| `mode` 缺失或与正文小节不匹配 | 如 `mode: deploy` 却只写了「怎么安装」 |
| frontmatter 缺必填字段 | 用 `validate.py` 检查 |
| 没有对应小节 / 没有代码块 | Agent 没法上手，等于没收录 |
| 正文搬运了上游源码 | 本仓库只给链接与指令，不转载源码 |
| 忘了更新 INDEX.md / skills.json | 跑一下生成脚本就行 |
| 重复收录 | 同一个 `repo` 已存在，或该项目在 CHANGELOG「已移除」名单里 |

---

## 环境

脚本用 Python 3.9+，依赖只有两个：

```bash
pip install -r scripts/requirements.txt   # pyyaml, jsonschema
```

Windows 用户建议在 Git Bash 下操作，`.gitattributes` 已强制 LF，不用改 `core.autocrlf`。

---

## 分支与发布流程

- `main` 是**默认分支**（GitHub 仓库默认分支、稳定基线）：对外展示与克隆的入口，
  一般不直接在此开发，仅通过 `dev` -> `main` 的合并更新。
- `dev` 是**开发分支**：所有修改、新增条目都先推送到 `dev`。
- 需要走 PR 时，**从 `dev` 切分支**（不要从 `main` 切，否则 `dev` 前进后必然要交叉合并）：
  ```bash
  git switch -c feat/2026-10-28-xxx dev
  ```
- 日常操作：
  ```bash
  git checkout dev            # 确保在 dev 上
  # ... 修改、写 ENTRY.md ...
  git commit -m "..."
  git push origin dev         # 日常只推 dev
  ```
- 发布到 `main`：由维护者/用户下令后，将 `dev` 合并进 `main`（通常为 fast-forward）并推送。
  **不要**未经许可自行把 `dev` 合并进 `main`。
