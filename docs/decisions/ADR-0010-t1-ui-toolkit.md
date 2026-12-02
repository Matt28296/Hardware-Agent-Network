# ADR-0010: T1 UI toolkit is LVGL 9 in the non-secure world plus a small secure renderer

- Status: Proposed, for the architecture gate
- Date: 2026-12-02
- Decider: Matthew at the architecture gate (G2), on chief-architect's recommendation. Prepared by ui-engineer as ADR-UI-01 (WP-027)
- Reversible: costly after screens are written (every screen, string table and asset format follows the toolkit); option B is the named fallback

## Context

T1 has a 240 x 320 ST7789V panel on SPI (ADR-0005), no full framebuffer, a secure/non-secure firmware split (ADR-0008) and an open-source release goal (REQ-511). Every screen, string table and asset format follows from the toolkit, so the choice is hard to reverse.

## Options considered

| Option | Pros | Cons | Cost and risk |
|---|---|---|---|
| **A. LVGL 9.x, partial-render mode, for everything non-secure (chosen)** | Widgets, D-pad focus groups, text entry and a host simulator we do not write; runs into small strips; requirement page: flash above 64 kB minimum and 180 kB recommended, heap above 48 KB recommended | Licence MIT (LICENCE.txt, read by design-review-board, REV-003 R3-F21); fit inside a non-secure Zephyr image unproven | Phase 3 spike |
| B. Custom renderer for everything | Smallest; ours | 4 to 8 weeks of widget work [A] for a first-time builder | Used only for the MCU-owned layers |
| C. TouchGFX | Small, polished | ST licence SLA0048: ST devices only (clause 4) and no combination with open-source-licensed code (clause 5): conflicts with REQ-511 and a Zephyr base | Rejected |
| D. Commercial MCU GUI | Mature | Paid or restricted, not evaluated | Not better than A on REQ-511 |

## Decision

LVGL 9.x for all non-secure screens, the companion view and apps. A small custom renderer (text, rectangles, 4 bpp icons, about 12 KB with its own 6 x 12 and 8 x 16 fonts) inside the secure compositor for the system bar, confirm prompt, fault, recovery, shutdown and lab screens (ADR-0011). Three original bitmap fonts (no third-party font licence). String tables with stable IDs and term tokens; a release build fails while any used token is not cleared by WP-021 and the brand step (REQ-421).

## Consequences

- Budgets [A]: non-secure flash 224 KB of 672 KB, secure flash 12 KB, non-secure RAM 67.5 KB (beyond the 15 KB of strips firmware already counts), secure RAM 7.5 KB.
- SPI1 at most 15 MHz (panel write cycle 66 ns) needs a 60 MHz SPI kernel clock (ASSUMPTION); 10 MHz at bring-up. The 120 x 120 companion region takes 15.6 ms of a 50 ms frame at 15 MHz and 23.3 ms at 10 MHz; full screen is 82 ms (12 fps), so nothing animates full screen.
- Phase 3 spike pass criteria: toolkit plus a hello screen within 150 KB of flash; Home within 48 KB of heap; a 120 x 120 region at 20 fps at 10 MHz with bus duty under 60%; input response at most 50 ms with the companion animating; no visible tear at arm's length. Fallback if it fails: option B for all screens, costing weeks but not the architecture.
- LVGL's version is pinned (REQ-507) and its licence recorded in the licence register (compliance-engineer).

## Sources

`docs/ui/ui-architecture.md` §1 to §3, §6, §9, §10, §12 and §15.1 (citing the LVGL requirements page https://lvgl.io/docs/open/introduction/requirements.mdx, the TouchGFX licence https://www.st.com/resource/en/additional_license_terms/additional-license-terms-x-cube-touchgfx.html and the ST7789V datasheet v1.3, opened 2026-12-02); `software/ui/tools/ui_budget.py` (re-run 2026-12-02, all checks pass). Not re-opened for this ADR.

## Revisions

- 2026-12-02, revision 2 (WP-018 r2; REV-003 R3-F17, F21): LVGL's MIT licence confirmed from REV-003's reading; reversibility stated.
