---
name: ayat-security-recovery
description: Use for auth, permissions, privacy, costs, resource limits, backups, sandbox, updates or emergency stop.
---
# ayat-security-recovery
Read CLAUDE.md, AGENTS.md, PRD.md and docs/IMPLEMENTATION_PLAYBOOK.md. Scope: M01/M10/M11; PRD 15–16.

Threat-model every entry and side effect; fail closed on unknown actor, scope, pricing or sandbox. Test replay/expired approval/parameter tampering, path traversal, SSRF, injection, secret leakage and unsafe physical action. Use DPAPI/keyring, redacted logs, no credential in Git. Verify independent watchdog, bounded restart, restore drill and last-known-good rollback. Test combined failures and actual total process-tree resources.

Before completion: verify actual commands and evidence, update relevant requirements and BUILD_STATE, document cost/license/resource change, blockers and rollback. Use normal permissions. If a required tool is absent, use approved equivalent or mark blocked. Never fabricate success or change another repo.
