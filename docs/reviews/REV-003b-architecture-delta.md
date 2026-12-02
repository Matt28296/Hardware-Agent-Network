# REV-003b: delta check of the REV-003a fixes (G2), commits 048e657..afbc586

- Reviewer: design-review-board
- Date: 2026-12-02
- Requested by: chief-architect (lead session), WP-043.
- Inputs reviewed: the files changed in `git diff 048e657..afbc586` (23 files; commits 7053608, 92bf496 and afbc586), limited to the six checks in WP-043. Material outside that diff was not re-reviewed; where this board tripped over something, it is a Note.
- Verdict: **PASS WITH ACTIONS** (0 Blocker, 0 Major, 3 Minor, 3 Notes).
  - **R3a-F01 is closed.** Route 1 puts the two SN74CB3Q3245 parts on a gated 3V3_ISO rail. The switches are isolated in every state this board walked through (Detail D1). The script re-run gives P1 141.5 days worst case against REQ-305's 14 days, and P2 9.07 to 9.13 h (8.60 h if the rail is on all the time) against 8 h.
  - The fix round's other closures hold, with residual text listed in R3b-F05.
  - Three Minors remain. All three are document or firmware-constant corrections, not redesigns:
    - R3b-F01: ADR-0006 revision 3 drops or weakens three of electrical-lead's tests and misstates route 2.
    - R3b-F02: the firmware and power work that route 1 creates has no work package. Missing it would bring R3a-F01 straight back.
    - R3b-F03: the 960 mA ICHG cap cannot meet the accuracy condition the power budget itself sets. This board read the BQ25896 accuracy that the fix round had left unread.

Severity scale (as in REV-001 to REV-003a):
- **Blocker:** the gate cannot pass even with actions.
- **Major:** fix before the architecture is baselined (before Matthew signs the affected ADRs).
- **Minor:** fix before the gate named in the action.
- **Note:** advice.

## Summary

1. **R3a-F01 (Major): closed.**
   - Route 1 is the same in part-selection §8.4 to §8.6, the block diagram, t1-buses §4, §5 and §7, BOM lines 45 and 53, ADR-0006 revision 3, X-46, architecture §3.2 and §9 item 4, and requirements O-9b.
   - Isolation holds:
     - with the MCU unpowered;
     - at first power-up;
     - in boot;
     - in standby;
     - in ship mode;
     - through reset and brown-out.
   - The standby case depends on one firmware rule (R3b-F02).
   - The new slot-detect P-FET sense works as described.
   - `tools/power_budget.py` reproduces every P1 and P2 figure quoted.
2. **R3a-F02: closed.** Architecture §9 item 2 and STATUS no longer hold up PR-002 Parts D and E. plan.md still has stale text about the rewording (R3b-F05).
3. **R3a-F05, F06 and F08: closed**, with stale details listed in R3b-F05.
   - plan.md matches architecture §9 and §12.1.
   - R-38 to R-44 are in the register, and R-04, R-26 and R-29 are corrected.
   - PR-002 line A1 is the radio-free NUCLEO-U575ZI-Q. The firmware architecture §4.3 spike needs nothing that the U575 lacks.
4. **R3a-F09 and ADR-0019: closed.**
   - The CSV re-sums to CAD 267.58 a unit and CAD 568.35 one-off, and `bom/rollup_r3a.py` reproduces both.
   - **ADR-0019 is the ADR that REQ-010 asks for.** It records the overrun, its cause, the options, a decision, Matthew as decider and a re-decision trigger.
   - The figure breaks the BOM file's own counting rule. Under that rule it is CAD 273.11. Either way the trigger is crossed, and the decision does not change (R3b-F04).
5. **R3a-F10, F13 and F15: closed**, with one exception.
   - F13 (connector fallback) and F15 (comparator powered from REGN) are fixed as stated.
   - F10's open item, the ICHG accuracy, is now read. It shows that the 960 mA cap is not enough (R3b-F03).
6. **Architecture §12.5 closure table: matches the files**, except where R3b-F03 and R3b-F05 qualify it (Detail D6).

### Can Matthew sign ADR-0003 to ADR-0019?

**Yes. No Blocker or Major is open against any of them.** Two ADRs need text corrections in the sign-off pack. These are edits that this board does not need to see again:
- **ADR-0006 revision 3:** copy the test list across from part-selection §8.6 and correct the route 2 row (R3b-F01).
- **ADR-0013 revision 3:** set the ICHG cap to 896 mA, and correct the 0.873 A figure in architecture §3.3 (R3b-F03).

ADR-0019 goes with O-13. Matthew can sign it at G2 if he answers O-13 then, or with O-13 at the EVT purchase request; G2 does not need it.

### What Matthew must decide at G2 (architecture §9)

1. **Item 1:** sign ADR-0003 to ADR-0018, including ADR-0006 revision 3 and ADR-0013 revision 3 as corrected in the pack. ADR-0019 is optional at G2.
2. **Item 2:** make the two unmet entry criteria into conditions:
   - BOM verified to 80%, before the EVT purchase request;
   - WP-014 part 2, before PR-002 Part B, before FU-03 part 2 and before the first conducted RF test. Parts D and E keep their own gates.
3. **Item 8:** accept readings C-01 and C-02.
4. **Item 9:** accept V1b's residuals.
5. **Item 14:** accept RU-1 to RU-10.
6. **Answer O-2 and confirm D-09.**
7. **Optional at G2** (defaults hold until EVT schematic freeze):
   - O-9b (item 4). This board finds route 1 sound: +CAD 3.98 a unit, two pins, about 72 mm2, P1 141.5 days.
   - O-13 with ADR-0019 (item 6).
   - O-9a, O-12, O-14, X-06.
8. **Time-critical but not G2:**
   - PR-002 Parts A and D, by about 2026-12-16. The last workable date for Part D is 2027-01-08.
   - The ISED letter (O-5).

## Findings

| ID | Severity | Location | Finding | Evidence | Recommended fix |
|---|---|---|---|---|---|
| R3b-F01 | Minor | ADR-0006 revision 3: Options table (route 2 row) and Consequences "Tests" 3, 6, 7; part-selection §8.6 "ADR-0006 addendum" | **ADR-0006 revision 3 does not carry electrical-lead's route 1 tests, and it misstates route 2.** Matthew signs the ADR, and test-engineer (FU-06) works from it.<br>(a) **Test 3** drops the condition "HDR_ISO_EN held high by a test jumper". With the 100 kohm pull-down, the switches stay unpowered for the whole ramp, so the test as written passes trivially. It never exercises the case that route 1 relies on at power-up: OE tied to VCC through the pull-up while VCC rises.<br>(b) **Test 8 is missing.** In §8.6 it is the only test of the new slot-detect sense: a ground strap on DET wakes Stop 2; with no chip the current is below 0.2 uA; and with 5 V on DET in ship mode, 3V3_MAIN stays at 0 V because the Schottky blocks it.<br>(c) **Test 6** has a different pass criterion from §8.6. The ADR says "no current into 3V3_MAIN beyond the Ioff budget"; §8.6 says "no current from the MCU pins above 1 uA and no change in VDD". **Test 7** has no pass figure; §8.6 gives "differs by at most 2 uA (route 1 budget: 1.2 uA)".<br>(d) The route 2 row claims "slot DETECT can stay on a channel". That contradicts part-selection §8.4a and power-budget §10 row 2b: in Stop 2 a live channel needs OE low, which costs +33 uA and gives 86.7 days. | ADR-0006 Consequences, tests 3, 6 and 7.<br>part-selection §8.6, tests 3, 6, 7 and 8.<br>part-selection §8.4a: "Slot DETECT in both routes is the P-FET sense of section 8.4", and the row "Slot DETECT wake from standby".<br>power-budget §10 row 2b; script §15 row 2b (113 uA, 86.7 d).<br>SN74CB3Q3245 §2 p.1: OE "tied to VCC through a pullup resistor" for high impedance during power-up and power-down (opened by REV-003a). | chief-architect copies §8.6 tests 1 to 8 into ADR-0006 word for word, with their pass figures. He also corrects the route 2 cell: DETECT uses the P-FET sense in both routes. Due: **before the G2 sign-off pack goes to Matthew.** No re-review needed. |
| R3b-F02 | Minor | architecture §11 FU-05, FU-01, FU-02 and FU-06; ADR-0006 Consequences ("Firmware"); `docs/firmware/architecture.md`; part-selection §11 item 13(a); power-budget §10 (route 1 bullet) | **Route 1 creates firmware and power work that no work package owns.** If the work is missed, R3a-F01 comes back.<br>(a) ADR-0006 revision 3 makes firmware switch 3V3_ISO on and off in sequence, open the switches and turn 3V3_ISO off **before Stop 2**, and park the 15 MCU-side pins while 3V3_ISO is off.<br>(b) In Stop 2 an STM32 output keeps its state [A: RM0456 not opened]. So the 100 kohm pull-down on HDR_ISO_EN does nothing if firmware enters Stop 2 with the enable still driven high. The switches then draw 2 to 4 mA, which is route 0 again: P1 11.5 or 6.0 days, a fail.<br>(c) FU-05 (WP-033) lists none of this work. The firmware architecture never mentions HDR_BUS_OE, HDR_ISO_EN, 3V3_ISO or the isolation switches.<br>(d) FU-01 lacks two items:<br>- choosing the 3V3_ISO load switch (part-selection §11 item 13(a): reverse blocking, output discharge, off-state leakage of about 1 uA or less);<br>- the "power-engineer confirms this sense" step that ADR-0006 asks for. power-budget §10 still proposes a divider or the mechanical switch for DETECT instead of the P-FET sense.<br>(e) FU-02 lacks a pin-choice rule for HDR_ISO_EN and HDR_BUS_OE. They must not use the debug pins, which have pulls at reset (PA13, PA14, PA15, PB4 [A]), or any pin the ROM bootloader drives (AN2606 [A]). Either one could defeat the default states. | ADR-0006 Consequences: "open them and switch 3V3_ISO off before Stop 2"; "Park the MCU-side header and slot pins".<br>architecture §11 FU-01, FU-02, FU-05 and FU-06 rows (no 3V3_ISO item).<br>`grep` for HDR_BUS_OE, HDR_ISO_EN, 3V3_ISO and "isolation" in `docs/firmware/architecture.md`: no match.<br>power-budget §10 bullet "Route 1 conditions" ("route DETECT around the switch through a divider ... or use the mechanical slot switch").<br>script §15 row 0 (11.5 / 6.0 d). | chief-architect adds these items to the work packages:<br>- **FU-05:** the 3V3_ISO and OE sequence; a Stop 2 entry rule that releases OE and drives HDR_ISO_EN low on every entry path, with a host test; pin parking.<br>- **FU-01:** pick the load switch; confirm the P-FET sense and rewrite the power-budget §10 route 1 text.<br>- **FU-02:** the pin-choice rule.<br>- **FU-06:** run ADR-0006 test 7 after every Stop 2 entry path (sleep timer, low battery, user off).<br>Due: added to §11 **before the G2 sign-off pack**. The work is done by FU-05 before power-management or Stop 2 code is written, and by FU-01 and FU-02 before EVT schematic freeze. |
| R3b-F03 | Minor | ADR-0013 revision 3 Decision ("Charger"); power-budget §12 bullets 2 and 3; firmware architecture §12.2 invariant I-2; architecture §3.3 hazard table row 2 | **The REQ-314 bound with firmware running rests on a 960 mA ICHG cap that the charger's accuracy does not support. The watchdog-reset basis is also in doubt.**<br>(a) power-budget §12 says the 960 mA cap holds "only if the charger's ICHG accuracy is within about +4.2%", and the fix round did not read the accuracy. The datasheet gives ±5% at ICHG 1,792 mA and ±10% at 256 mA, with no row at 960 mA. At +5%, 960 mA is 1,008 mA, above the cell's 1,000 mA maximum. Firmware I-2 sets ICHG_CAP = floor(1,000 / 64) x 64 = 960 mA, with no accuracy term. **896 mA (code 14)** is the largest step that holds: 941 mA at +5% and 986 mA at +10%.<br>(b) The exposure is narrow. At VBUS up to 5.25 V the ILIM ceiling gives at most 0.873 A, and IINLIM at 500 mA (X-41) gives 0.831 A. The cap matters only for an out-of-spec source above about 6.0 V. Even there, IINLIM at 500 mA gives 6.3 x 0.5 x 0.95 / 3.0 = 0.998 A, so the margin is zero.<br>(c) power-budget §12 says SYS_MIN returns to its 3.5 V default after a charger watchdog reset (DS §9.3.1). This board's extract of §9.3.1 agrees. Its extract of the REG03 register table lists SYS_MIN as reset "by REG_RST" only. If SYS_MIN survives, a hung MCU leaves the 3.0 V floor in place while ICHG returns to 2,048 mA. The bound is then IINLIM, which survives the reset: 0.998 A at 6.3 V.<br>(d) Architecture §3.3 still gives "worst case 0.873 A". ADR-0013 and power-budget §12 now say 0.898 A at the OVLO. | BQ25896 datasheet, https://www.ti.com/lit/ds/symlink/bq25896.pdf (opened 2026-12-02 through a summarising fetch):<br>- §8.5 I(CHG_REG_ACC): VBAT 3.1 V or 3.8 V, TJ -40 to 85 C: "ICHG = 256 mA: -10% to +10%"; "ICHG = 1792 mA: -5% to +5%".<br>- §9.3.1: "all registers are reset to default values except IINLIM, VINDPM, VINDPM_OS, BATFET_RST_EN, BATFET_DLY, and BATFET_DIS bits".<br>- §9.4 REG03 SYS_MIN[2:0]: reset "by REG_RST" only (extract).<br>Firmware architecture line 576 (I-2) and line 736 (960 mA, code 15).<br>power-budget §12; script §17 (re-run: 0.748 to 1.048 A table reproduced).<br>This board's arithmetic in this row. | - firmware-engineer sets ICHG_CAP with an accuracy term, so 896 mA or lower.<br>- chief-architect writes 896 mA into ADR-0013 and §3.3 and replaces 0.873 A with 0.898 A in §3.3.<br>- power-engineer settles REG03's watchdog behaviour from the PDF itself (FU-13). If SYS_MIN survives the reset, he takes his own option of an OVLO at about 5.7 V, or states another hardware bound.<br>Due: ADR-0013 and §3.3 text before the G2 sign-off pack; the constant before `charger_guard` or its host tests are written (FU-05); OVLO at EVT schematic freeze (FU-01). |
| R3b-F04 | Note | `bom/t1-should-cost.csv` lines 23 and 53; `bom/t1-should-cost.md` "Comparison with the T1 range"; ADR-0019 Context; requirements O-13; architecture §3.2 | **The BOM figure breaks the BOM file's own counting rule, and the cell price on the page has moved.**<br>(a) The file states the rule: "qty-10 price when 5 x qty per unit is 10 or more, otherwise qty-1 price". Line 23 instead uses the Farnell 5+ tier (CAD 38.79, not 44.12), and line 53 uses its qty-10 price (0.40, not 0.60). The CSV note on line 23 discloses the first deviation; the .md file and ADR-0019 do not. **Under the stated rule the unit BOM is CAD 273.11 (9.11 over the trigger), not 267.58.** Option (ii) becomes CAD 268.93, also over the trigger, where the file says 0.40 under. The CPC route stays under the trigger at CAD 251.49 to 252.74.<br>(b) This board read the il.farnell page on 2026-12-02 and saw US$ 32.039 (1+), 28.153 (5+) and 25.112 (10+). These are 3.5 to 3.6% above the CSV's prices. At AS-04 the 5+ tier is CAD 40.16, giving a BOM of CAD 268.95. The page also shows "Available to Order", a 28-week lead, "Non-Cancellable / Non-Returnable" and "Hazardous Item".<br>(c) The CPC page confirms GBP 12.50 (1+) and 12.15 (3+) ex VAT, with 2 in stock. It says nothing about delivery to Canada. It does say "certified according to IEC62133 ed. 2 and UN38.3". That is a distributor's claim, not a certificate (REQ-408, R-04).<br>None of this changes the O-13 or ADR-0019 recommendation: the trigger is crossed on every basis, and the CPC route is under it on every basis. | This board's re-sum of the CSV: per-unit column at qty-1 on 40 lines, qty-10 on 12, and line 23 at neither.<br>`bom/t1-should-cost.md` line 30.<br>Requirements §9.1 "Unit BOM" definition (parts per unit at a 5-board run), which supports pricing at the tier actually bought.<br>https://il.farnell.com/varta/56457-201-016/rechargeable-batt-1ah-3-7v-li/dp/4062501 and https://cpc.farnell.com/varta/56457-201-016/rechargeable-batt-1ah-3-7v-li/dp/BT07248 (both opened 2026-12-02). | electrical-lead (WP-025) chooses one basis:<br>- either amends the rule to "the price tier a 5-unit build buys" and applies it to every line;<br>- or prices lines 23 and 53 by the stated rule.<br>The cell is re-read from its page at the EVT purchase request. ADR-0019 and O-13 state the basis. Due: before O-13 is decided. |
| R3b-F05 | Note | Various | **Stale figures and wording left by the round**, each with an owner:<br>- requirements O-13 option (c) still says "O-9b (ii) -3.58"; it is -3.98 (chief-architect).<br>- O-9b (i) gives no P2 cost. §9 item 4 and part-selection §8.6 give it: 8.60 h worst case if 3V3_ISO is on all the time (chief-architect).<br>- Architecture §3.3, row "5 V on a header pin ... with the device off", does not mention standby or 3V3_ISO (chief-architect).<br>- part-selection §8.4 option 2 row still says "CAD 241.07 ... instead of 244.65" (electrical-lead).<br>- power-budget §10 and script §5 and §15 model the OE pull-up as 10 kohm to 3V3_MAIN, held high in Stop 2. The design is 100 kohm to 3V3_ISO, open drain. The P2 on-state term (330 uA against 33 uA) is therefore conservative. §3 still budgets a 1 Mohm slot-switch pull-up rather than the P-FET sense (power-engineer, FU-01).<br>- plan.md's G2 table, "Matthew at G2" item 2 and critical-path item 3 still say WP-014 part 2 becomes a condition "once" or "only after" its trigger is reworded under R3a-F02. It was reworded in 7053608. "Matthew at G2" item 1 omits ADR-0019, which §9 item 1 ties to item 6 (program-manager).<br>- R-42 says "9 spare MCU pins, 7 if ..."; it is now 8 and 6 (program-manager).<br>- Architecture §11 FU-06 still says "Needed before: EVT gate", although R3a-F07 and §12.5 put the matrix update before the first Proto-A power bring-up (chief-architect).<br>- PR-002 line A1 still lists the ST-LINK variant, the user USB port and the microSD socket as ASSUMPTIONS. `docs/research/2026-12-02-nucleo-u575zi-q.md` answers all three: STLINK-V3E; CN15 Type-C full-speed device on PA11 and PA12; no microSD socket found, with SDMMC1 on CN8. Spike step 3 (a FAT card) therefore needs a microSD breakout, which line A9 does not list. Line B1 still says "fits the Nucleo-WB55RG's Arduino headers" (program-manager).<br>- Architecture §12.2 still lists the revision 2 inputs (chief-architect). | `grep` and reading of the files named | Owners as listed. Due: before the G2 sign-off pack (requirements, architecture and plan items); before PR-002 Part A goes to Matthew (PR-002 items); FU-01 for the power-budget text. |
| R3b-F06 | Note | part-selection §8.4 "Slot DETECT"; block-diagram §4; t1-buses §4 row 14; REQ-213, REQ-220 | **The slot-detect sense works only with chips that strap DET to GND.**<br>(a) The P-FET sense was checked. With VDD at 0, 5 V reaches only the gate, and the Schottky blocks it. With VDD up, 5 V gives Vgs = +1.7 V, so the FET stays off. With no chip it draws 0 uA; with a chip seated, about 2.9 uA.<br>(b) The sense can see only a chip that pulls DET low. REQ-220's first chips are NFC only, and no file says that they carry a strap. Without a strap, insertion wake (REQ-213, a Could) depends on the optional mechanical slot switch, which has no BOM line.<br>(c) SLOT_DETECT is an EXTI input held only by 2.2 Mohm to GND, so it may pick up noise and cause false wakes. rf-plan M14 asks for at most one false wake an hour [A]. | part-selection §8.4 "Slot DETECT"; rf-plan §7 and M14; requirements REQ-213, REQ-220. | mechanical-engineer and industrial-designer (FU-10) add a DET-to-GND strap to the chip design, or Matthew accepts REQ-213 as unmet for chips without one. electrical-lead adds a small filter capacitor footprint on SLOT_DETECT (FU-02). Due: EVT schematic freeze. |

## Actions

| Action | Findings | Owner | Due |
|---|---|---|---|
| Copy part-selection §8.6 tests 1 to 8 into ADR-0006 with their pass figures; correct the route 2 DETECT cell | R3b-F01 | chief-architect | Before the G2 sign-off pack |
| Add the 3V3_ISO work to FU-05, FU-01, FU-02 and FU-06 (sequence, Stop 2 entry rule and host test, pin parking, load switch, sense confirmation, pin-choice rule, test 7 on every Stop 2 path) | R3b-F02 | chief-architect (scope); firmware-engineer, power-engineer, electrical-lead, test-engineer (work) | Scope before the G2 sign-off pack; work as in the finding |
| ICHG cap of 896 mA or lower with an accuracy term; correct ADR-0013 and §3.3; settle REG03's watchdog reset; OVLO about 5.7 V if SYS_MIN survives | R3b-F03 | firmware-engineer; chief-architect; power-engineer (FU-01, FU-13) | ADR text before the G2 sign-off pack; code before `charger_guard`; OVLO at EVT schematic freeze |
| One pricing basis for the BOM; re-read the cell at the EVT purchase request | R3b-F04 | electrical-lead (WP-025) | Before O-13 is decided |
| Stale text | R3b-F05 | as listed | as listed |
| DET strap in the chip design; SLOT_DETECT filter footprint | R3b-F06 | mechanical-engineer, industrial-designer, electrical-lead | EVT schematic freeze |
| REV-003a actions still open: R3a-F03, F04, F07, F11, F12, F14, and F16 for owners other than power-engineer | R3a-F03 to F16 | as in architecture §12.5 | as in architecture §12.5 |

## Detail

### D1. R3a-F01: route 1 checked

**Consistency.** These files all describe the same circuit:
- part-selection §8.4, §8.4a and §8.6;
- block-diagram §1, §2 and §4;
- t1-buses §2, §4, §5 and §7;
- BOM lines 39, 45, 51 and 53;
- ADR-0006 revision 3;
- X-46;
- architecture §1, §3.1, §3.2 and §9 item 4;
- requirements O-9b.

The circuit they describe:
- 2 x SN74CB3Q3245RGYR, with VCC on 3V3_ISO;
- 3V3_ISO from a load switch fed by 3V3_MAIN, with its enable HDR_ISO_EN pulled down by 100 kohm;
- OE pulled up to 3V3_ISO by 100 kohm and driven open-drain;
- 15 of the 16 channels used (13 header pins, SDA, SCL);
- DET routed around the switches through a P-FET sense;
- 105 of 113 MCU pins used, 8 spare;
- no new EXTI line.

The exceptions are R3b-F01 (ADR tests) and R3b-F05.

**Isolation in every state.**

| State | Switch VCC (3V3_ISO) | OE | Can 5 V on the header reach the MCU pin? | Holds? |
|---|---|---|---|---|
| Ship mode, flat or disconnected cell (VDD 0) | 0: fed from 3V3_MAIN, which is 0 | 0 V | No. Ioff is at most 1 uA at VCC = 0 and VO 0 to 5.5 V (SN74CB3Q3245 §4.5 p.5, opened by REV-003a). DET reaches only the P-FET gate, and the Schottky blocks back-feed | Yes. ADR tests 1 and 2 |
| First power-up, 3V3_MAIN ramping | 0: the MCU is in reset, its pins are high-impedance, and the enable is pulled down | follows VCC | No | Yes. The worst case, with the enable forced high, is covered by TI's condition of OE tied to VCC through a pull-up (§2 p.1). Only §8.6 test 3 exercises it; the ADR's test does not (R3b-F01) |
| Boot, before firmware enables the switches; MCU powered | 0 | 0 V | No. Both sides can be above 0 with VCC at 0, a case no datasheet row covers. Pins parked; ADR test 6 | Yes, on test 6 |
| Header tool running | 3.3 V | low, driven open-drain | Yes. DS13086 Table 30 allows min(VDD + 4.0, 6.0) V with VDD up, and the 330 ohm limits current to 13 to 14 mA | Yes. ADR test 4 |
| Stop 2 standby | 0, **only if firmware drives the enable low before entry** | 0 V | No | Yes, given the firmware rule (R3b-F02); ADR test 7 measures it |
| Reset, brown-out, watchdog reset | collapses: the pins go high-impedance and the enable falls to its pull-down | released, pulled to VCC | No. The channels open once OE is released. The MCU limit is at least 5.0 V while VDD is at least 1.0 V | Yes [A: BOR threshold near 1.7 V, not re-read] |
| Uncontrolled power loss with the header in use | decays, with OE tied to it | follows VCC | No damaging window: the channels open before VDD falls below 1.0 V | Yes, on TI's power-down condition (§2 p.1) |

The MCU drives OE open-drain, so it never drives an unpowered switch's input. The OE pull-up goes to 3V3_ISO, so it takes no current with the rail off. Both answer R3a-F01(f).

**P1 and P2.** From the re-run of `tools/power_budget.py`, section 15 (output: `/tmp/rev003b/power_budget_out.txt`). Margin x1.2; worst cell 722 mAh; self-discharge equivalent 30 uA.

| Route | P1 worst / fresh (days) | P2 worst-cell (h), typ / max | REQ-305 (14 d, 8 h) |
|---|---|---|---|
| No switches (reference) | 142.3 / 179.2 | 9.19 | Pass |
| As designed in revision 2 (3V3_MAIN) | 11.5 typ, 6.0 max / 15.1, 7.9 | 8.91 / 8.65 | **P1 fails**: REV-003a's 11.6 and 6.0 reproduce |
| **Route 1, 3V3_ISO on 20% of the time** | **141.5 / 178.2** | **9.13 / 9.07** | **Pass: P1 at 10 times the target, P2 by 13%** |
| Route 1, 3V3_ISO on 100% of the time | 141.5 | 8.86 / 8.60 | Pass, P2 by 7.5% |
| Route 2 (CB3T3245 on 3V3_MAIN) | 97.9 / 124.9 | 9.17 | Pass |

- The full-backlight case gives 7.32 / 7.28 h on route 1 and 7.36 h with no switches, so it fails 8 h either way. It is outside the P2 profile and already a risk (R-38, X-09); the switches do not decide it.
- R3a-F01 asked for the always-on pull-ups to be counted. They are: part-selection §8.4a table; power-budget §3; script §5 rows for ESD leakage, the OE pull-up, the enable pull-down, the iButton gates, the interlock senses (pull-ups driven only while polled) and CHG_WIN_OK (from REGN, 0.2 uA).
- Base standby is 151.1 uA. The P1 arithmetic is (151.1 + 1) x 1.2 + 30 = 212.5 uA, and 722 mAh / 212.5 uA = 141.5 days. Checked.

**Slot DETECT.** See R3b-F06(a).

### D2. R3a-F02

The relevant files are:
- architecture §9 item 2 (commit 7053608): "WP-014 part 2 before PR-002 Part B (the RF dev kits), before FU-03 part 2 starts and before the first conducted RF test. Parts D and E keep their own gates in PR-002 (D: the A0 acknowledgement, the reader's FCC ID and IC number, V1b on the day; E: ruling A accepted and VN-1 to VN-8 met)";
- STATUS "Waiting on Matthew", bullet 2.

They no longer hold up the Tier 0 route.

The wording drops "any purchase of uncertified RF hardware", which REV-003a suggested. That is acceptable:
- Part B is the only Proto-A RF purchase.
- The EVT purchase request carries REQ-404 on its checklist (FU-07).
- FU-03 part 3 is already gated on ruling B.

Closed. plan.md's stale text is in R3b-F05.

### D3. R3a-F05, F06 and F08

- **R3a-F05.** plan.md (92bf496) is aligned with architecture §9 and §12.1:
  - the G2 table (V1b done with residuals; WP-012 regenerated; 47.3%);
  - "Matthew at G2" (items 1, 2, 8, 9, 14, O-2, D-09);
  - WP-028 closed; WP-042 and WP-043 issued; next free number WP-044;
  - the X-44 names `IL_SHIELD` and `shielded-ok` in §3a.
  
  Closed. Residual text is in R3b-F05.
- **R3a-F06.** risks.md:
  - R-38 (P2 margin), R-39 (REQ-315 residual), R-40 (efficiencies and VBUS basis), R-41 (switch stock), R-42 (pins), R-43 (REQ-609) and R-44 (R3a-F01) are present.
  - R-04 is corrected: no certificate or NTC value on the controlling sheet; minimum order 600, OEM only; Farnell and CPC.
  - R-26's price is VERIFIED.
  - R-29 is re-rated to 2 x 3 = 6.
  - R-37 is closed, and reopens if A1-alt is chosen.
  
  Closed. R-44 can close on this review. R-42's pin count is in R3b-F05.
- **R3a-F08.**
  - PR-002 line A1 is the NUCLEO-U575ZI-Q at CAD 39.56, VERIFIED at Digi-Key.ca with 59 in stock.
  - The firmware architecture §4.3 spike uses: a secure image owning a GPIO and an SPI; a non-secure Zephyr image; USB CDC with a FAT card; and a flash write to the staging slot. None of that needs AES, PKA, SAES or the hardware unique key.
  - The research note supports TrustZone on the U575ZI (ST product page), a user USB device port and no radio.
  - A1-alt carries the erase-under-reset step.
  - budget.md restates Part A as CAD 190.64 to 281.64 (-94.35) and B-T0 as 1,882 to 3,485 landed. The B-T0 change from REV-003a's 1,991 to 3,603 equals 94.35 times the 15 to 25% landed factor.
  
  Closed. The microSD breakout and the stale lines are in R3b-F05.

### D4. R3a-F09, the BOM roll-up and ADR-0019

- `python3 -I bom/rollup_r3a.py` runs clean (output: `/tmp/rev003b/rollup_out.txt`). This board re-summed the CSV with its own inline script:
  - 53 lines, with unique line numbers;
  - CAD 568.35 one-off and CAD 267.58 a unit;
  - CAD 126.53 verified (47.3%) and CAD 141.05 not verified;
  - sensitivity CAD 225.27 to 338.11;
  - 5-unit build CAD 1,338.
- The one-off column equals quantity times the qty-1 price on every line except 14, 38 and 39, which are whole-run costs, as intended. The per-unit column departs from the file's rule on lines 23 and 53 (R3b-F04).
- Line 23 has been repriced from the page. The small-quantity route is stated: Farnell or CPC; Varta direct only in multiples of 120 with a minimum of 600, OEM only. The conversion uses AS-04, US$1 = CAD 1.4265 (requirements S3).
- **REQ-010's trigger and O-13.**
  - REQ-010: "Each tier's unit BOM at prototype quantity (§9.1) shall not exceed the upper bound of its §9.1 range by more than 20% without an ADR." For T1 that is 220 x 1.2 = CAD 264.
  - O-13 restates the figure: CAD 267.58, 3.58 over the trigger; CPC about 251; sensitivity 225 to 338; EVT build 1,338. The arithmetic checks.
  - Option (c)'s lever figure is stale (R3b-F05).
- **Is ADR-0019 the ADR that REQ-010 asks for? Yes.** It follows the ADR template (Status, Date, Decider, Reversible, Context, Options, Decision, Consequences, Sources). It records the overrun and its cause, weighs four options, and proposes (a): keep the range and the trigger, and decide again at 80% verified before the EVT purchase request, revising the ADR if the verified figure is still above CAD 264. That meets REQ-010 once Matthew signs it. It should state its pricing basis (R3b-F04).

### D5. R3a-F10, F13 and F15

- **F10.** power-budget §12 and script §17 reproduce the stated figures: 0.748 to 0.898 A at the 3.5 V floor and 0.873 to 1.048 A at the 3.0 V floor, for VBUS 5.25 to 6.30 V.
  - ADR-0013 revision 3 restates 0.898 A at the power-on defaults, and offers OVLO at about 5.7 V as an option.
  - The open item, ICHG accuracy, is now read, and it does not support 960 mA (R3b-F03).
  - The VBUS basis is stated, which answers what REV-003a asked.
- **F13.** ADR-0013 Decision now records the fallback: soldered leads plus the reverse-battery P-FET (REQ-318's second clause) and a reversed-cell test (FU-01, FU-10). Closed.
- **F15.** The comparator and its ladder run from REGN (power-budget §11, script §16):
  - standby average 0.23 uA; 0 in ship mode;
  - ship mode keeps 65.1% at 3% a month and 53.1% at 5% a month (reproduced);
  - the BAT-powered alternative would fall to 49.0% at 5% a month and fail REQ-308, so the choice is right.
  
  The fail-safe argument holds: charging needs REGN. The rule that CHG_WIN_OK is read only while REGN is up is stated. Closed. The bench check of the power-up order is owned by FU-01.

### D6. Architecture §12.5 against the files

| Finding | §12.5 says | This board found |
|---|---|---|
| R3a-F01 | Fixed: route 1; P1 141.5 days | Agrees (D1). ADR-0006 test text: R3b-F01. Firmware ownership: R3b-F02 |
| R3a-F02 | Fixed | Agrees (D2). plan.md stale text: R3b-F05 |
| R3a-F03 | Assigned; EVT schematic freeze | Owned in §12.5 and R-42. Not yet in the FU-02, FU-05 or FU-06 scope text in §11. Acceptable, because §12.5 names the owners |
| R3a-F04 | Assigned (FU-05) | Agrees: in FU-05 R2 |
| R3a-F05 | Fixed | Agrees, with residuals (R3b-F05) |
| R3a-F06 | Fixed: R-38 to R-44; R-04, R-26, R-29 corrected | Agrees. R-42's count: R3b-F05 |
| R3a-F07 | Assigned; before the first Proto-A power bring-up | §11 FU-06 still says "EVT gate" (R3b-F05) |
| R3a-F08 | Fixed: NUCLEO-U575ZI-Q | Agrees. PR-002 residuals: R3b-F05 |
| R3a-F09 | Fixed: CAD 38.79; BOM 267.58; ADR-0019 | Agrees on the arithmetic. Pricing basis: R3b-F04 |
| R3a-F10 | Fixed: 0.898 A; ICHG accuracy unread | The accuracy is now read and does not support the cap; §3.3 still says 0.873 A (R3b-F03) |
| R3a-F11, F12, F14 | Assigned | Agrees (not re-checked; owners named) |
| R3a-F13 | Fallback recorded | Agrees |
| R3a-F15 | Fixed: REGN | Agrees |
| R3a-F16 | power-engineer's items fixed; the rest with owners | Agrees: power-architecture no longer carries the WB55 rail, "qty 2 stands" or "SYS 3.5-4.4 V" except in source and history lines. The block diagram's "SYS 3.5-4.4 V" stays with FU-02 (X-47) |

## Checks run by this board (2026-12-02)

- `python3 -I tools/power_budget.py`, output in `/tmp/rev003b/power_budget_out.txt`:
  - §5: 151.1 uA base, 142 / 179 days.
  - §15: route table for P1 and P2.
  - §16: comparator.
  - §17: VBUS table.
  
  Every figure quoted in part-selection §8.4a, power-budget §10 to §12, ADR-0006, ADR-0013, X-46, §3.3 and O-9b matches, except architecture §3.3's 0.873 A (R3b-F03).
- `python3 -I bom/rollup_r3a.py`, output in `/tmp/rev003b/rollup_out.txt`. All scenarios reproduce.
- Inline re-sum of `bom/t1-should-cost.csv`:
  - totals, verified share, sensitivity;
  - a check of the one-off column (quantity times qty-1 price) on every line;
  - a check of the pricing rule on the per-unit column (R3b-F04).
- Inline arithmetic:
  - ICHG accuracy cases: 960 x 1.05 = 1,008 mA; 896 x 1.05 = 941 mA; 896 x 1.10 = 986 mA;
  - IINLIM bound: 0.998 A at 6.3 V, 0.831 A at 5.25 V;
  - BOM by the stated rule: CAD 273.11; option (ii) 268.93; CPC 251.49 to 252.74;
  - cell at today's page: CAD 40.16 at 5+, BOM 268.95;
  - slot sense seated current: 2.9 uA.
- `git diff 048e657..afbc586` on every file in scope.
- `grep` across `docs/`, `bom/` and `tools/` for: 3V3_ISO, HDR_ISO_EN, HDR_BUS_OE, ADR-0019, 244.65, 267.58, 0.873, the R3a-F02 wording, and the R3a-F16 items.

## Sources opened by this board (2026-12-02)

| Source | Used for |
|---|---|
| TI BQ25896 datasheet, https://www.ti.com/lit/ds/symlink/bq25896.pdf (§8.5 ICHG accuracy; §9.3.1 watchdog default mode; §9.4 REG00, REG03, REG04 reset columns) | R3b-F03 |
| Farnell export page for Varta 56457 201 016, https://il.farnell.com/varta/56457-201-016/rechargeable-batt-1ah-3-7v-li/dp/4062501 | R3b-F04 |
| CPC page for the same cell, https://cpc.farnell.com/varta/56457-201-016/rechargeable-batt-1ah-3-7v-li/dp/BT07248 | R3b-F04 |

All three were read through a fetch tool that returns a model's extract, not the page itself. The BQ25896 register-table reading in R3b-F03(c) conflicts with the §9.3.1 extract, so it must be checked against the PDF (FU-13).

## Not checked

1. **ERC, DRC and KiCad outputs.** No schematic or layout exists.
2. **check-runner and datasheet-researcher were not spawned.** This run has no tool for spawning agents, so this board ran the scripts and lookups itself, with scratch output in `/tmp/rev003b/`.
3. **Datasheets not re-opened by this board:**
   - SN74CB3Q3245: REV-003a opened it; its ICC, Ioff and OE figures are taken from that review.
   - SN74CB3T3245 (route 2 values are as electrical-lead and power-engineer quote them).
   - TPD4E05U06.
   - STM32U585 DS13086 (Table 30) and RM0456. This review assumes two things from them [A]: that GPIO outputs keep their state in Stop 2, and the reset-state pulls on the debug pins.
   - AN2606.
   - TPS259470A OVLO tolerance.
4. **Parts not yet chosen:** the 3V3_ISO load switch, the P-FET, the Schottky and the slot-sense resistor values. Their leakage figures are the owners' ASSUMPTIONs.
5. **Exchange rates.** No GBP rate was read. AS-04 was used for US$.
6. **Files outside the WP-043 scope:**
   - firmware code;
   - the verification matrix (R3a-F07 is open);
   - rf-plan;
   - the WP-014 memo;
   - the UI, security, navi, design and mechanical files.
   
   Only the rows of plan.md, risks.md, PR-002 and budget.md named in R3a-F05, F06 and F08 were read.
7. **This review is not Matthew's sign-off.**

## Compliance sign-off

Added by compliance-engineer.
