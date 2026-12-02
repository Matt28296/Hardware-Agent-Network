# Hardline program plan

- Owner: program-manager (WP-004). Date: 2026-12-02. Baseline: requirements v1.0 (D-09), T1 first (D-02).
- All dates are **ESTIMATE** unless marked fixed. Confidence falls after the EVT gate: treat 2027-06 onward as order-of-magnitude only.
- Money lives in `budget.md`; risks in `risks.md`; purchases in `purchasing/`. Nothing is ordered or bought without Matthew's approval.
- Next free work-package number: **WP-027**. This register is the only place numbers are issued (requirements §11.1 handed over to it).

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

**G2 Architecture** (needs: WP-005, 007, 008, 009, 010, 011, 018, 019, 020, 021, 022, 023 delivered; WP-012 skeleton; WP-014 part 2)
- ADRs for AA-1 to AA-5 and for the module regulatory domain (REQ-419(c)); compute-interface form chosen (REQ-011).
- T1 block diagram and parts with a second source or a recorded reason, resolving STM32WB55, ST25R3916B, display and cell risks (R-01 to R-04).
- T1 BOM verified-value coverage at 80% or more (WP-015's definition of done; now 42.9%).
- REV-002 actions F36 to F46 applied (WP-023); STATUS.md updated.
- V1b logged again (C6). `risks.md` reviewed.
- Matthew: sign-off; O-1 (accept C1 to C6), O-2 (Musts), O-3, O-6 (GPL-3.0 ADR), O-7 (RF repo); approve or defer PR-001 and PR-002 (these are needed before Proto-A can start, so ask earlier: see section 5).

**G3 Proto-A exit**
- Each subsystem in PR-002 has a dated bring-up note saying which REQ it supports and the result. Lithium rules followed (REQ-409); no over-the-air use of uncertified radios (REQ-417).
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
| WP-004 | program-manager | Plan, risks, budget, PR-002, PR-001 verification and phasing | In progress: plan, risks, budget and PR-002 delivered 2026-12-02. Open: re-verify PR-001 lines (WP-024), tag price REQ-208 | Proto-A start |
| WP-005 | power-engineer | Power budget, protection limits, cell candidates | Open (wave 1, started 2026-12-02) | G2 |
| WP-006 | edge-ai-engineer | Navi benchmark on a Linux dev kit | Open. **Schedule conflict:** needs the Navi dev kit (PR-002 Part C), which cannot be bought before WP-007 reports and Matthew approves. Recommend moving its gate from G2 to G3 (T1 does not run the Navi model) | G2 as written; G3 proposed |
| WP-007 | embedded-linux-engineer | Linux platform survey, tethered Navi dev kit | Open (wave 1, running) | G2 |
| WP-008 | rf-engineer | Sub-GHz plan, NFC and 125 kHz range, chip slot | Open (wave 1) | G2 |
| WP-009 | industrial-designer | Size, display, chip-slot concept | Open (wave 2) | G2 |
| WP-010 | mechanical-engineer | Thermal feasibility, battery bay, durability | Open (wave 2) | G2 |
| WP-011 | security-engineer | Tool specs, fixed-code list, negative tests, threat model | Open (wave 2) | G2 |
| WP-012 | test-engineer | Verification matrix skeleton, Table 8.4a test cases | Open (wave 2) | G4 (skeleton at G2) |
| WP-013 | design-review-board | REV-001 | Done 2026-12-01 | none |
| WP-014 | compliance-engineer | Part 1 done. Part 2: TX limits (V5), V1b at each RF purchase and gate, V4 and V6, standards, leakage criterion (F43) | Part 1 done; part 2 open | V1b: each RF purchase and gate; rest G2 |
| WP-015 | electrical-lead | T1 should-cost BOM | Delivered; definition of done not met (42.9% verified, target 80%); follow-up is WP-025 | G2 |
| WP-016 | chief-architect | Requirements v1.0 and ADR-0002 | Done 2026-12-02 | Phase 1 gate |
| WP-017 | design-review-board | REV-002 | Done 2026-12-02: PASS WITH ACTIONS (0 Blocker, 0 Major, 11 Minor, 6 Note) | Phase 1 gate |
| WP-018 | chief-architect | `docs/architecture.md`, ADRs AA-1 to AA-5 | Open (after wave 2) | G2 |
| WP-019 | electrical-lead | T1 block diagram, parts with second sources, interface spec | Open (wave 1) | G2 (REQ-011 spec by G4) |
| WP-020 | firmware-engineer | MCU firmware architecture, enforcement boundary | Open (wave 1) | G2 |
| WP-021 | compliance-engineer | Name and term IP screen, licence register | Open (wave 2) | before UI strings |
| WP-022 | edge-ai-engineer | Navi behaviour spec and evals | Open (wave 2) | G2 |
| WP-023 | chief-architect | Requirements v1.0.1 with REV-002 actions F36 to F46 | Open (wave 1) | G2 |

### New packages proposed by program-manager (the architect assigns; numbers issued here)

| WP | Proposed owner | Scope | Gate |
|---|---|---|---|
| WP-024 | program-manager with sourcing-scout | Refresh and verify every PR-001 and PR-002 ESTIMATE or UNVERIFIED line (multimeter, power meter, cells with datasheet and UN 38.3 summary, CC1101 module price, NTAG215 tags, IR and iButton parts, a certified NFC reader module per F47). Repeat before any approval if a price is over 30 days old (prices in PR-002 expire 2027-01-01) | Proto-A start |
| WP-025 | electrical-lead with sourcing-scout | Lift T1 BOM verified coverage from 42.9% to 80%: JLCPCB instant quotes (4-layer board, FPC, PCBA), LCSC quantity tables, Mouser pages. The architect decides whether the blocked LCSC pages are opened | G2 |
| WP-026 | test-engineer with electrical-lead | Proto-A bring-up plan: one test note per PR-002 line, with the REQ it proves, pass criteria and the safety steps (cells, current limit, conducted-only radios) | Proto-A start |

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
  B --> D[WP-018 architecture and ADRs]
  C --> D
  D --> G2{{G2 Architecture}}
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

Critical path for T1 (ESTIMATE durations):

1. **Part availability, then schematic freeze.** WP-019 must fix the MCU, NFC IC, display and cell before the G2 review. STM32WB55RGV6 shows stock 0 and 52 weeks at Digi-Key (next 260 units 2027-06-07) and ST25R3916B-AQWT shows stock 0 with 4,000 expected 2028-01-10 (WP-015, 2026-12-01). If neither is available by schematic freeze (about 2027-02-26), EVT slips by the supplier's lead time. This is the longest single-point risk (R-01, R-02).
2. **EVT fabrication and shipping.** JLCPCB PCBA about 3 to 4 weeks plus 1 to 2 weeks shipping (ESTIMATE; JLCPCB lead times not opened). Boards in hand about 2027-04-09 if the freeze holds.
3. **EVT bring-up** 4 to 6 weeks, ending at G4 about 2027-05-21.
4. **Parallel legal chain (long pole for verification, not for building).** Until Matthew decides O-5 and ISED answers (V6), NFC, 125 kHz and Sub-GHz can be tested only conducted (REQ-417), so REQ-051, 055, 056, 057, 060, 200, 201, 202, 206, 214 and 215 cannot be fully verified at EVT (REV-002 F47). ISED's reply time is unknown (no data). Matthew's decision on O-5 is the only thing that starts this clock.
5. **Approval latency.** Matthew is the single approver for every purchase and gate. Each PR needs a verified-price refresh if it waits past 30 days.

Proto-A is not on the schedule's critical path to G2 if started by about 2026-12-16, but its evidence feeds EVT design (display driver, charger and gauge choice, NFC antenna tuning). Proto-A items that wait on legal checks (Part B, RF) are the ones most likely to slip.

## 4. Milestones (ESTIMATE)

| Milestone | Date | Depends on |
|---|---|---|
| Matthew decides PR-002 Part A (non-RF) and PR-001 Essential | 2026-12-09 | WP-024 verified prices |
| V1b logged; Matthew decides O-1 and O-5 | before any RF purchase | WP-014 |
| Proto-A non-RF kits delivered | about 2026-12-23 | approval; Digi-Key.ca stock was 406 to 3,176 units on 2026-12-02; holiday shipping |
| G2 Architecture review | about 2026-12-23 | wave 1 and 2 packages, WP-018 |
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
| Choose Plan A or Plan B for Proto-A (see `budget.md`) | same | Plan A does not fit CAD 2,500 |
| O-1 accept C1 to C6 | first RF purchase (PR-002 Part B) | REQ-404 |
| O-5 send the ISED enquiry | first RF purchase | starts the legal clock |
| O-7 RF code stays private until lawyer review | first RF commit | public repo |
| O-6 GPL-3.0 reuse | before MCU firmware work | ADR |
| Architecture sign-off (G2) | about 2026-12-23 | gate |
