# T1 power architecture (WP-005; REV-003 fix round WP-029; REV-003a fix round, 2026-12-02)

- Owner: power-engineer. Date: 2026-12-02. Phase 2 (Architecture). Status: **proposal for the architecture gate, not a baseline.**
- Companion: `docs/hardware/power-budget.md` (numbers) and `tools/power_budget.py` (the arithmetic, run with `python3 -I tools/power_budget.py`).
- Nothing is bought. No schematic exists yet (`hardware/power*.kicad_sch` is a NEXT item).
- **REV-003 round (WP-029):** cell data corrected (R3-F01: 1,000 mAh, 1,000 mA charge, R_ILIM 750 ohm); discharge over-temperature coverage (R3-F02, sections 4 and 4a); IR in the arbiter and enforceable load rules (R3-F04, section 4b); EN_ILIM and ICHG invariants and OTG pin (R3-F07, section 4a). The diagram in section 2 and sections 11 to 13 described the STM32WB55; **the REV-003a round (R3a-F16) re-bases them on the STM32U585.**
- **REV-003a round (R3a-F01, F10, F15, F16):** the isolation switches are budgeted and two fixes are compared (budget section 10); the charge-window comparator is powered from REGN (budget section 11); the worst-case charge current is restated with VBUS up to the eFuse OVLO (budget section 12); the budget script now models the STM32U585 and the 256 mW backlight.

## 0. How to read the evidence

- Datasheets were opened as **text extracts through WebFetch** (a summariser reads the PDF; I did not read the PDF pages myself). Section and table numbers are the ones the extracts gave. `curl` to ti.com and analog.com was refused by the proxy (403) and was not retried. The analog.com MAX17048 PDF and the ti.com `/lit/ds/symlink` PDFs were refused or unanswered; the same documents were read through other URLs listed below.
- Where an extract was cut off (BQ25896 after REG0E, others after 100,000 characters) the missing part is marked **ASSUMPTION**.
- Sources opened 2026-12-02:
  - **REV-003a round (summarising fetches):** SN74CB3Q3245 https://ti.com/lit/gpn/sn74cb3q3245 (Sec 4.5 p5: ICC 1 mA typ / 2 mA max, delta ICC 30 uA max, Ioff 1 uA; Sec 2 p1: charge pump, OE pull-up); SN74CB3T3245 https://www.ti.com/lit/gpn/sn74cb3t3245 (SCDS136E Rev E: Sec 5.5 p5 ICC 40 uA max, no typ, delta ICC 300 uA max, Ioff 10 uA; Sec 5.3 p4 VCC 2.3 to 3.6 V, VI/O 0 to 5.5 V; Sec 5.4 p5 packages DGS, DBQ, DGV, DW, PW).
  - BQ25896 (SLUSC76C): https://ti.com/lit/gpn/BQ25896 (8.1, 8.3, 8.5, 8.6, Tables 10, 12, 13, 14, 9.2.10.3); https://www.ti.com/document-viewer/BQ25896/datasheet/reg00-slusbu71052 (REG00); https://www.ti.com/document-viewer/BQ25896/datasheet/host-mode-and-default-mode-slusbu73700 (9.3.1); https://www.ti.com/document-viewer/ja-jp/BQ25896/datasheet/41-JAJSFD7C (9.2.7.5.1 JEITA, Japanese edition)
  - BQ24074: https://www.ti.com/lit/gpn/bq24074 (8.1, 8.3, 8.5, 9.3.5, 9.3.6)
  - TPS63802: https://ti.com/lit/pdf/SLVSEU9 (8.1, 8.3, 8.4, 8.5, 9.3)
  - TPS61023: https://www.ti.com/lit/gpn/tps61023 (1, 6.3 to 6.5, 7.3)
  - TPS2553: https://www.ti.com/lit/pdf/slvs841 (4, 6.1 to 6.5, 8.3)
  - TPS25947 family: https://www.ti.com/lit/pdf/slvsfc9 (1, 6.1 to 6.5, 7.3, Table 4)
  - MAX17048: https://www.mouser.com/datasheet/2/609/MAX17048_MAX17049-3126952.pdf (p. 2, 6, 9 to 12, 16)
  - CC1101: https://www.ti.com/lit/swrs061 (Table 4, 4.1). STM32WB55 (superseded by the U585, ADR-0003; used only by the first budget pass): https://st.com/resource/en/datasheet/stm32wb55vy.pdf (Table 8, features). STM32U585: figures from firmware architecture section 2 and part-selection 2.2 (DS13086 Tables 53, 55), not re-opened in the REV-003a round. ST25R3916: https://www.st.com/resource/ja/datasheet/st25r3916.pdf (supply and power-down only).
  - Cells (as opened 2026-12-02 in the first pass): https://www.farnell.com/datasheets/2026383.pdf (56457 201 012), 2026390.pdf, 2026391.pdf (sections 1 to 4); https://cpc.farnell.com/varta/56457-201-016/rechargeable-batt-1ah-3-7v-li/dp/BT07248; https://il.farnell.com/varta/56457-201-012/battery-li-po-1ah-3-7v/dp/2531264; https://uk.farnell.com/varta/56456-701-099/battery-li-po-1-2ah-3-7v/dp/2531271; https://www.mouser.com/datasheet/2/346/ICP622540PMT-519541.pdf. **Withdrawn:** https://www.farnell.com/datasheets/2026384.pdf is the sheet of a different pack (VKB 56427 201 018, LPP 503759 8HH, 1,320/1,400 mAh, 1,980 mA); the first pass wrongly used it for the 56457 201 016.
  - **Cell sources for REV-003 R3-F01 (opened 2026-12-02, WebFetch extracts):** Varta sheet for 56457 201 016 / 201 020, https://texim-europe.com/getfile.ashx?id=136639 (header "1,000 mAh nominal 3.7 Wh"; max continuous charge 1,000 mA; cut-off 10 mA or 3.5 h; drawing note "5,4 MAX"; PCM 2.0 to 4.5 A, 8 to 16 ms; charge 0 to 45 C, discharge -10 to +60 C; white wire NTC; table repeats 5.2 Wh and has no minimum capacity); Farnell https://www.farnell.com/datasheets/3770113.pdf (same VKB; **table says 1,320/1,400 mAh, 1,980 mA, 50 mA or 2.5 h: contradicts its own header and is rejected**); Varta CellPac LITE handbook Rev 2.2, https://texim-europe.com/getfile.ashx?id=125639 (1/LPP 523450 S PCM W = 1,000 mAh; 1/LPP 503759 8HH PCM W = 1,400 mAh; discharge -10 to +60 C); Texim page for 56457201016 (52 x 34.5 x 5.3 mm, 20 g); Novapart https://novapart.co/products/56457%20201%20016/rechargeable-battery-37-v-lithium-ion-1-ah-wire (52 x 34.5 mm, 20 g, 190-day indicative lead, OEM only).
  - **BQ25896 registers (REV-003 round):** https://ti.com/lit/gpn/BQ25896 (SLUSC76C) REG00 (EN_ILIM, IINLIM), REG02, REG03 (SYS_MIN bits 3:1, offset 3.0 V, 100 mV steps, 3.0 to 3.7 V, default 3.5 V; OTG_CONFIG), REG04 (ICHG default 2,048 mA, 64 mA steps), REG05 (IPRECHG, ITERM 64 to 1,024 mA), REG06 (BATLOWV), REG07 (WATCHDOG, CHG_TIMER 5/8/12/20 h, default 12 h), REG09 (BATFET_DIS), REG0E; 9.2.5 (boost needs OTG pin high and OTG_CONFIG = 1), 9.2.8 (battery monitor only active when V(BAT) > SYS_MIN; conversion ready after tCONV, maximum 1 s; REGN on while the monitor runs), 9.2.12 (EN_ILIM), 9.3.1 (registers kept over a watchdog reset: IINLIM, VINDPM, VINDPM_OS, BATFET_RST_EN, BATFET_DLY, BATFET_DIS). The REG0F and REG10 tables (TS percentage layout) were cut off in the extract: ASSUMPTION.

## 1. Findings that change the plan (read first)

1. **The BQ25896 powers up charging at 2,048 mA (REG04 default), twice the 1,000 mA the cell allows (R3-F01).** REQ-314 asks for safe power-on defaults. Fix: a hardware ceiling on the input current, sized to the confirmed cell maximum. The ILIM pin resistor is **750 ohm, 1% (was 402 ohm for the withdrawn 1,980 mA reading)**; K_ILIM 320 to 390 A*ohm (8.5) gives an input limit of 0.42 to 0.53 A, and the worst-case charge current is **0.898 A at the eFuse OVLO maximum (6.3 V, A) with the power-on SYS_MIN of 3.5 V, 90% of the cell maximum** (0.873 A is the 5.25 V case at a 3.0 V floor; budget section 12, script section 17). The effective limit is the lower of the register and the ILIM pin, **but the pin function is a register bit (EN_ILIM, REG00 bit 6, default 1): it is a power-on default, not an absolute hardware ceiling** (section 4a gives the invariants that keep it on). Verify on the bench (REQ-409).
2. **The charge-temperature cut-off can be hardware-only on the BQ25896 (F39 closed), but not exactly 0 to 45 C.** The TS comparator thresholds are fixed fractions of REGN (VT1 73.25% at 0 C, VT5 34.375% at 60 C for the 103AT curve, 8.5) and are not register-programmable; only the external resistor sets where they fall (9.2.7.5.1). With the cell's NTC the narrowest window is about 42 C wide, so worst-case tolerances cannot both stay inside the cell's 0 to 45 C range. I protect the cold side (lithium plating): worst case cold trip 0.70 C, hot trip up to 45.7 C (0.7 C overshoot; B-model error is of the same size). Options in section 5.
3. **BQ24074-class chargers (hardware ISET) are rejected as the primary part.** Their TS window is fixed at about 0 to 50 C and external resistors "can only widen the window" (BQ24074 8.5 footnote, 9.3.6): 50 C is above the cell's 45 C. They also have no ship mode (9.3.5.5).
4. **No certified cell in the concept's 34 x 46 x 8 mm bay exists in my search.** Recommended: Varta LPP 523450 S PCM W (56457 201 016), **1,000 mAh typical (950 mAh minimum is an ASSUMPTION), 1,000 mA maximum charge**, NTC, IEC 62133 ed. 2 and UN 38.3. It needs a bay of about 54 x 36.5 x 8.5 mm (section 9); thickness is 5.4 mm max (drawing note on the Texim copy of the sheet). **R3-F01 resolved the cell data as follows:** the Farnell 3770113 sheet for this VKB has a header of 1,000 mAh and 3.7 Wh and a table of 1,320/1,400 mAh, 5.2 Wh and 1,980 mA, which is the LPP 503759 8HH pack's table; the Varta CellPac LITE handbook, the Texim copy of the sheet, the sibling 56457 201 012 sheet, the 20 g mass and the 5.4 mm thickness all say 1,000 mAh (1,400 mAh in 9.5 cm3 and 20 g would be 547 Wh/L and 260 Wh/kg, which no pouch cell reaches). The design therefore uses the conservative reading. **Written Varta confirmation of capacity, charge limit, lifecycle and a small-quantity route is still open** (sourcing-scout; MOQ is 600 pcs).
5. **Battery life: P1 is not the constraint once the isolation switches are fixed; P2 has little room.** Before the isolation switches P1 standby is 142 days worst case (179 fresh) against 14 days; with them it is 141.5 days (route 1) or 97.9 days (route 2), but **6.0 to 11.5 days as first designed (R3a-F01)**. P2 is 9.19 h worst case (12.10 h typical) against 8 h, 7.4 h if the backlight is at 100% and 6.6 h if the NFC duty is doubled as well (U585 and the 256 mW backlight; budget file). The binding constraints are cell peak current (PCM trips at 2.0 A minimum, 1,924 mA with margin at the loaded 3.0 V) and cell and charger temperature limits.
6. **REQ-071 and REQ-085 are settled by ADR-0006 (R3-F03):** per pin a TPD4E05U06 array, a 330 ohm resistor and one isolation-switch channel; REQ-071 reads as 2 mA logic drive with loads on the limited header outputs. **The isolation switches are a standby load (R3a-F01):** on 3V3_MAIN, 2 x SN74CB3Q3245 draw 2 to 4 mA and break REQ-305 P1; budget section 10 compares the two fixes (a switched 3V3_ISO rail, or SN74CB3T3245 at 40 uA max each) and the architect restates O-9b and ADR-0006 from it.
7. **Charge-window comparator supply (R3a-F15):** from REGN, so it costs nothing from the cell in standby (0.2 uA average) or ship mode and charging cannot happen without it being powered (budget section 11).

## 2. Power tree

```mermaid
flowchart LR
  subgraph USB["USB-C sink"]
    CONN["USB-C receptacle<br/>CC1/CC2 5.1k Rd"] --> ESD["ESD array (REQ-608)"]
  end
  ESD -->|VBUS| EFUSE["eFuse TPS259470A<br/>OVLO ~6.0 V, survives 23 V<br/>reverse-current block (REQ-310, 319)"]
  EFUSE -->|VBUS_SAFE| CHG["BQ25896<br/>charger + power path<br/>ILIM 750 ohm, TS network<br/>OTG pin tied to GND<br/>I2C 0x6B (private bus)"]
  CELL["Cell: Varta LPP523450S PCM W<br/>1000 mAh, charge max 1000 mA<br/>PCM: OV/UV/OC (REQ-317)<br/>NTC 10k"] -->|BAT_RAW| RPF["Reverse-battery P-FET (REQ-318)"]
  RPF -->|BAT| CHG
  RPF -->|BAT| GAUGE["MAX17048 gauge<br/>(always powered from BAT)"]
  CELL -.NTC.-> CHG
  CHG -->|SYS 3.0-4.4 V, SYS_MIN 3.0 V| BB["TPS63802 buck-boost<br/>3V3_MAIN, 2 A"]
  CHG -->|SYS| BOOST5["TPS61023 boost 5V0<br/>EN default low"]
  CHG -->|SYS| BLBOOST["Backlight driver (electrical-lead)"]
  BB -->|3V3_MAIN, always on| MCU["STM32U585 MCU domain<br/>(always-on, owns power control)"]
  BB --> RADIO["CC1101, ST25R3916<br/>(sleep via SPI)"]
  BOOST5 --> LSLF["TPS2553 5V_LF switch<br/>EN low, ~300 mA"]
  LSLF --> LF["EM4095 125 kHz front end<br/>VDD 4.1-5.5 V (section 14)"]
  BB --> LS_SD["load switch: microSD + IR RX"]
  BB --> LS_DISP["load switch: display logic"]
  BB --> HDR33["TPS2553 3V3 header<br/>200 mA, EN pulled low"]
  BOOST5 --> HDR5["TPS2553 5V header<br/>250 mA, EN pulled low"]
  HDR33 --> HDR["GPIO header 3V3 pin"]
  HDR5 --> HDR5P["GPIO header 5V pin"]
  MCU -- "I2C_PWR (private)" --> CHG
  MCU -- "I2C_PWR" --> GAUGE
  MCU -- "EN lines" --> BOOST5
  MCU -- "EN lines" --> HDR33
  MCU -- "EN lines" --> HDR5
  MCU -- "EN" --> LSLF
  MCU -- "EN" --> LS_SD
  MCU -- "EN" --> LS_DISP
  BTN["Power button"] -->|QON, wakes ship mode| CHG
  BTN --> MCU
  CHG -->|INT| MCU
  GAUGE -->|ALRT| MCU
  BB --> LSISO["load switch 3V3_ISO<br/>(route 1 only; EN low)"]
  LSISO --> ISO["2 x SN74CB3Q3245 isolation<br/>route 2: CB3T3245 on 3V3_MAIN"]
  MCU -- "EN, HDR_BUS_OE" --> LSISO
  CHG -->|REGN| WIN["charge-window comparator<br/>(REGN-powered, BOM line 47)"]
  WIN -->|charge disable| CHG
  WIN -->|CHG_WIN_OK, read only with REGN up| MCU
```

Notes on the tree:
- **Always-on domain:** the MCU, charger, gauge and the 3V3_MAIN buck-boost are the always-on set. T1 has no Linux domain. For T2 and T3 the MCU must gate the Linux supplies; the compute-interface ADR (REQ-011) needs a SYS rail and a gated 3V3/5V pair on the connector (open item).
- **I2C isolation (F49):** the charger and gauge sit on `I2C_PWR`, connected to nothing else: not to the chip-slot contacts (REQ-220), not to the GPIO header. The charger's registers are therefore unreachable from an accessory.
- **No back-feed (REQ-310):** the BQ25896 **OTG pin (pin 8) is tied to GND in the schematic**: boost mode needs the pin high and OTG_CONFIG = 1 (9.2.5), so it cannot start whatever firmware writes (R3-F07). The eFuse's reverse-current blocking (7.3.7) remains as a second guard. The 5 V header comes from a separate boost off SYS.
- **QON** (BQ25896 pin) is wired to the power button: low for 0.9 to 1.3 s leaves ship mode (8.6).

## 3. Recommended parts and second sources

| Function | Primary | Why (datasheet) | Second source or fallback | Notes |
|---|---|---|---|---|
| Input protection | TI TPS259470A (WSON 2 x 2) | 2.7 to 23 V, abs max 28 V (6.1/6.3); adjustable OVLO 1.20 V (7.3.3); true reverse-current blocking (7.3.7); 28 mohm typ, 45 max (6.5) | TPS259470L (latch-off) or TPS259474A (circuit breaker), same Table 4; a different-vendor eFuse is ASSUMPTION, not checked | OVLO set to 6.0 V with the divider of Eq. 2 (6.3 V at an assumed +5% tolerance, budget section 12); current limit about 1.5 A (RILM = 3334 / ILIM, Eq. 5); **a lower limit (about 0.8 A, ASSUMPTION: tolerance not read) would bound the input if EN_ILIM were ever cleared: optional, section 4a.** New BOM line. |
| Charger, power path | TI BQ25896 (WQFN-24) | Cut-off in hardware (9.2.7.5.1); ILIM pin ceiling, R_ILIM 750 ohm (8.5, EN_ILIM caveat in 4a); BATFET ship mode, 12 uA typ / 23 max (8.5); VBUS abs max 22 V (8.1) | BQ25895 (same family, ASSUMPTION: pin-compatible, not opened). Fallback architecture: BQ24074 rejected for the 50 C window (finding 3) | Line 18 of the BOM stands. |
| Fuel gauge | Analog Devices MAX17048G+T10 | 3 uA typ / 5 max hibernate, 23 / 40 uA active (p. 2); no sense resistor | BQ27220 (TI; ASSUMPTION, not opened) | **No numeric SOC accuracy in the datasheet** (plots only, p. 5, 7): REQ-306 (+/-5%) is not proved; test at 0, 25, 45 C. |
| 3V3 main | TI TPS63802 (VSON-10) | 1.3 to 5.5 V in, 2 A (1, 8.5); Iq 11 uA typ (8.5); 600 nA max shutdown; soft start 321 us + 224 us (8.5); R_theta_JA 81 C/W (8.4) | TPS63900 (WP-015; ASSUMPTION, not opened) | Efficiency is figures only (10-5 to 10-9), not read. |
| 5V header supply | TI TPS61023 (SOT-563) | 0.5 to 5.5 V in, 3.7 A switch, 0.9 uA Iq, true load disconnect in shutdown (6.5, 7.3.2) | TPS61022 (ASSUMPTION, not opened) | New BOM line. R_theta_JA 142.7 C/W: keep the header limit at 250 mA. |
| Header and accessory limiters | TI TPS2553 (SOT-23-6), two | 2.5 to 6.5 V (6.3); adjustable 75 mA to 1.7 A (6.5); soft start, reverse-voltage protection (6.5, 8.3.2) | TPS2553-1 (latch-off), TPS2552 (active-low): same datasheet, Table 4-1 | Pull EN low so outputs are off by default (REQ-072). R_ILIM 130 k (3V3) and 105 k (5V). |
| Header and slot isolation (REV-003a, open question O-9b) | Route 1: 2 x SN74CB3Q3245 on a switched 3V3_ISO (line-44-class load switch, EN pulled low). Route 2: 2 x SN74CB3T3245 on 3V3_MAIN | CB3Q: ICC 1 mA typ / 2 mA max, Ioff 1 uA (Sec 4.5 p5). CB3T: ICC 40 uA max, no typ, Ioff 10 uA (SCDS136E Sec 5.5 p5) | Budget section 10 | electrical-lead owns the part and area. OE high in Stop 2 in both routes; first design (CB3Q on 3V3_MAIN) fails REQ-305 P1 |
| Charge-window comparator (REV-003a) | Window comparator and ladder from REGN (BOM line 47, part TBD) | Supply and standby cost: budget section 11 | | Open-drain output; read CHG_WIN_OK only with REGN up |
| Reverse-battery guard | P-channel MOSFET, Vds >= 12 V, Rds(on) <= 40 mohm at 2.5 V gate, >= 3 A | none read | ASSUMPTION, part TBD | Gate to GND; conducts both ways when the cell is correct. |
| Cell | Varta LPP 523450 S PCM W, 56457 201 016, 1,000 mAh, 1,000 mA charge | section 9 (REV-003 R3-F01) | other cells in section 9 | Lifecycle unknown (sheet header reads "SoC 50%, EOL", A: end-of-line state of charge); sibling 012 is no longer manufactured. |
| Connector | JST PH 3-pin SMD, keyed (cell + NTC + cell-), at most 1.2 mm tall under the board | not read | ASSUMPTION | BOM line 24 updated to 3-pin in WP-029; part not chosen. |

## 4. Protection matrix (which hazard stops without firmware)

| Hazard | Protection | Works with firmware absent or hung? | REQ | Verified by |
|---|---|---|---|---|
| Cell over-charge | Cell PCM: OV 4.275 V +/-25 mV (Varta 016 sheet); charger VREG default 4.208 V (REG06) | Yes | 301, 314, 317 | Bench: raise charger set-point with a lab supply on BAT, current-limited |
| Over-discharge | Cell PCM: UV 2.3 V +/-58 mV; firmware stops at 3.2 V first | PCM yes; early stop needs firmware | 301, 307, 317 | Discharge into an electronic load |
| Over-current, short | Cell PCM: OC 2.0 to 4.5 A, 8 to 16 ms (all three Varta sheets); **short-circuit threshold is not stated** | Yes (PCM) | 317 | Short-circuit test on the cell with PCM, bench fuse in line. Open item: get the short-circuit data from Varta |
| Charge current | ILIM resistor ceiling, 750 ohm, 0.898 A worst case at the OVLO maximum against 1.0 A (section 1, budget 12); charger default registers | Yes at power-on defaults (EN_ILIM = 1); **no if firmware clears EN_ILIM** (invariants in 4a) | 314 | Measure with MCU in reset and registers at default; then with EN_ILIM cleared on the bench to size the exposure |
| Charge voltage | VREG default 4.208 V vs cell 4.2 V +/-50 mV | Yes (accuracy of VREG not read: ASSUMPTION) | 314 | Measure at termination |
| Charge too cold or too hot | TS network on the cell NTC into the charger's fixed comparators (section 5) | Yes, MCU held in reset (F39) | 301, 601, 316 | Decade resistor box on TS: step through 0 to 50 C equivalents with MCU in reset |
| Charge never ending | Charger safety timer, 12 h default (REG07; shortest option 5 h); termination, minimum 64 mA (REG05) | Yes | 314 | Hold termination off, observe timer |
| Charger left in odd state if MCU dies | Watchdog 40 s default (Table 13): registers reset to default except IINLIM, VINDPM, BATFET bits (9.3.1) | Yes | 320 | Stop the MCU mid-charge |
| Hot cell on discharge | MCU reads TS percentage over I2C and enters ship mode (BATFET_DIS, survives the watchdog reset, 9.3.1). **Coverage (R3-F02, section 4a): SYS_MIN set to 3.0 V at boot and after a charger watchdog reset, so the battery monitor runs from 4.2 V down to 3.0 V; TS sampled every 60 s in Stop 2; same check in the boot stage and the recovery image** | **Firmware needed**; a hung MCU is reset by its independent watchdog and every load enable is pulled low, so the loads go away without firmware (REQ-316 allows MCU, forbids Linux) | 315 | Fault injection on the NTC at VBAT 4.2, 3.7, 3.3 and 3.2 V, in standby, in the boot stage and in recovery (4a) |
| VBUS over-voltage | eFuse OVLO 6.0 V, abs max 28 V; charger ACOV 14 to 14.6 V behind it (8.5) | Yes | 319 | Lab supply 5 to 20 V, current-limited |
| Back-feed into host | eFuse reverse-current blocking; OTG never enabled | Yes | 310 | Measure VBUS with the host side open, battery charged |
| Reversed cell | Keyed 3-pin connector plus the P-FET | Yes | 318 | Connect a reversed cell simulator, current-limited |
| Header short | TPS2553 current limit and thermal shutdown (6.5, 8.3) | Yes | 072, 085, 309 | Short each output to GND for 10 min |
| MCU brown-out | STM32 brown-out reset; charger falls to defaults at watchdog expiry | Yes | 320 | Ramp VDD down |

Residual risk, stated plainly: **discharge over-temperature (REQ-315) depends on the MCU.** On battery the PCM has no temperature function and the charger's thermal regulation (120 C junction, REG08) acts only while charging, so they are not layers against a hot discharging cell. The layers that exist are the TS reads of section 4a and the MCU's independent watchdog with default-off load enables. A hardware discharge cut-off (a comparator on the NTC acting on the BATFET, about 3 to 5 parts) is the only cover for a stuck MCU that keeps loads on; I recommend it if the 4a fault-injection cases fail at EVT or the gate wants REQ-315 independent of firmware. DECISION below (X-06).

## 4a. Discharge over-temperature coverage and charger invariants (R3-F02, R3-F07)

**Why the old design left a gap.** On battery alone the BQ25896's battery monitor, and so the TS reading, runs only while V(BAT) is above SYS_MIN (9.2.8); SYS_MIN defaults to 3.5 V (REG03), while the stop thresholds are 3.5, 3.3 and 3.2 V. The monitor also switches REGN on, which costs quiescent current, and a one-shot conversion takes up to 1 s.

**Rules (secure world, firmware-engineer implements; mirrored in the firmware architecture section 12):**

| # | Rule | Why |
|---|---|---|
| T1 | At every boot, before any load switch is enabled, write REG03 SYS_MIN = 3.0 V (bits 3:1 = 000) and read it back. Re-write it after any charger watchdog fault (REG0C) and whenever a poll reads SYS_MIN != 3.0 V | SYS_MIN is not on the retained list of a watchdog reset (9.3.1), so a charger watchdog expiry puts it back to 3.5 V |
| T2 | If the write or read-back fails, the monitor stops at 3.5 V: enter ship mode when VBAT falls to 3.7 V (0.2 V above 3.5 V for sag) | Keeps TS coverage without the register |
| T3 | Boot stage: refuse to start below 3.3 V without VBUS (ship mode); otherwise run T1 and a TS read before enabling any load | Closes the boot window |
| T4 | Running: read TS and VBAT about once a second (charger monitor stays on while the MCU runs; 1 mA is in the idle and P2 budget). Stop when TS <= 25.1% of REGN (hot, 60 C limit with tolerances) or a reading is saturated at 80% (cold, about -6.5 C), or two consecutive conversions fail to complete | Stop = shut down loads and set BATFET_DIS (ship mode) |
| T5 | Stop 2 standby: RTC wake every 60 s, start a one-shot conversion, sleep in Stop 2 while it runs (up to 1 s), read TS and VBAT. Cost +19 uA (budget section 3) | Standby is covered and budgeted |
| T6 | Recovery image (after three watchdog resets): same T1 to T4, or ship mode when VBUS is absent | The recovery image must not be a hole |
| T7 | Hung or reset MCU: independent watchdog; **every load-switch enable has a pull-down so a reset removes the loads** (schematic rule for the 3V3 gating switches, the TPS61023 boost EN and the TPS2553 ENs) | The firmware-independent part of the coverage |

**Coverage:** 4.2 V down to 3.0 V with T1; the device stops at 3.2 V and refuses to boot below 3.3 V, so T1 leaves 0.2 V of monitor margin under the lowest stop. Peak load can pull the VBAT pin below 3.0 V for an instant; a missed conversion is retried (T4, two consecutive failures).

**Cold limit.** The TS ADC saturates at 80% of REGN, which is about -6.5 C with the 9.53 k bias resistor (budget section 8), so the cell's -10 C limit cannot be read. T4 therefore stops at about -6.5 C. REQ-609 (run to -10 C, Should) is not met unless the architect accepts a second divider on the NTC (rejected earlier because it loads the TS network) or a different bias that moves the saturation point (it would also move the charge cut-offs, which are fixed fractions of REGN). **DECISION.**

**Fault-injection cases (REQ-409; decade box on the thermistor, bench supply on BAT, never a real cell):**

| Case | State | Expected |
|---|---|---|
| FI-1 | VBAT 4.2, 3.7, 3.3 and 3.2 V, running; TS to the 58 C and 62 C values | Stop within 2 s at 62 C and at the 25.1% threshold; ship mode entered |
| FI-2 | Same at 3.2 V with SYS_MIN forced back to 3.5 V (charger watchdog) | T1 re-writes it within one poll, or T2 ship mode at 3.7 V |
| FI-3 | Stop 2 standby, TS stepped to 62 C | Detected within 60 s plus 1 s; ship mode |
| FI-4 | Boot at 3.25 V without VBUS | Ship mode, no load enabled |
| FI-5 | Recovery image after three watchdog resets, TS to 62 C | Same as FI-1 |
| FI-6 | MCU held in reset, hot TS | All enables low, standby current only (covers T7); the cell is not stopped by the charger |
| FI-7 | Conversion never completes (REGN disabled by a fault) | Two failures, then ship mode |
| FI-8 | TS stepped to the cold saturation (80%) | Stop at about -6.5 C |

**Charger invariants (R3-F07; a host test and a bench read-back check them):**
- I1: the secure world never writes REG00 EN_ILIM = 0. Every watchdog service reads REG00 and rewrites EN_ILIM = 1 if clear, logs it and counts it. Hardware: the pin function is only a power-on default (9.2.12), and IINLIM survives a watchdog reset, so the invariant is firmware's.
- I2: ICHG is capped at **960 mA** (code 15, 64 mA steps; the cell maximum is 1,000 mA) at every write; the first write after boot sets at most 512 mA until the cell has reported a temperature in the charge window. Never above the confirmed cell maximum.
- I3: IINLIM at most 500 mA (the 0.42 to 0.53 A ILIM ceiling already holds it; the register must not be raised to hide an ILIM fault).
- I4: CHG_TIMER at least the 5 h minimum, no longer than 8 h; ITERM at the 64 mA minimum; VREG 4.20 V.
- I5: OTG_CONFIG is never set; **the OTG pin is tied to GND** (hardware).
- Optional hardware depth: set the eFuse's own current limit to about 0.8 A (RILM = 3334 / ILIM, Eq. 5). If EN_ILIM were cleared the input would still stop at the eFuse limit (about 1.3 A into a 3.0 V cell: still above 1.0 A, so this bounds the exposure but does not restore REQ-314). Tolerance of the eFuse limit was not read: ASSUMPTION.

## 4b. Peak battery current and sustained loads (R3-F04, REQ-321)

- **IR joins the arbiter group.** R1: at most one of NFC field, 125 kHz field, Sub-GHz TX and IR TX at a time. The IR emitter is 100 mA in bursts (ADR-0015) and 150 mA in the budget table; 150 mA is used.
- All corners are computed at REQ-072's worst-case trips (217 and 268 mA) and at a loaded cell voltage of 3.0 V (the cell's cut-off; the 3.2 V stop plus up to 0.2 V of sag). Script section 10:

| RF emitter (one at a time) | At 3.2 V, with 20% margin | At 3.0 V loaded, with 20% margin | Against the PCM's 2,000 mA |
|---|---|---|---|
| NFC field at its 350 mA ceiling | 1,803 mA | **1,924 mA** | 3.8% headroom |
| 125 kHz field at its ceiling | 1,659 mA | 1,770 mA | 11.5% |
| Sub-GHz TX | 1,355 mA | 1,445 mA | 28% |
| IR TX | 1,522 mA | 1,624 mA | 19% |
| NFC with rule R3 (SD, vibration, speaker refused) | 1,494 mA | 1,594 mA | 20% |
| REV-003's case, IR on top of NFC (not allowed) | 2,014 mA | 2,149 mA | over |

- The 3.8% headroom assumes eta 0.88 / 0.90 / 0.85 for the 3V3, 5V and backlight converters (curves not read); at 0.85 the NFC corner is 2,001 mA (over), at 0.80 it is 2,126 mA without R3 and 1,763 mA with it. Recommend R3 (and the architect's rule (d)). Figures are on the U585 and the 256 mW backlight (REV-003a re-base).
- **Sustained loads (firmware can only switch outputs, the limiters bound the accessories):** R2: the 125 kHz field and the 5V header output are never on together (5V0 <= 268 mA); R3: while the NFC field or IR TX is on, microSD writes, vibration and the speaker are refused (3V3 <= 585 mA). These replace the old "5V0 at most 300 mA, 3V3 at most 600 mA" wording, which firmware could not enforce. REQ-321's text needs the change (DECISIONS NEEDED).
- Thermal check of the allowed and forbidden combinations: budget section 7.

## 5. Hardware charge-temperature cut-off (F39)

- Circuit: BQ25896 REGN -> RT1 -> TS pin; the cell's 10 k NTC (B 3380) from TS to GND; **RT2 omitted**. The topology was recovered from the datasheet's own example (RT1 5.24 k, RT2 30.31 k, thermistor 27.28 k at 0 C and 3.02 k at 60 C reproduce 73.26% and 34.39% of REGN; the script checks this).
- The comparators run whenever the charger is powered; the cut-off is not a register function (ASSUMPTION: no bit disables TS sensing; the register map was not fully read). A write to the JEITA registers only changes current or voltage in the cool and warm bands; it cannot widen the cold and hot cut-offs.
- Result for RT1 = 9.53 k, 0.1% (script section 3): nominal cut-off 1.74 C and 44.47 C; worst case over resistor 0.1%, NTC R25 +/-1%, B +/-1% (ASSUMPTION), VT +/-0.5 points (8.5): cold 0.70 to 2.76 C, hot 43.29 to 45.68 C. JEITA cool band ends at 7.3 C, warm band starts at 32 C (T2, T3 fixed percentages).
- Why not centred on 0 to 45 C: the ratio VT1/VT5 fixes the window at no less than about 42.7 C wide, nominal. With RT1 = 9.76 k the corners fit (0.17 to 44.96 C) with essentially no margin, and the B-model differs from the real thermistor table by about 3% of resistance at 0 C (28.2 k modelled, 27.3 k for the datasheet's 103AT), roughly 0.7 C. I chose margin on the cold side. **The real R-T table of the cell NTC is needed before the resistor is frozen.**
- Options if the 0.7 C hot overshoot is not accepted (DECISION): (a) a window comparator on the charger CE pin, about three parts, hardware-only, exact 0 and 45 C trip points; (b) accept; (c) keep JEITA warm-band voltage reduction on (firmware, so not independent).
- **Window comparator supply (REV-003a R3a-F15, ADR-0013, BOM line 47):** the comparator and its threshold ladder are powered from REGN, not BAT. REGN is up whenever charging is possible, so the comparator cannot be unpowered while it matters; in standby it costs 0.2 uA average (it runs only during the 60 s TS conversions) and in ship mode nothing. A BAT-powered comparator would take ship mode to 49% at 5%/month (REQ-308 fails). Firmware reads CHG_WIN_OK only while REGN is up. Budget section 11.

## 6. Power-on defaults versus cell limits (REQ-314)

| Item | Charger default | Cell limit (Varta datasheet section 2) | Result |
|---|---|---|---|
| Charge voltage | 4.208 V (REG06) | 4.2 V +/-50 mV | Inside, with accuracy ASSUMPTION |
| Charge current | 2048 mA (REG04) | **1,000 mA max** (016 sheet) | **Over, capped by the ILIM pin (R_ILIM 750 ohm)**: worst case 0.898 A, 90% of the maximum, at VBUS 6.3 V (the OVLO maximum) with the default SYS_MIN of 3.5 V, only while EN_ILIM = 1 (4a); with firmware running SYS_MIN is 3.0 V and ICHG <= 960 mA is the bound (budget section 12) |
| Input current | 500 mA register default, lower of register and ILIM pin | n/a | 0.42 to 0.53 A ceiling from ILIM |
| Safety timer | 12 h (REG07) | recommended 3.5 h timer (016 sheet) | Charger options are 5, 8, 12, 20 h: firmware sets 5 h; the 12 h power-on default is accepted as a last resort (Varta view to be sought) |
| Thermal regulation | 120 C (Table 14) | n/a | OK |
| Charge cut-off 10 mA or 3.5 h (cell) | ITERM default 256 mA, minimum 64 mA (REG05) | | Firmware sets 64 mA: stops earlier than the cell's recommendation, which is safe; a few % of capacity is left |

Firmware sets at boot (firmware-engineer, WP-020): SYS_MIN 3.0 V (4a), ICHG at most 960 mA (first write 512 mA), VREG 4.20 V, termination 64 mA, timer 5 h, JEITA warm-band voltage reduced, watchdog serviced. **None of that is relied on for REQ-314**, which holds at the power-on defaults only because of the ILIM ceiling; the invariants of 4a keep the ceiling in place while firmware runs.

## 7. States, ship mode, wake

| State | What is on | How entered | How left |
|---|---|---|---|
| Ship mode (hard off) | Charger BATFET off; gauge and PCM only | MCU sets BATFET_DIS; the charger acts 10 to 15 s later (8.6) | Power button on QON low 0.9 to 1.3 s, or plugging VBUS |
| Sleep (P1) | MCU Stop 2; radios asleep; display and SD gated off; 3V3 buck-boost idle | MCU | Button, charger INT, gauge ALRT, RTC alarm |
| Idle | Display on, MCU awake | | |
| Active (P2) | Tools as per budget profile | | |
| TX peak | CC1101 TX, NFC field, IR | | |

- REQ-253 (button response in 100 ms with Linux off) is met trivially on T1: the MCU is the only processor.
- REQ-307 low-battery thresholds for the MCU domain: warn at 3.5 V, save state at 3.3 V, ship mode at 3.2 V or gauge SOC <= 2% (cell recommended cut-off 3.0 V + 0.2 V margin for sag at 1 A across ~0.2 ohm; PCM UV 2.3 V is the hard backstop). The 3.2 V stop is also the lowest voltage at which the secure world's TS check must still work: SYS_MIN is set to 3.0 V for that reason (section 4a), and the boot stage refuses to start below 3.3 V without VBUS.
- RTC (REQ-311, Should): ship mode removes the cell from SYS, so the RTC stops. Option: a nano-power LDO from the cell side feeding the STM32 VBAT pin, about 1.5 uA (ASSUMPTION; included in the ship-mode drain).
- Cold (REQ-609, Should): both 56457 201 016 sheets give -10 to +60 C discharge (the -20 C figure belonged to the withdrawn 503759 8HH sheet and to the sibling 012). At -10 C capacity falls (not budgeted). **The charger's TS ADC saturates at about -6.5 C, so the firmware limit is about -6.5 C (section 4a): REQ-609 is not met without a decision.**

## 8. USB-C input (REQ-302, 310, 319)

- Sink only: CC1 and CC2 each 5.1 kohm to GND (Rd; value is from my memory of the USB Type-C specification: ASSUMPTION, spec not opened). No PD controller on T1 (plain 5 V from any charger: REQ-302). A 15 W charger offers 5 V at up to 3 A; T1 pulls at most 0.98 A.
- VBUS: ESD diode, then the eFuse. The ESD diode must stand off 20 V steady state (REQ-319) yet clamp 8 kV contact discharge (REQ-608) below the eFuse's 28 V absolute maximum: these two do not fit in one common TVS. electrical-lead selects; flag for the layout and ESD review.
- BQ25896 D+/D- detection (BC1.2) is automatic after plug-in (AUTO_DPDM_EN, ASSUMPTION from memory); it shares the connector's D+/D- with the MCU USB. Needs a decision (section 12).

## 9. Battery

| # | Cell | Capacity | Size (mm) | NTC | Certificates | Charge / discharge limits | Status |
|---|---|---|---|---|---|---|---|
| 1 | **Varta LPP 523450 S PCM W, 56457 201 016** (REV-003 R3-F01: Texim copy of its sheet, id=136639; the Farnell 3770113 table is the 503759 8HH pack's and is rejected) | **1,000 mAh typ; minimum blank on the sheet (950 mAh ASSUMPTION from the sibling)** | 34.5 W x 52 D (distributor pages, Texim and Novapart), **5.4 max** (drawing note); 20 g | 10 k +/-1%, B 3380 (white wire) | IEC 62133 ed. 2 and UN 38.3 appear on the Farnell 3770113 sheet; **the Texim copy shows no certificate block**; cell UL 1642. Certificates and test reports not seen: compliance-engineer (REQ-408) | 4.2 V +/-0.05, **1,000 mA max charge**, cut-off 10 mA or 3.5 h; 0 to 45 C charge; discharge 2,000 mA (PCM), -10 to +60 C; PCM OC 2.0 to 4.5 A | Price GBP 12.50 (qty 1, 2 in stock at CPC); lead 28 weeks (Farnell IL) or 190 days indicative (Novapart); MOQ 600 pcs, OEM only; lifecycle not stated (header "SoC 50%, EOL": A, end-of-line) |
| 2 | Varta LPP 523450 S PCM, 56457 201 012 (same cell, its sheet is self-consistent) | 950 / 1000 mAh | 34.5 W x 52 D x 5.3 | 10 k, B 3380 (2026383) | IEC 62133 ed. 2, UN 38.3, UL 1642 | 1000 mA charge, cut-off 10 mA or 3.5 h, -20 to +60 C discharge | **No longer manufactured** (so not an option, but it is the reference for the 016's missing values) |
| 3 | Varta LPP 503562 S PCM PC, 56456 701 099 | 1150 / 1200 mAh | 36.6 x 64.5 x 6.4 | 10 k, B 3435 (2026390) | IEC 62133 ed. 2, UN 38.3, battery UL 2054 | 1150 mA charge, -10 to 60 C | **No longer manufactured**; too long |
| 4 | Varta EZPack XL 2P/LPP503562 S, 56456 702 099 | 2300 / 2400 mAh | not read; 48 g | 10 k, B 3435 (2026391) | IEC 62133 ed. 2, UN 38.3, UL 2054 | 2300 mA charge | Too large and heavy for T1; sizing reference for T2 and T3 |
| 5 | Renata ICP622540PMT | 550 min / 600 mAh | 42.5 x 25.7 x 6.5 max | **not shown** | IEC 62133 in the title; UN 38.3 not shown | 600 mA charge (1C), 0 to 45 C | Fits the old bay; capacity and NTC fail; not compliant until an NTC variant and UN 38.3 are shown |

- Varta values come from datasheet extracts; none of the Varta sheets states dimensions (the 5.4 mm is a drawing note; 52 x 34.5 mm comes from distributor pages). The Jauch LP523450JU of WP-015 line 23 shows no NTC or certificate and is not a candidate.
- Recommended: **#1**. It carries the NTC the charger needs and the certificates REQ-408 asks for. At 1,000 mAh the capacity covers P2 at about 1.15x (worst case, 9.19 h) and P1 at about 10x (route 1) or 7x (route 2) the targets; it is the first cell where the P2 margin is thin, so a larger certified cell is a T1 lever if the backlight or NFC duty grows (the 503759 8HH, 1,400 mAh, is 25 g and its footprint is not read).
- **Bay request (mechanical-engineer):** at least 54 L x 36.5 W x 8.5 T mm inside, against the concept's 34 x 46 x 8. The calculation: 52 + 2 = 54 and 34.5 + 2 = 36.5 for end stop and side ribs; thickness **5.4 max (drawing note)** + 0.6 swelling (10%, REQ-354) + 1.6 foam = 7.6, so 8.5 stands. Cell mass 20 g (Varta sheet and distributors) against the concept's 30 g allowance (the 25 g figure belonged to the withdrawn 503759 pack). Length and width tolerances are not on any sheet I opened: ASSUMPTION until the drawing 1 0819 800227 is obtained.
- **Flag (charter):** the cell's certificates are quoted from the datasheet; the certificates and test reports themselves were not seen. compliance-engineer must obtain them (REQ-408, WP-014) before purchase approval.
- Lifecycle risk: two sibling Varta parts are marked "No longer manufactured". The recommended part's status is not shown.

## 10. First power-up and bring-up order (REQ-409 and the charter's lithium rules)

Rules for all steps: bench supply with current limit set before connecting; no cell until step 5; cells only on a fire-safe surface (metal tray, LiPo bag); charging attended, never unattended; stop at any smell, swelling, or cell above 40 C. Record each step.

1. **Cold inspection, no power.** Resistance VBUS, SYS, BAT, 3V3, 5V0 to GND (none below 1 kohm except the divider paths); reverse-diode polarity; confirm RT1, R_ILIM and TS parts against the BOM.
2. **Input stage.** Lab supply to VBUS, limit 50 mA, no cell, no loads fitted (charger and boost not populated for the first board if the layout allows, otherwise EN lines held low). Raise 0 to 5.0 V: eFuse closes. Then 6.5 V: output opens (OVLO). Then 20 V with limit 100 mA: survives, output stays off. Reverse: apply 5 V on the load side with VBUS open: no back-feed.
3. **Charger with a battery simulator, no cell.** Second lab supply at 3.8 V, limit 200 mA with a 4.7 ohm series resistor, on BAT. TS fed from a decade resistance box set to the 25 C value. VBUS 5 V limit 300 mA. Check REGN, SYS, ILIM, I2C ACK, default registers. Fault injection: decade box to the 0 C, 45 C and 60 C values, **with the MCU held in reset**: charging must stop at the predicted trip points (section 5).
4. **Rails.** Enable 3V3 then 5V0 (MCU order) from the simulator, limit 300 mA; check 3.3 V, ripple, soft start; short each header output with the limit applied; 10 min short per REQ-085.
5. **First cell.** Only now. Cell with its own PCM inside a fire-safe container, in-line ammeter, attended. VBUS limit 500 mA. Firmware limit ICHG 192 mA (0.2C of 1,000 mAh), then 512 mA, then at most 960 mA in later sessions (cell maximum 1,000 mA; the ILIM ceiling holds the input at 0.42 to 0.53 A anyway). Check SYS_MIN reads 3.0 V after boot and EN_ILIM reads 1 (section 4a). Cell surface temperature logged. Observe cut-off at the 4.2 V and the timer.
6. **Fault injection on the cell side** (REQ-314 to 318, 320): MCU in reset; MCU hung; charger registers at default; TS at 0 and 46 C; reversed cell simulator; VBUS 20 V; PCM short on a sacrificial cell; **the discharge cases FI-1 to FI-8 of section 4a (VBAT 3.2 to 4.2 V, standby, boot, recovery, EN_ILIM cleared)**. Pass criteria are the table in section 4.
7. **Full cycles** (20 forced low-battery cycles, REQ-307) with the loads of the budget profile, attended.

## 11. Open items by owner

- **Datasheets not opened (ASSUMPTION marks):** ST25R3916 reader field-on current; display backlight current; BQ25896 TJ-to-ambient thermal resistance and the rest of the register map; BQ25896 efficiency below 2 A; NTC R-T table; cell short-circuit threshold, self-discharge and thickness; STM32U585 I/O current limits (DS13086 Table 31: 20 mA per pin, 120 mA total, quoted in ADR-0006; the multi-pin fault case is R3a-F03); USB Type-C Rd tolerance. These feed the budget as marked.
- **Added by WP-029:** written Varta confirmation of the 56457 201 016's capacity (typical and minimum), 1,000 mA charge limit, 5 h timer and 64 mA termination, short-circuit and self-discharge data, lifecycle (the "EOL" in the sheet header), certificates and test reports, drawing 1 0819 800227 (tolerances), and a small-quantity route (MOQ 600); BQ25896 REG10 (TS percentage layout), charger current while the battery monitor runs, typical conversion time; TPS63802 and TPS61023 efficiency at 0.5 to 1.5 A (the REQ-321 headroom depends on it); eFuse limit tolerance.
- datasheet-researcher (not spawned): the items above. sourcing-scout (not spawned): Varta 56457 201 016 price and stock in CAD, lifecycle, and 2 or more distributors.

## 12. Conflicts and requests for other owners (DECISIONS NEEDED)

- **electrical-lead (WP-019):** BOM `bom/t1-should-cost.csv` line 23 (cell) and line 24 (connector, now 3-pin) were changed by power-engineer in WP-029 (data only, no price change); ILIM resistor is 750 ohm; the BQ25896 OTG pin goes to GND; every load-switch and boost enable gets a pull-down (4a, T7); new lines: eFuse TPS259470A, boost TPS61023, reverse-battery P-FET, NTC network resistors, ILIM resistor, RTC LDO option, a third TPS2553 if the SD card gets one. **Line 21 TPS2553-class is qty 5** (3V3 header, 5V header, chip slot, microSD+IR, 5V_LF), plus two gating switches on line 44 (3V3_RF, 3V3_LCD) and, in isolation route 1, one more line-44-class switch (3V3_ISO); the standby budget counts the seven that exist today. Also: (a) REQ-071 and REQ-085: settled by ADR-0006 (330 ohm plus isolation switches; the switches' standby cost is budget section 10); (b) the U585 has I2C1 to I2C4: I2C1 power (private), I2C4 slot, I2C3 header (ADR-0007), so nothing is shared; (c) D+/D- sharing between the MCU's USB and the charger's detection.
- **mechanical-engineer:** the bay in section 9.
- **firmware-engineer (WP-020):** the RF arbiter (one of NFC, 125 kHz, Sub-GHz TX **and IR TX** at a time, R1) is also a power requirement: without it the all-on corner is 2.30 A with margin at 3.2 V, and IR on top of NFC is 2.10 A at the loaded 3.0 V (budget section 2); sustained-load rules R2 and R3 (4b); discharge-temperature rules T1 to T7 and charger invariants I1 to I5 (4a); TPS63802 MODE high while any radio is on (section 14); the boot register settings in section 6 (SYS_MIN 3.0 V, ICHG at most 960 mA, timer 5 h, termination 64 mA); low-battery thresholds in section 7; MCU independent watchdog; BATFET_DIS handling; TS polling for REQ-315.
- **compliance-engineer:** cell certificates and test reports (REQ-408, WP-014); shipping class of the pack.
- **architect:** options a to c in section 5; the hardware discharge cut-off in section 4 and X-06 (4a: keep firmware-only only if FI-1 to FI-8 pass at EVT); the cold limit and REQ-609 (4a); REQ-321's wording (4b); ADR-0013, architecture section 3.3 and STATUS still quote 1,320 mAh, 402 ohm, 1.59 A, 1.74 A and 14.3 h: replace with the figures in the budget file.

## 13. Conflicts with `docs/hardware/block-diagram.md` (electrical-lead, WP-019; not edited)

Read at the end of the task, after this design was drawn. electrical-lead decides; I list what differs.

| Their file | This design | Reason |
|---|---|---|
| `+5V_HDR` from the charger's OTG boost (lines 21, 43) | Separate TPS61023 boost off SYS; OTG never enabled | REQ-310: the OTG boost drives the VBUS node; on a sink-only port that is a back-feed hazard. Also lets the header be off while VBUS is present. |
| Input protection disconnects above 14 V (line 132) | eFuse OVLO about 6.0 V, behind it the charger's 14 V ACOV | 14 V would pass 12 V to a 5 V-only board's input; the eFuse protects at 6 V and survives 23 V (abs max 28 V) |
| microSD and IR receiver on `+3V3_AON` (line 15) | Both gated by a load switch | SD cards idle at 100s of uA (A), the IR module 0.35 mA (A): they would be about 90% of the 116 uA standby budget |
| `+3V3_RF`, `+3V3_LCD` switched rails | Adopted as drawn | Matches my standby arithmetic (radios asleep and unpowered) |
| `+3V3_LF` for the 125 kHz driver (line 17) | Becomes `5V_LF` off the 5V0 boost | rf-plan D-RF4 and the EM4095 datasheet: VDD 4.1 to 5.5 V; 3.3 V cannot run it (section 14) |
| I2C1 charger and gauge, I2C4 slot, I2C3 header (lines 77, 96, 97) | Power bus private: same as theirs | The U585 has I2C1 to I2C4 (ADR-0007), so I2C4 exists; the WB55 concern no longer applies |
| REQ-315 "second tap or ADC on the NTC" (lines 146, 149) | Use the charger's own TS reading over I2C (percentage of REGN); no second tap | A second divider on the NTC would load the TS network and shift the cut-off. Register details of the ADC (conversion start, rate) are not opened: ASSUMPTION |
| Header pins with 330 ohm series resistors (line 63) | Conflicts with REQ-071 | 20 mA through 330 ohm drops 6.6 V, more than the 3.3 V rail: the resistors cannot be that value and also meet 20 mA per pin |
| P1 budget on a 950 mAh cell (line 150) | 950 mAh minimum, 1000 typical (R3-F01 corrected the earlier 1320/1400) | The first 950 mAh figure was right; P1 holds: 142 days worst case before the isolation switches (budget section 3) |

## 14. 125 kHz front end supply and converter frequencies (answers rf-plan WP-008: D-RF4, RF-R7, section 11)

**EM4095 supply (datasheet: https://forums.parallax.com/uploads/attachments/44831/41418.pdf, a copy dated 07/02; revision may be old, check against the EM Microelectronic current datasheet):**

| Item | Value |
|---|---|
| VDD | 4.1 V min, 5 V typ, 5.5 V max; abs max VSS + 6 V |
| Supply current | 5 mA typ, 7 mA max, **excluding antenna driver**; SHD sleep 1 uA typ, 2 uA max |
| Antenna current | 250 mA AC peak recommended maximum, 300 mA absolute (SO16, 70 C/W, junction below 110 C) |
| Supply ripple and noise | **Not specified** ("stabilised supply"); only application notes (rf-plan cites S-EM-AN404: filter below about 20 kHz) |
| Decoupling | 100 nF VDD and DVDD to VSS at the chip |

- **Confirmed: 5 V is required.** 3.3 V is below VDD min, so the LF front end cannot sit on `+3V3_LF` as block-diagram.md draws it. It moves to `5V_LF`.
- **Supply path:** 5V0 boost (TPS61023) -> own TPS2553 switch (EN pulled low, off by default, R_ILIM 86.6 kohm, about 299 mA typ and 325 mA worst, from the 25.9 A*kohm fit, bench-verify) -> LC or ferrite plus 22 uF -> EM4095. A separate switch keeps header-load steps off the LF supply and gives hardware off. Current: field-on typical 103 mA (7 mA + 0.64 x 150 mA peak, A: average of a bridge-driven sine), ceiling 167 mA at the 250 mA limit.
- **Budget effect** (budget file section 4): 155 mA battery while the field is on (290 mA at the ceiling, 3.2 V), 7.7 mA average at 5% duty, P2 worst case 9.19 h (U585 re-base). Thermal: TPS61023 flagged at 5V0 load above 300 mA (budget section 7).
- **Noise strategy:** a boost running in PWM leaves ripple at MHz, far from 125 kHz and its sidebands (kHz). The risk is low-frequency ripple: PFM bursts and load steps. So (1) the LF field is only on while the 5V0 load is high enough for PWM (PFM threshold not read: ASSUMPTION, verify), (2) 22 uF plus 100 nF at the chip, (3) rf-engineer raises CAGND toward 1 uF as rf-plan says, (4) **no numeric ripple limit exists in any source I opened.** Proposed acceptance for EVT [A]: 10 mV peak to peak at the EM4095 VDD between 1 kHz and 1 MHz with the field on, then read range M6. Fallback if it fails: raise the boost to 5.4 V and post-regulate 5.0 V with a high-PSRR LDO (part not selected; PSRR at 100 to 150 kHz needs to be at least 40 dB, A).
- Emulation FET, coil and RSER are rf-engineer's. The RSER choice sets the antenna current: a 150 mA design point keeps the supply near 100 mA; 250 mA is the datasheet limit.

**Switching frequencies and harmonics (script section 11):**

| Source | fsw | Basis |
|---|---|---|
| TPS63802 buck-boost, VIN 3.3 V | about 1.4 MHz | DS 8.5, no load, MODE high |
| TPS63802 buck, VIN 4.3 V | about 1.6 MHz | DS 8.5 |
| TPS63802 boost, VIN 2.3 V | about 2.1 MHz | DS 8.5 |
| BQ25896 buck | 1.5 MHz | **ASSUMPTION** (the extract names 1.5 MHz only for boost mode, Fig. 3 caption) |
| TPS61023 | not read | switching frequency unknown; PFM at light load (DS 7.4) |

Nearest harmonic to the radio frequencies (offset in kHz): 1.4 MHz: 315 MHz +0, 433.92 MHz -80, 868 MHz +0, 915 MHz -600. 1.6 MHz: -200, +320, +800, -200. 2.1 MHz: +0, -780, +700, -600. 1.5 MHz: +0, +420, -500, +0.

- The frequency is set by the converter and moves with input voltage and load; the extract shows no sync pin or frequency setting. Sweeping 1.3 to 2.2 MHz, only 21% of fsw values keep all four bands 300 kHz or more from a harmonic. **No fixed switching frequency can be chosen to stay clear of the radios.** Harmonics at 300 to 650 times fsw depend on edge rate and layout, and I cannot compute their level.
- Therefore the rule is containment, not avoidance: (1) TPS63802 MODE high (forced PWM, constant frequency, no burst) whenever any radio or the LF field is active; PFM only in sleep. The extract gives no forced-PWM quiescent current: ASSUMPTION that it is a few hundred uA to mA; it is inside the P2 and idle numbers only through the 0.88 efficiency, so measure it. (2) Shielded inductors, at least 15 mm from Zone A (rf-plan section 11, item 5), output pi filter on each converter. (3) Charger off during RF tests (rf-plan: no charge during a read test; firmware cannot start a charge then, but VBUS present must be handled: DECISION for firmware-engineer). (4) EVT acceptance: CC1101 RSSI noise floor with each converter on versus off, desense 3 dB or less (rf-plan row on NFC; same limit proposed).
- 125 kHz itself: 125 kHz is far from the MHz fsw; only a PFM burst rate near 125 kHz plus or minus 20 kHz matters, handled by the forced-PWM rule.
- Backlight boost (electrical-lead's line 26): same rule; its frequency is unknown. PWM dimming must not sit near 125 kHz multiples (rf-plan row 229).
