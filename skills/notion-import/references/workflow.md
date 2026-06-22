# Workflow

## Phase 0 - Configure

- Identify the source Notion URL or accepted export snapshot.
- Identify the target Markdown workspace or Obsidian vault.
- Choose the import workspace, runtime destination, archive location, tracking file, media policy, and database representation.
- Create or fill `migration-config.md`.

## Phase 0.5 - Execution Plan

Before extraction, conversion, or media download, write `execution-plan.md`.

Record:

- source URL or export path
- entry type: page, database page, inline database, linked database, or export snapshot
- migration scope
- import workspace
- candidate runtime destination
- expected pages, assets, database views, logs, and archive outputs
- media strategy
- parity strategy
- explicit non-goals
- risks and approval needs

If the pass changes materially, update the plan before continuing.

## Phase 1 - Browser/Login Preflight

- Open the source in a logged-in browser when live source parity is required.
- Confirm the page is a real workspace page, not a login, permission, or error screen.
- Use automation only inside an authorized logged-in session.
- Use local cache or API metadata only as supplement unless the plan explicitly accepts a snapshot-only migration.

## Phase 2 - Source Inventory

Classify the source as:

- ordinary page
- database page
- inline database
- linked database
- manual export package

Record title, page ID when visible, headings, child pages, media blocks, external links, databases, row counts, row titles, nested databases, and duplicate database mounts.

For database targets, stop after inventory unless an approved manual export or accepted API/cache source already exists.

## Phase 3 - Import

For ordinary pages:

- extract or export page body
- preserve headings, list nesting, block order, links, child-page entries, and media references
- convert to clean Markdown

For database/manual-export passes:

- preserve source CSV files
- convert row Markdown into local pages
- rewrite exported Markdown links to local links
- rewrite CSV links to the chosen local database representation
- create an Obsidian Base, Markdown index, or equivalent database view

## Phase 4 - Place Artifacts

Write raw and working files under the import workspace. Promote only clean usable output into the runtime destination.

Archive raw exports, logs, scripts, parity reports, failed attempts, and superseded artifacts separately from final pages.

## Phase 5 - Local Verification

Verify:

- final pages exist
- final pages do not contain migration-only commentary
- row counts match or differences are explained
- local links resolve
- child-page and database links are clickable
- media files exist, have truthful extensions, and render
- database views exist when required
- scaffolding is not mixed into runtime output

## Phase 6 - Source Parity

Compare local output against live Notion or the accepted snapshot.

Check title, headings, block order, list nesting, toggles, callouts, quotes, dividers, checkboxes, child pages, database entry points, media, and external links.

Fix missing in-scope content or record intentional local differences.

## Phase 7 - Archive and Track

- Archive provenance.
- Update tracking records.
- Link to final local output.
- Mark done only after the done gate in `tracking-rules.md`.

