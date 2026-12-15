"""Fail if a Quarto include points at a file that does not exist.

Quarto resolves a path starting with "/" against the project root, and any
other path against the directory of the file holding the directive. The
relative form is what used to break the book whenever a chapter moved, so it
is checked too.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PATTERN = re.compile(r"\{\{<\s*include\s+(\S+?)\s*>\}\}")


def tracked_qmd() -> list[Path]:
    listing = subprocess.run(
        ["git", "ls-files", "-z", "*.qmd"],
        cwd=ROOT,
        capture_output=True,
        check=True,
    ).stdout
    return [ROOT / name for name in listing.decode().split("\0") if name]


def resolve(source: Path, target: str) -> Path:
    if target.startswith("/"):
        return ROOT / target.lstrip("/")
    return source.parent / target


def main() -> int:
    sources = tracked_qmd()
    problems = []
    for source in sources:
        try:
            text = source.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            text = source.read_text(encoding="utf-8", errors="replace")
        for line_no, line in enumerate(text.splitlines(), 1):
            for target in PATTERN.findall(line):
                if not resolve(source, target).is_file():
                    problems.append(
                        f"{source.relative_to(ROOT)}:{line_no}: include target not found -> {target}"
                    )

    for problem in problems:
        print(problem)
    print(f"checked {len(sources)} files, {len(problems)} broken include(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
