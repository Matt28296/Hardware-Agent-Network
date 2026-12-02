# ADR-0016: Compute-interface form and the T2/T3 platform direction (REQ-011; AA-2, AA-3)

- Status: Proposed, for the architecture gate
- Date: 2026-12-02
- Decider: Matthew at the architecture gate (G2), on chief-architect's recommendation (processors are a core architecture choice; this sets a direction, not a T2/T3 part). Built from embedded-linux-engineer's WP-007 and electrical-lead's WP-019

## Context

- REQ-011: before the T1 EVT gate, the compute interface (requirements §7.3 item 3) is specified in `docs/interfaces/`: its form, rails and limits, signals, the REQ-505 link and the mechanical envelope. §7.3 lists three forms: one board with optional population, a stacked compute board, or a module connector.
- AA-2: the Linux domain sits on a compute module (SoM) on a carrier for early revisions. AA-3: T2 and T3 use one Linux platform family. WP-007 found: the price-anchor module (Radxa CM4, RK3576, 6 TOPS NPU) brings out one Gigabit Ethernet port and shares its USB 3 and PCIe lanes, so T3 needs a USB 3 hub and a second Ethernet controller on the carrier, or another module that exposes both MACs; RK3576 itself reaches the full T3 list on the Flipper One; the RK3576 NPU needs the vendor RKNPU and RKLLM stack until the mainline driver supports it.
- T2 and T3 need a 2.8 in display (REQ-250), larger cells and larger enclosures (REQ-351); the T1 board is 45 x 105 mm and already full (ADR-0012).

## Options considered

| Option | Pros | Cons | Cost and risk |
|---|---|---|---|
| 1. One board design with optional population (T1 is the T2 board without compute parts) | One layout | T1's outline, display and cell do not fit T2 or T3, and the reverse | Rejected |
| 2. The T1 board reused in T2 and T3 under a stacked compute board | Physical reuse; would support REQ-009 | T1's 2.0 in display fails T2 and T3's 2.8 in (REQ-250); the stack fixes T2 and T3 enclosures around a T1 outline | Rejected unless REQ-250 changes |
| **3. Tier-specific T2 and T3 carrier boards that reuse the T1 MCU-domain schematic sheets unchanged, with the SoM on its connectors (chosen)** | One proven MCU-domain circuit and one firmware (REQ-002); each tier's layout fits its own enclosure; T1 stays simple | The MCU domain is laid out again per tier; RF tuning repeats per enclosure (it would anyway) | Re-layout per tier |
| 4. A small "core module" (MCU and tool-radio ICs) that plugs into each tier's carrier | Most physical reuse | RF feeds and coils cross a connector; more connectors for a first-time builder | Revisit at T2 architecture |

## Decision

1. **Form:** option 3. The compute interface is the defined set of signals and rails between the MCU-domain sheets and the SoM side of a T2 or T3 carrier. T1 implements its side by reserving seven MCU pins (USART2 TX, RX, RTS, CTS; Linux power enable; Linux reset; wake) and bringing them to test pads; there is no compute connector on T1. During T1 EVT the USB tether to the Navi dev kit stands in for the link (REQ-514).
2. **Interface rules** (electrical-lead writes `docs/interfaces/compute-interface.md` before the T1 EVT gate): the REQ-505 link on a UART with hardware flow control (or SPI, chosen with embedded-linux-engineer); MCU-driven Linux power enable and Linux reset; a Linux-to-MCU wake line that is an interrupt input only; the MCU switches the Linux rails (REQ-005, 513). **No line from the Linux domain reaches the MCU's reset, boot strap (BOOT0), SWD or debug UART** (REQ-419(e)); the SoC's own USB recovery button stays local to the SoC (REQ-512). Security settings (region, keys, cloud mode, debug unlock, PIN) live in the MCU's secure storage; Linux reads them over the link and cannot write them.
3. **T2/T3 platform direction:** RK3576 family (AA-3 holds at SoC level). A Radxa CM4-class RK3576 SoM on the carrier is the reference (AA-2 holds for T2). For T3, AA-2 holds only with a USB 3 hub and a second Ethernet controller on the carrier, or with a module that exposes both MACs (MYiR, Forlinx and Firefly RK3576 modules to be checked); an RK3588S module (Radxa CM5) is the T3 fallback. The module is chosen at the T2 architecture step, after WP-006's benchmark on the dev kit and WP-007's follow-up lookups.
4. **Navi dev kit for Proto-A:** Radxa ROCK 4D, 8 GB (6 GB fallback), RK3576, pending Matthew's approval in PR-002 Part C.

## Consequences

- REQ-009 (Could) is not supported; recorded, not pursued.
- REQ-101: the vendor-kernel path (pinned vendor BSP plus out-of-tree NPU driver, mainline move tracked) is documented before T2 EVT; RKNPU and RKLLM go in the licence register (ASSUMPTION: proprietary runtime).
- The §9.1 T3 range is used only with the carrier silicon added and the module price refreshed (REV-001 F31); the anchor price dates from 2025-09.
- T2 and T3 power (larger cell, USB PD as a Should, Linux rails) and T3 fanless thermal feasibility (REQ-358) are not yet studied; they belong to the T2 architecture step.

## Sources

`docs/linux/platform-survey.md` §1, §3 to §7 and §10, citing the Radxa CM4 product brief and schematic v1.20, the ROCK 4D product brief, CNX Software (Flipper One I/O, 2026-11-18) and the LKML RK3576 NPU RFC (P1 to P16), opened 2026-12-02; `docs/interfaces/t1-buses.md` §1 and §7 (reserved pins); `docs/firmware/architecture.md` §5.5 and §8; requirements §7.3 and REQ-011.
