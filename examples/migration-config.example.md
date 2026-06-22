# Migration Config Example

This example uses placeholders. Replace paths before running a real migration.

```yaml
notion:
  source_url: "https://www.notion.so/workspace/example-page"
  browser_profile: "$NOTION_BROWSER_PROFILE"
  remote_debugging_port: 9222
  live_parity_required: true

workspace:
  knowledge_base_root: "/path/to/KnowledgeBase"
  import_workspace: "projects/notion-import"
  runtime_projects: "projects"
  archive_root: "archive/notion-import"

tracking:
  enabled: true
  tracking_file: "tracking/notion-migration.md"
  done_status: "done"

media:
  small_assets: "assets/notion-import"
  bulky_asset_policy: "external-store"
  external_store_root: "/path/to/ExternalMedia/notion"
  allow_internal_symlinks: false
  verify_mime: true

database:
  local_representation: "obsidian-base"
  fallback_representation: "markdown-index"
  preserve_source_csv: true
```
