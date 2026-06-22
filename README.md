# Notion to Obsidian Migration Skill

A reusable agent skill for high-fidelity Notion to Markdown or Obsidian migrations.

This repository is not a Notion API SDK, a one-click importer, or a tool for bypassing Notion permissions. It is a workflow skill for agents and humans who need to preserve page structure, database meaning, links, media, and final parity with the source.

## Start Here

- [Beginner Tutorial](docs/beginner-tutorial.md)
- [Migration Config Example](examples/migration-config.example.md)
- [Manual Export Walkthrough](examples/manual-export-walkthrough.md)

## Install

Copy `skills/notion-import/` into your agent skill directory.

Example:

```bash
cp -R skills/notion-import ~/.agents/skills/notion-import
```

Use the equivalent skill directory for your agent runtime.

## Core Ideas

- Local import is not completion. Completion requires local verification and cloud parity.
- Notion databases need inventory, export handling, row checks, and a local database representation.
- Media migration succeeds only when files are real, renderable binaries and page references resolve.
- Migration scaffolding should stay separate from the final usable knowledge base.

## Repository Layout

```text
skills/notion-import/         Public skill
docs/                         Human-facing tutorials
examples/                     Copyable config and workflow examples
scripts/                      Verification helpers
tests/                        Privacy scan patterns and fixtures
```

## Before Publishing a Fork

Run:

```bash
python3 scripts/privacy_scan.py .
```

The scan catches common private paths, workspace names, account identifiers, Notion IDs, and machine-specific browser profile paths.
