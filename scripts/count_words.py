"""统计各子项目的文档规模，供 README 里的数字溯源。

口径统一为「中文字符数」（正则 [\\u4e00-\\u9fff]），不含代码块与 Prompt 正文里的
英文占位符，与读者对「多少字」的直觉一致。

用法：
    python scripts/count_words.py

输出用于核对 README「项目总览」表格与 ai-industry-toolkit/README.md 的行业表。
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# 不参与统计的目录（构建产物与缓存）
SKIP_DIRS = {
    ".git",
    ".github",
    ".workbuddy",
    "docs",
    "site",
    "scripts",
    "node_modules",
    "__pycache__",
}

SUBPROJECTS = {
    "ai-industry-toolkit": "AI 行业应用百宝箱",
    "ai-career-accelerator": "AI 职业技能加速器",
    "no-code-ai-lab": "无代码 AI 实验室",
}

CJK = re.compile(r"[\u4e00-\u9fff]")
SCENARIO = re.compile(r"^#{2,4} .*场景", re.M)


def markdown_files(base: Path) -> list[Path]:
    return [
        p
        for p in sorted(base.rglob("*.md"))
        if not any(part in SKIP_DIRS for part in p.relative_to(ROOT).parts[:-1])
    ]


def count(files: list[Path]) -> tuple[int, int, int]:
    """返回（中文字符数, 非空白字符数, 场景标题数）。"""
    cn = nows = scenes = 0
    for p in files:
        text = p.read_text(encoding="utf-8", errors="ignore")
        cn += len(CJK.findall(text))
        nows += len(re.sub(r"\s", "", text))
        scenes += len(SCENARIO.findall(text))
    return cn, nows, scenes


def prompt_templates() -> int:
    """prompt-library 下可直接复制的模板条目数（三级/四级标题）。

    每个类目（writing / coding / ...）本身就是一个 README.md，所以不能按文件名
    排除，只排除顶层的导航页。
    """
    base = ROOT / "ai-industry-toolkit" / "prompt-library"
    if not base.exists():
        return 0
    total = 0
    for p in sorted(base.rglob("*.md")):
        if p.parent == base:
            continue
        total += len(re.findall(r"^#{3,4} ", p.read_text(encoding="utf-8"), re.M))
    return total


def main() -> None:
    print(
        f"{'子项目':<24}{'文件':>6}{'中文字符':>10}{'非空白':>10}{'场景':>6}{'万字':>8}"
    )
    total_cn = total_scenes = 0
    for name, title in SUBPROJECTS.items():
        cn, nows, scenes = count(markdown_files(ROOT / name))
        total_cn += cn
        total_scenes += scenes
        print(
            f"{title:<24}{len(markdown_files(ROOT / name)):>6}{cn:>10}{nows:>10}{scenes:>6}{cn / 10000:>8.1f}"
        )

    print(
        f"{'合计':<24}{'':>6}{total_cn:>10}{'':>10}{total_scenes:>6}{total_cn / 10000:>8.1f}"
    )
    print(
        f"\n可复制 Prompt 模板（prompt-library 三级/四级标题）：{prompt_templates()} 个"
    )
    print("口径：中文字符数，不含英文占位符与代码块内的说明文字。")


if __name__ == "__main__":
    main()
