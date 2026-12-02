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

## In progress

- Live smoke test (`docs/SMOKE_TEST.md`): the specialist tier is verified; the full architect → specialist → worker chain still needs a run in Matthew's Claude Code.
- design-review-board review of the requirements draft (REV-001, WP-013): running. The first run was lost when the cloud environment restarted; it was restarted on 2026-12-01.

## Waiting on Matthew

- Baseline decisions Q1 to Q7 in `docs/requirements.md` §10. Recommendations: three tiers; T1 core board first, with the Navi on a tethered dev kit; a Proto-A envelope of CAD 2,500 (range 1,400–3,500); Canada only for prototypes; colour display and scripted Navi on T1; chip slot plus tap; T3 parity with 4K video, touchpad and headset jack as Should.

## Blockers

- None.

## Next

1. design-review-board reviews the requirements draft (REV-001).
2. Matthew answers Q1 to Q7; chief-architect folds in the review and Matthew baselines `docs/requirements.md` as v1.0.
3. Brief WP-003 to WP-012 (`docs/requirements.md` §11). First: compliance-engineer confirms Canada's current rules on Flipper-type devices (REQ-404), and program-manager prepares the starter tool purchase request (WP-004; Matthew has no gear yet).
4. Before any public launch or sale: pick a real brand name with professional trademark clearance, and re-run the CIPO, USPTO and EUIPO checks from a browser.
