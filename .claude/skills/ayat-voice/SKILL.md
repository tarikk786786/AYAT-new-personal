---
name: ayat-voice
description: Use for listening, speaking, wake word, mic recovery, barge-in or language quality.
---
# ayat-voice
Read CLAUDE.md, AGENTS.md, PRD.md and docs/IMPLEMENTATION_PLAYBOOK.md. Scope: M03; PRD 6.

Inspect audio device selection, controller and real generation IDs. Measure physical mic-to-speaker and interruption; preserve current working audio while improving one adapter. Test echo, silence, device unplug/reconnect, sleep, Bluetooth, code switching, female Urdu/Hinglish, mute and push-to-talk. Benchmark smallest compatible licensed STT/TTS. No silent male or English fallback. Separate fixture from real hardware; record P50/P95 and user voice evaluation.

Before completion: verify actual commands and evidence, update relevant requirements and BUILD_STATE, document cost/license/resource change, blockers and rollback. Use normal permissions. If a required tool is absent, use approved equivalent or mark blocked. Never fabricate success or change another repo.
