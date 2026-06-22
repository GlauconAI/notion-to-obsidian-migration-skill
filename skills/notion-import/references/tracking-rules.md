# Tracking Rules

Tracking can be a Markdown table, issue tracker, task database, or project status file. The tool is less important than the done gate.

## Suggested Statuses

- `not-started`
- `plan-ready`
- `awaiting-review`
- `approved`
- `in-progress`
- `local-imported`
- `local-verified`
- `source-parity`
- `runtime-promoted`
- `blocked`
- `done`
- `skipped`

## Local Tracking

Keep local execution status near the import workspace:

- `execution-plan.md`
- `processing-status.md`
- `database-index.md`
- `logs/cloud-parity-check.md` or `logs/source-parity-check.md`

## Done Gate

A page or database is not done until all applicable conditions are true:

1. Final destination exists.
2. Runtime destination is explicit.
3. Required raw/source artifacts are saved or intentionally skipped.
4. Final pages exist and are clean of migration-only commentary.
5. Database identifiers or source references are recorded when applicable.
6. Duplicate database mounts are recorded when applicable.
7. Local database representation exists for imported databases.
8. Embedded or linked database entry points are clickable or intentionally represented.
9. Top-level row counts are verified or explained.
10. Nested database or CSV counts are verified or explained.
11. Local Markdown links resolve or exceptions are logged.
12. Child-page references are real local links when in scope.
13. Exported CSV links are rewritten to local database or table artifacts.
14. Media files are verified by MIME/type and page-side reference.
15. External media targets resolve when used.
16. Source parity is complete.
17. Source/local differences are resolved or logged as intentional deviations.
18. Migration scaffolding is archived or separated from active runtime output.
19. Tracking points to the final local output.
20. Remaining blockers are recorded and not hidden behind `done`.

## Blocked State

Use `blocked` when login context is unavailable, required metadata is missing, manual export is required but absent, protected media cannot be retrieved through authorized paths, source parity cannot be performed, or the final destination is unresolved.

