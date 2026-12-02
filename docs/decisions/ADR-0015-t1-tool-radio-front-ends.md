# ADR-0015: T1 tool-radio front ends and chip reading (AA-4)

- Status: Proposed, for the architecture gate
- Date: 2026-12-02
- Decider: Matthew at the architecture gate (G2), on chief-architect's recommendation (radios are a core architecture choice). Prepared from rf-engineer's WP-008 and electrical-lead's WP-019

## Context

REQ-050 needs Sub-GHz receive at 315, 433, 868 and 915 MHz; REQ-055 to 060 need 13.56 MHz and 125 kHz reading, writing and emulation; REQ-200 to 202 need chips read in a slot and by tap; AA-4 assumed the chips are read by the main NFC front end. All of it must fit a 45 x 105 mm board (ADR-0012). Purchases stay under REQ-404 and over-the-air use under REQ-417. No RF schematic, matching design or layout is in this public file (REQ-422, O-7).

## Options considered

| Block | Options | Chosen and why |
|---|---|---|
| Sub-GHz | (a) one CC1101, matching populated per band group, plus an EVT trial of a compromise network; (b) two CC1101 (315/433 and 868/915); (c) one CC1101 with RF switches; (d) CC1101 modules per band; (e) Si4463 (142 to 1,050 MHz, up to +20 dBm, different driver) | **(a)** for EVT, with **(b)** as the fallback (a third SPI chip select is reserved, ADR-0007): TI's reference matching differs by band group, so one network cannot be switched at the pins; (c) not evaluated; (d) Proto-A only; (e) a redesign alternate whose higher power raises the stakes on limits |
| 125 kHz | (a) EM4095 reader IC with a wound 100 to 150 uH coil; (b) discrete MCU-timer driver and comparator; (c) printed flex spiral coil | **(a)**: a complete reader front end; a printed spiral has a Q near 2 (rf-plan §5); emulation by an MCU-driven FET while the EM4095 sleeps; the EM4095 needs 5 V (5V_LF, ADR-0013). **(b)** is the fallback if the EM4095's lifecycle or price fails (same MCU timer and comparator resources) |
| Chip reading (AA-4) | (a) the main NFC coil under the slot, with a ferrite sheet; (b) a second, dedicated slot reader | **(a)**: no extra reader; a chip seated in the slot sits about 1.7 mm from the coil (enclosure CAD) against rf-plan's 3 mm or less |
| Chip detection (REQ-219) | Slot switch at the end stop; ST25R3916B amplitude or phase wake-up; capacitive sensing | **Slot switch for insertion plus NFC wake-up for taps**; capacitive sensing evaluated on EVT with a spare pad |
| IR | 940 nm emitter at 100 mA bursts and a 38 kHz receiver behind one window on the flat top face | Margin at 5 m is about 3.8 to 7.0 dB before window loss (REQ-064, Should) |

## Decision

- Sub-GHz: one CC1101, one printed antenna in Zone A (35 x 15 mm, top right; 12.5 mm of it on the board at EVT [A]), a pi network and a switched test connector on the feed; acceptance on EVT by conducted S11 (-10 dB in the populated band, -6 dB across the compromise network's bands [A]); if the compromise network misses by more than 6 dB at either far band, change to two CC1101 at the next revision.
- NFC: ST25R3916B (ADR-0004), 28 mm coil of 3 to 4 turns on a 2-layer flex (0.6 to 1.0 uH estimated), EMC filter and matching footprints, 2-pad VNA access, ferrite sheet at least 34 x 34 x 0.3 mm (Zone B).
- 125 kHz: EM4095 on 5V_LF with a wound coil in the slot stack, input clamps against the induced 13.56 MHz voltage, emulation FET footprint.
- Zones: A (Sub-GHz antenna and IR only), B (coils and ferrite under the chip bay), C (everything else; switching inductors at least 15 mm from Zones A and B [A]). No metal, metal-filled or carbon-filled material over Zones A and B (REQ-353).
- AA-4 holds: chips are read by the main NFC front end.

## Consequences

- Zone B sits behind the upper display, so the display and its frame are 3.6 to 10 mm in front of the ferrite, and the board top over Zone B carries display-side parts. TDK's data shows metal behind a ferrite sheet cuts read range by 39 to 59%. The slot read (1.7 mm gap) is low risk; REQ-201's 99-of-100 tap rate and REQ-058's 30 mm card range (Should) are at risk. rf-engineer measures the coupled case on Proto-A hardware with a metal plate behind the ferrite before the board area study decides what may sit over Zone B (architecture.md decision X-12).
- Risks carried: RF-R1 (one CC1101 across bands), RF-R2 (30 mm card range), RF-R5 (433.92 MHz collision, handled by the arbiter), RF-R7 (EM4095 supply, lifecycle and price unchecked).
- Proto-A conducted and certified-module routes: X-NUCLEO-NFC08A1 (same NFC IC), a CC1101 module and the ELATEC TWN4 MultiTech 2 certified reader (FCC ID and IC number to be confirmed by compliance-engineer).

## Sources

`docs/hardware/rf-plan.md` §0, §3 to §8, §10, §11 and §16, which cite the CC1101 datasheet (SWRS061H copy at Digi-Key, Tables 3, 4, 10, 13, 21), ST AN5276, the EM4095 fact sheet and EM AN404, TDK and Wurth ferrite notes and the TSOP and TSAL pages, opened 2026-12-02; `docs/hardware/part-selection-t1.md` §3 to §5; `docs/mechanical/t1-enclosure.md` §3 and §7.2. Not re-opened for this ADR.
