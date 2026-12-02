# T1 system block diagram (WP-019)

- Owner: electrical-lead. Date: 2026-12-02 (revised after power-engineer's WP-005 and rf-engineer's WP-008 landed; REV-003 R3-F03 and R3-F12 changes added; REV-003a R3a-F01: isolation switches moved to the load-switched 3V3_ISO rail, slot DETECT sensed around them). Phase 2 (Architecture). Status: **proposed, for the architecture gate.**
- Companions: `docs/hardware/part-selection-t1.md` (parts, ADR proposals), `docs/interfaces/t1-buses.md` (buses, addresses, pin budget), `docs/hardware/power-architecture.md` and `power-budget.md` (power-engineer), `docs/hardware/rf-plan.md` (rf-engineer).
- Scope: T1 only (D-02). No schematic yet (Phase 4). **Block level only: no RF matching, antenna or front-end topology appears here (REQ-422, open decision O-7).** Power blocks show interfaces and rail names; power-engineer owns the circuits. Rail names follow power-architecture.md (`3V3_MAIN`, `SYS`, `BAT`, `VBUS_SAFE`, `5V0`).
- Anything not read from a source this task is marked ASSUMPTION.

## 1. Domains and rails

| Rail | Nominal | Source | Switched | Powers | Default |
|---|---|---|---|---|---|
| VBUS | 5 V from USB-C | connector, ESD | no | eFuse input | n/a |
| VBUS_SAFE | 5 V | eFuse TPS259470A, OVLO about 6.0 V, survives 23 V (power-architecture section 3) | opens above OVLO | charger input | n/a |
| BAT | 3.0-4.2 V | protected cell, reverse-battery FET | no | charger, gauge | n/a |
| SYS | 3.5-4.4 V | BQ25896 power path | no | buck-boost, 5V0 boost, backlight driver | n/a |
| **3V3_MAIN** (always-on) | 3.3 V | TPS63802 buck-boost | **no** | MCU, charger and gauge logic, buttons, LEDs | on |
| 3V3_ISO | 3.3 V | small load switch from 3V3_MAIN (HDR_ISO_EN, pull-down) | yes | the two isolation switches only (REV-003a: ICC 1 mA typ, 2 mA max each, so never on 3V3_MAIN) | **off** (standby, ship mode, boot) |
| 3V3_RF | 3.3 V | small load switch (RF_EN) | yes | Sub-GHz transceiver, NFC front end | **off** |
| 5V0 | 5 V | TPS61023 boost, EN default low | yes | the three 5 V rails below | **off** |
| 5V_LF | 5 V | load switch from 5V0 (LF_EN) | yes | 125 kHz EM4095 (rf-plan D-RF4: needs 5 V, ASSUMPTION from its fact sheet) | **off** |
| 3V3_LCD | 3.3 V | small load switch (LCD_EN) | yes | display VCI and IOVCC | off in standby |
| BL | LED Vf 3.2 V typ, 80 mA typ | backlight driver from SYS | yes | display backlight | off |
| 3V3_SD | 3.3 V | TPS2553-class (SD_EN) | yes | microSD, IR receiver (power-architecture section 13) | off in standby |
| 3V3_HDR | 3.3 V | TPS2553-class, 200 mA, EN low | yes (REQ-072) | header pin | **off** |
| 5V_HDR | 5 V | TPS2553-class from 5V0, 250 mA, EN low | yes (REQ-072) | header pin | **off** |
| VSLOT | 3.3 V | TPS2553-class (SLOT_EN) | yes (REQ-220, 309) | chip-slot contact | **off** |

Rules: every switched rail has a pull-down on its enable, so a reset leaves it off (REQ-320). The BQ25896 OTG boost is never enabled (REQ-310; power-architecture section 2). Test point on every rail (REQ-551).

## 2. System block diagram

```mermaid
flowchart LR
  subgraph OUT["Outside the case"]
    USBH["USB-C host or charger"]
    DEVKIT["Navi dev kit tether<br/>REQ-514, outside the boundary"]
    SDC["microSD card"]
    ACC["GPIO accessories"]
    CHIPT["Battle chip, NFC tag"]
    TAGS["NFC and 125 kHz tags, iButton keys"]
    IRT["IR remotes and targets"]
    RFAIR["Sub-GHz signals"]
  end

  subgraph PWR["Power domain (power-engineer, WP-005)"]
    ESDU["USB-C receptacle, 5.1k CC, ESD"]
    EFUSE["eFuse, OVLO 6 V"]
    CHG["BQ25896 charger and power path<br/>ILIM resistor, TS network, QON"]
    CELL["Cell with PCM and NTC<br/>reverse-battery FET"]
    GAUGE["Fuel gauge MAX17048"]
    BB["Buck-boost 3V3_MAIN"]
    BST["5V0 boost, EN low"]
    SW["Load switches, default off:<br/>RF, LF, LCD, SD+IR, HDR 3V3, HDR 5V, SLOT, ISO"]
  end

  subgraph BND["MCU domain: always-on, REQ-419 enforcement boundary (T1 has no Linux domain)"]
    MCU["MCU STM32U585ZIT6<br/>region lock, TX limits, view-only rule,<br/>confirm gate, TX indicator, watchdog, brown-out"]
    CONF["Confirm button<br/>wired to the MCU only, REQ-419b"]
    BTN["D-pad, Back, Power buttons"]
    LCD["Display 2.0 in IPS ST7789V"]
    UIO["RGB LED, TX LED, vibration, buzzer"]
    TXOR["TX-active OR gate, REQ-256<br/>ASSUMPTION"]
    SUBG["Sub-GHz transceiver CC1101"]
    NFC["NFC front end ST25R3916B-AQET"]
    LF["125 kHz front end EM4095"]
    IRB["IR LED and 38 kHz receiver"]
    OWB["iButton interface: ESD, N-FET, divider,<br/>switched pull-up; DATA centre + GND rim contacts"]
    SLOT["Chip slot: NFC coil, ferrite,<br/>5 reserved contacts"]
    HDR["GPIO header, 13 user I/O<br/>ESD, 330 ohm series"]
    ISO["Isolation switches 2x SN74CB3Q3245<br/>VCC 3V3_ISO (off in standby), OE pulled up to 3V3_ISO<br/>13 header + SDA + SCL channels (15 of 16)"]
    DETS["Slot-detect sense: P-FET gate on DET,<br/>2.2 Mohm pull-up (Schottky) and pull-down"]
    SDS["microSD socket and ESD"]
    DBG["SWD, UART, BOOT0, reset"]
  end

  USBH --> ESDU
  ESDU -->|"VBUS"| EFUSE
  ESDU <-->|"USB D+ D- to MCU only"| MCU
  EFUSE -->|"VBUS_SAFE"| CHG
  CHG <-->|"BAT"| CELL
  CELL --> GAUGE
  CHG -->|"SYS"| BB
  CHG -->|"SYS"| BST
  BB -->|"3V3_MAIN"| MCU
  BB --> SW
  BST --> SW
  MCU <-->|"I2C1 private power bus: 0x6B, 0x36"| CHG
  MCU <-->|"I2C1"| GAUGE
  CHG -->|"INT, PG"| MCU
  GAUGE -->|"ALRT"| MCU
  MCU -->|"enables"| SW
  SW --> SUBG
  SW --> NFC
  SW --> LF
  SW --> LCD
  SW --> SDS
  SW --> HDR
  SW --> SLOT
  SW -->|"3V3_ISO"| ISO

  MCU -->|"SPI1"| LCD
  MCU <-->|"SPI2 shared, CS_SUBG, GDO0, GDO2"| SUBG
  MCU <-->|"SPI2 shared, CS_NFC, IRQ"| NFC
  MCU <-->|"SHD, MOD, DEMOD_OUT, RDY_CLK, emulation FET"| LF
  MCU -->|"TIM 38 kHz TX, TIM capture RX"| IRB
  MCU <-->|"OW_DRV, OW_SENSE, OW_PU_N"| OWB
  MCU <-->|"SDMMC1, 4-bit"| SDS
  MCU <-->|"I2C4 private slot bus"| ISO
  ISO <-->|"slot SDA, SCL"| SLOT
  SLOT -->|"DET"| DETS
  DETS -->|"SLOT_DETECT, EXTI wake"| MCU
  MCU -->|"HDR_BUS_OE, open drain"| ISO
  MCU -->|"HDR_ISO_EN"| SW
  MCU <-->|"USART1, I2C3, SPI3, ADC, GPIO"| ISO
  ISO <--> HDR
  BTN -->|"EXTI wake"| MCU
  CONF -->|"EXTI wake"| MCU
  MCU -->|"PWM, GPIO"| UIO
  SUBG -.->|"TX-active"| TXOR
  LF -.->|"drive enable"| TXOR
  IRB -.->|"TX gate"| TXOR
  MCU -.->|"SW_TX_FLAG"| TXOR
  TXOR --> UIO
  TXOR -->|"readback"| MCU
  DBG <--> MCU

  SDS --- SDC
  HDR --- ACC
  SLOT --- CHIPT
  NFC --- TAGS
  LF --- TAGS
  OWB --- TAGS
  IRB --- IRT
  SUBG --- RFAIR
  MCU <-->|"USB CDC: REQ-081 API, REQ-505 link<br/>limits and confirm gate stay in the MCU"| DEVKIT
```

Reading the diagram:

- **Always-on MCU domain (REQ-004, AA-1).** On T1 the MCU domain is the whole device, powered from 3V3_MAIN; everything else is gated from it.
- **REQ-419 boundary.** Sub-GHz, NFC, 125 kHz, IR and iButton connect to the MCU only. The confirm button has one connection, to an MCU input. The dev-kit tether arrives over USB CDC and asks for tool actions only through the REQ-081 API; the MCU applies limits and the confirm gate. USB D+ and D- go to the MCU only (proposal: the charger's D+/D- detection is not connected; see part-selection DECISIONS NEEDED 4).
- **Hardware backstop on power.** Radio rails are switched and default off, so a reset or brown-out cannot leave a transmitter powered (REQ-320). This backs MCU firmware limits; it does not replace them.
- **TX indicator (REQ-256).** Candidate tie: an OR gate on real-time transmit-enable signals plus a software flag. Which radio outputs can feed it is **ASSUMPTION**: CC1101 GDO signal list (datasheet Sec 26) and ST25R3916B field-on signal were not read. rf-engineer and firmware-engineer confirm.
- **Unpowered header (REV-003 R3-F03, re-powered by REV-003a R3a-F01).** Header and slot signal lines (13 header pins, SDA, SCL) reach the MCU only through two SN74CB3Q3245 bus switches. The switches are powered from **3V3_ISO**, a load-switched rail that firmware enables after boot (HDR_ISO_EN) and that is off in standby and ship mode, with OE pulled up to 3V3_ISO and driven open drain by HDR_BUS_OE. Reason: their datasheet ICC is 1 mA typ and 2 mA max each, switch on or off (SN74CB3Q3245 Sec 4.5 p5), which on 3V3_MAIN would break REQ-305 P1 (11.5 to 6.0 days against 14, power-budget section 10); on 3V3_ISO standby cost is +1 uA (141.5 days worst cell, same section). With VCC at 0 (ship mode, flat or disconnected cell, first power-up, or standby with ISO off) the switches are open (Ioff, max 1 uA at 5.5 V, Sec 4.5 p5), so 5 V on a header pin never reaches an MCU pin whose limit is 4.0 V with VDD at 0 (DS13086 Table 30). Reasoning, route comparison (the low-current SN74CB3T3245 on 3V3_MAIN is the rejected alternative), sequencing, always-on leakage list and cost: `docs/hardware/part-selection-t1.md` sections 8.3, 8.4 and 8.4a.
- **No level shifters.** All digital I/O is 3.3 V: display IOVCC 1.65-3.3 V (Orient datasheet), CC1101 supply 1.8-3.6 V (abs max 3.9 V), ST25R3916B I/O 1.65-5.5 V (ST product page). 5 V exists only on VBUS, 5V0, 5V_LF and 5V_HDR. Header pins are 3.3 V logic with 5 V-tolerant inputs.
- **Thermistor (REQ-315).** Per power-architecture section 13, the MCU reads the charger's TS percentage over I2C1; there is no second tap on the NTC.

## 3. Power tree

See `docs/hardware/power-architecture.md` section 2 for the tree and `power-budget.md` for the numbers; this file does not repeat them. Differences resolved in that file's section 13: separate 5V0 boost (adopted), 6 V eFuse OVLO (adopted), SD and IR receiver gated (adopted), TS read over I2C (adopted), 330 ohm header resistors (rejected: conflicts with REQ-071; see part-selection ADR-T1-04).

## 4. Chip slot, NFC coil and reserved contacts (REQ-202, 220; F49)

```mermaid
flowchart LR
  subgraph SLOTB["Chip slot assembly (mechanical-engineer and rf-engineer own coil and ferrite)"]
    COIL["NFC coil on antenna flex<br/>ferrite behind, 34 x 34 mm or more (rf-plan)"]
    CT["5 contacts: VSLOT, GND, SDA, SCL, DET"]
  end
  NFCIC["NFC front end"] --- COIL
  CT --> TVS["ESD arrays, 5.5 V working, REQ-608"]
  TVS --> RS["series resistors on SDA, SCL"]
  RS --> I4["isolation switch, then MCU I2C4 pins"]
  TVS --> DETP["DET: 330 ohm to a P-FET gate<br/>(slot-detect sense, 5 V safe, 0 uA with no chip)"]
  DETP --> DETX["SLOT_DETECT (EXTI wake from Stop 2)"]
  LSW["TPS2553-class load switch<br/>current limit, default off"] --> CT
  MCU3["MCU"] --> LSW
  MCU3 --- I4
  PU["I2C4 pull-ups to VSLOT only"] --- RS
  subgraph SYSB["Private power bus I2C1"]
    CH2["Charger 0x6B"]
    GA2["Gauge 0x36"]
  end
  MCU3 <-->|"separate pins and nets"| SYSB
```

- The slot bus (I2C4) and the power bus (I2C1) are different MCU peripherals on different pins and nets. They meet only inside the MCU. A chip, or a short at the contacts, can reach only I2C4 pins behind series resistors and ESD parts, not the charger or gauge registers (F49). Tests and rules: `docs/interfaces/t1-buses.md` section 6.
- Contacts carry no power until SLOT_EN is set; the pull-ups are on VSLOT, so with the switch off the bus is unpowered. SDA and SCL reach the MCU through two channels of the isolation switches (R3-F03), after the ESD array and series resistors.
- **DETECT (REQ-213) no longer passes an isolation channel (REV-003a R3a-F01).** The isolation switches are unpowered in standby, so a channel could not carry a wake. DET goes through the ESD array and 330 ohm to the gate of a P-FET (source 3V3_MAIN, gate pull-up 2.2 Mohm through a Schottky, drain to SLOT_DETECT with 2.2 Mohm to GND). A chip's ground strap on DET turns the P-FET on and wakes the MCU from Stop 2 by EXTI; with no chip the current is zero, with a chip seated about 3 uA. It cannot wake the device from ship mode (VDD is 0; QON is the only wake). DET is therefore an insertion sense a chip can only pull low. rf-plan D-RF5's mechanical slot switch can pull the same node low in parallel if mechanical-engineer fits one (FU-10).
- The 13.56 MHz coil, a 125 kHz wound coil and the ferrite stack are rf-engineer's design (rf-plan sections 4 and 5); the board only provides the flex connector and 2-pad VNA access.

## 5. Debug and test access (REQ-550, 551, 552, 554)

```mermaid
flowchart LR
  subgraph TOP["Board edge, reachable without desoldering"]
    J1["J_DBG 1x8, 1.27 mm: 3V3 ref, SWDIO, SWCLK, SWO, NRST,<br/>UART TX, UART RX, GND; Tag-Connect option"]
    BOOT["BOOT0 button and RESET button"]
    TP["Rail test points: VBUS, BAT, SYS, 3V3_MAIN, 3V3_RF,<br/>5V0, 5V_LF, 3V3_LCD, BL, 3V3_HDR, 5V_HDR, VSLOT, 3V3_ISO, GND x2"]
    TPB["Bus pads: I2C1, I2C4 SCL SDA; SPI1 SCK MOSI; SPI2 SCK MOSI MISO;<br/>USART3 TX RX; SDMMC CLK CMD"]
    LEDS["Green bring-up LED; rail-good LEDs, may be left unfitted"]
  end
  J1 <-->|"SWD"| MCU4["MCU"]
  J1 <-->|"USART3 console"| MCU4
  BOOT --> MCU4
  MCU4 -->|"PASS or FAIL, REQ-554"| J1
  USBC["USB-C"] <-->|"CDC logs REQ-557; ROM bootloader, ASSUMPTION"| MCU4
```

- REQ-512: unbrickable path is the ROM bootloader (BOOT0 plus reset) and SWD. That the STM32U585 ROM bootloader offers USB DFU is an **ASSUMPTION**: AN2606 section "STM32U575xx/85xx devices" (p. 466-471 per its table of contents) was not read. firmware-engineer confirms (WP-020).
- Bus test points are bare pads, not loops; BOM line 6 (8 loops) covers GND and the main rails. REQ-553: 0 ohm link or shunt footprints in series with 3V3_RF, 3V3_LCD and 3V3_SD.

## 6. Open points

See part-selection-t1.md, DECISIONS NEEDED. The ones that change this diagram: REQ-071 versus REQ-085 on the header and the device-off tolerance (O-9, part-selection 8.4), VBUS ESD versus eFuse clamp, D+/D- sharing with the charger, and the 5V0 boost sizing when the EM4095 is added.
