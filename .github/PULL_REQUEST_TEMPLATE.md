<!--
提交前请确认已在本地通过校验：
  python -m pip install -r scripts/requirements.txt
  python scripts/validate.py
  python scripts/gen_index.py        # 会重新生成 INDEX.md / docs/ecosystem.md，请一并提交
  python scripts/gen_site.py         # 会重新生成 site/data/skills.json 与 ecosystem.json，请一并提交
  python -m pytest tests/ -q
（PR 上的 index-check 与 link-check 必需检查失败会直接阻断合并）
-->

## 变更类型

- [ ] 新增条目（ENTRY.md）
- [ ] 更新条目（内容 / 评级 / 链接）
- [ ] 移除条目
- [ ] 结构 / 文档 / 脚本 / CI 变更

## 改动说明

<!-- 这个 PR 做了什么、为什么 -->

## 收录条目自查（如适用）

- [ ] 已参照 [目录条目格式规范](../docs/catalog-format.md) 创建文件并填好 frontmatter（id 等于目录名，category 等于一级目录名）
- [ ] 正文含与 mode 对应的上手小节（如「怎么安装」/「怎么接入」/「怎么部署运行」/「怎么阅读」），指令在代码块内、Agent 可执行
- [ ] 未搬运上游源码，仅给链接与安装指令
- [ ] 已跑 `python scripts/validate.py && python scripts/gen_index.py && python scripts/gen_site.py` 并提交生成的 `INDEX.md`、`site/data/skills.json` 等产物

## 关联

<!-- 关联的 Issue 编号，如 Closes #12 -->
