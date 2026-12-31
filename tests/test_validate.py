import json

from scripts._common import REPO_ROOT, discover_entries
from scripts.catalog_types import RecordType, parse_catalog_document, validate_document_boundary


def test_root_is_the_only_installable_skill() -> None:
    root = parse_catalog_document(REPO_ROOT / "SKILL.md", REPO_ROOT)
    validate_document_boundary(root)

    assert root.record_type is RecordType.INSTALLABLE_SKILL
    assert all(
        parse_catalog_document(entry.entry_file, REPO_ROOT).record_type
        is RecordType.ENTRY_RECORD
        for entry in discover_entries()
    )


def test_all_current_entries_pass_the_format_boundary() -> None:
    entries = discover_entries()

    version = json.loads((REPO_ROOT / "data-version.json").read_text(encoding="utf-8"))
    assert len(entries) == version["entry_count"]
    for entry in entries:
        validate_document_boundary(parse_catalog_document(entry.entry_file, REPO_ROOT))


def test_extract_section_code_skips_fence_language() -> None:
    from scripts._common import extract_section_code

    body = "## 怎么接入\n\n```bash\necho ok\n```\n\n## 怎么用\n"
    assert extract_section_code(body, ("## 怎么接入",)) == "echo ok"
    assert extract_section_code(body, ("## 怎么部署运行",)) == ""


def _fake_entry(meta: dict):
    from scripts._common import Entry

    return Entry(path=REPO_ROOT / "entries" / "agent-infra" / str(meta.get("id", "fake-item")), meta=meta)


def test_main_unknown_license_must_be_watch() -> None:
    from scripts._common import Reporter
    from scripts.validate import check_scope_rules

    rep = Reporter("t")
    check_scope_rules(_fake_entry({"id": "a", "tier": "standard", "license": "UNKNOWN"}), rep)
    assert rep.errors

    ok = Reporter("t")
    check_scope_rules(_fake_entry({"id": "b", "tier": "watch", "license": "UNKNOWN"}), ok)
    assert ok.errors == []


def test_ecosystem_group_required_only_for_ecosystem_scope() -> None:
    from scripts._common import Reporter
    from scripts.validate import check_scope_rules

    missing = Reporter("t")
    check_scope_rules(_fake_entry({"id": "a", "tier": "standard", "scope": "ecosystem"}), missing)
    assert missing.errors

    stray = Reporter("t")
    check_scope_rules(
        _fake_entry({"id": "b", "tier": "standard", "ecosystem_group": "dev-tools"}), stray
    )
    assert stray.errors

    valid = Reporter("t")
    check_scope_rules(
        _fake_entry({"id": "c", "tier": "standard", "scope": "ecosystem", "ecosystem_group": "dev-tools"}),
        valid,
    )
    assert valid.errors == []


def test_related_must_reference_real_entry_ids() -> None:
    from scripts._common import Reporter
    from scripts.validate import check_related

    rep = Reporter("t")
    check_related(_fake_entry({"id": "a", "related": ["b", "mcp", "a"]}), {"a", "b"}, rep)
    assert len(rep.errors) == 2  # "mcp" 标签词与自指 "a" 被拒，"b" 放行
