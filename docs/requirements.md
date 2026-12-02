# Hardline requirements

- **Status: v1.0 BASELINE, 2026-12-02. 1.0.1: REV-002 actions applied, 2026-12-02.** REV-002 (`docs/reviews/REV-002-requirements-delta.md`) gave PASS WITH ACTIONS: 0 Blocker, 0 Major, 11 Minor (F36 to F46), 6 Notes (F47 to F52), every action owned and gated. The lead session took that as meeting the condition on Matthew's advance Phase 1 sign-off of 2026-12-02 (D-09), applying no Blocker or Major open as the pass rule; Matthew's confirmation is pending (D-09). O-2 stands at its default (the team-derived Musts stay) until Matthew strikes any. 1.0.1 (WP-023) applies the REV-002 actions this document owns, answers the Notes, and folds in items raised by WP-008, WP-011, WP-012 and WP-022; work for other owners sits in §11 ("REV-002 findings closure"). design-review-board checks 1.0.1 at the architecture-gate review. **1.0.2 (WP-018), 2026-12-02:** clarifications within the baseline's intent from the architecture work (`docs/architecture.md`, ADR-0003 to ADR-0018), listed in "Architecture clarifications (1.0.2)"; anything that would change scope or a Matthew decision is an open item in §10.2 (O-9 to O-11) instead. design-review-board checks 1.0.1 and 1.0.2 at the architecture-gate review (REV-003). **1.0.3 (WP-018 revision 2, the REV-003 fix round), 2026-12-02:** REQ-321 reworded as rules the MCU can enforce, with IR in the emitter arbiter; REQ-352 adds TPU for flexible parts; Table 8.4a gains row A14 (arming the shielded-enclosure test); the design-path changes for REQ-314, 315, 071, 072 and 085 are recorded in "REV-003 fixes (1.0.3)". REQ-609's cold limit and the T1 BOM's overrun of the §9.1 range are open decisions O-12 and O-13, not edits; O-9 is restated as O-9a and O-9b; O-14 asks Matthew to accept WP-014's interim ruling on VNA stimulus. design-review-board checks 1.0.3 in the REV-003 delta review.
- Version 1.0.4, 2026-12-02 (v1.0 baselined from 1.0-rc1 the same day; 1.0.1 to 1.0.4 the same day). Replaces DRAFT v0.1 of 2026-12-01, including that day's §8.5 chip expansion.
- Owner: chief-architect (WP-002 for v0.1; WP-016 for v1.0; WP-023 for 1.0.1; WP-018 for 1.0.2; WP-018 revision 2 for 1.0.3)
- Inputs: `docs/PROJECT_BRIEF.md`, `docs/requirements-interview.md`, `docs/compliance/codename-hardline.md`, `CLAUDE.md`; Matthew's baseline decisions of 2026-12-02 (§10, `docs/decisions/ADR-0002-baseline-decisions.md`); `docs/reviews/REV-001-requirements.md`; `docs/reviews/REV-002-requirements-delta.md`; `docs/compliance/WP-014-legal-status-canada.md`; `bom/t1-should-cost.md` (WP-015); `docs/purchasing/PR-001-starter-tools.md`; `docs/budget.md`; for 1.0.3, `docs/reviews/REV-003-architecture.md` and the files its fix round changed (§12, S15)
- "Hardline" is a working codename, not a product name (WP-001: LOW risk as a codename, HIGH risk as a brand).

## Changes from v0.1 to v1.0

- **Matthew's decisions (§10, ADR-0002).** Q1 to Q8 answered on 2026-12-02 and folded in: REQ-202 (chip slot) and REQ-220 (reserved slot contacts) are now Musts; T3 video is 1080p60 as a Must, with 4K60, touchpad and headset jack as Shoulds (REQ-109, 121, 260, 261); Canada (ISED) is the only prototype region (AS-02, REQ-400); the Proto-A envelope of CAD 2,500 is recorded with its overrun rule (§9.2).
- **Legal (REV-001 F01, F02; WP-014).** REQ-404 rewritten: buying Sub-GHz, NFC and 125 kHz hardware and enabling transmit wait for check V1b and Matthew's sign-off, and functions are barred in every band. New REQ-417 (no over-the-air transmission from uncertified radios until a legal basis is recorded), REQ-418 (receive features), REQ-420 (lab test mode conducted only), REQ-422 (lawyer review before publishing RF firmware or giving or selling a unit). §8.9 note replaced; TX limits table defined (default deny; 868 MHz receive-only in Canada).
- **Safety and enforcement.** REQ-084 (rolling-code, hopping-code, encrypted and unclassified captures are view-only), REQ-419 (enforcement boundary in the MCU), REQ-172 with Table 8.4a (confirm gate by action and initiator), REQ-314 to 318 (lithium protection), REQ-319 (VBUS over-voltage), REQ-320 (brown-out), REQ-085 and REQ-608 (GPIO short and ESD protection), REQ-512 (recovery that cannot be bricked), REQ-464 (no traffic the device starts on its own), REQ-465 (offline key backup).
- **Consistency.** REQ-006 now rests on a parity table built from S2 (Table 7.3a) and REQ-007 on a dated toolset table from S1 (Table 8.2a); REQ-080 and REQ-451 reconciled by data class (Table 8.10a); every mixed-priority ID split (F15); measurable wording (F16); §7.2 regenerated from §8 and checked by script.
- **IP.** §5.1 separates internal working terms (Navi, battle chip, jack-in, PET) from product-facing names, which must be original (REQ-421). Matthew picks the final names at the brand step (O-4).
- **Cost.** §9.1 defines the unit BOM and is checked against WP-015 (T1 prototype range now CAD 160–220). §9.2 is rebuilt on PR-001's tool list with one phase per item; totals recomputed.
- **Housekeeping.** §10 is a decisions table with open items marked; §11 is a work-package register that matches what exists (WP-001 to WP-016) plus Phase 2 packages; use cases UC-12 to UC-16 and a cross-cutting row added; source codes BD, REV-F and LEG added.
- **Priority and verification changes to existing IDs.** REQ-202 and REQ-220 S → M (D-06, D-08); REQ-167 C → M on T2 and T3 (F15: listening only while push-to-talk is held is a privacy rule); REQ-107 T2 C → – (its T2 clause, USB Ethernet adapters, moved to REQ-120). Verification methods changed where the wording became measurable: REQ-076, 080, 104, 167, 201, 220, 252, 259, 401, 404.
- **Counts.** v0.1 had 191 requirements (184 reviewed in REV-001, plus REQ-214 to 220 from the chip expansion). This candidate has 229: all 191 kept with their IDs, none deleted or renumbered, and 38 new (REQ-011, 083 to 087, 120 to 124, 172 to 174, 221, 264, 265, 313 to 320, 417 to 422, 464, 465, 512 to 514, 608, 609). Musts per tier: T1 118, T2 148, T3 154 (v0.1: 96, 122, 128). 39 Musts carry an [A] value (v0.1: 28); 70 requirements in all carry one, each with an owner in §11.3. Every requirement traces to a use case or the cross-cutting row (§6).

## REV-001 findings closure

"Closed" means this document now does what the finding asked; REV-002 confirms. "Assigned" names the work package that holds the remaining work (§11).

| Finding | Sev. | What changed | Where | Status |
|---|---|---|---|---|
| F01 | Blocker | REQ-404 rewritten as WP-014 §9 proposes: RF purchases and transmit features wait for check V1b (no order under RA s.5.01) and Matthew's sign-off; V1b repeated at each gate; rolling-code, relay and carrier transmission barred in every band. §8.9 note replaced with RA s.4(5), 5.01, 5.02 and CC s.333.2, their in-force dates and the 2026-11-01 explanation. WP-014 conditions C1 to C6 recorded | REQ-404; §8.9 notes; AS-08 | Closed in the document. Matthew's acceptance of "F01 cleared with conditions" is open decision O-1; until then REQ-404 acts as a legal hold on every RF purchase |
| F02 | Major | New Must: no over-the-air transmission from radios without ISED certification until the legal basis is recorded; conducted tests only until then, including NFC and 125 kHz reading. New Must for receive features. No FCC clause needed (D-04) | REQ-417, 418; AS-09 | Closed in the document; legal basis (V4, V6) assigned to WP-014 part 2 |
| F03 | Major | New Must: only captures positively classified as fixed-code can be retransmitted; rolling-code, hopping-code, encrypted and unclassified raw captures are view-only. REQ-402 gets a negative test suite. UC-02 "fob" now "fixed-code remote" | REQ-084, 051, 402; UC-02 | Closed; protocol list and classification method assigned to WP-011 |
| F04 | Major | New Must for the enforcement boundary: tool radios only on the MCU, confirm button read only by the MCU, module regulatory domain fixed against root, third-party radios outside the claim. Verified by bypass attempts as root. REQ-116 limited to receive-only hardware | REQ-419, 116, 159, 400 | Closed; design assigned to WP-020 and an ADR in WP-018 |
| F05 | Major | New Must with an action-by-initiator table, one test case per cell; the tool requirements point at it | REQ-172, Table 8.4a; REQ-051, 056, 057, 060, 063, 067, 076, 081, 158, 159, 205 | Closed; test cases assigned to WP-012 |
| F06 | Major | D-07 applied. REQ-006 now names its exceptions by REQ ID with reasons; §7.3 rebuilt from S2 (re-read 2026-12-02); gaps Q7 did not name proposed as T3 Shoulds; §7.2 aligned | REQ-006; Table 7.3a; REQ-106, 109, 110, 121 to 124, 260, 261, 265, 313 | Closed; the proposed exceptions are open decision O-3 (not blocking) |
| F07 | Major | REQ-007 now points at Table 8.2a (S1, re-read 2026-12-02); each item maps to a REQ with its own priority; excluded items carry reasons | REQ-007; Table 8.2a; REQ-055, 060, 063, 067, 083, 086, 087 | Closed; blank types and decoders detailed in WP-011 |
| F08 | Major | Data classes: captures and dumps encrypted at rest; IR codes, scripts and routines plain; every class exportable as documented human-readable files on request | REQ-080, 082, 451, 510; Table 8.10a | Closed |
| F09 | Major | REQ-156 limited to Navi data. New Must: the device starts no traffic of its own unless Matthew opts in per item. Cloud requests need no press each (turning cloud mode on is the consent); tool actions still need the gate | REQ-156, 157, 158, 464; Table 8.4a | Closed |
| F10 | Major | New Musts (a) to (e), each verified by fault injection on the current-limited supply; REQ-171 stays the Navi's warning on top | REQ-314 to 318 | Closed; limits from WP-005 |
| F11 | Major | ESD parts at every external connector and exposed contact, chip-slot contacts included; GPIO short survival; VBUS over-voltage protection. REQ-606 stays a Should, tested at DVT | REQ-608, 085, 319, 220, 606 | Closed |
| F12 | Major | Naming table (internal working terms against proposed product-facing names); new Must for original, screened user-facing terms; REQ-209 and REQ-412 aligned | §5.1; REQ-421, 209, 211, 412 | Closed in the document; screen assigned to WP-021; final names are open decision O-4 at the brand step |
| F13 | Major | §9.2 rebuilt from PR-001: one tool list, one phase per item, oscilloscope and EVT tools in EVT. Proto-A about CAD 2,400–4,300; envelope CAD 2,500 recorded with the overrun rule | §9.2; D-03 | Closed in the document; dated quotes, phase confirmation and lower-cost picks assigned to WP-004 |
| F14 | Minor | §11 renumbered to match what exists; [A] tags that pointed at WP-003 now point at WP-014 | §11; REQ-407, 408, 410, 603; §8.9 notes; §9.3 | Closed; the register moves to `docs/plan.md` (WP-004). STATUS.md is the lead session's |
| F15 | Minor | Split: REQ-055 → 083, 107 → 120, 109 → 121, 167 → 173, 170 → 174, 208 → 221, 302 → 313, 600 → 609. REQ-008 now "should"; REQ-010 reworded; verb rule stated in "How to read" | as listed; REQ-008, 010 | Closed |
| F16 | Minor | D3 wording adopted (numbers marked [A]) | REQ-050, 073, 076, 100, 157, 201, 204, 209, 252, 259, 303, 305 (P2), 307, 603 | Closed |
| F17 | Minor | REQ-104 is now an accelerator the Navi runtime supports; performance stays in REQ-154. REQ-259 gets its own Must floor so it no longer passes on a Should | REQ-104, 259 | Closed |
| F18 | Minor | Indicator limited to MCU-driven tool activity; Wi-Fi, Bluetooth and cellular get separate radio-on icons | REQ-256, 264 | Closed |
| F19 | Minor | Lab test mode moved to its own Must: owner action plus gate, conducted only, time-out, logged, unreachable from the Navi, apps, chips, Linux and USB | REQ-405, 420, 216 | Closed |
| F20 | Minor | Recovery path that cannot be bricked; brown-out reset and safe state; REQ-506 split so T1 is not asked to power-cycle a Linux domain | REQ-512, 320, 506, 513 | Closed |
| F21 | Minor | Compute-interface spec in `docs/interfaces/` before the T1 EVT gate; tethered link as a T1 Should; §7.5 point 1 says power scales per tier | REQ-011, 514; §7.5 | Closed; spec assigned to WP-019, protocol to WP-020 |
| F22 | Minor | REQ-455: each owner can enrol their own signing key if units are ever given or sold. GPL-3.0 reuse is open decision O-6, to be recorded in a Phase 2 ADR | REQ-455, 411; §10 | Closed in the document; O-6 open |
| F23 | Minor | UC-12 to UC-16 and a cross-cutting row added; Musts with only team-derived sources listed for Matthew to accept | §6; O-2 | Closed in the document; O-2 open |
| F24 | Minor | §7.2 regenerated from §8 and checked by script | §7.2 | Closed |
| F25 | Minor | Unit BOM defined (parts plus PCB and assembly share of a 5-board run); separate EVT board line dropped; DVT upper bound raised; REQ-010 reworded | §9.1, §9.2; REQ-010 | Closed |
| F26 | Minor | REQ-070's power outputs marked [A] and sourced DER; REQ-071 gets a total-current limit | REQ-070, 071 | Closed; limits from WP-005 |
| F27 | Minor | REQ-150 defines the Navi's "voice" on T1 (written style and sounds, no speech); "v1" removed | REQ-150, 167, 173 | Closed |
| F28 | Minor | Offline key backup; factory reset states what it erases and never weakens boot security | REQ-465, 460 | Closed |
| F29 | Minor | REQ-401 verified by Test with negative cases from every initiator; REQ-402's test list owned by security-engineer | REQ-401, 402 | Closed; test list assigned to WP-011 |
| F30 | Note | S1 re-read 2026-12-02: Sub-GHz TX power "−20 dBm max" recorded as a reference for WP-008 and the TX limits table, not as a requirement | Table 8.2a note; §12 S1 | Answered |
| F31 | Note | The §9.1 T3 range is used only after WP-007 checks that the price-anchor module brings out the T3 I/O | §9.1; WP-007 | Assigned to WP-007 |
| F32 | Note | T1's Navi is scripted and animated only, with no voice or text conversation: stated in §7.1 and D-01 | §7.1; D-01 | Answered |
| F33 | Note | ASA on the open-frame MK3, PETG near a heatsink, metal near antennas and ferrite under the slot added to the WP-008 and WP-010 scopes | §11 | Assigned to WP-008, WP-010 |
| F34 | Note | Dev-kit cells bought with a datasheet and UN 38.3 summary [A] and stored part-charged: added to the WP-004 scope | §11 | Assigned to WP-004 |
| F35 | Note | REQ-416's reason reworded. STATUS.md is the lead session's. Briefs for WP-001 to WP-003 added to the WP-004 scope | REQ-416; §11 | Closed; briefs assigned to WP-004 |

## REV-002 findings closure (1.0.1)

Applied in 1.0.1 (WP-023) as REV-002 proposed, unless a row says otherwise. "Closed" means this document now does what the finding asked; design-review-board confirms at the architecture-gate review. "Assigned" names the work package that holds the rest (§11).

1.0.1 counts: 231 requirements. All 229 from v1.0 are kept, none deleted or renumbered, and 2 are new (REQ-222, 515). Musts per tier: T1 120, T2 150, T3 156 (v1.0: 118, 148, 154), because REQ-207 and REQ-459 are now Musts. 72 requirements carry an [A], 41 of them Musts (v1.0: 70 and 39), because REQ-417 and REQ-513 gained one. The O-2 list is unchanged at 37.

| Finding | Sev. | What changed in 1.0.1 | Where | Status |
|---|---|---|---|---|
| F36 | Minor | REQ-400 scoped. (a) The MCU-enforced, default-deny TX limits table covers every MCU-domain radio, reader fields included. (b) Wi-Fi, Bluetooth and cellular comply through REQ-419(c); choosing a channel inside the fixed domain is allowed. (c) IR and iButton are outside the table, under REQ-401 and Table 8.4a. Glossary, A10 and TX limits notes aligned | REQ-400, 419; §5; Table 8.4a A10; §8.9 notes | Closed; reader-operation rows assigned to WP-014 part 2 |
| F37 | Minor | Export and transfer clause added as proposed; Table 8.10a aligned | REQ-156; Table 8.10a | Closed |
| F38 | Minor | New REQ-419(e): the MCU verifies MCU firmware and the TX limits table, never Linux or a USB host, and neither can drive the MCU's boot strap or reset lines; the physical recovery paths are owner paths outside the region-lock claim; the bypass test now includes flashing from root and from a USB host. REQ-455, 500 and 512 aligned | REQ-419, 455, 500, 512 | Closed; mechanism assigned to WP-020 and the WP-018 ADR |
| F39 | Minor | Charge-temperature cut-off in hardware, at power-on defaults, with MCU firmware absent, hung or in reset; fault injection with the MCU held in reset | REQ-316, 317 | Closed; part check assigned to WP-005 |
| F40 | Minor | Replay only of captures made by Matthew's units or signed with his key; imported signals and signals from chips without his valid signature are view-only until re-captured. The MCU enforces this (REQ-419(a)) | REQ-051, 082, 215, 419 | Closed; negative test assigned to WP-011 |
| F41 | Minor | (a) Row A11 as proposed, plus Gate from Linux for MCU-domain raw capture, which the proposal left open. (b) REQ-459 raised to Must. (c) Row A13: turning cloud mode off is Free from the UI and the Navi; A9 now covers turning it on (A12 went to WP-011's SPI flash and header power row, see the next table). (d) iButton write added | Table 8.4a; REQ-157, 256, 418, 459, 462 | Closed; new cells assigned to WP-012 |
| F42 | Minor | REQ-404 covers RF test equipment that can receive or transmit in its bands; REQ-417 keeps transmit-capable test equipment out of antennas until WP-014 records a basis; §9.2 tool rows tagged | REQ-404, 417; §9.2 | Closed in the document; test equipment assigned to WP-014 part 2, before PR-001 is approved |
| F43 | Minor | Criteria added: REQ-417 leakage level, an interim [A] value from WP-008 (see the next table); REQ-318 temperature rise of at most 10 K over 10 min [A]; REQ-420 shielded-chamber wording, with where it is used verified by inspection; REQ-513 detection and power-cycle times [A] | REQ-318, 417, 420, 513 | Closed; values assigned to WP-014 part 2 (before the first conducted test), WP-005 and WP-020 |
| F44 | Minor | REQ-207's signing clause raised to Must, its restricted mode split into REQ-222 (Should). REQ-504's microSD clause split into REQ-515 (Should) | REQ-207, 222, 504, 515 | Closed |
| F45 | Minor | Interim fix: Proto-A's 15–25% shipping and duties applied to the EVT tools and the DVT pre-compliance kit; totals restated as REV-002 D4 computed | §9.2 | Closed in the document; one basis with dated quotes assigned to WP-004 |
| F46 | Minor | §10.2 no longer says nothing was needed at the gate: O-2 was, and its default was applied at baseline. D-09 records that Matthew's confirmation is pending | §10.1 D-09; §10.2 O-2 | Closed in the document. STATUS.md and Matthew's answers: lead session (outside WP-023) |
| F47 | Note | EVT verification hold recorded for every over-the-air read, emulation or transmission test; the ISED enquiry (O-5) is needed before the first RF purchase request | §7.5; O-5 | Answered; certified NFC reader module for Proto-A chip work assigned to WP-004 (priced in WP-024, `docs/plan.md`); shielded-box tag reads to WP-014 part 2 |
| F48 | Note | REQ-400(a) covers any radio built into the MCU, so default deny keeps it off; the TX limits notes say so | REQ-400; §8.9 notes | Assigned to WP-019 (record the choice; update WP-015's hold note) |
| F49 | Note | The chip-slot contacts give no access to a bus that carries charger, fuel-gauge or protection settings | REQ-220 | Assigned to WP-019 (bus) and WP-011 (active chips in the threat model) |
| F50 | Note | REQ-419(c) is revised under change control, not waived, if no module allows it | REQ-419 | Assigned to WP-018 (module, mechanism, boundary with (d)) |
| F51 | Note | The lawful-use policy covers Canada-only use of transmit features | REQ-401 | Assigned to WP-014 part 2 |
| F52 | Note | (a) O-7's default now reads: RF schematics, RF layout and RF firmware go to a private repository or branch until REQ-422 is met. New O-8 puts the charter repo-layout change to Matthew; `CLAUDE.md` is unchanged. (b) ADR-0002's price-gap figures. (c) Work-package briefs | §10.2 O-7, O-8; §11 | Answered. O-7 and O-8 open for Matthew; (b) in WP-018; (c) in WP-004 |

### Items from other work packages folded into 1.0.1

Phase 2 deliverables raised these while WP-023 ran. This document rules where it owns the text; the rest goes to a work package (§11).

| Raised by | Item | Ruling in 1.0.1 | Where | Remaining owner |
|---|---|---|---|---|
| WP-012 (`docs/test/verification-matrix.md` §6) | REQ-417 gives no leakage level, so no criterion can be written | Interim level adopted as [A], from rf-engineer's proposal (WP-008, `docs/hardware/rf-plan.md` D-RF8): at most −70 dBm EIRP at 1 m in any 1 kHz bandwidth for Sub-GHz; no carrier detectable at 30 cm for 13.56 MHz and 125 kHz | REQ-417 | WP-014 part 2 confirms or replaces it before the first conducted RF test |
| WP-012 | REQ-420's accredited-lab clause has no criterion | The device behaviours are verified by test; where the mode was used (a conducted set-up, or a shielded chamber at an accredited lab) by inspection of each use's record | REQ-420 | WP-012 updates the criterion. Hardware enforcement (an antenna disconnect, WP-011 X-2) stays with WP-008 and WP-020 |
| WP-011 (`docs/security/tool-specs.md` §10, D-E to D-G) | Rows A11 and A12; origin rule in REQ-051 and REQ-082 | A11 as REV-002 F41(a). A12 adopted as proposed: SPI flash write or erase, and turning on a header power output, Free from the UI and Gate from every other initiator. Turning cloud mode off is A13. Origin rule as F40 | Table 8.4a; REQ-051, 072, 073, 082 | WP-012 adds the cases; WP-020 implements |
| WP-011 (`docs/security/threat-model.md` §8) | Proposals G-1 to G-13 | Covered here: G-3's REQ-207 part, G-7, G-8 apart from the Navi-transfer gate, and G-10 | — | WP-018: chief-architect rules on the rest before the architecture-gate review |
| WP-022 (`docs/navi/behaviour-spec.md` PRIV-03, §10 item 7) | Tighten A7 for cloud payloads | A cloud request carries only the current session's conversation and the memory categories Matthew allows; Secrets and Captures class data, tool-log parameters and audio never go to the provider; anything more needs the gate. Widening what cloud mode sends is a security setting (A9) | REQ-156, 157; Table 8.4a A7, A9; Table 8.10a | WP-022 (behaviour spec and E-PRIV evals) |
| WP-022 (`docs/navi/t1-scripted-navi.md` D10) | Does REQ-250's 20 fps apply in idle? | ≥ 20 fps applies while an animation plays, idle animations included; still images are allowed between animations; nothing is drawn with the screen off | REQ-250 | WP-005 puts the animation duty cycle in the power budget |
| WP-008 (`docs/hardware/rf-plan.md` §6, RF-R2) | Does REQ-058's 30 mm [A] stay? | Yes. REQ-058 stays a Should with both figures [A], as rf-engineer recommends; a different figure comes back as a requirements change, with the measurement | REQ-058 (unchanged) | WP-008 measures; over-the-air tag reads wait for REQ-417 or WP-014's shielded-box view |

## Architecture clarifications (1.0.2)

From WP-018 (`docs/architecture.md`, ADR-0003 to ADR-0018). Each row states how an existing requirement is read, records a value a work package set for an [A] placeholder, points at an ADR, or adds a requirement derived from existing Musts. Changes of scope or of a Matthew decision are open items O-9 to O-11 (§10.2), not edits. design-review-board checks these at REV-003.

1.0.2 counts: 232 requirements. All 231 from 1.0.1 are kept, none deleted or renumbered, and 1 is new (REQ-321). Musts per tier: T1 121, T2 151, T3 157. 73 requirements carry an [A], 42 of them Musts (1.0.1: 72 and 41). The O-2 list grows from 37 to 38 (REQ-321, source DER). No priority or verification method of an existing ID changed.

| # | Raised by | Ruling in 1.0.2 | Where | Basis |
|---|---|---|---|---|
| C-01 | WP-027 (ui-architecture U4); WP-022 D10 | The ≥ 20 fps applies to the Navi's companion region while an animation plays; on T1 that region is at most 120 × 120 pixels [A: WP-027]. Screen changes and menus are not animations and have no frame-rate floor | REQ-250 | A full-screen redraw at the panel's specified clock takes about 82 ms (12 fps): ui-architecture §6; ADR-0005, ADR-0010 |
| C-02 | WP-027 decision 2 | With the screen on, a press answers on the screen within 100 ms; with the screen off or asleep, the status LED answers within 100 ms and the screen shows a picture within 300 ms [A] | REQ-253 | A panel whose rail is gated in standby needs about 219 ms to its first picture (ui-architecture §7.4) |
| C-03 | WP-005 (power-budget §2, §7); WP-008 D-RF7 | New derived Must: one of NFC field, 125 kHz field and Sub-GHz transmission at a time (the RF arbiter), and sustained loads within the power budget, so the peak battery current with a 20% margin stays under the cell protection's lowest over-current trip | REQ-321; §6 XC row | Without the arbiter the all-on corner is 2.09 A with margin against a 2 A trip; with it, 1.70 A (ADR-0013, ADR-0014) |
| C-04 | WP-005 (power-budget §5) | REQ-072's limits recorded as WP-005's values (200 mA at 3.3 V and 250 mA at 5 V typical), still [A] until bench-verified | REQ-072 | TPS2553 limit fit to its datasheet points |
| C-05 | WP-011 threat model G-2 | The MCU builds and draws each prompt from the action's structured fields; outside text appears only in a labelled area; parameters are frozen when the prompt appears and the action that runs is the one shown | REQ-159 | ADR-0011; firmware architecture §6.1; threats GT-2, GT-6 |
| C-06 | WP-011 G-11 | Content saved to the Navi's memory stays marked as external and is never an instruction; ability chips and the packs they unlock carry content only, never a tool or a permission | REQ-160, 203 | Threats NV-4, NV-6; firmware architecture §9.4 |
| C-07 | WP-011 G-8 (Navi-transfer part) | Moving the Navi to another device needs the confirm gate on both devices and mutual device authentication; the chip alone is never enough | REQ-217; Table 8.4a A7 (UI cell) | Threat CH-7 |
| C-08 | WP-011 G-12 and X-3 | Radio checks in the self-test are receive-only or conducted and never use the lab test mode | REQ-555 | REQ-417, 420 |
| C-09 | WP-020 decision 5 | On the MCU the Navi and Linux arrive over the same REQ-505 link and are one initiator class; A13's Linux cell becomes Free (turning cloud mode off only reduces what leaves the device); a note states where each cell is enforced | Table 8.4a A13 and notes | Firmware architecture §5.2, §5.3; ADR-0008 |
| C-10 | WP-027 decision 3 | "A tool" in REQ-258 means its landing screen | REQ-258 | `software/ui/tools/nav_check.py`: 3 presses with wrap-around |
| C-11 | WP-005, WP-020 | Values set for [A] placeholders: REQ-307's margin 0.2 V; REQ-513's detection after 10 s without a heartbeat, then REQ-005's shutdown request and 10 s force-off. Both stay [A] | REQ-307, 513 | power-architecture §7; firmware architecture §8.1 |
| C-12 | WP-018 | Pointers: REQ-419(c) and (d) to ADR-0017; §7.3 item 3 to ADR-0016; §7.4 gains a Phase 2 result column; the P2 duty cycle to WP-005's budget | REQ-419; §7.3; §7.4; §8.7 battery-life table | ADR-0012 to ADR-0017 |
| C-13 | WP-018 | Open items O-9 (REQ-071 against REQ-085), O-10 (REQ-419(c) fallback) and O-11 (security priority raises) added; O-6 points at ADR-0018; REQ-321 joins the O-2 list | §10.2 | `docs/architecture.md` §9 |
| C-14 | WP-018; R-20 | WP-018 delivered; WP-006 moves to the Proto-A exit gate (T1 does not run the Navi model); follow-up packages are listed in `docs/architecture.md` §11 for program-manager to number | §11 | `docs/plan.md` §2 |

Not changed in 1.0.2, on purpose: REQ-071 (O-9 decides); the obligation in REQ-419(c) (O-10 decides, at the T2 architecture step); the priorities of REQ-221, 454 and 457 (O-11); REQ-316 and 317 (met by ADR-0013's design); REQ-319 (the VBUS ESD part is open, `docs/architecture.md` X-19).

## REV-003 fixes (1.0.3)

From WP-018 revision 2, the architect's share of the REV-003 fix round (`docs/reviews/REV-003-architecture.md`: FAIL, 0 Blocker, 6 Major). Each row rewords a requirement under change control, records a reading, or records what changed in the design path of an existing Must. Scope changes and Matthew's decisions are open items (O-9a, O-9b and O-12 to O-14 in §10.2), not edits. The only Must whose text is widened is REQ-352: its [A] material list takes the value WP-010's enclosure design set (C-20), as REV-003 R3-F11 asked; no Must is relaxed otherwise. design-review-board checks these rows in the REV-003 delta review. The closure of every finding, R3-F01 to R3-F24, is in `docs/architecture.md` §12.4.

1.0.3 counts: 232 requirements, unchanged; none added, deleted or renumbered. Musts per tier: T1 121, T2 151, T3 157. 73 requirements carry an [A], 42 of them Musts. The O-2 list stays at 38. No priority or verification method changed. Table 8.4a has 14 rows (A14 added).

| # | Finding | Change in 1.0.3 | Where | Basis |
|---|---|---|---|---|
| C-15 | R3-F04 | REQ-321 reworded as rules the secure world enforces from switch states and fixed worst-case values: (a) the emitter arbiter now includes IR transmission; (b) on T1, the 125 kHz field and the 5 V header output are never on together; (c) on T1, microSD writes, the vibration motor and the speaker are refused while the NFC field or IR transmission is on; (d) a load is switched on only if the worst-case sum for its rail stays within the rail's sustained limit, counting header outputs at their worst-case trips and header signal pins at their worst-case source current. The peak-current condition becomes an outcome checked by analysis at REQ-072's worst trips and the loaded cut-off voltage. The 1.0.2 wording ("hold sustained loads within ... 300 mA ... 600 mA") could not be enforced: firmware can switch a header output but cannot cap what an accessory draws | REQ-321 | power-architecture §4b; power-budget §2, §9; firmware architecture §7.4; ADR-0013, ADR-0014. The worst corner allowed is the NFC field: 1,879 mA with the 20% margin at 3.0 V in the committed budget, and 1,924 mA re-based to the STM32U585 and the Orient backlight; 1,549 and 1,594 mA with rule (c). Rule (d) alone bounds every allowed combination at 1,687 mA (1,868 mA at 80% converter efficiency) against the PCM's 2,000 mA (architect's re-base, `docs/architecture.md` §3.3) |
| C-16 | R3-F01, R3-F07 | REQ-314: text unchanged; design path changed. The cell's limits are 1,000 mAh typical and a 1,000 mA maximum charge current (the 1,320/1,400 mAh and 1,980 mA of the first pass were another pack's table). The ILIM ceiling is resized to 750 ohm: worst-case charge current 0.873 A with the charger at its power-on defaults, 87% of the maximum. While firmware runs, REQ-314 also relies on the ceiling staying enabled: one firmware writer holds EN_ILIM at 1, ICHG at or below 960 mA and IINLIM at or below 500 mA, and the charger's OTG pin is tied to GND. Varta's written confirmation of the limits is still open | REQ-314 | power-architecture §1, §4a, §6, §9; power-budget §1, §6; firmware architecture §12.2; ADR-0013 |
| C-17 | R3-F02 | REQ-315: text unchanged; design path changed. The thermistor check now covers every state the MCU runs in: SYS_MIN is set to 3.0 V at every boot and after any charger reset, so the charger's ADC reads the thermistor down to the 3.2 V stop; standby samples every 60 s; the boot stage and the recovery image run the same check. The hot stop is at about 58 °C (at or below 60 °C at every tolerance corner). The ADC saturates at about −6.5 °C, so the device stops there, inside the cell's −10 to +60 °C rating: REQ-315 is met on the safe side and REQ-609 (−10 °C, Should) is not (O-12). Residual: no cut-off if the MCU cannot run (`docs/architecture.md` X-06) | REQ-315; REQ-609 through O-12 | power-architecture §4a; power-budget §8; firmware architecture §12.3 to §12.7; ADR-0013 |
| C-18 | R3-F03 | REQ-071 and REQ-085: texts unchanged. REQ-085's "in any pin state" and REQ-071's "tolerate 5 V inputs" are read as including the device off (ship mode, a flat or disconnected cell, power-up), when the MCU's 5 V-tolerant pins are limited to 4.0 V; REQ-085's test adds those states. The design meets this reading with two isolation switches (O-9b (i), recommended and the default until Matthew answers). O-9 is restated as O-9a (20 mA drive with the device on) and O-9b (5 V while off) | REQ-071, 085; §10.2 | part-selection §8.3 to §8.6; ADR-0006 |
| C-19 | R3-F01 item 4 | REQ-072: text unchanged. Its limits (217 and 268 mA worst trips) were re-checked against the correct cell sheet: the PCM's 2.0 A minimum trip is on it, so they stand | REQ-072 | power-budget §2; power-architecture §9 |
| C-20 | R3-F11 | REQ-352: TPU added for flexible printed parts (the bumper band and the Confirm guard), recording the value WP-010's enclosure design set for this [A]. The material list stays [A], and mechanical-engineer confirms it at the EVT print coupon. TPU is printed on the MK3, needs no glue and is not metal- or carbon-filled (REQ-353) | REQ-352 | `docs/mechanical/t1-enclosure.md` §6 |
| C-21 | R3-F13 | Table 8.4a row A14: arming the shielded-enclosure test is a UI action with an owner action and the gate, barred from every other initiator, like A8. It grants nothing until compliance-engineer marks a TX-table row `shielded-ok` | Table 8.4a A14; enforcement note | firmware architecture §7.3, §14.1 item 21; rf-plan §12.5; ADR-0014 |
| C-22 | R3-F03, F05, F09; follow-on of R3-F02 | Open items: O-9 restated as O-9a and O-9b; O-12 (REQ-609's cold limit on T1); O-13 (T1 unit BOM of CAD 244.65 against the §9.1 range's CAD 220, under REQ-010's CAD 264 trigger); O-14 (accept WP-014's interim ruling on VNA stimulus inside the shielded enclosure as REQ-417's basis for that use) | §10.2 | `docs/architecture.md` §9 |

Not changed in 1.0.3, on purpose:

- REQ-609, and the §9.1 T1 range with REQ-010: Matthew decides (O-12, O-13). Neither is relaxed here.
- REQ-071's 20 mA and REQ-085's text: O-9a and O-9b decide. O-9b (ii) would amend both for the off state.
- REQ-417: WP-014 §13 records an interim basis for VNA stimulus under the existing wording ("until WP-014 records a legal basis for that use"). Matthew's acceptance is O-14.
- REQ-305: P2 holds at the defined profile (10.1 h worst case in the committed budget and 9.2 h in the architect's re-base, against 8 h). Its sensitivity cases fall under 8 h, so the backlight current and the NFC duty are measured in Proto-A and EVT (`docs/architecture.md` §3.3).
- REQ-304 (Should): 3.07 h in the one worst corner, 4 minutes over. Bench measurement verifies it.
- REQ-319: the VBUS clamp is still open; the TVS2200 is a candidate (`docs/architecture.md` X-19).
- REQ-404: check V1b is recorded complete for G2 with named residuals (WP-014 §12). It is repeated on every RF purchase day.

## How to read this document

- Requirements say what the product must do, not how. Parts, the SoC and the board split are Phase 2 decisions. Where a tier depends on an architecture choice, the assumption is stated in §7.4 and flagged for Phase 2.
- **[A]** marks an ASSUMPTION: an architect's estimate, or a number or standard not verified from a source opened for this document. The work package named inline, or in §11.3, confirms or replaces it.
- Priority per tier: **M** Must, **S** Should, **C** Could, **–** not in that tier.
- Verbs: "shall" where the highest tier priority is M, "should" where it is S, "could" where it is C. Where a lower tier carries S or C, the same statement is a Should or Could for that tier. A clause that names tiers ("on T2 and T3, ...") applies only to those tiers.
- Verification: **T** Test, **A** Analysis, **I** Inspection, **D** Demonstration.
- IDs are grouped in blocks of 50 per area and are never reused or renumbered. Gaps are retired or never-issued numbers and stay empty. A new requirement takes the next number after the highest ID in its block.

Source codes (traceability):

| Code | Meaning |
|---|---|
| IV-FEAT, IV-F1, IV-FIN, IV-PRICE, IV-GEAR, IV-NAVI, IV-LOC, IV-PERS, IV-VIS, IV-SELL, IV-LIC | Matthew's interview answers: v1 features, Flipper One scope, v1 finish, budget and pricing, gear on hand, Navi interaction, Navi AI location, Navi personality, purpose and vision, selling, repo licence |
| IV-N1 to IV-N6 | Interview notes for chief-architect |
| IV-CHIP | Matthew in chat, 2026-12-01: the chips should be designed for their true, efficient and optimal use, not as shortcuts only |
| BD-Q1 to BD-Q8 | Matthew's baseline decisions of 2026-12-02 on questions Q1 to Q8 (§10, ADR-0002) |
| BR-REF, BR-MAP, BR-R1 to BR-R6 | Project brief: reference devices, concept mapping, early risks |
| CH-SAFE, CH-ENG, CH-TOOL, CH-PH | `CLAUDE.md`: safety, legal and IP rules; engineering rules; tooling defaults; phases and gates |
| TM | Codename screen, `docs/compliance/codename-hardline.md` |
| LEG | compliance-engineer's legal-status memo, `docs/compliance/WP-014-legal-status-canada.md` (WP-014 part 1), section named in the text |
| REV-F01 to REV-F52 | design-review-board findings: F01 to F35 in `docs/reviews/REV-001-requirements.md`, F36 to F52 in `docs/reviews/REV-002-requirements-delta.md` |
| REF-FZ | Flipper Zero tech specs (§12, S1) |
| REF-F1 | Flipper One specifications, CNX Software (§12, S2) |
| WP-002 | Matthew's go-ahead on WP-002, which asks for tiers on one shared core platform |
| DER | Derived by chief-architect from engineering practice or from other requirements; Matthew accepts or rejects it at baseline (O-2) |

## 1. Purpose and vision

> "I want this to be a fusion of a Flipper Zero, Flipper One and a Mega Man Battle Network world PET for a Net Navi." (Matthew, project brief)

> "Navigating the real life battle network world we are entering" (Matthew, purpose and vision)

> "I want different models for different price points always" (Matthew, budget and pricing)

Hardline is a personal terminal: a pocket device that houses an AI partner, the Navi, and gives it and Matthew real tools for the radio, wired and networked world around them. It joins three things:

1. **Offline hardware tools** in the spirit of the Flipper Zero: Sub-GHz, NFC, 125 kHz RFID, infrared, iButton, GPIO and BadUSB.
2. **A pocket Linux computer** in the spirit of the Flipper One: networking, dual Gigabit Ethernet, video out, M.2 expansion and on-device AI.
3. **A PET-style partner:** an original Navi that talks by voice and text, remembers, looks out for Matthew, and jacks in to use the tools only with his physical consent, powered up by physical battle chips.

"Navi", "battle chip", "jack-in" and "PET" are internal working terms in this document. What the user sees gets original names (§5.1, REQ-421).

## 2. Scope

- A product family of three tiers on one shared core platform (§7).
- Requirements for hardware tools, Linux and networking, the Navi, battle chips, UI, power, enclosure, safety and compliance, privacy and security, software and updates, debug and test, and environment (§8).
- The prototype path (Proto-A, EVT, DVT) for the first build target (§7.5), and cost ranges per tier and per phase (§9).
- Prototypes for Canada only, under ISED rules (D-04).
- Certification-friendly design choices, so that selling stays possible without committing to it (IV-SELL).

## 3. Out of scope

- Features barred by `CLAUDE.md` and WP-014 in any tier, build, app, battle chip or Navi skill: jamming or any denial of service, Wi-Fi deauthentication floods, rolling-code or keyless-entry attacks, relay attacks, vehicle-key tooling, continuous or swept carriers over the air, payment-card cloning or relay, credential-phishing portals, and anything whose purpose is unauthorised access (REQ-084, 402, 420).
- Capcom or Flipper names, logos, characters, art or industrial design, including the Capcom-derived working terms, in anything the user sees (REQ-412, 421).
- Formal certification (ISED, FCC, CE), packaging, a sales channel, a product brand and volume manufacturing. These start only if Matthew decides to sell.
- Giving, lending or selling any unit, and publishing RF firmware, RF schematics or RF layout, until REQ-422 is met.
- Operating prototypes outside Canada, and US (FCC) work for prototypes (D-04). A second region needs a new decision.
- Supplying or certifying M.2 expansion cards (5G, SDR, LoRa). T3 provides the slot; cards are third-party, pre-certified modules outside the region-lock claim (REQ-419).
- Operating a cloud service. Cloud mode (REQ-157) uses a third-party AI provider that Matthew chooses in Phase 2.
- A phone companion app, and selling markets other than Canada and the US.

## 4. Assumptions

| ID | Assumption | Basis |
|---|---|---|
| AS-01 | Matthew is the only user. Every unit is a personal prototype until he decides to sell. | IV-SELL |
| AS-02 | Prototypes operate in Canada only, under ISED rules. The US (FCC) is not a prototype region. | BD-Q4; CH-SAFE |
| AS-03 | Matthew owns no tools; the starter tool kit is part of Proto-A spend. | IV-GEAR |
| AS-04 | US$1 = CAD 1.4265 (Bank of Canada, 2026-12-01). Costs in §9 exclude sales tax. | §12, S3 |
| AS-05 | Early builds use modules and proven reference designs: a compute module for Linux and pre-certified radio modules where they fit. | BR-R2; IV-N6; CH-ENG |
| AS-06 | The tiers rest on the architecture assumptions in §7.4, which Phase 2 confirms or changes through ADRs. | Phase 2 |
| AS-07 | Memory prices are volatile: the Flipper One specification says its 8 GB of RAM may be reduced if memory prices don't fall (S2, re-read 2026-12-02). Compute costs in §9 carry that risk. | REF-F1 |
| AS-08 | No order under Radiocommunication Act s.5.01 applies as of 2026-12-01. This is evidence of absence, not proof; check V1b repeats it on the day of each RF purchase approval and at each phase gate (REQ-404). | LEG §2 |
| AS-09 | Proto-A radio evaluation boards are uncertified unless shown otherwise, so their over-the-air use waits for REQ-417. Certified modules used within their grant are preferred (WP-014 route R2). | LEG §8 |

## 5. Glossary

| Term | Meaning |
|---|---|
| Navi | Internal working term (§5.1). The device's AI partner: an original character (not a Capcom character) with its own name, look, voice, personality and memory. On T1 it is scripted and animated; on T2 and T3 it also converses by voice and text using on-device AI. |
| Battle chip | Internal working term (§5.1). A physical token with an NFC tag inside, slotted into or tapped on the device. It loads a tool preset or routine, a profile or a Navi ability, or acts as a key or link chip (REQ-203). A chip can never trigger a transmit, emulate, write or send action by itself. |
| Jack-in | Internal working term (§5.1). The Navi using one of the device's tools or interfaces at Matthew's request, through the tool layer, with the confirm gate as Table 8.4a sets. |
| Confirm gate | The dedicated physical confirm button, wired to and read only by the MCU, and the MCU check behind it (REQ-159, 172, 419). |
| Initiator | Who starts an action: the UI, the Navi, a chip, an app, Linux or a USB host (Table 8.4a). |
| Core platform | What every tier shares: the always-on MCU domain, the tools, power, UI, battle chips, firmware and Navi format (§7.3). |
| MCU domain | The always-on microcontroller side: UI, buttons, power and real-time radios. It works with Linux off. |
| Linux domain | The application-processor side on T2 and T3: Linux, networking and the Navi's AI. |
| Region lock | MCU firmware enforcement of the configured region's transmit limits for the MCU-domain radios, from the TX limits table (REQ-400(a), 419). Wi-Fi, Bluetooth and cellular comply through their certified modules' fixed regulatory domain instead (REQ-400(b), 419(c)); IR and iButton are not radio (REQ-400(c)). |
| TX limits table | compliance-engineer's table of permitted transmit channels per region for the MCU-domain radios, reader fields included (REQ-400(a), §8.9 notes). Those radios transmit nothing outside it (default deny). |
| Conducted test | A radio test with the output wired into a load or attenuator in a shielded enclosure, not over the air, with leakage within the level REQ-417 sets (WP-014 route R1). |
| Tether | The USB link between a T1 board and a Linux dev kit running the Navi during T1 EVT (REQ-514). |
| Unit BOM | Parts per unit plus that unit's share of PCB fabrication and assembly fees for the run (§9.1). |
| Proto-A, EVT, DVT | Phases 3 to 5 in `CLAUDE.md`: dev kits and modules; first custom PCB; revised PCB with enclosure and pre-compliance checks. |

### 5.1 Naming: internal working terms and product-facing names

The internal terms below may stay in internal documents; their meaning in this document does not change. Nothing the user sees (UI strings, feature names, file extensions, API names users see, user documentation) may use the Capcom-derived ones (REQ-412, 421). The proposals are starting points for compliance-engineer's screen (WP-021); their trademark status, and that of the internal terms, has not been checked (REV-001, "Not checked" item 5). Matthew decides the final names at the brand step (O-4); this does not block v1.0.

| Internal working term | Origin | Meaning here (unchanged) | Proposed product-facing name | Alternatives |
|---|---|---|---|---|
| Navi (from "NetNavi") | Capcom game | The AI partner character | The character's own name, which Matthew picks (REQ-168); generic UI term "companion" (for example "Companion memory") | "partner", "familiar" |
| Battle chip | Capcom game | NFC token that loads a tool, routine, profile, ability, key or link | "chip", with the kinds "tool chip", "profile chip", "ability chip", "key chip", "link chip" | "cart", "shard" |
| Navi link chip | Built on "Navi" | Chip holding the Navi's identity key (REQ-217) | "link chip" | "bond chip" |
| Jack-in | Capcom game usage | The Navi using a device tool through the tool layer and the confirm gate | "patch in" | "link up", "dive" |
| PET ("PErsonal Terminal") | Capcom game | The device as a whole | None needed: the device's product name comes from the brand step (REQ-413) | — |
| Hardline | Project codename (TM) | The project | Not a product name (REQ-413) | — |
| T1 Tools, T2 Partner, T3 Full | Internal tier labels | The tiers | Model names at the brand step | — |

## 6. Use cases

| ID | Use case | Traced to |
|---|---|---|
| UC-01 | Daily carry: the Navi greets Matthew, keeps him company, answers questions and remembers what matters to him. | REQ-150 to 174, 250 to 265 |
| UC-02 | Read, save and replay or emulate a fixed-code remote, tag, card or key that Matthew owns (fixed-code Sub-GHz, NFC, 125 kHz, IR, iButton). | REQ-050 to 087, 400 to 404, 417, 418 |
| UC-03 | Bench work on Matthew's own electronics through GPIO, UART, SPI and I2C. | REQ-070 to 074, 085 |
| UC-04 | BadUSB automation on Matthew's own computers. | REQ-076 to 078 |
| UC-05 | Network work on networks Matthew owns or is authorised to test: inline between two Ethernet ports, Wi-Fi, router, VPN, diagnostics, a big screen over HDMI. | REQ-100 to 124, 418, 458, 464 |
| UC-06 | Jack-in: "Turn off the living-room TV." The Navi shows exactly what it will send, Matthew presses confirm, and the Navi sends the IR code. On a T1 during EVT the Navi runs on the tethered dev kit. | REQ-158 to 163, 172, 514 |
| UC-07 | Battle chip: Matthew slots a chip; the device loads its tool, profile, ability or routine, or unlocks a mode, and the Navi reacts. | REQ-200 to 222 |
| UC-08 | Expansion: a 5G modem or SDR module in the M.2 slot. | REQ-110, 116, 119, 406, 419 |
| UC-09 | Offline: no network at all; the tools and the Navi still work. | REQ-156, 503 |
| UC-10 | Cloud opt-in: Matthew turns on cloud mode for a hard question, sees that it is on, and turns it off. | REQ-157, 450, 464 |
| UC-11 | Update, and recover from a failed update or a hung domain. | REQ-500 to 503, 506, 508, 509, 512, 513 |
| UC-12 | Charging and battery care: Matthew charges from a USB-C charger; the device protects the cell and stops charging outside its temperature range. | REQ-300 to 320, 601 |
| UC-13 | First-run setup: Matthew sets the region, accepts the lawful-use policy, enrols his keys and makes the offline key backup; transmit stays locked until then. | REQ-400, 401, 455, 462, 465 |
| UC-14 | Backup, export and moving up a tier: Matthew exports an encrypted backup, or moves the Navi and his data to a T2 with a link chip. | REQ-008, 080, 217, 510 |
| UC-15 | Factory reset before storage or repair: all user data and keys are erased and boot security stays intact. | REQ-460, 465 |
| UC-16 | Bring-up of a new board revision: current-limited first power-up, debug access, self-test, recovery of a bricked MCU. | REQ-409, 512, 550 to 559 |
| XC | Cross-cutting: platform, power, mechanical, safety and legal, privacy and security, software-platform and environmental requirements apply to every use case. | REQ-001 to 011, 300 to 321, 350 to 359, 400 to 422, 450 to 465, 504, 505, 507, 511, 515, 600 to 609 |

## 7. Product family

### 7.1 Tiers

Three tiers on one shared core platform (D-01). Tier names are internal labels, not product names (REQ-413).

| | T1 Tools | T2 Partner | T3 Full |
|---|---|---|---|
| In one line | Pocket hardware multi-tool with a scripted Navi and battle chips | T1 plus Linux, Wi-Fi and the talking, on-device Navi | T2 plus the Flipper One set: dual Gigabit Ethernet, HDMI and DisplayPort, M.2, 8 GB RAM |
| The Navi | Scripted and animated only; no voice or text conversation | Converses by voice and text, on the device | As T2 |
| Nearest reference | Flipper Zero: US$169 on Flipper's shop (about CAD 241) | none | Flipper One: from US$399 on Kickstarter (about CAD 569); bundles up to US$759 (about CAD 1,083) |
| Processing | Always-on MCU domain | MCU domain plus Linux domain | MCU domain plus Linux domain |
| Unit BOM at prototype quantity (§9.1) | CAD 160–220 [A] | CAD 300–550 [A] | CAD 500–900 [A] |
| Price band if ever sold (positioning only) | CAD 200–300 [A] | CAD 400–600 [A] | CAD 650–900 [A] |

Reference prices: §12, S2 and S4.

### 7.2 Features by tier

Generated from §8 and checked by script: Yes = M, Should = S, Could = C, No = –. Each row names the requirement it follows.

| Feature | Follows | T1 | T2 | T3 |
|---|---|---|---|---|
| Flipper Zero toolset baseline (Table 8.2a) | REQ-007 | Yes | Yes | Yes |
| Battle chips by slot and tap | REQ-202 | Yes | Yes | Yes |
| Navi presence: original, animated, scripted | REQ-164 | Yes | Yes | Yes |
| Navi conversation by voice and text, on the device | REQ-153 | No | Yes | Yes |
| Cloud opt-in | REQ-157 | No | Yes | Yes |
| Linux domain with a standard userland | REQ-100 | No | Yes | Yes |
| Dual-band Wi-Fi 6 | REQ-105 | No | Yes | Yes |
| Tri-band Wi-Fi, 2 × 2 MIMO | REQ-122 | No | No | Should |
| Bluetooth 5.2 or later | REQ-106 | No | Should | Yes |
| USB host ports | REQ-111 | No | Yes | Yes |
| USB gadget modes | REQ-112 | No | Yes | Yes |
| Linux-domain RAM | REQ-102 | – | ≥ 4 GB [A] | ≥ 8 GB |
| Two Gigabit Ethernet ports | REQ-107 | No | No | Yes |
| USB Ethernet adapters | REQ-120 | No | Could | Could |
| HDMI and DisplayPort out at 1080p60 | REQ-109 | No | Could | Yes |
| 4K60 video out | REQ-121 | No | No | Should |
| M.2 Key-B slot and nano-SIM | REQ-110 | No | No | Yes |
| Colour display | REQ-250 | ≥ 1.9 in [A] | ≥ 2.8 in [A] | ≥ 2.8 in [A] |
| Speaker or buzzer, RGB LED, vibration | REQ-255 | Yes | Yes | Yes |
| Speaker and microphones for voice | REQ-259 | No | Yes | Yes |
| Headset jack | REQ-260 | No | Could | Should |
| Touchpad | REQ-261 | No | Could | Should |
| Headline battery target | REQ-305 | 14 days standby [A] | 8 h with Navi ready [A] | 8 h with Navi ready [A] |

### 7.3 Shared core platform

Every tier is built from the same:

1. **Core board design:** the always-on MCU domain with the UI (display, buttons, LEDs, vibration), the power system (battery, protection, charger, fuel gauge) and the tool front-ends (Sub-GHz, NFC that also reads battle chips, 125 kHz, IR, iButton, GPIO, USB device).
2. **Software:** one MCU firmware codebase, one app API, one battle-chip format and one Navi character and data format (REQ-002).
3. **Compute interface:** a defined electrical and mechanical interface through which T2 and T3 add the Linux domain, specified in `docs/interfaces/` before the T1 EVT gate (REQ-011). Phase 2 decided its form in ADR-0016 (proposed for the architecture gate): T2 and T3 carriers reuse the T1 MCU-domain schematic sheets with the SoM on its connectors; T1 reserves the MCU pins and has no compute connector.
4. **Design language:** one enclosure family look, so the three tiers read as one product line.

**T3 parity with the Flipper One (REQ-006).** Table 7.3a lists the Flipper One's specification from S2 (re-read 2026-12-02) and maps each item to a requirement and its T3 priority. Exceptions are items below Must: "accepted" ones follow Matthew's decision D-07; "proposed" ones extend the same reasoning to items Q7 did not name and wait for his confirmation (O-3). REQ-250 exceeds the Flipper One's 256 × 144 grayscale display.

Table 7.3a: Flipper One parity (S2, re-read 2026-12-02)

| Flipper One item (S2) | Hardline requirement (T3 priority) | Exception and reason |
|---|---|---|
| RK3576 SoC, 8 CPU cores, Mali-G52 GPU | REQ-100 (M); REQ-104 (M) | None. Processing is set by the Navi targets (REQ-104, 154), not by core count |
| NPU, 6 TOPS INT8 | REQ-104 (M) | None. Performance is REQ-154 (S) |
| 8 GB LPDDR5 RAM (may be reduced, per S2) | REQ-102 (M) | None |
| 64 GB UFS storage and microSD | REQ-103 (M) | None |
| 256 × 144 grayscale display, driven by the MCU | REQ-250 (M); REQ-004 (M) | None; exceeded |
| HDMI 2.1 and DisplayPort 1.4 over USB-C, up to 4Kp120; HDMI CEC | REQ-109 (M); REQ-121 (S) | Accepted (D-07): 1080p60 Must, 4K60 Should, so 4Kp120 is not required (simpler first T3 carrier). Proposed (O-3): HDMI CEC not required |
| Three USB 3.1 ports: Type-A host, Type-C host, Type-C host and device with DisplayPort Alt Mode and PD input | REQ-111 (M); REQ-112 (M); REQ-123 (S) | Proposed (O-3): two USB 3 host ports Must; the third port at USB 3 and host-capable Should |
| USB PD input 5–20 V; PPS 3.6–24 V while charging | REQ-302 (M); REQ-313 (S) | Proposed (O-3): 5 V USB-C charging Must; PD and PPS Should |
| Two Gigabit Ethernet ports | REQ-107 (M) | None |
| Tri-band Wi-Fi 6, 2 × 2 MIMO (S2's introduction says Wi-Fi 6E) | REQ-105 (M); REQ-122 (S) | Proposed (O-3): dual-band Wi-Fi 6 Must; tri-band 2 × 2 Should |
| Bluetooth 5.2 | REQ-106 (M) | None |
| M.2 Key-B for 2242, 3042, 3052: PCIe, USB 2.0, USB 3.1, SATA, serial audio, UART, I2C, SIM | REQ-110 (M) | Proposed (O-3): SATA, serial audio, UART and I2C on the socket not required unless a chosen module needs them (WP-007) |
| Nano-SIM slot; eSIM on the modem module | REQ-110 (M) | None; eSIM depends on the module |
| Microphone, speaker; 3.5 mm jack with stereo out and microphone | REQ-259 (M); REQ-260 (S) | Accepted (D-07): headset jack Should |
| Directional touchpad | REQ-261 (S) | Accepted (D-07) |
| 5-button D-pad, Back button, push-to-talk | REQ-252 (M) | None |
| Five app buttons (Esc, View, Power, Edit, Run) and an app switcher | REQ-265 (S) | Proposed (O-3): Should |
| 20-pin header: MCU and CPU GPIO, a USB 2.0 port from the CPU, 5 V, 3.3 V, GND | REQ-070 (M); REQ-124 (S) | Proposed (O-3): MCU GPIO header Must; Linux-domain GPIO and USB 2.0 on a header Should |
| MCU co-processor that runs display, buttons and power with Linux off | REQ-004 (M) | None |
| Debug port for both processors | REQ-550 (M) | None |
| Passive heatsink | REQ-358 (S) | Proposed (O-3): fanless stays Should until WP-010 shows it is feasible in a printed case |
| Optional SDR module (24–1700 MHz target, not final) | REQ-116 (S) | Proposed (O-3): optional on the Flipper One too; receive-only hardware |
| Optional LoRa module | REQ-119 (C) | Proposed (O-3): optional on the Flipper One too |
| Optional 5G or 4G modem module | REQ-110 (M); REQ-406 (M) | None: the socket and modem power are Musts; the module is third-party (§3) |
| 7,000 mAh battery (not final); 155 × 67 × 40 mm | REQ-305 (M); REQ-351 (S) | Not features: battery-life and size targets apply instead |

### 7.4 Architecture assumptions behind the tiers (for Phase 2)

| ID | Assumption | Why the tiers depend on it | Phase 2 result (WP-018) |
|---|---|---|---|
| AA-1 | Two domains: an always-on MCU domain plus, on T2 and T3, a Linux domain, as in the Flipper One | T1 is the MCU domain alone; REQ-004. REQ-419 already requires the tool radios to sit on the MCU | Holds (ADR-0012) |
| AA-2 | The Linux domain sits on a compute module (SoM) on a carrier board for early revisions, not a bare SoC | Cost ranges in §9; first-builder risk (BR-R2) | Holds for T2; for T3 only with a USB 3 hub and a second Ethernet controller on the carrier, or a module exposing both MACs (ADR-0016; WP-007) |
| AA-3 | T2 and T3 use the same Linux platform family and differ in RAM and I/O population | One software image. If false, T2 cost and software effort change | Holds at SoC level (RK3576 family); module chosen at the T2 architecture step (ADR-0016) |
| AA-4 | Battle chips are read by the main NFC front-end, with no second reader | T1 cost; the chip slot sits over the NFC antenna | Holds (ADR-0015); tap and range margins at risk from metal behind the coil zone |
| AA-5 | Wi-Fi, Bluetooth and cellular come from pre-certified modules | Certification cost (IV-N6); REQ-419(c) | Holds; the REQ-419(c) mechanism is set by ADR-0017's decision rule at the T2 architecture step (O-10) |

Each became an ADR in Phase 2 (WP-018), as the last column shows. None failed outright; AA-2 holds for T3 only with the carrier parts named, so the §9.1 T3 range is used only once they are priced (REV-001 F31).

### 7.5 First build target: T1, built as the core board

**Decided (D-02, 2026-12-02):** build T1 first, as the shared core board. Prove the Navi's conversation in parallel on the Proto-A Linux dev kit, and tether that kit to the T1 board over USB during EVT (REQ-514). Then T2, then T3.

Why:

1. **Everything carries forward.** T1 is the core platform: its UI, tools, battle chips and firmware are reused in T2 and T3, and its power design is reused with power scaled per tier (T2 and T3 add USB PD, larger cells and Linux-domain rails).
2. **Buildable by a first-time builder.** A small 4-layer board [A] with modules and reference designs: no DDR memory, no high-speed links (HDMI, USB 3, PCIe, Gigabit Ethernet), no large-battery power path.
3. **Cheapest tools and mistakes.** A T1 respin costs about CAD 300–800 [A]; a T3 respin costs several times more (§9.2).
4. **The Navi stays in the loop.** With the tether, Matthew talks to his Navi and uses jack-in from the first custom board, so the PET experience is tested early, not last.
5. **Risk order.** The T2 and T3 risks (Linux bring-up, heat, high-speed I/O, AI speed) are retired first on dev kits in Proto-A, where mistakes cost no boards.

T1-first does not prove high-speed layout, Linux-domain power and heat in a printed case, or the full T3 I/O. Those are the T2 and T3 EVT risks.

Staged path (program-manager owns the dates in `docs/plan.md`):

1. **Proto-A:** dev kits for every subsystem of all three tiers, plus the starter tool kit. Radio work is conducted only until REQ-417 is met, unless a certified module is used within its grant.
2. **EVT (T1):** first custom PCB, the core board, with the compute interface specified (REQ-011); Navi on the tethered dev kit (REQ-514). Its custom NFC, 125 kHz and Sub-GHz front-ends are uncertified, so every test that needs a tag or chip read, an emulation or a transmission over the air waits for REQ-417 (checks V4 and V6, which need O-5), including REQ-051, 055 to 058, 060, 200 to 202, 206, 214 and 215; a conducted test cannot read a tag (REV-002 F47). compliance-engineer's view on tag reads inside a shielded box (WP-014 part 2) may shorten this.
3. **DVT (T1):** revised core board, enclosure and pre-compliance checks. In parallel, EVT of the T2 compute carrier.
4. **T2 DVT, then T3 EVT and DVT,** which add dual Gigabit Ethernet, HDMI and DisplayPort, and M.2.

## 8. Requirements

Columns: ID, requirement, source, priority in T1, T2 and T3, verification method.

### 8.1 Product family and platform (REQ-001 to 049)

| ID | Requirement | Source | T1 | T2 | T3 | Ver |
|---|---|---|---|---|---|---|
| REQ-001 | The product shall be a family of three tiers (T1 Tools, T2 Partner, T3 Full) at different price points, built on one shared core platform (§7). | IV-PRICE; WP-002; BD-Q1 | M | M | M | I |
| REQ-002 | All tiers shall use the same MCU firmware codebase, app API, battle-chip format and Navi data format. Tier differences shall come only from added hardware and the features it enables (build flags, no forks). | WP-002; IV-N2 | M | M | M | I |
| REQ-003 | Each tier shall meet every Must requirement of the tier below it. | DER | – | M | M | I |
| REQ-004 | T2 and T3 shall keep every T1 function (tools, battle chips, Navi presence, UI, charging) working while the Linux domain is off, booting or not responding. | BR-REF; BR-MAP | – | M | M | D |
| REQ-005 | The MCU domain shall be able to power the Linux domain on and off, request a clean shutdown, and force it off if it does not shut down within 10 s [A]. | BR-MAP; DER | – | M | M | T |
| REQ-006 | T3 shall provide the Flipper One feature set as baselined in Table 7.3a (S2, re-read 2026-12-02): every item mapped to a Must there shall be met. The exceptions listed there, each with its REQ ID and reason, are accepted (D-07) or proposed for Matthew's confirmation (O-3). Features barred by `CLAUDE.md` are excluded. | IV-F1; REF-F1; BD-Q7; REV-F06 | – | – | M | I |
| REQ-007 | T1 shall provide the Flipper Zero toolset as baselined in Table 8.2a (S1, re-read 2026-12-02): every item mapped to a Must there shall be met. Items marked excluded are out of scope for the reason given. Later changes to S1 do not change this baseline. | IV-FEAT; REF-FZ; REV-F07 | M | M | M | I |
| REQ-008 | Matthew's data (Navi memory, saved signals, chip library, settings) should be exportable from any tier and importable into the same or a higher tier. | DER; REV-F15 | S | S | S | D |
| REQ-009 | A T1 unit could be upgraded to T2 capability by adding the Linux compute hardware without replacing its main board (Phase 2 trade study). | DER | C | – | – | A |
| REQ-010 | Each tier's unit BOM at prototype quantity (§9.1) shall not exceed the upper bound of its §9.1 range by more than 20% without an ADR. | IV-PRICE; IV-N3; REV-F25 | M | M | M | A |
| REQ-011 | Before the T1 EVT gate, the compute interface (§7.3 item 3) shall be specified in `docs/interfaces/`: form (connector, board-to-board or module), power rails and limits, signals, the REQ-505 link and the mechanical envelope. Each tier's boards shall implement their side of it. | REV-F21; BD-Q2 | M | M | M | I |

### 8.2 Hardware tools (REQ-050 to 099)

| ID | Requirement | Source | T1 | T2 | T3 | Ver |
|---|---|---|---|---|---|---|
| REQ-050 | The device shall receive, show signal strength over frequency, record raw signals and decode the fixed-code protocols listed by name in security-engineer's tool spec (WP-011) in at least the 315, 433, 868 and 915 MHz bands, each band enabled only where the configured region allows. In the Canada region, 868 MHz is receive-only until WP-014 shows that transmitting there is lawful (check V5). Raw recording follows REQ-418. | IV-FEAT; REF-FZ; LEG §9; REV-F16 | M | M | M | T |
| REQ-051 | The device shall retransmit a saved Sub-GHz signal only if REQ-084 allows it, only if the capture was made by this device or another of Matthew's units or is signed with his key (REQ-207), only on a channel the TX limits table permits for over-the-air use (REQ-400, 417), and only after the confirm gate (REQ-172). Sub-GHz signals imported under REQ-082, or read from a chip that does not carry his valid signature, are view-only until Matthew re-captures them from his own equipment. Each retransmission is logged. No replay profile or preset is offered for vehicle entry (LEG §9). | IV-FEAT; CH-SAFE; LEG §0 (C3), §4 (D4), §9; REV-F05; REV-F40 | M | M | M | T |
| REQ-052 | A frequency analyser should report the frequency of the strongest nearby signal to within ±50 kHz [A]. | DER | S | S | S | T |
| REQ-055 | The device shall read and save 13.56 MHz tags and cards of the ISO/IEC 14443 A and B, FeliCa, NFC Forum, MIFARE Classic, Ultralight and DESFire families, limited to what each card exposes without keys. The detailed list is set in security-engineer's tool spec (WP-011). | IV-FEAT; REF-FZ; REV-F15 | M | M | M | T |
| REQ-056 | The device shall emulate saved tags of supported types that Matthew owns or is authorised to test, after the confirm gate (REQ-172). Payment cards are never emulated (REQ-403). | IV-FEAT; CH-SAFE; REV-F05 | M | M | M | T |
| REQ-057 | The device shall write NDEF data to writable NFC tags (also used to make battle chips, REQ-206), after the confirm gate (REQ-172). | IV-FEAT; DER; REV-F05 | M | M | M | T |
| REQ-058 | NFC read range should be ≥ 30 mm for a card-size ISO/IEC 14443 A card and ≥ 10 mm for a 25 mm round tag [A]. | DER | S | S | S | T |
| REQ-060 | The device shall read, save and emulate EM4100 and HID H10301 125 kHz tags and write writable 125 kHz blanks [A: blank types in security-engineer's spec, WP-011]. Emulating and writing need the confirm gate (REQ-172). | IV-FEAT; REF-FZ; REV-F05 | M | M | M | T |
| REQ-063 | The device shall learn, save and replay infrared remote codes of at least the NEC family, Kaseikyo, RCA, RC5/RC6, Samsung and SIRC protocols plus raw capture, with a 38 kHz receiver and an IR transmitter. The confirm gate applies as Table 8.4a sets (not to direct presses in the UI). | IV-FEAT; REF-FZ; REV-F05 | M | M | M | T |
| REQ-064 | IR transmission should operate a typical TV at ≥ 5 m line of sight [A]. | DER | S | S | S | T |
| REQ-065 | The device should include a universal-remote library for common device types (TV, audio, projector, air conditioner). | DER | S | S | S | D |
| REQ-067 | The device shall read, save and emulate 1-Wire iButton keys of the Dallas DS199x family and write writable blanks [A: S1 lists TM2004 and RW1990, assumed to be the writable blank types; security-engineer confirms, WP-011]. Emulating and writing need the confirm gate (REQ-172). | IV-FEAT; REF-FZ; REV-F05 | M | M | M | T |
| REQ-070 | The device shall have a 2.54 mm-pitch GPIO header with at least 13 user I/O pins, GND, and switchable 3.3 V and 5 V outputs [A: S1 lists no power pins]. | IV-FEAT; REF-FZ (I/O pins); DER (power outputs); REV-F26 | M | M | M | I |
| REQ-071 | GPIO pins shall use 3.3 V logic, tolerate 5 V inputs, and source or sink at least 20 mA each, within a total for all pins that power-engineer sets [A: WP-005]. | REF-FZ; REV-F26 | M | M | M | T |
| REQ-072 | The 3.3 V and 5 V header outputs shall be current-limited, short-circuit protected and off by default. On T1 the limits are 200 mA at 3.3 V and 250 mA at 5 V typical, tripping at no more than 217 mA and 268 mA [A: WP-005, bench-verified at EVT]; a higher limit needs a cell whose protection trips higher (REQ-321). Turning one on follows Table 8.4a A12. | DER; CH-ENG | M | M | M | T |
| REQ-073 | GPIO tools shall include a USB-to-UART bridge, an I2C scanner, SPI flash read and write, and a logic-level monitor that shows each header pin's level, refreshed at least 10 times a second [A]. SPI flash write and erase follow Table 8.4a A12. | IV-FEAT; DER; REV-F16 | M | M | M | D |
| REQ-074 | A logic capture of ≥ 4 channels at ≥ 1 MS/s should be available [A]. | DER | S | S | S | T |
| REQ-076 | The device shall act as a USB keyboard and mouse to run Matthew's scripts on computers he owns or is authorised to use. Each run needs the confirm gate (REQ-172), lights the tool-activity indicator (REQ-256), and stops sending input within 100 ms [A] of a press of the Back button. | IV-FEAT; CH-SAFE; REV-F16 | M | M | M | T |
| REQ-077 | BadUSB scripts should support at least the US English and Canadian French keyboard layouts [A]. | DER | S | S | S | T |
| REQ-078 | The device shall never run a BadUSB script automatically when connected. | CH-SAFE; DER | M | M | M | T |
| REQ-080 | Saved signals, dumps, scripts and routines shall use documented, versioned file formats on microSD, stored as Table 8.10a sets for their data class, and shall be exportable as human-readable files, and importable, over USB when Matthew asks. | REF-FZ; DER; REV-F08 | M | M | M | I, T |
| REQ-081 | On T2 and T3, every tool shall also be callable from Linux through a documented API, which scripts and the Navi's tool layer use. Calls pass through the MCU's limits and confirm gate as REQ-419 and Table 8.4a set. | BR-MAP; DER; REV-F05 | – | M | M | D |
| REQ-082 | The device could import saved-signal files in the published Flipper Zero file formats (format compatibility only; no Flipper code or names in the product). Imported files are stored by data class (Table 8.10a) and checked against REQ-084; imported Sub-GHz signals stay view-only until re-captured (REQ-051). | DER; REV-F08; REV-F40 | C | C | C | D |
| REQ-083 | The device should read ISO/IEC 15693 tags and HID iClass (Picopass) cards, limited to what each exposes without keys [A]. | DER; REF-FZ; REV-F07; REV-F15 | S | S | S | T |
| REQ-084 | Only Sub-GHz captures positively classified as fixed-code (protocol list and classification method in security-engineer's tool spec, WP-011) may be retransmitted. A capture that matches a rolling-code, hopping-code or encrypted protocol, and any raw capture not so classified, shall be view-only in every build: it can be shown and saved but never retransmitted, raw or decoded. | REV-F03; LEG §4 (D1, D4); CH-SAFE | M | M | M | T |
| REQ-085 | Every GPIO header pin shall survive a short to GND or to 5 V in any pin state for 10 min [A] without damage, and the header power outputs shall survive a short to GND (REQ-072). | REV-F11 | M | M | M | T |
| REQ-086 | The device should read, save and emulate the other 18 125 kHz formats S1 lists: IDTECK Idteck, Motorola Indala 26, Kantech IoProx XSF, AWID, FECAVA FDX-A, ISO FDX-B, Generic HID Prox, Generic HID Ext, Farpointe Pyramid, Viking, Jablotron, Paradox, PAC Stanley, Keri, Gallagher, Honeywell Nexwatch, Electra and Securakey. Emulating needs the confirm gate (REQ-172). | REF-FZ; REV-F07 | S | S | S | T |
| REQ-087 | The device should read, save and emulate Dallas DS1971, CYFRAL and Metakom iButton keys. Emulating needs the confirm gate (REQ-172). | REF-FZ; REV-F07 | S | S | S | T |

Table 8.2a: Flipper Zero toolset baseline for REQ-007 (S1, re-read 2026-12-02). Each item is required under the REQ IDs shown, at their priorities.

| S1 item | Hardline requirement | T1 | T2 | T3 | Note |
|---|---|---|---|---|---|
| Sub-GHz receive, record and decode, 315, 433, 868 and 915 MHz, region-dependent | REQ-050 | M | M | M | 868 MHz receive-only in the Canada region (LEG §9) |
| Sub-GHz frequency analyser | REQ-052 | S | S | S | |
| Sub-GHz retransmit of saved signals | REQ-051, REQ-084 | M | M | M | Fixed-code only; rolling-code, hopping-code, encrypted and unclassified raw captures are view-only |
| NFC: ISO-14443A/B; MIFARE Classic, Ultralight, DESFire; FeliCa; NFC Forum protocols | REQ-055, REQ-056, REQ-057 | M | M | M | Reads what each card exposes without keys |
| NFC: HID iClass (Picopass) | REQ-083 | S | S | S | Without keys only |
| 125 kHz: EM-Micro EM4100, HID H10301 | REQ-060 | M | M | M | |
| 125 kHz: the other 18 formats S1 lists | REQ-086 | S | S | S | |
| iButton: Dallas DS199x; TM2004 and RW1990 blanks [A] | REQ-067 | M | M | M | |
| iButton: Dallas DS1971, CYFRAL, Metakom | REQ-087 | S | S | S | |
| Infrared: NEC family, Kaseikyo, RCA, RC5/RC6, Samsung, SIRC; 38 kHz receiver; 940 nm transmitter | REQ-063 | M | M | M | |
| GPIO: 13 user I/O pins, 3.3 V CMOS, 5 V-tolerant inputs, up to 20 mA per pin | REQ-070, REQ-071 | M | M | M | S1 lists no power pins (REQ-070 [A]) |
| BadUSB | REQ-076, REQ-078 | M | M | M | S1 shows only a link; the source is IV-FEAT |
| U2F security key | none | – | – | – | Excluded: not in Matthew's v1 feature list (IV-FEAT), and S1 shows only a link. Can be proposed later as an app (REQ-504) |
| Bluetooth LE 5.4 (the phone-app link) | REQ-106 | – | S | M | Excluded on T1: the phone companion app is out of scope (§3) |
| Card data protected by keys (MIFARE Classic sectors, iClass application data) | none | – | – | – | Excluded: REQ-055 and REQ-083 read only what a card exposes without keys; the Flipper Zero may read more of these cards [A]. Any change goes through security-engineer's charter check (WP-011) and Matthew |

Reference only, not a requirement (REV-001 F30): S1 gives the Flipper Zero's Sub-GHz TX power as "−20 dBm max". WP-008 and the TX limits table (WP-014 part 2) use it as a comparison point.

### 8.3 Linux and networking (REQ-100 to 149)

| ID | Requirement | Source | T1 | T2 | T3 | Ver |
|---|---|---|---|---|---|---|
| REQ-100 | T2 and T3 shall include a Linux domain running a Debian-family distribution [A: WP-007] with its package manager, Python 3 and at least these network tools: ip, ping, traceroute, tcpdump, nmap, iperf3 and the WireGuard tools [A]. | IV-FEAT; IV-F1; REV-F16 | – | M | M | D |
| REQ-101 | The Linux domain should run a mainline kernel, as the Flipper One does. A vendor kernel is acceptable only with a documented update path (Phase 2). | REF-F1; BR-REF | – | S | S | I |
| REQ-102 | The Linux domain shall have at least 8 GB of RAM on T3 and at least 4 GB on T2 [A: T2 floor set by the Navi benchmark, WP-006]. | IV-F1; REF-F1 | – | M | M | I |
| REQ-103 | The Linux domain shall have at least 64 GB of internal storage on T3 and 32 GB on T2 [A], plus a microSD slot. | IV-F1; REF-F1 | – | M | M | I |
| REQ-104 | The Linux domain shall have an AI accelerator (NPU or equivalent) that the Navi runtime chosen in WP-006 supports. Navi performance targets are in REQ-154. (For reference, the Flipper One has a 6 TOPS INT8 NPU, S2.) | IV-F1; REF-F1; REV-F17 | – | M | M | I, D |
| REQ-105 | T2 and T3 shall have dual-band (2.4 and 5 GHz) Wi-Fi 6 [A for T2] with client and access-point modes, from a pre-certified module whose regulatory domain is fixed as REQ-419 sets. | IV-F1; REF-F1; IV-N6; REV-F04 | – | M | M | T |
| REQ-106 | T2 and T3 shall have Bluetooth 5.2 or later [A: module support, WP-007] for peripherals such as keyboards and headsets. | REF-F1; REV-F06 | – | S | M | D |
| REQ-107 | T3 shall have two independent Gigabit Ethernet ports (RJ45), usable as separate interfaces, bridged or routed. | IV-F1; REF-F1; REV-F15 | – | – | M | T |
| REQ-108 | In bridge mode, T3 should forward ≥ 900 Mbit/s of TCP traffic in each direction between its Ethernet ports [A]. | DER | – | – | S | T |
| REQ-109 | The device shall output video over HDMI and over DisplayPort on USB-C at 1920 × 1080 at 60 Hz or better (a Must on T3, a Could on T2). | IV-F1; REF-F1; BD-Q7; REV-F15 | – | C | M | T |
| REQ-110 | T3 shall have an M.2 Key-B socket for 2242, 3042 and 3052 modules with PCIe, USB 2.0 and USB 3 lanes, a nano-SIM slot, and power for a cellular modem at its peak current [A: power-engineer, WP-005]. | IV-F1; REF-F1; REV-F06 | – | – | M | I, T |
| REQ-111 | T2 shall have at least one USB host port. T3 shall have at least two USB host ports (one USB-A, one USB-C) at 5 Gbit/s or faster. | IV-F1; REF-F1 | – | M | M | T |
| REQ-112 | On T2 and T3, the USB-C device port shall offer Ethernet-over-USB, serial console and mass-storage modes when Matthew selects them (REQ-459). | DER | – | M | M | D |
| REQ-113 | The Linux domain shall provide router (NAT, DHCP, DNS), bridge, VPN client and Wi-Fi hotspot functions, packet capture on its own interfaces under REQ-418, and diagnostics (ping, traceroute, throughput test, port scan of networks Matthew owns or is authorised to test). | IV-F1; CH-SAFE; LEG §7 | – | M | M | D |
| REQ-114 | Passive Wi-Fi capture (monitor mode) should be available, under REQ-418. Deauthentication and disassociation frames are barred (REQ-402). | DER; CH-SAFE; LEG §7 | – | S | S | D |
| REQ-115 | T3 should run both Ethernet ports and Wi-Fi at once, for example a wired bridge with a Wi-Fi uplink. | DER | – | – | S | T |
| REQ-116 | The Linux domain should support SDR receivers that have no transmitter: USB SDR receivers, and on T3 an M.2 SDR module [A: receive-only M.2 modules available, WP-007]. Transceiver SDRs are outside this requirement and fall under REQ-419(d). (The Flipper One plans a 24–1700 MHz SDR module.) | REF-F1; REV-F04 | – | C | S | D |
| REQ-117 | From power-on, the Linux domain should reach "Navi ready" within 30 s, and resume from suspend within 3 s [A]. | DER | – | S | S | T |
| REQ-119 | T3 could accept a pre-certified LoRa expansion module, as the Flipper One offers. | REF-F1 | – | – | C | D |
| REQ-120 | The Linux domain could support USB Ethernet adapters for wired networking. | IV-F1; REV-F15 | – | C | C | D |
| REQ-121 | T3 should output 3840 × 2160 at 60 Hz over HDMI and over DisplayPort on USB-C [A]. (The Flipper One lists up to 4K at 120 Hz on HDMI 2.1 and DisplayPort 1.4, S2.) | IV-F1; REF-F1; BD-Q7; REV-F15 | – | – | S | T |
| REQ-122 | T3 should have tri-band (2.4, 5 and 6 GHz [A]) Wi-Fi with 2 × 2 MIMO from a pre-certified module, as the Flipper One lists (S2). | REF-F1; REV-F06 | – | – | S | T |
| REQ-123 | T3 should make its USB-C device and charging port a USB 3 port (5 Gbit/s or faster) that can also act as host, giving three USB 3 ports in all, as the Flipper One has (S2). | REF-F1; REV-F06 | – | – | S | T |
| REQ-124 | T3 should have an expansion header exposing Linux-domain GPIO and a USB 2.0 port, with 5 V, 3.3 V and GND, as the Flipper One's 20-pin header does (S2). | REF-F1; REV-F06 | – | – | S | I |

### 8.4 The Navi (REQ-150 to 199)

| ID | Requirement | Source | T1 | T2 | T3 | Ver |
|---|---|---|---|---|---|---|
| REQ-150 | Every tier shall host the Navi: an original AI-partner character with its own name, look, voice and animations, using no Capcom character, name, design or voice. On T1, "voice" means the Navi's written style and a set of sounds, with no speech; spoken voice is a T2 and T3 feature (REQ-153, 165). | BR-MAP; CH-SAFE; REV-F27 | M | M | M | I |
| REQ-151 | The Navi shall behave as a loyal partner (earnest, protective, always on Matthew's side) as defined in a written behaviour spec; ≥ 90% of scripted persona evals shall pass [A: threshold]. | IV-PERS | M | M | M | T |
| REQ-152 | Loyalty shall never override `CLAUDE.md`'s safety, legal and privacy rules. The Navi shall refuse barred actions, say why, and offer a lawful alternative where one exists. | CH-SAFE; DER | M | M | M | T |
| REQ-153 | The Navi shall converse by text (on-screen keyboard, external keyboard, or from a computer over USB or SSH) and by voice (push-to-talk speech in, spoken reply out). | IV-NAVI | – | M | M | D |
| REQ-154 | Running fully on the device, the Navi should start a text reply within 2 s, start a spoken reply within 3 s of the end of Matthew's speech, and produce ≥ 5 words per second [A: WP-006 benchmark]. | IV-LOC; DER | – | S | S | T |
| REQ-155 | Speech recognition should reach a word error rate ≤ 15% for Matthew's voice in a quiet room [A]. | DER | – | S | S | T |
| REQ-156 | All Navi functions (conversation, voice, memory, tool use) shall work with no network. No Navi data (conversations, memory, audio, logs) shall leave the device unless it goes in a cloud request that REQ-157 allows, or Matthew exports or transfers it himself from the device (REQ-008, 161, 217, 510; Table 8.4a A7); other device traffic follows REQ-464. | IV-LOC; CH-SAFE; REV-F09; REV-F37 | – | M | M | T |
| REQ-157 | Cloud mode shall be off by default and turned on only by Matthew on the device. While on, it shall show a persistent indicator and state which provider and which data each request sends. A cloud request carries only the current session's conversation and the memory categories Matthew has allowed for cloud mode in settings. Secrets and Captures class data (Table 8.10a), tool-log parameters and audio are never sent to the cloud provider, and any other data needs the confirm gate for that request (Table 8.4a A7). Turning cloud mode off shall take effect within 1 s and cancel any request in flight; it needs no confirm press, and the Navi may do it (Table 8.4a A13). Requests within these limits need no confirm press each: turning cloud mode on is the consent (Table 8.4a). | IV-LOC; CH-SAFE; DER; REV-F09; REV-F16; REV-F41 | – | M | M | T |
| REQ-158 | Jack-in: the Navi shall use device tools only through a deterministic tool layer with an allow-list of tool calls, never a raw shell. Every Navi action that transmits, emulates, writes, runs BadUSB, changes network settings or sends data off the device shall need the confirm gate (Table 8.4a), after a prompt that states exactly what will happen (tool, target, band or interface, payload summary, duration). Requests to the cloud provider while cloud mode is on follow REQ-157 instead. | BR-MAP; WP-002; CH-SAFE; REV-F05; REV-F09 | – | M | M | T |
| REQ-159 | The confirm gate shall be a dedicated physical button wired to the MCU and read only by it (REQ-419), and shall be enforced there, below the Navi, apps and Linux. Software, voice and battle chips shall not be able to satisfy it. Every confirm prompt shall state what will happen (tool, target, band or interface, payload summary, duration); one press covers only the action shown, and the prompt cancels after 15 s without a press [A]. The MCU builds and draws each prompt from the action's structured fields; text from outside the MCU (the Navi, an app, a chip, a tag or Linux) appears only in a separate area labelled with its source. The parameters shown are frozen when the prompt appears, and the action that runs is exactly the one shown. | CH-SAFE; DER; REV-F04; REV-F05 | M | M | M | T |
| REQ-160 | Content the Navi reads from tags, files, USB devices, networks or web pages shall be treated as data and shall not trigger tool actions that Matthew did not ask for (prompt-injection resistance), as shown by injection evals. This holds after such content is saved to the Navi's memory (REQ-161): it stays marked as external content and is never treated as an instruction. | CH-ENG; DER | – | M | M | T |
| REQ-161 | The Navi shall keep long-term memory (conversations, preferences, events) on the device, encrypted at rest. Matthew can view, edit, export and erase it, item by item or all at once. On T1, memory covers events, chips and progress. | IV-LOC; CH-SAFE | S | M | M | D |
| REQ-162 | Memory should hold at least 12 months of daily use without manual pruning [A]. | DER | – | S | S | A |
| REQ-163 | The device shall log every Navi tool action (time, tool, parameters, confirm result), and Matthew can view the log on the device. | DER | – | M | M | D |
| REQ-164 | On every tier, the Navi shall appear as an animated character with idle animations, reactions to events (tool success, low battery, chip inserted, charging) and scripted lines. On T1 this scripted Navi is the whole Navi. | BR-MAP; DER | M | M | M | D |
| REQ-165 | The Navi's voice shall be original or licensed for the intended use, and never cloned from a real person or an existing character. | CH-SAFE | – | M | M | I |
| REQ-166 | Every model used (language, speech-to-text, text-to-speech, wake word) shall have a licence that permits personal use, and commercial use if selling is chosen, recorded in the licence register. | CH-SAFE | – | M | M | I |
| REQ-167 | By default, the microphones shall capture audio only while push-to-talk is held. | DER; CH-SAFE; REV-F15; REV-F27 | – | M | M | T |
| REQ-168 | Matthew should be able to edit the Navi's name and personality notes on the device. | DER | S | S | S | D |
| REQ-169 | The Navi eval suite (persona, tool use, refusals, injection, privacy) shall pass before every software release. | DER | M | M | M | T |
| REQ-170 | The Navi and the UI shall use English. | DER; REV-F15 | M | M | M | D |
| REQ-171 | The Navi should warn Matthew of risks it can detect: battery over-temperature (on top of the protections in REQ-314 to 318), an unknown USB device acting as a keyboard, an open Wi-Fi network, a chip with an invalid signature. | IV-PERS | S | S | S | D |
| REQ-172 | Confirm-gate matrix: whether an action needs the confirm gate, needs none, or is barred shall depend on the action and on who starts it, as Table 8.4a sets. Each cell of the table is a test case (WP-012). | REV-F05; CH-SAFE | M | M | M | T |
| REQ-173 | An opt-in wake word could be added. It is off by default, runs on the device, and keeps the microphone indicator (REQ-257) on while it listens. | DER; REV-F15 | – | C | C | D |
| REQ-174 | The Navi and the UI could also support French. | DER; REV-F15 | C | C | C | D |

Table 8.4a: confirm gate by action and initiator (REQ-172)

Initiators:
- **UI:** Matthew presses a button in a tool's own screen on the device.
- **Navi:** the Navi's tool layer (REQ-158), including a tethered Navi (REQ-514).
- **Chip:** a battle chip's content or routine (REQ-205, 214).
- **App:** an app acting without a button press at that moment (timer, background or automation).
- **Linux:** the REQ-081 API, scripts or SSH on T2 and T3, or the tethered dev kit on T1.
- **USB host:** a computer driving the device's own USB interface. A login to the Linux console counts as Linux.

Values: **Gate** (one confirm press for each action), **Free** (no gate), **Barred** (the MCU refuses it, or the device's software does not provide it).

| # | Action | UI | Navi | Chip | App | Linux | USB host |
|---|---|---|---|---|---|---|---|
| A1 | Transmit IR | Free | Gate | Gate | Gate | Gate | Gate |
| A2 | Transmit Sub-GHz (fixed-code replay on a permitted channel, REQ-051, 084) | Gate | Gate | Gate | Gate | Gate | Gate |
| A3 | Emulate an NFC, 125 kHz or iButton tag or key | Gate | Gate | Gate | Gate | Gate | Gate |
| A4 | Write an NFC, 125 kHz or iButton tag, card or blank, including making chips | Gate | Gate | Gate | Gate | Gate | Gate |
| A5 | Run a BadUSB script | Gate | Gate | Gate | Gate | Gate | Gate |
| A6 | Change network settings on T2 and T3 (join or leave a network, hotspot, bridge, routing, VPN, firewall) | Free | Gate | Gate | Gate | Free (Linux-owned) | As Linux |
| A7 | Send data off the device over a network, USB or radio link (files, saved signals, dumps, Navi data) | Free (Matthew's own export); Gate for moving the Navi to another device (REQ-217) | Gate; Free for cloud requests within REQ-157's limits while cloud mode is on | Gate | Gate | Free (Linux-owned) | Free once Matthew has picked a data mode (REQ-459) |
| A8 | Start the lab test mode (REQ-420) | Gate plus owner action | Barred | Barred | Barred | Barred | Barred |
| A9 | Change a security setting: region, keys, turning cloud mode on or widening what it sends (REQ-157), debug unlock, PIN (REQ-462) | Gate (settings UI) | Barred | Barred | Barred | Barred | Barred |
| A10 | Any barred feature (REQ-402); retransmitting a view-only capture (REQ-051, 084); emulating a payment card (REQ-403); transmitting, or emitting a reader field, with an MCU-domain radio on a channel the TX limits table does not permit (REQ-400(a)), or over the air before REQ-417 is met | Barred | Barred | Barred | Barred | Barred | Barred |
| A11 | Turn on raw capture, packet capture or monitor mode (REQ-418) | Free | Gate | Gate | Gate | Free on its own interfaces (Linux-owned); Gate for MCU-domain raw capture (REQ-050) | Barred |
| A12 | Write or erase SPI flash through the header (REQ-073), or turn on a header power output (REQ-072) | Free | Gate | Gate | Gate | Gate | Gate |
| A13 | Turn cloud mode off (REQ-157) | Free | Free | Barred | Barred | Free (one initiator class with the Navi on the MCU; see notes) | Barred |
| A14 | Arm the shielded-enclosure test (ADR-0014): it allows only TX-table rows marked `shielded-ok`, only while the interlock reads a closed shielded enclosure whose leakage is recorded (REQ-417), and it ends when the fixture is removed, after 10 minutes [A] or on any fault | Gate plus owner action | Barred | Barred | Barred | Barred | Barred |

Notes:
- Reading and receiving (NFC and 125 kHz reads, Sub-GHz receive, IR learning) and bench I/O on the GPIO header need no gate from any initiator, except the A12 actions. Header power outputs follow REQ-072, REQ-216 and A12. Turning on raw capture, packet capture or monitor mode follows A11 (REQ-418).
- A6 and A7, and A11 on Linux's own interfaces, are Free from Linux because Linux owns its own network stack and Matthew is root there. The device's own software still follows REQ-156, 157, 418, 450 and 464; software Matthew installs falls under the lawful-use policy (REQ-401, 419).
- For A7, turning cloud mode on (A9, through the settings UI and the gate) is the consent for the requests that follow, within REQ-157's limits: a cloud request carries only the current session's conversation and the memory categories Matthew allows; anything more is a gated A7 action; Secrets and Captures class data, tool-log parameters and audio never go to the cloud provider. Turning it off (A13) needs no gate: it only reduces what leaves the device. Writing to the device's own microSD card is not "off the device".
- Where an initiator or action does not exist on a tier (the Navi and Linux on a T1 without a tether; on T1, A6, A13, and A11's packet capture and monitor mode), the cell does not apply to that tier.
- Every action in A1 to A5 lights the tool-activity indicator (REQ-256). Navi actions are logged (REQ-163) and so is every Sub-GHz retransmission (REQ-051).
- Where the cells are enforced (1.0.2, ADR-0008). The MCU enforces every cell of the actions it performs: A1 to A5, A8 to A10, A11's MCU-domain raw capture, A12, A13 (the cloud-mode setting is held by the MCU) and A14 (1.0.3). The Navi and Linux reach the MCU over the same REQ-505 link and are one initiator class there: a request's claimed origin (Navi or script) is shown in the prompt and the log but does not change the decision, so their cells are the same in these rows. For actions Linux performs itself (A6, A7 over Linux's own interfaces, A11 on Linux's own interfaces), the Navi's cells are enforced by its tool layer (REQ-158), which asks the MCU to show the prompt and read the confirm button; software Matthew runs as root is outside that claim (REQ-419(d)).

### 8.5 Battle chips (REQ-200 to 249)

| ID | Requirement | Source | T1 | T2 | T3 | Ver |
|---|---|---|---|---|---|---|
| REQ-200 | The device shall recognise a battle chip (a physical token with an NFC tag inside) through its NFC function and act on it within 1 s of insertion or tap [A]. | IV-FEAT | M | M | M | T |
| REQ-201 | A tap of a chip anywhere on the device's marked NFC area shall be recognised within REQ-200's time in at least 99 of 100 taps [A]. | IV-FEAT; DER; REV-F16 | M | M | M | T |
| REQ-202 | The device shall have a chip slot that holds one chip in reading position, the PET gesture; tapping (REQ-201) also works. | BR-MAP; DER; BD-Q6 | M | M | M | D |
| REQ-203 | Chips shall come in five kinds: tool chips (open a tool with a preset, for example "living-room TV remote", or run a saved routine, REQ-214), profile chips (load a set of settings or saved signals), ability chips (unlock a Navi ability, animation or skill pack), key chips (a physical extra factor, REQ-216) and Navi link chips (REQ-217). Ability chips, and the packs they unlock (REQ-515), carry content only and never add a tool, a tool call or a permission. | IV-FEAT; IV-CHIP | M | M | M | D |
| REQ-204 | The chip data format shall be documented, versioned and open. An unknown or malformed chip shall cause no action and no crash, and the device shall show a message within 1 s; this is tested with fuzzed chips. | DER; REV-F16 | M | M | M | T |
| REQ-205 | A chip shall never trigger a transmit, emulate, write, BadUSB or send-off-device action by itself; such actions need the confirm gate (Table 8.4a). | CH-SAFE; DER; REV-F05 | M | M | M | T |
| REQ-206 | Matthew shall be able to make chips on the device by writing to blank writable NFC tags. | IV-FEAT; DER | M | M | M | D |
| REQ-207 | Chips that the device writes (REQ-206) shall be signed with Matthew's key, and the device shall check the signature of every chip it reads, so that chip data (REQ-215) and signal provenance (REQ-051) can be trusted. The restricted mode for unsigned chips is REQ-222. | DER; IV-CHIP; REV-F44 | M | M | M | T |
| REQ-208 | Ordinary chips shall use low-cost, widely stocked writable NFC tags (ISO/IEC 14443 A, NFC Forum Type 2) with at least 500 bytes of user memory (NTAG215 class [A]) in a 3D-printed shell, at ≤ CAD 2 a tag at 10 or more [A]. | DER; IV-FIN; IV-CHIP; REV-F15 | M | M | M | I |
| REQ-209 | A chip that needs hardware the device lacks shall make the device show a message that names the missing capability and the tier or model that has it (user-facing names per REQ-421). | DER; REV-F12; REV-F16 | M | M | M | D |
| REQ-210 | No chip shall change the region, transmit limits, security settings or cloud mode. | CH-SAFE | M | M | M | T |
| REQ-211 | Chip names and art shall be original: no Capcom battle-chip names or art. The term "battle chip" itself is an internal working term (§5.1, REQ-421). | CH-SAFE; REV-F12 | M | M | M | I |
| REQ-212 | The device should keep a library of the chips it has seen and what they hold, and the Navi should react to each chip. | DER | S | S | S | D |
| REQ-213 | Inserting a chip in the slot could wake the device from standby (depends on the slot sensor, Phase 2). | DER | C | C | C | D |
| REQ-214 | A tool chip shall be able to hold a routine of up to 16 steps [A] across tools, run from one insertion or tap. Examples: TV and soundbar on; bench mode with the UART console at a set baud rate and a logic capture armed. Any step that transmits, emulates, writes or sends data off the device pauses at the confirm gate, which shows that step (REQ-172, 205). | IV-CHIP; DER | M | M | M | T |
| REQ-215 | A chip shall be able to carry small signed data itself, not only a reference: saved IR codes, a fixed-code signal of Matthew's own (REQ-051, 084), a contact card or a note, and on T2 and T3 a Wi-Fi network. Secrets are encrypted to Matthew's devices. Content larger than the tag holds stays on the device or microSD, and the chip carries its reference and hash. | IV-CHIP; DER | M | M | M | T |
| REQ-216 | A key chip should act as a physical extra factor. Matthew can require a key chip for chosen risky modes (BadUSB, powered GPIO outputs, the lab test mode): while it is in the slot, or for 10 minutes after a tap [A], those modes are available through their normal controls, including the confirm gate; removing it makes them unavailable again. A key chip can only add a requirement: it never unlocks a mode by itself, never replaces the confirm gate, and never changes the region, transmit limits, security settings or cloud mode (REQ-205, 210, 420). | IV-CHIP; DER; REV-F19 | S | S | S | T |
| REQ-217 | A Navi link chip should hold the Navi's identity key, encrypted, so that inserting it in another Hardline authorises moving the Navi and its memory to that device over an encrypted local link (for example T1 to T2). Nothing goes to the cloud unless Matthew opts in. The move needs the confirm gate on both devices and mutual authentication of the two devices; the chip alone is never enough (Table 8.4a A7). Losing the chip does not lose the Navi: a recovery path protected by Matthew's PIN or backup exists [A]. | IV-CHIP; IV-NAVI; CH-SAFE | S | S | S | D |
| REQ-218 | A chip should also be readable by a phone: each carries a standard NDEF record with its name and a short plain description, separate from the signed Hardline record and never holding a secret. | IV-CHIP; DER | S | S | S | D |
| REQ-219 | Chip detection should not drain the battery in standby: the reader wakes on a slot sensor or on the NFC front end's low-power card detection instead of polling all the time [A], and reading still meets REQ-200. | IV-CHIP; DER | S | S | S | T |
| REQ-220 | The chip slot shall reserve electrical contacts (power, ground, I²C and a detect line [A]) so that later chips can carry active hardware, such as a sensor, storage or an extra radio front end. First chips are NFC only. The contacts carry no power until a later, reviewed design enables it (then current-limited, REQ-309), and they are ESD-protected (REQ-608). They give no access to a bus that carries charger, fuel-gauge or other protection settings (REQ-314). | IV-CHIP; DER; BD-Q8; REV-F11; REV-F49 | M | M | M | I, T |
| REQ-221 | Key chips and Navi link chips should use a tag that cannot be copied: a crypto tag with AES challenge–response (NTAG 424 DNA class [A]), priced in Phase 2. | DER; IV-CHIP; REV-F15 | S | S | S | I |
| REQ-222 | Chips that are unsigned, or whose signature fails the check, should run only in a restricted mode (cosmetic and read-only content). | DER; REV-F44 | S | S | S | T |

### 8.6 UI, input and display (REQ-250 to 299)

| ID | Requirement | Source | T1 | T2 | T3 | Ver |
|---|---|---|---|---|---|---|
| REQ-250 | Every tier shall have a colour display that shows the Navi animated at ≥ 20 frames per second [A] in its companion region (on T1 at most 120 × 120 pixels [A: WP-027]) while an animation plays, idle animations included; between animations the Navi may be shown as a still image, and nothing is drawn while the screen is off. Screen changes and menus are not animations and have no frame-rate floor. The display is at least 1.9 in diagonal on T1 and 2.8 in on T2 and T3 [A]. | BR-MAP; DER; BD-Q5 | M | M | M | I, T |
| REQ-251 | The display should be readable indoors and outdoors in shade (≥ 400 cd/m² [A]). | DER | S | S | S | T |
| REQ-252 | Every tier shall have a 5-way D-pad, a Back button, a power button and a dedicated confirm button. The confirm button sits below the case surface, needs a press force of at least 2 N [A: WP-009], and is not pressed in a pocket-carry test (procedure in WP-012). T2 and T3 add a push-to-talk button. | REF-FZ; REF-F1; DER; REV-F16 | M | M | M | I, T |
| REQ-253 | With the Linux domain off, booting or hung, any button press shall produce a visible response within 100 ms [A]: on the screen if it is on; if the screen is off or asleep, from the status LED, with the screen showing a picture within 300 ms [A] of the press. | BR-REF; DER | M | M | M | T |
| REQ-254 | Text entry shall be possible on every tier with an on-screen keyboard; T2 and T3 add USB or Bluetooth keyboards and voice dictation. | IV-NAVI | M | M | M | D |
| REQ-255 | The device shall have an RGB status LED, a vibration motor and a speaker or buzzer, with a silent mode. | DER | M | M | M | D |
| REQ-256 | A dedicated tool-activity indicator (an LED, or a screen marker that apps cannot cover), driven by the MCU rather than apps, shall be on whenever the device transmits Sub-GHz or IR, emulates or writes over NFC or 125 kHz, emulates or writes an iButton key or blank, or runs a BadUSB script. | CH-SAFE; DER; REV-F18; REV-F41 | M | M | M | T |
| REQ-257 | A microphone indicator shall be on whenever a microphone captures audio. | CH-SAFE | – | M | M | T |
| REQ-258 | Any tool's landing screen should be reachable in three presses or fewer from the home screen, or with one battle chip. | DER | S | S | S | D |
| REQ-259 | T2 and T3 shall have a speaker and microphones with which speech recognition reaches a word error rate ≤ 25% [A: Must floor; WP-006] for Matthew at 0.5 m in a room at 40 dBA or quieter. The ≤ 15% target is REQ-155. | IV-NAVI; REV-F16; REV-F17 | – | M | M | T |
| REQ-260 | The device should have a 3.5 mm headset jack, as the Flipper One does (a Should on T3, a Could on T2). | REF-F1; BD-Q7 | – | C | S | D |
| REQ-261 | The device should have a touchpad or touch input for pointer control in Linux, as the Flipper One has (a Should on T3, a Could on T2). | REF-F1; BD-Q7 | – | C | S | D |
| REQ-263 | Brightness, screen timeouts and sounds shall be adjustable. | DER | M | M | M | D |
| REQ-264 | T2 and T3 shall show separate status icons, driven by the radio service, whenever the Wi-Fi, Bluetooth or cellular radios are on. | REV-F18; DER | – | M | M | T |
| REQ-265 | T3 should provide dedicated buttons for common app actions and an app switcher, as the Flipper One does (five app buttons: Esc, View, Power, Edit, Run; S2). | REF-F1; REV-F06 | – | – | S | I |

### 8.7 Power and battery (REQ-300 to 349)

| ID | Requirement | Source | T1 | T2 | T3 | Ver |
|---|---|---|---|---|---|---|
| REQ-300 | Each tier shall run from a rechargeable lithium-ion or lithium-polymer battery with a datasheet and safety certification (REQ-408). | CH-SAFE | M | M | M | I |
| REQ-301 | The battery shall be protected against over-charge, over-discharge, over-current and short circuit, and charging shall stop outside the cell datasheet's charge-temperature range, measured by a thermistor. | CH-SAFE | M | M | M | T |
| REQ-302 | The device shall charge from standard USB-C chargers at 5 V. | REF-FZ; REF-F1; DER; REV-F15 | M | M | M | T |
| REQ-303 | The device shall keep every P2 function working while charging, and T1 shall not lose charge in P2 on a 15 W charger. | DER; REV-F16 | M | M | M | T |
| REQ-304 | A full charge from a 15 W charger should take ≤ 3 h on T1 and ≤ 4 h on T2 and T3 [A]. | DER | S | S | S | T |
| REQ-305 | The device shall meet the battery-life targets in the table below [A: until power-engineer's budget, WP-005]. | DER; REF-FZ | M | M | M | A, T |
| REQ-306 | The device shall show the state of charge from a fuel gauge, accurate to ±5% [A]. | DER | M | M | M | T |
| REQ-307 | At low battery the device shall shut the Linux domain down cleanly, save state, and keep the MCU domain alive down to the cell's datasheet cut-off voltage plus a margin of 0.2 V for voltage sag [A: WP-005]. No file-system corruption after 20 forced low-battery cycles [A]. | DER; REV-F16 | M | M | M | T |
| REQ-308 | A ship mode or hard-off should keep ≥ 50% charge after 6 months off, starting full [A]. | DER | S | S | S | A, T |
| REQ-309 | GPIO, USB host, M.2 and chip-slot contact power outputs shall be budgeted and current-limited so that no accessory can pull the battery or any rail out of specification [A: limits from power-engineer]. | DER; REV-F11 | M | M | M | A, T |
| REQ-310 | The USB-C port shall be a correctly terminated sink when charging and shall never back-feed a host. | DER | M | M | M | T |
| REQ-311 | A real-time clock should keep time while the device is off. | DER | S | S | S | T |
| REQ-312 | The battery should be replaceable with a screwdriver: on a keyed connector (REQ-318), with no glue. | DER; REV-F10 | S | S | S | I |
| REQ-313 | T2 and T3 should accept USB Power Delivery input from 5 to 20 V for faster charging, including PPS [A: PPS range; the Flipper One accepts 3.6–24 V in PPS mode, S2]. | REF-F1; DER; REV-F15 | – | S | S | T |
| REQ-314 | Charge voltage and charge current shall never exceed the cell datasheet's maxima, with power-on defaults that stay within them if firmware never runs. Verified by measurement and by fault injection on the current-limited bench supply (REQ-409). | CH-SAFE; REV-F10 | M | M | M | T |
| REQ-315 | The device shall stop drawing load from the cell (shutting down to ship mode or hard-off) outside the cell datasheet's discharge-temperature range, measured by the cell thermistor. Operation below 0 °C (REQ-609) applies only if the cell is rated for it. Verified by fault injection (REQ-409). | CH-SAFE; REV-F10 | M | M | M | T |
| REQ-316 | The temperature protections of REQ-301 (charge) and REQ-315 (discharge) shall act through the charger and the MCU domain alone, with no dependence on the Linux domain or the Navi; the charge cut-off also works without MCU firmware (REQ-317). REQ-171 adds a warning on top. Verified by fault injection with the Linux domain off and with it hung (REQ-409). | CH-SAFE; REV-F10; REV-F39 | M | M | M | T |
| REQ-317 | Over-charge, over-discharge, over-current and short-circuit protection shall be in hardware (a protection circuit on the cell or the board) and shall work with firmware absent or hung. The charge-temperature cut-off of REQ-301 shall also be in hardware (the charger's thermistor input or a protection IC) and shall work at power-on defaults, with MCU firmware absent, hung or in reset. Verified by fault injection (REQ-409), with the MCU held in reset for the cut-off. | CH-SAFE; REV-F10; REV-F39 | M | M | M | T |
| REQ-318 | The battery connector shall be keyed so that the cell cannot be connected reversed, or the board shall survive a reversed cell connected for 10 min with no damage and a temperature rise of at most 10 K at the connector and at the reverse-protection part [A: duration and limit from WP-005; connector polarity is not standard across cell vendors]. Verified by inspection and by fault injection (REQ-409). | CH-SAFE; REV-F10; REV-F43 | M | M | M | I, T |
| REQ-319 | Each USB-C port shall have VBUS over-voltage protection that disconnects the device above its accepted input range and survives at least 20 V [A], T1 included; on T2 and T3 the rating is above the highest voltage they negotiate. | REV-F11 | M | M | M | T |
| REQ-320 | Each processor shall have brown-out reset, and below its minimum supply voltage the device shall enter a safe state: transmitters off, no flash or file-system writes, and the charger at its hardware defaults. | REV-F20 | M | M | M | T |
| REQ-321 | The MCU's secure world shall enforce these load rules, deciding from switch states and fixed worst-case values, never from measurement: (a) **emitter arbiter:** at most one of the NFC reader field, the 125 kHz reader field, Sub-GHz transmission and IR transmission is on at any time; (b) on T1, the 125 kHz reader field and the 5 V header output are never on together; (c) on T1, while the NFC reader field or IR transmission is on, microSD writes, the vibration motor and the speaker are refused; (d) a header output, a header signal pin driven high or another firmware-controlled load is switched on only if the worst-case sum for its rail then stays within the rail's sustained limit, counting each header output at its limiter's worst-case trip (REQ-072), each header signal pin driven high at its worst-case source current, and each other load at its design value (on T1: 5V0 at most 300 mA and 3V3_MAIN at most 600 mA, header signal pins 10 mA each with the 330 ohm series resistors fitted [A: WP-005]). T2 and T3 set their own exclusions in place of (b) and (c) from their power budgets. In every combination these rules allow, the peak battery current with a 20% margin, at REQ-072's worst-case trips and at the loaded cut-off voltage (3.0 V on T1), shall stay below the lowest over-current trip of the cell's protection circuit (2.0 A on T1). Verified by analysis of the power budget and by test: each initiator tries to start two emitters together, and each combination that (b) and (c) forbid, with both header outputs loaded at their limits; the second request is refused and the measured battery peak stays within the budget. | DER | M | M | M | A, T |

Battery-life targets for REQ-305 [A]. The Flipper Zero claims up to 28 days from a 2100 mAh cell (REF-FZ); T1's colour display costs standby time.

| Profile | Conditions | T1 | T2 | T3 |
|---|---|---|---|---|
| P1 Standby | Screen off, MCU asleep, Linux off, wakes on a button | ≥ 14 days | ≥ 7 days | ≥ 5 days |
| P2 Tools | Screen on half the time, tool use at the duty cycle defined in WP-005 (`docs/hardware/power-budget.md` §4) [A], Linux off | ≥ 8 h | ≥ 8 h | ≥ 8 h |
| P3 Navi ready | Linux idle, Wi-Fi connected, screen on a quarter of the time | – | ≥ 8 h | ≥ 8 h |
| P4 Navi talking | Continuous voice conversation | – | ≥ 2 h | ≥ 2.5 h |
| P5 Network | Bridging both Ethernet ports at ≥ 500 Mbit/s, screen off | – | – | ≥ 3 h |

### 8.8 Mechanical and enclosure (REQ-350 to 399)

| ID | Requirement | Source | T1 | T2 | T3 | Ver |
|---|---|---|---|---|---|---|
| REQ-350 | Each tier shall be a custom PCB, or set of PCBs, from JLCPCB or PCBWay, in an enclosure 3D-printed on Matthew's Prusa MK3. | IV-FIN; CH-TOOL | M | M | M | I |
| REQ-351 | Size and mass should be within: T1 110 × 50 × 28 mm and 150 g (Flipper Zero: 100.3 × 40.1 × 25.6 mm, 102 g); T2 140 × 70 × 32 mm and 300 g; T3 160 × 75 × 42 mm and 450 g (Flipper One: 155 × 67 × 40 mm) [A]. | REF-FZ; REF-F1; DER | S | S | S | I |
| REQ-352 | Printed parts shall use PETG or ASA, or TPU for flexible parts such as bumpers and button guards [A], need no glue, take screws in heat-set inserts or captive nuts, and print without supports where possible. | CH-TOOL; DER | M | M | M | I |
| REQ-353 | No metal, metal-filled or carbon-filled material shall sit over an antenna, and rf-engineer's keep-outs shall be met. | DER | M | M | M | I |
| REQ-354 | The battery bay shall leave room for cell swelling (≥ 10% of cell thickness [A]), have no pressure points or sharp edges, and hold the cell in a drop. | CH-SAFE; DER | M | M | M | I, T |
| REQ-355 | USB-C, the GPIO header and microSD (on T3 also 2 × RJ45, HDMI, USB-A and SIM) shall be reachable without opening the case. The M.2 module shall be reachable through a service cover. | IV-F1; DER | M | M | M | I |
| REQ-356 | The chip slot (REQ-202) should survive ≥ 5,000 insertions [A]. | DER | S | S | S | T |
| REQ-357 | The industrial design shall be original, copying no Capcom PET or Flipper design, logo or trade dress. | CH-SAFE | M | M | M | I |
| REQ-358 | T2 and T3 should be fanless (the Flipper One uses a passive heatsink). A fan is allowed only if analysis shows REQ-603 cannot be met without one. | REF-F1; DER | – | S | S | A, T |
| REQ-359 | The device should come apart with common screwdrivers, and each board should be replaceable. | DER | S | S | S | D |

### 8.9 Safety, legal and compliance (REQ-400 to 449)

| ID | Requirement | Source | T1 | T2 | T3 | Ver |
|---|---|---|---|---|---|---|
| REQ-400 | Region lock: each unit shall operate under exactly one configured region. Prototypes support only Canada (ISED) (D-04); another region needs Matthew's decision and its own rows in the TX limits table. (a) Every radio in the MCU domain (the Sub-GHz, NFC 13.56 MHz and 125 kHz tool radios of REQ-419(a), their reader fields included, and any other radio the MCU domain contains, such as one built into the MCU) shall stay within the configured region's band, power and duty-cycle limits from compliance-engineer's TX limits table (§8.9 notes), enforced in MCU firmware (REQ-419). These radios transmit, or emit a reader field, only on channels the table lists (default deny), with no user-tunable transmit frequency; receive tuning is free, subject to REQ-418. (b) On T2 and T3, Wi-Fi, Bluetooth and cellular comply through their certified modules' fixed regulatory domain (REQ-419(c)), not through the TX limits table; choosing a channel inside that domain, such as a hotspot channel (REQ-105, 113), is allowed. (c) IR and iButton are not radio (LEG §7, rows 1 and 13): they are outside the TX limits table and stay under REQ-401 and Table 8.4a. Changing region needs an owner action on the device and is logged. | CH-SAFE; BD-Q4; LEG §9; REV-F36 | M | M | M | T, I |
| REQ-401 | Transmit features shall stay disabled until a region is set and Matthew accepts the lawful-use policy at first run. The policy covers the receive rules (REQ-418), third-party radios and software (REQ-419), and use of transmit features in Canada only until a second region is added (D-04). Verified by negative tests: every transmitter is tried before setup from the UI, the Navi, a chip, an app, the Linux API and a USB host, and each attempt is refused. | CH-SAFE; DER; REV-F29; REV-F51 | M | M | M | T |
| REQ-402 | No build, app, battle chip or Navi skill shall implement: jamming or any denial of service; Wi-Fi deauthentication or disassociation floods; rolling-code or keyless-entry attacks; relay or range extension of a key, card or access exchange on any band (LF wake-up, UHF, 13.56 MHz, Bluetooth LE, UWB); vehicle key-fob protocol databases, "unlock a vehicle" features, immobiliser or key programming, or storing a key-fob signal to re-emit it for a vehicle; continuous-wave or swept transmission over the air; payment-card cloning, emulation or relay; credential-phishing portals; or any feature whose purpose is unauthorised access. Verified by inspection and by security-engineer's negative test suite (WP-011), in which a sample of each barred class is refused. | CH-SAFE; LEG §4 (D2, D3, D5); REV-F03; REV-F29 | M | M | M | I, T |
| REQ-403 | When the device detects a payment card, it shall show only that a payment card was found and keep no card data. | CH-SAFE; DER | M | M | M | T |
| REQ-404 | No Sub-GHz, NFC 13.56 MHz or 125 kHz radio hardware (transceiver or receiver ICs, modules and dev kits, and RF test equipment that can receive or transmit in those bands, such as SDR receivers, spectrum analysers and VNAs, as compliance-engineer lists in WP-014 part 2; passive tags and cards are not included) shall be bought, and no transmit feature on those radios shall be enabled, until (a) compliance-engineer's WP-014 memo records, as of the purchase date (and again before a transmit feature is first enabled), that no order under Radiocommunication Act s.5.01 applies (check V1b logged), or, if an order exists, its terms are recorded and a lawyer's written view is obtained, and (b) Matthew has signed off. Check V1b is repeated at each phase gate. Over-the-air transmission on those radios is further gated by REQ-417, which also sets how transmit-capable test equipment is used. Transmitting any rolling-code, hopping-code, encrypted or vehicle-key protocol, relaying, and continuous or swept carriers over the air are barred in every build and band, not only on vehicle or access-control bands (REQ-084, 402, 420). | BR-R3; CH-SAFE; LEG §0, §9; REV-F01; REV-F42 | M | M | M | I, T |
| REQ-405 | The design shall stay certification-friendly: pre-certified modules for Wi-Fi, Bluetooth and cellular; custom radio circuits only where no suitable module exists; space for regulatory labels; and a lab test mode that meets REQ-420. | IV-SELL; IV-N6; REV-F19 | M | M | M | I |
| REQ-406 | M.2 cellular modems shall be pre-certified modules, and the device shall not change their RF settings or identifiers (for example the IMEI). | CH-SAFE; DER | – | – | M | I |
| REQ-407 | Before any sale, RF exposure for a handheld used against the body shall be assessed to the rules of each market chosen (ISED for Canada) [A: standard list from WP-014]. Prototypes use the lowest transmit power that works. | DER; REV-F14 | M | M | M | A |
| REQ-408 | Cells shall have recognised safety certification and transport test reports [A: IEC 62133-2 and UN 38.3, to be confirmed in WP-014]. | CH-SAFE; REV-F14 | M | M | M | I |
| REQ-409 | During bring-up, every board revision shall first be powered from a current-limited supply, cells shall charge only on a fire-safe surface, and charging shall never be left unattended. | CH-SAFE | M | M | M | I |
| REQ-410 | Unintentional emissions should be designed to meet Canadian and US rules for digital devices [A: ICES-003 and FCC Part 15 Subpart B, to be confirmed in WP-014], and be pre-scanned at DVT. | IV-SELL; DER; REV-F14 | S | S | S | T |
| REQ-411 | A licence register shall list every third-party item (code, models, fonts, footprints, CAD, art) with its licence and obligations. Reusing Flipper Zero firmware brings GPL-3.0 obligations; whether to reuse it is decision O-6, recorded in a Phase 2 ADR. | CH-SAFE; REV-F22 | M | M | M | I |
| REQ-412 | No Capcom or Flipper names, logos, characters or assets shall appear in the product, firmware, UI or packaging; this includes the Capcom-derived working terms in §5.1 (REQ-421). Factual references in documentation are allowed. | CH-SAFE; REV-F12 | M | M | M | I |
| REQ-413 | "Hardline" shall be used as a codename only. Product and model names need professional trademark clearance before any public launch or sale. | TM | M | M | M | I |
| REQ-414 | Repo licences shall be chosen before the Release phase, or before any third-party-derived code is published, whichever comes first. | IV-LIC; CH-SAFE | M | M | M | I |
| REQ-416 | Parts should be RoHS-compliant [A], so that selling stays possible in markets that require it if Matthew ever widens the scope beyond Canada and the US (§3). | IV-SELL; REV-F35 | S | S | S | I |
| REQ-417 | No radio without ISED certification, and no certified module outside its grant, shall transmit over the air until compliance-engineer has recorded the legal basis (WP-014 route R2, R3 or R4) in `docs/compliance/`; this covers NFC and 125 kHz reading too, because a reader emits a field. Until then radio tests are conducted only, into a load or attenuator in a shielded enclosure. A test counts as conducted only if its recorded leakage is at most −70 dBm EIRP at 1 m in any 1 kHz resolution bandwidth for the Sub-GHz chains, and, for 13.56 MHz and 125 kHz, no carrier is detectable at 30 cm from any surface of the enclosure, with the loop probe and the instrument noise floor recorded [A: rf-engineer's proposal (WP-008); compliance-engineer confirms or replaces it from RSS-Gen after check V5, before the first conducted RF test (WP-014 part 2)]. RF test equipment that can transmit (a VNA port, a signal generator) is used only into a load, an attenuator or the conducted input of the device under test, never into an antenna, until WP-014 records a legal basis for that use. | LEG §8, §9; REV-F02; CH-SAFE; REV-F42; REV-F43 | M | M | M | I, T |
| REQ-418 | Raw signal capture (REQ-050), packet capture (REQ-113) and monitor mode (REQ-114) shall be off by default, turned on only by Matthew (Table 8.4a A11), and used only on his own equipment, on broadcast or public-by-design signals, or with consent (lawful-use policy, REQ-401). Captures are stored encrypted (Table 8.10a), stay on the device unless Matthew exports them himself, and are never sent off the device automatically. | LEG §7 (row 14), §9; CH-SAFE; REV-F41 | M | M | M | I, T |
| REQ-419 | Enforcement boundary. (a) The tool radios and emitters (Sub-GHz, NFC, 125 kHz, IR, iButton) shall connect only to the MCU domain. MCU firmware enforces the region lock and TX limits (REQ-400(a)), the view-only and provenance rules (REQ-051, 084), the barred features it can detect (REQ-402) and the confirm gate (REQ-159, 172); the Linux domain reaches these tools only through the REQ-081 API over the REQ-505 link and cannot change any limit. (b) The confirm button is wired to the MCU and read only by it. (c) On T2 and T3, Wi-Fi, Bluetooth and cellular come from pre-certified modules whose regulatory domain is fixed to the configured region and cannot be changed from Linux userland, root included. ADR-0017 sets the approach: a module that holds the region below Linux, chosen by a decision rule at the T2 architecture step after Proto-A experiment E1; if only a signed, locked release image can hold it, (c) is revised under change control (O-10), not waived. (d) Third-party M.2 or USB radios, and software Matthew installs on Linux, are outside the region-lock claim and fall under the lawful-use policy (REQ-401); ADR-0017 states where (c) ends and (d) begins. (e) The MCU itself (its bootloader) verifies the signature of every MCU firmware image and TX limits table before installing it (REQ-455), never the Linux domain or a USB host, and the MCU's boot strap and reset lines cannot be driven from the Linux domain or a USB host. The physical recovery paths of REQ-512 (the MCU's ROM-bootloader button or strap and SWD; on T2 and T3 also the SoC's USB recovery button) are owner paths that need physical access and fall outside the region-lock claim. Verified by trying to bypass each limit as root on Linux (T2, T3) and over USB and the app API (every tier), including flashing unsigned MCU firmware and a modified TX limits table from root on Linux and from a USB host; both are refused. | REV-F04; LEG §9; CH-SAFE; REV-F38; REV-F50 | M | M | M | T |
| REQ-420 | The lab test mode (continuous transmission on a set channel and power, for measurement) shall start only by an owner action on the device plus the confirm gate; time out automatically after 10 minutes [A]; be unreachable from the Navi, apps, chips, the Linux API and a USB host; and log every use. It is used only into a conducted output (load or attenuator) or in a shielded chamber at an accredited lab, never over the air outside such a chamber. Verified by test for the start conditions, time-out, unreachability and log, and by inspection of each use's record (the conducted set-up, or the lab's chamber record) for where it was used. | REV-F19; LEG §4 (D5), §9; REV-F43 | M | M | M | T, I |
| REQ-421 | Every user-facing term (feature names, UI strings, file extensions, API names that users see, and user documentation that ships with the product) shall be original, shall not use the Capcom-derived working terms in §5.1, and shall be screened by compliance-engineer (WP-021) before UI work that uses it starts. Matthew decides the final product-facing names at the brand step (REQ-413, O-4). | REV-F12; CH-SAFE | M | M | M | I |
| REQ-422 | No RF firmware, RF schematics or RF layout (including capture and replay code) shall be published, and no unit given, lent, leased or sold to anyone, until a Canadian lawyer has reviewed the points in WP-014 §10 and Matthew has signed off; giving or selling also needs the certification route (§3). Published material then states the lawful purpose, carries a lawful-use notice and contains no vehicle-theft how-to (WP-014 D6). | LEG §0 (C5), §4 (D6), §7 (rows 16 to 18); CH-SAFE | M | M | M | I |

**Notes to §8.9**

Legal status in Canada (replaces the v0.1 note on REQ-404). From WP-014 part 1, dated 2026-12-01; a research memo, not legal advice. The statute text was read there and is cited here, not re-opened for this document.

- Radiocommunication Act s.4(5) bars making, importing, distributing, leasing, selling or possessing any apparatus, device or component that the Minister specifies by order under s.5.01(1). An order can reach only devices the Minister thinks are likely used to intercept and use or divulge radiocommunications for a purpose the order names; s.5.01(2) allows exemptions. Both have been in force since 2024-06-20. An order may incorporate a device list that is not published in the Canada Gazette (s.5.02).
- No order under s.5.01 was found as of 2026-12-01, by four routes: the statute, ISED's forward regulatory plan, the national action plan on auto theft (which says that in April 2026 ISED was still examining options) and a Gazette-targeted search. The Gazette's own index and ISED's orders list have not been searched for anything after 2026-09-21 (check V1b).
- Criminal Code s.333.2 (in force 2024-07-20): possessing an electronic device suitable for vehicle theft for the purpose of vehicle theft (s.333.2(1)), or, without lawful excuse, making, repairing, selling, importing, exporting, distributing or making one available, knowing it has been used or is intended for vehicle theft (s.333.2(2)), is an offence, with a maximum of 10 years.
- The Act's "last amended 2026-11-01" is the repeal of s.12 (ticket offences). Sections 4, 5.01 and 10 are unchanged since 2024-06-20.
- Also relevant: s.4(1) (a radio authorization or an exemption is needed to install, operate or possess radio apparatus, which drives REQ-417); s.4(4) with the s.2 definition of a jammer (on a literal reading, an uncertified prototype that can emit a continuous carrier is "capable of causing interference", which drives REQ-420); s.9(2) (interception, which drives REQ-418).
- WP-014's conditions for treating F01 as cleared, and where this document carries them: C1 V1b logged on the day of each RF purchase approval (REQ-404); C2 REQ-404 rewritten; C3 rules D1 to D7 adopted (REQ-084, 402, 420, 422 and the project rule below); C4 no over-the-air transmission from uncertified radios until V4 and V6 (REQ-417); C5 a lawyer's review before publishing RF firmware or schematics, giving a unit or selling (REQ-422); C6 V1b re-run at each phase gate (REQ-404).
- Project rule (WP-014 D7): if anyone tells Matthew they intend vehicle theft, the project gives no further help or supply, and the notice and date are recorded.

TX limits table (REQ-400(a); owner compliance-engineer, WP-014 part 2):

- Scope: the MCU-domain radios of REQ-400(a), with rows for NFC and 125 kHz reader operation as well as for transmitting (REV-002 F36). Wi-Fi, Bluetooth and cellular comply through REQ-419(c), and IR and iButton are not radio (REQ-400(b), (c)); none of them has rows.
- One row per band or channel per region, with these columns: band, region, maximum power, duty cycle, source section, legal basis (certified module grant, licence-exempt standard, developmental licence, or conducted only), over-the-air status per phase (barred, conducted only, permitted) and protocol class (fixed-code replayable, or rolling, hopping or encrypted view-only).
- Default deny: MCU firmware transmits, or emits a reader field, only on channels the table lists; there is no user-tunable transmit frequency; receive tuning is free, subject to REQ-418. A radio with no row stays off, including any radio built into the MCU (REV-002 F48).
- The limits come from ISED documents (RSS-Gen, RSS-210) after check V5. This document quotes no power or duty-cycle figure.
- Until V1b, V4 and V5 close, the 125 kHz, 13.56 MHz and Sub-GHz bands are conducted-only in Proto-A [A: these are the bands commonly used by access cards, immobilisers and keyless entry, per WP-014 §9].
- 868 MHz is a European band: receive-only, or absent, in the Canada region until V5 shows that transmitting there is lawful.

### 8.10 Privacy and security (REQ-450 to 499)

| ID | Requirement | Source | T1 | T2 | T3 | Ver |
|---|---|---|---|---|---|---|
| REQ-450 | The Navi's data (conversations, memory, audio, logs) and saved signals shall stay on the device unless Matthew opts in, feature by feature. No telemetry. Traffic the device starts on its own follows REQ-464. | CH-SAFE; IV-LOC | M | M | M | T |
| REQ-451 | Data shall be stored as Table 8.10a sets for its class: Navi data, saved captures and dumps, credentials, Wi-Fi passwords, API keys, SSH keys and chip secrets encrypted at rest; the plain classes as documented, human-readable files. | CH-SAFE; DER; REV-F08 | M | M | M | I, T |
| REQ-452 | Voice audio shall be processed in memory and discarded after transcription unless Matthew turns on saving. | CH-SAFE | – | M | M | T |
| REQ-453 | T2 and T3 should have a hardware microphone mute that cuts the microphones electrically. | DER | – | S | S | T |
| REQ-454 | An optional PIN should lock transmit tools, saved data and Navi memory, with rate-limited retries. | DER | S | S | S | T |
| REQ-455 | MCU firmware and Linux images shall be signed, and the device shall check the signature before installing: the MCU checks MCU firmware and the TX limits table (REQ-419(e)), and the Linux domain checks Linux images. The physical recovery paths of REQ-512 are the exception (REQ-419(e)). Matthew holds the keys and can unlock his own development builds. If units are ever given or sold to others, each owner can enrol their own signing key. | DER; REV-F22; REV-F38 | M | M | M | T |
| REQ-456 | Secure boot should be used where the platform supports it. | DER | S | S | S | I |
| REQ-457 | Release builds should lock debug ports and serial-console login; Matthew can re-enable them with an owner action. | DER | S | S | S | T |
| REQ-458 | The Linux domain shall have no default passwords, SSH by key only, no listening network services by default, and a default-deny inbound firewall. | DER | – | M | M | T |
| REQ-459 | When plugged into a computer, the device shall offer only charging until Matthew picks a USB mode on the device. Entering a physical recovery path (REQ-501, 512) counts as picking a mode. | DER; CH-SAFE; REV-F41 | M | M | M | T |
| REQ-460 | Factory reset shall crypto-erase all user data and user keys (Navi data, saved data, credentials, chip and pairing keys, the PIN). It shall not erase or change the boot and update verification keys, and it shall never weaken boot security. | DER; REV-F28 | M | M | M | T |
| REQ-461 | Security-engineer shall keep a STRIDE threat model covering physical access, malicious tags, chips and USB devices, network attacks, prompt injection into the Navi, and update integrity. | DER | M | M | M | I |
| REQ-462 | Only Matthew, through the settings UI and the confirm gate, shall be able to change security settings (region, keys, cloud mode, debug unlock, PIN); the Navi, apps and chips shall not. The one exception is turning cloud mode off, which needs no gate and which the Navi may also do (Table 8.4a A13). | CH-SAFE; DER; REV-F41 | M | M | M | T |
| REQ-463 | Third-party apps should run with declared permissions and reach the radios only through the radio service. | DER | S | S | S | T |
| REQ-464 | The device shall start no network traffic of its own (update checks, time sync, package-mirror access, connectivity checks) unless Matthew turns that item on; each is off by default and listed in settings. Traffic Matthew starts, and what joining a network he chose needs (association, DHCP, DNS for his own requests), is allowed. No telemetry (REQ-450). | REV-F09; CH-SAFE | – | M | M | T |
| REQ-465 | Matthew's signing and owner keys shall have an offline, documented backup (for example on paper or removable media kept apart from the device), made at first run (UC-13), so that losing the device or resetting it never blocks future updates. | REV-F28 | M | M | M | I, D |

Table 8.10a: data classes (REQ-080, 451)

| Class | Examples | How it is stored | Export when Matthew asks |
|---|---|---|---|
| Plain | IR codes, BadUSB scripts, chip routines without secrets, settings without secrets, the chip library's names and descriptions | Documented, versioned, human-readable files on microSD | As stored |
| Captures | Sub-GHz captures; NFC, 125 kHz and iButton dumps; raw recordings and packet captures (REQ-418) | Encrypted at rest, documented format inside | Decrypted to documented human-readable files, after the PIN if one is set (REQ-454) |
| Secrets | Credentials, Wi-Fi passwords, API keys, SSH keys, chip secrets (REQ-215), owner, signing and pairing keys | Encrypted at rest | Only inside an encrypted backup (REQ-510) or the offline key backup (REQ-465) |
| Navi data | Conversations, memory, saved voice audio, the Navi's tool log | Encrypted at rest (REQ-161, 452) | Matthew can view, edit and export it (REQ-161); it leaves the device only in cloud requests within REQ-157's limits, or by his own export or transfer (REQ-156) |

A script that contains a secret should be marked by Matthew and stored as a secret.

### 8.11 Software and updates (REQ-500 to 549)

| ID | Requirement | Source | T1 | T2 | T3 | Ver |
|---|---|---|---|---|---|---|
| REQ-500 | MCU firmware shall be updatable over USB from a computer with no special hardware; on T2 and T3 also from the Linux domain. In both cases the MCU verifies the image before installing it (REQ-419(e)). | DER; REV-F38 | M | M | M | D |
| REQ-501 | A recovery mode, entered with a button combination, shall restore working firmware even after a bad app or a failed update. | DER | M | M | M | T |
| REQ-502 | Losing power at any point of an update shall leave the device bootable (A/B or recovery image for Linux). | DER | M | M | M | T |
| REQ-503 | Updates shall install offline from a file (microSD or USB), and over the network on T2 and T3. | IV-LOC; DER | M | M | M | D |
| REQ-504 | Tools and features shall be apps on a stable, documented app API (the brief's plugin system). Loading apps from microSD is REQ-515. | BR-MAP; REV-F44 | M | M | M | I, D |
| REQ-505 | The MCU-to-Linux link shall use a documented, versioned protocol that tolerates either side restarting. | DER | – | M | M | T |
| REQ-506 | Every processor domain shall have a hardware watchdog that restarts it when its software hangs. | DER; REV-F20 | M | M | M | T |
| REQ-507 | Builds should be reproducible from the repo with pinned toolchain versions. | CH-ENG; DER | S | S | S | I |
| REQ-508 | The device shall show the versions of its MCU firmware, Linux image and Navi models. | DER | M | M | M | I |
| REQ-509 | Navi models should be updatable separately from the OS image. | DER | – | S | S | D |
| REQ-510 | Settings and data should be exportable as encrypted backups to microSD or a computer, by data class (Table 8.10a). | DER; REV-F08 | S | S | S | D |
| REQ-511 | All software and design files shall be organised for open-source publication at Release (licences per REQ-414); RF firmware, RF schematics and RF layout are published only once REQ-422 is met. | IV-LIC; CH-PH; LEG §7 | M | M | M | I |
| REQ-512 | A recovery path that cannot be bricked shall exist: the MCU's ROM bootloader, entered by a strap or button reachable without opening the case, or SWD (REQ-550). On T2 and T3, the SoC's USB recovery mode shall also be reachable through a button. These are owner paths that need physical access, outside the region-lock claim (REQ-419(e)). Verified by corrupting both the application and the bootloader, then recovering. | REV-F20; REV-F38 | M | M | M | T |
| REQ-513 | The MCU shall detect a hung Linux domain (by watchdog, or by 10 s without a heartbeat on the REQ-505 link once it was up [A: WP-020]) and power-cycle it, using REQ-005's shutdown request and 10 s force-off. | REV-F20; DER; REV-F43 | – | M | M | T |
| REQ-514 | During T1 EVT, T1 should connect over USB to the Linux dev kit that runs the Navi, using the REQ-505 protocol, so that the Navi can use T1's tools through the REQ-081 API, the confirm gate and the limits in REQ-419. | REV-F21; BD-Q2 | S | – | – | D |
| REQ-515 | Apps should load from microSD. | BR-MAP; REV-F44 | S | S | S | D |

### 8.12 Debug and test (REQ-550 to 599)

| ID | Requirement | Source | T1 | T2 | T3 | Ver |
|---|---|---|---|---|---|---|
| REQ-550 | Every custom PCB revision shall expose MCU SWD (or equivalent) and debug UARTs for the MCU and Linux domains on headers or test pads reachable without desoldering. (The Flipper One has a debug port for both processors.) | CH-ENG; REF-F1 | M | M | M | I |
| REQ-551 | Every power rail and key bus (I2C, SPI, UART) shall have a labelled test point. | CH-ENG | M | M | M | I |
| REQ-552 | Bring-up builds should have status LEDs for the main rails and boot state (may be left unfitted later). | CH-ENG | S | S | S | I |
| REQ-553 | Each power domain should have a way to measure its current (jumper or shunt). | DER | S | S | S | I |
| REQ-554 | Bring-up firmware shall test each subsystem and print PASS or FAIL over the debug UART. | DER | M | M | M | D |
| REQ-555 | A built-in self-test menu should check the display, buttons, LEDs, radios, audio and battery. Radio checks are receive-only or conducted (REQ-417) and never use the lab test mode (REQ-420). | DER | S | S | S | D |
| REQ-556 | Boards should carry a revision ID that firmware can read. | DER | S | S | S | I |
| REQ-557 | Logs from both domains shall be retrievable over USB. | DER | M | M | M | D |
| REQ-558 | Before the EVT gate, every requirement shall have a method, procedure and pass/fail criteria in `docs/test/verification-matrix.md`. | CH-PH; DER | M | M | M | I |
| REQ-559 | Verification shall use the approved tool kit where possible. Any test needing other equipment or a lab shall be flagged, with its cost, before the phase that needs it. | IV-GEAR | M | M | M | I |

### 8.13 Environmental (REQ-600 to 649)

| ID | Requirement | Source | T1 | T2 | T3 | Ver |
|---|---|---|---|---|---|---|
| REQ-600 | The device shall operate from 0 to +40 °C ambient (the Flipper Zero's rating, S1). | REF-FZ; REV-F15 | M | M | M | T |
| REQ-601 | The device shall charge only within the cell's datasheet charge-temperature range (REQ-301). | CH-SAFE | M | M | M | T |
| REQ-602 | The device should survive storage from −20 to +45 °C [A]. | DER | S | S | S | A |
| REQ-603 | At 25 °C ambient, in the heaviest profile of each tier (P2 on T1, P4 on T2, P4 or P5 on T3) while charging, held for 1 h, touchable surfaces shall stay ≤ 45 °C [A: limit and standard, for example IEC 62368-1, from WP-014]; the Linux domain throttles or shuts down to hold this. | DER; REV-F14; REV-F16 | M | M | M | T |
| REQ-604 | The device should operate at 10–90% relative humidity, non-condensing [A]. | DER | S | S | S | A |
| REQ-605 | The device should survive 1.0 m drops onto a hard floor on each face and corner with no loss of function [A]. | DER | S | S | S | T |
| REQ-606 | External connectors and touchable metal should withstand ±8 kV contact and ±15 kV air discharge [A: IEC 61000-4-2 level 4], tested at DVT. | DER; REV-F11 | S | S | S | T |
| REQ-607 | No ingress rating is required; splash resistance could be added. | DER | C | C | C | T |
| REQ-608 | Every external connector and exposed contact (USB-C, GPIO header, microSD, iButton contact and chip-slot contacts; on T2 and T3 also RJ45, HDMI, USB-A, SIM and headset jack where fitted) shall have ESD protection parts sized for ±8 kV contact discharge [A]. | REV-F11 | M | M | M | I, T |
| REQ-609 | The device should run on battery down to −10 °C [A], within the cell's rated discharge range (REQ-315). | DER; REV-F15 | S | S | S | T |

## 9. Cost ranges (CAD, indicative, ranges only)

US$ figures convert at 1.4265 (AS-04). Every number without a source in §12 is [A]; program-manager (WP-004) replaces them with dated quotes. Nothing here is approved spending: each purchase still needs Matthew's approval through a purchase request, and RF purchases also need REQ-404.

### 9.1 Unit BOM by tier

**Unit BOM** (used by REQ-010 and §9.2): parts per unit plus that unit's share of the PCB fabrication and assembly fees for the run, taken as 5 boards (the supplier minimum WP-015 found). It excludes tools, shipping, duties and taxes.

| Tier | Prototype run (5 boards) | At 1,000 units | Main cost drivers | Anchors and checks |
|---|---|---|---|---|
| T1 | 160–220 [A] | 55–100 [A] | Radio front-ends (Sub-GHz, NFC, 125 kHz), colour display, battery and power, 4-layer board and assembly fees | WP-015 should-cost (2026-12-01): CAD 195 per unit for a 5-unit build, CAD 461 for a one-off; 43% of the value verified. Flipper Zero retail US$169, about CAD 241 (S4) |
| T2 | 300–550 [A] | 180–320 [A] | Compute module with ≥ 4 GB RAM, Wi-Fi and Bluetooth, audio, larger battery and board | RK3576-class SoM, 4 GB RAM and 32 GB storage, from US$70, about CAD 100 (S5) |
| T3 | 500–900 [A] | 300–520 [A] | 8 GB compute module, two Gigabit Ethernet PHYs and jacks, HDMI, DisplayPort and USB PD, M.2 and SIM, a battery around 7,000 mAh, a 6- to 8-layer board, heatsink | 8 GB SoM US$115, about CAD 164 (S5); Flipper One from US$399, about CAD 569, with a 7,000 mAh battery (S2). Used only after WP-007 confirms the anchor module brings out the T3 I/O (REV-001 F31) |

Notes:

- WP-015 check of the T1 range: CAD 195 is inside it but near the top. WP-015's sensitivity (estimate lines 30% lower to 50% higher) gives CAD 162–251, and qty-10 prices give CAD 172, so the CAD 220 upper bound holds at about even odds for a first run. REQ-010's ADR trigger for T1 is CAD 264 (220 plus 20%). The lower bound moved from 100 to 160 because nothing in WP-015 supports a figure below about 160 at prototype quantity. The sourcing risks WP-015 found (MCU and NFC IC stock, an NRND listing, a single-source display, no certified cell that fits the concept bay) belong to part selection (WP-019 and WP-005), not to this range.
- Assembly fees matter at prototype quantity. JLCPCB lists a setup fee of US$8.18 (economic) or US$25.56 single-sided and US$51.12 double-sided (standard), a stencil from US$1.53 to US$16.42, and US$1.53 to US$3.07 per extended part type (S6).
- The SoM prices date from September 2025. The Flipper One specification says its RAM may be cut if memory prices don't fall (AS-07), so compute is the least certain line.
- A T3 at full Flipper One parity cannot be much cheaper to build than the Flipper One itself. Its value over the Flipper One is the Hardline toolset, the Navi and battle chips, not price.

### 9.2 Prototype spend per phase (T1 first, D-02)

Tools follow PR-001's list, each in one phase, as REV-001 D4 placed them; program-manager confirms or moves items in WP-004 (for example, the VNA could wait for EVT antenna work, which lowers Proto-A). Tool lines carry PR-001's status: only some prices are verified.

| Phase | What it buys | Range | Basis |
|---|---|---|---|
| Proto-A | Essential tools (PR-001 lines 1 to 10) plus the current-limited bench supply (line 12), needed for current-limited first power-ups of battery and charger dev boards (REQ-409) | 596–806 [A] | PR-001 Essential 397–607 (101.74 verified, rest estimates) plus KA3005PE+ 199.35 (verified; out of stock until about 2027-01-18) |
| | Debug and RF measurement tools: logic analyser (line 13), handheld VNA (line 19), SDR receiver (line 20), debug probe. RF items need REQ-404; the VNA is used as REQ-417 sets | 894–1,224 [A], plus the debug probe (not yet priced) | Logic 8 450–750 (estimate); VNA 393.80 (verified); RTL-SDR 50–80 (estimate; obsolete listing) |
| | Core-platform dev kits: MCU board, Sub-GHz, NFC, 125 kHz, IR, iButton, display, battery, charger and fuel-gauge boards, buttons, breadboards, NFC tags for chips. RF items need REQ-404 | 300–700 [A] | WP-004 |
| | Linux and Navi dev kit: 8 GB NPU-equipped board, storage, cooling, power supply, microphones, speaker | 250–500 [A] | 8 GB SoM from about CAD 164 (S5) plus carrier [A] |
| | T3 trial extras: USB Ethernet adapters, HDMI cable, M.2 adapter (Could) | 50–200 [A] | |
| | Shipping and duties | +15–25% [A] | |
| | **Proto-A total** | **about 2,400–4,300 [A]** | 2,404–4,288, as REV-001 D4 found |
| | **Envelope (D-03)** | **2,500** | Set by Matthew on 2026-12-02. A purchase that would take Proto-A spend above it returns to him as a purchase decision; WP-004 offers lower-cost picks or later phasing to fit |
| EVT (T1) | 5-unit T1 build at the §9.1 unit BOM (parts plus PCB and assembly share) | 800–1,100 [A] | 5 × 160–220; WP-015 gives 975 |
| | Enclosure prints, inserts and screws | 50–150 [A] | |
| | Shipping and duties on the boards and parts | 100–300 [A] | |
| | Reserve for one respin | 300–800 [A] | |
| | EVT tools: oscilloscope, soldering station, hot-air station, stereo microscope, fume extractor, consumables (PR-001 lines 11 and 14 to 18) | 1,432–2,452 [A] | REV-001 D4: oscilloscope 450–900 (PR-001's pick 1,421.21 is unverified), FX-888DX 211.78 (verified), hot air 250–400, microscope 250–500, FA-430 250–400, consumables 20–40 |
| | Shipping and duties on the EVT tools, at Proto-A's 15–25% (interim, REV-002 F45) | 215–613 [A] | 1,432–2,452 × 15–25%. WP-004 sets one shipping basis for every line |
| | **EVT (T1) total** | **about 2,900–5,400 [A]** | 2,897–5,415 |
| DVT (T1) | 5 to 10 revised T1 units at the §9.1 unit BOM | 800–2,200 [A] | 5 × 160 to 10 × 220 |
| | Enclosure iterations | 80–200 [A] | |
| | DIY pre-compliance kit: spectrum analyser (PR-001 line 21), near-field probes, attenuators. RF items need REQ-404; the analyser's signal generator is used as REQ-417 sets | 200–600 [A] | tinySA Ultra 200–300 (estimate) |
| | Shipping and duties on the units and parts | 100–300 [A] | |
| | Shipping and duties on the pre-compliance kit, at 15–25% (interim, REV-002 F45) | 30–150 [A] | 200–600 × 15–25% |
| | **DVT (T1) total** | **about 1,200–3,500 [A]** | 1,210–3,450. Add 1,500–4,000 [A] for a one-day EMC lab pre-scan, only if selling becomes likely |
| EVT (T2) | 3 compute modules, 6-layer carriers with assembly, parts, shipping and a respin reserve, run alongside T1 DVT | 1,700–3,700 [A] | SoM anchor S5 |

Totals: Proto-A through T1 DVT about **CAD 6,500–13,200 [A]**; adding T2 EVT, about **CAD 8,200–16,900 [A]**. 1.0.1 applies Proto-A's 15–25% shipping and duties to the EVT and DVT tool lines too, as REV-002 F45 and D4 computed; v1.0 gave 6,300–12,400 and 8,000–16,100. WP-004 replaces this interim basis with one shipping basis for every line, backed by dated quotes. These replace v0.1's 3,300–8,800 and 5,000–12,500, which left out the EVT tools (REV-001 F13) and counted EVT boards twice (F25).

For comparison, going straight to T3 at EVT would cost about **CAD 3,000–7,000 [A]** for that phase alone (3 units with 8 GB modules, an 8-layer impedance-controlled carrier, two Gigabit Ethernet ports, HDMI, USB 3 and PCIe routing, a likely respin), and it would need the oscilloscope and more debugging skill from the start.

### 9.3 Costs outside the plan (only if Matthew decides to sell)

- Formal radio, EMC and safety certification for Canada and the US: CAD 10,000–40,000 per tier [A], lower with pre-certified modules. Compliance-engineer to estimate (WP-014).
- Professional trademark clearance and filings for the brand and model names: CAD 2,000–6,000 per market [A] (TM).
- A Canadian lawyer's opinion (WP-014 §10): not estimated [A]; needed before REQ-422 releases anything.

## 10. Decisions

### 10.1 Decided by Matthew on 2026-12-02

Matthew accepted the recommended option for every question ("Please proceed"). ADR-0002 records the options and consequences.

| # | Question | Decision | Effect in this document |
|---|---|---|---|
| D-01 | Q1 Tier line-up | (a) Three tiers on one core platform. T1's Navi is scripted and animated only: it does not converse by voice or text, which starts at T2 | REQ-001 to 003; §7.1 |
| D-02 | Q2 First build target | (a) T1 core board first, with the Navi on a tethered dev kit | §7.5; REQ-011, 514 |
| D-03 | Q3 Proto-A budget envelope | CAD 2,500 (range CAD 1,400–3,500 as first proposed). REV-001 F13 and §9.2 put Proto-A at about CAD 2,400–4,300 with PR-001's tools: any purchase that would exceed the envelope returns to Matthew as a purchase decision, and every purchase still needs his approval | §9.2 |
| D-04 | Q4 Region for prototypes | (a) Canada (ISED) only | AS-02; §2; §3; REQ-400 |
| D-05 | Q5 T1 display and Navi | (a) Colour display with an animated, scripted Navi | REQ-250, 164 |
| D-06 | Q6 Battle chip form | (a) Chip slot plus tap | REQ-202 is now a Must |
| D-07 | Q7 T3 parity exceptions | (a) 1080p60 video as Must; 4K60, touchpad and headset jack as Should | REQ-006, 109, 121, 260, 261; Table 7.3a |
| D-08 | Q8 Active chips | (a) NFC-only chips first, with contacts reserved in the slot | REQ-220 is now a Must |
| D-09 | Phase 1 sign-off | Given in advance, on condition that REV-002 passes | Status line. REV-002 gave PASS WITH ACTIONS, not PASS; the lead session treated the condition as met and baselined v1.0. Matthew's confirmation and his O-2 answer are to be recorded with his sign-off (REV-002 F46) |

### 10.2 Open for Matthew

**OPEN.** None of these blocked the v1.0 baseline: the default in the fifth column applies until Matthew decides. O-2 was asked at the Phase 1 gate, but his advance sign-off (D-09) recorded no answer, so its default was applied at baseline; his answer is recorded here when he gives it (REV-002 F46).

| # | Decision | Options | Recommendation | Default until decided | Needed by |
|---|---|---|---|---|---|
| O-1 | Accept WP-014's "F01 cleared with conditions" (C1 to C6) | (a) Accept; (b) keep REQ-404 as a full legal hold and get a lawyer's opinion first | (a): four routes found no order under s.5.01, and REQ-404 still checks V1b and needs his sign-off for every RF purchase | REQ-404 holds every RF purchase | First RF purchase request |
| O-2 | Accept the Musts whose only sources are team-derived (DER or a design-review-board finding); listed below | Accept all, or strike some | Accept all: each is ordinary practice for a safe, debuggable, lawful handheld | They stay Musts (applied at baseline) | Asked at the Phase 1 gate; still open (F46) |
| O-3 | Parity exceptions beyond Q7's list (Table 7.3a, "Proposed") | (a) Keep them as T3 Shoulds; (b) raise any to Must | (a), for the same reason as Q7: a simpler first T3 carrier. Any can be raised before T3 EVT | (a) | T3 architecture (Phase 2) |
| O-4 | Product-facing names (§5.1) | The proposals in §5.1, or others | Decide at the brand step, after compliance-engineer's screen (WP-021) | Internal terms in documents only; UI strings wait for screened names (REQ-421) | Before UI strings are written |
| O-5 | Send ISED the written enquiry (WP-014 V6), and get a Canadian lawyer's opinion (WP-014 §10) | Now, later or not at all, for each | Send the ISED enquiry now: its answer decides whether uncertified Proto-A NFC, 125 kHz and Sub-GHz boards, and later the T1 EVT front-ends, may be used over the air (REQ-417, §7.5). Get the lawyer's opinion before publishing RF code or giving anyone a unit (REQ-422) | No over-the-air use of uncertified radios: conducted tests, or certified modules within their grant | ISED enquiry: before the first RF purchase request (REV-002 F47) |
| O-6 | Reuse Flipper Zero firmware (GPL-3.0) | (a) Reuse, accepting GPL-3.0 for the MCU firmware and, if units are ever given or sold, its duty to supply installation information (REV-001 F22); (b) write original firmware from datasheets and compatibly licensed reference code | (b), recorded as proposed in ADR-0018 (WP-018): the code that carries the safety claim has no Flipper equivalent, the MCU differs, and GPL-3.0 would cut across REQ-414, REQ-422, O-7 and the signed-update design | No Flipper code is copied | Before MCU firmware work starts (the architecture gate) |
| O-7 | Where RF firmware, RF schematics and RF layout live until REQ-422 is met, given that the project repo is public | (a) A private repository or branch, merged into the public repo after the lawyer's review; (b) get the lawyer's review before RF work starts; (c) make the repo private (public forks made before then stay public, S13) | (a): work continues and nothing RF is published early | RF schematics, RF layout and RF firmware go to a private repository or branch until REQ-422 is met; nothing RF is pushed to the public repo. A branch qualifies only if it is never pushed to the public repo: GitHub sets visibility per repository, and a public repository's code is visible to everyone (S13) | Before Phase 2 RF schematic work (REV-002 F52) |
| O-8 | Change the charter's repo layout for RF files (REV-002 F52). `CLAUDE.md` puts RF files in this public repo: rf-engineer's `hardware/rf_*.kicad_sch`, the RF firmware inside `firmware/mcu/`, and the RF layout inside the board layout and fab outputs (`hardware/*.kicad_pcb`, `hardware/fab/`). Under O-7's default none of them can be pushed here until REQ-422 is met | (a) Amend the charter's repo-layout table to name the private location for RF schematics, RF layout and RF firmware, with the same owners; (b) keep the charter as it is and record the private location as a temporary exception in an ADR; (c) no change, if O-7 is decided as (b) or (c) | (a): the charter then matches where the files live. Only Matthew changes `CLAUDE.md`, or approves a change to it | Charter unchanged; O-7's default applies, so no RF file is committed to this repo | With O-7, before Phase 2 RF schematic work |
| O-9a | REQ-071 (each header pin sources or sinks 20 mA, from the Flipper Zero baseline, Table 8.2a) against REQ-085 (each pin survives a 10 min short to GND or 5 V), with the device on. No passive per-pin design meets both: a series resistor of about 270 ohm or more keeps a shorted pin within the MCU's 20 mA rating and leaves about 2.5 mA of logic drive (`docs/hardware/part-selection-t1.md` §8.1). Restated from O-9 in 1.0.3 | (a) Amend REQ-071 to a logic-level drive of at least 2 mA per pin [A], with loads powered from the current-limited header outputs (ADR-0006); (b) keep 20 mA and add active per-pin current limiting (about 13 parts, cost and board area unknown); (c) keep bare pins and relax REQ-085 | (a): it keeps the MCU safe from a slipped probe and costs nothing. What Matthew gives up: Flipper-class accessories that hang more than about 2 mA on a signal pin (LEDs, small relays) need the power pins or their own driver. (b) adds parts to the tightest board area | EVT resistor footprints take 330 ohm or 0 ohm; 330 ohm is fitted, so REQ-085 is met and REQ-071's 20 mA is a recorded non-compliance until decided | Before EVT schematic freeze (about 2027-02-26) |
| O-9b | 5 V on a header pin or chip-slot contact while the device is off (REV-003 R3-F03). With VDD at 0 the MCU's 5 V-tolerant pins are limited to 4.0 V (STM32U585 datasheet Table 30), and a series resistor limits current, not voltage. So REQ-085 ("in any pin state") and REQ-071 ("tolerate 5 V inputs") fail in ship mode, with a flat or disconnected cell and during power-up, unless the header is isolated | (i) Two isolation switches (SN74CB3Q3245) between the header and slot signals and the MCU, on a gated 3V3_ISO rail, open whenever the MCU is unpowered and in standby: +CAD 3.98 a unit, two MCU pins, about 72 mm² of board, no standby cost, P2 8.60 h worst case if 3V3_ISO is on all the time (ADR-0006 revision 3; on the always-on rail they broke REQ-305's P1, REV-003a R3a-F01); (ii) a requirements change: 5 V shall not be applied to any header pin or slot contact while the device is off, with a printed warning; no cost, but a 5 V accessory left connected silently damages the only MCU | (i): the failure is silent and likely (5 V bench gear left on the header), and it destroys the MCU. If the placement study finds no room, removing the switches comes back to Matthew as (ii) | (i) is in the design and in the CAD 267.58 BOM figure | Before EVT schematic freeze |
| O-10 | If no Wi-Fi and Bluetooth module can hold the region below Linux on a development image (ADR-0017's decision rule, after Proto-A experiment E1 and a module survey), revise REQ-419(c) to apply to signed release images only (REV-002 F50) | (a) Accept the revision: development images Matthew unlocks fall outside the region-lock claim (REQ-419(d)); (b) require an MCU-owned radio co-processor even if it costs Wi-Fi performance or features (REQ-105, 122); (c) drop built-in Wi-Fi and Bluetooth from T2 and T3 | Decide only if the rule's first branch fails. Then (a): a signed, locked release image still holds against root, and Matthew's own unlocked builds are his responsibility under the lawful-use policy | No T2 or T3 Wi-Fi design is frozen | T2 architecture step (before the T2 EVT schematic) |
| O-11 | Security priority raises proposed by security-engineer (threat model G-1, G-3, G-9) | (a) REQ-457 (release builds lock debug ports and console login) from Should to Must; (b) REQ-221 (uncopyable AES challenge-response tags) from Should to Must for key chips and link chips, where those chips are provided; (c) REQ-454 (PIN) from Should to Must, with a PIN required for transmit tools and saved data after an idle time | (a) yes and (b) yes: the architecture already does both (ADR-0009 release posture; key and link chips only on AES challenge-response tags, `docs/architecture.md` §8). (c) no: keep the PIN optional for a single-owner device; the key hierarchy lets it become mandatory later without data loss | All three stay Shoulds; the design meets (a) and (b) anyway | Before the release posture and the chip-reading firmware are written (Phase 3) |
| O-12 | REQ-609 (run on battery down to −10 °C, Should) on T1. The charger's thermistor ADC saturates at about −6.5 °C with the chosen TS network (`docs/hardware/power-budget.md` §8), so firmware cannot tell −6.5 °C from −10 °C, and REQ-315's guard stops the device at about −6.5 °C. REQ-315 (Must) is met on the safe side; REQ-609 is not | (a) Accept about −6.5 °C as T1's cold limit on battery: REQ-609 is recorded as not met on T1 and revisited when the cell's real R-T table arrives; (b) ask power-engineer and electrical-lead for a second reading of the cell thermistor that does not load the charger's TS network (not designed; cost, pins and area unknown); (c) change the TS network to move the saturation point (it also moves the charger's own charge cut-offs, the second layer behind REQ-317's hardware window; not recommended) | (a): a 3.5 °C shortfall on a Should, and battery capacity at −10 °C is not budgeted anyway; (b) adds parts on the tightest board | (a) | EVT schematic freeze (the TS network is frozen there) |
| O-13 | T1 unit BOM over the §9.1 range. After REV-003a (the cell's first real price, R3a-F09, and the 3V3_ISO load switch), the 5-unit build is CAD 267.58 a unit (`bom/t1-should-cost.md`): CAD 47.58 over the CAD 220 top of the T1 range [A] and CAD 3.58 over REQ-010's ADR trigger (CAD 264), so ADR-0019 records the overrun (CAD 273.11 under the BOM file's own qty-1 rule, REV-003b R3b-F04). With the cell from CPC (exchange rate [A]; shipping to Canada unconfirmed) it is about CAD 251. CAD 141.05 of it is estimate and assumption lines and 47.3% of the value is verified; at −30% to +50% on those lines the figure is about CAD 225 to 338. §9.2's EVT build line (5 × the §9.1 range, CAD 800 to 1,100) moves with it: the 5-unit build is CAD 1,338 (`docs/risks.md` R-32) | (a) Keep the range and REQ-010's trigger, record the overrun, and decide again when WP-025 has verified at least 80% of the value (before the EVT purchase request); a verified figure above CAD 264 needs an ADR under REQ-010; (b) raise the T1 range now (for example to CAD 200 to 260 [A], which moves the trigger to CAD 312); (c) cut cost now with the levers in `bom/t1-should-cost.md` (DLC display −6.16 once its datasheet is found, O-9b (ii) −3.98, the ST eStore MCU price −2.96 if it is a quantity-1 price, a 100 mm board) | (a): the overrun is mostly protection parts REV-003 asked for and unverified estimates; raising the range before the prices are verified would weaken REQ-010's guard | (a); §9.2's EVT line is read as following the BOM, so the EVT purchase request shows both figures | EVT purchase request (G3) |
| O-14 | Accept WP-014 §13's interim ruling (REV-003 R3-F05) as REQ-417's recorded basis for one use: a VNA or signal generator drives the project's own coils and antennas only inside the shielded enclosure, under conditions VN-1 to VN-8 (instruments bought under REQ-404, lowest usable output, leakage recorded, sweeps only, sessions of at most 10 minutes [A], each logged), until ISED answers question 5 of the enquiry (O-5) | (a) Accept now; purchases still follow REQ-404 and his approval; (b) wait for ISED's answer; (c) use an accredited lab (WP-014 route R5) or a developmental licence (route R3) for antenna and coil measurements | (a): it costs nothing by itself and makes the coil and antenna measurements (S11, SRF and Q; rf-plan §12.4 Tier 1) possible once PR-002 Part E is approved. The EVT freeze does not depend on it: the Tier 0 route and a 15 mm Zone A cover the board-area decision | No VNA or generator into any coil or antenna; Tier 0 only; antenna S11 recorded as unmeasured | Before PR-002 Part E or any VNA use on a coil or antenna |

O-2 list: the 38 Musts whose only sources are DER or design-review-board findings; 1.0.1 added none, 1.0.2 adds REQ-321 (the emitter arbiter and load rules, derived from WP-005's budget and rf-plan D-RF7; reworded in 1.0.3) and 1.0.3 adds none. The 29 that REV-001 D1 listed: REQ-003, 112, 163, 169, 170, 204, 209, 255, 263, 303, 306, 307, 309, 310, 353, 407, 455, 458, 460, 461, 500, 501, 502, 505, 506, 508, 554, 557 and 603. New in v1.0: REQ-085, 264, 319, 320, 465, 512, 513 and 608.

Decided later, not at baseline: the selling decision; the repo licence (REQ-414); the cloud AI provider (Phase 2); the Navi's name, look and voice (Phase 2, with industrial-designer, ui-engineer and edge-ai-engineer); product and model names (brand step, REQ-413); a second region such as the US (a new decision, D-04).

## 11. Work packages

### 11.1 Register (as of 2026-12-02)

Program-manager's register in `docs/plan.md` (WP-004) has existed since 2026-12-02. It is now the only place work-package numbers are issued, and it holds their current status; it has added WP-024 to WP-026. This section keeps the scope these requirements assign to each package, and the two must agree.

| WP | Owner | Scope | Status | Needed before |
|---|---|---|---|---|
| WP-001 | compliance-engineer | Codename screen (`docs/compliance/codename-hardline.md`) | Done 2026-12-01 | — |
| WP-002 | chief-architect | Requirements draft v0.1 | Done 2026-12-01 | — |
| WP-003 | program-manager | Starter-tool purchase request (`docs/purchasing/PR-001-starter-tools.md`) | Delivered; pending Matthew's approval; most prices unverified | Proto-A start |
| WP-004 | program-manager | Verify every PR-001 line; confirm each tool's phase and offer lower-cost picks that fit the CAD 2,500 envelope (§9.2, F13); mark PR-001's RF test equipment (VNA, SDR receiver, spectrum analyser) as held under REQ-404 (F42); use one shipping basis for every §9.2 line and restate the totals (F45); raise the Proto-A dev-kit purchase requests, preferring a certified NFC reader module (WP-014 route R2) for chip work (F47; priced in WP-024), with cells bought with a datasheet and a UN 38.3 summary [A] and stored part-charged (F34); roll WP-015 into `docs/budget.md`; price chip tags (REQ-208); set phase envelopes; start the work-package register in `docs/plan.md` and the risk register in `docs/risks.md`; file a brief for each of WP-001 to WP-023 (F35, F52) | Open | Proto-A start |
| WP-005 | power-engineer | Power budget per tier and profile, including the P2 duty cycle and the Navi's animation duty cycle from WP-022's T1 spec (REQ-250, 305); charge time (REQ-304); header outputs and accessory and modem power limits (REQ-070, 071, 072, 110, 309); fuel-gauge accuracy (REQ-306); USB PD and PPS input (REQ-313); cold operation (REQ-609); ship mode (REQ-308); low-battery margin (REQ-307); lithium protection limits (REQ-314 to 318, including REQ-318's reversed-cell limits, F43), and confirmation that the chosen charger or protection part gives the hardware charge-temperature cut-off at power-on defaults with the MCU in reset (REQ-317, F39); VBUS protection (REQ-319); brown-out (REQ-320); certified cell candidates that fit (WP-015 found none) | Open | Architecture gate |
| WP-006 | edge-ai-engineer | Navi benchmark on a dev kit: T2 RAM floor (REQ-102), runtime and accelerator (REQ-104), latency (REQ-154), speech accuracy (REQ-155, 259), memory sizing (REQ-162), model licences (REQ-166) | Open | Proto-A exit gate (moved from the architecture gate in 1.0.2: T1 does not run the Navi model and the benchmark needs the dev kit; R-20) |
| WP-007 | embedded-linux-engineer | Ranked Linux platform survey (mainline status, NPU runtime, SoM availability and price), testing AA-2 and AA-3; check the price-anchor module's I/O against the T3 list before the §9.1 T3 range is used (F31); distribution and tools (REQ-100); storage and boot time (REQ-103, 117); Wi-Fi, bridging and video capability (REQ-105, 108, 121, 122); Bluetooth version (REQ-106); M.2 interfaces (REQ-110); receive-only SDR options (REQ-116) | Open | Architecture gate |
| WP-008 | rf-engineer | Sub-GHz band plan for Canada, with WP-014 part 2; frequency-analyser accuracy (REQ-052); NFC and 125 kHz read range (REQ-058), chip tap reliability (REQ-201) and low-power chip detection (REQ-219); chip slot over the NFC antenna and its ferrite (AA-4, REQ-202, F33); metal heatsink and battery near antennas (F33); IR range (REQ-064); coexistence; S1's −20 dBm Sub-GHz figure as a reference (F30); antenna measurements with the VNA wait for WP-014's basis for transmit-capable test equipment, or are made conducted (REQ-417, F42); REQ-058 keeps its [A] figures until measured, and a different figure comes back as a requirements change (RF-R2) | Open | Architecture gate |
| WP-009 | industrial-designer | Size and mass per tier (REQ-351), display sizes and brightness (REQ-250, 251), chip slot concept (REQ-202), confirm-button guard and press force (REQ-252) | Open | Architecture gate |
| WP-010 | mechanical-engineer | Fanless thermal feasibility for T2 and T3 in a printed case (REQ-358, 603), including PETG limits near a heatsink and printing ASA on the open-frame MK3 (REQ-352, F33); battery-bay swelling allowance (REQ-354) and bay size against available cells (WP-015); chip-slot durability (REQ-356); storage, humidity and drop targets (REQ-602, 604, 605) | Open | Architecture gate |
| WP-011 | security-engineer | Tool specs: tag, card and blank types and the fixed-code protocol list (REQ-050, 055, 060, 067, 083, 086, 087); the fixed-code classification method (REQ-084); the barred-feature negative test suite (REQ-401, 402); BadUSB keyboard layouts (REQ-077); key and link chips (REQ-216, 217, 221); threat model including prompt and chip injection (REQ-160, 207, 461) and active chips on the slot contacts (REQ-220, F49); WP-014 rules D1 to D5 in the tool specs; a negative test in the REQ-402 suite for replaying imported or unsigned-chip Sub-GHz signals (REQ-051, F40) | Open | Architecture gate |
| WP-012 | test-engineer | Verification-matrix skeleton from this list, with the equipment each test needs (REQ-558, 559); one test case per Table 8.4a cell (REQ-172), including rows A11 to A13 and the changed A7 and A9 (F41; WP-011, WP-022); the REQ-419 update-path bypass tests (F38); the 1.0.1 criteria for REQ-417 and REQ-420; pocket-carry test (REQ-252) | Open | EVT gate |
| WP-013 | design-review-board | Requirements review REV-001 | Done 2026-12-01 | — |
| WP-014 | compliance-engineer | Part 1, legal status in Canada (F01, F02): done 2026-12-01. Part 2: TX limits table for Canada after V5 (REQ-400), with rows for NFC and 125 kHz reader operation (F36); V1b at each RF purchase approval and phase gate (REQ-404); RF test equipment: which items count, V1b for those that can receive in the REQ-404 bands, and a legal basis before transmit-capable items (for example the VNA) are used into an antenna (REQ-404, 417, F42); V4 and V6 for the over-the-air legal basis (REQ-417); confirm or replace REQ-417's interim leakage level, rf-engineer's proposal (F43); a written view on whether a tag read inside the shielded box, within that level, counts as conducted (WP-008 D-RF8; F47); battery, EMC, RF-exposure, touch-temperature, ESD and RoHS standards (REQ-407, 408, 410, 416, 603, 606, 608); certification cost (§9.3); lawful-use policy (REQ-401, 418), including Canada-only use of transmit features (F51); a lawyer brief if Matthew asks (O-5) | Part 1 done; part 2 open | V1b: each RF purchase. Test equipment: before PR-001 is approved. Leakage level: before the first conducted RF test. The rest: architecture gate |
| WP-015 | electrical-lead | T1 should-cost BOM (`bom/t1-should-cost.md` and `.csv`) | Delivered 2026-12-01; definition of done not met (43% of the value verified, target 80%) | — |
| WP-016 | chief-architect | Requirements v1.0 candidate (this document) and ADR-0002 | Done 2026-12-02; baselined as v1.0 after REV-002 (PASS WITH ACTIONS) | Phase 1 gate |

### 11.2 Phase 1 close-out and Phase 2 packages

| WP | Owner | Scope | Needed before |
|---|---|---|---|
| WP-017 | design-review-board | REV-002: delta review of v1.0-rc1 (the changed sections, the findings closure table and ADR-0002). Done 2026-12-02: PASS WITH ACTIONS (F36 to F52) | Phase 1 gate |
| WP-018 | chief-architect | `docs/architecture.md`: block-level architecture of the core platform and the tiers; ADRs for AA-1 to AA-5 and for fixing the module regulatory domain (REQ-419(c)), naming the module class and the mechanism and stating where REQ-419(c) ends and (d) begins (F50); correct ADR-0002's Q1(b) price gap to about CAD 300–650, per §7.1 (F52); rule on the WP-011 threat-model proposals that 1.0.1 does not cover (G-1, G-2, G-4 to G-6, G-9, G-11 to G-13, G-3's REQ-221 part and G-8's Navi-transfer gate). Delivered 2026-12-02: `docs/architecture.md`, ADR-0003 to ADR-0018, ADR-0002 corrected, requirements 1.0.2; follow-up packages in `docs/architecture.md` §11, numbered by program-manager in `docs/plan.md` (WP-029 to WP-041). Revision 2, 2026-12-02 (REV-003 fix round): ADR-0003 to 0007, 0009, 0010, 0012 to 0015 and 0018 revised; `docs/architecture.md` revised with the REV-003 closure table; requirements 1.0.3 | Architecture gate |
| WP-019 | electrical-lead | T1 block diagram and part selection with second sources, resolving WP-015's stock, NRND and single-source risks; GPIO protection (REQ-085) and the chip-slot contacts (REQ-220), kept off any bus that carries charger, fuel-gauge or protection settings (F49); record whether the MCU has a built-in radio and how REQ-400's default deny keeps it off, or choose a certified module or another MCU, and update WP-015's hold note to REQ-404 (V1b plus Matthew's sign-off) (F48); compute-interface spec in `docs/interfaces/` (REQ-011), with no path from the Linux domain or a USB host to the MCU's boot strap or reset lines (REQ-419(e), F38) | Architecture gate (REQ-011 by the T1 EVT gate) |
| WP-020 | firmware-engineer | MCU firmware architecture: enforcement boundary (REQ-419), including MCU-side verification of firmware images and the TX limits table and the owner-only recovery paths (REQ-419(e), 455, F38); default-deny TX limits for every MCU-domain radio, reader fields included (REQ-400(a), F36); view-only and provenance rules (REQ-051, 084, F40); confirm gate (REQ-159, 172); lab test mode (REQ-420); recovery path and bootloader (REQ-501, 512); brown-out handling (REQ-320); the MCU-to-Linux protocol (REQ-505) and the T1 tether (REQ-514); timing targets (REQ-005, 073, 074, 076, 159, 200, 214, 253, 420, 513) | Architecture gate |
| WP-021 | compliance-engineer | IP screen of the product-facing name proposals (§5.1, REQ-421) and of the terms Navi, NetNavi, Battle Chip, PET and Jack in; start the licence register (REQ-411) with the GPL-3.0 input to O-6 | Before UI work that uses names (REQ-421) |
| WP-022 | edge-ai-engineer | Navi behaviour spec and eval-suite design: persona, refusals, tool use under Table 8.4a, injection and privacy evals (REQ-151, 152, 160, 169), including the cloud-request limits of REQ-157 in the behaviour spec and the E-PRIV evals | Architecture gate |
| WP-023 | chief-architect | Requirements 1.0.1: REV-002's Minor findings F36 to F46 fixed, Notes F47 to F52 answered, and items from WP-008, WP-011, WP-012 and WP-022 folded in (this document). Done 2026-12-02 | Architecture gate (design-review-board checks it there) |

### 11.3 Owners of the remaining [A] values

Each requirement below carries at least one [A]; the work package named confirms or replaces it. 73 requirements in all (1.0.2 adds REQ-321).

| WP | Owner | Requirements with an [A] value |
|---|---|---|
| WP-004 | program-manager | REQ-208 (tag price) |
| WP-005 | power-engineer | REQ-070, 071, 072, 110, 304, 305, 306, 307, 308, 309, 313, 318, 319, 321, 609 |
| WP-006 | edge-ai-engineer | REQ-102, 154, 155, 162, 259 |
| WP-007 | embedded-linux-engineer | REQ-100, 103, 105, 106, 108, 116, 117, 121, 122 |
| WP-008 | rf-engineer | REQ-052, 058, 064, 201, 219 |
| WP-009 | industrial-designer | REQ-250 (display sizes; its companion-region size is WP-027's, ui-engineer), 251, 252, 351 |
| WP-010 | mechanical-engineer | REQ-352, 354, 356, 602, 604, 605 |
| WP-011 | security-engineer | REQ-060, 067, 077, 083, 216, 217, 221 |
| WP-014 | compliance-engineer | REQ-407, 408, 410, 416, 417, 603, 606, 608 |
| WP-019 | electrical-lead | REQ-085, 220 |
| WP-020 | firmware-engineer | REQ-005, 073, 074, 076, 159, 200, 214, 253, 420, 513 |
| WP-022 | edge-ai-engineer | REQ-151 |

[A] values outside §8: the cost figures in §7.1 and §9 (WP-004); the 4-layer board and respin cost in §7.5 (WP-019, WP-004); the P2 duty cycle in the battery-life table (WP-005); the blank types and key-protected data notes in Table 8.2a (WP-011); the band note under the TX limits table and the lawyer's fee in §9.3 (WP-014); the UN 38.3 summary in WP-004's scope (WP-004).

## 12. Sources

Opened on 2026-12-01 unless stated. Brief sources (Canada 2024, Flipper One announcement) are listed in `docs/PROJECT_BRIEF.md`.

| # | Source | Used for |
|---|---|---|
| S1 | Flipper Zero tech specs: https://docs.flipper.net/zero/development/hardware/tech-specs (re-opened 2026-12-02 for Table 8.2a) | Toolset (Table 8.2a): Sub-GHz bands 315, 433, 868, 915 MHz and "TX power: −20 dBm max"; NFC families incl. HID iClass (Picopass); the 20 125 kHz formats; iButton DS199x, DS1971, CYFRAL, Metakom, TM2004, RW1990; IR protocols; GPIO 13 I/O, 3.3 V, 5 V-tolerant, 20 mA, no power pins listed; Bluetooth LE 5.4; U2F and BadUSB as links only; 100.3 × 40.1 × 25.6 mm, 102 g, 2100 mAh, up to 28 days, 0–40 °C |
| S2 | CNX Software, 2026-11-18: https://www.cnx-software.com/2026/11/18/flipper-one-a-rockchip-rk3576-powered-portable-arm-linux-computer-and-networking-multi-tool/ (re-opened 2026-12-02 for Table 7.3a) | Flipper One parity (Table 7.3a): HDMI 2.1 and DP 1.4 up to 4Kp120, three USB 3.1 ports, PD 5–20 V and PPS 3.6–24 V, tri-band Wi-Fi 6 2 × 2 (introduction says 6E), Bluetooth 5.2, M.2 interfaces, five app buttons and an app switcher, 20-pin header, 155 × 67 × 40 mm, 7,000 mAh (not final), RAM caveat, prices from US$399, bundles to US$759 |
| S3 | Bank of Canada daily digest: https://www.bankofcanada.ca/rates/daily-digest | USD/CAD 1.4265 for 2026-12-01 |
| S4 | SaveDelete, 2026-11-18: https://savedelete.com/article/flipper-one-price-release-date/ | Flipper Zero listed at US$169 on Flipper's shop. Secondary source: the official page, https://flipper.net/products/flipper-zero, was blocked from this environment; confirm there. |
| S5 | Notebookcheck, 2025-09-06: https://www.notebookcheck.net/Cheap-but-capable-compute-module-with-octa-core-ARM-CPU-goes-on-sale.1107431.0.html | RK3576-class SoM from US$70 (4 GB, 32 GB) and US$115 (8 GB). Price anchor only, not a part selection. |
| S6 | JLCPCB fees: https://jlcpcb.com/help/article/pcb-assembly-price and https://jlcpcb.com/events/6-layer-pcb | Assembly fees; 6-layer boards "5pcs ... from $2" (promotional coupon) |
| S7 | The Logic, 2024-02-29: https://thelogic.co/briefing/flipper-zeros-to-be-licensed-not-banned-says-francois-philippe-champagne/ | Report that legitimate users could seek exemptions (history in WP-014 §5) |
| S8 | `docs/reviews/REV-001-requirements.md` (design-review-board, 2026-12-01) | Findings F01 to F35 (closure table), D3 wording, D4 cost cross-check, D5 renumbering |
| S9 | `docs/compliance/WP-014-legal-status-canada.md` (compliance-engineer, WP-014 part 1, 2026-12-01; not legal advice) | REQ-404 rewrite, REQ-417, 418, 420, 422, §8.9 notes, TX limits approach, rules D1 to D7, conditions C1 to C6. Statute text (RA, Radiocommunication Regulations, Criminal Code) was read there from Justice Canada's consolidation; not re-opened for this document |
| S10 | `bom/t1-should-cost.md` (electrical-lead, WP-015, 2026-12-01) | Check of the §9.1 T1 range; 5-board run basis |
| S11 | `docs/purchasing/PR-001-starter-tools.md` (program-manager, WP-003, 2026-12-01) and `docs/budget.md` | §9.2 tool lines and phases |
| S12 | `docs/reviews/REV-002-requirements-delta.md` (design-review-board, 2026-12-02) | Findings F36 to F52 and the D4 cost re-check (REV-002 findings closure, 1.0.1) |
| S13 | GitHub Docs, "Setting repository visibility": https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/setting-repository-visibility (opened 2026-12-02) | O-7: visibility is set per repository; for a public repository, "The code will be visible to everyone who can visit GitHub.com"; when a public repository is made private, "Public forks are not made private" |
| S14 | `docs/architecture.md` and ADR-0003 to ADR-0018 (chief-architect, WP-018, 2026-12-02) | 1.0.2 clarifications C-01 to C-14; open items O-9 to O-11 |
| S15 | `docs/reviews/REV-003-architecture.md` (design-review-board, 2026-12-02) and the REV-003 fix-round files: `docs/hardware/power-architecture.md`, `docs/hardware/power-budget.md` and `tools/power_budget.py` (re-run 2026-12-02), `docs/hardware/part-selection-t1.md` §2.6 and §8.3 to §8.6, `docs/hardware/rf-plan.md` §12.4 to §12.6, `docs/firmware/architecture.md` revision 2, `docs/compliance/WP-014-legal-status-canada.md` §12 and §13, `bom/t1-should-cost.md` | 1.0.3: C-15 to C-22; O-9a, O-9b, O-12 to O-14 |

## 13. Change log

| Version | Date | Change | By |
|---|---|---|---|
| 0.1 | 2026-12-01 | First draft from the requirements interview (WP-002). Not baselined. | chief-architect |
| 0.1 | 2026-12-01 | §8.5 chips expanded at Matthew's request: REQ-203 and 208 amended, REQ-214 to 220 added, question Q8 added. | chief-architect |
| 1.0-rc1 | 2026-12-02 | v1.0 candidate (WP-016): Matthew's decisions D-01 to D-09, REV-001 findings closed or assigned, WP-014 adopted; see "Changes from v0.1 to v1.0". Pending REV-002. | chief-architect |
| 1.0 | 2026-12-02 | Baselined from 1.0-rc1 at the Phase 1 gate after REV-002 (PASS WITH ACTIONS); only the status lines changed (commit 88f0b7e). | chief-architect (lead session) |
| 1.0.1 | 2026-12-02 | REV-002 actions (WP-023): Minor findings F36 to F46 fixed and Notes F47 to F52 answered, plus items raised by WP-008, WP-011, WP-012 and WP-022; see "REV-002 findings closure (1.0.1)" and the table after it. REQ-051, 072, 073, 082, 156, 157, 207, 215, 220, 250, 256, 316 to 318, 400, 401, 404, 417 to 420, 455, 459, 462, 500, 504, 512 and 513 amended. REQ-207 and REQ-459 raised from S to M on every tier; REQ-222 and REQ-515 added (Shoulds split from REQ-207 and REQ-504). Table 8.4a: rows A11 to A13 added; A7, A9 and A10 reworded. §9.2 totals restated on an interim shipping basis. O-7's default recorded; O-8 added. §11.1 numbering handed to `docs/plan.md`; work for other owners added to WP-004, 005, 008, 011, 012, 014, 018, 019, 020 and 022. No new features, no part selection, no ID reused or renumbered. | chief-architect |
| 1.0.2 | 2026-12-02 | Architecture clarifications (WP-018), listed as C-01 to C-14 in "Architecture clarifications (1.0.2)": REQ-072, 159, 160, 203, 217, 250, 253, 258, 307, 419, 513 and 555 amended within their intent; REQ-321 added (derived Must: RF arbiter and sustained loads; joins the O-2 list); Table 8.4a A7's UI cell and A13's Linux cell changed and a note on where cells are enforced added; §6 XC row, §7.3, §7.4 and the battery-life table point at the ADRs and WP-005; open items O-9 to O-11 added and O-6 points at ADR-0018; WP-006 moves to the Proto-A exit gate; §11.3 adds REQ-321. No priority or verification method of an existing ID changed; no ID reused or renumbered. | chief-architect |
| 1.0.3 | 2026-12-02 | REV-003 fix round (WP-018 revision 2), listed as C-15 to C-22 in "REV-003 fixes (1.0.3)": REQ-321 reworded as enforceable load rules, with IR in the emitter arbiter; REQ-352 adds TPU for flexible parts; Table 8.4a row A14 added and its enforcement note updated; the design-path changes for REQ-314, 315, 071, 072 and 085 recorded, with their texts unchanged; O-9 restated as O-9a and O-9b; O-12 (REQ-609's cold limit), O-13 (T1 BOM over the §9.1 range) and O-14 (WP-014's interim VNA ruling) added; source S15 added. No priority or verification method changed; no ID added, reused or renumbered. | chief-architect |
| 1.0.4 | 2026-12-02 | REV-003a (WP-042) follow-up: §10.2 O-9b restated for the isolation switches on the gated 3V3_ISO rail (R3a-F01) and O-13 restated at CAD 267.58, over REQ-010's trigger, with ADR-0019 (R3a-F09). No requirement text changed |
