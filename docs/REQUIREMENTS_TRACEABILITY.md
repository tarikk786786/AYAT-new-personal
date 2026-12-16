# AYAT requirements traceability — baseline
Source: historical catalog at https://github.com/tarikk786786/AYAT-by-google/blob/e4e082f85dd7542c65520a46a1e42708cb03150e/ayat_runtime/ayat/phases/catalog.py . All 92 titles and purposes recovered; milestone assignment is a new engineering decision, not legacy implementation status. Each requirement must receive concrete code path, functional test, evidence and status during implementation. Some span additional milestones; final review M11. No claim of prior or new completion.

| Legacy ID | Requirement | Purpose | Primary gate | Status | Evidence |
|---:|---|---|---|---|---|
| 1 | AYAT Core Application Foundation | Single authoritative Python runtime bootstrap, lifecycle, and config loading. | M00 | PLANNED | — |
| 2 | Unified AI Intelligence Engine | Single brain orchestration across conversation, reasoning, tools, and memory. | M02 | PLANNED | — |
| 3 | Voice Input, Speech Recognition and Audio Foundation | Low-latency microphone capture, Silero VAD, and Hinglish/Urdu ASR pipeline. | M03 | PLANNED | — |
| 4 | AYAT Identity, Personality and Emotion Model | Transparent personal companion persona with safe emotional boundaries. | M03 | PLANNED | — |
| 5 | Long-Term Memory and User Context Foundation | Structured personal memory with provenance, confidence, and secret exclusion. | M04 | PLANNED | — |
| 6 | Natural Conversation and Turn-Taking | Streaming turns, true barge-in cancellation, and bilingual Hinglish/Urdu fluency. | M03 | PLANNED | — |
| 7 | Companion Emotion and Behavioral Expression | Visual and vocal expression cues synchronized to assistant runtime state. | M03 | PLANNED | — |
| 8 | Natural Speech Generation and Voice Identity | Hinglish and Urdu TTS via Piper Urdu, Edge TTS, VEXYL, and optional Sarvam. | M03 | PLANNED | — |
| 9 | Avatar, Face and Visual Presence Foundation | Clean dark-first companion orb/avatar visual presence with restrained glow. | M03 | PLANNED | — |
| 10 | Companion Presence and Proactive Interaction | Opt-in check-ins, quiet hours, and non-intrusive status notifications. | M03 | PLANNED | — |
| 11 | Research and Web Intelligence | Structured multi-source research with credibility scoring, quotes, and contradictions. | M06 | PLANNED | — |
| 12 | Reasoning, Planning and Task Decomposition | Multi-step plan generation with inspectable checkpoints and re-steering. | M02 | PLANNED | — |
| 13 | Tool and Function-Calling Foundation | Typed tool registry with permission tiers and dry-run testing. | M05 | PLANNED | — |
| 14 | Multi-Agent and Specialist Workforce | Role-bounded specialist execution coordinated under AYAT single brain. | M02 | PLANNED | — |
| 15 | Knowledge Retrieval and Context Assembly | Local-first retrieval with provenance citations attached to turns. | M04 | PLANNED | — |
| 16 | Task and Workflow Automation Engine | Resumable, checkpointed autonomous tasks with pause/cancel/re-steer. | M06 | PLANNED | — |
| 17 | Computer-Use and Desktop Automation Foundation | Safe window/app management with explicit approvals and emergency stop. | M06 | PLANNED | — |
| 18 | Integrations and External Services Foundation | Official API connectors with least-privilege scopes and draft-before-send. | M06 | PLANNED | — |
| 19 | Security, Privacy and Trust Foundation | Capability matrix, explicit confirmation gates, audit logs, and zero browser secrets. | M01 | PLANNED | — |
| 20 | Configuration, Settings and User Control Center | Unified visual studio for runtime, appearance, voice, and provider settings. | M00 | PLANNED | — |
| 21 | Multimodal Perception and Understanding | Unified vision, audio, and document context routing across providers. | M06 | PLANNED | — |
| 22 | Vision, OCR and Scene Understanding | Screen/image OCR and grounded scene descriptions with opt-in capture. | M06 | PLANNED | — |
| 23 | Wake Word and Hands-Free Activation | Local openWakeWord sensitivity tuning with opt-in mic indicators. | M03 | PLANNED | — |
| 24 | Real-Time Event Bus and Reactive Runtime | Canonical typed event envelopes over SSE/WebSocket with deduplication. | M01 | PLANNED | — |
| 25 | Notifications, Reminders and Personal Scheduling | Categorized alerts across desktop and paired mobile devices. | M04 | PLANNED | — |
| 26 | Personal Productivity and Knowledge Workspace | Consolidated workspace linking tasks, research reports, and memory. | M04 | PLANNED | — |
| 27 | Plugin, Skill and MCP Ecosystem | Discover, inspect, enable, test, and audit MCP servers and AYAT skills. | M05 | PLANNED | — |
| 28 | Model Routing, Local Models and Provider Resilience | Capability-based automatic provider selection, failover, retries, and rate limits. | M02 | PLANNED | — |
| 29 | Speech Quality, Pronunciation and Language Intelligence | Natural Hinglish code-switching and Urdu script / Roman Urdu accuracy. | M03 | PLANNED | — |
| 30 | Avatar, 3D Interface and Visual Effects Engine | Audio-reactive VXE Canvas/3D orb, telemetry accents, and reduced-motion discipline. | M03 | PLANNED | — |
| 31 | System Monitoring, Diagnostics and Self-Healing | Hardware metrics, service health, error inbox, and bounded repair tiers 0–3. | M01 | PLANNED | — |
| 32 | Multi-Device, Remote Access and Synchronization | Secure paired remote access via challenge codes with instant device revocation. | M09 | PLANNED | — |
| 33 | Self-Engineering, Repository Intelligence and Continuous Improvement | Continuous repo architecture map, OSS scouting, and human-approved upgrades. | M10 | PLANNED | — |
| 34 | AYAT Universal Travel, Navigation & Location Intelligence | Trip planning, routing, and location context with explicit location privacy. | M07 | PLANNED | — |
| 35 | AYAT Universal News, Knowledge & Situational Awareness Engine | Source-verified briefings with publication dates and contradiction checks. | M07 | PLANNED | — |
| 36 | Emergency Response & Personal Safety | Emergency lock, kill switch, and transparent safety escalation boundaries. | M01 | PLANNED | — |
| 37 | Home/Work Productivity | Focused routines, briefs, and task tracking across work/personal modes. | M04 | PLANNED | — |
| 38 | File & Document Intelligence | Local document indexing, summarization, and citation extraction. | M06 | PLANNED | — |
| 39 | Email/Inbox Intelligence | Official Gmail OAuth drafts, summaries, and mandatory send confirmation. | M06 | PLANNED | — |
| 40 | Calendar/Scheduling | Official Google Calendar read/propose events with conflict detection. | M04 | PLANNED | — |
| 41 | Social Media | Drafting and policy-compliant publishing strictly behind manual confirmation. | M06 | PLANNED | — |
| 42 | Content/Marketing | Structured content research and campaign drafts. | M06 | PLANNED | — |
| 43 | Ecommerce/Marketplace | Price/product comparison with strict prohibition on unapproved purchases. | M06 | PLANNED | — |
| 44 | Coding/App Development | Repo analysis, code generation via DeepSeek/Gemini/OpenRouter, and GitHub checks. | M06 | PLANNED | — |
| 45 | Data/Analytics | Structured metrics analysis, CSV/JSON summaries, and audit exports. | M06 | PLANNED | — |
| 46 | Education/Research | Deep study plans, verified citations, and bilingual Hinglish/Urdu explanations. | M06 | PLANNED | — |
| 47 | Smart Search/Personal Knowledge | Unified search across memories, docs, tasks, tools, audit logs, skills, and phases. | M04 | PLANNED | — |
| 48 | Creative/Media Studio | Media playback coordination and visual workspace customization. | M06 | PLANNED | — |
| 49 | Devices/Peripherals | Audio I/O, camera, display, and paired phone inventory. | M08 | PLANNED | — |
| 50 | Desktop/OS Control | Window focus, snapping, app launching, and kill switch with approvals. | M06 | PLANNED | — |
| 51 | Browser | Audited browser automation and safe official URL handling. | M06 | PLANNED | — |
| 52 | Integrations/Accounts | Unified status, token scope audit, and instant revocation across accounts. | M06 | PLANNED | — |
| 53 | Agent Marketplace | Curated, license-checked tools, MCP servers, and AYAT skills. | M05 | PLANNED | — |
| 54 | Personalization/Companion | Warmth, formality, verbosity, and visual appearance tuning. | M03 | PLANNED | — |
| 55 | Voice/Conversation | Full voice diagnostics, barge-in controls, and live conversation history. | M03 | PLANNED | — |
| 56 | Avatar/Visual | Configurable orb/avatar layouts, accents, glow, and reduced-motion controls. | M03 | PLANNED | — |
| 57 | Autonomous Research/Self-Improvement | Scheduled daily discovery of better models, tools, and security advisories. | M10 | PLANNED | — |
| 58 | Automation/Workflow | Rule-based and task-based workflows with checkpoint recovery. | M06 | PLANNED | — |
| 59 | Security/Privacy/Trust | Least-privilege permissions, audit trail, secret redaction, and emergency lock. | M01 | PLANNED | — |
| 60 | Multi-Device/Portable | Responsive mobile/tablet PWA layout + secure paired remote access model. | M09 | PLANNED | — |
| 61 | Complete Architecture Integration | Single authority across Python runtime, Integration Gateway, and React Studio. | M00 | PLANNED | — |
| 62 | Complete Frontend Restoration | Modern dark-first responsive React + TypeScript control console covering all screens. | M00 | PLANNED | — |
| 63 | Complete Backend Integration | Typed REST + SSE Integration Gateway with multi-provider routing and health probes. | M00 | PLANNED | — |
| 64 | Complete Voice-to-Brain-to-Voice Loop | Sub-second wake/VAD -> STT -> LLM -> Hinglish/Urdu TTS with true barge-in. | M03 | PLANNED | — |
| 65 | Complete Tool, MCP & API Execution | Capability-routed API calls and audited MCP tool execution. | M05 | PLANNED | — |
| 66 | Complete Memory & Personalization Integration | Bi-directional sync with AYAT memory store and persona profile. | M04 | PLANNED | — |
| 67 | Complete Computer-Use Integration | Guarded desktop windowing, monitor routing, and emergency kill switch. | M06 | PLANNED | — |
| 68 | Complete Dashboard & Live Operations Center | Real-time Command Center uniting VXE orb, tasks, providers, hardware, and events. | M11 | PLANNED | — |
| 69 | Complete Performance & Lightweight Optimization | Fast bundle, paused off-tab canvas, reduced-motion, no Ollama requirement. | M11 | PLANNED | — |
| 70 | Complete Testing & Quality Assurance | Automated unit tests, TypeScript/lint checks, Python tests, and browser checks. | M11 | PLANNED | — |
| 71 | Complete Installation & Deployment | Clear setup guides for local Windows host, gateway, and paired access. | M00 | PLANNED | — |
| 72 | Complete Documentation & Developer Handoff | All synchronized architecture, API, security, feature, phase, and test docs. | M00 | PLANNED | — |
| 73 | Complete GitHub & Release Management | Official GitHub API integration, signed release verification, and branch hygiene. | M00 | PLANNED | — |
| 74 | Complete Real-World Acceptance Testing | End-to-end verification on target Windows laptop with real mic, speakers, and display. | M11 | PLANNED | — |
| 75 | FINAL AYAT COMPLETION & LAUNCH | Full sign-off across core, voice, security, reliability, and acceptance gates. | M11 | PLANNED | — |
| 76 | Hardware Profiler and Adaptive Capability Matrix | Detect CPU/RAM/GPU/battery and adapt across Lite, Standard, High without forcing Ollama. | M01 | PLANNED | — |
| 77 | Provider, API-Key, Voice and LLM Test Laboratory | Unified provider testing, capability routing, quota visibility, and voice diagnostics. | M02 | PLANNED | — |
| 78 | TV, Cinema, Display and Media Control Center | Multi-display playback, official YouTube embed/browser fallback, and private mpv IPC. | M08 | PLANNED | — |
| 79 | Phone Pairing, Remote Control and Notifications | QR/one-time challenge pairing, trust levels, remote-mic consent, and instant revoke. | M09 | PLANNED | — |
| 80 | Backup, Restore and Disaster Recovery | Encrypted snapshots, SHA-256 verification, restore previews, and restore drill logs. | M01 | PLANNED | — |
| 81 | Automatic Repair and Recovery Supervisor | Bounded repair tiers 0–3 with safe restart limits and error inbox. | M01 | PLANNED | — |
| 82 | Daily Autonomous Research and Improvement Scheduler | Daily scouting of repos, models, advisories, and license changes for human review. | M10 | PLANNED | — |
| 83 | Secure Auto-Update, Release Channels and Rollback | Stable/beta channels, SHA-256/signature verification, and one-click rollback history. | M10 | PLANNED | — |
| 84 | Capability-Based Redundant Providers and Failover | Automatic fallback chains across Gemini, Groq, OpenRouter, DeepSeek, NVIDIA, HF, Sarvam. | M01 | PLANNED | — |
| 85 | Voice Quality, Listening and Hardware Acceptance Lab | Structured verification of mic gain, Silero VAD, Hinglish/Urdu TTS, and barge-in latency. | M03 | PLANNED | — |
| 86 | Personal Operations and Official Connector Pack | Gmail, Calendar, WhatsApp Business Cloud API, Telegram Bot API, and GitHub. | M06 | PLANNED | — |
| 87 | Permission, Trusted Device and Action Approval Center | Tiered capability matrix, pending approval queue, trusted devices, and audit log. | M01 | PLANNED | — |
| 88 | Privacy, Data Portability and Retention Center | Inspectable memory provenance, retention rules, secret exclusion, and JSON export. | M01 | PLANNED | — |
| 89 | Production Hardening, Soak Tests and Long-Run Reliability | Rate limiting, security headers, SSRF protection, and long-run soak checklist. | M11 | PLANNED | — |
| 90 | AYAT Evolution Governance and Complete Delivery | Single-authority governance, ADR tracking, and truthful 92-phase release sign-off. | M10 | PLANNED | — |
| 91 | Optional Smart Home, IoT and Physical Environment Integration | Optional read-only-by-default IoT status and strictly confirmed physical actions. | M08 | PLANNED | — |
| 92 | AI Coding-Agent Workforce, AYAT Skill Library and Build-Time Intelligence | Developer-only build-time coding agents, 26+ AYAT skills, sandboxes, and ADRs. | M05 | PLANNED | — |

## New and strengthened requirements
| ID | Requirement | Primary milestone | Acceptance |
|---|---|---|---|
| EXT-01 | Zero additional mandatory spend, deny unknown costs | M01/M02 | A03, A27 |
| EXT-02 | Five intelligence levels and offline deterministic backup | M02 | A02, A04 |
| EXT-03 | Every critical capability graceful fallback | M01–M11 | A03–A26 as applicable |
| EXT-04 | Personal context provenance and editable memory | M04 | A07, A28 |
| EXT-05 | Real autonomous skill creation and comparative evaluation | M05 | A08 |
| EXT-06 | Millions discoverable; no artificial ceiling; no claim of tested catalog size | M05 | A08, A09 |
| EXT-07 | Event-driven proactive local/social awareness | M07 | A15 |
| EXT-08 | Free paired phone internet calling and invitation fallback | M09 | A18 |
| EXT-09 | Smart devices, local first, no required new hardware | M08 | A16 |
| EXT-10 | Authorized free TV/media and lawful fallback | M08 | A17 |
| EXT-11 | Independent watchdog, protected recovery, rollback | M01/M10 | A20, A21, A23 |
| EXT-12 | Replaceable standards-based modules and source provenance | M00/M10 | A25, A27 |
| EXT-13 | Real 4 GB resource governor, one heavy worker | M01/M11 | A22, A26 |
| EXT-14 | Native Windows desktop, no browser prerequisite | M03 | A01, A24 |
| EXT-15 | Owner voice, Hinglish/Urdu, no silent fallback | M03 | A05, A06, A28 |
| EXT-16 | Real authorization and actual outcome verification | M01–M11 | A09–A24 |
| EXT-17 | Original identity, no competing assistant | M00–M11 | A01, A02 |
| EXT-18 | Privacy, consent and revoke for location/camera/phone | M07/M09 | A15, A18, A19 |

Evidence fields: source commit, implementation path, test path, test result/exit status, hardware status, measured performance, cost/license record, actual receipt/artifact (redacted), reviewer and blocker. Each extension initially PLANNED. Preserve IDs, never overwrite evidence or treat a mock as a live operation. Map PRD acceptance A01–A28 to concrete tests before release.
