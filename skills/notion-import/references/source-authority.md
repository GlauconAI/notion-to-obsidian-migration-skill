# Source Authority

Different migration sources answer different questions.

## Authority Order

For ordinary pages:

1. Live logged-in Notion page
2. Accepted export snapshot
3. Notion API or local cache metadata

For databases:

1. Live logged-in Notion database for inventory and final parity
2. Approved manual export package for bulk row bodies, local media, CSV properties, nested CSVs, and row structure
3. API or local cache metadata as supplement

## Conflict Rule

When sources conflict, do not silently overwrite.

Decide whether:

- the export is stale
- the live cloud source changed after export
- the API/cache source is incomplete
- the local representation is an intentional Markdown or Obsidian-native difference

Record the decision in the parity report.

## Snapshot-Only Migration

Snapshot-only migrations are allowed only when the plan says live parity is unavailable or intentionally out of scope.

In that case:

- name the accepted snapshot
- record the date
- mark parity as snapshot parity, not cloud parity
- do not imply the result matches current live Notion

