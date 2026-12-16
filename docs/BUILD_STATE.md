# AYAT — migration status
Date: 2026-12-16. Source audit of main at 605418805856e5e0cc945abb6db2381c81841300. The former scaffold marked all milestones verified without required functional evidence. This branch changes the architectural decision, not the runtime. Mark-LVIII source baseline preparation and physical testing are pending. No milestone is VERIFIED.

| Gate | Status | Evidence / gap |
|---|---|---|
| M00 | IN_PROGRESS | Mark baseline preparation script and source map added; actual install/start/stop not verified |
| M01 | PLANNED | Existing lock, SQLite and policy primitives require real integration and threat tests |
| M02 | PLANNED | Replace mock routing with actual provider/graph integration |
| M03 | HARDWARE_REQUIRED | Preserve and test actual Mark audio and Qt baseline |
| M04 | PLANNED | Persistent memory migration and companion |
| M05 | PLANNED | Real registry, MCP and isolated capability factory |
| M06 | PLANNED | Actual authorized task effects |
| M07 | PLANNED | Real source feeds, no fabricated advisories |
| M08 | HARDWARE_REQUIRED | Compatible owned devices and legal media |
| M09 | HARDWARE_REQUIRED | Secure pairing and real call/invitation |
| M10 | PLANNED | Real diagnosis, repair, rollback |
| M11 | PLANNED | All requirements, actual Windows evidence and package |

Read MARK_MIGRATION.md. Preserve main and historical repositories. Source preparation is not a completed integration; no upstream source is imported by this commit.

Persona configuration and acceptance refinements PERS-01–10 added. They are not wired or verified in a running application; actual native UI, prompt, memory and physical audio acceptance remain pending.

Complete native settings catalog (125 proposed controls) and control center integration specification added. These are PLANNED UI metadata, not connected implementation or evidence. Verify actual imported Mark frontend and packaged application before marking any setting verified.
