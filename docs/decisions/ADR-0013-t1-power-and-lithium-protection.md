# ADR-0013: T1 power and lithium-protection architecture

- Status: Proposed, for the architecture gate (revision 3 after REV-003a; REV-003b PASS WITH ACTIONS, its R3b-F03 applied)
- Date: 2026-12-02 (revisions 2 and 3 the same day)
- Decider: Matthew at the architecture gate (G2), on chief-architect's recommendation (the battery is a core architecture choice). Prepared from power-engineer's WP-005 and its REV-003 round (WP-029), with firmware-engineer's charger and thermal guards (firmware architecture revision 2); the hardware charge window and the discharge cut-off are chief-architect's rulings (WP-018)
- Reversible: no, once the EVT board is laid out: the cell bay, connector, charger and TS network fix the board and the enclosure. Register values and firmware rules can change at any time

## Context

The charter's lithium rules and REQ-300 to 321 need protection that works without firmware where it matters, a certified cell, and safe power-on defaults. WP-005 and its REV-003 round found:

- No certified cell fits the concept's 34 x 46 x 8 mm bay.
- The chosen cell is 1,000 mAh typical with a 1,000 mA maximum charge current. The first pass quoted 1,320 mAh and 1,980 mA from a datasheet table that belongs to a different pack; four sources agree on the lower figures (REV-003 R3-F01; power-architecture §1 item 4, §9).
- The BQ25896 powers up charging at 2,048 mA (REG04 default), twice the cell maximum. Its ILIM pin holds the charge current down, but the pin function is a register bit (EN_ILIM, REG00 bit 6, default 1) that firmware can clear, and IINLIM survives a charger watchdog reset (R3-F07).
- Its thermistor comparators are fixed fractions of REGN, so with the cell's NTC the worst-case charge window is 0.70 to 45.68 C against the cell's 0 to 45 C.
- Discharge over-temperature (REQ-315) depends on the MCU, and on battery the charger's monitor, which reads the thermistor, runs only while VBAT is above SYS_MIN (default 3.5 V): the end of every discharge was unmonitored (R3-F02).
- With every tool, both header outputs and the backlight on, peak battery current with the charter's 20% margin exceeds the cell protection's 2.0 A minimum trip; the first arbiter left the IR emitter out (R3-F04).

## Options considered

| Topic | Options | Chosen and why |
|---|---|---|
| Cell | Varta LPP 523450 S PCM W (56457 201 016); its sibling 56457 201 012 (same cell, no longer manufactured); Varta 56456 701 099 (no longer manufactured, too long); Renata ICP622540PMT (no NTC, no UN 38.3 shown); Jauch LP523450JU (no NTC or certificate shown) | **Varta 56457 201 016**: 1,000 mAh typical (950 mAh minimum [A], from the sibling's sheet), 1,000 mA maximum charge, 10 k NTC (B 3380), PCM (over-voltage 4.275 V, under-voltage 2.3 V, over-current 2.0 to 4.5 A with an 8 to 16 ms delay), discharge -10 to +60 C; IEC 62133 ed. 2 and UN 38.3 shown on the Farnell copy of its sheet but not on the Texim copy (certificates not seen); 52 x 34.5 mm, 5.4 mm at most, 20 g |
| Charger | BQ25896 (I2C, power path, ship mode, fixed TS comparators); BQ24074 class (pin-set, TS window fixed near 0 to 50 C, no ship mode) | **BQ25896** with a **750 ohm** ILIM resistor: input ceiling 0.42 to 0.53 A, worst-case charge current 0.873 A at 3.0 V, 87% of the 1.0 A maximum (the first pass's 402 ohm would allow 1.63 A) |
| Charger registers (R3-F07) | (a) rely on power-on defaults only; (b) one firmware writer holding invariants, checked on every write and verify, plus the OTG pin tied low in hardware; (c) also lower the eFuse current limit as a hardware bound | **(b)**. (c) is optional depth: about 0.8 A at the eFuse still lets about 1.3 A into a 3.0 V cell, so it bounds the exposure but does not restore REQ-314 (tolerance not read) |
| Charge-temperature cut-off (REQ-301, 317, 601; F39) | (a) a hardware window comparator that disables charging; (b) accept the TS network's 0.7 C hot overshoot; (c) JEITA warm-band reduction in firmware | **(a)**, with the TS network kept as a second layer: (b) knowingly misses a safety Must at the worst-case corner; (c) is not firmware-independent |
| Discharge over-temperature (REQ-315, 316; R3-F02) | (i) the MCU reads the charger's TS value over the private I2C bus and enters ship mode, in every state the MCU runs in; (ii) a hardware comparator on the NTC acting on the battery-path switch (BATFET) | **(i)**, which REQ-316 allows, made complete by rules T1 to T7 below. **(ii)** is the fallback, added if a fault-injection case fails or Matthew asks for it: about 3 to 5 parts [A] |
| VBUS input | Charger ACOV only (about 14 V); eFuse with 6 V OVLO | **TPS259470A eFuse**: OVLO about 6.0 V, survives 23 V (28 V absolute), reverse-current blocking (REQ-310, 319) |
| 5 V for header and 125 kHz | Charger OTG boost; separate boost | **TPS61023 boost off SYS, enable default low**. The charger's OTG boost can never start: OTG_CONFIG is never set and the OTG pin is tied to GND, and boost needs both (BQ25896 §9.2.5) |
| Peak current | Firmware rules in the secure world; hardware interlock on the radio enables | **Firmware rules** (REQ-321 as reworded in requirements 1.0.3; ADR-0014); a hardware interlock is reconsidered when the transmit-enable signals are confirmed |

## Decision

- **Cell and bay:** Varta 56457 201 016, designed to the conservative reading (1,000 mAh typical, 950 mAh minimum [A], 1,000 mA maximum charge) until Varta confirms in writing. Keyed 3-pin connector (cell, NTC, cell negative; part not chosen, at most 1.2 mm tall under the board; no part found yet, BOM line 24) and a reverse-battery P-FET. If no connector fits, the fallback is soldered leads plus the reverse-battery P-FET (REQ-318's second clause) with a reversed-cell test (FU-01, FU-10; REV-003a R3a-F13). Bay 36.5 x 54 x 9.1 mm with 1.6 mm foam and a 0.6 mm swelling reserve (REQ-354).
- **Charger:** BQ25896 with R_ILIM 750 ohm, 1%; TS network RT1 9.53 k, 0.1%, RT2 omitted; safety timer; OTG pin tied to GND. REQ-314 holds at power-on defaults through the ILIM ceiling alone: worst case 0.898 A with VBUS up to the eFuse's OVLO (6.3 V with tolerance [A]) and the power-on SYS_MIN of 3.5 V, with ICHG at its 2,048 mA default (power-budget §12, REV-003a R3a-F10). With firmware running and SYS_MIN at 3.0 V the ILIM ceiling alone would allow 1.048 A, so the 896 mA ICHG cap (941 to 986 mA with accuracy) and IINLIM at 500 mA (0.998 A at 6.3 V) are the bounds there. Whether SYS_MIN survives a charger watchdog reset (datasheet §9.3.1 against the REG03 table) is open for firmware-engineer and power-engineer (FU-01, FU-13); an OVLO of about 5.7 V would close the over-voltage case in hardware and is decided at EVT schematic freeze.
- **Charger invariants (R3-F07).** Firmware's `charger_guard` is the only writer of the charger; a host test and a bench read-back check it. EN_ILIM is never written 0, and is re-written to 1 and logged if found clear; ICHG at most 896 mA (code 14): the charger's ICHG accuracy is ±5% at 1,792 mA and ±10% at 256 mA with no row at 960 mA, so 960 mA could reach 1,008 mA, above the cell's 1,000 mA maximum, while 896 mA stays at 941 mA at +5% and 986 mA at +10% (BQ25896 datasheet §8.5; REV-003b R3b-F03), and the first write after boot at most 512 mA until the cell reports a temperature inside the charge window; IINLIM at most 500 mA (the ILIM pin already holds 0.42 to 0.53 A, and the register must not hide an ILIM fault); VREG 4.20 V; ITERM 64 mA; CHG_TIMER 5 h, never longer than 8 h; OTG_CONFIG never set; SYS_MIN 3.0 V; the charger watchdog never off. The values are power-engineer's (power-architecture §4a, §6). Where firmware architecture §12.2 differs (IINLIM 1.0 A, first-write value, timer), power-engineer's values govern and firmware-engineer aligns (architecture X-41, FU-05). While firmware runs, REQ-314 relies on these invariants keeping the ILIM ceiling in force.
- **Hardware charge window:** a window comparator on the cell thermistor disables charging (the charger's charge-enable input, or equivalent) outside a window that lies inside 0 to 45 C at worst-case tolerances, with the MCU absent, hung or in reset. Firmware may also disable charging but cannot enable it against the comparator. power-engineer designs it so it does not shift the charger's own TS thresholds, using the real R-T table of the cell's NTC; BOM line 47 (CAD 1.50, ESTIMATE). It is powered from the charger's REGN, so it costs about 0.2 uA on average in standby and nothing in ship mode (REQ-308; power-budget §11, REV-003a R3a-F15). Its status output (CHG_WIN_OK) is a polled MCU input, read only while REGN is up.
- **Discharge over-temperature (REQ-315), rules T1 to T7** (power-architecture §4a; firmware architecture §12.3 to §12.5):
  - T1: the secure image, the boot stage and the recovery image set SYS_MIN to its lowest value, 3.0 V, at every boot and after any charger reset, and read it back. The charger's ADC then reads the thermistor from 4.2 V down to 3.0 V, below the 3.2 V ship-mode stop.
  - T2: if the write or the read-back fails, ship mode when VBAT falls to 3.7 V.
  - T3: the boot stage refuses to start below 3.3 V without VBUS, and checks the temperature before enabling any load.
  - T4: while running, the thermistor and VBAT are read every 1 to 2 s; two out-of-range or unreadable readings switch the loads off and put the device in ship mode.
  - T5: in Stop 2, an RTC wake every 60 s takes a one-shot reading (budgeted at +19 uA).
  - T6: the recovery image runs the same guard.
  - T7: every load-switch and boost enable has a pull-down, so a reset or a hang ended by the MCU's independent watchdog (about 2 s [A]) removes the loads without firmware.
  - Thresholds: hot stop at TS 25.1% of REGN or less, about 58 C nominal and at or below 60 C at every tolerance corner; the TS codes are generated from the cell's R-T table (firmware §12.3 rule 3). Cold: the ADC saturates at about -6.5 C, so the device stops there. REQ-315 is met on the safe side; REQ-609's -10 C (Should) is Matthew's decision O-12.
- **X-06, a firmware-independent discharge cut-off, is not fitted at EVT, on three conditions:** (1) fault-injection cases FI-1 to FI-8 (power-architecture §4a) and FD-1 to FD-11 with FC-1 and FC-2 (firmware architecture §12.6) pass on EVT boards; (2) every SYS load accepts SYS down to 3.0 V; (3) the measured standby cost of the 60 s sampling is acceptable. If any fails, or Matthew asks, the hardware comparator of option (ii) is added. power-engineer places unpopulated footprints for it on the EVT board if the placement study (FU-04) finds the area, so that a failure is fixed by fitting parts, not by a respin.
- **Gauge, rails and header:** MAX17048 on the private I2C bus; 3V3_MAIN from a TPS63802 buck-boost; switched rails as ADR-0012; header outputs through TPS2553 limiters at 200 mA (3.3 V) and 250 mA (5 V) typical, 217 and 268 mA at the worst-case trip, off by default (REQ-072); USB D+ and D- to the MCU only (the charger's BC1.2 detection is not connected).
- **Load rules (REQ-321 as reworded in 1.0.3):** (a) at most one of the NFC field, the 125 kHz field, Sub-GHz TX and IR TX at a time; (b) the 125 kHz field and the 5 V header output never together; (c) microSD writes, vibration and the speaker refused while the NFC field or IR TX is on; (d) every switch-on is checked against worst-case rail sums computed from switch states: 5V0 at most 300 mA and 3V3_MAIN at most 600 mA [A], header outputs counted at their worst trips and header signal pins at 10 mA each. The rail limits keep the TPS61023 and TPS63802 junctions under 85 C at 50 C inside the case [A] (power-budget §7). Mechanism: ADR-0014.
- **Low battery:** warn at 3.5 V, save state at 3.3 V, ship mode at 3.2 V or 2% state of charge (a gauge reading at or below 3.05 V forces ship mode); the PCM's 2.3 V trip is the hard backstop.

## Consequences

- **Battery life (REQ-305), `tools/power_budget.py` re-run 2026-12-02 on the 1,000 mAh cell:**
  - **Committed budget after REV-003a** (`tools/power_budget.py` re-run 2026-12-02; it now models the STM32U585 and the 256 mW backlight, and counts every always-on item found, base standby 151.1 uA): P1 standby **141.5 days worst case** (722 mAh worst cell; 178 days on a fresh cell), with the isolation switches on the gated 3V3_ISO rail (ADR-0006 revision 3); P2 **9.19 h worst case** (12.1 h typical) with the header idle, 8.60 h if the isolation rail is on throughout, 7.4 h with the backlight at 100% (power-budget §10).
  - Superseded figures, kept for the record: P1 156 days and P2 10.1 h (WB55 model), and the re-base below.
  - Charge: 2.43 h typical, and 3.07 h in the worst corner (minimum cell, minimum input, P2 running) against REQ-304's 3 h Should.
  - Ship mode keeps 65% after 6 months at 3%/month self-discharge [A] (53% at 5%).
  - The WB55 model was replaced in the REV-003a round: the script now models the STM32U585 and the 256 mW backlight and reproduces the re-base below (power-budget §10). Its U585 figures come from the firmware architecture and part-selection, not from a re-opened DS13086 (FU-01).
  - Architect's re-base with the STM32U585 (19.5 uA/MHz at 160 MHz; Stop 2 9.05 uA for the LDO part) and the Orient backlight at rated current (256 mW): P1 152 days worst case; P2 9.2 h worst case (12.1 h typical), 1.15 times the 8 h target. With the backlight at 100% it falls to 7.4 h, and with the NFC duty doubled to 8.0 h. The P2 target holds at the defined profile, but it now depends on the measured backlight and NFC duty (Proto-A and EVT).
- **Peak current (REQ-321),** worst-case trips, loaded 3.0 V, 20% margin, against the 2,000 mA trip:
  - With IR in the arbiter, the worst corner is the NFC field at its 350 mA ceiling: 1,879 mA in the committed budget, and 1,924 mA re-based (3.8% under the trip).
  - Rule (c) brings these to 1,549 and 1,594 mA.
  - Rule (d) bounds every combination it allows at 1,687 mA, or 1,868 mA if every converter were only 80% efficient (their curves were not read).
  - Without IR in the arbiter, NFC plus IR was 2,104 mA (over the trip).
- **Open before schematic freeze:**
  - From Varta, in writing: capacity, charge limit, 5 h timer and 64 mA termination, short-circuit and self-discharge data, lifecycle and drawing 1 0819 800227, and a small-quantity route (MOQ 600, OEM only; 28-week lead seen; 2 in stock at CPC).
  - The cell NTC's real R-T table, which sets RT1 and the TS codes.
  - BQ25896 REG10 layout, battery-monitor current and conversion time.
  - TPS63802 and TPS61023 efficiency at 0.5 to 1.5 A, and the eFuse limit tolerance.
  - A VBUS clamp that stands off 20 V and clamps 8 kV under the eFuse's 28 V absolute maximum: the TVS2200 is a marginal candidate (REV-003 R3-F19); power-engineer evaluates it.
  - Gauge accuracy (REQ-306), proved on the bench at 0, 25 and 45 C.
  - Confirmation that every SYS load accepts 3.0 V: the backlight driver is not chosen yet.
- **Fault injection (REQ-314 to 318, 320, 409):**
  - Decade box on the thermistor with the MCU in reset; MCU running and hung.
  - The power and firmware case lists (FI-1 to FI-8; FD-1 to FD-12, FC-1, FC-2), merged into one bench list by test-engineer (FU-06).
  - Reversed-cell simulator; VBUS at 20 V; EN_ILIM cleared on the bench to size the exposure.
  - Never with a real cell for abuse tests.
- compliance-engineer obtains the cell's certificates and test reports before purchase approval (REQ-408). The Texim copy of the sheet shows no certificate block.

## Sources

- `docs/hardware/power-architecture.md` §0 to §10 and §14, and `docs/hardware/power-budget.md` §1 to §10 (REV-003 round). They cite the BQ25896 datasheet (SLUSC76C: REG00, REG03, REG04, REG05, REG07, §9.2.5, §9.2.8, §9.2.12, §9.3.1) and the BQ24074, TPS63802, TPS61023, TPS2553, TPS25947-family and MAX17048 datasheets.
- For the cell: the Varta sheet for 56457 201 016 at https://texim-europe.com/getfile.ashx?id=136639, the Varta CellPac LITE handbook Rev 2.2 at https://texim-europe.com/getfile.ashx?id=125639 and the sibling's sheet at https://www.farnell.com/datasheets/2026383.pdf, all opened 2026-12-02 by power-engineer.
- **Corrected citation (R3-F01):** the first version of this ADR rested on https://www.farnell.com/datasheets/2026384.pdf, which is the sheet of a different pack (VKB 56427 201 018, LPP 503759 8HH). It is withdrawn. The table in https://www.farnell.com/datasheets/3770113.pdf (1,320/1,400 mAh, 1,980 mA) contradicts that sheet's own header and is rejected.
- `docs/firmware/architecture.md` revision 2, §12.2 to §12.8; `tools/power_budget.py`, re-run 2026-12-02.
- The architect's re-base (WP-018 revision 2): a throwaway script that repeats the budget's formulas with the U585 and the 256 mW backlight; not committed.
- None of these sources was re-opened for this ADR.

## Revisions

- 2026-12-02, revision 2 (WP-018 r2; REV-003 R3-F01, F02, F04, F07, F19):
  - Cell data and citation corrected; R_ILIM changed from 402 to 750 ohm.
  - Charger invariants and the OTG pin tie added.
  - Discharge-temperature rules T1 to T7 and the X-06 conditions added.
  - Load rules aligned with REQ-321 1.0.3, with IR in the arbiter.
  - Life and peak figures replaced. They had been 1,320 mAh, 1.59 A, 1.74 A, 14.3 h and 13.0 h.
- 2026-12-02, revision 3 (REV-003a R3a-F01, F10, F13, F15):
  - Committed P1 and P2 restated from the re-run budget, with the isolation switches on the gated 3V3_ISO rail (ADR-0006 revision 3): P1 141.5 days, P2 9.19 h worst case.
  - Worst-case charge current restated to 0.898 A with VBUS at the eFuse's OVLO; the 960 mA ICHG cap's accuracy noted as unread.
  - Charge-window comparator powered from REGN; connector fallback recorded.
- 2026-12-02, revision 3a (REV-003b R3b-F03): ICHG cap lowered from 960 to 896 mA (code 14) with the charger's accuracy; the SYS_MIN watchdog-reset question assigned.
