#!/usr/bin/env python3
"""Scan a public skill repo for private paths and identifiers."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


DEFAULT_PATTERNS = [
    r"/Users/(?!example\b)[A-Za-z0-9._-]+",
    r"/home/(?!example\b)[A-Za-z0-9._-]+",
    r"/Volumes/[A-Za-z0-9._ -]+",
    r"telegram:[0-9]+",
    r"browser-profiles/[A-Za-z0-9._-]+",
    r"https://www\.notion\.so/[0-9a-f]{32}",
    r"\b[0-9a-f]{8}[0-9a-f]{4}[0-9a-f]{4}[0-9a-f]{4}[0-9a-f]{12}\b",
]

SKIP_DIRS = {".git", "__pycache__", ".pytest_cache"}
SKIP_FILES = {
    Path("scripts/privacy_scan.py"),
    Path("tests/privacy-scan-patterns.txt"),
}
TEXT_SUFFIXES = {
    ".md",
    ".txt",
    ".py",
    ".sh",
    ".yml",
    ".yaml",
    ".json",
    ".toml",
    ".csv",
}


def iter_files(root: Path):
    for path in root.rglob("*"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        try:
            rel = path.relative_to(root)
        except ValueError:
            rel = path
        if rel in SKIP_FILES:
            continue
        if path.is_file() and path.suffix in TEXT_SUFFIXES:
            yield path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    patterns = [(raw, re.compile(raw)) for raw in DEFAULT_PATTERNS]
    hits = []

    for path in iter_files(root):
        text = path.read_text(encoding="utf-8", errors="ignore")
        rel = path.relative_to(root)
        for line_no, line in enumerate(text.splitlines(), 1):
            for raw, pattern in patterns:
                if pattern.search(line):
                    hits.append((str(rel), line_no, raw, line.strip()))

    if hits:
        print("Privacy scan failed:")
        for rel, line_no, raw, line in hits:
            print(f"{rel}:{line_no}: pattern={raw!r}: {line}")
        return 1

    print("Privacy scan passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
