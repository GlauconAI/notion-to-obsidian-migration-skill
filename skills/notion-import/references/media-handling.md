# Media Handling

Media migration succeeds only when files are real, referenced, and renderable.

## Scope

This file covers images, videos, audio, files, protected media, external storage, and unresolved assets.

## Storage Policy

Choose a media policy in the execution plan:

- local workspace assets for small ordinary files
- external media store for large files
- skip or defer specific media with explicit notes

Example local layout:

```text
assets/images/
assets/video/
assets/audio/
assets/files/
```

Example external store layout:

```text
external-media/<project-or-source>/<media-type>/
```

In sync-managed vaults, avoid internal symlinks unless the user explicitly accepts the sync behavior. Prefer stable file URLs or documented external paths when large files should remain outside the vault.

## Verification Rule

A filename is not proof of success.

For each important asset, verify:

- source block or source row
- local path or external URL
- MIME/type
- truthful extension
- target exists
- Markdown reference resolves
- file renders or opens locally

If the real binary format differs from the filename extension, rename the file and update references.

## Protected Media

When direct download fails, do not stop at the first 403.

Try:

1. live logged-in browser access
2. signed or proxied source URL visible in the page
3. approved manual export media
4. API/cache metadata only as supplement

Mark an item inaccessible only after authorized source paths were tried or explicitly ruled out.

## Media Status Labels

Use:

- `downloaded`
- `copied-from-export`
- `external-store`
- `resolved-not-downloaded`
- `unresolved`
- `inaccessible`
- `intentionally-skipped`

## Media Log

Leave a durable media log in `logs/` or `assets/`.

Recommended fields:

- source page or row
- asset type
- source URL or export path
- local path or external URL
- Markdown reference
- MIME/type result
- render/reference status
- notes

