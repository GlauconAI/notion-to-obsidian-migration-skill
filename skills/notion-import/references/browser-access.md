# Browser Access

Use browser access when live Notion structure or protected media must be inspected.

## Configuration

Configure:

- browser profile path
- remote debugging port when automation needs CDP
- source Notion URL
- proof that the page is loaded inside an authorized workspace session

Do not hard-code a private browser profile into the skill. Put it in `migration-config.md` or an environment variable.

## Preferred Access Path

1. Start a visible browser with the configured profile.
2. Attach browser automation to the authorized session.
3. Open the target page.
4. Confirm the page is not a login, permission, or error screen.
5. Extract structure and media from the live context.

## Protected Media

When a direct media link returns 403 or an error payload, try authorized browser-context retrieval or an approved export before declaring the item inaccessible.

