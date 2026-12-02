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

- **Phase 1 gate, 2026-12-02.** REV-002 (design-review-board, `docs/reviews/REV-002-requirements-delta.md`): PASS WITH ACTIONS, 0 Blocker, 0 Major, 11 Minor (F36–F46), 6 Notes (F47–F52); all 35 REV-001 findings closed or assigned. Matthew's advance sign-off was conditional on REV-002 passing; with no Blocker or Major open, the lead session treated the condition as met and baselined v1.0. Matthew can say otherwise. O-2 stands at its default. Actions F36–F46 go into v1.0.1 (WP-023). Notable notes: F47, uncertified NFC, 125 kHz and Sub-GHz front-ends can't be used over the air on EVT boards until checks V4 and V6 close, which makes the ISED enquiry (O-5) time-critical; F48, the STM32WB55's built-in Bluetooth radio would be an uncertified transmitter on the T1 board; F52, O-7's default conflicts with the charter's repo layout for RF schematics and firmware.

- Requirements v1.0-rc1 (WP-016, chief-architect): 229 requirements (191 kept, 38 new); Matthew's Q1–Q8 answers folded in and recorded in `docs/decisions/ADR-0002-baseline-decisions.md`; all 35 REV-001 findings closed or assigned to a work package; WP-014's legal changes adopted (REQ-404 rewrite; REQ-417: no over-the-air transmission from uncertified radios, chip reading included, until a legal basis is recorded; REQ-418 receive features; REQ-420 conducted-only lab test mode). Work packages renumbered: WP-017 REV-002, WP-018 architecture, WP-019 T1 block diagram and parts, WP-020 MCU firmware architecture, WP-021 name and licence screen, WP-022 Navi behaviour spec. Proto-A through T1 DVT is now estimated at CAD 6,300–12,400.

- Chips expanded at Matthew's request (requirements §8.5): five kinds (tool, profile, ability, key, Navi link); routines of up to 16 steps; small signed data on the chip itself; key chips as a physical extra factor that can only add a requirement; a Navi link chip to move the Navi between devices; phone-readable labels; low-power detection; contacts reserved in the slot for active chips (Q8). Safety limits REQ-205 and REQ-210 unchanged. For REV-002.

- Concept fix pass against requirements draft v0.1: T1 now meets all 21 Musts that a model can show (added a ferrite sheet for the NFC coil, REQ-353; battery ribs and foam pad, REQ-354; bus test points, REQ-551). T2 and T3 outline models gained push-to-talk (REQ-252), mic indicator (REQ-257), mic mute (REQ-453), and on T3 the nano-SIM tray (REQ-110), M.2 service cover (REQ-355), headset jack (REQ-260) and heatsink. T3 touchpad (REQ-261) not modelled, pending Q7. T1 mass estimate about 106 g against 150 g.

## In progress

- Phase 2 wave 1 (started 2026-12-02): WP-019 T1 block diagram, part selection and bus map (electrical-lead); WP-005 T1 power architecture and budget (power-engineer); WP-008 T1 RF plan, architecture only (rf-engineer); WP-020 MCU firmware architecture, chip format v1 and a host-tested chip-format library (firmware-engineer); WP-004 plan, risk register, budget and PR-002 Proto-A dev kits (program-manager); WP-007 Linux platform survey and the tethered Navi dev kit (embedded-linux-engineer); WP-023 requirements v1.0.1 with REV-002's actions (chief-architect).
- Wave 2 next: WP-009 industrial design, WP-010 mechanical, WP-011 security, WP-012 test, WP-021 names and licence screen, WP-022 Navi behaviour spec; then WP-018 architecture document and the architecture-gate review.
- Live smoke test (`docs/SMOKE_TEST.md`): the specialist tier is verified; the full architect → specialist → worker chain still needs a run in Matthew's Claude Code.

## Waiting on Matthew

- Confirm that REV-002's PASS WITH ACTIONS meets the condition on your advance sign-off (the lead session took it as met).
- Seven open decisions with safe defaults (requirements §10.2); none blocks v1.0:
  - O-1 accept "F01 cleared with conditions" (default: every RF purchase stays on hold);
  - O-2 accept the 37 team-derived Musts (default: they stay);
  - O-3 extra T3 parity Shoulds (default: Should);
  - O-4 product-facing names, at the brand step;
  - O-5 send ISED the written enquiry now, which decides whether uncertified Proto-A radio boards may be used over the air, and when to get a lawyer's opinion;
  - O-6 reuse Flipper Zero firmware under GPL-3.0 or write original firmware (default: no Flipper code copied);
  - O-7 keep RF firmware and RF schematics out of the public repo until a lawyer's review (default: nothing RF is pushed).

## Blockers

- None.

## Next

1. WP-014 part 2: TX limits table after V5; V4 and V6 for over-the-air testing; the lawyer brief if Matthew wants one.
2. WP-015: fold in the second pricing pass, then program-manager rolls the T1 BOM into `docs/budget.md`. power-engineer, rf-engineer and mechanical-engineer answer the BOM's open choices (charger and gauge, Sub-GHz antenna and 125 kHz front end, battery bay versus available cells). T2 and T3 BOMs follow the Linux platform survey (WP-007).
3. Matthew answers Q1 to Q8 (`docs/requirements.md` §10).
4. chief-architect fixes F02 to F14 (WP-003 stays the starter tools; the compliance package becomes WP-014), folds in Matthew's answers and the memo (including its REQ-404 rewrite and the new over-the-air requirement), and issues requirements v1.0 as a candidate.
5. design-review-board runs REV-002, a delta review of the changed sections only; then Matthew baselines v1.0.
6. Before any public launch or sale: pick a real brand name with professional trademark clearance, and re-run the CIPO, USPTO and EUIPO checks from a browser.
