"""仓库级一致性守护：人工复核清单与核验快照不能与条目目录脱节。"""

from __future__ import annotations

import json
from pathlib import Path

from scripts._common import discover_entries


ROOT = Path(__file__).resolve().parents[1]
HEX40 = set("0123456789abcdef")


def load_json(relative_path: str) -> dict:
    return json.loads((ROOT / relative_path).read_text(encoding="utf-8"))


def test_manual_review_records_have_no_orphans_and_match_declared_license() -> None:
    """人工复核记录必须指向真实条目，且协议与条目声明一致（toolknit-desktop 孤儿记录回归）。"""
    records = load_json("verification/manual-review.json")["entries"]
    entries = {entry.id: entry for entry in discover_entries()}

    assert records, "manual-review.json 不应为空"
    for entry_id, record in records.items():
        assert entry_id in entries, f"孤儿记录：{entry_id} 不存在于 entries/，应删除或修正"
        declared = entries[entry_id].meta.get("license")
        assert record.get("license") == declared, (
            f"{entry_id} 人工复核协议 {record.get('license')!r} 与条目声明 {declared!r} 不一致"
            "（覆盖不会生效，应更新或删除该记录）"
        )


def test_manual_review_records_are_well_formed() -> None:
    records = load_json("verification/manual-review.json")["entries"]
    for entry_id, record in records.items():
        for field in ("license", "head_sha", "evidence_path", "evidence_sha", "reviewed_at", "evidence"):
            assert str(record.get(field) or "").strip(), f"{entry_id} 缺少字段 {field}"
        for field in ("head_sha", "evidence_sha"):
            value = str(record[field])
            assert len(value) == 40 and set(value) <= HEX40, f"{entry_id} 的 {field} 不是 40 位小写十六进制 SHA"
        assert record["evidence_path"] != "/" and not record["evidence_path"].startswith("/"), (
            f"{entry_id} 的 evidence_path 必须是上游仓库内的相对路径"
        )
        assert record["evidence"].startswith("https://github.com/"), (
            f"{entry_id} 的 evidence 应指向 GitHub 提交快照"
        )


def test_snapshot_covers_catalog_exactly() -> None:
    snapshot = load_json("verification/upstream-snapshot.json")["entries"]
    catalog_ids = {entry.id for entry in discover_entries()}

    assert set(snapshot) == catalog_ids, (
        f"快照与条目目录不一致：多出 {sorted(set(snapshot) - catalog_ids)[:5]}，"
        f"缺少 {sorted(catalog_ids - set(snapshot))[:5]}"
    )


def test_snapshot_manual_review_references_live_records() -> None:
    snapshot = load_json("verification/upstream-snapshot.json")["entries"]
    records = load_json("verification/manual-review.json")["entries"]
    declared_licenses = {entry.id: entry.meta.get("license") for entry in discover_entries()}

    for entry_id, record in snapshot.items():
        review = record.get("manual_review")
        if not review:
            continue
        assert entry_id in records, f"快照 {entry_id} 引用了不存在的人工复核记录"
        assert records[entry_id]["license"] == declared_licenses[entry_id], (
            f"快照 {entry_id} 关联的复核记录协议与条目声明不一致"
        )
        assert review.get("reviewed_at") == records[entry_id].get("reviewed_at")
        assert review.get("evidence") == records[entry_id].get("evidence")
