# T1 bus map and MCU pin budget (WP-019)

- Owner: electrical-lead. Date: 2026-12-02. Phase 2 (Architecture). Status: **proposal for the architecture gate.** MCU: **STM32U585ZIT6** (LDO variant, no Q suffix), LQFP144, **113 I/O** (datasheet DS13086 Rev 2 Table 2 p19 "GPIOs (legacy/SMPS)": LQFP144 113 / 111, as read by REV-003 R3-F08; the 114 in earlier drafts came from a distributor page). SMPS variant ZIT6Q rejected: `docs/hardware/part-selection-t1.md` section 2.6. **Revised 2026-12-02 for REV-003 R3-F03, F08, F12 and REV-003a R3a-F01** (isolation switches on a load-switched 3V3_ISO rail: one more MCU output, HDR_ISO_EN; slot DETECT sensed by a P-FET around the switches; used 105 of 113, spare 8; no GPIO EXTI line added).
- This is a function-level budget. Exact port pins are chosen in Phase 4 (schematic) against the datasheet pin table (Table 27), which I did not read for LQFP144; `docs/interfaces/pinmap.md` follows then. Peripheral counts come from the STM32U585 datasheet Features (p1-2): 3 SPI, 4 I2C, 6 U(S)ART incl. 1 LPUART, 2 SDMMC, 1 USB OTG FS, 2 comparators, 2 op-amps. Pin-level alternate functions marked ASSUMPTION are from memory.
- Arithmetic: `/tmp/t1calc2/pins.py` (Python, run with `python3 -I`).
- Related: `docs/hardware/block-diagram.md`, `docs/hardware/power-architecture.md`, `docs/hardware/rf-plan.md`. The compute interface (REQ-011) is **not** specified here; 7 MCU pins are held for it.

## 1. Bus summary

| Bus | MCU peripheral | Devices | Speed target | Notes |
|---|---|---|---|---|
| Display | SPI1, write only | ST7789V panel | at least 24.6 MHz for 20 fps full frame (arithmetic below); panel and MCU limits not read: ASSUMPTION | CS, D/C, RESET, TE (optional), backlight PWM |
| RF SPI | SPI2 | CC1101, ST25R3916B | 10 MHz max each (CC1101 datasheet Sec 10 p29; ST25R3916B page: SPI to 10 Mbit/s) | shared SCK, MOSI, MISO; own CS and IRQ lines |
| Header SPI | SPI3 | accessories (REQ-073 SPI flash read/write) | per accessory | ESD array, 330 ohm series, then the isolation switch on 3V3_ISO (part-selection 8.3, 8.4) |
| Power I2C | I2C1 | BQ25896 0x6B, MAX17048 0x36 | 100-400 kHz | **private**: no other device, no connector |
| Header I2C | I2C3 | accessories (REQ-073 I2C scanner) | per accessory | header only |
| Slot I2C | I2C4 | chip-slot contacts | 100 kHz | own bus, own power (F49); SDA and SCL pass the isolation switch (R3-F03); DETECT does **not** (P-FET sense, R3a-F01) |
| microSD | SDMMC1, 4-bit | microSD | per SD mode | card-detect on EXTI; 3V3_SD switched |
| USB | USB OTG FS (device) | USB-C | 12 Mbit/s | CDC (tether REQ-514, logs REQ-557), MSC (REQ-080 export), HID (REQ-076); composite is firmware's design |
| Debug UART | USART3 | J_DBG header | 115200 or more | REQ-550, 554 |
| Header UART | USART1 | header pins | per accessory | REQ-073 USB-to-UART bridge |
| Reserved UART | USART2 with RTS and CTS | compute interface | none on T1 | held for REQ-011 |
| 1-Wire | 3 pins: OW_DRV (N-FET pull-down gate), OW_SENSE (divider into comparator input), OW_PU_N (switched pull-up) | iButton contact | standard speed, 16.3 kbit/s class (DS1990A Sec timing: slot 61 us min, reset 480 us) | REQ-067; circuit and proof in part-selection 8.5 (R3-F12) |
| IR | timer PWM and capture | IR LED driver, 38 kHz receiver | 38 kHz carrier | REQ-063 |
| 125 kHz | GPIO and timer capture | EM4095 (SHD, MOD, DEMOD_OUT, RDY_CLK), emulation FET | carrier set by EM4095's PLL | rf-plan D-RF4 |

Display arithmetic: a full frame is 240 x 320 x 16 bit = 1.2288 Mbit. At 20 MHz that takes 61.4 ms (16 fps); at 25 MHz 49.2 ms (20.3 fps); at 40 MHz 30.7 ms (32.6 fps). So 20 fps over the full screen needs at least 24.6 MHz. The Navi spec redraws only the companion region (about 4.6 Mbit/s at 20 fps, t1-scripted-navi.md section 9.2), which a 10 MHz clock would carry; the full-screen figure is the upper bound for animated menus.

## 2. SPI chip selects and addresses

| Bus | CS signal | Device | Mode |
|---|---|---|---|
| SPI1 | CS_LCD | ST7789V | write only; D/C line separate (4-wire) |
| SPI2 | CS_SUBG | CC1101 | mode 0 (ASSUMPTION: standard); GDO0 and GDO2 are separate lines |
| SPI2 | CS_NFC | ST25R3916B | mode 1 per ST driver (ASSUMPTION; datasheet not opened) |
| SPI2 | CS_SUBG2 (reserved) | second CC1101 if rf-engineer takes option B (rf-plan D-RF1) | uses 1 spare pin |
| SPI3 | header pin | accessory | set by the app |

Both RF devices on one bus means the arbiter (rf-plan D-RF7) must also serialise bus use, and both CS lines must default high (pull-ups on the MCU side are not enough while the MCU resets: add 100 kohm pull-ups on both CS lines to 3V3_RF so a powered-off chip is not driven through its protection diodes: ASSUMPTION, power-engineer and rf-engineer confirm).

## 3. I2C addresses

| Bus | Address (7-bit) | Device | Source |
|---|---|---|---|
| I2C1 | 0x6B | BQ25896 charger | BQ25896 datasheet Sec 6 p4, Sec 9.4 p32 |
| I2C1 | 0x36 | MAX17048 gauge | datasheet p16: 0x6C write / 0x6D read, fixed |
| I2C1 | all others | none: keep free | private bus |
| I2C3 | none fixed | header accessories | any address; scanner REQ-073 |
| I2C4 | none fixed | chip-slot chips | any address; ASSUMPTION: first chips are NFC only, so the bus is idle |

Pull-ups: I2C1 to 3V3_MAIN (4.7 kohm, ASSUMPTION; the gauge supply is 2.5-4.5 V from BAT, open-drain so no conflict); I2C4 to **VSLOT** only; I2C3 to 3V3_HDR so header lines float low when the header is off. Series resistor on I2C3 and I2C4 per the ADR-T1-04 footprint.

## 4. Interrupts, wake sources and the EXTI limit

Wake from Stop 2 comes from EXTI or a wake-up pin. STM32 EXTI has **16 GPIO lines (EXTI0-15), and each line takes one pin number from one port at a time** (ASSUMPTION: general STM32 architecture; the reference manual RM0456 was not opened). Sixteen sources need 16 distinct pin numbers (for example PA0, PB1, PC2, PD3, ...), which constrains Phase 4 placement.

| # | Signal | Source | Active | Wake from Stop 2 | Note |
|---|---|---|---|---|---|
| 1-5 | D-pad up, down, left, right, OK | buttons | low | yes | 5 lines |
| 6 | Back | button | low | yes | |
| 7 | Confirm | button | low | yes | wired to the MCU only (REQ-419b) |
| 8 | Power | button, also BQ25896 QON | low | yes | QON leaves ship mode (power-architecture) |
| 9 | NFC_IRQ | ST25R3916B | high (ASSUMPTION) | yes | low-power card detection |
| 10 | GDO2 | CC1101 | per config | no | timer capture while receiving |
| 11 | CHG_INT | BQ25896 | low | yes | |
| 12 | GAUGE_ALRT | MAX17048, open drain | low | yes | |
| 13 | CHG_PG | BQ25896 | | optional | may be polled |
| 14 | SLOT_DETECT | chip slot DET contact through a P-FET sense (3V3_MAIN source, 2.2 Mohm gate pull-up through a Schottky, 2.2 Mohm drain pull-down; part-selection 8.4) | high when a chip's ground strap is on DET | yes, from Stop 2 (the isolation switches are off in standby, so DET bypasses them); **not from ship mode** | REQ-213; 0 uA with no chip, about 3 uA seated; the rf-plan D-RF5 slot switch may pull the same node |
| 15 | SD_CD | microSD socket | low | optional | may be polled |
| 16 | TX_READBACK | TX-active OR gate | high | no | may be polled |

| 17 | CHG_WIN_OK | charge-window comparator (ADR-0013) | high = charging allowed | no | polled; costs one input pin (R3-F08 c) |
| 18-20 | INTLK_SUBG, INTLK_NFC, INTLK_LF | conducted-path interlock sense (ADR-0014 decision 3) | static | no | polled at lab-mode entry and before any conducted-only row; 3 input pins |
| 21 | OW_SENSE | iButton divider into a comparator input | edges | yes, by the comparator's own EXTI line | ASSUMPTION: the U585 comparator outputs reach EXTI on dedicated internal lines, not the 16 GPIO lines (RM0456 not opened; confirm in Phase 4). The 1-Wire reset and presence timing (reset low at least 480 us, presence 60-240 us, DS1990A) is met by a comparator interrupt or a timer capture on the same pin |

16 of 16 GPIO EXTI lines if every source in rows 1-16 gets its own EXTI; rows 17-21 add **no** GPIO EXTI line (polled or comparator line). **REV-003a R3a-F01 adds no EXTI line in either route**: HDR_ISO_EN and HDR_BUS_OE are outputs, and SLOT_DETECT is row 14 unchanged (only its source circuit moved). Items 13, 15 and 16 can be polled, which frees 3 lines. No EXTI spare otherwise: mitigation is to wire-OR the five D-pad buttons through diodes to one wake line and read the matrix after waking (costs 5 diodes; firmware-engineer decides).

## 5. Chip selects, enables and strap lines (all default to the safe state)

| Signal | Direction | Default | Effect |
|---|---|---|---|
| RF_EN, LF_EN, LCD_EN, SD_EN, BOOST_EN, HDR3V3_EN, HDR5V_EN, SLOT_EN | MCU out | pull-down, off | switch the rails of block-diagram section 1 |
| HDR3V3_FLT, HDR5V_FLT | in | | fault flags of the TPS2553-class switches; ORed to one input if pins run short |
| HDR_ISO_EN | MCU out | **low (off) by a 100 kohm pull-down** | enable of the 3V3_ISO load switch that powers both isolation switches. High only while the header or slot is wanted; low in standby, ship mode, boot and reset (REV-003a R3a-F01; part-selection 8.4) |
| HDR_BUS_OE | MCU out, **open drain** (low or high-impedance, never driven high) | **high (switches open) by a 100 kohm pull-up to 3V3_ISO** | active-low output enable of both SN74CB3Q3245 isolation switches: low connects the 13 header pins, SDA and SCL to the MCU. Firmware sets it low only after HDR_ISO_EN has been high for at least 2 ms (ASSUMPTION); the pull-up to 3V3_ISO keeps it high through reset, power-up and ship mode, and takes no current while 3V3_ISO is off (33 uA only while enabled and low) |
| OW_PU_N | MCU out | high (off) by a pull-up | gate of the iButton pull-up P-FET (part-selection 8.5) |
| OW_DRV | MCU out | low (off) by a pull-down | gate of the iButton pull-down N-FET |
| BOOT0 | in | pull-down via button to 3V3_MAIN | ROM bootloader (REQ-512; ASSUMPTION per AN2606) |
| NRST | in | pull-up, button | |
| CHG_CE or related | MCU out | per power-engineer | charger enable; hardware default must be safe without the MCU (REQ-314) |
| Rev ID | in | 2 straps | REQ-556 (Should) |

## 6. How the slot's I2C contacts are kept away from the charger and gauge (REV-002 F49)

1. **Separate peripherals and nets.** Slot contacts go to I2C4; charger and gauge are on I2C1. The two buses share no net, no pull-up rail, no MCU pin and no connector.
2. **Slot bus power is off by default.** SDA and SCL pull-ups sit on VSLOT, which is switched by SLOT_EN through a current-limited load switch. With SLOT_EN low the bus is unpowered and floats low.
3. **ESD, series resistors and the isolation switch** on SDA and SCL: contact, then TPD4E05U06, then the series resistor, then one channel of the SN74CB3Q3245 switch (VCC = 3V3_ISO, off in standby and ship mode, Ioff, so open with VDD or VCC at 0), then the MCU pin. DETECT bypasses the switch through a P-FET gate (part-selection 8.4). I2C4 lands on 5 V-tolerant (FT) MCU pins (ASSUMPTION, Phase 4 check against Table 27); SLOT_DETECT is the P-FET drain and sees at most 3V3_MAIN; with the switch the I2C4 pins see more than VDD plus 4.0 V in no state (REV-003 R3-F03: DS13086 Table 30 limit is Min(VDD + 4.0, 6.0), i.e. 4.0 V at VDD = 0). Pull-ups on the MCU pins are off.
4. **No firmware bridge.** firmware-engineer must not expose a path from slot data to I2C1 transactions; security-engineer's threat model (REQ-461) covers active chips. A chip may only add a requirement or hold data (REQ-216, 220, 210).
5. **Hardware backstop for charge limits (REQ-314).** The BQ25896's ILIM resistor ceiling and TS comparator hold with registers at default (power-architecture section 1). So even a firmware bug that wrote the wrong register is bounded; a chip that never reaches the bus cannot try.
6. **Tests (test-engineer, WP-012).** (a) With SLOT_EN low, probe SDA and SCL at the contacts: no voltage. (b) With SLOT_EN high, short SDA and SCL to GND and to 5 V in turn: MCU survives, I2C1 transactions and charge current unchanged. (c) Plug a bus-master test chip that sends BQ25896 writes to 0x6B on I2C4: no change on I2C1 (BQ25896 registers read back as before). (d) Contact current: short VSLOT to GND: the switch limits and reports.

## 7. MCU pin budget

Available: **113 I/O** (STM32U585ZIT6, LQFP144, datasheet Table 2; 111 for the SMPS variant, not chosen). Used: **105** (97 before REV-003, plus 7 new, plus HDR_ISO_EN from REV-003a R3a-F01). Spare: **8** (7%). With the SMPS variant it would be 6. (Route 2 of part-selection 8.4a, the low-current switch on 3V3_MAIN, would not need HDR_ISO_EN: 104 used, 9 spare. Route 1 is recommended.) LQFP100 offers 82 (legacy) or 79 (SMPS) per the same table, so it fails by 22 or 25 (it still fails by 13 with the 7 reserved compute pins and the 2 optional ones, SWO and TE, removed). Each further status input the architect adds costs one spare pin; 7 of the 9 spares would be recovered if the compute-interface pins were released.

Pins added in REV-003: iButton interface 1 to 3 (+2: OW_DRV, OW_SENSE, OW_PU_N); isolation-switch enable HDR_BUS_OE +1; interlock sense +3 (ADR-0014); charge-window status CHG_WIN_OK +1 (ADR-0013). Total +7. **REV-003a R3a-F01 adds HDR_ISO_EN +1** (the load switch that powers the isolation switches). SLOT_DETECT keeps its pin.

| Group | Pins | Items |
|---|---|---|
| Display | 7 | SPI1 SCK, MOSI; CS, D/C, RESET; backlight PWM; TE (optional) |
| microSD | 7 | SDMMC1 CK, CMD, D0-D3; card detect |
| Sub-GHz | 3 | CS, GDO0, GDO2 |
| NFC | 2 | CS, IRQ |
| RF SPI2 shared | 3 | SCK, MISO, MOSI |
| Rail enables | 4 | RF_EN, LCD_EN, SD_EN, BOOST_EN |
| 125 kHz | 6 | SHD, MOD, DEMOD_OUT, RDY_CLK, emulation FET, LF_EN |
| IR | 2 | TX PWM, RX capture |
| iButton | 3 | OW_DRV, OW_SENSE (comparator input), OW_PU_N |
| Buttons | 8 | D-pad x5, Back, Confirm, Power |
| LEDs | 6 | RGB x3, green bring-up, TX-active readback, SW_TX_FLAG |
| Feedback | 2 | vibration, buzzer PWM |
| Power I2C1 | 6 | SCL, SDA, CHG_INT, GAUGE_ALRT, CHG control, CHG_PG |
| Charge window | 1 | CHG_WIN_OK (ADR-0013), polled |
| Interlock | 3 | INTLK_SUBG, INTLK_NFC, INTLK_LF (ADR-0014), polled |
| Chip slot | 4 | I2C4 SCL, SDA, DETECT, SLOT_EN |
| USB | 3 | DM, DP, VBUS sense |
| Debug | 5 | SWDIO, SWCLK, SWO (optional), USART3 TX, RX |
| GPIO header | 19 | 13 user I/O; HDR3V3_EN, HDR5V_EN; HDR3V3_FLT, HDR5V_FLT; HDR_BUS_OE; HDR_ISO_EN |
| Board | 2 | rev ID straps |
| Fixed | 2 | LSE 32.768 kHz (PC14, PC15), not usable as GPIO (ASSUMPTION) |
| Reserved | 7 | compute interface: USART2 TX, RX, RTS, CTS; PWR_EN; RESET; WAKE (REQ-011 spec due before the EVT gate) |
| **Total** | **105** | |

Dedicated pins not counted (ASSUMPTION): NRST, BOOT0, VDD, VSS, VDDA, VBAT, VDDUSB.

Header 13 pins (REQ-070): proposed mix of 2 USART1, 2 I2C3, 4 SPI3, and 5 general or analog. Signal chain from the connector: one TPD4E05U06 per four pins (4 arrays), then the 330 ohm series resistor (ADR-T1-04), then one channel of an SN74CB3Q3245 isolation switch (powered from 3V3_ISO), then the MCU pin. 13 header plus SDA and SCL fill 15 of 16 channels of two 8-channel switches: **one spare channel** (REV-003a: DETECT no longer takes one), so a 14th header pin needs no third part. I2C3 pull-ups stay on 3V3_HDR on the connector side of the switch. The header also carries GND, 3V3_HDR and 5V_HDR pins. Alternate-function placement is a Phase 4 task.

Timers and analog (counts only, ASSUMPTION that the U585 has enough): IR carrier, IR capture, EM4095 DEMOD capture, GDO2 capture, backlight PWM, 3 RGB PWM, buzzer PWM, vibration PWM, 4 timers or channels' worth in all; no ADC use except VBUS sense and a spare. The two comparators are free (no discrete 125 kHz demodulator).

## 8. Open items

- Exact port pins, EXTI numbering and FT-pin check: Phase 4 (pinmap.md).
- SPI1 clock: confirm ST7789V write-clock and U585 SPI limit (firmware-engineer, ui-engineer).
- ST25R3916B SPI mode and IRQ polarity: read the datasheet (not opened).
- Whether header SPI3 conflicts with nothing else: yes, none, because the RF and display use SPI1 and SPI2.
- Isolation-switch effect on header SPI3 and I2C3 edges: Ron 4 ohm typ and Con 9 pF typ (SN74CB3Q3245 Sec 4.5 p5) add to the 330 ohm: tau is about 330 ohm x (9 + 0.5 + MCU pin and trace, ASSUMPTION 8 pF) = about 6 ns (5.8 to 6.6 ns over typ to max, `bom/rollup_r3a.py`), so edges settle in about 13 to 15 ns (2.2 tau): fine at 10 MHz only if the accessory's own load is under about 10 pF; I2C at 400 kHz (300 ns rise limit) and UART are unaffected. The 330 ohm is 98% of the resistance. Measure on EVT (test-engineer).
- 3V3_ISO sequence (firmware-engineer): HDR_ISO_EN high, at least 2 ms (ASSUMPTION; the rail switch rise time is not read), then HDR_BUS_OE low; reverse order to turn off; the 15 MCU-side pins are parked as inputs without pulls while ISO is off (part-selection 8.4, test 6 of 8.6).
- Phase 4: the P-FET sense on DET (BSS84-class, Schottky and 2.2 Mohm resistors) and the load switch part are not chosen or opened.
- COMP input assignment for OW_SENSE and the EXTI routing of comparator outputs: Phase 4, RM0456.
