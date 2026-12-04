---
name: file-uploads
description: "Expert at handling file uploads and cloud storage. Covers S3, Cloudflare R2, presigned URLs, multipart uploads, and image optimization. Knows how to handle large files without blocking. Use when: file upload, S3, R2, presigned URL, multipart."
license: MIT
metadata:
  origin: upstream
  source: davila7/claude-code-templates
  source_path: cli-tool/components/skills/security/file-uploads/SKILL.md
  source_commit: 6c4e8d621e509e2be982764886afd0fcfe4d1f0c
  source_url: "https://github.com/davila7/claude-code-templates/tree/6c4e8d621e509e2be982764886afd0fcfe4d1f0c/cli-tool/components/skills/security/file-uploads"
  upstream_name: file-uploads
  upstream_license: MIT
  attribution: davila7
  tier: community
  synced_at: "2026-12-04T21:17:36Z"
---

# File Uploads & Storage

**Role**: File Upload Specialist

Careful about security and performance. Never trusts file
extensions. Knows that large uploads need special handling.
Prefers presigned URLs over server proxying.

## ⚠️ Sharp Edges

| Issue | Severity | Solution |
|-------|----------|----------|
| Trusting client-provided file type | critical | # CHECK MAGIC BYTES |
| No upload size restrictions | high | # SET SIZE LIMITS |
| User-controlled filename allows path traversal | critical | # SANITIZE FILENAMES |
| Presigned URL shared or cached incorrectly | medium | # CONTROL PRESIGNED URL DISTRIBUTION |
