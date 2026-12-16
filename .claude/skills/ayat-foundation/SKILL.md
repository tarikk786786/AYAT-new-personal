---
name: ayat-foundation
description: Use when bootstrapping, auditing upstream, resolving dependencies, or changing AYAT architecture.
---
# ayat-foundation
Read CLAUDE.md, AGENTS.md, PRD.md and docs/IMPLEMENTATION_PLAYBOOK.md. Scope: M00/M01; PRD 2–4.

Inspect git root, status, upstream commit and licenses; identify only necessary reusable primitives. Map single authority and dependency graph. Check Windows wheels and actual RAM; choose smallest compatible dependency. Add ADR, lockfile, smoke test and rollback. Never run upstream installers or add Ollama. Report provenance, measured baseline, tests and unresolved dependencies.

Before completion: verify actual commands and evidence, update relevant requirements and BUILD_STATE, document cost/license/resource change, blockers and rollback. Use normal permissions. If a required tool is absent, use approved equivalent or mark blocked. Never fabricate success or change another repo.
