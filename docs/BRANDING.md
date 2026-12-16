# AYAT — complete product rebranding and creator identity

Authoritative branding contract for the same Mark-LVIII-based application. Read SAME_APP_INTEGRATION.md and MARK_MIGRATION.md first. The machine-readable source of approved brand defaults is ../configs/ayat_brand.json. These defaults are prepared but not yet wired into the upstream application.

## 1. Approved identity and creator panel
- Product: AYAT — Personal Intelligence
- Edition: Super Genius Edition
- Creator credit: Made by Tarik
- Name: Tarik Islam
- Creator title: Creator & Visionary of AYAT
- Profile label: Super Genius (owner-selected creative branding, not a verified qualification or IQ claim)
- Vision: A deeply personalized, intelligent, caring and continuously evolving personal assistant.
- Tagline: One intelligence. Endless possibilities.
- Brand: original futuristic purple/black, English UI, Roman Hinglish/Urdu conversation; natural female Indian/Pakistani voice.
- Public identity is AYAT. The adaptation is credited to Tarik; original upstream authorship remains attributed to FatihMakes. Never falsely claim Tarik authored the upstream code, or invent biography, credentials, contact details or achievements.
- About/Credits/License: "AYAT — Made by Tarik. Personal noncommercial adaptation based on Mark-LVIII by FatihMakes (CC BY-NC 4.0)." Keep original license, copyright, source/revision and asset/library notices. Review PyQt6 and combined distribution rights before public release.

## 2. Rebrand the actual existing frontend and backend
Keep the native Qt application, existing layout, panels, geometry, avatar, overlays, audio pipeline, task engine, settings and interaction patterns. Change visible identity and theme in place. Do not add a new QApplication, GUI framework, voice loop, runtime or independent assistant. Do not blindly replace every occurrence of Jarvis or Mark: internal symbols, protocols, compatibility keys, upstream notices and old data migration may depend on them.

| Surface / source seam | Required result |
|---|---|
| main.py, core/prompt.txt, core/language.py, core/speech_languages.py | AYAT speaks and introduces itself consistently; no inherited persona/creator claims; English UI, female Hinglish/Urdu, no silent male fallback. Preserve actual audio stream and tool dispatch. |
| ui.py, gui/window.py, gui/hud.py, gui/widgets.py, gui/overlays.py, gui/look.py | Existing desktop window shows AYAT name, subtitle, Made by Tarik; add creator/About details in existing settings, not a new windowed app. Maintain controls and actual telemetry. |
| gui/theme.py, gui/style.py, gui/reactor.py, core/avatar.py | Use approved purple palette through existing theme API. Preserve animation state, visemes, waveforms, accessibility and low-power modes. |
| locales/, core/i18n.py | Update user-facing localized brand strings; use English UI and Roman-script transcript defaults. |
| core/wake_word.py, provider/audio settings | Actual licensed keyword model for Hey Ayat; a string rename does not retrain wake word. Preserve push-to-talk and mark wake-word unavailable until tested. |
| dashboard/server.py, dashboard/static/ | AYAT mobile title, login, paired client, theme and creator credit; keep security, routes and session compatibility. |
| core/appidentity.py, core/paths.py, memory/config_manager.py, core/secretstore.py | AYAT app identity, data path, config namespace and credential migration with explicit consent, backup and rollback. Audit current platform identity before changing; don't break permissions, saved settings or device pairing. |
| actions/, providers/, core/tasks/, plugins/ | Visible user logs/status say AYAT. Keep existing tool IDs, ABI and provider/model identifiers stable unless migrated and tested. |
| setup.py, launchers, installer, packaging, tray, shortcut, taskbar, startup option | One AYAT.exe or tested native launcher, AYAT window/shortcut/icon and publisher/creator metadata; no mock CLI. Create original licensed icon and maintain opt-in startup. No new paid signing dependency. |
| README, help, docs, About | AYAT identity and creator profile, upstream attribution and license, real version/commit and supported capabilities. No fake "complete" claims. |

Use actual grep/source inspection to find remaining user-facing strings after the pinned source is imported; distinguish internal symbols and required attribution. Do not replace legal text or third-party names in credits. Do not use other people's branding assets as AYAT's original icon. Never expose secrets or personal runtime information in creator metadata.

## 3. Implementation and acceptance
1. Establish real upstream Windows startup, voice and UI baseline; capture screenshots with consent and actual test evidence.
2. Load approved brand defaults once through existing configuration manager (no second settings authority), map into UI and persona, preserve existing preferences.
3. Apply visible brand changes incrementally. Create original icon and splash within existing interface; keep any optional animation behind low-power settings.
4. Test every existing action, UI signal and audio path touched. Verify actual window title, About, tray, shortcut, mobile page, voice greeting, settings persistence and safe startup/shutdown. Test upgrade from original user data with dry-run, backup and restore; no destructive folder/key rename.
5. Verify only AYAT is the visible product name except explicit attribution/diagnostics. Keep exact legal attribution. Scan packaged metadata and actual screenshot. Test real wake phrase separately; no false success.
6. Record code path, test command/exit, physical evidence, cost/license and rollback in BUILD_STATE and traceability. Branding configuration alone is not evidence of applied rebranding. No merge to main until migration and acceptance are genuinely verified.

## 4. Sample creator panel copy
AYAT — Personal Intelligence
Super Genius Edition
Made by Tarik
Tarik Islam | Creator & Visionary of AYAT
One intelligence. Endless possibilities.

A personal AI assistant designed around Tarik's vision of intelligent companionship, real-world capability, lifelong learning and resilient independence.

Credits: Personal noncommercial adaptation of Mark-LVIII by FatihMakes. Original license and notices apply.
