"""把仓库中散落的 Markdown 同步到 docs/，供 MkDocs 构建静态站点。

本项目没有独立 docs/ 目录，文档直接按子项目分目录存放。MkDocs 要求
docs_dir 是配置文件的兄弟目录，因此构建前用本脚本把 md 收集到 docs/。

docs/ 是构建中间产物，已加入 .gitignore，不要提交。
"""

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

# 不参与站点构建的目录（相对仓库根）
EXCLUDE_DIRS = {".git", ".github", ".workbuddy", "docs", "site", "scripts"}


def collect_files() -> list[Path]:
    """收集需要进入站点的文件：Markdown + 被文档引用的 LICENSE。"""
    files = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        rel = path.relative_to(ROOT)
        if any(part in EXCLUDE_DIRS for part in rel.parts[:-1]):
            continue
        if path.suffix == ".md" or path.name == "LICENSE":
            files.append(path)
    return sorted(files)


def main() -> None:
    if DOCS.exists():
        shutil.rmtree(DOCS)
    DOCS.mkdir(parents=True)

    files = collect_files()
    for src in files:
        rel = src.relative_to(ROOT)
        dst = DOCS / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)

    md_count = sum(1 for f in files if f.suffix == ".md")
    print(f"synced {md_count} markdown files (+{len(files) - md_count} assets) -> {DOCS}")


if __name__ == "__main__":
    main()
