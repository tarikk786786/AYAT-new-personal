# Engineering tool and skill selection

## Separate development and runtime
These are build-time candidates for Claude, not a shopping list of packages to install. Verify exact repository, current license, commit, install docs, installed Claude version and whether any API requires payment. Prefer built-in tools and project-scoped skills. Do not install unknown plugins globally. No automatic install from web output. A free/open-source tool may call a paid service; use offline functions or verified free endpoints. Claude itself is not a guaranteed free service and is not required by the shipped AYAT.

Official instructions: https://code.claude.com/docs/en/overview ; https://code.claude.com/docs/en/skills ; https://code.claude.com/docs/en/sub-agents ; https://code.claude.com/docs/en/hooks ; https://code.claude.com/docs/en/mcp ; https://code.claude.com/docs/en/settings . Read the current documentation and installed CLI help rather than assuming slash commands or tool names.

## Selected external skill packs
| Priority | Candidate and source | Use when | Do not use for |
|---|---|---|---|
| 1 | https://github.com/obra/superpowers | planning, systematic debugging, test-driven development, code review, evidence before completion | bypassing requirements or forcing workflow overhead for tiny edits |
| 2 | https://github.com/github/spec-kit | constitution, specification, technical plan, task decomposition, traceability | generating a second project or replacing PRD |
| 3 | https://github.com/anthropics/skills/tree/main/skills/skill-creator | design/evaluate Claude development skills and AYAT skill format examples | executing unreviewed generated code |
| 4 | https://github.com/anthropics/skills | selected document and design skills; per-skill license review | importing the entire collection or assuming all licenses identical |
| 5 | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | visual hierarchy, typography, accessibility, interaction requirements | adding a web frontend or shadcn to native Qt |
| 6 | https://github.com/anthropics/claude-plugins-official | selected code review/security/feature development plugins after checking manifests and permissions | automatic installation of every plugin |
| 7 | https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering | context limits, memory retrieval, evaluation | permanent extra agent brain |
| 8 | https://github.com/agentskills/agentskills | portable SKILL.md conventions | treating an instruction skill as a sandbox |
| 9 | https://github.com/vercel-labs/skills | discover specific skill candidates | running latest unpinned external scripts |
| 10 | https://github.com/benchflow-ai/skillsbench and https://github.com/alibaba/skill-up | design actual task-level evaluation | huge research benchmark installs on 4GB machine |
| 11 | https://github.com/sickn33/agentic-awesome-skills | search for a missing specialist skill | bulk installing thousands of skills |

For each selected skill: record URL/revision/license, read SKILL.md and scripts, assess permissions/network/execution, install only project-scoped reviewed contents following its official instructions, verify activation in Claude, run a small known fixture and record outcome. If unsupported or charged, use the corresponding local AYAT development skill. Do not automatically execute a skill discovered by web content.

## Tools and MCP — task-specific, optional
| Job | Primary | Alternative / boundary |
|---|---|---|
| Repository navigation | git, ripgrep, Claude Read/Grep/Glob if present | Python pathlib and Select-String |
| GitHub source/PR | https://github.com/cli/cli | https://github.com/github/github-mcp-server only scoped authorized access |
| Current library docs | official docs and source | https://github.com/upstash/context7 MCP if free/authorized |
| Repo architecture | git tree, AST/import graph, https://github.com/tree-sitter/tree-sitter | https://github.com/Instagram/LibCST |
| Python environments | https://github.com/astral-sh/uv | stdlib venv with pinned requirements if needed |
| Formatting/lint | https://github.com/astral-sh/ruff | targeted lint and review |
| Type validation | https://github.com/python/mypy or https://github.com/microsoft/pyright (select one) | Pydantic contract tests |
| Tests | https://github.com/pytest-dev/pytest | unittest |
| Async tests | https://github.com/pytest-dev/pytest-asyncio | deterministic asyncio fixtures |
| Edge cases | https://github.com/HypothesisWorks/hypothesis | table-driven tests |
| HTTP fixtures | https://github.com/lundberg/respx | localhost mock server, labeled fixture |
| Coverage | https://github.com/nedbat/coveragepy | explicit critical-path tests |
| Native Qt GUI tests | https://github.com/pytest-dev/pytest-qt | Qt Test, actual manual screen inspection |
| Browser/PWA tests | https://github.com/microsoft/playwright | https://github.com/microsoft/playwright-mcp optional; do not use browser tests to certify native Qt |
| Browser devtools | https://github.com/ChromeDevTools/chrome-devtools-mcp | only PWA/browser diagnostics |
| Windows desktop UIA | https://github.com/pywinauto/pywinauto | native UIA, screenshots with consent |
| Desktop screenshots | https://github.com/BoboTiG/python-mss | user-provided screenshot; no automatic personal screen capture |
| Audio analysis | sounddevice, waveform/latency measurement, FFmpeg | actual loopback/mic tests; fixtures alone insufficient |
| Profiling | https://github.com/giampaolo/psutil, cProfile, tracemalloc | Windows performance counters/Process Explorer |
| Memory/SQL | sqlite3 integrity_check, migrations, query plan | read-only backup database |
| Model testing | approved gateway + actual known prompt suite | deterministic offline fixtures, no paid benchmark |
| Secret scanning | https://github.com/gitleaks/gitleaks | redacted Git diff review |
| Python CVEs | https://github.com/pypa/pip-audit | approved advisory sources; unknown risk documented |
| Static security | https://github.com/semgrep/semgrep | https://github.com/PyCQA/bandit local rules; no paid service |
| SBOM | https://github.com/CycloneDX/cyclonedx-python | dependency/license inventory |
| Dependency updates | https://github.com/renovatebot/renovate | reviewed manual lock updates, never auto-merge |
| Skill/MCP validation | official MCP SDK; https://github.com/modelcontextprotocol/inspector | local protocol tests, least privilege |
| Untrusted skill scanning | https://github.com/cisco-ai-defense/skill-scanner | manual/source audit; not security isolation |
| Sandbox | restricted WASM via Extism/Wasmtime | real configured isolated host; block if absent |
| Software generation | Claude's local edit/test capabilities | optional Aider or OpenHands SDK with approved free model, no mandatory runtime |
| Packaging | https://github.com/pyinstaller/pyinstaller | NSIS/Inno Setup review, no paid signing requirement |
| Backup | SQLite backup API, https://github.com/restic/restic | versioned local verified snapshots |
| CI | GitHub Actions Windows runner within verified allowance | local Windows tests if quota exhausted |
| Documentation | Markdown, generated typed OpenAPI | optional MkDocs; not runtime |

Use GitHub MCP only if gh/connector available and with least scope. Do not add a general filesystem MCP when Claude's own scoped workspace tools suffice. Do not disable permission prompts. Configure MCP with project-local or user-local approved settings, never commit tokens. Check server provenance, pinned version, actual init/list/call/disconnect, egress and cost before enabling. Optional documentation MCP may have quotas. Browser automation cannot solve CAPTCHA or bypass terms. Security scanning only on authorized targets.

## Development workflow and specialists
One lead Claude session owns edits to shared interfaces. Read-only researcher and reviewer subagents may work in parallel if supported; separate worktrees only for genuinely disjoint work with explicit integration ownership, and no edits to the same shared files. Worktree is not a sandbox. Specialist definitions are in .claude/agents; use scoped available tools, normal permissions, no background promise. All findings returned with source links, affected files, uncertainty and test plan. The lead verifies results.

Phase mapping: M00/M01 -> ayat-foundation, ayat-security-recovery; M02 -> ayat-brain; M03 -> ayat-voice, ayat-native-ui; M04 -> ayat-memory; M05/M06 -> ayat-capabilities; M07/M08/M09 -> ayat-connected-life; M10 -> ayat-evolution; all -> ayat-verify. For blocked tools, apply equivalent local process. External skills supplement project instructions, never override them.

## Guarded automation
Use Claude hooks only after confirming current hook schema in official docs. Suggested deterministic checks: warn on forbidden paths, require review for secrets/security changes, run fast lint/test for edited module, verify no model binaries in staged files. Do not configure auto-approval, global shell command permissions or a stop hook that forces endless continuation. Hooks are helper checks, not runtime security. Git review and tests are authoritative. If hooks are unsupported, execute same checks manually. Keep credentials out of config. Never run remote install commands piped to a shell.
