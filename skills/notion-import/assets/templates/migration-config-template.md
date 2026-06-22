# Migration Config

Use this as a local project file. Do not commit private values to a public repository.

```yaml
notion:
  source_url: ""
  browser_profile: "$NOTION_BROWSER_PROFILE"
  remote_debugging_port: 9222
  live_parity_required: true

workspace:
  knowledge_base_root: "/path/to/markdown-workspace"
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
  external_store_root: "/path/to/external-media"
  allow_internal_symlinks: false
  verify_mime: true

database:
  local_representation: "obsidian-base"
  fallback_representation: "markdown-index"
  preserve_source_csv: true

archive:
  keep_raw_exports: true
  keep_logs: true
  keep_scripts: true
```

