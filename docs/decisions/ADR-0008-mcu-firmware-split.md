# ADR-0008: MCU firmware split: secure bare-metal enforcement core plus non-secure Zephyr

- Status: Proposed, for the architecture gate
- Date: 2026-12-02
- Decider: Matthew at the architecture gate (G2), on chief-architect's recommendation. Prepared by firmware-engineer (WP-020, `docs/firmware/architecture.md` Appendix A.1)

## Context

REQ-419 puts the tool radios, the confirm button, the TX limits, the view-only and provenance rules and the update path beyond the reach of apps, the Navi, Linux and USB hosts. REQ-002 wants one firmware code base across tiers; REQ-507 wants reproducible builds. ADR-0003 gives an MCU with TrustZone. The choice fixes the trusted code base and every driver's home, so it is hard to reverse.

## Options considered

| Option | Pros | Cons | Cost and risk |
|---|---|---|---|
| **Secure bare-metal, event-driven C11 core plus non-secure Zephyr behind a thin OS layer (chosen)** | The legal and safety claim rests on a small, host-testable code base; the TrustZone controller faults any non-secure access to secured peripherals; Zephyr supplies USB, FAT, drivers and tooling | Two images; a Zephyr non-secure build with a custom secure image is unproven here; steep learning curve (device tree, Kconfig, west) | Phase 3 spike decides; FreeRTOS fallback |
| Secure core plus non-secure FreeRTOS | Small MIT kernel | USB, file system and loader glue are ours to write | More code to own |
| One image, one RTOS, MPU only | One image | Larger trusted base; weaker REQ-419 claim | Cheap now, hard to defend |
| Rust on both sides | Memory safety | No bench experience; new drivers for CC1101 and ST25R3916B | Highest schedule risk |

Licences: Zephyr Apache-2.0 and ThreadX MIT are ASSUMPTIONS (documentation not opened); FreeRTOS kernel MIT (licence-file search title, firmware third-party.md).

## Decision

- The secure world owns every emitter (Sub-GHz, NFC reader, 125 kHz, IR, iButton), the header power switches, the confirm GPIO, SPI1 and the display's top layers (ADR-0011), I2C1 and I2C4, the flash controller, keys and the update path. Non-secure code reaches them only through non-secure-callable veneers that stamp the initiator and pass a typed action descriptor to one function, `policy_execute()`.
- No caller names a frequency, a power register, a file path or a command; items are named by IDs the secure world resolves.
- Logic modules (policy, TX table, provenance, gate state machine, chip format, routine runner, link framing, hash log, power state machine) are RTOS-free C, built and tested on a host.
- Non-secure world: Zephyr behind `osal`. FreeRTOS is the named fallback.
- Phase 3 spike on a U5 dev kit decides it: a secure image owning one GPIO and one SPI behind one veneer; a non-secure Zephyr image that calls it and faults on touching secured peripherals; USB CDC and FAT in the non-secure image; flash writes to the staging slot from the secure image while the non-secure image runs. Any failure of the first two steps with Zephyr moves the non-secure world to FreeRTOS.

## Consequences

- Apps use only the versioned veneer API (REQ-504). Table 8.4a is a constant matrix in `policy`, one host test per cell (REQ-172).
- On the MCU, the Navi and Linux arrive over the same link and are one initiator class (`LINK`); the claimed label is shown in prompts and logs only (requirements 1.0.2, Table 8.4a notes).
- The firmware architecture's Table 8.4a numbering (A12 for cloud off) is out of date: requirements 1.0.1 and 1.0.2 are authoritative (A12 header power and SPI flash; A13 cloud off). firmware-engineer aligns it.
- A non-TrustZone MCU keeps the module list but weakens the claim (firmware architecture §5.4).
- Target toolchain and SDK versions are pinned when the spike picks them (REQ-507).

## Sources

`docs/firmware/architecture.md` §1 to §5, §11, §13 and Appendix A.1 (citing the ST STM32U585 product page https://www.st.com/en/microcontrollers-microprocessors/stm32u585vi.html and the Zephyr Nucleo-WB55RG board page, opened 2026-12-02); `docs/firmware/third-party.md` §2. Not re-opened for this ADR.
