#!/usr/bin/env python3
"""Internal markdown link checker.

Validates that relative links inside the repo point to existing files.
External (http/https/mailto) and pure anchor (#...) links are skipped,
so the check works fully offline and does not depend on network reachability.

两类链接都会检查：
  1. Markdown 形式 [text](path)
  2. 裸 HTML 形式 <a href="path">（MkDocs 不重写这类链接，最容易漏）

目录链接（以 / 结尾）要求目录内有 README.md —— 否则 MkDocs 站点里没有
对应的 index.html，构建能过但页面 404。
"""
import re
import sys
from pathlib import Path

# 同时匹配 Markdown 链接与裸 HTML 的 href
LINK_RE = re.compile(r"\]\(\s*([^)\s]+)\s*\)|href=\"([^\"]+)\"")

# 构建/缓存产物目录，不需要校验（docs/ 由 scripts/sync_docs.py 生成）
SKIP_DIRS = {".git", ".workbuddy", "docs", "site", "node_modules", "__pycache__"}


def main() -> int:
    root = Path(".")
    broken = 0
    total = 0
    for f in sorted(root.rglob("*.md")):
        rel = f.relative_to(root)
        if any(part in SKIP_DIRS for part in rel.parts[:-1]):
            continue
        text = f.read_text(encoding="utf-8", errors="ignore")
        for m in LINK_RE.finditer(text):
            url = (m.group(1) or m.group(2)).strip()
            if url.startswith(("http://", "https://", "mailto:", "#", "//")):
                continue
            total += 1
            path_part = url.split("#")[0].split("?")[0]
            if not path_part:
                continue
            is_dir = path_part.endswith("/")
            target = f.parent / path_part.rstrip("/")
            if is_dir:
                if not target.is_dir():
                    broken += 1
                    print(f"  ✗ {f} -> {url}（目录不存在）")
                elif not (target / "README.md").exists():
                    broken += 1
                    print(f"  ✗ {f} -> {url}（目录内无 README.md，站点将 404）")
            elif not target.exists():
                broken += 1
                print(f"  ✗ {f} -> {url}")
    print(f"内部相对链接 {total} 个，断链 {broken} 个")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
