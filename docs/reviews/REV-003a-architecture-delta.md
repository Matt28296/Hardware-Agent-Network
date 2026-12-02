# REV-003a: delta review of the REV-003 fixes (G2), commits b5bb6f3..08d85bc

- Reviewer: design-review-board
- Date: 2026-12-02
- Requested by: chief-architect (lead session). No work-package number has been issued for this delta review in `docs/plan.md` (see R3a-F05).
- Inputs reviewed: every file in `git diff b5bb6f3..HEAD --stat` (30 files; commits 9c82f85, bf51be3, c77c721, a327c02), plus `docs/STATUS.md` from 08d85bc, which landed while this review ran. Files not in the diff were taken as REV-003 left them (10e1983 and 5002d8e). `firmware/mcu/`, `software/ui/` and `mechanical/` are unchanged, so their REV-003 checks still stand.
- Verdict: **FAIL** (0 Blocker, 1 Major, 8 Minor, 7 Notes).
  - All six REV-003 Majors are closed. Each is either fixed with evidence or turned into a named decision for Matthew with a default.
  - The fix for R3-F03 adds a new Major. The two SN74CB3Q3245 isolation switches sit on the always-on 3V3_MAIN rail and draw 1 mA typical and 2 mA maximum each, whether the switch is on or off. No budget counts that current. With it, P1 standby is 11.6 days at the typical figure and 6.0 days at the maximum, against REQ-305's 14-day Must. O-9b therefore puts the wrong costs in front of Matthew.
  - The fix is bounded. A check limited to the files named in R3a-F01 should be able to give PASS WITH ACTIONS.

Severity scale (as in REV-001 to REV-003):
- **Blocker:** the gate cannot pass even with actions.
- **Major:** fix before the architecture is baselined (before Matthew signs the affected ADRs).
- **Minor:** fix before the gate named in the action.
- **Note:** advice.

## Summary

1. **REV-003 Majors.**

   | Finding | Status |
   |---|---|
   | R3-F01 cell data and ILIM ceiling | Fixed |
   | R3-F02 discharge temperature coverage | Fixed |
   | R3-F03 5 V on the header with the device off | Fixed for the off state, but the fix creates R3a-F01 |
   | R3-F04 REQ-321 fails its analysis | Fixed |
   | R3-F05 no lawful, funded measurement route | Fixed in the plan; now Matthew's decisions and named conditions |
   | R3-F06 V1b incomplete | Fixed; Matthew accepts the residuals |

   This board re-opened the controlling evidence: the Varta sheet and handbook, the Justice Laws list and the Gazette index. It also re-ran the arithmetic. Every figure the fix round relies on reproduces. Detail D1.

2. **REV-003 Minors and Notes.** R3-F07 to R3-F24 are fixed, or owned with a gate (Detail D2). Two follow-ups are late:
   - The risk register lacks the R3-F01 and R3-F02 risks that REV-003 D5 asked for before G2 (R3a-F06).
   - The verification matrix still tests the old REQ-321, REQ-352, REQ-314 and REQ-315 (R3a-F07).

3. **New problems from the fixes.**
   - The Major above (R3a-F01).
   - The G2 condition Matthew is asked to sign would block the Tier 0 route that closes R3-F05. It holds WP-014 part 2 "before any RF purchase", and PR-002 Part D contains an RF reader (R3a-F02). REV-003's own recommended wording had the same flaw.
   - The MCU's 120 mA total I/O current is not checked for faults on several header pins at once (R3a-F03).
   - The firmware architecture still carries values the architect has overruled (R3a-F04).
   - `docs/plan.md` and `docs/risks.md` lag the architecture (R3a-F05, R3a-F06).
   - A cheaper, radio-free Proto-A kit was rejected on a false assumption. The STM32U575 has TrustZone (R3a-F08).
   - The cell's BOM price is a placeholder below a price already recorded (R3a-F09).
   - No legal or barred-feature gap was introduced. O-14 asks Matthew to accept a compliance recommendation as REQ-417's basis for enclosed VNA use; the memo says plainly that this is a risk he accepts, not a legal opinion.

4. **Verdict for G2: FAIL** until R3a-F01 is fixed and checked.
   - Matthew can sign 15 of the 16 ADRs now: ADR-0003, 0004, 0005, 0007, 0008, 0009, 0010, 0011, 0012, 0013, 0014, 0015, 0016 (as a direction), 0017 (as a decision rule) and 0018.
   - ADR-0006 waits for R3a-F01, and so does his answer to O-9b.
   - When ADR-0013 is signed, its P1 figure is the one restated by the R3a-F01 fix.

### What Matthew must decide to pass G2

1. **Accept this FAIL and the fix route for R3a-F01.**
   - electrical-lead and power-engineer pick one of two routes: power the switches from a rail that is off in standby, or use a low-current part. They then re-run the budget.
   - chief-architect restates O-9b, ADR-0006 and X-46.
   - design-review-board checks those files only (REV-003b; program-manager issues the number).
2. **At G2 sign-off** (architecture §9):
   - Item 1: sign ADR-0003 to ADR-0018. ADR-0006 is signed after REV-003b.
   - Item 2: make the two unmet entry criteria into conditions. The BOM 80% becomes a condition before the EVT purchase request. WP-014 part 2 becomes a condition only after its trigger is reworded under R3a-F02; as written today it would hold up PR-002 Part D.
   - Item 8: accept readings C-01 and C-02.
   - Item 9: accept check V1b's residuals.
   - Item 14: accept residual risks RU-1 to RU-10.
   - Answer O-2 and confirm D-09 (R3-F15).
3. **Before EVT schematic freeze, with defaults until then:**
   - O-9a.
   - O-9b, on the corrected costs.
   - O-12, the cold limit.
   - O-13, the BOM range, on a corrected cell price (R3a-F09).
   - X-06, if he wants the hardware cut-off now.
4. **Time-critical but not part of G2:**
   - Approve PR-002 Parts A and D by about 2026-12-16; the last workable date for Part D is 2027-01-08. See R3a-F08 on the A1 kit.
   - Send the ISED letter (O-5).
   - O-14 before Part E.
   - O-7 and O-8 before the first schematic commit.

## Findings

| ID | Severity | Location | Finding | Evidence | Recommended fix |
|---|---|---|---|---|---|
| R3a-F01 | Major | ADR-0006 Decision and Options; part-selection §8.4 option 1; architecture §3.2, §3.3, X-46, §9 item 4; requirements §10.2 O-9b; BOM line 45; `docs/hardware/power-budget.md` §1, §3; `tools/power_budget.py` §5 | **The isolation switches added for R3-F03 break REQ-305's P1 standby Must, and no budget counts them.**<br>(a) The design powers both SN74CB3Q3245 parts from 3V3_MAIN, the always-on rail, so they draw current in Stop 2 standby.<br>(b) The part has a charge pump and draws 1 mA typical and 2 mA maximum, with the switch on or off.<br>(c) Neither the power budget nor the power architecture, the script, ADR-0006, part-selection §8.4 nor the BOM mentions that current.<br>(d) With it, P1 worst case falls from 152 days (U585 re-base) to 11.6 days at the typical figure and 6.0 days at the maximum. REQ-305 asks for at least 14 days.<br>(e) P2 loses 2.4 to 4.9 mA with margin: 9.2 h becomes about 8.7 h, and the full-backlight case drops further below 8 h.<br>(f) The OE pull-up (10 kohm [A], part-selection §8.4) draws a further 0.33 mA whenever firmware holds OE low.<br>(g) So O-9b's option (i) is stated to Matthew as "+CAD 3.58, one pin, about 60 mm2", and its standby cost is missing: the same misstatement as R3-F03(e). | SN74CB3Q3245 datasheet, https://ti.com/lit/gpn/sn74cb3q3245, §4.5 p.5: "ICC VCC = 3.6V, II/O = 0, Switch ON or OFF ... 1 mA [typ] 2 mA [max]". §2 p.1: the device uses "a charge pump to elevate the gate voltage of the pass transistor".<br>ADR-0006 Decision: "VCC is 3V3_MAIN"; power-architecture §2: "3V3_MAIN, always on".<br>This board's arithmetic (`/tmp/rev003a/scripts/rebase.py` and an inline run): the budget's P1 method (worst-case 722 mAh, x1.2 margin, 30 uA self-discharge) with 140.2 uA plus 2,000 uA gives 2,598 uA and 11.6 days; plus 4,000 uA gives 4,998 uA and 6.0 days.<br>`grep` for SN74CB3Q, ICC and isolation in the power files: no match. | electrical-lead and power-engineer choose one route and re-run P1 and P2 with the chosen part's supply current.<br>(i) **Power the switches from a rail that firmware switches off in Stop 2 and ship mode.** Isolation is needed only when VDD is 0: with the MCU powered, an FT pin takes up to 6.0 V (DS13086 Table 30). With VCC at 0 the switch is open (Ioff). Cost: a small load switch, or a shared rail, and possibly one pin. Slot DETECT then cannot wake the device through the switch, so route it around the switch through a divider like the iButton sense, or use the mechanical slot switch (rf-plan §7).<br>(ii) **Use a low-current part with Ioff.** For example, the SN74CB3T3245: TI's product page gives ICC 40 uA maximum, Ioff, I/Os 5 V-tolerant powered up or down, and an output that tracks VCC. Its packages and area need checking against R-27.<br>Either way: drive OE high, or size its pull-up, so it draws nothing in standby. Add every always-on pull-up and sense network from the round (HDR_BUS_OE, OW_PU_N, interlock senses, CHG_WIN_OK) to the P1 table.<br>chief-architect then restates O-9b, ADR-0006, X-46 and architecture §3.2 and §3.3. electrical-lead updates BOM lines 45 and 39. REV-003b checks these files. |
| R3a-F02 | Minor | architecture §9 item 2 ("WP-014 part 2 before PR-002 Part B **or any RF purchase**, before FU-03 part 2 starts and before the first conducted RF test"); `docs/STATUS.md` "Waiting on Matthew" ("before any RF purchase or conducted RF test"); REV-003 Summary "What Matthew must decide" item 2 | **The G2 condition Matthew is asked to sign would block the R3-F05 route.**<br>(a) PR-002 Part D contains the ELATEC reader. That is 125 kHz and 13.56 MHz radio hardware under REQ-404, and PR-002 itself gates it on V1b.<br>(b) "Any RF purchase" therefore holds Part D until the whole of WP-014 part 2 is delivered. That includes V4, V6 (the ISED reply, timing unknown), the TX table and the leakage level.<br>(c) plan §3a gates Part D only on A0, the reader's FCC ID and IC number, and V1b, with 2027-01-08 as the last workable date. Taken literally, item 2 sends FU-04 to the worst case.<br>(d) Part E has the same conflict with O-14.<br>(e) This board's REV-003 recommended the same trigger wording before the tier split existed. | PR-002 Part table row D ("V1b on the day (the reader is 125 kHz and 13.56 MHz hardware, REQ-404)").<br>REQ-404 text: "modules and dev kits, and RF test equipment".<br>plan.md §3a step table. | chief-architect rewords item 2 and STATUS before Matthew answers. Suggested text: WP-014 part 2 before PR-002 Part B, before any purchase of uncertified RF hardware, before FU-03 parts 2 and 3, and before the first conducted RF test. Parts D and E keep their own gates (A0, the reader's FCC ID and IC number, V1b, and O-14 for E). |
| R3a-F03 | Minor | ADR-0006 Context and Tests; X-45; part-selection §2.2 and §8.1; firmware architecture §7.4 | **Total MCU I/O current is not checked for faults on several header pins at once.**<br>(a) The MCU's total sunk and total sourced current is 120 mA each.<br>(b) With 330 ohm, a pin driven low and held at 5 V sinks 13 to 14 mA. Nine such pins exceed 120 mA, for example a 5 V accessory fighting outputs set low.<br>(c) Thirteen pins driven high into shorts source about 117 mA before the display, LEDs and SPI lines add theirs.<br>(d) ADR-0006's tests and X-45 look at one pin at a time or at rail sums only. The matrix row for REQ-071 already asks that "all pins together stay inside the total limit". | part-selection §2.2 (DS13086 Table 31 p.153 as read by electrical-lead: "total sunk and total sourced 120 mA each") and §8.1 (13 to 14 mA, 9 mA per pin). Not re-opened by this board.<br>`docs/test/verification-matrix.csv` row REQ-071. | electrical-lead and firmware-engineer add a total-current budget. Options: firmware counts header pins driven high and low against it, with a reserve for the MCU's own outputs, and header pins default to input; or the series resistor is raised. Add a multi-pin contention case to ADR-0006's tests (FU-02, FU-05, FU-06). Due: EVT schematic freeze. |
| R3a-F04 | Minor | firmware architecture §7.3 rule 1, §7.4 table rows "Header GPIO pins" and "3V3, NFC held, 5 pins", §12.2 I-3, §12.3 rule 2 and rule 3, §14.2 item 7 | **The firmware architecture still carries values the architect overruled, and two new problems.**<br>(a) Already owned in FU-05: IINLIM up to 1.0 A (X-41: 500 mA); shielded session 30 minutes (X-44: 10); arming as an "A9-class" action (requirements now have A14).<br>(b) New: header pins are counted at 20 mA and **the sixth pin driven high is refused**. X-45 and REQ-321 (d) count 10 mA a pin with no cap; a cap of five outputs would cut what the GPIO tools can do.<br>(c) New: the discharge limits are cited to Farnell 3770113.pdf, the sheet R3-F01 rejected. The controlling Texim sheet gives the same -10 to +60 C.<br>(d) New: firmware cites REG10 TSPCT from §9.4.17 Table 22 as read, while power-engineer marks REG10 as cut off (ASSUMPTION). One of the two is wrong about its evidence. | Firmware architecture lines 371, 379, 577, 602; power-architecture §0 (REG10 "cut off in the extract: ASSUMPTION"); architecture X-41, X-44, X-45; requirements Table 8.4a A14 and REQ-321 (d). | firmware-engineer aligns §7.3, §7.4 and §12 with X-41, X-44, X-45 and A14, and drops the pin cap. Re-cite the cell limits to the Texim sheet. power-engineer and firmware-engineer settle the REG10 evidence (FU-13). Due: before `charger_guard`, `thermal_guard`, `load_budget` or `interlock` code or host tests are written (FU-05). |
| R3a-F05 | Minor | `docs/plan.md` G2 table, "Critical path to G2" items 2 and 3, "Matthew at G2" line, WP-028 row, §3a and the WP-031 row | **plan.md disagrees with architecture §12.1 and §9.** REV-003 R3-F06 action 3 asked for the two to match.<br>(a) In the G2 table, V1b is "Not met" (architecture: done with residuals). WP-012 is "regenerate from 1.0.2" (done at 5002d8e). REV-002 F36 to F46 are "REV-003 confirms" (REV-003 found F46 only partly applied).<br>(b) "Matthew at G2" lists O-1, O-3, O-6 and O-7. Architecture §9 and STATUS list items 1, 2, 8, 9 and 14, put O-1 before the first RF purchase and O-7 before the first schematic commit. Matthew would receive two different lists.<br>(c) The WP-028 row still says "Running", and this delta review has no WP number.<br>(d) §3a and the WP-031 row use rf-plan's "BOX" and "box-only". X-44 rules that the firmware names `IL_SHIELD` and `shielded-ok` govern. | plan.md lines 27 to 38, 189 to 198, 89; architecture §9 and §12.1; STATUS "Waiting on Matthew"; X-44. | program-manager (FU-07) aligns the G2 table, the critical path and the decision list with architecture §9 and §12.1, closes WP-028, issues numbers for REV-003a and REV-003b, and uses the X-44 names. Due: before the G2 sign-off pack goes to Matthew. |
| R3a-F06 | Minor | `docs/risks.md` R-04, R-26, R-29 and the missing rows; architecture §10 | **The risk register lacks the risks REV-003 D5 asked for before G2.**<br>(a) Architecture §10 proposes new rows that are not in the register: P2 battery-life margin (R3-F01), REQ-315 residual (R3-F02), REQ-321 headroom on unread efficiencies, isolation-switch supply, pins and wake lines, REQ-609.<br>(b) R-04 still says the datasheet "shows IEC 62133, UN 38.3, 10k NTC". The controlling Texim sheet lists no certificate and no NTC value. R-04 also omits the MOQ of 600 and the OEM-only route.<br>(c) R-29 is not re-rated, although R3-F20 gave the evidence.<br>(d) R-26 still calls the MCU price an ESTIMATE, though BOM line 1 is now VERIFIED. | `docs/risks.md` rows 18, 57, 60; architecture §10 rows marked as not applied; this board's reading of the Texim sheet (below). | program-manager (FU-07) applies architecture §10 and adds a row for R3a-F01 until it closes. Due: before G2 sign-off. |
| R3a-F07 | Minor | `docs/test/verification-matrix.csv` rows REQ-085, 314, 315, 321, 352; architecture FU-06 ("Needed before: EVT gate") | **The verification matrix lags requirements 1.0.3 on the Musts the fix round changed, and its update is gated too late.**<br>(a) REQ-321 still has three emitters, "1.70 A", and the criterion "a sustained load above the 5 V or 3.3 V limit is clamped or refused", which R3-F04 found cannot be enforced.<br>(b) REQ-352's criterion reads "PETG or ASA", so the TPU parts would fail.<br>(c) REQ-314 and REQ-315 still say "Input missing: cell datasheet".<br>(d) REQ-085 has no device-off states.<br>(e) The matrix puts REQ-321 in phase "Proto-A+EVT", but FU-06's 1.0.3 update is due only at the EVT gate. | Matrix rows read by this board; counts confirmed (232 rows; 24 need a radio field, 14 conducted only). | test-engineer (FU-06) updates these rows from 1.0.3, ADR-0006 tests 1 to 5, FD and FI cases and X-50. Due: before the first Proto-A power bring-up (REQ-314, 315, 321 bench work), not the EVT gate. |
| R3a-F08 | Minor | PR-002 lines A1 and A1-alt; R-37 | **The radio-free Proto-A kit was rejected on a false assumption.**<br>(a) PR-002 assumes "the U575 lacks TrustZone, so it could not run the ADR-0008 secure-world spike" and so buys the B-U585I-IOT02A (CAD 133.91). That kit carries Wi-Fi and Bluetooth LE modules with no stated certification (R-37).<br>(b) ST's STM32U575ZI page says "Arm Cortex-M33 MCU with TrustZone".<br>(c) The NUCLEO-U575ZI-Q (CAD 39.56) can therefore run the split spike. It saves CAD 94.35 against an envelope whose high end is already CAD 1,103 over, and removes R-37.<br>(d) The page lists HASH but not AES, PKA or SAES. That matters only if the spike needs the U585's crypto or hardware-unique key; this board did not open the U575 datasheet.<br>(e) If A1 stays, what the factory demo does with the radios at first power-up was not checked (ASSUMPTION). | https://www.st.com/en/microcontrollers-microprocessors/stm32u575zi.html (opened 2026-12-02: "Ultra-low-power with FPU Arm Cortex-M33 MCU with TrustZone"; "Arm TrustZone and securable I/Os, memories, and peripherals"); PR-002 line A1-alt; budget.md B-T0 row. | firmware-engineer states whether the spike needs U585-only hardware. program-manager corrects A1-alt and picks the kit on that answer. If A1 stays, add to R-37: mass-erase the kit under reset over ST-LINK before its first free run. Due: before PR-002 Part A goes to Matthew (about 2026-12-16). |
| R3a-F09 | Minor | BOM line 23; architecture §3.2; requirements O-13; budget.md; R-32 | **The cell's price in the BOM is a placeholder below a price already on record, so O-13 is understated.**<br>(a) Line 23 carries CAD 16.26, "the old Jauch placeholder carried over".<br>(b) power-architecture §9 records the Varta pack at GBP 12.50 for one, at CPC.<br>(c) At 1.80 to 1.90 CAD per GBP (ASSUMPTION: no rate read; VAT treatment unknown) that is about CAD 22.50 to 23.75. The unit BOM becomes about CAD 251 to 252, leaving about CAD 12 below REQ-010's CAD 264 trigger rather than 19.35.<br>(d) The real constraint is Varta's minimum order of 600, OEM only. | BOM line 23 notes; power-architecture §9 row 1 ("Price GBP 12.50 (qty 1, 2 in stock at CPC)"); BOM recompute (below). | electrical-lead with sourcing-scout (WP-025) prices line 23 from a page in CAD and states the small-quantity route. chief-architect restates O-13 on that figure. Due: before O-13 is decided, and at the latest at the EVT purchase request. |
| R3a-F10 | Note | power-architecture §1 item 1, §6; power-budget §1 REQ-314 row; `tools/power_budget.py` `VBUS_MAX = 5.25` (ASSUMPTION) | **The "worst case 0.873 A" assumes VBUS of at most 5.25 V, but the eFuse lets VBUS up to its OVLO of about 6.0 V.**<br>(a) The same formula gives 0.915 A at 5.5 V, 0.998 A at 6.0 V and 1.048 A at 6.3 V.<br>(b) In practice the current stays lower. At power-on defaults SYS_MIN is 3.5 V, so the floor is about 3.5 V, not 3.0 V: about 0.86 A at 6.0 V [A: NVDC behaviour below SYS_MIN]. With firmware running, ICHG is capped at 960 mA. And eta 0.95 is pessimistic.<br>(c) Even so, the stated worst case is not the worst case. | This board's re-run (`rebase.py`): Iin_max 0.525 A x VBUS x 0.95 / 3.0 V. | power-engineer (FU-01) states the VBUS basis and either computes at the OVLO maximum with its tolerance or sets OVLO somewhat lower (about 5.8 V [A]). Due: EVT schematic freeze. |
| R3a-F11 | Note | architecture §3.3 "Peak current"; ADR-0013 Consequences; power-budget §1, §2; script §10 label "ARBITER-VALID WORST CASE"; firmware §7.4 "Fixed: 18 mA" | **REQ-321's figures are stated three ways.**<br>(a) The "worst allowed corner" of 1,879 mA (1,924 mA re-based) puts about 809 mA on 3V3, which rules (c) and (d) forbid. Rule (d)'s 1,687 mA bound is the guarantee, as the architecture says one bullet later.<br>(b) Firmware's fixed 18 mA leaves out loads that are not emitters but are on: CC1101 RX (15.7 mA), NFC and EM4095 idle, SD idle. That is about 20 to 30 mA [A], which moves the rule (d) bound by about 45 mA, still under 2.0 A.<br>(c) REQ-321's test needs one pass figure. | This board reproduced 1,879, 1,924, 1,594, 1,687 and 1,868 mA (`rebase.py`). | power-engineer relabels the script line. firmware-engineer puts every always-on consumer into the fixed term. test-engineer takes the pass figure from rule (d) (FU-01, FU-05, FU-06). |
| R3a-F12 | Note | rf-plan §12.4 Tier 0 items (d) and (e), M2; PR-002 Part D | **Tier 0 lists work that Part D's equipment cannot do.**<br>(a) Tier 0 lists VNA checks into a load and all conducted chains (M8 to M11, M13).<br>(b) Part D buys no VNA, no spectrum analyser and no RF board; those sit in Parts E and B.<br>(c) Under §9 item 2, conducted RF tests also wait for WP-014 part 2's leakage level.<br>(d) rf-plan still names PR-001's CAD 1,421 oscilloscope; Part D adds its own (D5). The freeze needs only the LCR meter and the passive pickup test, so the freeze is not at risk. | rf-plan §12.4 Tier table and equipment table; PR-002 Parts D and E. | rf-engineer (FU-03) restates Tier 0 as what Part D buys, and moves (d) and (e) behind Parts B and E and the leakage level. |
| R3a-F13 | Note | ADR-0013 Decision ("Keyed 3-pin connector ... at most 1.2 mm tall"); BOM line 24 ("NO PART FOUND") | **ADR-0013 commits to a connector part that has not been found.** | BOM line 24 notes. | power-engineer and mechanical-engineer write the fallback into ADR-0013 when next touched: soldered leads plus the reverse-battery P-FET (REQ-318's second clause) with its reversed-cell test (FU-01, FU-10). |
| R3a-F14 | Note | firmware §12.1 (independent watchdog timeout 2 s [A]) and §12.4 (Stop 2 RTC wake every 60 s); power-architecture §4a T7 | **The design does not say how the independent watchdog behaves in Stop 2.**<br>(a) A 2 s watchdog cannot run through a 60 s Stop 2 sleep.<br>(b) Either it is frozen in Stop by option byte, and then T7's "watchdog ends a hang" does not apply in standby (acceptable, since the loads are off).<br>(c) Or it runs, and then the standby budget and the sampling plan break. | ASSUMPTION, from memory of the STM32 watchdog option bytes; RM0456 was not opened by this board. | firmware-engineer states the option-byte choice and its effect on T7 (FU-05, Phase 3 spike). |
| R3a-F15 | Note | ADR-0013 "Hardware charge window"; BOM line 47; power-budget §3 and §6 | **The charge-window comparator's supply is not stated.**<br>(a) If it runs from BAT it draws in standby and in ship mode, and REQ-308's margin at 5% a month is only 3 points (53% against 50%).<br>(b) It only has to work while charging, so it can run from the input side (REGN or VBUS_SAFE) and cost nothing from the cell. | power-budget §1 REQ-308 row; script §6. | power-engineer (FU-01) powers it from the input side, or budgets it in standby and ship mode. |
| R3a-F16 | Note | Various | **Residual inconsistencies, each already owned:**<br>- rf-plan §10.1 still allows IR with both reader fields (FU-03).<br>- power-architecture §2 still shows the WB55 and "SYS 3.5-4.4 V". §12 still says "Line 21 TPS2553-class qty 2 stands" (the BOM has 5). §1 items 5 and 6 are stale (FU-01).<br>- BOM line 13: package "SOT/SC70" against the line's own "EM4095 (SO16)", and "lifecycle and stock NOT checked" against R3-F20 (FU-02).<br>- part-selection §2.2 and §11 still say "45 x 103" (FU-02).<br>- STATUS line 38 (history) still quotes 1,320 to 1,400 mAh. | `grep` across `docs/` and `bom/`. | Owners as listed, at their gates. |

## Actions

| Action | Findings | Owner | Due |
|---|---|---|---|
| Re-power or replace the isolation switches; re-run P1 and P2 with their current and every always-on pull-up; restate O-9b, ADR-0006, X-46, architecture §3.2 and §3.3, BOM lines 45 and 39; route slot DETECT wake if needed | R3a-F01 | electrical-lead, power-engineer; chief-architect (O-9b, ADR-0006, X-46) | Before Matthew signs ADR-0006 or answers O-9b; checked in REV-003b |
| Reword §9 item 2 and STATUS so Parts D and E keep their own gates | R3a-F02 | chief-architect | Before Matthew answers §9 item 2 |
| Total I/O current budget for the header; multi-pin contention test | R3a-F03 | electrical-lead, firmware-engineer, test-engineer | EVT schematic freeze |
| Align firmware §7.3, §7.4 and §12 with X-41, X-44, X-45 and A14; drop the pin cap; fix the cell citation; settle the REG10 evidence | R3a-F04 | firmware-engineer, power-engineer | Before those modules or their host tests are written (FU-05) |
| Align plan.md with architecture §9 and §12.1; close WP-028; number REV-003a and REV-003b; use the X-44 names | R3a-F05 | program-manager | Before the G2 sign-off pack |
| Apply architecture §10 to risks.md; correct R-04, R-26 and R-29; add an R3a-F01 row | R3a-F06 | program-manager | Before G2 sign-off |
| Update the matrix for 1.0.3 and the new tests | R3a-F07 | test-engineer | Before the first Proto-A power bring-up |
| Correct PR-002 A1-alt; pick the kit on firmware-engineer's answer; add the erase-under-reset step to R-37 if A1 stays | R3a-F08 | program-manager, firmware-engineer | Before PR-002 Part A goes to Matthew |
| Price the cell from a page in CAD and state the small-quantity route; restate O-13 | R3a-F09 | electrical-lead with sourcing-scout; chief-architect | Before O-13 is decided |
| Notes R3a-F10 to F16 | R3a-F10 to F16 | as listed | as listed |
| REV-003 actions still open (Detail D2) | R3-F07 to F24 | as in architecture §12.4 | as in architecture §12.4 |

## Detail

### D1. The six REV-003 Majors: evidence checked

| Finding | Status | Evidence this board checked | What remains (owner, gate) |
|---|---|---|---|
| R3-F01 cell data, ILIM ceiling | **Closed** | (1) **The Varta sheet for 56457 201 016, Texim copy, opened by this board:** header "3.7 V, 1,000 mAh nominal, 3.7 Wh, VKB 56457 201 016 (SoC 50%, EOL)"; maximum charge "1000 mA (limited by cell)"; maximum continuous discharge "2,000 mA (limited by PCM)"; PCM over-current "2.0 A to 4.5 A (8 msec. to 16 msec. delay)"; discharge -10 to +60 C; thickness "5,4 MAX". The minimum capacity is blank. The table still repeats 5.2 Wh. No certificate and no NTC value appear. (2) **The CellPac LITE handbook Rev 2.2:** LPP 523450 S = 1,000 mAh (VKB 56457 201 012); LPP 503759 8HH = 1,400 mAh. (3) **Arithmetic:** the script re-run gives R_ILIM 750 ohm, Iin 0.422 to 0.525 A and 0.873 A at 3.0 V. The budget re-runs at 950 and 1,000 mAh. Citations are corrected in ADR-0013 and power-architecture §0. REQ-072's limits re-check against the 2.0 A trip on the controlling sheet | Varta's written confirmation of capacity, minimum capacity, charge limit, certificates and the NTC's R-T table. Note that B 3380 rests on the sibling's sheet. Owners: FU-01, FU-13, compliance-engineer (REQ-408). Gates: before any purchase of the cell, and the R-T table before RT1 is frozen at EVT schematic freeze. R3a-F09 and R3a-F10 |
| R3-F02 discharge temperature | **Closed** | (1) Rules T1 to T7 (power-architecture §4a) match firmware §12.2 to §12.7 and ADR-0013. (2) SYS_MIN is set to 3.0 V, the bottom of the 3.0 to 3.7 V range in the owners' extract of REG03 (not re-opened here), so the monitor covers down to the 3.2 V stop and the 3.3 V boot refusal. (3) Standby sampling every 60 s is budgeted (+19 uA, script §13; P1 is still 156 days before R3a-F01). (4) The boot stage and recovery image run the same guard. (5) Fault cases at 3.3 V and in recovery: FI-1 to FI-8 and FD-1 to FD-12. (6) X-06 now has three reopening conditions | Bench proof at EVT (FU-06). REGN current and conversion time, and the REG10 evidence (R3a-F04). The case where the MCU cannot run is a recorded residual; Matthew can ask for the cut-off (§9 item 16) |
| R3-F03 5 V on the header with the device off | **Closed for the off state; replaced by R3a-F01** | (1) SN74CB3Q3245 datasheet, opened by this board: Ioff 1 uA at VCC = 0 and VO 0 to 5.5 V (§4.5 p.5); "isolation during power off" and "OE must be tied to VCC through a pullup resistor" (§2 p.1). (2) ADR-0006 adds the off-state tests, and O-9 is restated as O-9a and O-9b. The device-off hazard is removed | R3a-F01 (Major) and R3a-F03. O-9a and O-9b (Matthew). Board area (FU-04) |
| R3-F04 REQ-321 analysis | **Closed** | (1) Script §10 re-run: 1,879 mA with IR in the arbiter, at the worst trips and 3.0 V. (2) This board's re-base reproduces the architect's figures: 1,924 mA (U585 and 256 mW backlight), 1,594 mA with rule (c), and rule (d) at 1,687 mA (1,868 mA at 80% efficiency). (3) REQ-321 in 1.0.3 states rules that firmware can enforce from switch states. IR is in the arbiter in ADR-0013, ADR-0014 and firmware §7.4 | rf-plan §10.1 IR cells (FU-03). Efficiency curves (FU-13). R3a-F04 and R3a-F11 |
| R3-F05 measurement route | **Closed into Matthew's decisions and conditions** | (1) WP-014 §13 gives interim ruling A, with conditions VN-1 to VN-8 and question 5 added to the ISED letter. (2) The FU-03 split is sequenced behind its rulings (plan §3a, WP-031 row), and the plan no longer lets FU-03 start before its rulings. (3) PR-002 Parts D and E are priced: Part D at CAD 653.56 to 1,188.56, with only the LCR meter verified; B-T0 is CAD 1,991 to 3,603 landed against the CAD 2,500 envelope. This board re-summed these. (4) ADR-0015 relabels its acceptance; rf-plan M1, M4 and M12 are split and M18 added. (5) The freeze no longer needs a VNA: Zone A is 15 mm and the X-12 rule covers a missing Tier 0 result | A0 written (FU-08, by about 2026-12-14). The reader's FCC ID and IC number (RF-R11). V1b on the purchase day. Matthew: Part D, O-14 and Part E. **R3a-F02 must be fixed, or the G2 condition blocks Part D.** R3a-F12 |
| R3-F06 V1b | **Closed into Matthew's decision (§9 item 9)** | (1) WP-014 §12 second entry, committed in 9c82f85. (2) **Justice Laws, Radiocommunication Act page, opened by this board:** current to 2026-11-12; 18 regulations in force and 2 repealed; no title mentions s.5.01 or s.4(5); s.4(4) appears only in the repealed SOR/2015-36. This matches compliance-engineer's reading. (3) **Gazette Part II 2026 index, opened by this board:** newest issue 2026-11-18; no 2026-12-02 issue listed yet | Matthew accepts the residuals: no ISED orders list found, and the 2026-12-02 issue not yet listed. A full re-run on each RF purchase day. plan.md still says "Not met" (R3a-F05) |

### D2. REV-003 Minors and Notes

| Finding | Status at HEAD | Remaining (owner, gate) |
|---|---|---|
| R3-F07 EN_ILIM, OTG | Fixed in the design: power §4a I1 to I5, firmware §12.2 I-1 to I-8, OTG pin tied to GND, wording corrected | Values aligned in firmware (X-41, FU-05; R3a-F04). OTG tie and pull-downs in the schematic (FU-02, freeze) |
| R3-F08 I/O count | Fixed: 113 I/O, ZIT6 (LDO) chosen, 104 used and 9 spare, ADR-0003 at 9.05 uA | The R3a-F01 fix route (i) may use one more pin |
| R3-F09 BOM against the design | Fixed: lines 7, 15, 21, 24, 28, 35, 38 and 44 aligned; lines 45 to 52 cost the additions. Recomputed: 52 lines, CAD 244.65 a unit, CAD 539.89 one-off, 35.9% verified, CAD 156.91 of estimate lines | 80% coverage (condition, §9 item 2). R3a-F09. Line 13 (R3a-F16) |
| R3-F10 WB55 still described | Partly fixed: PR-002 A1 changed. The script still models the WB55; the architect's re-base reproduces (P2 9.19 h worst, 12.10 h typical; P1 152 days) | Re-run the script on the U585, with R3a-F01 included (FU-01, freeze) |
| R3-F11 TPU | Fixed: REQ-352 in 1.0.3 | Matrix criterion (R3a-F07); print coupon (FU-10) |
| R3-F12 iButton | Fixed electrically (part-selection §8.5: divider keeps the sense pin at 2.96 to 3.25 V with VDD at 0) | Contact geometry (FU-10, before EVT enclosure prints). Pin type of the comparator input (FU-13) |
| R3-F13 shielded-enclosure state | Fixed in the design and dormant: firmware §7.3, ADR-0014 decision 5, Table 8.4a A14 | Mechanism (FU-02, FU-03); security review (FU-09); ruling B (FU-08); names (R3a-F05) |
| R3-F14 Monocypher | Closed: licence register row L-11 | — |
| R3-F15 STATUS, O-2, D-09 | Fixed in 08d85bc: the "Waiting on Matthew" list matches architecture §9 | Matthew's O-2 answer and D-09 confirmation at sign-off |
| R3-F16 entry criteria | Partly fixed | BOM 80% and WP-014 part 2 as conditions (§9 item 2 with R3a-F02); matrix (R3a-F07); risks (R3a-F06) |
| R3-F17 ADR form | "Reversible" lines are in the 12 revised ADRs | Template field (lead session); ADR-0008, 0011, 0016 and 0017 when next touched |
| R3-F18 to F24 | Listed for Matthew, recorded or applied as architecture §12.4 states; checked | As architecture §12.4 states |

### D3. G2 entry criteria at HEAD

| Criterion | Status | Recommendation |
|---|---|---|
| ADRs for AA-1 to AA-5 and the module regulatory domain | Met (Proposed) | Sign as in the Summary; ADR-0006 after REV-003b |
| Block diagram and parts with a second source or a recorded reason | Met with residuals (cell confirmation, display, MCU stock) | As recorded |
| BOM at least 80% verified | Not met (35.9%) | Condition before the EVT purchase request (§9 item 2) |
| REV-002 F36 to F46 | Met; F46 met by 08d85bc apart from Matthew's answers | At sign-off |
| STATUS.md updated | Met (08d85bc) | — |
| V1b logged | Done with residuals | Matthew accepts (§9 item 9) |
| risks.md reviewed | Reviewed at 5002d8e; the REV-003 round's rows not applied | R3a-F06 before sign-off |
| WP-014 part 2 | Not delivered; interim ruling A only | Condition, with the trigger reworded (R3a-F02) |
| WP-012 skeleton | Met at 1.0.2 | R3a-F07 for 1.0.3 |
| Matthew's sign-off | Pending | After REV-003b |

## Checks run by this board (2026-12-02)

- `python3 -I tools/power_budget.py`: output saved to `/tmp/rev003a/power_budget_out.txt`. The figures quoted in power-budget.md and architecture §3.3 match:
  - 0.873 A ILIM ceiling;
  - charge time 2.43 and 3.07 h;
  - P1 156 and 196 days;
  - P2 10.1 and 13.3 h;
  - peak 1,879 and 1,549 mA;
  - ship mode 65% and 53%;
  - TS hot stop 25.1% (58.4 C nominal, 59.2 C worst); cold saturation -6.5 C.
- BOM roll-up recomputed from `bom/t1-should-cost.csv` by an inline script:
  - 52 lines; CAD 244.65 per unit at 5 units, CAD 539.89 one-off.
  - CAD 87.74 verified (35.9%), CAD 156.91 not verified.
  - Sensitivity CAD 197.58 to 323.11 (the documents round it to 197.60 to 323.10); 5-unit build CAD 1,223.25.
  - The one-off column equals quantity times price except lines 14, 38 and 39, which are whole-run costs, as intended.
- `/tmp/rev003a/scripts/rebase.py` (throwaway; loads the script's inputs):
  - Architect's re-base reproduced: P2 9.19, 12.10, 7.36, 7.96 and 6.55 h; P1 152 days.
  - Corners at 3.0 V: NFC 1,924 mA, 125 kHz 1,770 mA, IR 1,624 mA, Sub-GHz 1,445 mA; with rule (c), NFC 1,594 mA. Rule (d): 1,687 mA, and 1,868 mA at 80% efficiency.
  - ILIM ceiling against VBUS (R3a-F10); P1 with the isolation switches' supply current (R3a-F01).
- Requirements counter on 1.0.3: 232 IDs, no duplicates; T1, T2 and T3 Musts 121, 151 and 157; 73 with [A], 42 of them Musts; Table 8.4a has 14 rows. These match 1.0.3's stated counts.
- Verification matrix: 232 rows; 24 need a radio field and 14 are conducted only, matching architecture §12.3. The rows in R3a-F07 were read.
- `grep` across the power files for the isolation switch and its supply current (no match), and across `docs/` and `bom/` for withdrawn figures (R3a-F16).
- Not re-run, because their files are unchanged since REV-003: firmware host tests, `ui_budget.py` and `nav_check.py`, the enclosure CAD.

## Sources opened by this board (2026-12-02)

| Source | Used for |
|---|---|
| Varta sheet for 56457 201 016 and 201 020, https://texim-europe.com/getfile.ashx?id=136639 | R3-F01 closure; R3a-F06 |
| Varta CellPac LITE handbook Rev 2.2, https://texim-europe.com/getfile.ashx?id=125639 | R3-F01 closure |
| TI SN74CB3Q3245 datasheet, https://ti.com/lit/gpn/sn74cb3q3245 (§2 p.1; §4.1 and §4.2 p.4; §4.3 and §4.5 p.5: ICC, Ioff, IOZ) | R3-F03 closure; R3a-F01 |
| TI SN74CB3T3245 product page, https://www.ti.com/product/SN74CB3T3245 (ICC 40 uA maximum, Ioff, 5 V-tolerant powered up or down, level shifting, Active) | R3a-F01 option (ii) |
| ST STM32U575ZI product page, https://www.st.com/en/microcontrollers-microprocessors/stm32u575zi.html | R3a-F08 |
| Justice Laws, Radiocommunication Act, https://laws-lois.justice.gc.ca/eng/acts/R-2/ | R3-F06 closure |
| Canada Gazette Part II 2026 index, https://gazette.gc.ca/rp-pr/p2/2026/index-eng.html | R3-F06 closure |

All were read through a fetch tool that returns extracts, not page images.

## Not checked

1. **ERC, DRC and KiCad output.** No schematic or layout exists, so there was nothing to run.
2. **check-runner and datasheet-researcher were not spawned.** This run has no tool for spawning agents, so the checks were run directly, on scratch files outside the repository.
3. **Datasheets this board did not open:**
   - BQ25896: REG03 range, REG10, BATFET_DLY, the behaviour below SYS_MIN. The owners' extracts were used.
   - STM32U585 DS13086 Table 31: the 120 mA total in R3a-F03 is as read by electrical-lead.
   - STM32U575 datasheet: only the product page was read.
   - RM0456 (watchdog in Stop 2).
   - TPS259470A OVLO tolerance.
   - TPS63802 and TPS61023 efficiency curves.
   - ST25R3916B.
   - The USB Type-C specification.
   - SN74CB3T3245 datasheet: only the product page was read, so its package and area are unchecked.
4. **The legal soundness of interim ruling A and of A0.** These belong to compliance-engineer. This board checked their internal consistency and the V1b evidence only.
5. **Prices.** Not re-fetched, apart from the pages named above. No GBP to CAD rate was read (R3a-F09).
6. **Files that changed only through other owners' earlier commits** were not reviewed again: `docs/security/`, `docs/ui/`, `docs/navi/`, `design/` and `mechanical/`.
7. **This review is not Matthew's sign-off.**

## Compliance sign-off

Added by compliance-engineer.
