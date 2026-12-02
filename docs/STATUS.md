# Status

- **Phase:** 1 (Requirements), in progress: requirements draft v0.1 written, not yet baselined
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

- Chips expanded at Matthew's request (requirements §8.5): five kinds (tool, profile, ability, key, Navi link); routines of up to 16 steps; small signed data on the chip itself; key chips as a physical extra factor that can only add a requirement; a Navi link chip to move the Navi between devices; phone-readable labels; low-power detection; contacts reserved in the slot for active chips (Q8). Safety limits REQ-205 and REQ-210 unchanged. For REV-002.

- Concept fix pass against requirements draft v0.1: T1 now meets all 21 Musts that a model can show (added a ferrite sheet for the NFC coil, REQ-353; battery ribs and foam pad, REQ-354; bus test points, REQ-551). T2 and T3 outline models gained push-to-talk (REQ-252), mic indicator (REQ-257), mic mute (REQ-453), and on T3 the nano-SIM tray (REQ-110), M.2 service cover (REQ-355), headset jack (REQ-260) and heatsink. T3 touchpad (REQ-261) not modelled, pending Q7. T1 mass estimate about 106 g against 150 g.

## In progress

- Live smoke test (`docs/SMOKE_TEST.md`): the specialist tier is verified; the full architect → specialist → worker chain still needs a run in Matthew's Claude Code.

## Waiting on Matthew

- Accept WP-014's "F01 cleared with conditions" for the Phase 1 gate. RF parts can then be bought under conditions C1 to C6, with check V1b logged on the day a purchase is approved; over-the-air transmission from uncertified radios stays on hold. Matthew also decides whether to send ISED the written enquiry (V6) and whether to get a Canadian lawyer's opinion (memo §10).
- Nothing right now. Q1 to Q8 were answered on 2026-12-02 (see Done). Phase 1 sign-off is given in advance, conditional on REV-002 passing.

## Blockers

- None.

## Next

1. WP-014 part 2: TX limits table after V5; V4 and V6 for over-the-air testing; the lawyer brief if Matthew wants one.
2. WP-015: fold in the second pricing pass, then program-manager rolls the T1 BOM into `docs/budget.md`. power-engineer, rf-engineer and mechanical-engineer answer the BOM's open choices (charger and gauge, Sub-GHz antenna and 125 kHz front end, battery bay versus available cells). T2 and T3 BOMs follow the Linux platform survey (WP-007).
3. Matthew answers Q1 to Q8 (`docs/requirements.md` §10).
4. chief-architect fixes F02 to F14 (WP-003 stays the starter tools; the compliance package becomes WP-014), folds in Matthew's answers and the memo (including its REQ-404 rewrite and the new over-the-air requirement), and issues requirements v1.0 as a candidate.
5. design-review-board runs REV-002, a delta review of the changed sections only; then Matthew baselines v1.0.
6. Before any public launch or sale: pick a real brand name with professional trademark clearance, and re-run the CIPO, USPTO and EUIPO checks from a browser.
