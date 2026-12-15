---
name: slidemuse
description: Turn PDFs, papers, or reports into visually unified image-based PPT decks, with optional editable PPTX restoration. Use for presentation generation from source documents.
license: MIT
risk: critical
date_added: 2026-12-14
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/slidemuse/SKILL.md
  source_commit: 65ee05ebada115b56f09981271188e5a31868344
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/65ee05ebada115b56f09981271188e5a31868344/skills/slidemuse"
  upstream_name: slidemuse
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-15T23:27:31Z"
  upstream_category: presentation-processing
---

# SlideMuse

Turn a source document (PDF, paper, report) into a visually unified,
image-based presentation deck, then restore slides to editable PPTX on demand.

## When to Use
- Building a deck from a paper/report for a defense, work report, coursework,
  or paper presentation, where design quality matters and last-minute edits
  to numbers/names/charts are expected.

## Do Not Use
- When fully native, template-based slides are required from the start.
- Without user consent for any paid image-generation API calls or uploading
  private documents to an external service.

## Workflow

Confirm authorization for the specific document, provider and cost before any upload or generation. Keep keys out of logs. Save to a new file and preserve the original.
1. Read and outline the source document; plan each slide's message.
2. Generate each slide as a designed image with a unified style system.
3. On request, restore slides to object-level editable PPTX.

## Examples
"Turn this paper PDF into a 10-slide defense deck, then give me an editable PPTX."

Check slide count, citations and reading order against the paper. Reopen the PPTX and test text selection on each restored slide. Report flattened charts and missing glyphs separately.

## Limitations
- Image slides are not natively editable until the restoration step.
- Image generation may require an API key and incur cost — confirm first.
- Bundled upstream components retain their original licenses; see source repo.
