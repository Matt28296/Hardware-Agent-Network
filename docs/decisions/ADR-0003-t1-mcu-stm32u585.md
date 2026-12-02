# ADR-0003: T1 MCU is the radio-free STM32U585ZIT6 (LQFP144, LDO variant)

- Status: Proposed, for the architecture gate (revision 2 after REV-003: figures corrected, decision unchanged)
- Date: 2026-12-02 (revision 2 the same day)
- Decider: Matthew at the architecture gate (G2), on chief-architect's recommendation. Prepared by electrical-lead as ADR-T1-01 (WP-019) and part-selection §2.6 (REV-003 R3-F08); firmware-engineer's design assumes it (WP-020)
- Reversible: no. It fixes the footprint, the boot and debug path, the firmware port and the security model

## Context

The T1 MCU holds the enforcement boundary (REQ-419), drives every tool radio and the UI, and is the always-on processor on every tier (REQ-004). WP-015 costed the STM32WB55RGV6, which has a built-in 2.4 GHz radio (Bluetooth LE 5.4, IEEE 802.15.4, up to +6 dBm, REV-002 F48). On the T1 board that radio would be an uncertified transmitter, and T1 has no Bluetooth requirement (Table 8.2a). Digi-Key showed it at stock 0 with a 52-week lead (risk R-01).

## Options considered

| Option | Pros | Cons | Cost and risk |
|---|---|---|---|
| A. STM32WB55RGV6, chip-down | Same family as the Flipper Zero; 256 KB RAM | Uncertified 2.4 GHz transmitter on the board (F48), kept off only by firmware; no stock at Digi-Key, 52-week lead; no room for a full framebuffer or A/B firmware slots (firmware architecture Appendix C) | Supply risk red (R-01) |
| B. STM32WB5MMG certified module | Certified radio (FCC and ISED IDs per rf-plan §9) | T1 needs no Bluetooth; LGA86 with an integrated antenna and keep-outs on a crowded board; 256 KB RAM; price and stock not read | Fallback only if Flipper firmware compatibility were needed (O-6) |
| **C. STM32U585ZIT6, LQFP144, LDO variant (chosen)** | No radio, so REQ-400's default deny has nothing to guard; Cortex-M33 at 160 MHz with TrustZone, 2 MB flash, 786 KB SRAM, AES, PKA, HASH, TRNG; **113 I/O** against a 105-pin budget (8 spare after REV-003a's HDR_ISO_EN); Stop 2 9.05 uA at 25 C and 3.0 V with 8 KB SRAM2 retained; stocked by two or more distributors | No Flipper firmware compatibility (O-6's default copies none anyway); LQFP144 needs about 22 x 22 mm of a tight board; stock is thin (270 at Mouser, 270 at ST direct; Avnet Silica 120; EBV 41,340 with a minimum order of 60; Digi-Key.ca none, 52-week lead) | CAD 22.83 at qty 1 and 17.91 at qty 10 (Digi-Key.ca table); low technical risk; supply watch needed |
| C'. STM32U585ZIT6Q, the SMPS variant | Stop 2 3.90 uA, about 5 uA less | 111 I/O (7 spare); an extra step-down converter, its inductor and capacitors next to the radios; a different pinout, so it cannot be swapped onto the same footprint later | Same price table, also zero stock at Digi-Key.ca |

- **LQFP100** (82 I/O, or 79 on the SMPS variant) fails the 104-pin budget by 22 or 25; it still fails by 13 with the seven reserved compute-interface pins and the two optional pins removed.
- **UFBGA packages** need X-ray inspection and are not proposed for a first build (part-selection §2.3).

## Decision

- T1 uses the **STM32U585ZIT6** in LQFP144, the LDO variant without the Q suffix (part-selection §2.6).
- The SMPS variant's 5 uA standby saving is about 2.5% of the standby total, against an 11-times margin on REQ-305's 14 days, and it would cost two I/O, an inductor and a converter near the radios. Revisit at DVT only if standby life becomes the constraint.
- No radio-bearing MCU is used on T1. The same MCU is the T2 and T3 MCU-domain processor unless a later ADR changes it.

## Consequences

- No 2.4 GHz row is needed in the TX limits table; rf-plan's pi network P2 on the WB55 RF pin is dropped.
- TrustZone makes the secure/non-secure firmware split of ADR-0008 possible; without it the claim falls back to an MPU split (firmware architecture §5.4).
- **Pin budget (t1-buses §7): 104 of 113 used.**
  - REV-003 added seven pins: iButton 2, isolation-switch enable 1, interlock sense 3, charge-window status 1.
  - The shielded-enclosure fixture sense (ADR-0014) and an optional 5V_LF fault input would leave 7.
  - EXTI uses 16 of 16 GPIO lines unless three sources are polled; the new status inputs are polled.
- **Purchasing.** Buy the EVT quantity (5 units plus spares) in one order at Mouser or ST direct when the schematic freezes, and re-check stock at each purchase request. Risk R-01 is replaced by R-26 (thin supply).
- **PR-002 line A1** is now an STM32U585 kit (B-U585I-IOT02A), through program-manager and Matthew's approval; its on-board Wi-Fi and Bluetooth modules stay unpowered (R-37).
- **Checks.**
  - Closed by REV-003, from DS13086 (R3-F21): the ROM bootloader supports USB FS DFU (§3.7 p.31), and flash is 128 pages of 8 KB per bank (§3.4 p.24).
  - Still open for firmware-engineer and electrical-lead before schematic freeze: ROM bootloader behaviour with TrustZone on and the readout levels (AN2606, RM0456 unread); I2C4 and slot pins on FT pins (Phase 4 check against Table 27).
- Flipper firmware reuse (O-6) would need a port to a different MCU; see ADR-0018.

## Sources

- `docs/hardware/part-selection-t1.md` §1, §2.1 to §2.6 and §10 (ADR-T1-01). It cites the STM32U585 datasheet DS13086 Rev 2 (Mouser copy https://www.mouser.com/pdfDocs/stm32u585ai.pdf: Features pp.1 to 2, Tables 30, 31, 53 and 55), ST product pages and distributor pages opened 2026-12-02.
- `docs/interfaces/t1-buses.md` §4 and §7 (revised for REV-003); `docs/firmware/architecture.md` §2, §5.4 and Appendix C; REV-002 F48.
- REV-003 R3-F08 and R3-F21: DS13086 Table 2 p.19 (113 and 111 GPIO in LQFP144), ordering information p.322 ("Q = Dedicated pinout supporting SMPS step-down converter"), §3.4 p.24 and §3.7 p.31, as read by design-review-board on 2026-12-02. electrical-lead could not retrieve Table 2 in the fix round and uses REV-003's reading.
- None of these sources was re-opened for this ADR.

## Revisions

- 2026-12-02, revision 2 (WP-018 r2; REV-003 R3-F08, F21):
  - I/O corrected from 114 to 113; pin budget corrected from 97 to 104.
  - Stop 2 corrected from 3.9 uA (SMPS) to 9.05 uA, for the part number chosen; the ZIT6/ZIT6Q choice recorded.
  - Price corrected from a CAD 16.00 ESTIMATE to the Digi-Key.ca table.
  - DFU and the 8 KB page closed from REV-003's reading.
