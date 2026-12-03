"""把仓库中散落的 Markdown 同步到 docs/，供 MkDocs 构建静态站点。

本项目没有独立 docs/ 目录，文档直接按子项目分目录存放。MkDocs 要求
docs_dir 是配置文件的兄弟目录，因此构建前用本脚本把 md 收集到 docs/。

docs/ 是构建中间产物，已加入 .gitignore，不要提交。

顺带修复两类 MkDocs 处理不了的链接（只改 docs/ 副本，源文件保持 GitHub 友好）：

1. 裸 HTML 的 `<a href="x.md">` —— MkDocs 只重写 Markdown 语法的链接，
   HTML 里的 .md 路径会原样输出，站点里该路径不存在（实际产物是 x/index.html）。
2. Markdown 的目录链接 `[t](../x/)` —— MkDocs 不做目录补全，而目录页在站点里
   是 x/index.html，相对层级还差一级，生成后 404。改写为显式的 ../x/README.md。
"""

import posixpath
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

# 不参与站点构建的目录（相对仓库根）
EXCLUDE_DIRS = {".git", ".github", ".workbuddy", "docs", "site", "scripts"}

HTML_HREF_RE = re.compile(r'href="([^"]+)"')
MD_DIR_LINK_RE = re.compile(r"\]\((\.{1,2}/[^)\s]+?/)\)")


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


def site_url(rel: str) -> str:
    """Markdown 文件在站点中的目录 URL（use_directory_urls 默认开启）。

    README.md 映射为所在目录，其余文件映射为同名子目录。
    """
    directory = posixpath.dirname(rel)
    stem = posixpath.splitext(posixpath.basename(rel))[0]
    parts = [] if stem.lower() == "readme" else [stem]
    if directory:
        parts.insert(0, directory)
    return "/".join(parts)


def rewrite_links(text: str, rel: str, url_map: dict[str, str]) -> str:
    """把 MkDocs 无法处理的链接改写成它能正确解析的形式。"""
    current = site_url(rel) or "."

    def fix_md_dir(m: re.Match[str]) -> str:
        link = m.group(1)
        target = posixpath.normpath(posixpath.join(posixpath.dirname(rel), link))
        if (ROOT / target / "README.md").exists():
            return f"]({link}README.md)"
        return m.group(0)

    def fix_html_href(m: re.Match[str]) -> str:
        href = m.group(1)
        if href.startswith(("http://", "https://", "mailto:", "#", "//")):
            return m.group(0)
        path, sep, fragment = href.partition("#")
        if not path.endswith(".md"):
            return m.group(0)
        target = posixpath.normpath(posixpath.join(posixpath.dirname(rel), path))
        url = url_map.get(target)
        if url is None:
            return m.group(0)
        new = posixpath.relpath(url or ".", current)
        new = "./" if new == "." else new + "/"
        if not new.startswith("."):
            new = "./" + new
        return f'href="{new}{("#" + fragment) if sep else ""}"'

    text = MD_DIR_LINK_RE.sub(fix_md_dir, text)
    return HTML_HREF_RE.sub(fix_html_href, text)


def main() -> None:
    if DOCS.exists():
        shutil.rmtree(DOCS)
    DOCS.mkdir(parents=True)

    files = collect_files()
    url_map = {
        str(f.relative_to(ROOT)).replace("\\", "/"): site_url(
            str(f.relative_to(ROOT)).replace("\\", "/")
        )
        for f in files
        if f.suffix == ".md"
    }

    for src in files:
        rel = src.relative_to(ROOT)
        dst = DOCS / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)

    rewritten = 0
    for src in files:
        if src.suffix != ".md":
            continue
        rel = str(src.relative_to(ROOT)).replace("\\", "/")
        dst = DOCS / rel
        text = dst.read_text(encoding="utf-8")
        new = rewrite_links(text, rel, url_map)
        if new != text:
            assert len(new.splitlines()) == len(text.splitlines()), f"行数变化: {rel}"
            dst.write_text(new, encoding="utf-8")
            rewritten += 1

    md_count = sum(1 for f in files if f.suffix == ".md")
    print(
        f"synced {md_count} markdown files (+{len(files) - md_count} assets) -> {DOCS}"
        f"（{rewritten} 个文件的链接已适配站点）"
    )


if __name__ == "__main__":
    main()
