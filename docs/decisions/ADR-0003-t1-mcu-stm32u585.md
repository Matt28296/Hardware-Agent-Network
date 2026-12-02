# ADR-0003: T1 MCU is the radio-free STM32U585ZIT6 (LQFP144)

- Status: Proposed, for the architecture gate
- Date: 2026-12-02
- Decider: Matthew at the architecture gate (G2), on chief-architect's recommendation. Prepared by electrical-lead as ADR-T1-01 (WP-019); firmware-engineer's design assumes it (WP-020)

## Context

The T1 MCU holds the enforcement boundary (REQ-419), drives every tool radio and the UI, and is the always-on processor on every tier (REQ-004). WP-015 costed the STM32WB55RGV6, which has a built-in 2.4 GHz radio (Bluetooth LE 5.4, IEEE 802.15.4, up to +6 dBm, REV-002 F48). On the T1 board that radio would be an uncertified transmitter, and T1 has no Bluetooth requirement (Table 8.2a). Digi-Key showed it at stock 0 with a 52-week lead (risk R-01). The choice is hard to reverse: it fixes the footprint, the boot and debug path, the firmware port and the security model.

## Options considered

| Option | Pros | Cons | Cost and risk |
|---|---|---|---|
| A. STM32WB55RGV6, chip-down | Same family as the Flipper Zero; 256 KB RAM | Uncertified 2.4 GHz transmitter on the board (F48), kept off only by firmware; no stock at Digi-Key, 52-week lead; no room for a full framebuffer or A/B firmware slots (firmware architecture Appendix C) | Supply risk red (R-01) |
| B. STM32WB5MMG certified module | Certified radio (FCC and ISED IDs per rf-plan §9) | T1 needs no Bluetooth; LGA86 with an integrated antenna and keep-outs on a crowded board; 256 KB RAM; price and stock not read | Fallback only if Flipper firmware compatibility were needed (O-6) |
| **C. STM32U585ZIT6, LQFP144 (chosen)** | No radio, so REQ-400's default deny has nothing to guard; Cortex-M33 at 160 MHz with TrustZone, 2 MB flash, 786 KB SRAM, AES, PKA, HASH, TRNG; 114 I/O against a 97-pin budget; Stop 2 about 3.9 uA with SMPS; stocked by two or more distributors | No Flipper firmware compatibility (O-6's default copies none anyway); LQFP144 needs about 22 x 22 mm of a tight board; stock is thin (270 at Mouser, 270 at ST direct; Avnet Silica 120; EBV 41,340 with a minimum order of 60); qty-1 price not read (CAD 16.00 ESTIMATE) | Low technical risk; supply watch needed |

LQFP100 (about 79 I/O) fails the pin budget by 18; UFBGA packages need X-ray inspection and are not proposed for a first build (part-selection-t1.md §2.3).

## Decision

T1 uses the STM32U585ZIT6 in LQFP144. No radio-bearing MCU is used on T1. The same MCU is the T2 and T3 MCU-domain processor unless a later ADR changes it.

## Consequences

- No 2.4 GHz row is needed in the TX limits table; rf-plan's pi network P2 on the WB55 RF pin is dropped.
- TrustZone makes the secure/non-secure firmware split of ADR-0008 possible; without it the claim falls back to an MPU split (firmware architecture §5.4).
- Buy the EVT quantity (5 units plus spares) in one order at Mouser or ST direct when the schematic freezes; re-check stock at each purchase request. Risk R-01 is replaced by a thinner supply risk on this part.
- PR-002 line A1 (NUCLEO-WB55RG) no longer matches the T1 MCU; a U5 dev kit (NUCLEO-U575ZI-Q or B-U585I-IOT02A, firmware architecture §4.3; price and stock not read) replaces it, through program-manager and Matthew's approval.
- Open checks for firmware-engineer before schematic freeze: ROM bootloader USB DFU (AN2606, not read: ASSUMPTION), flash page size (8 KB assumed), EXTI line budget (16 lines, t1-buses.md §4), I2C4 pins 5 V tolerant.
- Flipper firmware reuse (O-6) would need a port to a different MCU; see ADR-0018.

## Sources

Facts are quoted from `docs/hardware/part-selection-t1.md` §1, §2.1 to §2.5 and §10 (ADR-T1-01), which cites the STM32U585 datasheet (Mouser copy https://www.mouser.com/pdfDocs/stm32u585ai.pdf, Features p1-2, Tables 30, 31, 53, 55), ST product pages and distributor pages opened 2026-12-02; `docs/interfaces/t1-buses.md` §7 (pin budget); `docs/firmware/architecture.md` §2, §5.4 and Appendix C; REV-002 F48. Not re-opened for this ADR.
