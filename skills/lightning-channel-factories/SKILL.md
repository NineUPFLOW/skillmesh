---
name: lightning-channel-factories
description: Technical reference on Lightning Network channel factories, multi-party channels, LSP architectures, and Bitcoin Layer 2 scaling without soft forks. Covers Decker-Wattenhofer, timeout trees, MuSig2 key aggregation, HTLC/PTLC forwarding, and watchtower breach detection.
license: MIT
risk: safe
date_added: 2026-03-03
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/lightning-channel-factories/SKILL.md
  source_commit: 548044633bf7c1b2b426447cb79cb27139df3cd7
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/548044633bf7c1b2b426447cb79cb27139df3cd7/skills/lightning-channel-factories"
  upstream_name: lightning-channel-factories
  upstream_license: MIT
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-06T21:18:07Z"
---

# Lightning Channel Factories

## When to Use

Compare Lightning channel-factory designs using their funding, signing, update and unilateral-exit behavior.

## Workflow

1. Identify the design revision and describe how the shared funding output, factory state and individual channels relate.
2. Draw a transaction dependency tree showing each parent, signer set, timelock and intended spender. Annotate the cooperative path and the unilateral path independently.
3. For a participant going offline or a disputed state, identify which previously signed paths remain available and what fees and chain space are required. State assumptions about confirmation and signer availability.
4. Compare designs using the same participant count, chain conditions and failure cases. Keep protocol descriptions separate from deployment and wallet operations.

## Example

Compare two designs with eight participants. Diagram each unilateral exit and record the required confirmations and maximum on-chain transactions.

## Limitations

This workflow requires evidence for the system under review. Mark observations that remain unverified.

Protocol reference: [SuperScalar source](https://github.com/8144225309/SuperScalar).
