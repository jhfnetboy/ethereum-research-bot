#!/usr/bin/env python3
"""把单领域站点的每日简报 JSON 发布到构建产物 dist/briefing/。

源文件：<repo>/briefing/YYYY-MM-DD.json（提交进仓库，不要放 latest.json）
输出：  <dist>/briefing/YYYY-MM-DD.json（原样字节复制）
        <dist>/briefing/latest.json（= 日期最新的一份，原样字节复制）
        <dist>/_headers 追加 /briefing/* 的 CORS 规则（Access-Control-Allow-Origin: *）

构建前先用 scripts/validate_briefing.py 校验全部源文件；任何一份不合格就抛 BriefingError，构建失败。

用法（在 build.py 末尾）：
    from emit_briefing import emit_briefing
    emit_briefing(repo_root / "briefing", out_dir, domain="agent")
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_briefing import validate_doc  # noqa: E402

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
HEADERS_BLOCK = """
# 每日简报 JSON：允许博客 / Agent24 跨域读取（Sin90 briefing 规范）
/briefing/*
  Access-Control-Allow-Origin: *
  Access-Control-Allow-Methods: GET, HEAD, OPTIONS
  Access-Control-Allow-Headers: Accept, Content-Type, If-None-Match, If-Modified-Since
  X-Content-Type-Options: nosniff
"""


class BriefingError(SystemExit):
    pass


def load_sources(src_dir: Path, domain: str) -> dict[str, bytes]:
    files: dict[str, bytes] = {}
    problems: list[str] = []
    if not src_dir.exists():
        return files
    for path in sorted(src_dir.iterdir()):
        if path.is_dir():
            problems.append(f"{path.name}/：briefing/ 下只接受 YYYY-MM-DD.json")
            continue
        if path.name == "latest.json":
            problems.append("latest.json 由构建生成，不要放进源目录 briefing/")
            continue
        if path.suffix != ".json" or not DATE_RE.match(path.stem):
            problems.append(f"{path.name}：只接受 YYYY-MM-DD.json")
            continue
        raw = path.read_bytes()
        try:
            doc = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            problems.append(f"{path.name}：JSON 解析失败：{exc}")
            continue
        errs = validate_doc(doc, domain_dir=None, file_date=path.stem)
        if isinstance(doc, dict) and doc.get("domain") != domain:
            errs.append(f"domain={doc.get('domain')!r}，本站只发布 {domain!r}")
        if errs:
            problems.extend(f"{path.name}：{e}" for e in errs)
            continue
        files[path.stem] = raw
    if problems:
        raise BriefingError("每日简报校验失败，停止构建：\n" + "\n".join("  - " + p for p in problems))
    return files


def emit_briefing(src_dir: Path, out_dir: Path, domain: str) -> int:
    files = load_sources(Path(src_dir), domain)
    if not files:
        return 0
    bdir = Path(out_dir) / "briefing"
    bdir.mkdir(parents=True, exist_ok=True)
    for d, raw in files.items():
        (bdir / f"{d}.json").write_bytes(raw)
    latest = max(files)
    (bdir / "latest.json").write_bytes(files[latest])
    headers = Path(out_dir) / "_headers"
    existing = headers.read_text(encoding="utf-8") if headers.exists() else ""
    if "/briefing/*" not in existing:
        headers.write_text(existing.rstrip("\n") + ("\n" if existing else "") + HEADERS_BLOCK.lstrip("\n"), encoding="utf-8")
    print(f"briefing: {len(files)} file(s) for domain {domain}, latest={latest} -> {bdir}")
    return len(files)
