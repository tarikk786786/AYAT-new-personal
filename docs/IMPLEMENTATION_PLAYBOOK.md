# AYAT implementation playbook — engineering execution contract
Version 1.0 | 2026-12-16 | Read with ../PRD.md. This document is a plan, not implementation or test evidence.

## 0. Execution method
The new project is one native Windows personal assistant. Use the pinned Mark-LVIII application as the sole intended runtime base for personal noncommercial use. Read MARK_MIGRATION.md first; baseline, license and preserve actual existing features before porting. Do not use unavailable paid plugins or start competing runtimes. Prefer minimal libraries and standard Python. Target Python 3.12 x64/uv/Windows 10-11; check actual OS/build/wheels and lock compatibility before selecting. No Ollama, GPU, mandatory Docker/WSL, paid API or mandatory Node runtime. Preserve native PyQt6 QPainter shell; benchmark before adding QML or heavier effects. No browser is needed for desktop use; PWA only for optional mobile.

For EVERY work item:
1. Identify PRD and legacy IDs and current behavior; inspect actual source, Git status and baseline test results.
2. Read relevant local Claude skill; select the minimum external tools from ENGINEERING_TOOLS.md, verify licenses, costs, platform support, and provenance. Record alternatives rejected. Ask a read-only specialist for research if useful.
3. Define a concrete observable result, failure cases, resource target, permissions, contract and rollback. Add a failing test or documented reproduction. Implement a thin vertical slice, not a speculative UI or stub.
4. Run targeted unit tests, integration and applicable regression suite; use live external tools only with authorization. Check exit codes and evidence. Distinguish fixture, real integration and owner hardware tests.
5. Review correctness, security, cost, performance, accessibility and failure handling. Fix defects, rerun. If a dependency is missing, give a blocked state and safe fallback; do not mark passed.
6. Update traceability, build state, license/stack/cost records, test artifacts and ADR when decision changes. Commit reversible change, preserve known-good release. Do not push directly to main or force-push unless owner explicitly requests that specific action.

Never put private conversations, actual credentials, model weights, recording samples or identifying device information in the public repository. Store private acceptance evidence locally and use redacted summaries in Git. Avoid unrestricted hooks, automatic execution of discovered code, infinite retries and simultaneous edits to shared files. No runtime dependence on Claude, Spec Kit or other build tools.

### Planned standard engineering commands
These are target commands to implement/document during M00; do not claim they currently exist. Run with the locked Python environment from repo root:
- `uv sync --locked` after reviewed lockfile exists; `uv run python -m ayat doctor`, `uv run python -m ayat start`, `uv run python -m ayat stop`, `uv run python -m ayat status`
- `uv run ruff check .`, `uv run ruff format --check .`, selected type checker, `uv run pytest -q` (separate dev extra/group documented).
- Explicitly marked live/hardware suites only when consent, actual device and network are available. Normal CI must not send messages, call a phone, install arbitrary plugins, move windows or control appliances.
- Build a one-directory Windows executable via reviewed PyInstaller config; smoke-test the packaged artifact, not merely source.
Exact arguments and package groups must be established in M00, with commands verified on installed versions.

## M00 — Bootstrap and provenance (P0)
- First execute the source preparation and baseline steps in MARK_MIGRATION.md. The prior src/ayat scaffold is not the runtime; retire its entrypoint only after capability mapping. Preserve upstream threading and smoke tests.
Objective: a clean source tree, reproducible Windows-native core and no duplicate authority.
- Audit both pinned upstream trees, license and dependency graph; map relevant primitives (registry, inference abstraction, skills, trace, memory, voice UX) to AYAT contracts; make independent behavior requirements for Mark. Record source file/revision/license and reasons, never copy premium plugins.
- Inspect legacy 92-catalog and PRD; create requirement ledger, ADRs, dependency lock, SBOM/license matrix, cost matrix, hardware checklist. Keep historical repo read-only. Confirm new project is the actual git remote.
- Create pyproject.toml, uv.lock, src/ayat package, safe defaults, .gitignore, test folders, docs/adr, scripts, minimal CLI. Build core using stdlib plus justified dependencies; pin versions compatible with Windows. Document optional extras and offline cache; no automatic downloads.
- Doctor prints Python/OS/architecture, actual RAM/free disk/CPU, sound devices (redact names if published), available SQLite FTS5, dependency versions, eligible provider status without keys; no network unless requested. Exit codes distinguish healthy/degraded/blocked. Add health/lifecycle smoke.
- CI Windows: clean checkout, sync locked dependencies, lint/type/test; no external calls or paid resources without verified allowance. Document local fallback.
Gate: new checkout starts a minimal actual core and shuts down twice, reports honest health, passes baseline tests, no extra permanent service. Windows hardware missing -> HARDWARE_REQUIRED.

## M01 — Survival core, policy and recovery (P0)
- Implement composition root, named mutex/single-instance, authenticated local IPC, event bus and shutdown/cancel lifecycle. UI must attach, not launch competing brain. Process identity, heartbeat, bounded restart, orphan worker cleanup and crash-loop safe mode.
- SQLite WAL/FK/migrations, single writer authority, transactions, bounded queue, event cursor, backup API, restore-to-separate-path and integrity checks. Secrets via DPAPI/Credential Manager; no raw secret in config or logs. Local data under %LOCALAPPDATA%/AYAT.
- Implement Pydantic schemas (PRD §4), typed error codes, policy/cost/resource gates, exact approval nonce/expiry and parameter digest, audit, emergency stop. Protect policy and watchdog from autonomous writes.
- Restricted deterministic safe mode: timer/alarm, local memory lookup, health/doctor, safe approved app launch; no arbitrary command interpreter. ResourceGovernor observes entire process tree, low-memory priority audio and stops nonessential workers.
- Scheduler/outbox: UTC persisted due times, Asia/Kolkata display default, leases, retry/backoff, idempotency/reconciliation and catch-up policy; no duplicate scheduler or side effect on restart.
Gate: second launch attaches/refuses, kill/restart safe core, cancel task, corrupt config safe mode, backup/restore, expired approval/replay denied, paid/unknown route denied, deterministic reminder works offline. No claim of physical alert delivery until tested.

## M02 — Single brain and model gateway (P0)
- One LangGraph composition root; voice/text/scheduled/mobile input uses same session, typed context, policy and cancellation. Graph nodes: ingest -> intent -> recall -> route -> plan -> authorize -> execute -> verify -> learn/respond. Route small commands through deterministic graph paths. Save graph checkpoints and reconcile effects.
- Model facade implements health, capabilities, generate, stream, cancellation, bounded context, timeout and structured result. OmniRoute as preferred gateway if actual zero-cost settings/version and footprint pass; vetted minimal direct provider fallback uses same cost policy. Gemini Live optional native speech transport; no independent tool routing or memory. Optional quantized llama.cpp small model only after hardware/license check; no forced model download.
- Five intelligence levels: reflex, habitual verified workflow, conversational, complex Deep Agents on demand, adaptive capability acquisition. Bounded planning budget; never auto-execute proposed tool without schema/policy. Classify transient, invalid, denied, quota, resource, unknown effect.
- Integrate real model call only with owner-approved free credential; track real latency, model and status. Use synthetic provider fixture for all errors and cancellation; test free quota exhausted, DNS/timeout, provider 401/403/429/5xx, offline.
Gate: text round trip actual eligible provider where configured, deterministic fallback with internet disabled, same permissions on all ingress, streamed cancellation invalidates stale events, durable task can resume without duplicate effect.

## M03 — Voice, personality shell and Windows delivery (P0)
- Before fancy UI, make real microphone -> VAD -> STT -> brain -> TTS -> physical speaker work. Single controller owns audio; ring buffer/resampling, generation IDs, backpressure, mute, no raw recording by default.
- Benchmark one STT (Faster-Whisper INT8 or Sherpa-ONNX), one offline female TTS (licensed Piper/Sherpa voices) and real wake-word candidate. Do not install all alternatives; retain fallback metadata. Verify Hindi-English code-switching and Urdu, Roman display, no male/English-only fallback. Gemini Live only if verified free and compatible.
- Silero VAD, echo guard, push-to-talk, real wake word, physical barge-in stops output and generation; cancel queues and reject stale PCM. Handle device loss, Bluetooth, sleep/wake, noise and re-enumeration. Configurable mic/speaker, gain, speed, sensitivity, mute, push-to-talk.
- Persona identity AYAT, female Indian/Pakistani voice, natural caring Muslim-inspired respectful tone, no real-human/consciousness claims, no manipulative behavior. Build actual greeting and context test. Don't infer mood as certain.
- Existing native PyQt6 UI: original purple HUD with live waveform/particles, arc and telemetry; command input, task status, actual event stream, stop/mute and tray. Use software rendering first; accessibility, low-motion and monitor/TV fullscreen. No duplicated frontend or fabricated activity. Add low-power interface before optional animation. Use Qt tests and actual screenshots, not web-only review.
- Initial packaging: uv locked env, PyInstaller onedir, Start menu/Desktop shortcut, opt-in login startup; stop/shutdown/uninstall with data retention. No disabling OS protections.
Gate: real physical mic/speaker both languages, owner voice acceptance, real wake and interrupt, no stale playback, sleep/reconnect, packaged EXE opens without browser. Use PRD targets as hypotheses, measure P95 and false wakes; actual hardware required, not mocked.

## M04 — Memory, personal understanding and productivity (P0)
- Native SQLite memory types: personal facts/preferences, goals/projects, routines, relationships, episodic/procedural/semantic/prospective memory, corrections, privacy. Provenance, timestamps, confidence, scope, retention and consent. User fact != inference; questions/greetings not permanent facts. Sensitive info never external by default.
- FTS5 with escaping, bounded context, freshness, optional semantic index after benchmark. Recall current project/goal and relevant preferences. Handle conflict and corrections, forgetting/delete derived indexes, private mode. Export/import portable Markdown/JSON with explicit conflict handling. No competing DB services.
- Companion continuity: greeting preference, tone, quiet hours, context-aware check-ins, opt-out. Goal tracking, task/calendar views, reminders, safe schedule edits; correct timezone/restart. Learn feedback during idle.
- Adapt LangMem/Hindsight/Honcho/OpenSelf/Hermes patterns only after evaluating actual benefit. Legacy data import read-only source, dry run mapping, owner consent, backups, no secret migration, restore drill.
Gate: user adds preference, restarts, recalls and corrects it, deletes it, verify search/export no resurrected value. Test reminder and quiet hours, privacy, contradiction and persona consistency.

## M05 — Universal skills, tools and capability acquisition (P0)
- Typed registry descriptor, stable IDs, schema, permission/risk, dependencies, license/source/hash, free cost, resource estimate, test status/version/fallback. Native tools, MCP, SKILL.md, workflows and restricted WASM all enter same registry. Tool result with actual evidence.
- Start 3 real safe builtins: scoped file read, local calculation, scheduled reminder. MCP real initialize/list/call/disconnect to small trusted local fixture server, then approved live connector where available; validate schema, auth, timeouts, no tool output granting permission.
- Federated discovery: SkillNet, Vercel Skills, GitHub, official MCP registry, permitted documentation; cache metadata, FTS5, deduplicate and progressive loading. Separate discovered/unique/licensed/tested/enabled/executed counts. Do not preload millions.
- Build new skill from gap: compose known tools first; generate manifest, tests and optional code in staging. Audit source, licenses, prompts, egress, scope. Execute untrusted code only in adequate restricted WASM/isolated host; worktree/venv not isolation. Block when isolation unavailable. Compare functional success with/without skill using Skill-Up/SkillsBench principles. Promote atomically after tests and approvals, version/retire/rollback.
- Hermes-like experience extraction after verified result, SkillWeaver website behavior reference, no unlimited tool privileges. Limit graph steps/retries/resources.
Gate: user requests a novel scoped capability; real isolated test and registration, execute twice including restart, reject malicious skill and incompatible cost/license, version rollback; if sandbox unavailable explicit blocked result, not false success.

## M06 — Professional work and authorized computer use
- Windows installed app registry and UI Automation, named window control, monitor/volume, readback, scoped file operations and recycle bin. Protect AYAT process tree and unsaved work. No blanket elevated permissions.
- Browser Playwright separate approved profile; deterministic locators first, read-only HTTP fallback. Treat pages as untrusted data. Confirm submits, publishes, installs or sends. Stop on CAPTCHA/paywall/permission boundary. User-visible live logs/screenshot only with consent.
- Coding workflows: project task -> requirements -> isolated/reviewed workspace -> Git diff -> test -> artifact/preview -> explicit deploy approval if verified free. Use Claude developer tools, optional on-demand Aider/OpenHands via eligible model; no external developer agent required for basic AYAT. Preserve project boundaries.
- Docs/data: pypdf, python-docx, python-pptx, openpyxl, Polars, Pillow/FFmpeg on demand. Actual generated artifact opened/parsed and validated. Research sources/quotes/citations verified, freshness shown.
- Email/calendar and Telegram authorized connector, draft-first, recipient review, actual receipts, schedule/reconciliation. WhatsApp official verified free path or manual draft. Social content/analytics permitted accounts. Phone metadata only legitimate public business/numbering data. Security tools only authorized scoped defensive test.
Gate: build and test a small portfolio artifact, scoped browser/file task, named app readback, real approved email/notification or BLOCKED_NO_CREDENTIALS, task cancellation/restart/idempotency. Document tests for each new domain. No fake deployment.

## M07 — Awareness, personal recommendations and proactive management
- Permission-based locality saved city by default; optional paired GPS (revocable); no location history by default. Source packs for Balasore/Bhubaneswar/Odisha/India, IMD/NDMA/district notices, public news RSS, allowed social and tech releases.
- Source provenance, official priority for emergencies, publication vs event dates, geographic relevance, timestamps, TTL, cache/dedup, quota and backoff. Deterministic collectors; call model only for relevant changes/brief. Never fabricate a live event.
- Recommendations combine selected preferences, current goals, schedule, urgency/freshness/reliability; explain why, dismiss/mute, quiet hours and cooldown. River optional after feedback. Proactivity observe/suggest/prepare/approved execute. No automatic sharing or tracking third parties.
- Watch requests become persistent scoped monitoring skill; weekly discovery proposes improvements, not silent install. Show dashboard list/map if chosen, lawful tile access, real markers with sources.
Gate: actual public-source fetch + controlled event fixtures, duplicate/stale suppression, relevant alert, quiet-hours behavior, privacy revocation, offline cache and source failure.

## M08 — Smart environment and free media
- Authorized discovery/registration and DeviceDescriptor/DeviceState. Direct Python adapters first; existing Home Assistant hub optional, not a mandatory VM. mDNS/Zeroconf/manual; no broad scans or unknown device access. Device state readback and scope.
- Haier Android TV: AndroidTVRemote2 pairing and supported controls, PyChromecast media/cast, optional secure ADB only if explicitly authorized. Speaker volume via supported API/pycaw, compatible lights/plugs via TinyTuya or Kasa, MQTT/ESPHome/Matter only with existing hardware. No new hardware required; report incompatible.
- Scene engine (morning/work/cinema/sleep/away) expands to individually authorized operations, confirms outcome, safe compensation, manual override. No autonomous unlock/heater/unsafe appliance control.
- Free entertainment: official authorized broadcaster/ad-supported sources or owner media, M3U/XMLTV parse and validate authorization/region/expiry, no paid channels, DRM/geo bypass, unauthorized rebroadcast. IPTV-org discovery only. Direct TV playback if supported, mpv/VLC Windows fallback, Kodi JSON-RPC optional. Guide, favorites, language filter, radio, sleep timer and recommendations.
Gate: device mock contract tests and real owned TV/speaker/lights where present, readback and unplug/reconnect, authorized free stream or local media, no paid/unknown stream, actual cast verification or hardware blocked, resource/scene safety.

## M09 — Mobile, calling and cross-device access
- Paired Home Screen PWA with secure HTTPS/private network, short-lived challenge, token rotation/revoke, session transfer, chat, status, approved device controls. No separate brain; no direct DB access.
- WebRTC/aiortc audio with shared voice controller, optional AgentRing adapter after verifying free support. Web Push invitation fallback; phone can accept and speak, no promise of native locked-screen ringing. STUN/TURN/CGNAT constraints and network/security documented; no public anonymous server or paid service.
- Call lifecycle, user opt-in urgent calls and scheduled calls, recipient scope and AI disclosure, no recording by default, retry/reconcile and missed-call state. Email/Telegram notification fallback where authorized. PC off = no live assistant unless existing active host; no fake availability.
Gate: actual owner phone pair/revoke and accepted call or truthful supported invitation; lock-screen notification tested on real phone, disconnect/reconnect, cancel and barge-in, no duplicate sends, no cost. Cloud runner cannot certify hardware.

## M10 — Evolution, diagnosis and future-ready maintenance
- Redacted tracing, actual health checks, defect/evidence, known-good baselines. OODA Observe/Orient/Decide/Act/Verify/Reflect. Weekly source research and comparisons; no unbounded crawling or model training.
- Candidate change: reproduce failing case, identify cause, branch/worktree, scoped patch, isolated tests as needed, unit/integration/voice/security/perf regressions, license/cost review, owner approval, backup and atomic release, canary/health, rollback on failure.
- Protected watchdog, policy, credential and emergency stop changes separate owner decision; no direct autonomous main push, no active code modification. Low-risk preapproved restart/cache cleanup only.
- Versioned adapter interfaces, model/skill substitution, portable data, dependency lock/manifest. Evaluate improvement against same baseline; reject redundant dependency, higher cost or resource regression.
Gate: inject controlled runtime/provider/skill failure, reproduce and diagnose, create candidate patch, test, demonstrate approved activation and deliberately failed update rollback, resume tasks without duplicate effect.

## M11 — End-to-end release and hardware hardening (P0)
- Audit every PRD/legacy requirement against actual evidence. 92 titles are requirements not pages. Map implementation, test, evidence and blockers; no count inflation. Confirm one application and no old repo modifications.
- Actual Windows laptop: total AYAT process tree private working set/commit, CPU, disk, startup, idle/full UI/audio/worker, low RAM fallback, 8h/24h soak, P50/P95 speech/cancel and tool latency. Initial budget headless <=300 MB, GUI idle <=500 MB, cloud voice <=750 MB are unmeasured engineering targets; revise from data, report all failures. No simultaneous heavy workers under low-power.
- Hardware suite for mic/speaker/wake/barge-in, TV/owned devices, phone; separate actual integrations and unavailable ones. Security threat tests, backup restore and migration rollback, cost policy across all adapters, audit logs/privacy.
- Clean install/reinstall, signed/checksummed release where possible, correct shortcuts/start-at-login opt-in, no unsafe system changes. README, support and recovery guide, dependency/model/assets/media license and cost reports.
- Release approval: every mandatory A01–A28 passed with evidence or explicit owner-approved blocker (not verified); optional not configured clearly; no error-free promise, no false full completion.

## Acceptance fixture design
Use deterministic fixtures for failure simulation and test isolation; names and data fictitious. Unit checks for contract/permission/risk/cost/parser; integration checks for real local SQLite, IPC, local MCP server, sandbox, scheduler/recovery; end-to-end user task; hardware acceptance separate. Test no internet, exhausted free quota, revoked credentials, poisoned webpage/skill, corrupt DB, stopped process, device removal, unknown external effect, expired approval, app lock, duplicate trigger, low-memory and failed upgrade. For any external write compare target actual state and receipt, not simply HTTP 200. Avoid unbounded test retries; capture repro and defect ID. Test UI button to actual typed backend state, not only visual snapshot.

## Review gate and handoff
Before declaring a slice done, inspect diff, run relevant tests, review independent findings, verify evidence, check cost/permissions, measure impact, update state and create checkpoint. Review severity P0 loss of voice/data/security/cost/single authority -> block; P1 incorrect task/result/recovery -> fix before gate; P2 polish -> tracked. If blocked, deliver partial working slice and precise requirement, reason, evidence, workaround and next action. Continue only from earliest unverified gate. Do not promise ongoing background execution.
