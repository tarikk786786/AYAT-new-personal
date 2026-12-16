# AYAT — instructions for Claude Code

**Current architecture:** Mark-LVIII is the sole intended application base. Read @docs/MARK_MIGRATION.md, @docs/SAME_APP_INTEGRATION.md and @docs/BRANDING.md before implementing any milestone; it overrides obsolete source layout and upstream decisions in older exported prompts. Keep one Qt main thread, one existing session loop and one policy-gated tool dispatch. Do not claim a source checkout is a working baseline.

This is the single canonical AYAT-new-personal repository. Read @AGENTS.md and the following documents before making changes:
- PRD.md (authoritative product contract; read the complete file at first onboarding)
- docs/IMPLEMENTATION_PLAYBOOK.md (milestones and required tests)
- docs/ENGINEERING_TOOLS.md (approved candidates and when to use them)
- docs/REQUIREMENTS_TRACEABILITY.md (92 legacy requirements plus extensions)
- docs/BUILD_STATE.md (resume from earliest unverified gate)
- docs/START_CLAUDE.md (entry prompt)

Use project skills under .claude/skills and scoped subagents under .claude/agents when available. These are development tools only; do not install them into AYAT runtime. Do not assume a plugin is installed or a command is supported; inspect the installed Claude Code version, its help and official documentation, and record actual tool availability. If an external skill is unavailable, follow the equivalent local project skill.

## Session protocol
1. Verify pwd, git remote, branch, status and HEAD. Read build state, PRD and relevant requirement IDs. Never change another AYAT repo, overwrite unknown dirty changes or spawn a nested upstream checkout.
2. Identify earliest unmet gate. Research first; use upstream source, official docs and local inspection. Make a small plan and note trade-offs, costs, risk, resources, licenses, exact tests and rollback.
3. Prefer the existing interface and dependency; no framework replacement without a measured defect. Add a failing regression test, reproduce the defect, then implement the smallest coherent vertical slice.
4. Run real commands, inspect outputs and investigate errors. Distinguish mock/synthetic tests from live integration and physical hardware. Never claim that generated code or a passing import proves a device/action works.
5. Use a separate reviewer for correctness/security/performance where available. Fix findings and retest. Preserve working listening, speaking, cancellation, memory and permissions.
6. Update BUILD_STATE and evidence; link commit/test output; make a recoverable checkpoint. Do not proceed beyond a mandatory failed gate unless owner explicitly accepts a blocked dependency. No uncontrolled retry or endless loop.

## Immutable constraints
One Python authority, brain, memory manager, tool registry, scheduler and native desktop. Python 3.12 initial target; no Ollama, mandatory GPU, paid runtime API, mandatory Docker/WSL/Node/Vite, separate competing agent, broad unattended permission or real-user-data fixture. Target 4GB Windows, CPU, free legitimate services, natural female Hinglish/Urdu voice, English UI. Zero additional mandatory spending; block unknown pricing. Private data, account credentials, camera, precise location, outgoing messages and physical effects require scopes and appropriate consent. No remote scripts piped to shell, no --dangerously-skip-permissions, no broad chmod/ACL, no disabled antivirus, no elevated install or destructive cleanup as a shortcut. Do not modify protected security/recovery authority autonomously.

At completion report actual changed files, tests and exit status, real hardware evidence or explicit blocker, resource/cost delta, risks, rollback, and next gate. No fake done. Do not promise error-free code.

## Companion configuration
Read @docs/PERSONA.md and @configs/ayat_persona.json. Integrate this affectionate, knowledgeable Indian feminine AYAT style into the existing authoritative prompt, voice and settings contracts. Verify actual behavior and preserve transparent AI identity, user preferences and policy gates.

## Native control center
Read @docs/CONTROL_CENTER.md and @configs/settings_catalog.json. Include all existing and specified controls in the same native settings UI, map each to actual behavior, preserve existing config authority and enforce policy. No disconnected sliders or fake statuses.
