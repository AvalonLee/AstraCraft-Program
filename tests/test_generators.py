import json
from pathlib import Path

from scripts import gen_site
from scripts._common import discover_entries
from scripts.gen_site import license_bucket, outputs_match


def test_duplicate_upstream_repos_keep_separate_verification(tmp_path: Path, monkeypatch) -> None:
    snapshot = tmp_path / "snapshot.json"
    snapshot.write_text(
        json.dumps({
            "generated_at": "now",
            "entries": {
                "a": {"repo": "https://github.com/example/shared", "status": "verified"},
                "b": {"repo": "https://github.com/example/shared", "status": "needs-review"},
            },
        }),
        encoding="utf-8",
    )
    monkeypatch.setattr(gen_site, "SNAPSHOT_PATH", snapshot)

    verification, _ = gen_site.load_verification()

    assert verification["a"]["status"] == "verified"
    assert verification["b"]["status"] == "needs-review"


def test_every_declared_license_maps_to_a_bucket() -> None:
    unmapped = {
        entry.meta["license"]
        for entry in discover_entries()
        if entry.meta.get("license") not in (None, "", "UNKNOWN")
        and license_bucket(entry.meta["license"]) == "unknown"
    }
    assert unmapped == set()


def test_generated_timestamp_does_not_cause_site_drift(tmp_path: Path) -> None:
    data = tmp_path / "data"
    data.mkdir()
    stored = {"generated_at": "old", "count": 1, "categories": [], "skills": [{"id": "a"}]}
    fresh = {"generated_at": "new", "count": 1, "categories": [], "skills": [{"id": "a"}]}
    (data / "skills.json").write_text(json.dumps(stored), encoding="utf-8")

    assert outputs_match(fresh, data) is True


def test_real_site_drift_is_detected_without_writing(tmp_path: Path) -> None:
    data = tmp_path / "data"
    data.mkdir()
    stored = {"generated_at": "old", "count": 1, "categories": [], "skills": [{"id": "a"}]}
    fresh = {"generated_at": "new", "count": 2, "categories": [], "skills": [{"id": "a"}, {"id": "b"}]}
    original = json.dumps(stored)
    (data / "skills.json").write_text(original, encoding="utf-8")

    assert outputs_match(fresh, data) is False
    assert (data / "skills.json").read_text(encoding="utf-8") == original


def test_md_to_html_renders_pipe_table() -> None:
    md = (
        "| 能力 | 平台 |\n"
        "|------|------|\n"
        "| 搜索 | 小红书 |\n"
        "| 评论 | 抖音 |"
    )
    out = gen_site.md_to_html(md)
    assert "<table><thead><tr><th>能力</th><th>平台</th></tr></thead>" in out
    assert "<tbody><tr><td>搜索</td><td>小红书</td></tr>" in out


def test_md_to_html_table_escapes_and_inline() -> None:
    md = "| 名称 | 命令 |\n|---|---|\n| 安装 | `uv sync` |"
    out = gen_site.md_to_html(md)
    assert "<code>uv sync</code>" in out


def test_md_to_html_keeps_pipe_paragraph() -> None:
    out = gen_site.md_to_html("竖线 a | b 只是普通文本")
    assert "<table>" not in out
    assert "a | b" in out


def test_ecosystem_json_drift_is_checked_separately(tmp_path: Path) -> None:
    data = tmp_path / "data"
    data.mkdir()
    eco = {"generated_at": "t1", "count": 1, "items": [{"id": "x"}]}
    (data / "ecosystem.json").write_text(json.dumps(eco), encoding="utf-8")

    changed = {"generated_at": "t2", "count": 0, "items": []}
    assert outputs_match(eco, data, filename="ecosystem.json") is True
    assert outputs_match(changed, data, filename="ecosystem.json") is False


def test_index_render_excludes_ecosystem_entries(tmp_path: Path) -> None:
    from scripts import gen_index
    from scripts._common import REPO_ROOT, Entry

    main_entry = Entry(
        path=REPO_ROOT / "entries/agent-infra/demo-main",
        meta={"id": "demo-main", "category": "agent-infra", "name_zh": "主库示例", "mode": "install", "tier": "standard", "license": "MIT", "tags": [], "languages": []},
    )
    eco_entry = Entry(
        path=REPO_ROOT / "entries/agent-infra/demo-eco",
        meta={"id": "demo-eco", "scope": "ecosystem", "ecosystem_group": "dev-tools", "category": "agent-infra", "name_zh": "副清单示例", "mode": "deploy", "tier": "standard", "license": "MIT", "tags": [], "languages": []},
    )
    md = gen_index.render([main_entry, eco_entry])
    assert "demo-main" in md
    assert "demo-eco" not in md
    eco_md = gen_index.render_ecosystem([main_entry, eco_entry], snap_info={})
    assert "demo-eco" in eco_md and "副清单示例" in eco_md
