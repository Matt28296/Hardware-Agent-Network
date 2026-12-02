# Status

- **Phase:** 2 (Architecture), started 2026-12-02. Phase 1 closed: requirements v1.0 baselined after REV-002 PASS WITH ACTIONS, under Matthew's advance sign-off.
- **Updated:** 2026-12-02

## Done

- Agent team created: 20 agents (see `README.md` and `CLAUDE.md`).
- Project brief drafted with reference devices, early risks and open questions.
- Static and load checks passed on Claude Code 2.1.333: all 20 agents load, tool lists and permission rules apply.
- Requirements interview completed: `docs/requirements-interview.md`.
- Published: https://github.com/Matt28296/Hardware-Agent-Network (public).
- Codename chosen: **Hardline**.
- Trademark screen (`docs/compliance/codename-hardline.md`): LOW risk as a codename, HIGH risk as a product brand (live US mark HARDLINE, Reg. 6249645, covers handheld devices and chatbot software). Hardline stays a codename only; the README says so.
- First live agent run: compliance-engineer completed WP-001 by the charter (one owned file, cited sources, hand-off block).
- Requirements draft v0.1 (WP-002): `docs/requirements.md`. Three tiers on one core platform (T1 Tools, T2 Partner, T3 Full), 184 requirements with per-tier priority and verification method, cost ranges in CAD per tier and per phase, and 7 baseline questions. Recommended first build: T1, built as the core board. Not baselined.

- Concept renders of the T1 (finished device, six views, parts, exploded view, assembly steps) and a T1/T2/T3 lineup: `design/concepts/t1-concept/`. A concept for discussion, not a design baseline.

- REV-001 (design-review-board), `docs/reviews/REV-001-requirements.md`: **FAIL, not ready to baseline**. 1 Blocker, 12 Major, 16 Minor, 6 Notes; every fix is a document edit or a compliance task, none needs a redesign. Blocker F01: nobody has confirmed whether Matthew may make, own and transmit with a Flipper-type device in Canada (Criminal Code s.333.2; Radiocommunication Act s.4(5) and s.5.01(1), under which the Minister may ban specified devices by order). Both provisions re-checked by the main session on the Justice Laws website. A search found no order under s.5.01(1); that is not proof that none exists.

- WP-014 legal-status memo (compliance-engineer), `docs/compliance/WP-014-legal-status-canada.md`, updated the same day with checks V1 to V3 that the main session opened: **F01 cleared with conditions (C1 to C6).** On the statutes read, designing, building, owning and using the device on things Matthew owns is lawful, and nothing found bars publishing. No order under Radiocommunication Act s.5.01(1) was found by four routes (evidence of absence, not proof; residual check V1b on the day any RF purchase is approved). The 2026-11-01 amendment is the repeal of s.12 (ticket offences); s.4, s.5.01 and s.10 are unchanged since 2024-06-20. Buying RF ICs, modules and dev kits moves to "allowed with conditions"; over-the-air transmission from uncertified radios stays on hold (F02, V4 to V6). New risk: the s.4(4) jammer definition could reach a continuous-carrier test mode. Recommends rewriting REQ-404 to bar functions rather than bands, tightening D2, and seven points for a lawyer.

- WP-015 T1 should-cost BOM (electrical-lead), `bom/t1-should-cost.csv` and `.md`: 39 lines, a candidate part and price on every line. CAD 195 per unit for a 5-unit build (inside CAD 100–220, near the top; about 216–230 with shipping and duty) and CAD 461 for a one-off, because minimum PCB, assembly and flex runs fall on one unit. Only 43% of the value is verified from pages opened and 14% has two sources (target 80%). Sourcing risks: STM32WB55 out of stock at Digi-Key until 2027-06 (52-week lead); ST25R3916B out until 2028 (LCSC holds 243 of the non-B part); the display has one source with 18 in stock; no certified 3-wire cell that fits the 46 mm bay was found. No Flipper design files reused (no licence found). Team finding: in this cloud session the specialist could not spawn workers, so the specialist → worker step is still unproven. A second pricing pass (sourcing-scout, `bom/sourcing/2026-12-01-t1-second-pass.md`) added second sources and JLCPCB's published assembly fees but changed no costed price; it found the ST25R3916B listed as not recommended for new designs at Mouser. The board and assembly lines (CAD 56 per unit) need JLCPCB's instant quote. Every line is on the T1 parts tab of the cost workbook.

- **Baseline decisions, 2026-12-02.** Matthew accepted every recommended option for Q1 to Q8 ("Please proceed"): three tiers on one core platform; T1 core board first, with the Navi on a tethered dev kit; a Proto-A envelope of CAD 2,500 (REV-001 F13 puts Proto-A at about 2,400–4,300 with PR-001's tools, so the program-manager reconciles and any overrun comes back to him; every purchase still needs his approval); Canada only for prototypes; colour display with an animated, scripted Navi on T1; chip slot plus tap; T3 with 1080p60 video as Must and 4K60, touchpad and headset jack as Should; NFC-only chips first, with contacts reserved in the slot. He also asked for the agents to carry the design through hardware and firmware, and gave his Phase 1 sign-off in advance, conditional on REV-002 passing.

- **Phase 2 deliverables, 2026-12-02:**
  - WP-004 (program-manager): `docs/plan.md` (phases, gates, work-package register; numbers issue from WP-024), `docs/risks.md` (25 risks, 5 red: STM32WB55 and ST25R3916B stock, the cell, no over-the-air NFC tests before V4 and V6, and more than one new risk carried into EVT), budget update, and `docs/purchasing/PR-002-proto-a-dev-kits.md` (PENDING). Proto-A with PR-001 and PR-002 as written is CAD 2,437–3,801, over the 2,500 envelope; Plan B (bench supply, VNA and SDR deferred to EVT) is CAD 1,197–2,072 and fits. About two thirds of Plan B's value is ESTIMATE.
  - WP-007 (embedded-linux-engineer): `docs/linux/platform-survey.md`. Tethered Navi dev kit: Radxa ROCK 4D 8 GB (EUR 74.50 at one shop, out of stock; re-check before approval). The T3 price-anchor module does not bring out T3's I/O on its own (F31). Root can change the Wi-Fi region on stock Linux and no fix is proven (F50), so REQ-419(c) needs rewording or a radio co-processor (WP-018).
  - WP-008 (rf-engineer): `docs/hardware/rf-plan.md`, architecture only. 868 MHz receive-only; one CC1101 may not cover all three bands well; the 32nd harmonic of 13.56 MHz lands at 433.92 MHz; a printed 125 kHz coil has low Q, so a wound coil and a ferrite of at least 34 × 34 mm are proposed; a conducted-test setup with a proposed leakage threshold. TI and ST datasheet pages were blocked, so several values are ASSUMPTION.
  - WP-011 (security-engineer): `docs/security/` tool specs, fixed-code classification (allow-list empty until evidence packs are signed), threat model, negative tests NT-001 to NT-154.
  - WP-012 (test-engineer): verification matrix for all 229 requirements, 60 Table 8.4a cases, Proto-A bring-up plan, `test/tools/` scripts.
  - WP-021 (compliance-engineer): names screen (Navi, NetNavi, Battle Chip and PET are HIGH risk as product names; "chip" and "link chip" LOW; official registers unreachable) and the licence register (GPL-3.0 firmware would conflict with firmware region locks if a unit were ever given or sold; a lawyer's question).
  - WP-022 (edge-ai-engineer): `docs/navi/` behaviour spec, eval-suite design and the T1 scripted companion's state machine.
  - Concept renders relabelled: product-facing labels say "chip" (REQ-421).
  - WP-019 (electrical-lead): `docs/hardware/block-diagram.md`, `docs/hardware/part-selection-t1.md` (proposed ADR-T1-01 to 05), `docs/interfaces/t1-buses.md`. The T1 MCU becomes the radio-free STM32U585ZIT6, which removes the uncertified Bluetooth radio (F48) and the STM32WB55 stock problem; the NFC chip is the ST25R3916B in the active AQET package; the display basis is the Orient AFR240320A0-2.0INTM. BOM: 44 lines, CAD 218.19 per unit for a 5-unit build (CAD 1.81 under the CAD 220 top) and CAD 487 one-off, 29% of the value verified.
  - WP-005 (power-engineer): `docs/hardware/power-architecture.md` and `power-budget.md`, checked by `tools/power_budget.py`. Recommended cell: Varta LPP 523450 S PCM W (1,320–1,400 mAh, 10 k NTC, IEC 62133 and UN 38.3 in its datasheet), which needs a 54 × 36.5 × 8.5 mm bay. Battery life about 230 days in standby and 14.3 h in active use against 8 h; charge 2.0–2.4 h. The 125 kHz front end needs a 5 V rail; one radio transmits at a time (an RF arbiter) to stay under the cell's 2 A protection limit.
  - WP-020 (firmware-engineer): `docs/firmware/` architecture (TrustZone split, one policy path for Table 8.4a, MCU-drawn confirm prompt, default-deny TX table, update and recovery design), chip format v1, and `firmware/mcu/lib/chipfmt` with host tests that pass (4,492 checks under sanitizers and fuzzing, re-run by the lead session). Recommends writing the firmware fresh rather than reusing Flipper code (O-6).
  - WP-027 (ui-engineer): `docs/ui/` LVGL 9 plus a small secure renderer for the confirm layer; the panel limits full-screen redraw to about 12 fps, so the companion area is 120 × 120 at 20 fps.
  - WP-023 (chief-architect): requirements 1.0.1, REV-002's actions applied (231 requirements; new open decision O-8 on the charter's repo layout for private RF work).
  - WP-009 (industrial-designer): `design/t1/` form concepts A (portrait, recommended), B (ambidextrous, 4 mm longer) and C (landscape, rejected), controls and ergonomics, UX flows for every chip kind and the confirm gate, and the screen visual spec.
  - WP-010 (mechanical-engineer): `mechanical/t1/` parametric build123d enclosure, 13 printed parts, each valid, watertight and support-free; STEP, STL and 3MF exports; body 50 × 110 × 23.15 mm and about 109 g, inside REQ-351. Board outline 45 × 105 mm (DXF). Open: the board area may not close, GPIO socket versus display height, microSD versus switch overlap, slot detent and contacts not yet designed, cell thickness unread.
- Two server restarts stopped agents partway; each was resumed from its transcript.
- **Architecture package (WP-018) and its review, 2026-12-02.** `docs/architecture.md` with ADR-0003 to ADR-0018 (Proposed). REV-003 (design-review-board, `docs/reviews/REV-003-architecture.md`): **FAIL**, 0 Blocker, 6 Major, 10 Minor, 8 Notes; no Major needed a new architecture. Fix round the same night:
  - Cell data corrected to 1,000 mAh and 1,000 mA charge (four agreeing sources, not yet confirmed in writing by Varta); charge-current limit resistor 750 Ω (worst case 0.873 A).
  - Discharge temperature sampled over the whole range in firmware; a 3- to 5-part hardware cut-off is added only if EVT fault-injection cases fail (X-06).
  - The IR LED joins the one-radio-at-a-time rule; REQ-321 reworded as enforceable rules (requirements 1.0.3).
  - Header and slot lines isolated by two bus switches while the device is off (+CAD 3.58 per unit, O-9b).
  - A lawful measurement route for the antennas: Tier 0 (LCR meter, conducted checks, passive coupon under a certified reader) now; VNA work only inside a shielded box under WP-014's interim ruling (O-14); tag reads wait for ISED.
  - BOM re-based: 52 lines, CAD 244.65 per unit for a 5-unit build (over the CAD 220 range top, under REQ-010's CAD 264 trigger; O-13) and CAD 540 one-off; 36% of the value verified.
  - Active-use battery life re-based to about 9.2 h (7.4 h at full backlight) against the 8 h target; charge about 3.1 h worst case.
  - Proto-A: Plan B plus the Tier 0 kit is CAD 1,991–3,603 landed against the CAD 2,500 envelope (PR-002 Parts A to E, PENDING).
  - REV-003a (delta review): **FAIL**, 0 Blocker, 1 Major, 8 Minor, 7 Notes. All six REV-003 Majors closed; the new Major: the isolation switches sat on the always-on rail and cut standby to 6 to 12 days.
- **REV-003a fix round, 2026-12-02:**
  - Isolation switches moved to a gated 3V3_ISO rail that is off in standby (ADR-0006 revision 3): standby 141.5 days worst case; +CAD 3.98 a unit and two MCU pins (105 used, 8 spare).
  - The cell's first real price: CAD 38.79 (Farnell), up from a CAD 16.26 placeholder. BOM 53 lines, CAD 267.58 a unit for a 5-unit build and CAD 568.35 one-off; 47% of the value verified. That is CAD 3.58 over REQ-010's CAD 264 trigger, recorded in ADR-0019 (O-13). From CPC (2 in stock; shipping to Canada unconfirmed) it would be about CAD 251.
  - The cell has a 28-week lead at Farnell (about mid-June 2027, after the planned EVT order of about 2027-03-05), so the cell source is now a schedule risk (R-04).
  - PR-002 line A1 is the radio-free NUCLEO-U575ZI-Q (CAD 39.56, saving CAD 94.35); board facts in `docs/research/2026-12-02-nucleo-u575zi-q.md`. The board has no microSD socket, so the spike's FAT card needs a breakout.
  - Power budget re-run with the STM32U585, the 256 mW backlight and every always-on item: P1 141.5 days and P2 9.19 h worst case; worst-case charge current 0.898 A.
  - Plan, risks and budget aligned; forecast through T1 DVT about CAD 7,000 to 13,500.
  - Requirements 1.0.4: open decisions O-9b and O-13 restated; no requirement text changed.
- **Check V1b at the G2 gate (2026-12-02, main session, for compliance-engineer to log in the WP-014 memo):** no order under Radiocommunication Act s.5.01 found. The Canada Gazette Part II consolidated index to 2026-06-30 lists only Radiocommunication Act exemption orders and the section 12 commencement order (https://gazette.gc.ca/rp-pr/p2/2026/2026-06-30-c2/pdf/g2-160c2-eng.pdf, search extract). The indexes of the five Part II issues after 2026-09-21 (2026-09-23, 10-07, 10-21, 11-04 and 11-18, listed at https://gazette.gc.ca/rp-pr/p2/2026/index-eng.html) contain no instrument under the Radiocommunication Act. Not checked: ISED's own list of orders, a device list incorporated by reference (s.5.02), and the 2026-12-02 issue if published today.

- **Phase 1 gate, 2026-12-02.** REV-002 (design-review-board, `docs/reviews/REV-002-requirements-delta.md`): PASS WITH ACTIONS, 0 Blocker, 0 Major, 11 Minor (F36–F46), 6 Notes (F47–F52); all 35 REV-001 findings closed or assigned. Matthew's advance sign-off was conditional on REV-002 passing; with no Blocker or Major open, the lead session treated the condition as met and baselined v1.0. Matthew can say otherwise. O-2 stands at its default. Actions F36–F46 go into v1.0.1 (WP-023). Notable notes: F47, uncertified NFC, 125 kHz and Sub-GHz front-ends can't be used over the air on EVT boards until checks V4 and V6 close, which makes the ISED enquiry (O-5) time-critical; F48, the STM32WB55's built-in Bluetooth radio would be an uncertified transmitter on the T1 board; F52, O-7's default conflicts with the charter's repo layout for RF schematics and firmware.

- Requirements v1.0-rc1 (WP-016, chief-architect): 229 requirements (191 kept, 38 new); Matthew's Q1–Q8 answers folded in and recorded in `docs/decisions/ADR-0002-baseline-decisions.md`; all 35 REV-001 findings closed or assigned to a work package; WP-014's legal changes adopted (REQ-404 rewrite; REQ-417: no over-the-air transmission from uncertified radios, chip reading included, until a legal basis is recorded; REQ-418 receive features; REQ-420 conducted-only lab test mode). Work packages renumbered: WP-017 REV-002, WP-018 architecture, WP-019 T1 block diagram and parts, WP-020 MCU firmware architecture, WP-021 name and licence screen, WP-022 Navi behaviour spec. Proto-A through T1 DVT is now estimated at CAD 6,300–12,400.

- Chips expanded at Matthew's request (requirements §8.5): five kinds (tool, profile, ability, key, Navi link); routines of up to 16 steps; small signed data on the chip itself; key chips as a physical extra factor that can only add a requirement; a Navi link chip to move the Navi between devices; phone-readable labels; low-power detection; contacts reserved in the slot for active chips (Q8). Safety limits REQ-205 and REQ-210 unchanged. For REV-002.

- Concept fix pass against requirements draft v0.1: T1 now meets all 21 Musts that a model can show (added a ferrite sheet for the NFC coil, REQ-353; battery ribs and foam pad, REQ-354; bus test points, REQ-551). T2 and T3 outline models gained push-to-talk (REQ-252), mic indicator (REQ-257), mic mute (REQ-453), and on T3 the nano-SIM tray (REQ-110), M.2 service cover (REQ-355), headset jack (REQ-260) and heatsink. T3 touchpad (REQ-261) not modelled, pending Q7. T1 mass estimate about 106 g against 150 g.

## In progress

- **Architecture gate (G2) ready for Matthew's sign-off.** REV-003b (WP-043, design-review-board, `docs/reviews/REV-003b-architecture-delta.md`): **PASS WITH ACTIONS**, 0 Blocker, 0 Major, 3 Minor, 3 Notes. Its three Minors are applied (ADR-0006 tests 1 to 8; the ICHG cap lowered to 896 mA in ADR-0013; the 3V3_ISO firmware, power and test work assigned to FU-01, FU-02, FU-05 and FU-06). All of ADR-0003 to ADR-0019 can be signed.
- Live smoke test (`docs/SMOKE_TEST.md`): the full architect → specialist → worker chain still needs a run in Matthew's Claude Code (in this cloud session specialists cannot spawn workers).

## Waiting on Matthew

The full list with recommendations and defaults is `docs/architecture.md` §9; requirements §10.2 holds O-1 to O-14. Needed for the G2 gate:
- Sign the architecture: ADR-0003 to ADR-0019 (REV-003b PASS WITH ACTIONS). ADR-0019 records the BOM over REQ-010's trigger and goes with O-13.
- Accept two G2 entry criteria as conditions (BOM verified to 80% before the EVT purchase request; WP-014 part 2 before PR-002 Part B, FU-03 part 2 and the first conducted RF test, while Parts D and E keep their own gates: REV-003a R3a-F02).
- Accept readings C-01 (20 fps for a 120 × 120 companion region) and C-02 (a picture within 300 ms from a dark screen).
- Accept check V1b as complete for G2 with its residuals.
- Accept the threat model's residual risks RU-1 to RU-10.
- Confirm D-09 (REV-002's PASS WITH ACTIONS met the advance sign-off condition) and O-2.

Time-critical:
- **O-5: send the ISED letter** (`docs/compliance/ISED-enquiry-draft.md`): it decides when the radios can be tested over the air.
- **Proto-A purchases:** choose the plan and approve PR-001 and PR-002 Parts A and D by about 2026-12-16.

Before EVT schematic work: O-7 and O-8 (private repository for RF schematics, layout and firmware), O-9a and O-9b (header drive and isolation), O-12 (cold limit), O-13 (BOM over the range), concept A, B or C.

Other open items: O-1, O-3, O-4, O-6 (write firmware fresh: recommended), O-11, O-14, the lost-signing-key remedy, the Navi dev kit, WP-011's tool-scope items D-A to D-D, the companion's name and look, the cloud AI provider, and trademark checks in a browser.

## Blockers

- None.

## Next

1. Matthew signs G2 (the list under "Waiting on Matthew"). Then Phase 3 (Proto-A) starts.
2. Matthew: the G2 decisions (architecture §9 items 1, 2, 8, 9 and 14; O-2; D-09); the ISED letter (O-5); the Proto-A plan and PR-001 and PR-002 Parts A and D by about 2026-12-16.
3. WP-025 (FU-02): T1 BOM verified to 80% before the EVT purchase request, on one pricing basis (REV-003b R3b-F04). JLCPCB's instant quotes need a browser session. The cell is now a schedule item: Farnell quotes a 28-week lead (about mid-June 2027, after the planned EVT order of about 2027-03-05); sourcing-scout checks CPC's route to Canada and asks Varta or Novapart for a quote.
4. PR-002 Part A before it goes to Matthew: add a microSD breakout for the NUCLEO-U575ZI-Q (it has no socket) and confirm the X-NUCLEO-NFC08A1 fit (program-manager, electrical-lead).
5. WP-036 (FU-08): WP-014 part 2 (TX limits table) and rulings A0 and B. A0 gates PR-002 Part D.
6. After G2: the Phase 3 (Proto-A) follow-ups WP-029 to WP-041. The board-area study FU-04 (WP-032) is the highest schedule risk (R-27).
7. Before any public launch or sale: pick a real brand name with professional trademark clearance, and re-run the CIPO, USPTO and EUIPO checks from a browser.
