# Status

- **Phase:** 1 (Requirements), in progress: requirements draft v0.1 written, not yet baselined
- **Updated:** 2026-12-01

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

- WP-014 legal-status memo (compliance-engineer), `docs/compliance/WP-014-legal-status-canada.md`: **F01 not cleared.** On the statutes read, designing, building, owning and using the device on things Matthew owns is lawful, and nothing found bars publishing. No order under Radiocommunication Act s.5.01(1) was found, but the Canada Gazette, ISED and Justice Laws pages could not be opened from the agent's environment (checks V1 to V3). Over-the-air transmission from uncertified radios has no cleared basis yet; conducted tests into a load are allowed now. New risk: the s.4(4) jammer definition could reach a continuous-carrier test mode. Recommends rewriting REQ-404 to bar functions rather than bands, and seven points for a lawyer. The "2026-11-01" amendment date could not be reproduced.

- Concept fix pass against requirements draft v0.1: T1 now meets all 21 Musts that a model can show (added a ferrite sheet for the NFC coil, REQ-353; battery ribs and foam pad, REQ-354; bus test points, REQ-551). T2 and T3 outline models gained push-to-talk (REQ-252), mic indicator (REQ-257), mic mute (REQ-453), and on T3 the nano-SIM tray (REQ-110), M.2 service cover (REQ-355), headset jack (REQ-260) and heatsink. T3 touchpad (REQ-261) not modelled, pending Q7. T1 mass estimate about 106 g against 150 g.

## In progress

- Live smoke test (`docs/SMOKE_TEST.md`): the specialist tier is verified; the full architect → specialist → worker chain still needs a run in Matthew's Claude Code.
- WP-015 T1 should-cost BOM (electrical-lead): a candidate part number per line, datasheet, prices at qty 1 and 10 from two distributors, stock and lifecycle, and a roll-up against the T1 range of CAD 100–220. Costing and sourcing only, not the Phase 2 part selection. Outputs `bom/t1-should-cost.csv` and `.md`.

## Waiting on Matthew

- Per WP-014: hold Sub-GHz, NFC and 125 kHz radio purchases and any over-the-air transmission from uncertified radios until checks V1 to V3 close. Matthew decides whether to send ISED the written enquiry (V6) and whether to get a Canadian lawyer's opinion (memo §10).
- Baseline decisions Q1 to Q7 in `docs/requirements.md` §10. Recommendations: three tiers; T1 core board first, with the Navi on a tethered dev kit; a Proto-A envelope of CAD 2,500 (range 1,400–3,500); Canada only for prototypes; colour display and scripted Navi on T1; chip slot plus tap; T3 parity with 4K video, touchpad and headset jack as Should.

## Blockers

- None.

## Next

1. Close WP-014 checks V1 to V3: search the Canada Gazette for any order under Radiocommunication Act s.5.01, compare the Act's current text with the 2024-06-20 version, and read ISED's consultation follow-up. The agent's environment could not open these sites.
2. WP-015 lands: review it, then program-manager rolls it into `docs/budget.md` and the cost workbook. T2 and T3 BOMs follow the Linux platform survey (WP-007).
3. Matthew answers Q1 to Q7 (`docs/requirements.md` §10).
4. chief-architect fixes F02 to F14 (WP-003 stays the starter tools; the compliance package becomes WP-014), folds in Matthew's answers and the memo (including its REQ-404 rewrite and the new over-the-air requirement), and issues requirements v1.0 as a candidate.
5. design-review-board runs REV-002, a delta review of the changed sections only; then Matthew baselines v1.0.
6. Before any public launch or sale: pick a real brand name with professional trademark clearance, and re-run the CIPO, USPTO and EUIPO checks from a browser.
