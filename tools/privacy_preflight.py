"""Conservative local check of this tiny public-only starter tree."""
import argparse
from pathlib import Path
import re
import sys

# Exact path allowlist; any additions require a manual publication review.
ALLOWED = frozenset({
    "README.md", "SECURITY.md", ".gitignore",
    "tools/privacy_preflight.py", "tests/test_privacy_preflight.py",
    "docs/RESEARCH_METHODS.md", "docs/REPOSITORIES.md", "docs/HISTORICAL_DATES.md",
})
ALLOWED_DIRS = frozenset({"tools", "tests", "docs"})
CACHE_DIRS = frozenset({".git", "__pycache__"})
MAX_BYTES = 256 * 1024

PATTERNS = {
    "possible email": re.compile(r"\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b"),
    "possible phone": re.compile(r"(?<![\w.])\+?\d(?:[ .()\-]*\d){8,14}(?![\w.])"),
    "private key marker": re.compile(r"-{5}BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-{5}"),
    "possible access token": re.compile(r"\b(?:gh[pousr]_|github_pat_|sk-(?:proj-)?|AKIA)[A-Za-z0-9_\-]{16,}"),
    "possible credential assignment": re.compile(
        r'''(?i)\b(?:api[_ -]?key|access[_ -]?token|secret|password)\s*[:=]\s*["']?[A-Za-z0-9_./+=\-]{12,}'''
    ),
    "possible street address": re.compile(
        r"(?i)\b\d{1,5}\s+[A-Za-z][A-Za-z .'-]{1,40}\s(?:street|avenue|road|lane|boulevard)\b"
    ),
    "private share link": re.compile(r"https?://(?:drive\.google\.com/(?:file|drive)|docs\.google\.com/|chatgpt\.com/(?:share|library))"),
}

def inspect_tree(root: Path) -> list[str]:
    problems: list[str] = []
    if root.is_symlink() or not root.is_dir():
        return ["root is not a normal directory"]
    for entry in sorted(root.rglob("*")):
        rel = entry.relative_to(root)
        name = rel.as_posix()
        # Do not open repo metadata or generated Python caches, which must
        # remain unstaged; symlinks at any inspected path still block.
        if any(part in CACHE_DIRS for part in rel.parts[:-1]):
            continue
        if entry.is_symlink():
            problems.append(f"{name}: symbolic link")
            continue
        if entry.is_dir():
            if name not in ALLOWED_DIRS and entry.name not in CACHE_DIRS:
                problems.append(f"{name}: unexpected directory")
            continue
        if name not in ALLOWED:
            problems.append(f"{name}: unreviewed filename")
            continue
        if not entry.is_file():
            problems.append(f"{name}: not a regular file")
            continue
        try:
            if entry.stat().st_size > MAX_BYTES:
                problems.append(f"{name}: unexpectedly large")
                continue
            content = entry.read_text(encoding="utf-8")
        except (UnicodeError, OSError):
            problems.append(f"{name}: not readable approved text")
            continue
        for line_no, line in enumerate(content.splitlines(), 1):
            for label, pattern in PATTERNS.items():
                if pattern.search(line):
                    # Never echo suspected secret/contact contents.
                    problems.append(f"{name}:{line_no}: {label}")
    return problems

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    problems = inspect_tree(args.root)
    if problems:
        print("BLOCKED: manual review required", file=sys.stderr)
        for issue in problems:
            print(issue, file=sys.stderr)
        return 1
    print("No matches in starter preflight. Manual content/history review is still required.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
