# ADR-0006: T1 GPIO header protection: series resistors plus ESD arrays

- Status: Proposed, for the architecture gate. **Depends on Matthew's answer to O-9** (requirements §10.2), because the recommended option amends a Must.
- Date: 2026-12-02
- Decider: Matthew (O-9), on chief-architect's recommendation. Prepared by electrical-lead as ADR-T1-04 (WP-019); conflict first raised by power-engineer (WP-005)

## Context

REQ-071 (Must, from the Flipper Zero baseline, Table 8.2a) asks each header pin to source or sink at least 20 mA. REQ-085 (Must, team-derived from REV-001 F11) asks every pin to survive a 10-minute short to GND or to 5 V in any pin state. The STM32U585 allows 20 mA sunk by one pin and 120 mA total (datasheet Table 31); a pin driven low and shorted to 5 V through a bare connection exceeds that. electrical-lead's arithmetic (part-selection-t1.md §8.1; MCU output resistance assumed 25 to 50 ohm) shows a passive series resistor of about 270 ohm or more keeps a shorted pin under 20 mA, and then leaves about 2.5 mA of logic drive. No passive per-pin design meets both Musts.

## Options considered

| Option | Pros | Cons | Cost and risk |
|---|---|---|---|
| **A. 330 ohm in series plus one TPD4E05U06 ESD array per four pins (recommended)** | Meets REQ-085 and REQ-608; loads use the current-limited 3.3 V and 5 V header pins (REQ-072); fine for SPI and I2C to about 10 MHz (330 ohm and 20 pF give about 6.6 ns) | Fails REQ-071's 20 mA: about 2.5 mA of logic drive; Flipper-class accessories that hang a load on a signal pin need the power pins | About CAD 4.40 of ESD arrays plus resistor arrays (BOM line 40, ESTIMATE) |
| B. Active per-pin current limiting or buffered pins | Meets both Musts | About 13 extra devices, part not chosen, price and area unknown, on a board where area is already the largest layout risk | Unknown; adds layout risk |
| C. Bare pins | Meets REQ-071 | Fails REQ-085: a slipped probe can destroy the MCU | Rejected |

## Decision

Proposed: option A, with REQ-071 amended (O-9 (a)) to a logic-level drive of at least 2 mA per pin [A] and a note that loads take power from the current-limited header outputs. The schematic uses resistor-array footprints that take either 330 ohm or 0 ohm, so Matthew's answer does not block Phase 4. Until he answers, EVT boards are fitted with 330 ohm (REQ-085 met, REQ-071's 20 mA recorded as a known non-compliance). If Matthew chooses option B, electrical-lead sizes it before schematic freeze and this ADR is superseded.

## Consequences

- Firmware keeps the MCU's internal pull-ups and pull-downs off on header pins, because 5 V-tolerant pins must have them disabled above 4 V (datasheet Table 30, footnote 5).
- The header test (REQ-085, TP-05) runs on EVT with every pin in every state; REQ-071's test changes with O-9.
- The GPIO tool's on-screen pinout states the per-pin drive and points loads at the power pins.

## Sources

`docs/hardware/part-selection-t1.md` §2.2, §8.1 and §10 (ADR-T1-04), citing the STM32U585 datasheet (https://www.mouser.com/pdfDocs/stm32u585ai.pdf, Tables 30 and 31) and the TPD4E05U06 datasheet (https://www.ti.com/lit/gpn/tpd4e05u06, Sec 5.2), opened 2026-12-02; `docs/hardware/power-architecture.md` §1 item 6 and §13. Not re-opened for this ADR.
