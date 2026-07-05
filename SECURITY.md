# Security Policy

## Supported release line

- `0.1.x`

## Reporting a vulnerability

Please do not open a public issue for security-sensitive findings. Share a private report with:

- affected project and version
- reproduction steps
- expected impact
- whether the issue could modify images, bypass read-only safeguards, or write outside `exports/` or `workspace/`

## Project-specific safety expectations

- Original images must remain read-only.
- Extraction must only write to controlled output directories.
- Any future write capability to disk images requires a separate design and review process.

## Response goals

- acknowledge receipt within 5 business days
- validate severity and scope
- coordinate a fix and documentation update before public disclosure
