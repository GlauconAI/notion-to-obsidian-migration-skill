#!/usr/bin/env python3
"""Check that the public skill package has required files."""

from pathlib import Path


REQUIRED = [
    "README.md",
    "LICENSE",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    ".github/workflows/verify.yml",
    "docs/beginner-tutorial.md",
    "skills/notion-import/SKILL.md",
    "skills/notion-import/references/workflow.md",
    "skills/notion-import/references/source-authority.md",
    "skills/notion-import/references/database-import.md",
    "skills/notion-import/references/media-handling.md",
    "skills/notion-import/references/directory-conventions.md",
    "skills/notion-import/references/tracking-rules.md",
    "skills/notion-import/references/browser-access.md",
    "skills/notion-import/references/local-cache-fallback.md",
    "skills/notion-import/assets/templates/migration-config-template.md",
    "skills/notion-import/assets/templates/execution-plan-template.md",
    "skills/notion-import/assets/templates/page-migration-checklist.md",
    "skills/notion-import/assets/templates/database-record-template.md",
    "skills/notion-import/assets/templates/cloud-parity-report-template.md",
    "examples/migration-config.example.md",
    "examples/media-storage-policy.example.md",
    "examples/tracking-table.example.md",
    "examples/manual-export-walkthrough.md",
    "scripts/privacy_scan.py",
]


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    missing = [path for path in REQUIRED if not (root / path).is_file()]
    if missing:
        print("Missing required files:")
        for path in missing:
            print(f"- {path}")
        return 1
    print("Structure check passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
