#!/usr/bin/env python3
"""Checks the user guide's Markdown sources for problems a build does not catch.

- Every page starts with front matter that has a title and a description.
- No page uses the app's former name (RunPad, RPad, .rpad), except the generated changelog and
  the app's own "RPAD…" diagnostic label.

Usage: check_pages.py [DOCS_DIR]   (default: docs/site)
"""
import re
import sys
from pathlib import Path

FORMER_NAME = re.compile(r"run-?pad|\brpad\b|\.rpad\b", re.IGNORECASE)
ALLOWED = ("RPAD…",)
SKIP_NAME_CHECK = {"changelog.md"}


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parents[2] / "docs" / "site")
    problems = []
    pages = sorted(root.rglob("*.md"))
    for page in pages:
        name = page.relative_to(root).as_posix()
        text = page.read_text(encoding="utf-8").replace("\r\n", "\n")
        match = re.match(r"---\n(.*?)\n---\n", text, re.DOTALL)
        header = match.group(1) if match else ""
        for field in ("title", "description"):
            if not re.search(rf"^{field}:\s*\S", header, re.MULTILINE):
                problems.append(f"{name}: front matter has no {field}")
        if name in SKIP_NAME_CHECK:
            continue
        for number, line in enumerate(text.split("\n"), 1):
            for allowed in ALLOWED:
                line = line.replace(allowed, "")
            if FORMER_NAME.search(line):
                problems.append(f"{name}:{number}: former app name: {line.strip()}")
    for problem in problems:
        print(problem)
    print(f"Checked {len(pages)} pages: {len(problems)} problem(s).")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
