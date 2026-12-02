# ADR-0012: T1 system architecture: one always-on MCU domain holds every tool and the enforcement boundary (AA-1)

- Status: Proposed, for the architecture gate
- Date: 2026-12-02
- Decider: Matthew at the architecture gate (G2), on chief-architect's recommendation (WP-018)
- Reversible: no. It fixes what every later tier inherits

## Context

AA-1 assumed two domains: an always-on MCU domain on every tier, plus a Linux domain on T2 and T3, as in the Flipper One. REQ-004 keeps every T1 function working with Linux off; REQ-419(a) puts the tool radios and emitters on the MCU only; D-02 builds T1 first as the shared core board. Risk R-19 (program rule: one new risk per board revision) says an EVT board with several unproven custom blocks needs an explicit exception in an ADR. The partition is hard to reverse: it fixes what every later tier inherits.

## Options considered

| Option | Pros | Cons | Cost and risk |
|---|---|---|---|
| **A. One always-on MCU domain owns UI, power control, every tool radio and emitter, the confirm button and every limit; T2 and T3 add a Linux domain that reaches the tools only through the MCU (chosen)** | One enforcement point for every tier; T1 is the MCU domain alone, with no Linux power or high-speed design; matches the Flipper One's MCU-plus-Linux split | The MCU is busy (104 of 113 pins after REV-003, three SPI and four I2C controllers used) | Low |
| B. MCU plus a separate radio co-processor for the tool radios | Offloads real-time radio work | The enforcement boundary splits across two processors; more firmware and pins | More parts and trust surface |
| C. Tools driven by the Linux processor | One processor on T2 and T3 | Fails REQ-004 and REQ-419(a); no T1 | Rejected |
| EVT scope 1. Every block on the first T1 board, isolated by design and brought up one at a time (chosen) | One board run; Proto-A proves each block first | Several new custom blocks on one board (R-19) | Accepted exception, below |
| EVT scope 2. Two EVT spins (core first, RF second) | One new risk per board | One more run and about CAD 300 to 800 [A]; RF verification is legally limited to conducted tests anyway (REQ-417) | Slower, costlier |

## Decision

- AA-1 holds. T1 is the MCU domain alone: STM32U585 (ADR-0003), UI, power (ADR-0013), Sub-GHz, NFC, 125 kHz, IR, iButton, GPIO header, microSD and USB device, with the enforcement boundary in the MCU's secure world (ADR-0008). On T2 and T3 the same MCU domain stays always-on and owns the Linux domain's power (REQ-005, 513).
- Every switched rail (radio, 125 kHz, display, microSD and IR receiver, both header outputs, slot contacts) defaults off through a pull-down on its enable, so a reset or brown-out leaves no transmitter powered (REQ-320). The tool-activity LED is driven by an OR of hardware transmit-enable signals and a firmware flag, with readback to the MCU (REQ-256; which radio outputs can feed it is confirmed by rf-engineer at schematic time).
- **R-19 exception accepted:** the T1 EVT board carries the custom Sub-GHz, NFC and 125 kHz front ends and the charger and power path together. Conditions: each block is proved on a dev kit in Proto-A first; each has its own switched rail with a 0 ohm or shunt link (REQ-553), pi-network and 0 ohm footprints on RF paths and a test connector or coil-flex connector; at least two of the five EVT boards are assembled with the RF front ends not fitted, so power, MCU and UI are brought up first; then one radio at a time, conducted only until REQ-417 is met (`docs/test/proto-a-bring-up.md` order).

## Consequences

- The T1 board area is the largest layout risk (about 4,600 to 6,200 mm2 needed against about 5,400 mm2 available, mechanical-engineer's rough check): a placement feasibility study runs before schematic freeze, with the fallback order and the measurement rule in `docs/architecture.md` (decision X-12). The REV-003 fixes add to the pressure: Zone A at 15 mm instead of 12.5 mm (about 88 mm2, ADR-0015), the header and slot isolation switches with their 3V3_ISO load switch (about 72 mm2, ADR-0006) and, if the area allows, unpopulated footprints for a discharge cut-off comparator (ADR-0013).
- If the placement study lands on fallback 2 (a second board stacked in the spare thickness, with a board-to-board connector) or fallback 3 (a wider body), this ADR is amended and taken back to Matthew: the R-19 conditions above assume one board, and a second board adds another unproven block (REV-003 R3-F24).
- T2 and T3 reuse the MCU-domain schematic sheets and firmware, not the T1 board itself (ADR-0016).
- REQ-009 (Could: upgrade a T1 to T2 by adding compute hardware without replacing the main board) is not supported by this architecture; recorded, not pursued.

## Sources

`docs/hardware/block-diagram.md` §1, §2 and §5; `docs/interfaces/t1-buses.md` §7; `docs/firmware/architecture.md` §3, §5 and §12; `docs/mechanical/t1-board-outline.md` §7 item 4; `docs/risks.md` R-19; `docs/PROJECT_BRIEF.md` (Flipper One's MCU-plus-Linux split, from its cited sources).

## Revisions

- 2026-12-02, revision 2 (WP-018 r2; REV-003 R3-F08, F17, F24): pin count corrected (was 97 of 114); board-area pressure from the REV-003 fixes added; amendment rule for fallbacks 2 and 3 added; reversibility stated.
