---
name: notion-import
description: Use when migrating Notion pages, databases, exports, or media into Markdown, Obsidian, or another local knowledge base while preserving structure, links, database semantics, and source parity.
---

# Notion Import

Use this skill for high-fidelity Notion to Markdown or Obsidian migrations.

Core rule: do not mark a migration complete until local output has been verified locally and compared against the live Notion source or an explicitly accepted export snapshot.

## Use This For

- Notion page migration
- Notion database or manual export migration
- Obsidian or Markdown conversion
- media recovery and verification
- migration tracking and done gates

## Default Flow

1. Configure the target workspace.
2. Create an execution plan.
3. Run browser/login preflight when live access is required.
4. Inventory the source page or database.
5. Import the page or approved database export.
6. Verify local links, media, and database representation.
7. Run source parity against live Notion or the accepted snapshot.
8. Archive scaffolding and update tracking.

## Required References

- Read `references/workflow.md` before starting a migration.
- Read `references/source-authority.md` before choosing browser, export, API, or cache inputs.
- Read `references/database-import.md` for databases, inline databases, linked databases, and manual exports.
- Read `references/media-handling.md` for images, files, video, audio, protected media, or external storage.
- Read `references/tracking-rules.md` before marking anything done.
- Read `references/directory-conventions.md` before writing files.

## Bundled Templates

- `assets/templates/migration-config-template.md`
- `assets/templates/execution-plan-template.md`
- `assets/templates/page-migration-checklist.md`
- `assets/templates/database-record-template.md`
- `assets/templates/cloud-parity-report-template.md`

