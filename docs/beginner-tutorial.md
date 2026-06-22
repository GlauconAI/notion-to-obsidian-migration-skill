# Beginner Tutorial: Migrate Your First Notion Page or Database

This tutorial teaches the public `notion-import` skill workflow without assuming a private agent setup, a specific vault path, or a custom external storage service.

The goal is not to copy Notion's interface pixel by pixel. The goal is to produce a clean local Markdown or Obsidian version that preserves meaning: headings, lists, child pages, database entries, links, media, and enough provenance to know what happened.

## What You Need

Before starting, prepare:

- Access to the source Notion page or database in a logged-in browser.
- A local Markdown workspace or Obsidian vault.
- A temporary migration folder.
- A place for large media if your page contains videos, large images, audio, archives, or other bulky files.

Example local layout:

```text
my-knowledge-base/
  projects/
    notion-import/
      my-first-import/
        execution-plan.md
        raw/
        pages/
        assets/
        logs/
  projects/
    my-clean-project/
```

Use paths that fit your system. The skill does not require this exact layout.

## The Four Surfaces

Keep these surfaces separate:

| Surface | Purpose |
| --- | --- |
| Source | The live Notion page or database. |
| Import workspace | Temporary working area for plans, exports, raw files, logs, and conversion output. |
| Runtime output | The clean Markdown or Obsidian pages you actually want to use. |
| Archive/provenance | Evidence, logs, old exports, parity reports, and superseded artifacts. |

The most common beginner mistake is mixing all four surfaces together.

## Step 1: Choose the Right Path

Use the page path when the target is a normal Notion page.

Use the database path when the target is:

- a full Notion database
- a database page
- an inline database
- a linked database view
- a page whose main content is a database

Do not treat databases like ordinary pages. Databases need row inventory and, usually, a manual export.

## Step 2: Write a Small Execution Plan

Create `execution-plan.md` before extracting or moving content.

Use this minimal template:

```markdown
# Execution Plan

- Source Notion URL:
- Source type: page / database / inline database / linked database
- Migration scope: current page only / selected branch / full database
- Local import workspace:
- Final runtime destination:
- Media policy: local assets / external media store / skip large files
- Database representation: Obsidian Base / Markdown index / CSV plus pages / other
- Cloud parity method:
- Out of scope:
- Known risks:
```

Stop and check that the plan is realistic. Most failed migrations start by importing too much.

## Step 3A: Migrate a Normal Page

For a normal page:

1. Open the source page in a logged-in browser.
2. Record the title, major headings, child-page links, media blocks, and external links.
3. Export or extract the page content into the import workspace.
4. Convert the page to Markdown.
5. Preserve list nesting and block order.
6. Turn in-scope child-page references into clickable local links.
7. Save media into `assets/` or an external media store.
8. Verify every local link and media reference.
9. Reopen the live Notion page and compare the local result against it.

The local page can be Obsidian-native. It does not need to imitate Notion UI exactly.

## Step 3B: Migrate a Database

For a database, do not begin with a blind export.

First inventory the live database:

```markdown
# Database Inventory

- Database title:
- Source URL:
- Visible row count:
- Row titles:
- Important properties:
- Views that matter:
- Nested databases:
- Media-heavy rows:
- Duplicate or linked database mounts:
```

Then export the database manually from Notion when possible. The export package becomes the authoritative bulk source for:

- row bodies
- local media included in the export
- CSV properties
- nested CSVs
- row structure

After export:

1. Preserve the original CSV files under `raw/manual-export-YYYY-MM-DD/`.
2. Convert row Markdown files into local pages.
3. Rewrite exported `.md` links to local Markdown links.
4. Rewrite exported `.csv` links to your chosen local database representation.
5. Create an Obsidian Base, Markdown index, or equivalent local database view.
6. Verify row counts and nested database counts.
7. Reopen the live database and compare against local output.

If the export and live cloud database differ, decide whether:

- the export is stale
- the cloud changed after export
- the local version intentionally represents the content differently

Record that decision in a parity report.

## Step 4: Verify Media

A downloaded filename is not proof that media migrated correctly.

For each important asset, check:

- The file exists.
- The file type is real, not an HTML error page or JSON error payload.
- The extension matches the real content type.
- The Markdown reference resolves.
- The media renders in your local reader or Obsidian.
- Large files use your chosen external media policy.

Media log example:

```markdown
# Media Log

| Source block | Local path or URL | Type verified | Renders locally | Notes |
| --- | --- | --- | --- | --- |
| hero image | assets/hero.webp | yes | yes | renamed from .png after MIME check |
| demo video | external-media/demo.mp4 | yes | yes | stored outside vault |
```

## Step 5: Run Local Verification

Before comparing with Notion, verify the local workspace.

Checklist:

- Final pages exist.
- Migration-only notes are not in final pages.
- Headings and list nesting are preserved.
- Local Markdown links resolve.
- Child-page links are clickable.
- Database row counts match or differences are explained.
- Local database representation exists when needed.
- Media files are real and renderable.
- Large media policy was followed.
- Raw exports and logs are preserved outside the clean runtime output.

## Step 6: Run Cloud Parity

Cloud parity means reopening the live Notion page or database and comparing it with the local output.

Compare:

- title
- heading hierarchy
- block order
- list nesting
- toggles, callouts, quotes, dividers, and checkboxes
- child pages
- database rows and important properties
- inline or linked database positions
- external links
- media presence
- late edits made in Notion after export

Create `logs/cloud-parity-check.md`:

```markdown
# Cloud Parity Check

- Source URL:
- Local output:
- Checked on:

## Matched

- 

## Fixed During Parity

- 

## Intentional Differences

- 

## Remaining Blockers

- 
```

Do not mark the migration done while unresolved differences are hidden.

## Step 7: Promote the Clean Output

After verification, move only the usable result into the runtime destination.

Good runtime output:

```text
projects/my-clean-project/
  README.md
  pages/
  databases/
  assets/
```

Keep these out of the clean runtime output:

- raw exports
- browser dumps
- temporary scripts
- failed conversion attempts
- parity logs
- operator notes
- old duplicate pages

Move those to archive/provenance:

```text
archive/notion-import/my-first-import-2026-06-19/
  execution-plan.md
  raw/
  logs/
  scripts/
  superseded/
```

## Step 8: Mark Done Only After the Done Gate

A migration is done only when:

- The final local destination exists.
- Pages are clean and readable.
- Links are clickable.
- Database rows are accounted for.
- Media renders or skipped media is documented.
- Cloud parity is complete.
- Intentional differences are recorded.
- Raw/provenance files are archived.
- A tracking record points to the final local output.

## A Tiny First Practice Run

Use this practice target before trying an important workspace:

1. Create a Notion page with:
   - one H1-style title
   - two headings
   - a nested bullet list
   - one checkbox
   - one external link
   - one image
   - one child page
2. Migrate only that page and child page.
3. Verify the image by file type.
4. Compare local output with the live page.
5. Archive the migration workspace.

If this feels too heavy for a tiny page, that is expected. The workflow is designed to prevent silent loss during real migrations.

## Beginner Failure Modes

| Failure | What to do instead |
| --- | --- |
| Importing a database like a normal page | Inventory rows first, then use manual export for bulk content. |
| Treating exported files as final truth | Use live cloud Notion for final parity. |
| Leaving raw logs inside final pages | Keep migration scaffolding in archive/provenance. |
| Trusting media filenames | Verify MIME/type and local rendering. |
| Flattening nested lists during cleanup | Preserve source hierarchy during formatting. |
| Marking done after local conversion | Mark done only after local verification and cloud parity. |

## When to Stop and Replan

Stop when:

- The source is larger than expected.
- A page contains a database you did not plan for.
- Media requires authentication and cannot be downloaded normally.
- Row counts do not match.
- The live Notion page changed after export.
- You cannot decide where the clean runtime output should live.

Update the execution plan before continuing.
