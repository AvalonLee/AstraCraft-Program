from pathlib import Path
from types import SimpleNamespace

import yaml

from scripts import sync_upstream_metrics as sync


SAMPLE = """---
record_type: entry-record
id: demo-tool
name_zh: 示例
name_en: Demo
summary_zh: "示例摘要，长度足够通过检查。"
summary_en: "A demo summary."
category: agent-infra
mode: deploy
tags: [ai-agent]
languages: [python]
license: MIT
homepage: https://github.com/example/demo
repo: https://github.com/example/demo
tier: standard
metrics:
  stars: 10
  pushed_at: "2026-01-01T00:00:00Z"
  archived: false
related: [other]
risk_notes: "原有风险提示。"
added_at: "2026-01-01"
updated_at: "2026-01-01"
---

# 示例

## 怎么部署运行

```bash
git clone https://github.com/example/demo
```

## 注意事项

- **其他说明**：保留这一条。
"""


def sample_item(**overrides) -> dict:
    item = {
        "repo": "https://github.com/example/demo",
        "status": "verified",
        "issues": [],
        "archived": False,
        "stars": 123,
        "pushed_at": "2026-12-30T10:00:00Z",
        "license": "MIT",
    }
    item.update(overrides)
    return item


def test_sync_updates_metrics_and_preserves_other_fields() -> None:
    out = sync.sync_entry_text(SAMPLE, sample_item(), "2026-12-31")
    assert "  stars: 123\n" in out
    assert '  checked_at: "2026-12-31"\n' in out  # 原缺 checked_at 自动补齐
    assert "  archived: false\nrelated: [other]" in out  # 不吞掉相邻顶级字段
    assert 'updated_at: "2026-12-31"' in out
    assert "原有风险提示。" in out
    assert "- **其他说明**：保留这一条。" in out
    # 幂等
    assert sync.sync_entry_text(out, sample_item(), "2026-12-31") == out
    yaml.safe_load(out.split("\n---\n", 1)[0][4:])


def test_sync_archived_downgrades_tier_and_adds_notes_idempotently() -> None:
    out = sync.sync_entry_text(SAMPLE, sample_item(archived=True), "2026-12-31")
    assert "tier: watch" in out
    assert "  archived: true\n" in out
    meta = yaml.safe_load(out.split("\n---\n", 1)[0][4:])
    assert "已归档" in meta["risk_notes"]
    assert "原有风险提示。" in meta["risk_notes"]
    assert out.count(sync.ARCHIVED_NOTE_PREFIX) == 1
    assert "- **其他说明**：保留这一条。" in out
    assert sync.sync_entry_text(out, sample_item(archived=True), "2026-12-31") == out


def test_sync_404_adds_warning_without_removing_entry() -> None:
    item = sample_item(issues=["E_REPO_NOT_FOUND"], status="blocked")
    out = sync.sync_entry_text(SAMPLE, item, "2026-12-31")
    assert sync.NOT_FOUND_NOTE_PREFIX in out
    assert "## 怎么部署运行" in out
    assert sync.sync_entry_text(out, item, "2026-12-31") == out


def test_bump_data_version_increments_suffix_same_day_and_resets_new_day() -> None:
    base = {"version": "261231a", "updated_at": "2026-12-31", "entry_count": 165}
    b = sync.bump_data_version(base, "2026-12-31", 165)
    assert b["version"] == "261231b"
    c = sync.bump_data_version(base, "2027-01-01", 166)
    assert c["version"] == "270101a"
    assert c["entry_count"] == 166


def test_recompute_snapshot_statuses_clears_license_conflict_and_prunes_orphans(
    tmp_path: Path, monkeypatch
) -> None:
    entry_file = tmp_path / "ENTRY.md"
    entry_file.write_text(SAMPLE, encoding="utf-8")
    fake_entry = SimpleNamespace(id="demo-tool", entry_file=entry_file)
    monkeypatch.setattr(sync, "discover_entries", lambda: [fake_entry])

    snapshot = {
        "generated_at": "now",
        "entries": {
            "demo-tool": {
                "repo": "https://github.com/example/demo",
                "head_sha": "abc123",
                "status": "needs-review",
                "health_score": 75,
                "max_tier": "standard",
                "issues": ["E_LICENSE_CONFLICT"],
                "archived": False,
                "has_readme": True,
                "license": "Apache-2.0",
                "pushed_at": "2026-12-30T10:00:00Z",
                "stars": 123,
                "topics": [],
                "description": "",
            },
            "owner-legacy": {"repo": "https://github.com/old/repo"},
        },
    }
    out = sync.recompute_snapshot_statuses(snapshot, manual_review={})
    assert set(out["entries"].keys()) == {"demo-tool"}
    rec = out["entries"]["demo-tool"]
    # SAMPLE 声明 MIT、安装源指向 example/demo，上游 Apache-2.0 → E_LICENSE_CONFLICT 仍在
    assert rec["status"] == "needs-review"
    assert "E_LICENSE_CONFLICT" in rec["issues"]

    # 修正 ENTRY.md license 为上游值后重算 → 冲突消失且转为 verified
    entry_file.write_text(SAMPLE.replace("license: MIT", "license: Apache-2.0"), encoding="utf-8")
    out2 = sync.recompute_snapshot_statuses(snapshot, manual_review={})
    rec2 = out2["entries"]["demo-tool"]
    assert rec2["issues"] == []
    assert rec2["status"] == "verified"
