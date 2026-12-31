"""Generic privacy-pattern scan for public files.

Usage:
    python scripts/check_public.py <folder>
It scans text-like files (skipping .png/.otf/.woff/.git) for:
  - drive-letter absolute paths and common Unix home paths
  - email addresses and mainland mobile numbers
  - common secret prefixes (sk-, ghp_, github_pat_, AKIA, xoxb- etc.)
  - long bare hex session-like IDs (32+ hex chars)
  - optional user-specific banned words: pass --words <path-to-private-wordlist>
    (one word per line; keep that list outside the public repo!)

This script intentionally does NOT embed any real person's name, employer,
school or project words. Keep your own wordlist private.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SKIP_DIRS = {".git", "__pycache__", "node_modules", "fonts"}
SKIP_FILES = {"check_public.py", "cards_qa.json", "public_qa.json"}
SKIP_EXT = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".otf", ".ttf", ".woff", ".woff2", ".pdf", ".zip", ".pyc"}

PATTERNS = [
    ("drive-or-home-path", re.compile(r"(?<![A-Za-z])[A-Za-z]:\\|(?:/Users/|/home/)[A-Za-z0-9_.-]+")),
    ("email", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
    ("mobile-cn", re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)")),
    ("secret-prefix", re.compile(r"\b(?:(?:sk|pk|rk)-[A-Za-z0-9_-]{16,}|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{10,})")),
    ("session-hex-id", re.compile(r"\b[0-9a-f]{32,}\b")),
]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("folder", nargs="?", default=".")
    ap.add_argument("--words", default="")
    args = ap.parse_args()
    root = Path(args.folder).resolve()
    words = []
    if args.words:
        words = [w.strip() for w in Path(args.words).read_text(encoding="utf-8").splitlines() if w.strip() and not w.startswith("#")]
    hits = 0
    files_scanned = 0
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts) or path.name in SKIP_FILES or path.suffix.lower() in SKIP_EXT:
            continue
        if path.stat().st_size > 4_000_000:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        files_scanned += 1
        rel = path.relative_to(root).as_posix()
        for label, rx in PATTERNS:
            found = rx.findall(text)
            if found:
                # Never print the matched secret itself; only category, count and file.
                hits += len(found)
                print(f"HIT [{label}] {rel} x{len(found)}")
        for w in words:
            count = text.lower().count(w.lower())
            if count:
                hits += count
                print(f"HIT [wordlist] {rel} x{count}")
    print(f"Scanned {files_scanned} text files in {root.name}. Pattern hits: {hits}.")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
