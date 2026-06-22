# Local Cache Fallback

Local caches and API outputs are supplements, not automatic authority.

## Good For

- page trees
- database metadata
- page properties
- partial asset manifests
- diagnostics when live extraction is blocked

## Weak For

- authenticated media binaries
- signed URLs
- dynamic live rendering
- final source parity

## Rule

Use cache or API data after live access fails, when metadata is missing, or when the execution plan explicitly accepts a snapshot-only migration.

Record the fallback source and its limitations in the execution plan or parity report.

