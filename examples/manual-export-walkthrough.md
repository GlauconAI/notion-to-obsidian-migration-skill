# Manual Export Walkthrough

Use this path for Notion databases.

## 1. Inventory the Live Database

Record:

- database title
- source URL
- row count
- row titles
- important properties
- nested databases
- media-heavy rows
- linked or duplicate database views

## 2. Export from Notion

In Notion, export the database with subpages included when available.

Keep the downloaded package intact:

```text
raw/manual-export-YYYY-MM-DD/
  database.csv
  Row One.md
  Row Two.md
  nested-database.csv
  assets/
```

## 3. Convert Rows

- Convert row Markdown files into local pages.
- Preserve source CSVs.
- Rewrite links to local pages.
- Rewrite CSV references to local database views.
- Create an Obsidian Base, Markdown index, or equivalent local representation.

## 4. Verify

- Row counts match or differences are explained.
- Nested database counts match or differences are explained.
- Row pages open.
- Local database view opens.
- Media renders or unresolved media is logged.

## 5. Run Source Parity

Reopen the live database if possible. Compare visible rows, important properties, media, and linked database positions.

If live Notion changed after export, record whether to update local output or keep the accepted snapshot.

