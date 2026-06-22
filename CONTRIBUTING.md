# Contributing

Contributions should keep the skill public, portable, and privacy-safe.

## Rules

- Do not commit real Notion URLs, page IDs, database IDs, export packages, screenshots, or private media.
- Do not add machine-specific paths, user names, private vault names, or browser profile paths.
- Keep `SKILL.md` short. Put detailed guidance in `references/`.
- Add templates or examples only with placeholders.
- Run verification before opening a pull request:

```bash
python3 scripts/check_structure.py
python3 scripts/privacy_scan.py .
```

## Good Contributions

- Clearer done gates.
- Better database export handling.
- Better media verification guidance.
- Portable examples for Markdown or Obsidian workflows.
- Safer privacy scan patterns.

