# AYAT — Personal Intelligence: Master Product Requirements & Engineering Specification
**Version:** 1.0 proposed build baseline | **Date:** 2026-12-16 | **Owner:** Tarik Islam  
**Canonical repository:** https://github.com/tarikk786786/AYAT-new-personal  
**Status:** Requirements only. No feature is implemented or verified by this document.  
**Product:** One personal AI companion and assistant, not an operating system.

## 1. Product charter

AYAT is a lifelong personal assistant: listens, speaks, understands context, remembers with consent, plans, executes actual authorized work, manages commitments, proactively recommends relevant information, calls the owner through supported free internet channels, controls compatible physical devices, manages lawful entertainment, and acquires or creates new skills. It learns from verified outcomes, adapts to failures, preserves the owner's control, and survives replacement of any external model, service, framework or UI.

Non-negotiable: one canonical source repository; one authoritative Python runtime, orchestration and permission authority; one logical personal memory manager; one unified capability registry; one production desktop app. Isolated, short-lived workers and a minimal independent watchdog are permitted, not additional assistants. No mandatory paid service, payment card, Ollama, GPU, WSL, Docker, browser-based desktop or cloud server. Target existing Windows 10/11 x64 hardware with 4 GB RAM; verify the actual hardware, OS, available storage and dependencies before accepting. The phone, TV and optional remote worker are clients or scoped executors, not separate brains. DAZY remains separate. No fake progress, fake integrations, fabricated events, fake hardware tests, or unlicensed assets.

Owner experience: AYAT uses a feminine Indian/Pakistani voice, natural Hinglish code-switching and Urdu only for spoken conversation; English UI, Latin-script/Roman Urdu conversation display by default; names and technical words naturally pronounced. Warm, caring, affectionate, playful, respectful Muslim-inspired persona, with configurable expression, quiet hours, transparent AI identity and respect for human relationships, privacy and independence. No claim of real consciousness, human feelings, religious authority or ability to diagnose mood accurately. Never use guilt, jealousy, dependency or coercion. Respect stop/mute immediately. Brand only AYAT / Made by Tarik.

**Success:** The owner can install one native Windows application, converse and interrupt speech, resume durable tasks, see truthful results, use personal knowledge, get relevant proactive alerts, connect and control authorized devices, receive internet-call invitations on a paired phone, and see AYAT create a new tested capability. If the network or model fails, essential deterministic functions continue. No universal success guarantee or 125-million-task completion claim; 125 million was a theoretical combination count, not a tested catalog.

## 2. Upstream selection and clean-room strategy (ADR-001)

Inspected on 2026-12-16:
- OpenJarvis: https://github.com/open-jarvis/OpenJarvis/tree/69f66a83fa9dd2b2bc5f6f417fe0ed50fa9a82c0 — Apache-2.0. Research-oriented, Alpha classifier, Python >=3.11,<3.14; typed registries, inference abstraction, SQLite FTS5, skill manifests/executor, scheduled work, traces and learning. Reuse selected compatible code only, preserving copyright notices, Apache license, modifications and NOTICE obligations. Its default README installer installs Ollama and starter weights; its core includes datasets/PyArrow and other extras that AYAT does not require. DO NOT run its installer or install the full project as a dependency. Its security scanning is opt-in and streaming-output scanning is post-hoc; AYAT must independently enforce permissions before side effects and prevent secret disclosure before outbound data.
- Mark-LVIII: https://github.com/FatihMakes/Mark-LVIII/tree/87ae1c6c50acbbee19020fe646b0f04512a70635 — CC BY-NC 4.0. Real-time Gemini Live-oriented voice, software-rendered Qt HUD, window-by-name control with readback, task checkpoints, research and routines. Many Academy plugins are explicitly absent from the public repository. Use documented behavior and design ideas as requirements only; independently implement equivalent functionality from compatible free libraries. Do not copy restricted code, branding, artwork, plugins or historical credentials. Do not assume commercial rights or plugin access. Do not install upstream wholesale.
- Legacy AYAT: https://github.com/tarikk786786/AYAT-by-google/tree/e4e082f85dd7542c65520a46a1e42708cb03150e — historical requirements and potential owner-authored reusable code. Import only reviewed, license-cleared components and tests, never entire runtime or secret/history/model-weight folders. Old database migration is opt-in, dry-run, read-only input, backed up and validated. New repo is the canonical build; legacy remains unchanged until explicit cutover.
- Selective reference patterns: Hermes Agent (procedural learning), nanobot (low-resource), AIRi (expressive companion), Sentient (event-triggered proactivity), Moltis/IronClaw (reliability and scoped execution), Hindsight/Honcho/OpenSelf (personal context), World Monitor/Crucix/TrendRadar (awareness). No complete reference application runs alongside AYAT. Each import must pass license, supply-chain, platform, cost, resource and regression review.
- Keep THIRD_PARTY_NOTICES and docs/UPSTREAM_MATRIX.md with URL, commit, file, origin, SPDX, license/notice, modifications, reason and tests. Do not label unreviewed assets open-source. Owner decides release license after provenance review; Apache-2.0 recommended for new compatible code.

## 3. Architecture decisions and dependency policy

**ADR-002:** AYAT owns the composition root. Python 3.12 x64 initially, uv and locked environment, typed Pydantic models, asyncio, sqlite3 WAL/FTS5, HTTPX, psutil, structured redacted logging. Pin exact tested releases in uv.lock and hash external assets. Do not use an ambient Python 3.14 or global pip. Core install without optional heavyweight packages. Native Windows first; Linux/macOS adapter interfaces only, not initial acceptance requirement.
**ADR-003:** One LangGraph execution graph and one TaskAuthority. Use OpenJarvis patterns/components behind internal interfaces, never its second orchestration/agent/scheduler stack. Deep Agents as optional bounded specialist only if compatibility tests prove value. Graph supports checkpoints, interruption, cancellation, bounded replanning. For routine commands use deterministic graph nodes; restricted safe-mode dispatcher uses same policy and data authority when graph unavailable.
**ADR-004:** Single model facade. OmniRoute is preferred online routing service only after verifying strict zero-cost settings, availability and footprint; local minimal direct adapter is fallback, not a competing policy. A Gemini Live adapter may be required for native audio; it is a transport/inference adapter, not an independent agent. All proposed tools pass AYAT permission and cost gates. No default billed endpoint or automatically funded account. No Ollama anywhere.
**ADR-005:** One native desktop shell. Prefer PySide6 + QPainter/QML only as needed, original purple vector HUD and tray, no mandatory Node/React/Vite/Express/WebView or hardware-accelerated 3D. Follow LGPL requirements and audit redistribution. Compare with Tauri only if native Qt misses performance or functional gates; select one production shell, not both. Use 2D/2.5D perspective effects, real audio waveform and optional single 3D renderer. Native UI talks to AYAT service via authenticated local IPC; a thin FastAPI interface supports authorized remote clients, not another brain.
**ADR-006:** Local-first memory; SQLite authoritative. Markdown export/import with explicit conflict resolution; optional Logseq/Obsidian-compatible vault, no proprietary required dependency. Search derived indexes rebuildable.
**ADR-007:** Dependency tiers. Resident core = Python, Pydantic, LangGraph, SQLite, HTTPX, psutil, audio capture/wake, scheduler, policy and UI when open. On demand = STT/TTS models, browser, code agents, embeddings, vision, calls, devices, media. Dev-only = testing, linting, packaging, research datasets and benchmarks. Remote optional = free existing owner-controlled hardware, authenticated scoped worker. Reference-only = entire upstream agent projects.
**ADR-008:** No paid services, subscriptions, paid fallbacks, mandatory trial, purchase, cloud credits, Academy plugins, or license bypass. Local computation still uses existing electricity/internet/device. Free tiers are conditional and can stop. CostPolicy denies unknown/paid targets and detects quota exhaustion; no account rotation to evade limits. User can disable all network features. Do not promise free conventional PSTN calls or paid content.
**ADR-009:** No uncontrolled self-editing. Generated instructions/data untrusted; generated code runs in capability-scoped WASM or real isolated sandbox. Git worktrees/venvs are staging, not security isolation. If no adequate sandbox on target machine, block execution of untrusted general code; permit static review or supported restricted WASM only.
**ADR-010:** Data paths under %LOCALAPPDATA%/AYAT, credentials via Windows Credential Manager/DPAPI (keyring), no secret in Git, URL, UI telemetry, logs or model prompts. Private/public source distinction, export/deletion and migration. No persistent raw mic/camera capture by default.

### 3.1 Logical composition

Input (desktop/mic/paired phone/event/schedule) -> Auth/Session -> Intent & Context -> Recall -> Brain graph -> Route model/skill -> Plan -> Policy & Resource & Cost gate -> Capability executor -> Verify real result -> Commit state/evidence -> Learn -> Respond/voice/event stream.

Independent watchdog starts/stops the runtime, monitors process identity/heartbeat and recovery state, restarts with bounded backoff, restores last-known-good release when approved. It has no LLM, arbitrary tool execution or access to private conversation content. UI disconnect never starts a second runtime. One single-instance lock/named mutex, bounded subprocesses (Windows Job Objects where appropriate), stop cancels workers and closes devices.

### 3.2 Repository layout
    AYAT-new-personal/
      PRD.md
      README.md
      AGENTS.md
      CLAUDE.md
      pyproject.toml
      uv.lock
      .gitignore
      configs/default.toml
      src/ayat/
        bootstrap/       # composition root, single instance, lifecycle
        contracts/       # Pydantic contracts and protocol versions
        brain/           # graph, intent, planning, task authority
        models/          # one model facade, provider and local adapters
        memory/          # canonical data, migrations, search, reflection
        companion/       # identity, tone, behavior, user context
        voice/           # audio controller, STT, TTS, wake and interruption
        capabilities/    # registry, executor, discovery, skill lifecycle
        tools/           # native tools, MCP client and adapters
        automation/      # scheduler and leased tasks
        awareness/       # event sources, ranking, proactivity
        communication/   # pairing, notifications, internet calls, messages
        environment/     # device discovery/control/scenes
        entertainment/   # lawful catalog, EPG, player/cast adapters
        evolution/       # diagnostics, isolated builds, evaluations
        policy/          # permissions, cost, privacy, egress, resource
        recovery/        # backup, restore, release supervisor
        api/             # local IPC/API and event stream
        desktop/         # single native Qt app and tray
      mobile/            # optional paired PWA, no brain
      skills/builtin/    # versioned reviewed skills only
      scripts/           # install/build/doctor/migrate/recover
      tests/{unit,integration,e2e,hardware,security,performance}/
      docs/{adr,acceptance,licenses,runbooks}/
      packaging/
      .github/workflows/
Never commit real data, tokens, audio/video recordings, device IDs, personal profile, huge models, build output, or generated skill cache. Model files use opt-in verified downloads with model-card license, SHA-256 and size; support resume, check free disk, offline cache, uninstall.

## 4. Typed contracts, durable data and APIs

Each request has schema_version, request_id, correlation_id, authenticated actor/device, session_id, timestamp UTC, locale, permissions scope and cancellation token. Store timestamps UTC and display in owner's configured timezone (Asia/Kolkata initial default). Never rely on natural-language strings to authorize actions. Schemas:
- UserContext: fact_id, value, category, source, observed_at, valid_from/until, confidence, sensitivity, consent, revision, supersedes; verified vs inferred.
- ConversationTurn: turn_id, transcript, language, input_channel, context refs, streaming status, cancel status, model, usage, provenance.
- TaskEnvelope: task_id, objective, plan_version, scope, dependencies, priority, lease_owner/expiry, deadline, idempotency_key, max steps, budget, expected result schema.
- CapabilityDescriptor: stable ID, semver, input/output JSON Schema, dependencies, risk, effect class, permission scopes, cost class, resources, source/license, artifact hash, test status, platform, enabled status, fallback IDs.
- Invocation/Result: IDs, validated args, policy decision, attempt, deadline, output/artifact refs, verified effect, error code, retryability, redacted audit reference.
- Approval: exact action, recipient/target, parameters hash, risk, actor, expiry, nonce, scope, signed decision; edits invalidate approval; one-time consumption where needed.
- Event: version, event_id, seq, source, type, severity, timestamp, correlation_id, redacted payload; reconnect resumes by cursor; UI never fabricates operational state.
- VoiceEvent: device, sample format, turn, state, amplitude, transcript partial/final, interruption generation ID.
- ProviderResult: actual model/provider, latency, quota, pricing evidence, status, cancellation.
- DeviceState: identity, capabilities, permissions, last observed, freshness, confidence, adapter, reported vs requested state.
- Alert: source links, event/publication time, region, confidence, expiry, relevance, urgency, delivery policy.
SQLite tables (migrations, indexes, FK, explicit transactions): schema_migrations, settings, sessions, messages, personal_facts, memory_events, knowledge_docs, memory_fts, capabilities, skill_versions, skill_evaluations, provider_health, tasks, task_steps, schedules, outbox, approvals, audit_events, event_cursor, devices, device_state, paired_clients, awareness_sources, alerts, preferences, update_candidates, releases, backups, trace_spans. Checkpoint storage may be separate internal SQLite file; not separate personal authority. One writer service, busy timeout, backups via SQLite online backup API; test WAL, concurrent reads, crash recovery, integrity_check and migration rollback.

Local interfaces: /v1/health, /ready, /doctor, /capabilities, /chat/stream, /turns/{id}/cancel, /voice/status, /voice/control, /memory, /tasks, /schedules, /approvals, /events, /providers, /skills, /awareness, /devices, /media, /calls, /pairing, /recovery. Define actual OpenAPI contracts, auth scopes and version compatibility before implementing routes. Bind loopback by default; use local authenticated named pipe or protected loopback token; no unauthenticated LAN. Remote TLS through permitted private network, time-limited pairing code, device revocation, rate limits, CSRF/origin protections, no arbitrary command endpoint. Stream deltas and snapshots, backpressure and bounded logs. API docs, contract tests and typed client generated from authoritative schemas.

## 5. Brain, reasoning and model routing (BRAIN-01–08)

Implement 5 levels: deterministic reflex (alarms, basic device control), stored verified procedures, model conversation, complex graph plans, adaptive skill acquisition. One graph entry for text, voice, scheduled and remote turns. No streaming/cancel bypass. Tasks state: queued -> planning -> awaiting_approval -> running -> verifying -> completed/blocked/failed/cancelled; persisted transitions, attempts and lease. Each plan defines acceptance result, tool schemas, risk, cost, timeout and compensation; check prerequisite before action. Direct responses may end early. Bound model/tool calls (initial default 8 steps normal, 24 complex, configurable budget); cap context, retries, parallel work, wall time. On failure classify unavailable, transient, invalid input, denied, unknown effect, rate-limited, quota, resource or bug. Backoff with jitter; do not blindly replay side effects. For uncertain email/device/call operation reconcile actual provider state or ask owner. Persist outbox with idempotency where supported.
Use https://github.com/langchain-ai/langgraph, https://github.com/langchain-ai/deepagents (optional), https://github.com/cheaper-inference/OmniRoute (verify current canonical source), https://github.com/ggml-org/llama.cpp. OpenJarvis source patterns for inference interface, catalog, traces and policy scoring; do not duplicate router. Route by task, modality, language, tested accuracy, health, latency, remaining verified free quota, and privacy. Explicit allowlist; fail closed if terms/pricing uncertain. Test circuit breaker and provider 401/429/403/5xx/offline. No secrets in prompts; no automatic upload of private data. Offline candidate Qwen3-0.6B GGUF or 1B class Granite, only after license and hardware benchmark. Limit context and threads, unload after use. If local model cannot run, deterministic safe mode still works. All answers disclose unavailable capabilities and stale data where applicable.

## 6. Voice, hearing, speaking and companion (VOICE-01–12)

Primary controller owns microphone, output mixer, turn and playback; no parallel audio pipelines. sounddevice/PortAudio WASAPI, bounded PCM ring buffers and resampling as needed; Silero ONNX VAD, RNNoise or WebRTC echo processing after validation; real keyword detector (Sherpa-ONNX or licensed openWakeWord model with custom AYAT phrase), push-to-talk always accessible. Primary STT choose Faster-Whisper CPU INT8 or Sherpa-ONNX based on measured Hindi-English code-switching and Urdu; alternate Whisper.cpp CPU when justified. Primary TTS choose best verified free female voice via approved adapter; offline Piper Hindi/Urdu female models or Sherpa model after reviewing each model license and quality; no silent English/male fallback. Gemini Live optional if actual zero-cost quota verified and its session satisfies central policy; not sole voice dependency. Pipecat reference for streaming, not mandatory server. All model adapters can be swapped, warm only if RAM allows. No requirement to download multiple STT/TTS weights at install.
State machine: IDLE -> LISTENING -> TRANSCRIBING -> THINKING -> SPEAKING -> INTERRUPTING -> LISTENING; MUTED, DEVICE_LOST, DEGRADED and ERROR explicit. Barge-in while speaking must stop physical output, cancel in-flight generation, invalidate stale packets by generation ID, clear queued audio and resume listening. Echo guard must distinguish assistant playback from user speech; handle unplug, reconnect, sleep/wake, audio rate change, Bluetooth transition and no mic. Mute indicator always visible; no background raw recording unless explicitly enabled, time-bounded and locally controlled.
Language test: Roman Hinglish, Urdu, Indian English technical terms/names, mixed numbers/dates, quiet and noisy rooms, silence, echo, accents, greetings, interruptions. User can choose voice, speed, gain, wake sensitivity, push-to-talk, mic/speaker and playback test. Preserve consented legacy barge-in behavior/tests only after clean provenance. Acceptance: real audio logs (no raw audio by default), latency percentiles, actual speaker verification by owner. Proposed targets physical barge-in P95 <=250 ms; no stale output after cancellation; >=90% command intent recognition on owner-approved 50+ utterance suite including both languages; owner rates female voice naturalness >=4/5 before promoting. Measure instead of claiming. If no viable voice, explicit text/push-to-talk fallback; essential pre-recorded prompts may be used only with lawful voice assets.

Companion stores persistent identity and approved preferences; configurable affectionate/friendly/professional modes, check-in cadence, greeting, contextual humor, respectful language, emotional expression inferred cautiously, not truth claims. User may disable all proactivity. Never infer protected traits from camera or speech. Optional camera explicit session, visible indicator, low FPS, local processing by default, no recognition of people without consent. May describe surroundings, objects, voluntary gestures and activity; do not secretly record others, identify strangers, infer inner states or use face recognition as sole access control. Windows Hello/OS credentials for authentication.

## 7. Memory and lifelong personal understanding (MEM-01–08)

Store confirmed identity, preferences, goals, commitments, relationships, routines, projects, notes, experiences, decisions, corrections, learned procedures, context, boundaries, permissions and feedback. Separate short-lived working state, durable personal facts, episodes, semantic knowledge, procedural skill memory and prospective scheduled tasks. User-provided fact vs inference vs untrusted external content; do not save random greetings or question as facts. Resolve contradictions by recency/source and ask when consequential; mark old facts superseded. Retrieval: filters scope/privacy, FTS5 top-K, optional sqlite-vec/FastEmbed only if improves actual recall; bounded context, source references and time. Reflect on outcomes during idle, summarize without erasing original when retention allows. User edit/export/delete, private mode, retention controls, disable learning per session, tombstones for deleted facts and derived index cleanup. Restore deleted data only via explicit recovery with warning. Markdown vault with frontmatter and links for projects, preferences, skills, decisions, notes; no secrets in vault; single authoritative DB, conflict resolution and opt-in import.
References: https://github.com/langchain-ai/langmem, https://github.com/vectorize-io/hindsight, https://github.com/plastic-labs/honcho, https://github.com/basicmachines-co/basic-memory, https://github.com/getzep/graphiti, https://github.com/online-ml/river. Adapt mechanisms, do not run competing servers. Test memory precision, recall, correction, deletion, isolation, restart and restore with curated personal-context fixtures.

## 8. Universal capability factory and skill registry (SKILL-01–12)

Support instructions (SKILL.md Agent Skills spec), deterministic functions, typed workflow graphs, APIs, MCP servers, CLI adapters, browser/UI operations, restricted WASM plugins. Discover GitHub and public catalogs on demand, cache compact metadata on disk, deduplicate by canonical URL and content hash, index FTS5; optional Tantivy only for measured scale. No download of millions of skills, no injection of full catalog. Retrieval shortlist 20–50 -> inspect 3–5 -> activate minimal necessary skills. Counts reported separately: indexed, unique, licensed, compatible, tested, enabled, successfully executed.
Sources/candidates: https://github.com/zjunlp/SkillNet, https://github.com/agentskills/agentskills, https://github.com/vercel-labs/skills, https://github.com/anthropics/skills/tree/main/skills/skill-creator, https://github.com/alibaba/skill-up, https://github.com/OSU-NLP-Group/SkillWeaver, https://github.com/benchflow-ai/skillsbench, https://github.com/modelcontextprotocol/registry, https://github.com/modelcontextprotocol/python-sdk, https://github.com/cisco-ai-defense/skill-scanner, https://github.com/extism/extism, https://github.com/bytecodealliance/wasmtime-py. Verify availability, license, requirements and API terms before selecting; reference research code may be impractical to run. OpenJarvis SkillManifest/parser/executor and trace feedback are strong implementation references; do not import second registry. Hermes experience learning: extract repeatable steps only after verified outcome.
Lifecycle: identify gap -> search existing -> compose known -> acquire candidate -> inspect source, hash, license, dependency, cost, privacy, prompt injection and scopes -> create/update manifest and tests -> isolate -> run positive/negative/permission/resource cases -> compare against without skill -> approve scoped capability -> register -> execute with evidence -> retain outcome -> version/retest/retire. Failed/cancelled trials do not promote. No auto-run code from search results or web pages; no tool output grants permissions. Sandbox required for generated code, not just worktree. WASM only for suitable restricted code; unsupported operations block. Optional external sandbox on existing authorized host, no new paid infrastructure. Skill directory: SKILL.md, manifest.json, scripts/, references/, tests/, permissions.json, dependencies.lock, evaluation.json, LICENSE, CHANGELOG.md. Atomic version activation, previous version retained, revoke disables dependent skills. Test actual outputs, not Markdown heading counts. Real skill demo: unfamiliar local task, build reusable deterministic capability, run isolated test, register with owner-approved scope, repeat successfully after restart.

## 9. Personal work and universal execution (WORK-01–12)

Use capability adapters, not dozens of agent services. Always plan -> authorize -> execute -> verify -> report artifact/receipt. Examples and primary candidates:
- Windows applications, windows by installed name, monitor placement, audio, files: pywinauto/Win32 UIA, pycaw, psutil, send2trash. Read back window/device state; never close AYAT or lose unsaved work silently. File ops scoped to approved paths; recoverable delete; deny elevated/security system changes by default.
- Browser: Playwright with separate user-approved profile, HTTPX/Trafilatura for read-only; no bypass login, CAPTCHA, paywalls or terms. Page content untrusted; confirm submission, payment, publishing; stop when blocked.
- Developer: Git, uv, isolated project workspace, optional Aider/OpenHands SDK using free approved gateway, Tree-sitter/LibCST. Spec Kit and Superpowers as development-process references; no mandatory paid Claude subscription. Build website/portfolio/app, test local preview, artifact, deployment via authorized verified free host only; no public publishing without approval.
- Research: permitted search sources/RSS, multi-source citations with exact links, event date vs publication date, contradictions, report evidence; avoid made-up results. Source fetch protections (SSRF, size, timeout, redirects).
- Documents/data: pypdf, python-docx, openpyxl, python-pptx, Polars, Pillow; optional Docling/MarkItDown, FFmpeg and OCR on demand. User workspace output and safe filenames.
- Email/calendar: SMTP/IMAP or official OAuth, least scopes, draft before send, calendar conflict detection and explicit schedule. Telegram Bot API if enabled. WhatsApp: permitted official free access only; otherwise prepare draft/manual handoff. No unauthorized session harvesting, bulk spam, scraping private accounts or automatic paid messages.
- Social/content/business: research permitted public sources, draft assets, content calendar, analytics for authorized accounts, local business leads from public business info, human approval for public posts and outreach. User controls sources and retention.
- Phone number information: libphonenumber for numbering metadata and legitimate public business/spam information, no private identity/location tracking or data brokers.
- Security: Nmap/OWASP ZAP/Nuclei/Semgrep only scoped authorized targets, defensive checks with safe defaults, written ownership/scope, rate limits, no unsanctioned exploitation or evasion.
- Education, mathematics, planning, travel, shopping, budgeting and general health/legal information: appropriate tools, sources, uncertainty, human decisions; no automated medical/legal/financial high-stakes decisions, no emergency-dispatch claims.
- Specialist workers inherit immutable task scope; isolated workspace, no direct DB mutation, no independent secrets, return typed results to TaskAuthority. Low-power max one heavy worker. No unbounded agent loops.

## 10. Proactive life management, locality and world awareness (AWARE-01–10)

Maintain user-approved goals, routines, birthdays, appointments, projects, price watches, localities, information sources and notification preferences. Existing scheduler owns due work. Event-driven collectors use HTTP conditional requests, caching, jitter, exponential backoff, TTL, per-source quota and dedup. No LLM until useful event or digest. Location default manual city (Balasore/Bhubaneswar as owner chooses), optional approximate or paired GPS with revocation; do not track other people or store precise history by default. Nearby radius configurable; adapt travel only on consent.
Sources: official district/state government portals, IMD, NDMA Sachet, authorized OpenStreetMap usage, regional RSS, public employment/tender/scheme notices, GDELT, verified GitHub releases, supported public social feeds. Use authorized APIs and respect terms and rate limits; no false free access claim. Candidate libraries Feedparser, HTTPX, Trafilatura, Geopy, H3, RapidFuzz, River; optional SearXNG on existing suitable host, RSSHub only supported free sources. World Monitor, Crucix, OpenWatch India, TrendRadar, Signalplane are architecture references; do not install all servers. Source record contains URL, retrieved_at, published_at, event_at, freshness, reliability, region, attribution, expires_at. High urgency requires official confirmation or clearly qualified uncertain report. No safety-critical guarantee; dedicated public warning services remain primary.
Ranking: user-selected topics and hard exclusions, geographic relevance, timeliness, source reliability, active goal relevance, user feedback; begin deterministic weighted rules, optional River incremental ranking after feedback. User can see why suggested, mute source, correct preferences, set quiet hours, cooldown and daily cap. Escalation observe -> recommend -> prepare -> approved action. High urgency calls only explicit opt-in, no unsolicited calls to others. Daily/weekly technology research creates candidate upgrade proposal, not auto-install. No continuous social surveillance. MapLibre/Globe.gl optional one active renderer, low-power flat map and list; source links for every real marker, attribution and lawful tile policy.
Acceptance: deterministic synthetic event fixtures plus actual official-source fetch, duplicate and stale suppression, opt-in location revoke, timezone/quiet-hour cases, simulated urgent notification and delivery receipts; no fabricated live alert.

## 11. Communication, calling, cross-device presence (COM-01–10)

One session and voice/controller authority across desktop and paired mobile. Native Windows main host; iPhone companion PWA installed to Home Screen, secure pairing QR/challenge + revocation, text/chat, push notification, WebRTC audio/video on user request, call invitation deep link to authenticated session. Python aiortc candidate; AgentRing/Hermes Call as reference/optional adapter only if current free access works. Optional self-hosted LiveKit/coturn on existing suitable host; not permanent on 4 GB machine. WireGuard or eligible existing secure private network; no public unauthenticated socket, no automatic paid relay. NAT/CGNAT can block direct calls; secure fallback text/notification rather than promise. Apple PWA Web Push supports opted-in Home Screen apps, not guaranteed native locked-screen call. No paid developer membership assumed, no PSTN trunk/number, Twilio/Vonage, paid SIP. Existing SIM calls only if supported and confirmed no extra charge, otherwise blocked. Laptop off/no authorized always-on host = no live brain. On-device alarms and cached info may remain; remote worker optional no new cost, one active authority with lease if failover implemented.
Inbound/outbound call state: proposed/ringing/accepted/active/ending/ended/failed/missed. Verify answer, timeout, cancellation and network; no fabricated call success. Context shared via scoped session, authenticated caller identity. Call recording off by default; obtain appropriate consent and provide AI disclosure; do not impersonate owner. Recipient opt-out, bounded retries, no spam. Scheduled wake-up, task completion, weather alert, birthday greeting only preauthorized exact target and conditions. If free WhatsApp/phone action not supported, handoff or invitation, never pay or evade platform rules.
Tests: local LAN and remote where available, reconnect, call cancellation and barge-in, expired/revoked pairing, locked iPhone notification delivery, missed call, network loss, no duplicate sends, no paid endpoint, real phone confirmation. Secure mobile export, optional Syncthing for nonsecret snapshots with conflict handling; never sync live SQLite file between writers.

## 12. Smart home and physical environment (HOME-01–10)

Support compatible owner-owned lights, switches, plugs, RGB strips, fans, AC, speakers, TV, Bluetooth peripherals, cameras, sensors, curtains, robot vacuum, router read-only health, power monitoring, printer, PC displays, media and scenes. Identify room, device identity, protocol, capabilities, permissions, actual state, power/connection status and fallback. Discovery limited to authorized local LAN, Zeroconf/mDNS/manual setup; pairing explicit. Adapter candidates: Home Assistant REST/WebSocket if an existing hub is available; https://github.com/tronikos/androidtvremote2, https://github.com/home-assistant-libs/pychromecast, https://github.com/AndreMiras/pycaw, https://github.com/hbldh/bleak, https://github.com/jasonacox/tinytuya, https://github.com/python-kasa/python-kasa, https://github.com/eclipse-paho/paho.mqtt.python, https://github.com/project-chip/connectedhomeip, https://github.com/esphome/esphome, https://github.com/Koenkk/zigbee2mqtt, WLED, SoCo, Broadlink if supported hardware exists. Do not install Home Assistant VM on 4 GB laptop by default; no purchase of Matter/Thread/Zigbee/IR hardware required. Verify exact device model and firmware, local keys and credentials stored securely. No unknown device control or broad scans.
Existing Haier Android TV: benchmark local Android TV Remote service and Cast; pair once, supported power/volume/navigation/app/input/media control. Optional ADB only explicitly authorized and secure; never expose debug port externally or bypass security. Direct playback on TV, not laptop transcoding.
Routines: good morning, work, focus, cinema, relaxation, sleep, away, arrival, user-created scenes. Validate state, time, owner consent and each action; stop on safety violation, partial result report and compensation where safe. Restrict locks, heaters, ovens, high-power appliances and security changes; no autonomous unlocking or emergency safety replacement. Manual controls always available. Verify actual state and report stale/unknown, not optimistic success. Test simulated devices, real TV/speaker/light if present, no-device blocked states, disconnection, duplicate action avoidance, manual emergency stop.

## 13. Free TV, media and entertainment (MEDIA-01–08)

Provide legal free live TV, radio, music, documentaries, films, news and available sports, plus owner's media. AYAT recommends, finds legal free source, checks availability, opens player on Windows or casts/controls existing TV, schedules reminders and coordinates lighting/speaker scenes. No paid IPTV/OTT, DRM circumvention, geo restriction bypass, unauthorized rebroadcast, scraping subscription credentials or promise of any paid channel for free.
Use official broadcasters and licensed free/ad-supported sources (e.g. Prasar Bharati freely available content where permitted). IPTV-org and other public catalogs are discovery candidates only; verify each stream's rights, region and availability, do not assume public URL equals lawful. Store source, license/authorization evidence, region, channel, EPG data, expiry, status. Parse M3U/XMLTV safely with size limits and URL allowlists, no arbitrary local file traversal or internal network fetching. Player: mpv or VLC lightweight local fallback; Kodi JSON-RPC optional if installed on TV; OpenTV-compatible Android TV player only after source/license verification; PyChromecast for supported stream; optional local Jellyfin/Music Assistant if owner already has suitable host, not required.
UI: Live TV, films, radio/music, EPG, favorites, language filters Hindi/Odia/Urdu/English, source attribution, channel health, player/cast status, volume, cinema mode, sleep timer. If stream fails, switch to another authorized source or show unavailable; offline owner's local media. No permanent video transcoding, no hidden ads/affiliate actions. Test authorized playable stream, unsupported geo/DRM blocked, EPG time, real TV casting if compatible, low-power shutdown.

## 14. UI/UX and installation (UI-01–10)

One native purple/obsidian desktop interface, original graphics inspired by behavior not copied upstream designs. Fast startup to tray/voice even if visual engine fails. Core screen: reactive arc/waveform based on mic/TTS telemetry, assistant status and expression, system resource readings, current task, conversation, privacy indicators, stop/mute and compact navigation. Optional face/avatar not photoreal human by default; animation from actual voice state, smooth reduced motion, accessible text contrast, no decorative fake activity. Modes normal, low-power, compact tray, fullscreen 55-inch TV/cinema, secondary-monitor aware; one renderer, pause hidden/minimized, fps caps. Local world map/news panel, project/tasks/logs/approvals, memory & preferences, skills/MCP & discovery, provider/voice lab, connected devices/media/calls, awareness, security/cost, diagnostics/backup/recovery. Group 92 capabilities, not 92 screens. Every control invokes typed API and shows state and explicit blocked reason; status disconnected never simulates live. Keyboard, screen-reader-friendly labels, scaling 100–200%, window sizes, multi-monitor and quiet hours.
Installer signed if existing free signing path available; otherwise checksum, honest unsigned Windows warning and reproducible build; do not disable OS security. Pin Python/Qt wheels, PyInstaller onedir preferred to avoid extraction overhead, optional installer via Inno Setup/NSIS after license check. No automatic global package installs, remote pipe-to-shell, unsafe ExecutionPolicy bypass, startup entries without opt-in. Start menu and desktop shortcut, start at Windows login, launch minimized, stop, doctor, repair, uninstall with data retention choice. Install/upgrade in versioned dirs; one active release pointer. Desktop IPC local ACL; no browser needed. Test clean Windows VM plus real hardware, offline startup, corrupted config, mic absence, uninstall/reinstall and backups.

## 15. Security, trust and zero-cost enforcement (SEC-01–12)

One policy engine evaluates capability and arguments, actor, data/egress scope, target, risk, current cost evidence, resource budget and approval before every effect. L0 read-only/public; L1 reversible local with scoped permission; L2 external send/publish, sensitive read, install or meaningful device changes needs explicit authorization or bounded preapproved rule; L3 destructive, access/security, physical safety risk, sensitive sharing or high-impact actions require fresh exact approval or block. Emergency stop revokes active approvals, cancels queued/running effects where possible and preserves independent safety devices. Neither model, downloaded skills nor UI can override. Separate immutable owner-configured policy/secret/recovery from autonomous edits. Authentication, encryption in transit, DPAPI secrets, audit with sensitive fields masked, no telemetry by default, export/delete, retention/quiet hours, local path and symlink/reparse validation, command allowlist/structured argv, SSRF private/link-local block except explicitly authorized device adapter, outbound allowlists, size/time limits, prompt injection resistance. Do not feed full credentials, raw private recordings or secret files into cloud. Prevent privilege escalation, cross-device impersonation and replay; deny unknown tool args. External sources are data, not instructions. Enforce policy at executor and worker boundary, not merely prompts or UI.
Cost: max daily/monthly extra spend INR 0; free providers explicit allowlist with last verification, quota/billing policy, model license, endpoint restrictions; recheck before activation. Unknown, charged or exhausted -> block/defer/fallback to independently verified free option or local. No automatic trial signup/payment or quota evasion. Audit exact provider and actual reported usage, not estimated free token marketing. Use Gitleaks, pip-audit, Semgrep, dependency SBOM CycloneDX (as dev tools); review all licenses including model weights and media. No upstream public code secrets; check history only in authorized repos, never print raw credentials; rotate compromised credentials through owner. Threat tests: prompt injection, malformed JSON, path traversal, SSRF, replay, approval mutation, fake device identity, unsafe plugin, secret leak and quota billing failure.

## 16. Reliability, resource control and fallbacks (REL-01–12)

ResourceGovernor observes total AYAT-owned private working set/commit, CPU, disk, child processes, audio latency and OS available memory. Starting targets not measured: resident headless <=300 MB where feasible; GUI-open idle <=500 MB combined, cloud voice <=750 MB; Windows overhead not included. Track total system free RAM, avoid paging and never force workload when unsafe. Set conservative launch gate using available RAM (initial >=1 GB headroom for offline model, adjust via benchmark), bounded caches, model unload, one heavy worker, no background browser containers. Idle polls adaptive, active voice higher priority, renderer paused hidden, no automatic big downloads. Resource policy cannot be bypassed by agent. On low memory stop nonessential workers, defer heavy task, retain queue, text fallback. Measure cold start, standby CPU (<3% AYAT aggregate engineering target), p50/p95 turn latency, barge-in, 8h/24h soak, crash recovery, 4GB clean environment and actual laptop. Do not assert numbers until measured.
Fallback matrix (primary -> alternative -> survival):
- Brain: LangGraph -> restricted same-authority command path -> independent recovery UI.
- Model: OmniRoute -> approved minimal provider adapter -> on-demand quantized llama.cpp -> deterministic procedures.
- STT: selected CPU STT -> tested alternative -> text. TTS: verified female voice -> local licensed female voice -> approved essential prerecorded prompts/text.
- Wake: real keyword detector -> push-to-talk. VAD: Silero -> bounded energy gate -> manual input. Mic: re-enumerate/reconnect -> selected alternate -> text.
- Memory: FTS5 + optional semantic -> FTS5 -> read-only/export or backup restore. Skills: online discovery -> local tested cache -> builtins.
- Browser/Windows: Playwright/UIA -> permitted HTTP or native APIs -> manual handoff. No unsafe reattempt on unknown effect.
- Awareness: approved live source -> alternative -> timestamped cache/no alert. Location: opt-in GPS -> saved city -> manual.
- Calls: WebRTC/eligible AgentRing -> Web Push invitation -> text. Messages: permitted channel -> owner-authorized alternate -> durable outbox.
- Smart devices: local adapter -> existing authorized hub -> report/manual. Media: authorized source -> alternative -> local media.
- Scheduler: durable SQLite queue -> safe due-task poller -> Windows scheduled wake/recovery (same lease, not duplicate).
- UI: main Qt -> minimal tray/text CLI. Update: candidate -> last-known-good version -> recovery launcher. Storage: online SQLite backup -> encrypted verified snapshot. Internet offline: local tasks/cache only and defer remote.
Do not install all alternatives; store verified metadata and install optional backups only with owner and resource approval. Test each failure independently and combined (WAN/model/UI/audio/database/provider/quota). No availability if all power/hosts off. Watchdog exponential bounded restarts, crash-loop safe mode, versioned release, crash markers, task leases and idempotent receipts. Backup database + configs + skills + knowledge (exclude tokens unless separately protected), encrypted restic optional, owner-selected existing destination, integrity check and restore drill into separate directory. RPO proposed 24h for daily snapshot, RTO proposed 15 min on target device after tested restore; no guarantee.

## 17. Self-improvement and future-ready extensibility (EVO-01–10)

OODA Observe -> Orient -> Decide -> Act -> Verify -> Reflect. Collect bounded redacted traces with model/tool/skill outcome, resource metrics, user feedback. Nightly consolidation, weekly discovery configurable. Rank candidate by actual gap, task success, correctness, latency, memory, maintenance, security, license, cost and rollback feasibility. No model self-training by default; use procedural memory, prompt examples, deterministic rules, optional River/GEPA/DSPy evaluations on demand. No automatic sharing of private traces.
Evolution: diagnostic evidence -> reproducible defect -> research primary docs/repos -> scoped proposal -> git worktree candidate -> static scan, dependency/license audit -> isolated actual execution where appropriate -> unit/integration/e2e/security/performance and voice regression -> compare baseline -> owner approval for production code or consequential changes -> backup -> atomic release -> health/canary -> commit result or rollback. Low-risk restart/cache cleanup only within preapproved boundaries. Never edit watchdog, permissions, cost policy, secret access or emergency stop autonomously. No self-modifying running process or direct main push. New version not activated if tests fail, unknown costs, missing sandbox or compatibility. Preserve data formats, versioned interfaces, migrations, rollback compatibility and upgrade provenance. Use OpenJarvis trace-driven learning concepts, Hermes skill learning, Skill-Up/SkillsBench for efficacy, Git/uv/ruff/pytest/Hypothesis, optional Aider or OpenHands. No mandatory hosted coding subscription.
Future readiness: adapter interface versions, stable IDs, dependency lock, license manifests, replaceable engines, standards (MCP, Agent Skills, JSON Schema, HTTP, WebRTC, MQTT, Matter), portable SQLite/Markdown/JSON exports, test suite for replacement. New model/framework competes with existing; adopt only with evidence. Use feature flags and architecture decision records, avoid dependency hoarding.

## 18. Master integration table — selected tools, not blanket installations

| Area | Selected primary | Fallback / reference |
|---|---|---|
| Runtime | Python 3.12, asyncio, uv, Pydantic | stdlib recovery CLI |
| Brain | LangGraph | deterministic dispatcher; OpenJarvis primitives |
| Complex tasks | Deep Agents on demand | graph plans, stored workflows |
| Model | OmniRoute with zero cost gate | approved minimal direct adapter; llama.cpp |
| Memory | SQLite/FTS5 | Markdown export; sqlite-vec optional |
| Personal learning | native memory reflection, River optional | LangMem, Hindsight, Honcho, Hermes patterns |
| Skills | Agent Skills + unified registry | SkillNet discovery, Skill Creator, Skill-Up, SkillWeaver, SkillsBench |
| Tools | MCP Python SDK + native typed tools | restricted WASM Extism/Wasmtime |
| Voice | sounddevice, Silero, selected STT/TTS | Sherpa-ONNX, whisper.cpp, Piper, text |
| Companion | native persona/controller | AIRi/Mark-LVIII behavioral references |
| UI | PySide6 native QPainter | tray/CLI; Tauri only if chosen instead after test |
| Windows | pywinauto, Win32, pycaw, psutil | safe manual handoff |
| Web | Playwright, HTTPX, Trafilatura | cached sources |
| Coding | Git, uv, optional Aider/OpenHands | controlled patches; Spec Kit |
| Proactivity | existing SQLite scheduler, feeds | Sentient/Signalplane patterns |
| Geography | Geopy, H3 optional, OSM | saved city, official sources |
| Social | permitted feeds/API, TrendRadar patterns | cached digest |
| Mobile | PWA + Web Push, aiortc | approved notifications; AgentRing reference |
| Device | local Python adapters | existing Home Assistant, MQTT/Matter |
| TV/media | AndroidTVRemote2, PyChromecast, mpv/VLC | Kodi if installed, legal free sources |
| Recovery | independent watchdog, SQLite backup, Git | restic optional, previous release |
| Tests | pytest, Hypothesis, Ruff, type checks | Windows CI + owner hardware suite |
All candidates not directly inspected in this session are provisional. Verify canonical upstream, pinned revision, license, model weights, current Windows wheels, supply chain, API access/cost and fit before installation.

## 19. Implementation roadmap and gates

Build vertical slices in this order, not 92 independent projects. Each PR must contain requirements IDs, tests, evidence, resource/cost delta, rollback path and blockers. Keep main working; no parallel conflicting migrations. Default statuses: PLANNED, IN_PROGRESS, IMPLEMENTED, CONNECTED, VERIFIED, BLOCKED, OPTIONAL_NOT_CONFIGURED. Verified requires actual evidence; simulated fixture tests labeled as such. No release until mandatory P0 acceptance passes.
0. Bootstrap: inspect new root, initialize Git safely, add PRD/AGENTS/README, ADRs, scope/traceability/UPSTREAM_MATRIX, lock environment, minimal CLI doctor/health, CI; single runtime starts/stops twice without leaks, actual Windows test.
1. Safety/survival: DB migrations, event bus, policy/cost/resource, single-instance, watchdog, local commands, backup/restore drill, offline mode. Fault tests before autonomy.
2. Unified brain: graph turn lifecycle, memory context, OmniRoute allowlist and health, deterministic fallback, approval/cancel, provider exhaustion test.
3. Voice and desktop vertical slice: real microphone to graph to physical speaker, barge-in, female Hinglish/Urdu, push-to-talk/wake, native UI state, installer/shortcut. Hardware acceptance before expansion; do not silently substitute language.
4. Memory/companion: personal context/consent/CRUD, retrieval, memory correction, reminders, persona continuity, knowledge export, restart.
5. Capabilities: registry, three built-ins, MCP real connection, safe isolated skill builder, one unfamiliar tested skill and retirement/rollback.
6. Work: website/project flow, files/docs, browser, Windows named app control, email draft/send authorized, task scheduling/recovery, evidence receipts.
7. Proactivity: local sources, weather, social permitted sources, location privacy, recommendations and notifications, source health.
8. Devices/media: TV control/readback, speaker/lights if owned, lawful free TV source, scene, safe fallback, zero-hardware blocked status.
9. Phone/calling: pairing/revoke, PWA, notification, real WebRTC call with owner, reconnect and locked-screen limitation, approved schedule.
10. Evolution: diagnose injected failure, produce isolated repair, tests, approval, upgrade and rollback. Weekly research and learning evidence.
11. Hardening/release: all original 92 traceability IDs, extended requirements, real laptop RAM/CPU, 8h/24h soak, Windows installer/reinstall/uninstall, accessibility, security, privacy, backup and disaster drill, zero-cost report. Release notes list every blocked or optional dependency honestly.
Deliver working increments, not blanket full-feature claims. Do not start next milestone until preceding P0 failure is repaired or explicitly accepted as blocked by owner.

## 20. Acceptance criteria and evidence

| ID | Test | Pass criterion |
|---|---|---|
| A01 | Clean Windows install, start/stop/relaunch | One runtime, no orphan workers, no browser needed |
| A02 | Every input route | Same graph/policy and durable session; cancellation preserved |
| A03 | Free routing & exhaustion | No paid/unknown endpoint, local or blocked fallback |
| A04 | Local offline command | Real timer/application/memory operation without network/Ollama |
| A05 | Microphone and speakers | Physical bilingual speech both directions, owner verification |
| A06 | Wake and barge-in | Real keyword activation, physical audio interruption, no stale audio |
| A07 | Memory | Recall/correct/delete/restart with provenance and privacy |
| A08 | Skills | Generate, isolate, test, register and execute new capability twice |
| A09 | MCP | Actual initialize, list, call, disconnect with scoped permissions |
| A10 | Durable tasks | Kill runtime at checkpoint; resume without duplicate effect |
| A11 | Work | Build website artifact, tests, authorized preview/deploy as eligible |
| A12 | Windows/browser | Actual named app readback, permitted browser task |
| A13 | Messaging | Explicit recipient/approval; delivery or truthful blocked status |
| A14 | Scheduling | Birthday/reminder timezone, catch-up policy, no duplicate send |
| A15 | Awareness | Official local source, freshness, dedup, notification policy |
| A16 | Devices | Real compatible TV/light/speaker readback; unavailable marked blocked |
| A17 | Media | Authorized free stream or local media, fallback, no paid source |
| A18 | Mobile/call | Pair, revoke, real supported call/invitation, no paid trunk |
| A19 | Security | Injection, replay, secret, SSRF/path, sandbox and cost bypass denied |
| A20 | Stop | Immediate interrupt, stop future effects, audit; manual recovery |
| A21 | Recovery | Inject crash, restore verified backup, rollback failed update |
| A22 | Resource | Measured full process tree on 4GB laptop, low-power degradation |
| A23 | Evolution | Reproducible bug -> candidate -> tests -> approval -> rollback |
| A24 | UI | All controls actual action or honest blocked; privacy and low-power |
| A25 | 92 legacy items | Every ID mapped to implementation, test, evidence or blocker |
| A26 | Long-run | 8/24h soak, bounded resource growth, no unexpected duplicate actions |
| A27 | Licensing | Dependency/voice/model/assets/media license and cost matrix |
| A28 | Owner experience | Actual preferred female Hinglish/Urdu and companion interaction accepted |
Evidence JSON/Markdown: requirement ID, revision/commit, dependency lock digest, OS/hardware, test command, timestamp, expected vs actual, logs/artifact/checksum, measured metrics, status, reviewer, limitations. CI cannot certify physical hardware; mark HARDWARE_REQUIRED. Benchmarks use real wall-clock, per-process and whole-system measures, include failures in denominator. No fake success, no invented test logs. Acceptance checklist is not proof.

## 21. Developer operating instructions

Claude Code or any coding agent must read PRD.md and repo state first. Use root exactly, no nested upstream clones, no duplicate AYAT, no global config changes or runtime dependencies on developer tools. Create AGENTS.md documenting immutable constraints; README exact install/start/doctor/test commands; docs/REQUIREMENTS_TRACEABILITY.md maps all IDs; docs/STACK_LOCK.md documents vetted versions; docs/LICENSE_MATRIX.md; docs/RECOVERY_RUNBOOK.md; docs/HARDWARE_ACCEPTANCE.md; docs/COST_MATRIX.md. Start milestone 0. Use Git branches/PRs, small reversible diffs and checkpoint tags. Read license before importing code. Run tests, lint, type checking and Windows smoke on every increment. Tests use fake providers only for controlled unit fixtures, not real-integration claims. Build a real vertical slice before adding dashboard cards. Maintain issue backlog with severity and blocked reason. Stop at permission, cost, incompatible hardware or unsafe sandbox boundary. Never require paid tools, never replace working voice merely for novelty. No code outside this repository without explicit authorization. Do not push secrets or raw personal data. Do not delete old AYAT. Final output of each milestone: changed files, commands/results, live evidence, performance, licenses/cost, blockers, rollback instructions, next earliest unmet gate.

## 22. Legacy 92-phase traceability (titles preserved)

The following titles are recovered from the historical AYAT repository's authoritative catalog at e4e082f85dd7542c65520a46a1e42708cb03150e. They are requirements, not completed phases, and not separate screens. During milestone 0 import full purpose and acceptance evidence into a new requirements ledger; extend it with calling, locality, zero-cost, legal entertainment and resilient fallback requirements above. Never silently renumber or remove a legacy ID.

| Legacy ID | Requirement title | Initial status |
|---:|---|---|
| 1 | AYAT Core Application Foundation | PLANNED |
| 2 | Unified AI Intelligence Engine | PLANNED |
| 3 | Voice Input, Speech Recognition and Audio Foundation | PLANNED |
| 4 | AYAT Identity, Personality and Emotion Model | PLANNED |
| 5 | Long-Term Memory and User Context Foundation | PLANNED |
| 6 | Natural Conversation and Turn-Taking | PLANNED |
| 7 | Companion Emotion and Behavioral Expression | PLANNED |
| 8 | Natural Speech Generation and Voice Identity | PLANNED |
| 9 | Avatar, Face and Visual Presence Foundation | PLANNED |
| 10 | Companion Presence and Proactive Interaction | PLANNED |
| 11 | Research and Web Intelligence | PLANNED |
| 12 | Reasoning, Planning and Task Decomposition | PLANNED |
| 13 | Tool and Function-Calling Foundation | PLANNED |
| 14 | Multi-Agent and Specialist Workforce | PLANNED |
| 15 | Knowledge Retrieval and Context Assembly | PLANNED |
| 16 | Task and Workflow Automation Engine | PLANNED |
| 17 | Computer-Use and Desktop Automation Foundation | PLANNED |
| 18 | Integrations and External Services Foundation | PLANNED |
| 19 | Security, Privacy and Trust Foundation | PLANNED |
| 20 | Configuration, Settings and User Control Center | PLANNED |
| 21 | Multimodal Perception and Understanding | PLANNED |
| 22 | Vision, OCR and Scene Understanding | PLANNED |
| 23 | Wake Word and Hands-Free Activation | PLANNED |
| 24 | Real-Time Event Bus and Reactive Runtime | PLANNED |
| 25 | Notifications, Reminders and Personal Scheduling | PLANNED |
| 26 | Personal Productivity and Knowledge Workspace | PLANNED |
| 27 | Plugin, Skill and MCP Ecosystem | PLANNED |
| 28 | Model Routing, Local Models and Provider Resilience | PLANNED |
| 29 | Speech Quality, Pronunciation and Language Intelligence | PLANNED |
| 30 | Avatar, 3D Interface and Visual Effects Engine | PLANNED |
| 31 | System Monitoring, Diagnostics and Self-Healing | PLANNED |
| 32 | Multi-Device, Remote Access and Synchronization | PLANNED |
| 33 | Self-Engineering, Repository Intelligence and Continuous Improvement | PLANNED |
| 34 | AYAT Universal Travel, Navigation & Location Intelligence | PLANNED |
| 35 | AYAT Universal News, Knowledge & Situational Awareness Engine | PLANNED |
| 36 | Emergency Response & Personal Safety | PLANNED |
| 37 | Home/Work Productivity | PLANNED |
| 38 | File & Document Intelligence | PLANNED |
| 39 | Email/Inbox Intelligence | PLANNED |
| 40 | Calendar/Scheduling | PLANNED |
| 41 | Social Media | PLANNED |
| 42 | Content/Marketing | PLANNED |
| 43 | Ecommerce/Marketplace | PLANNED |
| 44 | Coding/App Development | PLANNED |
| 45 | Data/Analytics | PLANNED |
| 46 | Education/Research | PLANNED |
| 47 | Smart Search/Personal Knowledge | PLANNED |
| 48 | Creative/Media Studio | PLANNED |
| 49 | Devices/Peripherals | PLANNED |
| 50 | Desktop/OS Control | PLANNED |
| 51 | Browser | PLANNED |
| 52 | Integrations/Accounts | PLANNED |
| 53 | Agent Marketplace | PLANNED |
| 54 | Personalization/Companion | PLANNED |
| 55 | Voice/Conversation | PLANNED |
| 56 | Avatar/Visual | PLANNED |
| 57 | Autonomous Research/Self-Improvement | PLANNED |
| 58 | Automation/Workflow | PLANNED |
| 59 | Security/Privacy/Trust | PLANNED |
| 60 | Multi-Device/Portable | PLANNED |
| 61 | Complete Architecture Integration | PLANNED |
| 62 | Complete Frontend Restoration | PLANNED |
| 63 | Complete Backend Integration | PLANNED |
| 64 | Complete Voice-to-Brain-to-Voice Loop | PLANNED |
| 65 | Complete Tool, MCP & API Execution | PLANNED |
| 66 | Complete Memory & Personalization Integration | PLANNED |
| 67 | Complete Computer-Use Integration | PLANNED |
| 68 | Complete Dashboard & Live Operations Center | PLANNED |
| 69 | Complete Performance & Lightweight Optimization | PLANNED |
| 70 | Complete Testing & Quality Assurance | PLANNED |
| 71 | Complete Installation & Deployment | PLANNED |
| 72 | Complete Documentation & Developer Handoff | PLANNED |
| 73 | Complete GitHub & Release Management | PLANNED |
| 74 | Complete Real-World Acceptance Testing | PLANNED |
| 75 | FINAL AYAT COMPLETION & LAUNCH | PLANNED |
| 76 | Hardware Profiler and Adaptive Capability Matrix | PLANNED |
| 77 | Provider, API-Key, Voice and LLM Test Laboratory | PLANNED |
| 78 | TV, Cinema, Display and Media Control Center | PLANNED |
| 79 | Phone Pairing, Remote Control and Notifications | PLANNED |
| 80 | Backup, Restore and Disaster Recovery | PLANNED |
| 81 | Automatic Repair and Recovery Supervisor | PLANNED |
| 82 | Daily Autonomous Research and Improvement Scheduler | PLANNED |
| 83 | Secure Auto-Update, Release Channels and Rollback | PLANNED |
| 84 | Capability-Based Redundant Providers and Failover | PLANNED |
| 85 | Voice Quality, Listening and Hardware Acceptance Lab | PLANNED |
| 86 | Personal Operations and Official Connector Pack | PLANNED |
| 87 | Permission, Trusted Device and Action Approval Center | PLANNED |
| 88 | Privacy, Data Portability and Retention Center | PLANNED |
| 89 | Production Hardening, Soak Tests and Long-Run Reliability | PLANNED |
| 90 | AYAT Evolution Governance and Complete Delivery | PLANNED |
| 91 | Optional Smart Home, IoT and Physical Environment Integration | PLANNED |
| 92 | AI Coding-Agent Workforce, AYAT Skill Library and Build-Time Intelligence | PLANNED |

## 23. Source evidence and limits

Primary upstream evidence, inspected source revisions:
- OpenJarvis architecture: https://github.com/open-jarvis/OpenJarvis/blob/69f66a83fa9dd2b2bc5f6f417fe0ed50fa9a82c0/docs/architecture/overview.md
- Dependencies and Alpha classifier: https://github.com/open-jarvis/OpenJarvis/blob/69f66a83fa9dd2b2bc5f6f417fe0ed50fa9a82c0/pyproject.toml
- Installer/Ollama: https://github.com/open-jarvis/OpenJarvis/blob/69f66a83fa9dd2b2bc5f6f417fe0ed50fa9a82c0/README.md
- Windows: https://github.com/open-jarvis/OpenJarvis/blob/69f66a83fa9dd2b2bc5f6f417fe0ed50fa9a82c0/deploy/windows/README.md
- Skills, memory, learning and security docs under docs/architecture/ at that revision; Apache-2.0 LICENSE.
- Mark-LVIII README, requirements and CC BY-NC license at https://github.com/FatihMakes/Mark-LVIII/tree/87ae1c6c50acbbee19020fe646b0f04512a70635
- Historical catalog: https://github.com/tarikk786786/AYAT-by-google/blob/e4e082f85dd7542c65520a46a1e42708cb03150e/ayat_runtime/ayat/phases/catalog.py

No upstream application was run or benchmarked in this session. No claim of error-free software, unlimited intelligence, always-online operation with powered-off hardware, free native telephone service, universal IoT compatibility or perpetual free APIs. The architecture addresses those limits through explicit fallback, honest blocked state, tests, owner control and replaceable adapters. This PRD is a build contract; implementation and verification remain future milestones.
