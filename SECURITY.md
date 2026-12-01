# Security policy

## Reporting

Open a private security advisory at
<https://github.com/NineUPFLOW/skillmesh/security/advisories/new>, or open an
issue if the problem is not sensitive. Do not publish exploit details before a
fix lands.

## Scope

This repository ships **instructions**, not a service. The attack surface is:

1. **Prompt injection in synced skills.** A third-party skill can contain text
   that tries to redirect an agent. Mitigations: every skill records its
   upstream commit in `SOURCE.json`, only permissively licensed sources are
   synced, and `scripts/validate.py` rejects secrets, absolute paths and broken
   links. It cannot detect semantic prompt injection. Treat every skill as
   untrusted input and keep your system policy above it.
2. **Scripts inside skills.** Some skills bundle `scripts/`. They are never
   executed by this repository. Read them before you run them.
3. **The catalog tooling.** `scripts/*.py` uses only the Python standard
   library. It never executes content from upstream repositories.
4. **The published site.** `site/index.html` is static and loads `site/data.json`
   from the same origin. No third-party scripts, no analytics, no cookies.

## Supported versions

The catalog is continuously deployed from `main`. Fixes land on `main`.

## What we will not do

- Sync from repositories without an explicit permissive license.
- Scrape marketplaces or sites whose terms disallow crawling.
- Store credentials, tokens or personal data in this repository.
