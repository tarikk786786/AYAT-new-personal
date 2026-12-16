---
name: ayat-brain
description: Use for intent routing, LangGraph, models, streaming, plans, task state, and fallback reasoning.
---
# ayat-brain
Read CLAUDE.md, AGENTS.md, PRD.md and docs/IMPLEMENTATION_PLAYBOOK.md. Scope: M02; PRD 4–5.

Trace each input to same graph/policy. Define typed state and bounded steps, cancellation and checkpoint. Test model free eligibility, 401/403/429/timeout, offline deterministic fallback, stale stream cancellation and exactly-once intent via idempotency/reconciliation. Use Mark-LVIII core/tasks, core/gemini and providers interfaces and compatible LangGraph/OmniRoute docs; don't duplicate router. Return actual provider and effect evidence.

Before completion: verify actual commands and evidence, update relevant requirements and BUILD_STATE, document cost/license/resource change, blockers and rollback. Use normal permissions. If a required tool is absent, use approved equivalent or mark blocked. Never fabricate success or change another repo.
