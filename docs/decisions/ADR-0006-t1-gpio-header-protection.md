# ADR-0006: T1 GPIO header and chip-slot protection: ESD arrays, series resistors and isolation switches

- Status: Proposed, for the architecture gate (revision 3 after REV-003a; REV-003b PASS WITH ACTIONS, its R3b-F01 and F02 applied). **Depends on Matthew's answers to O-9a and O-9b** (requirements §10.2), because the recommended option amends a Must (O-9a) and adds parts against a requirements-change alternative (O-9b).
- Date: 2026-12-02 (revisions 2 and 3 the same day)
- Decider: Matthew (O-9a, O-9b), on chief-architect's recommendation. Prepared by electrical-lead as ADR-T1-04 and its REV-003 addendum (part-selection §8.3 to §8.6); conflict first raised by power-engineer (WP-005)
- Reversible: until EVT schematic freeze, cheaply (footprints take 330 ohm or 0 ohm; the switches can be dropped). After the EVT layout, removing or adding the switches needs a respin

## Context

- **The device-on conflict (O-9a).** REQ-071 (Must, from the Flipper Zero baseline, Table 8.2a) asks each header pin to source or sink at least 20 mA and to tolerate 5 V inputs. REQ-085 (Must, from REV-001 F11) asks every pin to survive a 10-minute short to GND or to 5 V in any pin state.
  - The STM32U585 allows 20 mA sunk by one pin and 120 mA in total (DS13086 Table 31). A pin driven low and shorted to 5 V through a bare connection exceeds that.
  - electrical-lead's arithmetic (part-selection §8.1; MCU output resistance assumed 25 to 50 ohm) shows that a series resistor of about 270 ohm or more keeps a shorted pin under 20 mA, and then leaves about 2.5 mA of logic drive.
  - No passive per-pin design meets both Musts.
- **The device-off case (O-9b, REV-003 R3-F03).** A 5 V-tolerant (FT) pin's absolute maximum is Min(min(VDD, VDDA, VDDUSB, VDDIO2) + 4.0, 6.0) V (DS13086 Table 30, footnote 6), so 4.0 V when VDD is 0.
  - VDD is 0 in ship mode, with a flat or disconnected cell, and during the first power-up.
  - Positive current injection is "not possible" on FT pins (Table 31, footnote 3): a pin held above the limit is outside the datasheet, not clamped.
  - A self-powered 5 V accessory left on the header, or a 5 V short, therefore breaks the absolute maximum in those states. The series resistor limits current, not voltage, and the TPD4E05U06 array stands off 5.5 V, so it does not conduct.
  - The slot's I2C4 lines (SDA, SCL, DETECT) have the same exposure once a powered chip exists.
  - The first version of this ADR checked only the powered case and told Matthew that option A met REQ-085; it did not.

## Options considered

| Option | Pros | Cons | Cost and risk |
|---|---|---|---|
| A. 330 ohm in series plus one TPD4E05U06 ESD array per four pins | Meets REQ-085 and REQ-608 with the MCU powered; loads use the current-limited 3.3 V and 5 V header outputs (REQ-072); fine for SPI and I2C to about 10 MHz | Fails REQ-071's 20 mA (about 2.5 mA of logic drive); **fails REQ-085 and REQ-071's 5 V tolerance with the device off** | About CAD 4.40 of arrays plus resistor arrays (ESTIMATE) |
| **A + isolation on a gated rail (recommended, route 1).** Option A, plus two 8-channel 5 V-tolerant FET bus switches (SN74CB3Q3245RGYR) between the 13 header signals and the slot's SDA and SCL and the MCU. VCC comes from 3V3_ISO, a load switch fed from 3V3_MAIN that is off in standby and ship mode; output enable is pulled up to 3V3_ISO so the switches stay open until firmware closes them | Meets REQ-085 and REQ-071's 5 V tolerance in every state, if the datasheet's Ioff holds (1 uA maximum at VCC = 0 with up to 5.5 V on the pin, §4.5); rail-to-rail to 5 V with VCC at 3.3 V; ron 4 ohm, 9 pF; zero standby cost (+1 uA of load-switch leakage): P1 141.5 days worst case | Two MCU pins (HDR_BUS_OE, HDR_ISO_EN); about 72 mm2 on the tightest board; a power-up sequence in firmware; slot DETECT must bypass the switches (P-FET sense); 15 of 16 channels used; JLCPCB stock not confirmed | +CAD 3.98 a unit (2 x CAD 1.349 at qty 10, the load switch, one extended part type); Digi-Key.ca 2,456 in stock, Active |
| A + isolation on 3V3_MAIN (revision 2) | No gating pin; slot DETECT through a switch channel | The CB3Q's charge pump draws 1 mA typical and 2 mA maximum per part with the switch on or off: P1 falls to 11.5 days typical and 6.0 maximum against REQ-305's 14 (REV-003a R3a-F01) | Rejected |
| A + low-current switch on 3V3_MAIN (route 2): SN74CB3T3245PWR | No new pin or rail; level-shifts 5 V down to about VCC. Slot DETECT uses the P-FET sense in both routes; a live channel in Stop 2 would need OE low (+33 uA, P1 86.7 days, power-budget §10 row 2b) | ICC 40 uA maximum per part (no typical given): P1 97.9 days worst case; Ioff 10 uA (CB3Q: 1 uA), to be measured; no VQFN package (TSSOP 6.5 x 6.4 mm; the PW tube is obsolete, PWR active); bandwidth not specified | +CAD 5.60 a unit; 50 to 83 mm2 of body alone. Fallback if the placement study (FU-04) finds no room for the load switch |
| Requirements change for the off state (O-9b (ii)) | No parts, no pin, no area (CAD 263.60 a unit instead of 267.58) | Gives up the guarantee: a 5 V accessory left connected while the device is off, flat or powering up silently damages the only MCU; a printed warning is the only mitigation | Free; likely failure in bench use |
| B. Active per-pin current limiting or buffered pins | Meets REQ-071's 20 mA and REQ-085 | About 13 extra devices, part not chosen, price and area unknown | No longer needed for the off state; only relevant if Matthew keeps 20 mA (O-9a (b)) |
| Directional buffers, per-pin FET shifters, clamps (part-selection §8.4 rows 3 to 5) | — | Header pins are bidirectional (direction control would need 13 more pins); FET shifters slow SPI and UART edges above about 0.5 MHz; no clamp knee fits the 0.4 V window between 3.6 V and 4.0 V | Rejected |
| C. Bare pins | Meets REQ-071 | Fails REQ-085: a slipped probe can destroy the MCU | Rejected |

## Decision

Proposed: **option A plus isolation**, with REQ-071 amended (O-9a (a)) to a logic-level drive of at least 2 mA per pin [A] and loads powered from the current-limited header outputs.

- **Signal chain** for each header pin and for the slot's SDA and SCL: connector or contact, TPD4E05U06 array, 330 ohm, one SN74CB3Q3245 channel, MCU pin. The ESD array and the resistor sit on the connector side because the switch is rated only 2 kV HBM.
- **Switch supply and enable (route 1, revision 3).** VCC is 3V3_ISO, a gated rail from a load switch fed by 3V3_MAIN (BOM line 53). Its enable, HDR_ISO_EN, has a pull-down, so 3V3_ISO is off through reset, brown-out, power-up, Stop 2 and ship mode (rule T7). OE is pulled up to 3V3_ISO through 100 kohm and the MCU drives HDR_BUS_OE open-drain, so it never drives a pin into an unpowered switch. Sequence: 3V3_ISO on, wait 2 ms [A], OE low; off in reverse. With VCC at 0 every channel is open (Ioff), so isolation holds whenever the MCU is unpowered (3V3_MAIN at 0 takes 3V3_ISO with it) and in standby. Firmware turns 3V3_ISO on only while a header or slot tool runs.
  - 3V3_ISO powers no header pin, so turning it on is not a confirm-gated action: the logic monitor (REQ-073) and bench I/O still need no confirm, while turning 3V3_HDR on stays gated (Table 8.4a A12).
  - Revision 2 put VCC on 3V3_MAIN. REV-003a R3a-F01 found that the charge pump draws 1 mA typical and 2 mA maximum per part with the switch on or off, which broke REQ-305's P1 (power-budget §10).
- **Slot DETECT** bypasses the switches through a P-FET sense (part-selection §8.4a): 0 uA with no chip, about 3 uA with a chip seated. A chip insertion still wakes the device from Stop 2; it does not leave ship mode, which only the power button (QON) ends. power-engineer confirms this sense against the divider or slot-switch options in power-budget §10.
- **Footprints** take 330 ohm or 0 ohm, so Matthew's O-9a answer does not block Phase 4. Until he answers, EVT boards are fitted with 330 ohm and the switches: REQ-085 is met in every state, and REQ-071's 20 mA is a recorded non-compliance.
- **Fallbacks.** If Matthew chooses O-9b (ii), the switches are removed and REQ-085 and REQ-071 are amended for the off state. If the placement study (FU-04) finds no room for the load switch, route 2 (SN74CB3T3245PWR on 3V3_MAIN) is used after its 10 uA Ioff is measured; if it finds no room for any switch, removing them comes back to Matthew as O-9b (ii); it is not taken silently. If he chooses O-9a (b), electrical-lead sizes active limiting before schematic freeze and this ADR is superseded.

## Consequences

- **Firmware:**
  - Keep the MCU's internal pull-ups and pull-downs off on header and slot pins (FT pins need them disabled above 4 V, Table 30 footnote 5).
  - Close the switches only after boot, and only through the 3V3_ISO sequence; open them and switch 3V3_ISO off before Stop 2.
  - Drive HDR_ISO_EN low and open the switches before every entry into Stop 2. An STM32 output keeps its state in Stop 2 [A: RM0456 not opened], so the enable's pull-down does nothing if firmware leaves it high, and the switches then draw 2 to 4 mA (P1 back to 6.0 to 11.5 days). A host test checks every Stop 2 entry path (FU-05; REV-003b R3b-F02).
  - Park the MCU-side header and slot pins (analog mode) whenever 3V3_ISO is off. Ioff is specified only with the far side at 0 V; the case with both sides above 0 V and VCC at 0 has no datasheet row (part-selection §8.6 test 6).
  - Count header pins driven high in REQ-321's rail sums at 10 mA each [A].
- **Battery (power-budget §10, `tools/power_budget.py` section 15):** P1 141.5 days worst case (178 days on a fresh cell; 110 days with rf-plan's proposed 50 uA chip-detect); P2 9.07 to 9.13 h worst case with 3V3_ISO on 20% of the time, 8.60 to 8.86 h if it is on throughout. The no-switch reference is 142.3 days and 9.19 h.
- **Tests (REQ-085, REQ-305, TP-05, test-engineer FU-06), every pin in every state; copied word for word from part-selection §8.6 (REV-003b R3b-F01):**
  1. Device in ship mode, each header pin and each slot signal tied to 5 V for 10 minutes: header-side current at most 1 uA per pin (Ioff, plus array leakage), MCU-side pin voltage at most 0.3 V; the device then boots and the header works.
  2. Cell disconnected: the same.
  3. 3V3_MAIN ramped from 0 to 3.3 V over 1 ms with 5 V on all pins and HDR_ISO_EN held high by a test jumper (the worst case: the rail switch follows 3V3_MAIN up): MCU-side pins stay at or below VDD until HDR_BUS_OE goes low.
  4. MCU on, ISO on, OE low, each pin set low and shorted to 5 V: pin current at most 15 mA (part-selection §8.1), no change in I2C1 transactions or charge current.
  5. Slot contacts as 1 to 4, with SLOT_EN low and high.
  6. MCU on, HDR_ISO_EN low (switches unpowered), 5 V on every header pin and MCU pins parked: no current from the MCU pins above 1 uA and no change in VDD (the case Ioff does not cover: both sides above 0 V with VCC at 0).
  7. Standby current (REQ-305 P1): device in Stop 2 with the header and slot idle; battery current with and without the isolation parts fitted differs by at most 2 uA (route 1 budget: 1.2 uA). Run on every path into Stop 2 (FU-06).
  8. Slot DETECT: a ground strap on DET in Stop 2 wakes the device; with no chip the sense draws below 0.2 uA; 5 V on DET in ship mode leaves 3V3_MAIN at 0 V (the Schottky blocks it).
- **The GPIO tool's on-screen pinout** states the per-pin drive and points loads at the power pins.
- **Costs** are in the BOM: line 45 (switches), line 53 (3V3_ISO load switch), line 39 (assembly).
- I2C3's pull-ups stay on 3V3_HDR on the connector side of the switch.

## Sources

- `docs/hardware/part-selection-t1.md` §2.2, §8.1 and §8.3 to §8.6 (ADR-T1-04 and its REV-003 amendment). It cites:
  - the STM32U585 datasheet DS13086 Rev 2 (https://www.mouser.com/pdfDocs/stm32u585ai.pdf, Tables 30 and 31, pp.151 to 152);
  - the TPD4E05U06 datasheet (https://www.ti.com/lit/gpn/tpd4e05u06, §5.2 and §5.4);
  - the SN74CB3Q3245 datasheet (https://ti.com/lit/gpn/sn74cb3q3245, §1, §2, §4.1, §4.3, §4.5, §4.6);
  - the Digi-Key.ca listing, opened 2026-12-02.
- `docs/interfaces/t1-buses.md` §5 to §7; `docs/hardware/power-architecture.md` §1 item 6 and §13; `docs/hardware/power-budget.md` §10; `bom/t1-should-cost.md`; REV-003 R3-F03; REV-003a R3a-F01.
- part-selection §8.4a cites the SN74CB3T3245 datasheet SCDS136E (https://www.ti.com/lit/gpn/sn74cb3t3245, §5.5) for route 2.
- None of these sources was re-opened for this ADR.

## Revisions

- 2026-12-02, revision 2 (WP-018 r2; REV-003 R3-F03):
  - The device-off case added to the context and to the tests.
  - Isolation switches added to the decision, with costs.
  - O-9 restated as O-9a and O-9b; the claim that option A alone meets REQ-085 withdrawn.
- 2026-12-02, revision 3 (REV-003a R3a-F01):
  - The switches move from always-on 3V3_MAIN to the gated 3V3_ISO rail (route 1), with the HDR_ISO_EN pin and the power-up sequence.
  - Slot DETECT bypasses the switches through a P-FET sense.
  - Route 2 (SN74CB3T3245PWR) recorded as the fallback; costs, area and battery figures restated (+CAD 3.98 a unit, two pins, about 72 mm2, P1 141.5 days).
- 2026-12-02, revision 3a (REV-003b R3b-F01, F02): the eight tests copied word for word from part-selection §8.6; the route 2 DETECT cell corrected; the Stop 2 entry rule for HDR_ISO_EN added.
