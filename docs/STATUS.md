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

## In progress

- Live smoke test (`docs/SMOKE_TEST.md`): the specialist tier is verified; the full architect → specialist → worker chain still needs a run in Matthew's Claude Code.
- WP-014 legal-status memo (compliance-engineer), for REV-001 blocker F01: running.

## Waiting on Matthew

- Recommended by REV-001: hold every RF tool and RF module purchase until the F01 memo is in.
- Baseline decisions Q1 to Q7 in `docs/requirements.md` §10. Recommendations: three tiers; T1 core board first, with the Navi on a tethered dev kit; a Proto-A envelope of CAD 2,500 (range 1,400–3,500); Canada only for prototypes; colour display and scripted Navi on T1; chip slot plus tap; T3 parity with 4K video, touchpad and headset jack as Should.

## Blockers

- None.

## Next

1. compliance-engineer delivers the F01 legal-status memo (WP-014): any order under Radiocommunication Act s.5.01(1) in Canada Gazette Part II and its exemptions, what changed in the Act on 2026-11-01, what Criminal Code s.333.2 means for building and publishing, and ISED's position.
2. Matthew answers Q1 to Q7 (`docs/requirements.md` §10).
3. chief-architect fixes F02 to F14 (WP-003 stays the starter tools; the compliance package becomes WP-014), folds in Matthew's answers and the memo, and issues requirements v1.0 as a candidate.
4. design-review-board runs REV-002, a delta review of the changed sections only; then Matthew baselines v1.0.
5. Before any public launch or sale: pick a real brand name with professional trademark clearance, and re-run the CIPO, USPTO and EUIPO checks from a browser.
