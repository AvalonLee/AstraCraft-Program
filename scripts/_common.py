"""AstraCraft Program（天工计划）脚本共享工具。

提供条目发现、ENTRY.md frontmatter 加载与常量定义，供 validate.py / gen_index.py 复用。

AstraCraft Program 的收录形态：每个条目只保存一个 `ENTRY.md`（介绍 + 上手指令），
不收录上游源码快照。Agent 通过该文件快速定位并上手对应项目。
"""

from __future__ import annotations

import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.stderr.write(
        "缺少依赖 PyYAML。请执行：pip install -r scripts/requirements.txt\n"
    )
    raise SystemExit(2)


REPO_ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = REPO_ROOT / "scripts" / "schema" / "meta.schema.json"
TAG_VOCAB_PATH = REPO_ROOT / "scripts" / "schema" / "tag_vocabulary.json"
TEMPLATE_DIR = REPO_ROOT / "_template"
INDEX_PATH = REPO_ROOT / "INDEX.md"
CHANGELOG_PATH = REPO_ROOT / "docs" / "CHANGELOG.md"

# 每个条目标签数上限（Phase 2 标签治理：强制挑最有代表性的）
TAG_CAP = 8

# 一级分类：目录名 -> (中文名, 定位)
CATEGORIES: dict[str, tuple[str, str]] = {
    "writing-docs": ("写作与文档", "文案、报告、技术写作、文档生成"),
    "dev-engineering": ("研发与代码", "编码、重构、测试、代码审查"),
    "design-creative": ("设计与创意", "UI/UX、视觉、品牌、素材生成"),
    "research-intel": ("研究与信息获取", "检索、调研、信息聚合、竞品分析"),
    "ops-automation": ("运维与自动化", "自托管服务、部署、CI/CD、脚本、系统维护"),
    "business-office": ("商业与办公", "办公文档、协作、流程、商务"),
    "agent-infra": ("Agent 基础设施", "MCP server、框架、CLI、运行时与插件"),
    "meta-skillcraft": ("技能工程", "写 skill 的 skill、规范、模板、元技能"),
}

# 消费方式：一个项目只取一个主模式，判定顺序 install > deploy > connect > read
MODE_LABELS: dict[str, str] = {
    "install": "装进 Agent",
    "connect": "接入 Agent",
    "deploy": "部署运行",
    "read": "阅读参考",
}

MODE_HEADINGS: dict[str, tuple[str, ...]] = {
    "install": ("## 怎么安装", "## 安装", "## 如何安装"),
    "connect": ("## 怎么接入", "## 接入", "## 如何接入"),
    "deploy": ("## 怎么部署运行", "## 怎么部署", "## 部署", "## 如何部署"),
    "read": ("## 怎么阅读", "## 阅读", "## 如何阅读"),
}

TIER_LABELS: dict[str, str] = {
    "core": "主推",
    "standard": "常规",
    "watch": "观察",
}

# 周边好物副清单（scope=ecosystem）子类分组：副清单不进主库计数与推荐器，也不展示 tier
ECOSYSTEM_GROUPS: dict[str, str] = {
    "desktop-system": "桌面与系统工具",
    "dev-tools": "通用开发与运维工具",
    "frontend-ui": "前端 UI 与动效基建",
    "general-resources": "通用资源与索引",
}

# 每个条目的入口文件：唯一一个给 Agent 读的「介绍 + 上手指令」文档
ENTRY_FILE = "ENTRY.md"


def extract_section_code(body: str, headings: tuple[str, ...]) -> str:
    """抽取指定小节里的首个代码块（条目上手指令的唯一来源）。"""
    for heading in headings:
        idx = body.find(heading)
        if idx == -1:
            continue
        seg = body[idx:]
        nxt = seg.find("\n## ", 1)
        if nxt != -1:
            seg = seg[:nxt]
        start = seg.find("```")
        if start == -1:
            return ""
        # 跳过围栏所在行的语言标记，只取代码正文
        body_start = seg.find("\n", start + 3)
        if body_start == -1:
            return ""
        end = seg.find("```", body_start)
        if end == -1:
            return ""
        return seg[body_start + 1 : end].strip()
    return ""


@dataclass
class Entry:
    """一个收录条目（由单个 ENTRY.md 描述，不包含上游源码）。"""

    path: Path
    meta: dict[str, Any]

    @property
    def id(self) -> str:
        return str(self.meta.get("id", ""))

    @property
    def dir_name(self) -> str:
        return self.path.name

    @property
    def category_dir(self) -> str:
        return self.path.parent.name

    @property
    def rel_path(self) -> str:
        return self.path.relative_to(REPO_ROOT).as_posix()

    @property
    def entry_file(self) -> Path:
        return self.path / ENTRY_FILE

    @property
    def tier(self) -> str:
        return str(self.meta.get("tier", ""))

    @property
    def scope(self) -> str:
        return str(self.meta.get("scope") or "main")

    @property
    def ecosystem_group(self) -> str:
        return str(self.meta.get("ecosystem_group") or "")

    @property
    def has_risk(self) -> bool:
        return bool(self.meta.get("risk_notes"))

    def stars(self) -> int:
        value = (self.meta.get("metrics") or {}).get("stars")
        return int(value) if isinstance(value, int) else -1


def load_tag_vocab() -> dict[str, Any]:
    """读取标签治理词表（scripts/schema/tag_vocabulary.json）。

    返回 {cap, primary(set), aliases(dict)}。文件缺失时回退到空别名、cap=8，
    保证下游归一化 / 校验逻辑仍可运行。
    """
    default: dict[str, Any] = {
        "cap": TAG_CAP,
        "primary": set(),
        "aliases": {},
    }
    if not TAG_VOCAB_PATH.exists():
        return default
    try:
        data = json.loads(TAG_VOCAB_PATH.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return default
    data["primary"] = set(data.get("primary", []))
    data.setdefault("aliases", {})
    data.setdefault("cap", TAG_CAP)
    return data


def normalize_tags(raw_tags: list[str] | None) -> tuple[list[str], dict[str, str]]:
    """规范化标签列表。

    处理：trim 空白、转小写、应用别名映射、去重（保留首次出现顺序）。
    返回 (规范后列表, {原始值: 规范值} 的别名映射，仅含发生归并的项)。
    """
    vocab = load_tag_vocab()
    aliases: dict[str, str] = vocab.get("aliases", {})
    seen: set[str] = set()
    result: list[str] = []
    merged: dict[str, str] = {}
    for tag in raw_tags or []:
        if tag is None:
            continue
        t = str(tag).strip().lower()
        if not t:
            continue
        canonical = aliases.get(t, t)
        if canonical != t:
            merged[t] = canonical
        if canonical in seen:
            continue
        seen.add(canonical)
        result.append(canonical)
    return result, merged


def load_frontmatter(path: Path) -> dict[str, Any]:
    """解析 ENTRY.md 的 YAML frontmatter（--- 包裹），失败返回空字典。"""
    if not path.exists():
        return {}
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    try:
        data = yaml.safe_load(text[3:end].strip())
    except yaml.YAMLError:
        return {}
    return data if isinstance(data, dict) else {}


def discover_entries(root: Path = REPO_ROOT) -> list[Entry]:
    """扫描 entries/ 下各一级分类目录，收集所有含 ENTRY.md 的条目。

    只扫描 entries/<分类>/<id>/ENTRY.md 这一层，不递归。
    """
    entries: list[Entry] = []
    for category in sorted(CATEGORIES):
        category_dir = root / "entries" / category
        if not category_dir.is_dir():
            continue
        for entry_dir in sorted(p for p in category_dir.iterdir() if p.is_dir()):
            entry_file = entry_dir / ENTRY_FILE
            if not entry_file.exists():
                continue
            entries.append(Entry(path=entry_dir, meta=load_frontmatter(entry_file)))
    return entries


class Reporter:
    """收集错误与告警，统一输出。"""

    def __init__(self, name: str) -> None:
        self.name = name
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, scope: str, message: str) -> None:
        self.errors.append(f"[{scope}] {message}")

    def warn(self, scope: str, message: str) -> None:
        self.warnings.append(f"[{scope}] {message}")

    def finish(self) -> int:
        """打印结果，返回进程退出码。"""
        if self.warnings:
            print(f"\n告警 {len(self.warnings)} 条：")
            for item in self.warnings:
                print(f"  ! {item}")
        if self.errors:
            print(f"\n错误 {len(self.errors)} 条：")
            for item in self.errors:
                print(f"  x {item}")
            print(f"\n{self.name} 失败。")
            return 1
        print(f"\n{self.name} 通过。")
        return 0
