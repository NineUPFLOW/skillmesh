---
name: after-hours-editorial-template
description: Luxury dark-editorial HyperFrames template for three-page cinematic storyboards, inspired by haute couture title cards and magazine chapter spreads. Use when the user asks for premium fashion-style motion pages, moody serif-led storytelling, or a high-end dark presentation aesthetic with rich transitions.
license: Apache-2.0
triggers:
  - after hours editorial template
  - dark fashion hyperframes template
  - haute couture motion pages
  - magazine style cinematic slides
  - "高级暗黑时尚风模板"
  - "高定杂志风动效"
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: skills/after-hours-editorial-template/SKILL.md
  source_commit: 7f5c0c0d96313388847a0a3aa66a87b7fb6b020d
  source_url: "https://github.com/nexu-io/open-design/tree/7f5c0c0d96313388847a0a3aa66a87b7fb6b020d/skills/after-hours-editorial-template"
  upstream_name: after-hours-editorial-template
  upstream_license: Apache-2.0
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-19T10:02:02Z"
  upstream_tags: "after hours editorial template, dark fashion hyperframes template, haute couture motion pages, magazine style cinematic slides, 高级暗黑时尚风模板, 高定杂志风动效"
---

# After Hours Editorial Template

Produce a self-contained HTML editorial motion artifact in a dark luxury style,
with three short pages, cinematic typography, and premium transition language.

## Resource map

```text
after-hours-editorial-template/
├── SKILL.md
├── assets/
│   └── template.html
├── references/
│   └── checklist.md
└── example.html
```

## Workflow

1. Read active `DESIGN.md` and map colors, typography tone, and layout rhythm
   into CSS variables while preserving a dark editorial baseline.
2. Copy `assets/template.html` to `index.html`.
3. Keep three narrative pages in sequence; do not increase default page dwell
   above 3 seconds.
4. Preserve premium motion behavior:
   - staged text reveal hierarchy
   - chapter wipe transitions
   - ambient grain/vignette depth
   - restrained cursor-light interaction for local preview
5. Keep output single-file HTML with inline CSS and JS.
6. Avoid sandbox-hostile browser APIs (e.g. localStorage and confirm).
7. Validate with `references/checklist.md` before emitting.

## Output contract

One short orientation sentence, then:

```xml
<artifact identifier="after-hours-editorial" type="text/html" title="After Hours Editorial Template">
<!doctype html>
<html>...</html>
</artifact>
```
