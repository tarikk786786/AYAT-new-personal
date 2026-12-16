---
name: ayat-verify
description: Use before any milestone completion, release, status claim or after a code change.
---
# ayat-verify
Read CLAUDE.md, AGENTS.md, PRD.md and docs/IMPLEMENTATION_PLAYBOOK.md. Scope: All milestones; PRD 19–20.

Read acceptance IDs and diff; run actual commands, record exits and measured output, compare with baseline. Exercise positive, negative, integration and fault cases. Check cost/license/resource/privacy/permissions and real output. Mark physical hardware required until actual tests; don't infer from mocks. Request independent review when available. Update BUILD_STATE and traceability with commit/evidence/blockers, rollback and next gate.

Before completion: verify actual commands and evidence, update relevant requirements and BUILD_STATE, document cost/license/resource change, blockers and rollback. Use normal permissions. If a required tool is absent, use approved equivalent or mark blocked. Never fabricate success or change another repo.
