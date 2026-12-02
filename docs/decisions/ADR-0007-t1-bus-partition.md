# ADR-0007: T1 bus partition: three isolated I2C buses and one shared RF SPI bus

- Status: Proposed, for the architecture gate
- Date: 2026-12-02
- Decider: Matthew at the architecture gate (G2), on chief-architect's recommendation. Prepared by electrical-lead as ADR-T1-05 (WP-019)
- Reversible: no, once the board is laid out

## Context

The chip-slot contacts (REQ-220) give a future active chip, or a short, electrical access to an MCU bus. If that bus also carries the register-programmed charger or fuel gauge, a chip could change charge limits, which REQ-314 forbids (REV-002 F49). The header buses face arbitrary accessories. Partitioning is hard to reverse once the board is laid out.

## Options considered

| Option | Pros | Cons | Cost and risk |
|---|---|---|---|
| **Separate I2C peripherals and nets for power, slot and header; one SPI bus for both RF chips (chosen)** | A chip or accessory can reach no charger or gauge register by any wire; the STM32U585 has the four I2C and three SPI controllers this needs | Every I2C and SPI controller is used; a fourth SPI user needs OCTOSPI or sharing; the shared RF bus must be serialised | No extra parts |
| Shared I2C for slot and header, private power bus | Frees one controller | A header fault can disturb a future active chip | Marginal saving |
| I2C isolator between slot and a shared bus | One bus | An extra part; isolation depends on it | Cost and area |
| Separate SPI buses for Sub-GHz and NFC | No sharing | Not enough SPI controllers after display and header | Not possible without OCTOSPI |

## Decision

- I2C1: private power bus (BQ25896 at 0x6B, MAX17048 at 0x36), connected to nothing else, pull-ups to 3V3_MAIN.
- I2C4: chip-slot bus, pull-ups to the switched VSLOT only, ESD, series resistors and one isolation-switch channel per line (ADR-0006: open whenever the MCU is unpowered, because an FT pin is limited to 4.0 V with VDD at 0), 5 V-tolerant pins (ASSUMPTION, checked against the pin table in Phase 4).
- I2C3: header bus, pull-ups to the switched 3V3_HDR.
- SPI1: display. SPI2: CC1101 and ST25R3916B with separate chip selects and IRQ lines, both chip selects pulled high to 3V3_RF, a reserved third chip select for a second CC1101 (ADR-0015 fallback). SPI3: header.
- SDMMC1 4-bit: microSD. USB OTG FS: USB-C data to the MCU only. USART3: debug console. USART1: header. USART2 with RTS and CTS: reserved for the compute interface (ADR-0016).

## Consequences

- No firmware path may forward slot data into I2C1 transactions (firmware architecture §9; threat model CH-8).
- The secure world owns SPI2 and serialises it; the RF arbiter (ADR-0014, REQ-321) also serialises emissions.
- Tests (t1-buses.md §6): slot lines unpowered with SLOT_EN low; slot lines shorted to GND and 5 V leave I2C1 traffic and charge current unchanged, with the device on and with it off (ADR-0006 tests 1 to 5); a bus-master test chip writing to 0x6B on I2C4 changes nothing on I2C1.

## Sources

`docs/interfaces/t1-buses.md` §1 to §7; `docs/hardware/part-selection-t1.md` §8.2 and §10 (ADR-T1-05), citing the STM32U585 datasheet Features p1-2 (peripheral counts), the BQ25896 datasheet Sec 6 and 9.4 (address 0x6B) and the MAX17048 datasheet p16 (0x6C/0x6D, so 7-bit 0x36), opened 2026-12-02; REV-002 F49. Not re-opened for this ADR.

## Revisions

- 2026-12-02, revision 2 (WP-018 r2; REV-003 R3-F03, F17): the slot lines pass the isolation switches of ADR-0006; the device-off test added; reversibility stated.
