# Media Storage Policy Example

Use this policy when a Markdown workspace is synced and large media should not be stored inside it.

## Rules

- Store small images and ordinary attachments in the workspace.
- Store videos, audio, archives, and large image collections in an external media store.
- Avoid internal symlinks when sync behavior is unknown.
- Use stable file URLs or documented external paths for large media.
- Verify MIME/type and local rendering before marking done.

## Example Layout

```text
KnowledgeBase/
  projects/my-project/
    pages/
    assets/images/

ExternalMedia/
  notion/my-project/
    video/
    audio/
    files/
```

## Media Log Fields

```text
source page | source block | local/external path | MIME verified | renders locally | notes
```

