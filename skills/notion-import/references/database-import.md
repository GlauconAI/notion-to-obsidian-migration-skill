# Database Import

Do not treat Notion databases as ordinary pages.

## Inventory First

Before bulk import, record:

- database title
- source URL
- row count
- row titles
- important properties
- views that matter
- nested databases
- media-heavy rows
- inline or linked mounts
- duplicate database appearances

## Manual Export Path

When possible, ask the user to export the database from Notion.

Treat the approved export package as authoritative for:

- row Markdown bodies
- CSV properties
- local media included in the export
- nested CSVs
- row structure

Preserve original CSV files under `raw/manual-export-YYYY-MM-DD/`.

## Local Representation

Choose one local database representation in the execution plan:

- Obsidian Base
- Markdown index
- folder of row pages plus CSV
- static Markdown table
- another project-specific view

For Obsidian users, Obsidian Base is usually the best default when the data should remain queryable.

## Link Rewrites

Rewrite:

- exported `.md` links to local Markdown links
- exported `.csv` links to local database views or table artifacts
- in-scope property references to clickable local links

Do not leave database entry points as plain text placeholders when the source had actionable links.

## Verification

Before completion:

- row counts match or differences are explained
- nested database counts match or differences are explained
- local database views open
- row pages are linked from the database representation
- duplicate mounts are recorded
- parent pages do not claim done while embedded databases remain placeholders

