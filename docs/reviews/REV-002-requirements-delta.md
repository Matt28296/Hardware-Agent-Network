# REV-002: Requirements v1.0-rc1, delta review against REV-001

- Reviewer: design-review-board
- Date: 2026-12-02
- Work package: WP-017 (Phase 1 gate, delta review)
- Inputs reviewed: `docs/requirements.md` v1.0-rc1 (commit 601685a, identical to HEAD), compared with v0.1 as reviewed in REV-001 (660238e) and with the chip expansion (087f6f7, not reviewed before); `docs/decisions/ADR-0002-baseline-decisions.md`; `docs/reviews/REV-001-requirements.md` (F01 to F35); `docs/compliance/WP-014-legal-status-canada.md`; `bom/t1-should-cost.md` (WP-015); `docs/purchasing/PR-001-starter-tools.md` (lines 12 to 21); `docs/STATUS.md`; `CLAUDE.md`; `docs/templates/adr.md`
- Verdict: **PASS WITH ACTIONS** (0 Blocker, 0 Major, 11 Minor, 6 Notes). Every action has an owner and a gate (see Actions).

## Summary

1. **Are the REV-001 findings closed or validly assigned?** Yes, all 35. Every one is either closed in the document or assigned to a named work package with an owner and a gate. None is left unassigned. Four have small residues. F14 and F35: STATUS.md is still out of date. F15: REQ-504 still mixes priorities. F23: Matthew's answer on O-2 has not been recorded. These residues are now tracked as F44 and F46.
2. **Did the changes introduce new problems?** There are no broken traces, no tier-table mismatches and no REQ-003 violations, and every count in "Changes from v0.1" is exact (D1). The changes did introduce 11 Minor defects:
   - Four literal contradictions in safety, privacy and enforcement wording (F36, F37, F38, F44). In each case the intended meaning can be worked out from elsewhere in the document.
   - Four coverage gaps (F39 to F42).
   - Four new Musts without pass/fail criteria (F43).
   - A shipping-cost basis that differs between phases (F45).
   - Housekeeping (F46).

   Three of these defects come from wording this board proposed in REV-001: F09 led to F37, F20 led to F38 and D4 led to F45. F36 came partly from F04.
3. **Are the CLAUDE.md safety, legal and IP rules still covered?** Yes. Every rule maps to at least one Must (D2). The Minor gaps are:
   - Region-lock scope and update path (F36, F38).
   - RF test equipment (F42).
   - "Only what Matthew owns" for imported signals (F40).
   - Firmware-independent charge-temperature cut-off (F39).
   - Wording of the privacy export rule (F37).

   No barred feature is reachable through the requirements as written.
4. **Is the document ready to baseline as v1.0?** Yes, with the actions below. Matthew's advance sign-off (D-09) was conditional on this review "passing". The verdict is PASS WITH ACTIONS, not PASS, so Matthew should confirm that it meets his condition. This report is not his sign-off.

Severity scale (as in REV-001):
- **Blocker:** the gate cannot pass.
- **Major:** fix before baseline.
- **Minor:** fix in v1.0, or before the architecture gate at the latest.
- **Note:** advice only.

## Findings

| ID | Severity | Location | Finding | Evidence | Recommended fix |
|---|---|---|---|---|---|
| F36 | Minor | REQ-400 (l.583); §5 glossary "Region lock" and "TX limits table"; §8.9 TX limits notes (l.618 to 624); Table 8.4a A10 (l.472); against REQ-419(c) (l.601), REQ-063 (l.347), REQ-105 (l.399), REQ-113 (l.407), REQ-417 (l.599) | REQ-400 applies limits enforced by MCU firmware, with default deny, to "every transmitter". Read literally, this fails in four ways. (a) Wi-Fi, Bluetooth and cellular limits would have to be "enforced in MCU firmware", but REQ-419(c) enforces them through the certified module's fixed regulatory domain on the Linux side, so a test of REQ-400 on Wi-Fi fails. (b) "No user-tunable transmit frequency" conflicts with choosing a hotspot channel in access-point mode (REQ-105, 113). (c) The IR transmitter is a transmitter. Under default deny, IR would be barred unless the radio TX limits table lists it, yet WP-014 says IR is not radiocommunication. (d) REQ-400 does not name the NFC and 125 kHz reader fields, which REQ-417 treats as transmissions. Unless the table lists reader operation, default deny would still bar chip reading after REQ-417 is met. This is the same kind of defect as REV-001 F18. It came from applying F04's "MCU enforces REQ-400" to every transmitter. | requirements.md l.583, 601, 347, 399, 407, 599; WP-014 §7 rows 1 and 13 (l.176, 188) | Limit REQ-400's scope. (i) The MCU-enforced, default-deny TX limits table covers the tool radios in REQ-419(a), including the NFC and 125 kHz reader fields; the table gets rows for reader operation. (ii) Wi-Fi, Bluetooth and cellular comply through REQ-419(c); choosing a channel inside the fixed regulatory domain is allowed. (iii) IR is outside the TX limits table but remains under REQ-401 and Table 8.4a. Align the glossary and A10. |
| F37 | Minor | REQ-156 (l.429), against Table 8.4a A7 (l.469), REQ-161 (l.434), REQ-217 (l.502), REQ-510 (l.672); Table 8.10a, Navi data row (l.654) | REQ-156, a Must on T2 and T3, says no Navi data shall leave the device unless cloud mode is on. Three other places let it leave without cloud mode. Table 8.4a A7 makes sending Navi data off the device Free from the UI ("Matthew's own export"). REQ-217 moves the Navi and its memory to another unit over a local link. REQ-510 exports backups "to microSD or a computer". Table 8.10a states the intended rule ("never leaves the device without cloud mode or his own export"), but REQ-156 has no export clause, so the test cases for A7 and for REQ-156 give opposite results. The wording is REV-001 F09's proposal; this board's own fix left out the export exception. | l.429, 434, 469, 502, 654, 672; REV-001 F09 | Change REQ-156 to: "... unless cloud mode is on (REQ-157), or Matthew exports or transfers it himself from the device (REQ-008, 161, 217, 510; Table 8.4a A7)". |
| F38 | Minor | REQ-455 (l.635), REQ-500 (l.662), REQ-512 (l.674), against REQ-419 (l.601) | The enforcement boundary says nothing about the update and recovery paths. (a) REQ-500 lets Linux, or any computer over USB, update the MCU firmware. REQ-455 says "the device" checks the signature but not which processor does it. If Linux does the check, or can drive the MCU's ROM bootloader through its boot strap and reset lines, root can install MCU firmware without the region lock, the view-only rule or the confirm gate. (b) REQ-512's ROM-bootloader option, entered by a button outside the case, normally does not authenticate images. On that path, REQ-455's "check the signature before installing" fails its test. REQ-512's SWD option avoids this, so the conflict is latent rather than forced. The ROM-bootloader option was REV-001 F20's recommendation. | l.601, 635, 662, 674. ASSUMPTION: the ROM bootloader behaviour of the MCU was not opened, because no part has been selected | Add to REQ-419: the MCU (its bootloader) verifies MCU firmware images and the TX limits table, never Linux; the MCU's boot strap and reset lines cannot be driven from the Linux domain or a USB host. Add to REQ-419(d): physical recovery paths (ROM-bootloader button, SWD) are owner paths that need physical access and fall outside the region-lock claim. Add to REQ-419's verification: flash unsigned MCU firmware and a modified TX table from root on Linux and from a USB host; both must be refused. WP-020 and the WP-018 ADR choose the mechanism. |
| F39 | Minor | REQ-301 (l.533), REQ-314 (l.546), REQ-316 (l.548), REQ-317 (l.549), REQ-320 (l.552); CLAUDE.md lithium rule | The charge-temperature cut-off is the only lithium protection that no requirement makes independent of MCU firmware. REQ-317 (works with firmware absent or hung) lists over-charge, over-discharge, over-current and short circuit only. REQ-314's power-on defaults cover voltage and current only. REQ-316 lets the temperature protections act "through the charger and the MCU domain". A design where the MCU sets the charger's thermistor window, or polls the thermistor itself, meets every requirement yet keeps charging a cold cell while the MCU is hung or in reset. REV-001 F10 asked only for independence from Linux and the Navi, so this is a new gap, not a failed closure. | l.533, 546, 548, 549, 552 | Add to REQ-317: the REQ-301 charge-temperature cut-off works in hardware (the charger's thermistor input or a protection IC), at power-on defaults, and with MCU firmware absent, hung or in reset. Verify by fault injection with the MCU held in reset. WP-005 confirms the chosen part supports this. |
| F40 | Minor | REQ-082 (l.361), REQ-215 (l.500), REQ-051 (l.340); WP-014 §4 D4 (l.129) and §0 C3 | WP-014 condition C3 adopts rule D4: replay only "a signal the owner captured from equipment they own". REQ-051 carries D4's fixed-code, TX-table, gate and logging parts, but not this provenance part. REQ-082 imports Flipper-format signal files, which need not come from Matthew's own captures, and checks them only against REQ-084. An imported fixed-code file for equipment Matthew does not own can therefore be replayed under REQ-051. REQ-215 lets a chip carry "a fixed-code signal of Matthew's own", but chip signing (REQ-207) is only a Should, so nothing marks a chip that carries someone else's signal. The closure table nonetheless counts C3 as carried. | l.340, 361, 492, 500; WP-014 l.129 | Change REQ-051: retransmit only captures made by this device or another of Matthew's units, or signed with his key. Sub-GHz signals imported under REQ-082 or read from unsigned chips are view-only until Matthew re-captures them from his own equipment. Add a negative test to the REQ-402 suite (WP-011). |
| F41 | Minor | Table 8.4a (l.461 to 479); REQ-418 (l.600); REQ-459 (l.639); REQ-157 (l.430); REQ-256 (l.518) | The action-by-initiator table has four gaps. (a) It has no row for turning on raw capture, packet capture or monitor mode. REQ-418 says only Matthew may turn these on, but the notes say receiving needs no gate "from any initiator" and defer to REQ-418. So whether the Navi, a chip, an app or Linux may turn on capture is undefined and untested; this is the interception row of WP-014 (§7 row 14). (b) The USB-host cell for A7 is Free "once Matthew has picked a data mode (REQ-459)", but REQ-459 is a Should; if it is not met, the cell has no condition (the REV-001 F17 class). (c) A9 gates every cloud-mode change and bars the Navi from making one, so switching cloud mode off also needs a gate press, and "Navi, turn cloud off" is refused. A privacy off-switch should not need either. (d) The table's note says every A4 action lights REQ-256's indicator, but REQ-256 leaves out iButton write. | l.469, 471, 475, 479, 518, 600, 639; WP-014 §7 row 14 | Add row A11, "Turn on raw capture, packet capture or monitor mode". Proposal: Free from the UI; Gate from the Navi, a chip or an app; Free from Linux on its own interfaces; Barred from a USB host. Make REQ-459 a Must, or drop the condition from the cell. Make turning cloud mode off Free from the UI and the Navi. Add iButton write to REQ-256. WP-012 adds the new cells. |
| F42 | Minor | REQ-404 (l.587), REQ-417 (l.599); §9.2 Proto-A RF tools row (l.736) and DVT pre-compliance row (l.751); PR-001 lines 19 to 21 | REQ-404 gates "Sub-GHz, NFC 13.56 MHz or 125 kHz radio hardware (transceiver or receiver ICs, modules and dev kits)" but does not say whether RF test equipment counts. PR-001, which awaits Matthew's approval, lists three such items: an RTL-SDR receiver, which covers Sub-GHz; a 50 kHz to 3 GHz handheld VNA; and a tinySA Ultra, which has a built-in signal generator. §9.2 marks the dev kits "RF items need REQ-404" but not these tool rows. WP-014 row 2 makes receive-only RF parts "allowed with conditions" (check V1b), so the RTL-SDR probably needs V1b. The VNA port and the tinySA generator can transmit, but REQ-417 covers only the product's radios and WP-014 does not mention test equipment. The risks: PR-001 is approved without V1b, or the generator is used into an antenna. | PR-001 l.58 to 60; WP-014 l.177; tinySA Ultra signal generator: https://www.rtl-sdr.com/tinysa-ultra-reviews-a-0-1-mhz-6-ghz-spectrum-analyzer-for-120/ ("enhancements to the frequency range, signal generator range"). ASSUMPTION: a VNA drives a stimulus out of its port by design; the Seeed 113991034 datasheet was not opened | State REQ-404's scope for RF test equipment. Proposal: test equipment that can receive in the REQ-404 bands needs V1b; test equipment that can transmit is used conducted only (into a load or the device under test, never into an antenna) until WP-014 records a legal basis. Add "RF items need REQ-404" to the §9.2 tool rows. compliance-engineer adds test equipment to WP-014 part 2. |
| F43 | Minor | REQ-417 (l.599), REQ-318 (l.550), REQ-420 (l.602), REQ-513 (l.675) | Four new Musts lack pass/fail criteria or contradict themselves. REQ-417 requires the leakage of a conducted test to be "recorded", but sets no level below which the test counts as not over the air; WP-014 row 6 rests on an ASSUMPTION that leakage is negligible. REQ-318's "no damage or heating" has no threshold. REQ-420 allows use "at an accredited lab, never over the air", but radiated tests at a lab are over the air, in a chamber. REQ-513 sets no time to detect a hang or complete the power-cycle. | l.550, 599, 602, 675; WP-014 l.181 | REQ-417: leakage below a level that compliance-engineer sets in WP-014 part 2 from RSS-Gen after check V5 [A], measured at a stated distance. REQ-318: a threshold, for example a temperature rise of at most 10 K [A] at the connector and the protection part. REQ-420: "never over the air outside a shielded chamber at an accredited lab". REQ-513: detection and power-cycle within a time WP-020 sets [A]. |
| F44 | Minor | REQ-215 (l.500) against REQ-207 (l.492); REQ-504 (l.666) | REQ-215 (Must) says chips carry "signed data", but chip signing is REQ-207, a Should; if REQ-207 is not met, REQ-215 cannot be met either. REQ-504 (Must) still contains "apps should load from microSD", a Should inside a Must ID, so the F15 closure claim "every mixed-priority ID split" is not quite true. REQ-504 dates from v0.1, and REV-001 missed it. | l.492, 500, 666; D1 verb check | Raise REQ-207's signing clause to Must (the restricted mode for unsigned chips can stay a Should), or remove "signed" from REQ-215. Move REQ-504's microSD clause into its own Should. |
| F45 | Minor | §9.2 EVT and DVT rows (l.745 to 753) and totals (l.756); REV-001 D4 (l.134) | Proto-A adds 15–25% for shipping and duties on every line, but the EVT tools (1,432–2,452) and the DVT pre-compliance kit (200–600) get none. The EVT line "Shipping and duties 100–300" matches WP-015's board-only estimate (CAD 21–35 a unit for 5 units). At Proto-A's rate the missing amounts are about 215–613 at EVT and 30–150 at DVT, so Proto-A through T1 DVT is about **CAD 6,500–13,200**, not 6,300–12,400. The omission is in REV-001 D4, and rc1 copied it. | l.735 to 756; t1-should-cost.md l.25; REV-001 D4 | WP-004 uses one shipping basis for all tool lines and restates the totals. |
| F46 | Minor | docs/STATUS.md l.3, 59, 60; requirements §10.2 (l.786) against O-2 (l.791); REV-001 F14, F23, F35 | F14 and F35 asked for STATUS.md to be brought up to date. It still says "requirements draft v0.1 written" and lists "Matthew answers Q1 to Q8" and "chief-architect fixes F02 to F14" as next steps; both are done. §10.2 says no open item blocks v1.0, yet O-2 is "needed by Phase 1 sign-off", and F23 asked Matthew to accept the team-derived Musts explicitly at baseline. The advance sign-off (D-09) records no answer on O-2. | STATUS.md l.3, 59, 60; requirements l.786, 791 | At the gate, chief-architect updates STATUS.md and records Matthew's answer on O-2 alongside his sign-off: accept all, or the IDs he strikes. |
| F47 | Note | REQ-417 (l.599); AS-09 (l.137); O-5 (l.794); ADR-0002 Risks (l.77) | Under REQ-417, the NFC, 125 kHz and Sub-GHz front-ends on the custom T1 EVT board cannot be used over the air until checks V4 and V6 provide a legal basis, and a conducted test cannot read a tag. On EVT boards this holds up verification of REQ-051, 055, 056, 057, 060, 200, 201, 202, 206, 214 and 215. WP-014 part 2 is due at the architecture gate, but V6 needs Matthew to send the ISED enquiry (O-5). | l.137, 599, 794 | Decide O-5 before the first RF purchase request. WP-004 should prefer a certified NFC reader module (route R2) for Proto-A chip work. |
| F48 | Note | bom/t1-should-cost.md l.57 and l.71 to 73; REQ-400, 405 | WP-015's MCU, the STM32WB55, has a built-in 2.4 GHz radio: Bluetooth LE 5.4 and IEEE 802.15.4, programmable up to +6 dBm. Placed directly on the T1 board, it is an uncertified transmitter, and T1 has no Bluetooth requirement (Table 8.2a). REQ-400's default deny keeps it off as long as the TX table has no 2.4 GHz row, but WP-019 should record that choice or pick a certified module or a different MCU. WP-015 also still says RF purchases wait for "V1-V3"; REQ-404 now needs check V1b plus Matthew's sign-off. | ST product page: https://www.st.com/en/microcontrollers-microprocessors/stm32wb55re.html (2.4 GHz, Bluetooth LE 5.4, 802.15.4, up to +6 dBm). ASSUMPTION: WP-015's STM32WB55RGV6 has the same radio; its own page was not opened. S1 lists Bluetooth LE 5.4 for the Flipper Zero, which uses this MCU (WP-015 l.89) | WP-019 records the decision. electrical-lead updates the hold note in WP-015. |
| F49 | Note | REQ-220 (l.505), with REQ-210, 314, 461 | The I²C contacts reserved in the chip slot give a future chip, or a short, access to an MCU bus. If that bus also carries a register-programmed charger or fuel gauge, a chip could change the charge limits, which REQ-314's "never" forbids. | l.495, 505, 546. ASSUMPTION: the charger is not yet selected | WP-019 puts the slot's I²C on its own bus or behind an isolator. The threat model (REQ-461) covers active chips. |
| F50 | Note | REQ-419(c) and (d) (l.601); WP-018 | It is unproven that a Wi-Fi and Bluetooth module on Linux can have its regulatory domain fixed so that root cannot change it. Clauses (c) and (d) also overlap, because software Matthew installs could change it. | l.601 | WP-018's ADR names the module and the mechanism. If none exists, REQ-419(c) is revised under change control, not quietly waived. |
| F51 | Note | REQ-401 (l.584); §3 (l.120); D-04 | Prototypes are Canada-only, but nothing stops a unit's transmit features being used if it travels. CLAUDE.md requires every transmit feature to be lawful where Matthew operates it. | l.120, 584; CLAUDE.md, radio rule | The lawful-use policy (REQ-401, WP-014 part 2) states that transmit features are used only in Canada until a second region is added. |
| F52 | Note | O-7 (l.796); CLAUDE.md repo layout; ADR-0002 l.22; CLAUDE.md work-package rule | (a) Under O-7's default (nothing RF in the public repo), rf-engineer's `hardware/rf_*.kicad_sch` and the RF firmware cannot live where the charter's repo layout puts them. (b) ADR-0002 Q1(b) says two tiers leave a gap "between about CAD 200 and CAD 700"; §7.1's price bands put it between about CAD 300 and CAD 650. (c) The repo has no work-package brief files for WP-004 to WP-022; WP-017's brief exists only in the request for this review. | requirements l.207, 796; ADR-0002 l.22; repo file list | (a) Matthew decides O-7 before Phase 2 RF schematic work. (b) Correct the figures the next time ADR-0002 is touched. (c) program-manager files the briefs (WP-004). |

## REV-001 findings closure (F01 to F35)

"Closed" means rc1 now does what the finding asked, checked by this review. "Assigned" means the remaining work sits in a named work package with an owner and a gate in §11.

| ID | REV-001 severity | What REV-002 checked | Status | Remaining owner and gate |
|---|---|---|---|---|
| F01 | Blocker | REQ-404 is rewritten as WP-014 §9 proposes. Purchase and transmit enable wait for check V1b and Matthew's sign-off, and V1b repeats at each gate. Functions are barred in every band. The §8.9 note carries s.4(5), 5.01, 5.02 and s.333.2, the in-force dates and the s.12 explanation. Conditions C1 to C6 are mapped to requirements. WP-014 §2 to §5 answer all four memo points (a) to (d) | Closed | V1b at each RF purchase approval and each gate: compliance-engineer (WP-014). O-1: Matthew, before the first RF purchase request. See F42 |
| F02 | Major | REQ-417 (no over-the-air use of uncertified radios), REQ-418 (receive features), AS-09; FCC dropped under D-04 | Closed in the document; assigned | V4, V6: compliance-engineer, WP-014 part 2, architecture gate (V6 needs O-5). See F43, F47 |
| F03 | Major | REQ-084 requires positive fixed-code classification; everything else is view-only in every build. REQ-402 has a negative test suite. UC-02 is reworded | Closed; assigned | Protocol list and classifier: security-engineer, WP-011, architecture gate. See F40 |
| F04 | Major | REQ-419 (a) to (d), verified by bypass attempts as root; REQ-116 is receive-only | Closed; assigned | Design: firmware-engineer, WP-020. ADR for (c): chief-architect, WP-018. Both at the architecture gate. See F36, F38, F50 |
| F05 | Major | REQ-172 and Table 8.4a: 10 actions by 6 initiators, one test case per cell; the tool requirements point at the table | Closed; assigned (gaps in F41) | Test cases: test-engineer, WP-012, EVT gate |
| F06 | Major | D-07 applied. REQ-006 names its exceptions by ID. This board checked Table 7.3a against S2, re-opened 2026-12-02: every item matches, including HDMI CEC, the five app buttons, the 20-pin header, PPS 3.6–24 V and the M.2 interfaces. The script confirms the T3 priorities match §8 | Closed; assigned | O-3: Matthew, at the T3 architecture step (Phase 2) |
| F07 | Major | This board checked Table 8.2a against S1, re-opened 2026-12-02. All match: the 20 formats at 125 kHz (REQ-060 has 2, REQ-086 the other 18, names identical), the six iButton types, the NFC families including Picopass, the bands, −20 dBm and the GPIO figures. The script confirms the priorities; every exclusion carries a reason | Closed; assigned | Blank types and decoders: security-engineer, WP-011, architecture gate |
| F08 | Major | Data classes in Table 8.10a; REQ-080, 082, 451 and 510 aligned with them | Closed | — |
| F09 | Major | REQ-156 is limited to Navi data; REQ-464 makes traffic the device starts on its own opt-in; REQ-157 needs no press per request | Closed (wording defect in F37) | — |
| F10 | Major | REQ-314 to 318 cover (a) to (e) as asked, each verified by fault injection | Closed (new gap in F39) | Limits: power-engineer, WP-005, architecture gate |
| F11 | Major | REQ-608 (Must; every connector and exposed contact, slot contacts included), REQ-085, REQ-319; REQ-606 stays a Should, tested at DVT | Closed | — |
| F12 | Major | §5.1 naming table; REQ-421 (original terms, screened before UI work); REQ-209, 211 and 412 aligned. No Capcom term is left in any user-facing requirement | Closed in the document; assigned | Screen: compliance-engineer, WP-021, before UI work that uses names. O-4: Matthew, at the brand step |
| F13 | Major | §9.2 rebuilt on PR-001 with one phase per item; sums re-checked (D4); the D-03 envelope recorded with its overrun rule | Closed in the document; assigned (see F45) | Quotes and phasing: program-manager, WP-004, Proto-A start |
| F14 | Minor | §11 matches git history; the [A] tags on REQ-407, 408, 410 and 603 point at WP-014. STATUS.md not updated | Partly closed | Register: program-manager, WP-004, Proto-A start. STATUS.md: F46 |
| F15 | Minor | All eight splits done and the verb rule stated. The script finds no verb or priority mismatch except REQ-504 | Closed except REQ-504 (F44) | — |
| F16 | Minor | All 14 rewordings proposed in REV-001 D3 are present | Closed | — |
| F17 | Minor | REQ-104 reworded; REQ-259 has its own Must floor | Closed | — |
| F18 | Minor | REQ-256 and REQ-264 | Closed (iButton write left out, see F41) | — |
| F19 | Minor | REQ-420; A8 barred for every initiator except the UI | Closed (wording in F43) | — |
| F20 | Minor | REQ-512, 320, 506 and 513 | Closed (interaction in F38) | — |
| F21 | Minor | REQ-011 and REQ-514; §7.5 point 1 | Closed; assigned | Interface spec: electrical-lead, WP-019, T1 EVT gate. Protocol: firmware-engineer, WP-020, architecture gate |
| F22 | Minor | REQ-455 lets each owner enrol a key; O-6 added | Closed in the document; assigned | O-6: Matthew, with firmware-engineer and compliance-engineer (ADR), before MCU firmware work starts. Licence register: WP-021 |
| F23 | Minor | UC-12 to UC-16 and the cross-cutting row added; the script confirms every requirement is traced. The O-2 list of 37 matches the script exactly | Closed in the document; open at the gate (F46) | O-2: Matthew, at Phase 1 sign-off |
| F24 | Minor | §7.2 checked by script: no mismatches | Closed | — |
| F25 | Minor | Unit BOM defined; EVT board line dropped; DVT range now 800–2,200; REQ-010 reworded | Closed | — |
| F26 | Minor | REQ-070 marked [A]; REQ-071 has a total-current limit | Closed; assigned | power-engineer, WP-005, architecture gate |
| F27 | Minor | REQ-150 defines the T1 "voice"; "v1" no longer appears in any requirement | Closed | — |
| F28 | Minor | REQ-465 and REQ-460 | Closed | — |
| F29 | Minor | REQ-401 verified by Test from every initiator; REQ-402's test suite has an owner | Closed; assigned | security-engineer, WP-011, architecture gate |
| F30 | Note | Recorded as a reference only | Answered | — |
| F31 | Note | The §9.1 T3 row depends on WP-007 | Assigned | embedded-linux-engineer, WP-007, architecture gate |
| F32 | Note | Stated in §7.1 and D-01 | Answered | — |
| F33 | Note | Added to the WP-008 and WP-010 scopes | Assigned | rf-engineer and mechanical-engineer, architecture gate |
| F34 | Note | Added to the WP-004 scope | Assigned | program-manager, WP-004, Proto-A start |
| F35 | Note | REQ-416 reworded; briefs moved to WP-004; STATUS.md still out of date | Partly closed | Briefs: WP-004, Proto-A start. STATUS.md: F46 |

## Actions (needed for PASS WITH ACTIONS)

The wording actions can go into v1.0 before it is tagged, or into v1.0.1 under change control. This board checks them at the architecture-gate review; no further delta review is needed if they follow the proposed fixes.

| Action | Findings | Owner | Due |
|---|---|---|---|
| Wording pass: scope of REQ-400; export clause in REQ-156; update and recovery paths in REQ-419; replay provenance in REQ-051 and REQ-082; row A11 and the cell fixes in Table 8.4a; REQ-256; REQ-207 and 215; REQ-504; criteria for REQ-318, 420 and 513 | F36, F37, F38, F40, F41, F43 (part), F44 | chief-architect | Architecture gate, before WP-018 and WP-020 deliver |
| Charge-temperature cut-off in hardware: requirement text, and a check that the chosen part supports it | F39 | chief-architect (text); power-engineer (WP-005) | Architecture gate |
| Scope of REQ-404 and REQ-417 for RF test equipment; tag the §9.2 tool rows | F42 | chief-architect; compliance-engineer (WP-014 part 2) | Before Matthew approves PR-001 or any purchase that includes RF hardware or RF test equipment |
| Leakage criterion for conducted tests | F43 (REQ-417) | compliance-engineer (WP-014 part 2) | Before the first conducted RF test in Proto-A |
| One shipping basis for all lines; restated totals | F45 | program-manager (WP-004) | Proto-A start |
| Update STATUS.md; record Matthew's O-2 answer alongside his sign-off | F46 | chief-architect; Matthew | Phase 1 gate record |

## Detail

### D1. Mechanical checks (script run over rc1 at 601685a)

- 229 requirement IDs with no duplicates: all 191 from v0.1 kept, none deleted, 38 new. The list of new IDs matches "Changes from v0.1".
- Musts per tier: T1 118, T2 148, T3 154 (v0.1 with the chip expansion: 96, 122, 128). These match the stated counts.
- 70 requirements carry [A], 39 of them Musts (v0.1: 28 Musts). §11.3 lists exactly those 70, each once.
- REQ-003 rule: no violations. Priority falls from one tier to the next only in REQ-009 and REQ-514, both T1-only items, which is correct.
- Verb rule ("shall" for M, "should" for S, "could" for C): the only violation is REQ-504 (F44).
- Cross-references all resolve:
  - every REQ ID mentioned is defined;
  - every WP number is in §11 (WP-023 is the stated "next free" number);
  - O-1 to O-7, D-01 to D-09, AS-01 to AS-09 and UC-01 to UC-16 are all defined;
  - Tables 7.3a, 8.2a, 8.4a and 8.10a exist;
  - the LEG section references, C1 to C6, V1b, V4 to V6 and R1 to R4 all exist in WP-014.
- Traceability: every requirement falls in a use case or the cross-cutting row.
- §7.2 (22 rows), Table 7.3a and Table 8.2a: no priority mismatch with §8.
- O-2: the script finds 37 Musts whose only sources are DER or REV-001 findings, the same 37 the document lists.
- Priority changes since v0.1 are exactly REQ-107, 167, 202 and 220, and verification changes are exactly the ten listed, both as stated. The text of 83 existing requirements changed; all were read.

### D2. Coverage of the CLAUDE.md safety, legal and IP rules (question 3)

| Charter rule | Covered by | Open gaps |
|---|---|---|
| Transmit only where lawful (Canada, ISED), region-locked and power-limited in firmware | REQ-400, 401, 404, 407, 417, 419, 420; D-04; TX limits notes | F36, F38, F42, F51 |
| Barred features: jamming and denial of service, deauthentication floods, rolling-code and keyless-entry attacks, card cloning and relay, phishing portals | REQ-084, 114, 402, 403, 420; §3 | None |
| Read, save and emulate only what Matthew owns or may test | UC-02, REQ-056, 418; lawful-use policy (REQ-401) | F40 |
| Lithium: protection, charge-temperature limits, current-limited first power-ups, no unattended charging | REQ-301, 314 to 318, 408, 409, 601 | F39 |
| IP: original design, art, Navi and names; no Capcom or Flipper assets; licences tracked; GPL-3.0 | REQ-150, 165, 211, 357, 411, 412, 413, 421; O-6; WP-021 | None |
| Privacy: Navi data stays on the device unless Matthew opts in | REQ-156, 157, 167, 257, 450, 452, 464 | F37 (wording only) |

### D3. Sources this board opened on 2026-12-02

| Source | Checked | Result |
|---|---|---|
| S1 https://docs.flipper.net/zero/development/hardware/tech-specs | Formats at 125 kHz, iButton types, NFC families, Sub-GHz bands and TX power, GPIO, Bluetooth, temperature range | Matches Table 8.2a and REQ-060, 083, 086, 087 exactly (F07) |
| S2 https://www.cnx-software.com/2026/11/18/flipper-one-a-rockchip-rk3576-powered-portable-arm-linux-computer-and-networking-multi-tool/ | Buttons, header, USB ports, video, USB PD and PPS, Wi-Fi and Bluetooth, M.2, audio, CEC, SDR and LoRa modules | Matches Table 7.3a (F06) |
| https://www.st.com/en/microcontrollers-microprocessors/stm32wb55re.html | Built-in radio | 2.4 GHz, Bluetooth LE 5.4, IEEE 802.15.4, up to +6 dBm (F48) |
| https://www.rtl-sdr.com/tinysa-ultra-reviews-a-0-1-mhz-6-ghz-spectrum-analyzer-for-120/ | Signal generator | The tinySA Ultra has one; the article gives no range for it (F42) |

### D4. Cost re-check (CAD)

- Proto-A: 596–806, 894–1,224, 300–700, 250–500 and 50–200 sum to 2,090–3,430. With 15–25% shipping this gives 2,404–4,288, as stated. The debug probe is still unpriced (WP-004).
- EVT: 800–1,100, 50–150, 100–300, 300–800 and 1,432–2,452 sum to 2,682–4,802, as stated. 5 × 195.07 = 975 matches WP-015.
- DVT: 800–2,200, 80–200, 200–600 and 100–300 sum to 1,180–3,300, as stated.
- Totals: 6,266–12,390, then 7,966–16,090 with T2 EVT, as stated. With F45's shipping correction: about 6,500–13,200, then 8,200–16,900.
- §9.1 against WP-015: 195 per unit, 461 for a one-off, sensitivity 162–251, 172 at qty-10 prices, and 43% of the value verified all match the BOM. The REQ-010 trigger of 264 is correct.

## Not checked

1. **Check V1b** (the Canada Gazette's own index and ISED's orders list for anything after 2026-09-21). It is not needed for this gate, because REQ-404 runs V1b before every RF purchase. WP-014's evidence E1 to E8 was opened by the main session and is not re-opened here; the statute text was not re-read.
2. **ISED documents** RSS-Gen, RSS-210, RSP-100 and the Licence-exempt Radio Apparatus Standards List (V4, V5). These are compliance-engineer's in WP-014 part 2.
3. **Part datasheets.** None were opened, because no part is selected: the MCU's ROM bootloader (F38), the charger's thermistor function (F39), the VNA's output (F42) and the charger's I²C (F49). These carry ASSUMPTION marks above.
4. **Standards behind [A] tags** (IEC 62133-2, UN 38.3, IEC 61000-4-2, IEC 62368-1, ICES-003). Not opened; their [A] marks stand.
5. **Trademark status** of the internal terms and of the proposed product-facing names. This is WP-021's work.
6. **Matthew's decisions D-01 to D-09.** They are recorded only in STATUS.md and ADR-0002, both written by the lead session; the repo holds no primary record. This review is not Matthew's sign-off.
7. **`design/concepts/t1-concept/` changes** within 660238e..601685a. They are outside the WP-017 scope, so REV-001 "Not checked" item 9 carries forward.
8. **Prices in PR-001, WP-015 and `docs/budget.md`.** Used as recorded, not fetched again.
9. **ERC, DRC and builds.** Phase 1 has no schematics, layouts or firmware.
10. **Worker agents.** check-runner and datasheet-researcher were not spawned, because this run had no tool for spawning agents. Lookups were done directly. The D1 checks used throwaway Python scripts outside the repo, run over the three committed versions of `docs/requirements.md`.

## Compliance sign-off

Added by compliance-engineer.
