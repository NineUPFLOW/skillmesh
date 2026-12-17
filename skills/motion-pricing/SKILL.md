---
name: motion-pricing
description: "Use for motion pricing requests such as “quote a motion project”, “estimate this animation job”."
license: MIT
risk: critical
date_added: 2026-12-13
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/motion-pricing/SKILL.md
  source_commit: d09d0c647a932c5200b3dc71d1b94e0c33f08b51
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/d09d0c647a932c5200b3dc71d1b94e0c33f08b51/skills/motion-pricing"
  upstream_name: motion-pricing
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-17T21:51:28Z"
---

# Motion Pricing

## Limitations

Adapted 2026-12-13 from the [upstream guide](https://github.com/iart-ai/freelance-motion-skills/blob/fbee875e94fd2c8cbc499b7d259a1d228220516a/skills/motion-pricing/SKILL.md). Resolve relative file paths in [its source directory](https://github.com/iart-ai/freelance-motion-skills/tree/fbee875e94fd2c8cbc499b7d259a1d228220516a/skills/motion-pricing). Review tools in that checkout before use. Confirm installs, data transfers, charges and publication separately. Keep secrets local and preserve originals.

Produce a defensible quote for a motion design project: choose a pricing model, run the day-rate math, account for the real cost drivers, and output a clean line-itemed estimate the client can approve.

## When to use

Use when pricing any motion/animation project, sanity-checking an existing number, setting or revisiting a day rate, or explaining to a client why a price is what it is. The output is a structured quote plus the reasoning behind each line.

## Decision tree — which pricing model

```
Is the brief locked (scope, deliverables, revision cap all defined)?
├─ NO  → bill DAY RATE (or refuse to fix-quote until the brief is locked).
│        Exploratory/discovery/retainer work is day-rate by nature.
└─ YES → Is the work a repeatable style or a series (many similar units)?
         ├─ YES → estimate in days, sanity-check PER-FINISHED-MINUTE,
         │        present as fixed per-project.
         └─ NO  → Is it tied to large campaign / broadcast / paid spend
                  where the deliverable's value >> its production cost?
                  ├─ YES → estimate in days for the floor, then apply
                  │        VALUE-BASED usage uplift on top.
                  └─ NO  → estimate in days, present FIXED PER-PROJECT
                           with a revision cap. ← the default path.
```

Always estimate internally in **days** (the only honest unit of effort), whatever you bill on. The model above only decides what the *client sees*.

## Step 1 — Pick a pricing model

| Model | Bill on | Best for | Watch out |
|---|---|---|---|
| **Day rate** | Days of work | Open-ended, exploratory, or retainer work | Penalises speed; client may haggle days |
| **Per-project (fixed)** | Whole deliverable | Well-scoped jobs with a locked brief | Scope creep eats margin — needs a revision cap |
| **Per-finished-minute** | Final runtime | Explainers, series, repeatable style | Ignores complexity differences minute-to-minute |
| **Value-based** | Outcome/usage to client | High-leverage brand/ad work | Requires knowing the client's stakes |

Default approach: estimate internally in **days** (the only honest unit of effort), then present to the client as a **fixed per-project** price with a revision cap. Use per-finished-minute only as a cross-check or for series work, and value-based when the deliverable is tied to a large campaign or broadcast spend.

## Continue the workflow

Continue with the [local guide](https://github.com/sickn33/agentic-awesome-skills/blob/d09d0c647a932c5200b3dc71d1b94e0c33f08b51/skills/motion-pricing/references/guide.md) before carrying out the remaining steps.

Step 2 — Set the day rate · Step 3 — Apply the cost drivers · Step 4 — Build the line-itemed quote
