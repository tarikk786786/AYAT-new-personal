<<<<<<< HEAD
# AYAT Control and Customization Center

## Overview
The Control & Customization Center provides a unified, searchable interface with sliders, toggles, dropdowns, color pickers, device selectors, voice previews, provider configurations, and import/export capabilities covering all **125 specified controls** across 8 categories:

1. **Persona & Identity (15 controls):** Affectionate Hinglish/Urdu companion personality, creator branding (Made by Tarik, Super Genius Edition), tone, wake phrase, and mode switching.
2. **Voice & Audio (20 controls):** Audio device routing, Faster-Whisper / Sherpa-ONNX STT, Piper / system TTS, Silero VAD, push-to-talk, and physical barge-in sensitivity.
3. **Intelligence & Models (20 controls):** OmniRoute gateway, free provider allowlist, model selection, token limits, temperature, and offline GGUF fallback.
4. **Memory & Knowledge (15 controls):** SQLite WAL FTS5 memory inspection, personal facts provenance, Obsidian Markdown vault paths, and privacy retention rules.
5. **Skills & MCP (15 controls):** Universal skill registry, capability sandbox limits, MCP server connections, and automatic skill creation approvals.
6. **Automation & Awareness (15 controls):** Windows UIA desktop control, Playwright browser safety, local Odisha/world situational feeds, and proactive watch intervals.
7. **Devices & Media (15 controls):** Smart home IoT adapters, Haier Android TV remote/Cast pairing, scenes, and legal free TV/media streaming sources.
8. **Security & Recovery (10 controls):** Zero-cost enforcement (INR 0 cap), L0–L3 permission authority, DPAPI credential store, watchdog thresholds, and backup/restore.

All settings are managed via the authoritative configuration manager and persisted securely without separate database conflicts.
||||||| f14e705
=======
# AYAT — complete native control and customization center
Status: specification, not connected controls. Catalog: ../configs/settings_catalog.json (125 proposed controls, 10 sections). All 92 original and 18 extended requirements remain in scope. Read PERSONA.md, BRANDING.md, SAME_APP_INTEGRATION.md and PRD.md. Do not create another app or settings database.

## UX
Extend existing Mark-LVIII settings UI (gui/window.py, gui/providers_panel.py, gui/widgets.py, gui/theme.py and ui.py) after baseline import/tests. Add one settings drawer/page navigation with searchable controls, category tabs, keyboard access, tooltips, actual disabled reason, reset per category, export/import of nonsecret preferences, and live preview only for reversible visual/tone settings. Preserve existing controls; inventory any not listed and map them as well. Use existing Qt main-thread signals and worker contracts. No new QApplication, browser desktop, fake status, decorative slider, or duplicated backend. Native English UI, Roman conversation, AYAT purple/black, Made by Tarik, low-power and 55-inch TV scaling.

## Personality lab
The owner's ten requested sliders are included at the exact initial values: affection 80, care 95, understanding 95, intelligence preference 100, respect/formality 100, playfulness 50, expressiveness 70, patience 95, proactive assistance 50, professionalism 90. These are preferences, not IQ/emotion/capability scores. The intelligence slider changes permitted reasoning effort, not model capability. Respect and safety remain mandatory. Higher affection/initiative never implies consent, exclusivity, surveillance or additional permissions. Use existing persona defaults as the canonical inputs for overlapping fields; add missing preferences to the existing config schema once. No competing personality runtime. The user can choose affectionate companion, friendly, focused, professional or quiet mode; preview actual voice, set preferred name/pet names, greetings and opt-in check-ins; retain boundaries and corrections. See PERSONA.md.

## Settings architecture
1. Use one existing config authority and typed versioned schemas. Treat catalog as UI metadata, not a second writable settings file. Reconcile defaults with persona and brand; persisted validated user overrides survive updates. Mandatory privacy, authorization, cost and resource constraints cannot be changed from style sliders.
2. Each control must be linked to actual current config/operation and observable effect. Store mapping: ID, widget/signal, typed input bounds, config key or command, effective value, policy, runtime adapter, apply mode, failure result, test and evidence. Include existing upstream controls, not only new catalog. Show read-only real telemetry separately; no simulated success.
3. Reversible preferences can apply on change (debounce sliders); serialize safe writes atomically; show saved only on actual commit. Expensive provider/device changes use explicit Apply, reconnect only the affected adapter, test and roll back on failure. Never interrupt active conversation unexpectedly; defer restart-required changes and confirm. Permission-sensitive controls use explicit opt-in and immediate revoke; destructive actions require preview, exact approval and backup. On error restore prior value, report reason, don't pretend selected value is effective. Provider unsupported options display unavailable.
4. Store secrets only through existing credential protection, never in JSON exports, screenshots or logs. Export nonsecret preferences only, schema/version validation and conflict preview before import. Keep per-category reset, undo where possible, backup for migration. Do not wipe memory on reset.
5. Discover actual devices/providers/skills/models dynamically. Never use fake device list, fixed healthy status, untested voice, or placeholder model. Policy and cost gate before call. Hardware-specific control is blocked until actual feature supported. No paid model selection, no disabling cost or permission engine. Keep wake word off until genuine model and consent. Camera/screen/remote/location/calling default off. No new resident heavyweight process for settings or expression.
6. Use native Qt signal/slot ownership; no widgets from workers. Use the existing event stream for actual microphone level, speech state, progress, device readback, quota and health. No UI freeze or uncontrolled thread spawn.
7. Implement on-demand UI sections, settings search/filter, restore defaults and profiles (personal, work, focus, quiet, cinema, low-power) as scoped preference overlays; do not reset permission, cost or privacy settings on profile switch. Provide preview, apply, cancel and current effective state. Owner can customize all supported controls without modifying source.

## Verification
- Add CONTROL_TO_CAPABILITY_MATRIX.md with every actual existing and newly implemented control ID. Verify mapping to actual methods and effect (not a signal alone). Catalog count is planned only; reconcile missing controls, not an artificial ceiling.
- Use pytest for validation, bounds, migrations, atomic persist/restart, secret redaction, policy denial, reset and rollback; pytest-qt for actual signals and dialogs; pywinauto/FlaUI or available Windows UI automation for packaged EXE controls; physical tests for voice, wake, devices, TV and phone. Run actual test commands and retain redacted evidence. Verify original controls still work.
- Test slider extremes, rapid changes, invalid input, unsupported providers, lost audio device, revoked permission, offline mode, low RAM, app restart, update/migration, shortcut and tray, denied cost, quiet hours and emergency stop. Assert actual effect or truthful BLOCKED/HARDWARE_REQUIRED. Never count a configured field as a functioning capability.
- Make settings accessible at runtime and from the real AYAT.exe shortcut/tray; no separate settings application. Main stays protected until actual migration and license/release review.

## Sections
- Personality & companionship (20 planned controls): Existing persona/prompt composition and memory/config manager.
- Voice & audio (18 planned controls): main.py session; audio_devices, echo, wake_word, existing providers.
- Appearance & animation (15 planned controls): Existing gui/theme, gui/window, hud, reactor, avatar, Qt main-thread.
- Brain, providers & intelligence (11 planned controls): Existing providers/registry, core/gemini, task authority and OmniRoute adapter.
- Memory & privacy (8 planned controls): Existing memory manager, config, SQLite/FTS5 migration.
- Skills, MCP & tools (8 planned controls): Existing action_loader/plugin_loader, approved MCP and capability registry.
- Tasks, routines & awareness (12 planned controls): Existing tasks/routines, scheduler and approved source adapters.
- Camera, devices, TV & entertainment (10 planned controls): Existing camera/screen/media actions and paired device adapters.
- Phone & communication (7 planned controls): Existing optional dashboard, pairing, communication adapter.
- Windows, performance & recovery (16 planned controls): Native launcher, tray, resource governor, watchdog and backup.

Use relevant project skills and specialist reviewers. Update BUILD_STATE and requirement evidence. No implementation/verification is claimed by this document.
>>>>>>> 9bc73c073b8139e7b70a8b890c3901a59a22bb9e
