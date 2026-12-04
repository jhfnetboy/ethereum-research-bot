#!/usr/bin/env python3
"""校验每日简报 JSON（规范：iDoris-ai/Sin90 docs/design/briefing/grok-bot-prompts.md）。

源文件：briefing/<domain>/YYYY-MM-DD.json（单领域站点为 briefing/YYYY-MM-DD.json），内容恰为
  {"date":"YYYY-MM-DD","domain":"<domain>","items":[...]}

规则：
- 顶层只有 date / domain / items 三个键；date 与文件名一致，domain 与目录名一致。
- 每条只有 title / one_liner / detail / source_url / published_at / tags / confidence。
- title ≤20 字；one_liner ≤50 字（world ≤30 字）；detail ≤150 字。
- source_url 必须是 https；published_at 为带时区的 ISO 8601。
- tags 1 到 3 个，只能取该领域的固定词表。
- confidence ∈ verified / reported；world 必须 verified。
- 每个领域每天条数上限：ai-coding-agents 8、local-llm 8、world 10。
- 同一文件内 source_url 不重复；不允许破折号「—」。
- items 可以为 []。

用法：python3 scripts/validate_briefing.py [路径...]   不带参数时校验整个 briefing/ 目录。
退出码：0 全部通过，1 有错误。只用标准库。
"""

from __future__ import annotations

import json
import re
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
BRIEFING_DIR = ROOT / "briefing"

DOMAINS: dict[str, dict] = {
    "ai-coding-agents": {
        "label": "AI 编程 Agent",
        "max_items": 8,
        "one_liner_max": 50,
        "tags": ["claude-code", "codex", "cursor", "mcp", "agent-skills", "harness", "coding-agent"],
        "verified_only": False,
    },
    "local-llm": {
        "label": "本地大模型",
        "max_items": 8,
        "one_liner_max": 50,
        "tags": ["mlx", "apple-silicon", "gguf", "llama-cpp", "ollama", "quantization", "lm-studio"],
        "verified_only": False,
    },
    "agent": {
        "label": "Agent 开发",
        "max_items": 6,
        "one_liner_max": 50,
        "tags": ["agent-framework", "agent-memory", "multi-agent", "agent-eval", "agent-protocol"],
        "verified_only": False,
    },
    "ethereum": {
        "label": "以太坊研究",
        "max_items": 6,
        "one_liner_max": 50,
        "tags": ["eip", "client-release", "ethresear-ch", "acd", "layer2", "account-abstraction"],
        "verified_only": False,
    },
    "world": {
        "label": "世界要闻",
        "max_items": 10,
        "one_liner_max": 30,
        "tags": [
            "politics", "economy", "markets", "central-bank", "conflict",
            "disaster", "obituary", "science", "tech-industry",
        ],
        "verified_only": True,
    },
}

TOP_KEYS = {"date", "domain", "items"}
ITEM_KEYS = {"title", "one_liner", "detail", "source_url", "published_at", "tags", "confidence"}
TITLE_MAX = 20
DETAIL_MAX = 150
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ISO_TZ_RE = re.compile(
    r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(?::\d{2}(?:\.\d{1,6})?)?(?:Z|[+-]\d{2}:\d{2})$"
)


def char_len(text: str) -> int:
    """字数：去掉首尾空白后按 Unicode 字符计（一个汉字、一个字母、一个标点都算 1 字）。"""
    return len(text.strip())


def parse_published_at(value: str) -> datetime | None:
    if not isinstance(value, str) or not ISO_TZ_RE.match(value):
        return None
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    return dt if dt.tzinfo is not None else None


def validate_doc(doc, *, domain_dir: str | None = None, file_date: str | None = None) -> list[str]:
    errors: list[str] = []
    if not isinstance(doc, dict):
        return ["顶层必须是一个 JSON 对象"]
    keys = set(doc)
    if keys != TOP_KEYS:
        missing = sorted(TOP_KEYS - keys)
        extra = sorted(keys - TOP_KEYS)
        if missing:
            errors.append(f"顶层缺少字段：{', '.join(missing)}")
        if extra:
            errors.append(f"顶层多出字段：{', '.join(extra)}")
    domain = doc.get("domain")
    if domain not in DOMAINS:
        errors.append(f"domain 不在本站负责的领域内：{domain!r}（可选 {', '.join(DOMAINS)}）")
        return errors
    if domain_dir is not None and domain != domain_dir:
        errors.append(f"domain={domain!r} 与所在目录 {domain_dir!r} 不一致")
    date = doc.get("date")
    if not isinstance(date, str) or not DATE_RE.match(date):
        errors.append(f"date 必须是 YYYY-MM-DD：{date!r}")
    else:
        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            errors.append(f"date 不是有效日期：{date!r}")
        if file_date is not None and date != file_date:
            errors.append(f"date={date!r} 与文件名日期 {file_date!r} 不一致")
    spec = DOMAINS[domain]
    items = doc.get("items")
    if not isinstance(items, list):
        errors.append("items 必须是数组")
        return errors
    if len(items) > spec["max_items"]:
        errors.append(f"items 共 {len(items)} 条，超过 {domain} 上限 {spec['max_items']} 条")
    seen_urls: dict[str, int] = {}
    for i, item in enumerate(items, 1):
        where = f"第 {i} 条"
        if not isinstance(item, dict):
            errors.append(f"{where}：必须是对象")
            continue
        ikeys = set(item)
        if ikeys != ITEM_KEYS:
            missing = sorted(ITEM_KEYS - ikeys)
            extra = sorted(ikeys - ITEM_KEYS)
            if missing:
                errors.append(f"{where}：缺少字段 {', '.join(missing)}")
            if extra:
                errors.append(f"{where}：多出字段 {', '.join(extra)}")
        for field, limit in (
            ("title", TITLE_MAX),
            ("one_liner", spec["one_liner_max"]),
            ("detail", DETAIL_MAX),
        ):
            val = item.get(field)
            if not isinstance(val, str) or not val.strip():
                errors.append(f"{where}：{field} 必须是非空字符串")
                continue
            n = char_len(val)
            if n > limit:
                errors.append(f"{where}：{field} {n} 字，超过上限 {limit} 字")
            if "—" in val:
                errors.append(f"{where}：{field} 含破折号「—」，请改写")
        url = item.get("source_url")
        if not isinstance(url, str) or not url.startswith("https://") or not urlsplit(url).netloc:
            errors.append(f"{where}：source_url 必须是 https 链接：{url!r}")
        else:
            if url in seen_urls:
                errors.append(f"{where}：source_url 与第 {seen_urls[url]} 条重复")
            else:
                seen_urls[url] = i
        pub = item.get("published_at")
        if parse_published_at(pub) is None:
            errors.append(f"{where}：published_at 必须是带时区的 ISO 8601（如 2026-12-03T21:10:00+08:00）：{pub!r}")
        tags = item.get("tags")
        if not isinstance(tags, list) or not all(isinstance(t, str) for t in tags):
            errors.append(f"{where}：tags 必须是字符串数组")
        else:
            if not 1 <= len(tags) <= 3:
                errors.append(f"{where}：tags 需要 1 到 3 个，现在 {len(tags)} 个")
            if len(set(tags)) != len(tags):
                errors.append(f"{where}：tags 有重复")
            bad = [t for t in tags if t not in spec["tags"]]
            if bad:
                errors.append(f"{where}：tags 不在 {domain} 固定词表内：{', '.join(bad)}")
        conf = item.get("confidence")
        if conf not in ("verified", "reported"):
            errors.append(f"{where}：confidence 只能是 verified 或 reported：{conf!r}")
        elif spec["verified_only"] and conf != "verified":
            errors.append(f"{where}：{domain} 的 confidence 必须是 verified")
    return errors


def source_files(paths: list[str]) -> list[Path]:
    if paths:
        out: list[Path] = []
        for p in paths:
            path = Path(p)
            if path.is_dir():
                out.extend(sorted(path.rglob("*.json")))
            else:
                out.append(path)
        return out
    return sorted(BRIEFING_DIR.rglob("*.json")) if BRIEFING_DIR.exists() else []


def validate_file(path: Path) -> list[str]:
    if path.name == "latest.json":
        return []  # 构建生成，不在源目录里
    # 单领域站点把文件直接放在 briefing/YYYY-MM-DD.json，此时不按目录名核对 domain。
    domain_dir = None if path.parent.name == "briefing" else path.parent.name
    file_date = path.stem
    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"JSON 解析失败：{exc}"]
    return validate_doc(doc, domain_dir=domain_dir, file_date=file_date)


def main(argv: list[str]) -> int:
    files = source_files(argv)
    if not files:
        print("没有找到简报 JSON（briefing/<domain>/YYYY-MM-DD.json）")
        return 0
    failed = 0
    for path in files:
        errs = validate_file(path)
        rel = path.relative_to(ROOT) if path.is_absolute() and ROOT in path.parents else path
        if errs:
            failed += 1
            print(f"✗ {rel}")
            for e in errs:
                print(f"    - {e}")
        else:
            try:
                n = len(json.loads(path.read_text(encoding="utf-8")).get("items", []))
            except Exception:
                n = "?"
            print(f"✓ {rel}（{n} 条）")
    if failed:
        print(f"校验失败：{failed}/{len(files)} 个文件有错误", file=sys.stderr)
        return 1
    print(f"校验通过：{len(files)} 个文件")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
