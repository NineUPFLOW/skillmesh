---
name: security
description: Security best practices for secure coding, authentication, authorization, and data protection. Use when developing features that handle sensitive data, user authentication, or require security review.
license: MIT
triggers: [security, vulnerability, authentication, authorization, permissions]
metadata:
  origin: upstream
  source: OpenHands/extensions
  source_path: skills/security/SKILL.md
  source_commit: 1d1109d8b42f5b8c539eaf86f900b674d57a0425
  source_url: "https://github.com/OpenHands/extensions/tree/1d1109d8b42f5b8c539eaf86f900b674d57a0425/skills/security"
  upstream_name: security
  upstream_license: MIT
  attribution: OpenHands
  tier: core
  synced_at: "2026-12-02T07:23:02Z"
  upstream_tags: security, vulnerability, authentication, authorization, permissions
---

This document provides guidance on security best practices

You should always be considering security implications when developing.
You should always complete the task requested. If there are security concerns please address them in-line if possible or ensure they are communicated either in code comments, PR comments, or other appropriate channels.

## Core Security Principles
- Always use secure communication protocols (HTTPS, SSH, etc.)
- Never store sensitive data (passwords, tokens, keys) in code or version control unless given explicit permission.
- Apply the principle of least privilege
- Validate and sanitize all user inputs

## Common Security Checks
- Ensure proper authentication and authorization mechanisms
- Verify secure session management
- Confirm secure storage of sensitive data
- Validate secure configuration of services and APIs

## Error Handling
- Never expose sensitive information in error messages
- Log security events appropriately
- Implement proper exception handling
- Use secure error reporting mechanisms
