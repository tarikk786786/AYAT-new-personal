# Single-backend, same-frontend integration contract

Supersedes any prior instruction to create a new Qt shell or new standalone Python backend.
Use the actual Mark-LVIII application as AYAT's one runtime. Keep the native frontend and backend in the same root and edit them in place. Do not run the old scaffold alongside it. The user wants the existing UI adapted, not a second design rebuilt from scratch.

## Source import
Read MARK_MIGRATION.md first. After the pinned baseline is tested locally and licensing reviewed, run from the clean migration branch:
    python scripts/integrate_mark_root.py
Review additions. Only after documenting real baseline results and noncommercial-use acknowledgement:
    python scripts/integrate_mark_root.py --apply --accept-noncommercial --baseline-verified
The helper imports tracked files, including binary models/assets, from the exact already-fetched upstream Git object. It preserves LICENSE, maps upstream readme.md and AGENTS.md to docs/upstream/ to avoid Windows case collisions, refuses overwrites, does not execute code or commit, and leaves old scaffold files for review. It does not complete feature integration. Do not claim the flags are test evidence. Before import ensure user changes on main are reviewed: main has advanced since the migration branch was created; selectively port any genuinely useful changes rather than overwriting migration instructions.

## Modify in place
| Existing part | Required edit |
|---|---|
| main.py / existing live session | Keep actual listening, speaking, tool routing, cancellation and session ownership. Add AYAT identity and central policy at real dispatch seams. |
| ui.py, gui/window.py, gui/theme.py, gui/hud.py, gui/reactor.py | Keep same window, layout, settings, buttons, overlays, animations, native Qt and signals. Rebrand visible text and original theme purple; add required panels to existing window, not a new application. Keep Mark attribution in notices/about. |
| providers/ and core/gemini.py | Add OmniRoute via provider contract; preserve working native live session subject to zero-cost policy; test offline and real female voice fallback. |
| core/tasks/ and core/routines/ | Extend existing task/schedule authority with LangGraph and optional complex workers; do not launch a competing brain. |
| memory/ | Add canonical SQLite/FTS5 memory behind existing manager, migrate consented data with backup; preserve config and credentials. |
| core/action_loader.py, core/plugin_loader.py, actions/, plugins/ | Preserve existing ABI and operations; add reviewed MCP and skill adapters, safe registration, permissions and actual result verification. |
| dashboard/ | Extend existing optional remote surface for paired phone, notifications and permitted calls. Do not launch another desktop shell. |
| Existing media, weather, computer actions | Extend in place with real local/world awareness, smart-home/TV control and authorized free media. |
| Recovery and evolution | Add minimal watchdog, OODA, isolated candidate builds, tested rollback; no second assistant. |

Keep original Qt threading rules: one QApplication, main thread widgets, worker tasks return through existing thread-safe signals. Preserve all original requirements; disable any existing unsafe, unlicensed, paid or unsupported behavior with honest status and approved fallback. Do not blindly import paid Academy plugins. Keep zero additional cost and actual 4 GB resource budget.

## Cutover
1. Inspect actual upstream startup, provider and dependency contracts. Lock appropriate environment, do not run upstream installer automatically. Inspect pyproject/uv lock from old scaffold; replace with reviewed Mark-based dependencies only after tests.
2. Ensure one launch path (main.py) and one GUI (ui.py/gui/). The old run_ayat.bat must not start the mock src/ayat CLI; replace with tested native launch command, not before real environment exists.
3. Map each old src/ayat module and tests to actual Mark capability. Port useful code selectively, replace mock tests with functional ones, retire unused scaffold from active source/packaging after verified parity. Original history remains recoverable. No nested clones or permanent second worktree runtime.
4. Test before and after each edit: real voice both languages, interruption, wake, reconnect, existing UI controls, actual tool effects, persistence, permission/cost gates, resources and recovery. Reject any regression and restore last-known-good. Do not merge draft to main or publish derivative until license review and actual tests pass.

All 92 original and 18 extended requirements remain mandatory. Do not mark verified until actual acceptance evidence exists.

## Mandatory branding
Apply docs/BRANDING.md and configs/ayat_brand.json in place across desktop, persona, mobile and packaging. Use AYAT — Made by Tarik / Super Genius Edition and the approved creator panel; preserve original attribution and working behavior. Do not use global blind renames.
