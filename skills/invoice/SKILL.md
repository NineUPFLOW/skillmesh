---
name: invoice
description: "A printable invoice page — sender + recipient block, line items table, tax breakdown, totals, and payment instructions. Use when the brief mentions \"invoice\", \"bill\", \"billing statement\", or \"发票\"."
license: Apache-2.0
triggers: [invoice, bill, billing statement, "发票", "账单"]
metadata:
  origin: upstream
  source: nexu-io/open-design
  source_path: design-templates/invoice/SKILL.md
  source_commit: 9b62052db1238c0566b7087552e494636193cb7a
  source_url: "https://github.com/nexu-io/open-design/tree/9b62052db1238c0566b7087552e494636193cb7a/design-templates/invoice"
  upstream_name: invoice
  upstream_license: Apache-2.0
  attribution: nexu-io
  tier: auto
  synced_at: "2026-12-24T11:05:23Z"
  upstream_tags: "invoice, bill, billing statement, 发票, 账单"
---

# Invoice Skill

Produce a single-page printable invoice.

## Workflow

1. Read DESIGN.md.
2. Layout:
   - Top band: studio brand on the left, "INVOICE" + number + date + due date on the right.
   - Two columns: From (sender) / Bill to (recipient) with addresses.
   - Project ref + payment-terms strip.
   - Line items table: description / qty / unit / amount.
   - Right-aligned totals block: subtotal, retainer, tax, total due.
   - Payment instructions (bank, wire, ACH).
   - Thank-you note + signature line.
3. Print stylesheet @media print to remove backgrounds.

## Output contract

```
<artifact identifier="invoice-name" type="text/html" title="Invoice">
<!doctype html>...</artifact>
```
