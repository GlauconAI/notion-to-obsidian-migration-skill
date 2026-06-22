# Directory Conventions

Separate working files from usable output.

## Import Workspace

Use an import workspace for raw files, plans, logs, temporary outputs, and conversion work.

```text
projects/notion-import/<source-or-project>/
  execution-plan.md
  processing-status.md
  raw/
  pages/
  assets/
  logs/
```

## Runtime Output

Use a clean runtime destination for the final usable knowledge base.

```text
projects/<project-name>/
  README.md
  pages/
  databases/
  assets/
```

The runtime output should not contain raw exports, failed attempts, temporary scripts, parity logs, or operator notes.

## Archive / Provenance

Keep reproducibility material in archive/provenance.

```text
archive/notion-import/<source-or-project>-YYYY-MM-DD/
  execution-plan.md
  raw/
  logs/
  scripts/
  superseded/
```

## Root Hygiene

Do not place ordinary imported notes, database rows, screenshots, export packages, media, temporary files, or project materials in workspace roots or global control directories.

If misplaced artifacts are found, move them to the correct import workspace, runtime output, or archive location and rewrite links.

