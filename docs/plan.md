# Hardline program plan

- Owner: program-manager (WP-004). Date: 2026-12-02. Baseline: requirements v1.0 (D-09), T1 first (D-02).
- All dates are **ESTIMATE** unless marked fixed. Confidence falls after the EVT gate: treat 2027-06 onward as order-of-magnitude only.
- Money lives in `budget.md`; risks in `risks.md`; purchases in `purchasing/`. Nothing is ordered or bought without Matthew's approval.
- Next free work-package number: **WP-044**. WP-027 (ui-engineer, screen list) is in use; WP-028 (REV-003) is closed; FU-01 to FU-13 hold WP-029 to WP-041; WP-042 is REV-003a and WP-043 is REV-003b (section 2). This register is the only place numbers are issued (requirements §11.1 handed over to it).
- Updated 2026-12-02 (FU-07) after WP-018 (architecture, commit 10e1983). Statuses below follow `docs/STATUS.md` and architecture §12.1.
- **Updated 2026-12-02 (REV-003 fix round, R3-F05 and R3-F10):** FU-03 (WP-031) is sequenced behind the FU-08 (WP-036) rulings in three parts; Tier 0 is the measurement route that can start now; the route is restored in Proto-A before the EVT schematic freeze (the freeze date does not move); PR-002 line A1 is a U5 kit. See section 3a. T1 BOM figure used: CAD 244.65 per unit at 5 (`bom/t1-should-cost.md`, re-read at the end of this round).
- **Updated 2026-12-02 (BOM follow-up, commit afbc586):** T1 BOM is 53 lines, CAD 267.58 per unit at 5 (supersedes CAD 244.65 wherever it appears above in dated history), CAD 568.35 one-off, 47.3% verified; 5-unit build CAD 1,338, CAD 238 over section 9.2's 1,100 line; budget EVT 3,911 to 6,553, through T1 DVT about 7,000 to 13,500. R3a-F01 is fixed in design pending REV-003b.
- **Updated 2026-12-02 (REV-003a fix round, R3a-F05 and R3a-F08):** the G2 table, the critical path and the decision list follow architecture §9 and §12.1; WP-028 is closed (REV-003: FAIL, commit b5bb6f3); REV-003a is WP-042 (FAIL, 1 Major, commit 048e657) and REV-003b is WP-043 (next); interlock names follow X-44 (`IL_SHIELD`, `shielded-ok`). PR-002 line A1 is the NUCLEO-U575ZI-Q at CAD 39.56 (architect's decision): Plan B-T0 is now CAD 1,882 to 3,485 landed (was 1,991 to 3,603); see `budget.md`.

## 1. Phases and gates

| Phase | Name | Target window (ESTIMATE) | Exit gate | Gate evidence |
|---|---|---|---|---|
| 1 | Requirements | done 2026-12-02 | Phase 1 gate | REV-001, REV-002 (PASS WITH ACTIONS), D-09 |
| 2 | Architecture | 2026-12-02 to about 2026-12-23 | G2 Architecture | `docs/architecture.md`, ADRs, T1 parts with second sources, power, RF and firmware architecture, REV-003 |
| 3 | Proto-A (dev kits and modules) | about 2026-12-09 to 2027-02-12 | G3 Proto-A exit | each T1 subsystem proved on a dev kit, test notes, REV-004 |
| 4 | EVT (T1 core board) | about 2027-01-04 to 2027-05-21 (overlaps Proto-A) | G4 EVT | board works, REQ-409 and REQ-314 to 320 fault tests, REV-005 |
| 5 | DVT (T1 revised board, enclosure, pre-compliance) | about 2027-06 to 2027-09 | G5 DVT | pre-compliance results, thermal, ESD, REV-006 |
| 6 | Release (documentation, open-source publication) | about 2027-10 to 2027-12 | G6 Release | lawyer review (REQ-422), licence register, repo licence, REV-007 |

Every gate needs a design-review-board report and Matthew's sign-off (CLAUDE.md). Review of `risks.md` and check V1b (WP-014 C6) are repeated at every gate.

T2 and T3 follow T1: T2 EVT runs alongside T1 DVT (requirements §7.5); not scheduled here beyond that.

### Gate criteria and what Matthew decides

**G2 Architecture** (needs: WP-005, 007, 008, 009, 010, 011, 018, 019, 020, 021, 022, 023 delivered, all now done; WP-012 skeleton; WP-014 part 2; REV-003 = WP-028, done, FAIL; REV-003a = WP-042, done, FAIL with 1 Major (R3a-F01); REV-003b = WP-043, next, checks only the R3a-F01 files). Status against architecture §12.1, 2026-12-02:

| Entry criterion | Status |
|---|---|
| ADRs for AA-1 to AA-5 and the module regulatory domain; compute-interface form chosen | Met: ADR-0012, 0015, 0016, 0017 (Proposed until Matthew signs) |
| T1 block diagram and parts with a second source or a recorded reason (R-01 to R-04) | Met with residuals: display at one distributor (R-03); cell data settled from four sources but not confirmed by Varta in writing (R-04); MCU stock thin (R-26); EM4095 now evidenced (R3-F20, R-29 re-rated) |
| T1 BOM verified-value coverage 80% or more | **Not met: 47.3%** (CAD 126.53 of 267.58; was 35.9%; WP-025; commit afbc586, 53 lines). Unit BOM is CAD 267.58 at 5, CAD 47.58 over the CAD 220 range top and CAD 3.58 over REQ-010's CAD 264 trigger (ADR-0019, Proposed, decided with O-13). Recommended as a condition before the EVT purchase request (architecture §9 item 2) |
| REV-002 actions F36 to F46 applied | Met except F46 (REV-003 found it only partly applied): STATUS.md and Matthew's O-2 and D-09 answers, at sign-off (R3-F15) |
| STATUS.md updated | Lead session |
| Check V1b logged again (C6) | **Done for G2, with named residuals** (WP-014 section 12, second entry, commit 9c82f85): no s.5.01 order found; ISED keeps no orders list that could be found; the 2026-12-02 Gazette issue was not yet listed. Matthew accepts the residuals (§9 item 9); a full re-run on every RF purchase day |
| `docs/risks.md` reviewed | Done at commit 5002d8e (FU-07); the REV-003 round's changes (architecture §10) and the R3a-F01 row are applied in the REV-003a fix round (R3a-F06) |
| WP-014 part 2 (TX table, V4 to V6, leakage level, shielded-box view) | **Not met:** only the interim VNA ruling is delivered (WP-014 section 13; Matthew has not accepted it). A0, ruling B, TX table, V4, V6 and the leakage level are open (FU-08). Recommended as a condition (§9 item 2) once its trigger is reworded under R3a-F02: Parts D and E keep their own gates (A0, the reader's FCC ID and IC number, V1b, and O-14 for E) and must not wait for all of part 2 |
| WP-012 skeleton | Regenerated from 1.0.2 at commit 5002d8e (232 requirements, 78 Table 8.4a cases); FU-06 updates it for 1.0.3 (R3a-F07: due before the first Proto-A power bring-up) |
| Matthew's sign-off and decisions | **Pending.** FAIL until R3a-F01 is fixed and checked in REV-003b; Matthew's G2 list is in the next bullet |

- **Matthew at G2** (architecture §9 items 1, 2, 8, 9 and 14, plus O-2 and D-09):
  - Item 1: sign ADR-0003 to ADR-0018; ADR-0006 is signed after REV-003b (WP-043).
  - Item 2: make the two unmet entry criteria into conditions. The BOM 80% becomes a condition before the EVT purchase request. WP-014 part 2 becomes a condition only after its trigger is reworded under R3a-F02 (architect).
  - Item 8: accept readings C-01 and C-02.
  - Item 9: accept check V1b's residuals.
  - Item 14: accept residual risks RU-1 to RU-10.
  - Answer O-2 (38 Musts with REQ-321) and confirm D-09.
- **Not part of G2, before EVT schematic freeze (defaults until then):** O-9a, O-9b (on the costs restated after R3a-F01), O-12, O-13 (BOM CAD 267.58, CAD 3.58 over the CAD 264 trigger; ADR-0019 recommends keeping the range and trigger and deciding again at 80% verified), X-06 (item 16).
- **Time-critical, not part of G2:** approve PR-002 Parts A and D by about 2026-12-16 (last workable date for Part D 2027-01-08); send the ISED letter (O-5); O-14 before Part E; O-7 and O-8 before the first schematic commit (item 15). O-1 comes before the first RF purchase (PR-002 Part B) and O-6 (item 11) before MCU firmware work.

**G3 Proto-A exit**
- Each subsystem in PR-002 has a dated bring-up note saying which REQ it supports and the result. Lithium rules followed (REQ-409); no over-the-air use of uncertified radios (REQ-417).
- **Measurement evidence for the board-area decision (R3-F05):** Tier 0 pickup-test result with the metal stack (rf-plan 12.4) delivered to FU-04 by about 2027-02-12, or the worst-case decision rule recorded. Tier 1 and Tier 2 results are recorded when their rulings and purchases exist; they are not a G3 requirement.
- Proto-A spend reported against the CAD 2,500 envelope (D-03).
- WP-006 benchmark result (Navi on the Linux dev kit) recorded.
- Matthew: sign-off; approve the EVT purchase request (5-unit PCBA, EVT tools); O-4 if UI strings are due.

**G4 EVT**
- ERC and DRC clean; REQ-550 debug access; first power-up from a current-limited supply (REQ-409); fault injection for REQ-314 to 320; REQ-514 tether works; compute-interface spec (REQ-011) delivered.
- Matthew: sign-off; approve DVT spend and the T1 respin reserve if used.

**G5 DVT**: pre-compliance checks (conducted), REQ-603 and REQ-606 results, enclosure fit, firmware enforcement tests (REQ-401, 402, 419). Matthew: sign-off; decide whether to pay for an EMC pre-scan (only if selling is likely).

**G6 Release**: lawyer's written view (REQ-422, O-5), licence register complete (REQ-411), repo licence decision (REQ-414), RF firmware and schematics only then merged public (O-7). Matthew: sign-off; the selling decision.

## 2. Work-package register

Status as of 2026-12-02. "Gate" is the gate the work must be done for.

| WP | Owner | Scope (short) | Status | Gate |
|---|---|---|---|---|
| WP-001 | compliance-engineer | Codename screen | Done 2026-12-01 | none |
| WP-002 | chief-architect | Requirements draft v0.1 | Done 2026-12-01 | none |
| WP-003 | program-manager | Starter-tool purchase request PR-001 | Delivered; PENDING Matthew; 1 of 9 buyable lines verified (101.74) | Proto-A start |
| WP-004 | program-manager | Plan, risks, budget, PR-002, PR-001 verification and phasing | In progress: plan, risks, budget and PR-002 delivered 2026-12-02; updated after WP-018 (FU-07). Done 2026-12-02 (REV-003 round): PR-002 line A1 to a U5 kit; Parts D and E added. Done 2026-12-02 (REV-003a round): A1 is the NUCLEO-U575ZI-Q (R3a-F08); plan, risks and budget aligned with architecture §9, §10 and §12.1. Open: re-verify PR-001 lines (WP-024), tag price REQ-208, price Part D and E ESTIMATE lines | Proto-A start |
| WP-005 | power-engineer | Power budget, protection limits, cell candidates | Delivered 2026-12-02 (`docs/STATUS.md`) | G2 |
| WP-006 | edge-ai-engineer | Navi benchmark on a Linux dev kit | Open. Needs the Navi dev kit (PR-002 Part C), which cannot be bought before WP-007 reported and Matthew approves. **Gate moved from G2 to G3** (T1 does not run the Navi model; architecture §10; R-20 closed) | G3 |
| WP-007 | embedded-linux-engineer | Linux platform survey, tethered Navi dev kit | Delivered 2026-12-02 (`docs/STATUS.md`) | G2 |
| WP-008 | rf-engineer | Sub-GHz plan, NFC and 125 kHz range, chip slot | Delivered 2026-12-02 (`docs/STATUS.md`) | G2 |
| WP-009 | industrial-designer | Size, display, chip-slot concept | Delivered 2026-12-02 (`docs/STATUS.md`) | G2 |
| WP-010 | mechanical-engineer | Thermal feasibility, battery bay, durability | Delivered 2026-12-02 (`docs/STATUS.md`) | G2 |
| WP-011 | security-engineer | Tool specs, fixed-code list, negative tests, threat model | Delivered 2026-12-02 (`docs/STATUS.md`) | G2 |
| WP-012 | test-engineer | Verification matrix skeleton, Table 8.4a test cases | Delivered 2026-12-02 from a 1.0.1 draft; regeneration from 1.0.2 is FU-06 (WP-034) | G4 (skeleton at G2) |
| WP-013 | design-review-board | REV-001 | Done 2026-12-01 | none |
| WP-014 | compliance-engineer | Part 1 done. Part 2: TX limits (V5), V1b at each RF purchase and gate, V4 and V6, standards, leakage criterion (F43) | Part 1 done; part 2 open | V1b: each RF purchase and gate; rest G2 |
| WP-015 | electrical-lead | T1 should-cost BOM | Delivered; updated by WP-019 to CAD 218.19 and again in the REV-003 electrical round to CAD 244.65 and again in the REV-003a round (afbc586) to **CAD 267.58 per unit at 5, CAD 568.35 one-off** (53 lines; cell priced at CAD 38.79); definition of done not met (47.3% verified, target 80%); follow-up is WP-025 | G2 |
| WP-016 | chief-architect | Requirements v1.0 and ADR-0002 | Done 2026-12-02 | Phase 1 gate |
| WP-017 | design-review-board | REV-002 | Done 2026-12-02: PASS WITH ACTIONS (0 Blocker, 0 Major, 11 Minor, 6 Note) | Phase 1 gate |
| WP-018 | chief-architect | `docs/architecture.md`, ADRs AA-1 to AA-5 | **Delivered 2026-12-02**, commit 10e1983: architecture, ADR-0003 to ADR-0018, requirements 1.0.2. ADRs stay Proposed until Matthew signs. Follow-ups FU-01 to FU-13 (WP-029 to WP-041) | G2 |
| WP-019 | electrical-lead | T1 block diagram, parts with second sources, interface spec | Delivered 2026-12-02 (`docs/STATUS.md`) | G2 (REQ-011 spec by G4) |
| WP-020 | firmware-engineer | MCU firmware architecture, enforcement boundary | Delivered 2026-12-02 (`docs/STATUS.md`) | G2 |
| WP-021 | compliance-engineer | Name and term IP screen, licence register | Delivered 2026-12-02 (`docs/STATUS.md`) | before UI strings |
| WP-022 | edge-ai-engineer | Navi behaviour spec and evals | Delivered 2026-12-02 (`docs/STATUS.md`) | G2 |
| WP-023 | chief-architect | Requirements v1.0.1 with REV-002 actions F36 to F46 | Delivered 2026-12-02 (`docs/STATUS.md`) | G2 |
| WP-027 | ui-engineer | T1 screen list, navigation and UI architecture (`docs/ui/`) | Delivered 2026-12-02 (number was in use before this register listed it) | G2 |
| WP-028 | design-review-board | REV-003: architecture gate review | **Done 2026-12-02: FAIL** (6 Majors, all closed in the fix round), commit b5bb6f3; report `docs/reviews/REV-003-architecture.md` | G2 |
| WP-042 | design-review-board | REV-003a: delta review of the REV-003 fixes (b5bb6f3 to 08d85bc) | **Done 2026-12-02: FAIL** (0 Blocker, 1 Major R3a-F01, 8 Minor, 7 Note), commit 048e657; report `docs/reviews/REV-003a-architecture-delta.md`. Fix round: R3a-F01 electrical-lead and power-engineer (FU-01, FU-02); R3a-F05, F06, F08 program-manager (this update) | G2 |
| WP-043 | design-review-board | REV-003b: checks only the files named in R3a-F01 (ADR-0006, part-selection §8.4, architecture §3.2, §3.3, X-46, §9 item 4, O-9b, BOM lines 45 and 39, power budget and script) | **Next**; starts when the R3a-F01 fix is delivered. Expected PASS WITH ACTIONS | G2 |

### New packages proposed by program-manager (the architect assigns; numbers issued here)

| WP | Proposed owner | Scope | Gate |
|---|---|---|---|
| WP-024 | program-manager with sourcing-scout | Refresh and verify every PR-001 and PR-002 ESTIMATE or UNVERIFIED line (multimeter, power meter, cells with datasheet and UN 38.3 summary, CC1101 module price, NTAG215 tags, IR and iButton parts, the certified reader's CAD price and FCC ID and IC number (PR-002 D2), coupons and ferrite, dummy loads, entry oscilloscope, shielded box parts, spectrum analyser (PR-002 D3 to D5, E2, E3)). Repeat before any approval if a price is over 30 days old (prices in PR-002 expire 2027-01-01) | Proto-A start |
| WP-025 | electrical-lead with sourcing-scout | Lift T1 BOM verified coverage from 42.9% to 80%: JLCPCB instant quotes (4-layer board, FPC, PCBA), LCSC quantity tables, Mouser pages. The architect decides whether the blocked LCSC pages are opened | G2 |
| WP-026 | test-engineer with electrical-lead | Proto-A bring-up plan: one test note per PR-002 line, with the REQ it proves, pass criteria and the safety steps (cells, current limit, conducted-only radios) | Proto-A start |

### Follow-up packages from WP-018 (numbers issued 2026-12-02)

FU numbers are from `docs/architecture.md` §11; scope is shortened here and the architect's text stands. Each is briefed with `docs/templates/work-package.md` when it starts. Gate dates are ESTIMATE; "freeze" is EVT schematic freeze, about 2027-02-26. G3 is about 2027-02-12, so freeze items must finish by then to feed the G3 package.

| WP | FU | Owner | Scope (short) | Needed before | Gate | Status |
|---|---|---|---|---|---|---|
| WP-029 | FU-01 | power-engineer | Re-run `tools/power_budget.py` (U585, Orient backlight, chip-detect current, animation duty); hardware charge window (ADR-0013); 3-pin keyed battery connector; VBUS ESD with electrical-lead (X-19, R-31); REQ-321 limits; Varta drawing and PCM data via datasheet-researcher | freeze | G3 | Not started |
| WP-030 | FU-02 | electrical-lead | `docs/interfaces/compute-interface.md` (ADR-0016); transmit-enable OR gate and interlock sense lines with rf-engineer; Confirm-line pull and filter (G-5); slot contacts; WP-025 to 80% verified; BOM updated with ADR parts (R-32) | freeze (interface spec by G4) | G3 | Not started |
| WP-031 | FU-03 | rf-engineer | Interlock mechanism (ADR-0014); transmit-enable signals; coupled-coil measurement with metal behind the ferrite (X-12, R-30); Zone A depth; TPU band. **Split into three parts, each behind a FU-08 (WP-036) ruling (section 3a):** part 1 Tier 0 (LCR, conducted checks, passive coupon under the certified reader) after A0 and PR-002 Part D; part 2 Tier 1 (VNA inside the shielded box, VN-1 to VN-8) after ruling A accepted and Part E; part 3 Tier 2 (tag reads in the box) after ruling B and the `IL_SHIELD` state (X-44). The interlock and transmit-enable work has no ruling dependency | board-area study (part 1 only) | G3 | Not started; **does not start any VNA or reader work before its ruling** |
| WP-032 | FU-04 | pcb-layout-engineer (with rf-engineer, mechanical-engineer) | Placement feasibility on 45 x 105 mm with X-12's fallback order (R-27). **Highest schedule risk of the set: red, and it decides whether a second board or a wider body is needed** | freeze | G3 | Not started |
| WP-033 | FU-05 | firmware-engineer | Table 8.4a numbering and link class to 1.0.2; REQ-321 arbiter; interlock-gated rows; event and reason-code header; AN2606 and flash page size; U5 spike plan (R-36) | Phase 3 spike | G3 | Not started |
| WP-034 | FU-06 | test-engineer | Regenerate verification matrix and Table 8.4a cases from 1.0.2; bring-up plan on the U5 kit; peak-current and interlock tests | matrix: G2; bring-up: EVT gate (REQ-558) | G2 (matrix), G4 | Not started |
| WP-035 | FU-07 | program-manager | This update: number FU-01 to FU-13; apply §10 to `docs/risks.md`; BOM into `budget.md`; WP-006 to G3; PR-002 line A1 to a U5 kit | Proto-A start | G2 | Done 2026-12-02 (A1 changed in the REV-003 fix round; §10 applied and A1 moved to the NUCLEO-U575ZI-Q in the REV-003a fix round) |
| WP-036 | FU-08 | compliance-engineer | Licence-register rows (Monocypher 4.0.2; X-25 candidates); WP-014 part 2; V1b at G2 with lead session or Matthew (browser access); view on the interlock as REQ-420's enforcement. **Rulings that gate FU-03 (R3-F05): A0 (LCR meter and passive coupon outside REQ-417), A (VNA into antenna or coil inside the shielded box; interim ruling in WP-014 section 13, conditions VN-1 to VN-8, awaiting Matthew's acceptance) and B (tag reads in the box)** | G2 | G2 | In progress: V1b done at G2, interim ruling A delivered 2026-12-02; A0, B and the rest not delivered |
| WP-037 | FU-09 | security-engineer | Threat model re-run against ADR-0003, 0008, 0009, 0014; key hierarchy; AES chip design; `tool.direct` rule; Monocypher review; X-39 | EVT gate | G4 | Not started |
| WP-038 | FU-10 | mechanical-engineer (with industrial-designer) | microSD and speaker positions; LED colour note; detent; slot contact block; display retention coupon; changes after FU-04 | EVT enclosure prints | G4 | Not started |
| WP-039 | FU-11 | ui-engineer (with edge-ai-engineer) | Navi layout items (X-31); low-battery mapping (X-30); tearing bench test (R-34); companion region freeze | Phase 3 | G3 | Not started |
| WP-040 | FU-12 | embedded-linux-engineer | Proto-A experiment E1 and module survey for ADR-0017; platform survey lookups; REQ-101 vendor-kernel path; G-13 rules (R-28) | T2 architecture step | none for T1 (T2 step) | Not started |
| WP-041 | FU-13 | datasheet-researcher (through each owner) | Varta drawing; AN2606 U5 section; ST25R3916B datasheet; CC1101 GDO list; full EM4095 datasheet (R-29); TSOP382 series; ST7789V sleep-out time | freeze | G3 | Not started |

### Briefs for WP-001 to WP-003 (REV-001 F35)

| WP | Brief |
|---|---|
| WP-001 | Check whether "Hardline" can be used as a working name. Result: LOW risk as an internal codename, HIGH risk as a brand. Output: `docs/compliance/codename-hardline.md`. |
| WP-002 | First requirements draft from the project brief and Matthew's interview. Result: v0.1, 191 requirements, reviewed in REV-001 (WP-013). |
| WP-003 | List the starter tools Matthew needs and price them. Result: PR-001, three tiers; only 1 of 9 Essential lines had a usable price. Needs WP-024 before approval. |

## 3. Dependencies and the critical path for T1

```mermaid
flowchart LR
  A[Phase 1 baseline 2026-12-02] --> B[WP-019 parts with second sources]
  A --> C[WP-005 power, WP-008 RF, WP-020 firmware]
  B --> D[WP-018 delivered 10e1983]
  C --> D
  D --> G2{{G2 Architecture}}
  X1[WP-025 BOM verified 80%] --> G2
  X2[V1b logged and WP-014 part 2] --> G2
  X3[Matrix from 1.0.2, done 5002d8e] --> G2
  X4[WP-028 REV-003 FAIL, WP-042 REV-003a FAIL] --> X6[R3a-F01 fix] --> X7[WP-043 REV-003b] --> G2
  X5[Matthew sign-off and decisions] --> G2
  G2 --> E[EVT schematic and layout]
  E --> F[Review, order JLCPCB PCBA and long-lead parts]
  F --> H[Boards in hand]
  H --> I[EVT bring-up]
  I --> G4{{G4 EVT}}
  A --> P[PR-002 Part A approval]
  P --> Q[Proto-A bring-up]
  Q --> G3{{G3 Proto-A exit}}
  Q -. evidence for .-> E
  L[O-5: ISED enquiry V6 sent] --> M[V4 and V6 answers] --> N[legal basis for over-the-air tests]
  N --> I
```

### 3a. Measurement route before the EVT schematic freeze (R3-F05)

**Decision (program-manager's proposal; architect and Matthew confirm): the route is restored in Proto-A and the freeze does not move (about 2027-02-26).** The route is Tier 0, funded as PR-002 Part D. Tier 1 and Tier 2 are not needed to freeze: rf-plan 12.4 gives Zone A a lawful default of 15 mm and the decision rule below covers a missing result. Moving the freeze would cost EVT time (R-19, R-27) to wait for rulings whose timing nobody controls.

Sequence (all dates ESTIMATE):

```mermaid
flowchart LR
  F8["FU-08 (WP-036)"] --> A0["A0 written: LCR and passive coupon outside REQ-417"]
  F8 --> RA["Ruling A: VNA inside shielded box (interim, WP-014 s.13); Matthew accepts; VN-1 to VN-8"]
  F8 --> RB["Ruling B: tag reads inside box; IL_SHIELD state (FU-05)"]
  A0 --> PD["Matthew approves PR-002 Part D; reader FCC ID and IC confirmed; V1b"]
  PD --> T0["FU-03 part 1, Tier 0: LCR, conducted, passive pickup test"]
  T0 --> FU4["FU-04 freeze decision, data by 2027-02-12"]
  RA --> PE["Matthew approves PR-002 Part E; V1b re-run (VN-1)"]
  PE --> T1["FU-03 part 2, Tier 1: SRF, Q, S11 in the box"]
  RB --> T2["FU-03 part 3, Tier 2: tag reads in the box"]
  T1 --> EVTc["EVT confirmation of fallback 1"]
  T2 --> EVTc
```

| Step | Needs | Earliest or latest date (ESTIMATE) | If late |
|---|---|---|---|
| A0 written acknowledgement; certified reader's FCC ID and IC number confirmed (PR-002 D2); V1b on the purchase day | compliance-engineer; sourcing-scout; V1b needs a browser (lead session or Matthew) | by 2026-12-14 | Part D waits; Tier 0 cannot start |
| Matthew approves Part D | the items above; WP-024 prices | **by 2026-12-16** (before the R-24 holiday window); **last workable date 2027-01-08** | After 2027-01-08 the coupons cannot be fabricated, shipped and measured by 2027-02-12: FU-04 freezes on the worst case |
| Coupons designed and fabricated; LCR, reader and scope delivered | rf-engineer and mechanical-engineer design; JLCPCB or PCBWay 1 to 2 weeks plus shipping 1 to 2 weeks; LCR meter has 35 in stock at Newark Canada but a 16-week manufacturer lead if stock runs out (check on the day) | about 2026-12-21 to 2027-01-29 | A stock-out of the LCR meter would push it past the freeze: drop it (rf-plan: reader and coupons keep the X-12 screening) |
| FU-03 part 1: passive pickup test and LCR values | Tier 0 gates | about 2027-02-01 to 2027-02-10 | |
| Result into FU-04 | | about 2027-02-12 (G3) | Worst case applies |
| FU-03 part 2 (Tier 1) | Matthew accepts ruling A (WP-014 13.5); VN-1; Part E approved (it does not fit the CAD 2,500 envelope on any plan: see `budget.md`); enclosure size from rf-engineer (VN-8) | ruling: no date (interim now; ISED's reply time unknown); then 1 to 2 weeks to buy a VNA and build the box | Tier 1 data arrive on EVT hardware (about 2027-04-09 on), after the freeze. S11 stays unmeasured and the tuning footprints stay on the board (rf-plan 12.4 fallback) |
| FU-03 part 3 (Tier 2) | Ruling B; `IL_SHIELD` state defined (R3-F13, X-44; FU-03 and FU-05); a `shielded-ok` TX-table row | no date | The board's own tap and range numbers (REQ-058, 201) wait for Tier 2 or V4 and V6 (R-13) |

**Decision rule at the freeze (rf-plan 12.4; architect decides):** Tier 0 pickup within 3 dB [A] of the ferrite-only stack lets FU-04 plan fallback 1 (parts and copper over the coil zone), to be confirmed on EVT at Tier 1 or 2. Worse than 3 dB, or no Tier 0 data: copper-free Zone B (the current baseline) and the architect picks fallback 2 (second board) or 3 (wider body, which goes to Matthew). Zone A stays at 15 mm until Tier 1 S11 exists.

**Money:** Part D is CAD 653.56 to 1,188.56 goods (Plan B-T0 forecast 1,882 to 3,485 landed after A1 fell to CAD 39.56, high end CAD 985 over the envelope); Part E adds 673.80 to 893.80 (B-T0-T1 2,657 to 4,602, over the envelope). Matthew's decision, against D-03. Details in `budget.md` and PR-002.

### Critical path to G2 (as of 2026-12-02; ESTIMATE)

G2 review is about 2026-12-23, 21 days away. R-24 (holiday delays) starts 2026-12-18, so the sign-off pack should be ready about 2026-12-16 to leave Matthew a decision window. Architecture work is done (WP-018); what is left is evidence and approvals. Unmet entry criteria, in order of risk to the date:

1. **R3a-F01 (new, Major): the isolation-switch supply breaks P1 standby** (11.6 days typical, 6.0 days maximum, against REQ-305's 14). **Fixed in design (afbc586): route 1, a gated 3V3_ISO rail, P1 141.5 days;** pending REV-003b. electrical-lead and power-engineer have re-run P1 and P2; chief-architect restates O-9b, ADR-0006, X-46, §3.2 and §3.3 if not yet done; REV-003b (WP-043) checks those files. G2 cannot pass, and ADR-0006 and O-9b cannot go to Matthew, until then. Schedule effect: about one working round (ESTIMATE); the pack date of about 2026-12-16 holds if the fix lands by about 2026-12-09.
2. **BOM verified coverage 47.3% (was 35.9%), target 80% (WP-025, FU-02).** Longest item. Recommended as a condition before the EVT purchase request (§9 item 2), so it need not hold G2 if Matthew agrees. The cell is now priced (CAD 38.79, Farnell), which puts the unit BOM at CAD 267.58, CAD 3.58 over REQ-010's trigger; ADR-0019 records it and O-13 decides it. A CPC cell would give about CAD 250.66 to 251.88 [A]: sourcing-scout checks the CPC route to Canada.
3. **WP-014 part 2 (FU-08).** V1b is done for G2 with residuals (Matthew accepts, item 9). The rest (A0, ruling B, TX table, V4, V6, leakage level) is a condition, once the architect rewords its trigger (R3a-F02) so that Parts D and E keep their own gates.
4. **Matthew's G2 list** (item 1 above), then REV-003b. The verification matrix is regenerated from 1.0.2 (5002d8e); its 1.0.3 update is due before the first Proto-A power bring-up (R3a-F07), not at G2.
5. **Defaults apply to the other §9 items.**
6. **Not on the G2 path but shapes G3:** FU-04 (board area, R-27) and FU-03 (coil with metal behind it, R-30) are red or amber and must finish before freeze. FU-04's placement study may start now. **FU-03 part 1 (Tier 0) starts when A0 is acknowledged and Part D is approved, not at G2 and not before; FU-03 parts 2 and 3 start only behind their rulings (section 3a).** The earlier plan (FU-03 may start before G2) conflicted with REQ-417 and is withdrawn.

Done for G2: risks reviewed and architecture §10 applied (REV-003a fix round); STATUS.md is the lead session's.

Critical path for T1 (ESTIMATE durations):

1. **Part availability, then schematic freeze.** The MCU is now the STM32U585ZIT6: 270 units each at Mouser and ST direct, Digi-Key 52 weeks, LCSC out (R-26). The NFC IC is the ST25R3916B-AQET, Active with 1,213 at Digi-Key.ca (R-02 closed). The cell (R-04) and display (R-03) are single-source with open fit or stock. If the MCU or cell cannot be confirmed by schematic freeze (about 2027-02-26), EVT slips by the supplier's lead time. Board area (R-27) is the other item that can move the freeze.
2. **EVT fabrication and shipping.** JLCPCB PCBA about 3 to 4 weeks plus 1 to 2 weeks shipping (ESTIMATE; JLCPCB lead times not opened). Boards in hand about 2027-04-09 if the freeze holds.
3. **EVT bring-up** 4 to 6 weeks, ending at G4 about 2027-05-21.
4. **Parallel legal chain (long pole for verification, not for building).** Until Matthew decides O-5 and ISED answers (V6), NFC, 125 kHz and Sub-GHz can be tested only conducted (REQ-417), so REQ-051, 055, 056, 057, 060, 200, 201, 202, 206, 214 and 215 cannot be fully verified at EVT (REV-002 F47). ISED's reply time is unknown (no data). Matthew's decision on O-5 is the only thing that starts this clock. The VNA and coil route no longer waits for that clock in full: Tier 0 needs only A0, and Tier 1 needs only ruling A's interim form (section 3a); tag reads (Tier 2) still wait.
5. **Approval latency.** Matthew is the single approver for every purchase and gate. Each PR needs a verified-price refresh if it waits past 30 days.

Proto-A is not on the schedule's critical path to G2 if started by about 2026-12-16, but its evidence feeds EVT design (display driver, charger and gauge choice, NFC antenna tuning). Proto-A items that wait on legal checks (Part B, RF) are the ones most likely to slip.

## 4. Milestones (ESTIMATE)

| Milestone | Date | Depends on |
|---|---|---|
| Matthew decides PR-002 Part A (non-RF) and PR-001 Essential | 2026-12-09 | WP-024 verified prices |
| V1b logged; Matthew decides O-1 and O-5 | before any RF purchase | WP-014 |
| Proto-A non-RF kits delivered | about 2026-12-23 | approval; Digi-Key.ca stock was 406 to 3,176 units on 2026-12-02; holiday shipping |
| A0 written, reader FCC ID and IC confirmed, V1b logged for Part D | about 2026-12-14 | WP-014 part 2 (FU-08), sourcing-scout |
| Matthew decides PR-002 Part D (Tier 0 route); last workable date 2027-01-08 | 2026-12-16 | A0; WP-024 prices |
| FU-03 part 1 (Tier 0) result to FU-04 | about 2027-02-12 | Part D delivered; coupons fabricated |
| Matthew accepts ruling A and decides PR-002 Part E (Tier 1) | no date; before any VNA use | FU-08; VN-1 to VN-8 |
| G2 Architecture review | about 2026-12-23 | WP-018 delivered; R3a-F01 fixed and checked in REV-003b (WP-043); BOM 80% and WP-014 part 2 as conditions if Matthew agrees (§9 item 2) |
| Navi dev kit (Part C) price fixed | after WP-007 | WP-007 report |
| EVT schematic freeze | about 2027-02-26 | G2, parts decision |
| G3 Proto-A exit | about 2027-02-12 | bring-up |
| EVT boards ordered | about 2027-03-05 | design review, Matthew's approval |
| EVT boards in hand | about 2027-04-09 | JLCPCB, parts |
| G4 EVT | about 2027-05-21 | bring-up |
| G5 DVT | about 2027-09 | EVT results |
| G6 Release | about 2027-12 | lawyer review |

Bench power supply KA3005PE+ was out of stock at Digi-Key on 2026-12-01 with 1 unit expected 2027-01-18 and a 17-week lead time (PR-001 line 12): not needed before EVT, which is why budget Plan B moves it there.

## 5. What needs Matthew, and by when

| Decision or approval | Needed before | Why |
|---|---|---|
| PR-002 Part A and PR-001 Essential (after WP-024) | Proto-A start (about 2026-12-09) | Nothing arrives otherwise |
| Choose Plan A, B, B-T0 or B-T0-T1 for Proto-A (see `budget.md`; recommended B-T0, bought in steps) | same | Plans A and B-T0-T1 do not fit CAD 2,500; B-T0 fits only at its low end |
| PR-002 Part D (Tier 0 measurement route) | 2026-12-16; last workable date 2027-01-08 | Without it FU-04 freezes on the worst case (R-27, RF-R10); about CAD 654 to 1,189 goods, high end over the envelope |
| Accept the interim ruling A (WP-014 section 13) and decide PR-002 Part E | before any VNA use on a coil or antenna | VNA into an antenna is barred by REQ-417 until then; Part E does not fit CAD 2,500 |
| O-1 accept C1 to C6 | first RF purchase (PR-002 Part B) | REQ-404 |
| O-5 send the ISED enquiry | first RF purchase | starts the legal clock |
| O-7 and O-8, and X-33's reading of REQ-422 (§9 item 15): RF code and the T1 board file stay private until lawyer review | before the first schematic commit | public repo |
| O-6 GPL-3.0 reuse | before MCU firmware work | ADR |
| Architecture sign-off (G2) | about 2026-12-23 | gate |
| Architecture §9 items 1, 2, 8, 9 and 14, plus O-2 and D-09: ADR-0003 to ADR-0018 (ADR-0006 after REV-003b), the two conditions, readings C-01 and C-02, V1b's residuals, RU-1 to RU-10 | G2 (about 2026-12-23; pack ready about 2026-12-16) | ADRs stay Proposed and no EVT schematic work starts |
| Make the 80% BOM-verified criterion and WP-014 part 2 conditions (§9 item 2; trigger reworded under R3a-F02) | before G2 | Decides whether G2 can pass on the date |
| O-6 write fresh (ADR-0018), O-9, O-11 and other §9 items | dates in architecture §9 | defaults apply meanwhile |
