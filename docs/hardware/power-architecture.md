# T1 power architecture (WP-005)

- Owner: power-engineer. Date: 2026-12-02. Phase 2 (Architecture). Status: **proposal for the architecture gate, not a baseline.**
- Companion: `docs/hardware/power-budget.md` (numbers) and `tools/power_budget.py` (the arithmetic, run with `python3 -I tools/power_budget.py`).
- Nothing is bought. No schematic exists yet (`hardware/power*.kicad_sch` is a NEXT item).

## 0. How to read the evidence

- Datasheets were opened as **text extracts through WebFetch** (a summariser reads the PDF; I did not read the PDF pages myself). Section and table numbers are the ones the extracts gave. `curl` to ti.com and analog.com was refused by the proxy (403) and was not retried. The analog.com MAX17048 PDF and the ti.com `/lit/ds/symlink` PDFs were refused or unanswered; the same documents were read through other URLs listed below.
- Where an extract was cut off (BQ25896 after REG0E, others after 100,000 characters) the missing part is marked **ASSUMPTION**.
- Sources opened 2026-12-02:
  - BQ25896 (SLUSC76C): https://ti.com/lit/gpn/BQ25896 (8.1, 8.3, 8.5, 8.6, Tables 10, 12, 13, 14, 9.2.10.3); https://www.ti.com/document-viewer/BQ25896/datasheet/reg00-slusbu71052 (REG00); https://www.ti.com/document-viewer/BQ25896/datasheet/host-mode-and-default-mode-slusbu73700 (9.3.1); https://www.ti.com/document-viewer/ja-jp/BQ25896/datasheet/41-JAJSFD7C (9.2.7.5.1 JEITA, Japanese edition)
  - BQ24074: https://www.ti.com/lit/gpn/bq24074 (8.1, 8.3, 8.5, 9.3.5, 9.3.6)
  - TPS63802: https://ti.com/lit/pdf/SLVSEU9 (8.1, 8.3, 8.4, 8.5, 9.3)
  - TPS61023: https://www.ti.com/lit/gpn/tps61023 (1, 6.3 to 6.5, 7.3)
  - TPS2553: https://www.ti.com/lit/pdf/slvs841 (4, 6.1 to 6.5, 8.3)
  - TPS25947 family: https://www.ti.com/lit/pdf/slvsfc9 (1, 6.1 to 6.5, 7.3, Table 4)
  - MAX17048: https://www.mouser.com/datasheet/2/609/MAX17048_MAX17049-3126952.pdf (p. 2, 6, 9 to 12, 16)
  - CC1101: https://www.ti.com/lit/swrs061 (Table 4, 4.1). STM32WB55: https://st.com/resource/en/datasheet/stm32wb55vy.pdf (Table 8, features). ST25R3916: https://www.st.com/resource/ja/datasheet/st25r3916.pdf (supply and power-down only).
  - Cells: https://www.farnell.com/datasheets/2026384.pdf, 2026383.pdf, 2026390.pdf, 2026391.pdf (sections 1 to 4); https://cpc.farnell.com/varta/56457-201-016/rechargeable-batt-1ah-3-7v-li/dp/BT07248; https://il.farnell.com/varta/56457-201-012/battery-li-po-1ah-3-7v/dp/2531264; https://uk.farnell.com/varta/56456-701-099/battery-li-po-1-2ah-3-7v/dp/2531271; https://www.mouser.com/datasheet/2/346/ICP622540PMT-519541.pdf

## 1. Findings that change the plan (read first)

1. **The BQ25896 powers up charging at 2048 mA (REG04 default, Table 10), above the 1980 mA the cell allows.** REQ-314 asks for safe power-on defaults. Fix: a hardware ceiling on the input current. The ILIM pin resistor (402 ohm, K_ILIM 320 to 390 A*ohm, 8.5) is always applied; the effective limit is the lower of the register and the ILIM pin (REG00 page). Worst-case charge current is then 1.59 A at 3.0 V (20% under the cell maximum). Verify on the bench (REQ-409).
2. **The charge-temperature cut-off can be hardware-only on the BQ25896 (F39 closed), but not exactly 0 to 45 C.** The TS comparator thresholds are fixed fractions of REGN (VT1 73.25% at 0 C, VT5 34.375% at 60 C for the 103AT curve, 8.5) and are not register-programmable; only the external resistor sets where they fall (9.2.7.5.1). With the cell's NTC the narrowest window is about 42 C wide, so worst-case tolerances cannot both stay inside the cell's 0 to 45 C range. I protect the cold side (lithium plating): worst case cold trip 0.70 C, hot trip up to 45.7 C (0.7 C overshoot; B-model error is of the same size). Options in section 5.
3. **BQ24074-class chargers (hardware ISET) are rejected as the primary part.** Their TS window is fixed at about 0 to 50 C and external resistors "can only widen the window" (BQ24074 8.5 footnote, 9.3.6): 50 C is above the cell's 45 C. They also have no ship mode (9.3.5.5).
4. **No certified cell in the concept's 34 x 46 x 8 mm bay exists in my search.** Recommended: Varta LPP 523450 S PCM W (56457 201 016), 1320 to 1400 mAh, NTC, IEC 62133 ed. 2 and UN 38.3. It needs a bay of about 54 x 36.5 x 8.5 mm (section 9). Its datasheet title (LPP 503759 8HH) and the distributor alias (LPP 523450 S) disagree, and the dimensions come from distributor pages: datasheet-researcher must confirm against the drawing before mechanical-engineer fixes the bay.
5. **Battery life is not the constraint on T1.** P1 standby is about 230 days worst case against 14 days, P2 about 14.3 h worst case against 8 h (budget file). The binding constraints are cell peak current (PCM trips at 2 A minimum) and cell and charger temperature limits.
6. **REQ-071 (20 mA per pin) and REQ-085 (survive a 10 min short) conflict** if pins come straight from the MCU. Needs a buffer or per-pin limiting: electrical-lead (section 12).

## 2. Power tree

```mermaid
flowchart LR
  subgraph USB["USB-C sink"]
    CONN["USB-C receptacle<br/>CC1/CC2 5.1k Rd"] --> ESD["ESD array (REQ-608)"]
  end
  ESD -->|VBUS| EFUSE["eFuse TPS259470A<br/>OVLO ~6.0 V, survives 23 V<br/>reverse-current block (REQ-310, 319)"]
  EFUSE -->|VBUS_SAFE| CHG["BQ25896<br/>charger + power path<br/>ILIM 402 ohm, TS network<br/>I2C 0x6B (private bus)"]
  CELL["Cell: Varta LPP523450S PCM W<br/>PCM: OV/UV/OC/SC (REQ-317)<br/>NTC 10k"] -->|BAT_RAW| RPF["Reverse-battery P-FET (REQ-318)"]
  RPF -->|BAT| CHG
  RPF -->|BAT| GAUGE["MAX17048 gauge<br/>(always powered from BAT)"]
  CELL -.NTC.-> CHG
  CHG -->|SYS 3.5-4.4 V| BB["TPS63802 buck-boost<br/>3V3_MAIN, 2 A"]
  CHG -->|SYS| BOOST5["TPS61023 boost 5V0<br/>EN default low"]
  CHG -->|SYS| BLBOOST["Backlight driver (electrical-lead)"]
  BB -->|3V3_MAIN, always on| MCU["STM32WB55 MCU domain<br/>(always-on, owns power control)"]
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
```

Notes on the tree:
- **Always-on domain:** the MCU, charger, gauge and the 3V3_MAIN buck-boost are the always-on set. T1 has no Linux domain. For T2 and T3 the MCU must gate the Linux supplies; the compute-interface ADR (REQ-011) needs a SYS rail and a gated 3V3/5V pair on the connector (open item).
- **I2C isolation (F49):** the charger and gauge sit on `I2C_PWR`, connected to nothing else: not to the chip-slot contacts (REQ-220), not to the GPIO header. The charger's registers are therefore unreachable from an accessory.
- **No back-feed (REQ-310):** the BQ25896 OTG boost is never enabled (firmware must not set it) and the eFuse's reverse-current blocking (7.3.7) is the hardware guard if it does. The 5 V header comes from a separate boost off SYS.
- **QON** (BQ25896 pin) is wired to the power button: low for 0.9 to 1.3 s leaves ship mode (8.6).

## 3. Recommended parts and second sources

| Function | Primary | Why (datasheet) | Second source or fallback | Notes |
|---|---|---|---|---|
| Input protection | TI TPS259470A (WSON 2 x 2) | 2.7 to 23 V, abs max 28 V (6.1/6.3); adjustable OVLO 1.20 V (7.3.3); true reverse-current blocking (7.3.7); 28 mohm typ, 45 max (6.5) | TPS259470L (latch-off) or TPS259474A (circuit breaker), same Table 4; a different-vendor eFuse is ASSUMPTION, not checked | OVLO set to 6.0 V with the divider of Eq. 2; current limit about 1.5 A (RILM = 3334 / ILIM, Eq. 5). New BOM line. |
| Charger, power path | TI BQ25896 (WQFN-24) | Cut-off in hardware (9.2.7.5.1); ILIM pin ceiling (8.5); BATFET ship mode, 12 uA typ / 23 max (8.5); VBUS abs max 22 V (8.1) | BQ25895 (same family, ASSUMPTION: pin-compatible, not opened). Fallback architecture: BQ24074 rejected for the 50 C window (finding 3) | Line 18 of the BOM stands. |
| Fuel gauge | Analog Devices MAX17048G+T10 | 3 uA typ / 5 max hibernate, 23 / 40 uA active (p. 2); no sense resistor | BQ27220 (TI; ASSUMPTION, not opened) | **No numeric SOC accuracy in the datasheet** (plots only, p. 5, 7): REQ-306 (+/-5%) is not proved; test at 0, 25, 45 C. |
| 3V3 main | TI TPS63802 (VSON-10) | 1.3 to 5.5 V in, 2 A (1, 8.5); Iq 11 uA typ (8.5); 600 nA max shutdown; soft start 321 us + 224 us (8.5); R_theta_JA 81 C/W (8.4) | TPS63900 (WP-015; ASSUMPTION, not opened) | Efficiency is figures only (10-5 to 10-9), not read. |
| 5V header supply | TI TPS61023 (SOT-563) | 0.5 to 5.5 V in, 3.7 A switch, 0.9 uA Iq, true load disconnect in shutdown (6.5, 7.3.2) | TPS61022 (ASSUMPTION, not opened) | New BOM line. R_theta_JA 142.7 C/W: keep the header limit at 250 mA. |
| Header and accessory limiters | TI TPS2553 (SOT-23-6), two | 2.5 to 6.5 V (6.3); adjustable 75 mA to 1.7 A (6.5); soft start, reverse-voltage protection (6.5, 8.3.2) | TPS2553-1 (latch-off), TPS2552 (active-low): same datasheet, Table 4-1 | Pull EN low so outputs are off by default (REQ-072). R_ILIM 130 k (3V3) and 105 k (5V). |
| Reverse-battery guard | P-channel MOSFET, Vds >= 12 V, Rds(on) <= 40 mohm at 2.5 V gate, >= 3 A | none read | ASSUMPTION, part TBD | Gate to GND; conducts both ways when the cell is correct. |
| Cell | Varta LPP 523450 S PCM W, 56457 201 016 | section 9 | other cells in section 9 | Lifecycle unknown. |
| Connector | JST PH 3-pin SMD, keyed (cell + NTC + cell-) | not read | ASSUMPTION | Line 24 of the BOM is a 2-pin: it needs a third pin for the NTC. |

## 4. Protection matrix (which hazard stops without firmware)

| Hazard | Protection | Works with firmware absent or hung? | REQ | Verified by |
|---|---|---|---|---|
| Cell over-charge | Cell PCM: OV 4.275 V +/-25 mV (Varta datasheet section 2); charger VREG default 4.208 V (Table 12) | Yes | 301, 314, 317 | Bench: raise charger set-point with a lab supply on BAT, current-limited |
| Over-discharge | Cell PCM: UV 2.3 V +/-58 mV; firmware stops at 3.2 V first | PCM yes; early stop needs firmware | 301, 307, 317 | Discharge into an electronic load |
| Over-current, short | Cell PCM: OC 2 to 4.5 A, 8 to 16 ms (datasheet); **short-circuit threshold is not stated in the extract** | Yes (PCM) | 317 | Short-circuit test on the cell with PCM, bench fuse in line. Open item: get the short-circuit data from Varta |
| Charge current | ILIM resistor ceiling (section 1); charger default registers | Yes | 314 | Measure with MCU in reset and registers at default |
| Charge voltage | VREG default 4.208 V vs cell 4.2 V +/-50 mV | Yes (accuracy of VREG not read: ASSUMPTION) | 314 | Measure at termination |
| Charge too cold or too hot | TS network on the cell NTC into the charger's fixed comparators (section 5) | Yes, MCU held in reset (F39) | 301, 601, 316 | Decade resistor box on TS: step through 0 to 50 C equivalents with MCU in reset |
| Charge never ending | Charger safety timer, 12 h default (Table 13); termination | Yes | 314 | Hold termination off, observe timer |
| Charger left in odd state if MCU dies | Watchdog 40 s default (Table 13): registers reset to default except IINLIM, VINDPM, BATFET bits (9.3.1) | Yes | 320 | Stop the MCU mid-charge |
| Hot cell on discharge | MCU reads TS percentage over I2C and enters ship mode (BATFET_DIS, survives the watchdog reset, 9.3.1) | **No: needs MCU** (REQ-316 allows MCU, forbids Linux) | 315 | Fault injection on the NTC with the MCU running |
| VBUS over-voltage | eFuse OVLO 6.0 V, abs max 28 V; charger ACOV 14 to 14.6 V behind it (8.5) | Yes | 319 | Lab supply 5 to 20 V, current-limited |
| Back-feed into host | eFuse reverse-current blocking; OTG never enabled | Yes | 310 | Measure VBUS with the host side open, battery charged |
| Reversed cell | Keyed 3-pin connector plus the P-FET | Yes | 318 | Connect a reversed cell simulator, current-limited |
| Header short | TPS2553 current limit and thermal shutdown (6.5, 8.3) | Yes | 072, 085, 309 | Short each output to GND for 10 min |
| MCU brown-out | STM32 brown-out reset; charger falls to defaults at watchdog expiry | Yes | 320 | Ramp VDD down |

Residual risk, stated plainly: **discharge over-temperature (REQ-315) depends on the MCU.** A hung MCU is covered by the MCU's independent watchdog (firmware-engineer), and the cell PCM and the charger's thermal regulation (120 C junction, Table 14) are the last layers. A second, hardware discharge cut-off (a comparator on the NTC acting on the BATFET) is possible; I recommend it only if the architecture gate wants REQ-315 independent of firmware. DECISION below.

## 5. Hardware charge-temperature cut-off (F39)

- Circuit: BQ25896 REGN -> RT1 -> TS pin; the cell's 10 k NTC (B 3380) from TS to GND; **RT2 omitted**. The topology was recovered from the datasheet's own example (RT1 5.24 k, RT2 30.31 k, thermistor 27.28 k at 0 C and 3.02 k at 60 C reproduce 73.26% and 34.39% of REGN; the script checks this).
- The comparators run whenever the charger is powered; the cut-off is not a register function (ASSUMPTION: no bit disables TS sensing; the register map was not fully read). A write to the JEITA registers only changes current or voltage in the cool and warm bands; it cannot widen the cold and hot cut-offs.
- Result for RT1 = 9.53 k, 0.1% (script section 3): nominal cut-off 1.74 C and 44.47 C; worst case over resistor 0.1%, NTC R25 +/-1%, B +/-1% (ASSUMPTION), VT +/-0.5 points (8.5): cold 0.70 to 2.76 C, hot 43.29 to 45.68 C. JEITA cool band ends at 7.3 C, warm band starts at 32 C (T2, T3 fixed percentages).
- Why not centred on 0 to 45 C: the ratio VT1/VT5 fixes the window at no less than about 42.7 C wide, nominal. With RT1 = 9.76 k the corners fit (0.17 to 44.96 C) with essentially no margin, and the B-model differs from the real thermistor table by about 3% of resistance at 0 C (28.2 k modelled, 27.3 k for the datasheet's 103AT), roughly 0.7 C. I chose margin on the cold side. **The real R-T table of the cell NTC is needed before the resistor is frozen.**
- Options if the 0.7 C hot overshoot is not accepted (DECISION): (a) a window comparator on the charger CE pin, about three parts, hardware-only, exact 0 and 45 C trip points; (b) accept; (c) keep JEITA warm-band voltage reduction on (firmware, so not independent).

## 6. Power-on defaults versus cell limits (REQ-314)

| Item | Charger default | Cell limit (Varta datasheet section 2) | Result |
|---|---|---|---|
| Charge voltage | 4.208 V (Table 12) | 4.2 V +/-50 mV | Inside, with accuracy ASSUMPTION |
| Charge current | 2048 mA (Table 10) | 1980 mA max | **Over, capped by ILIM**: worst-case 1.59 A |
| Input current | 500 mA register default, lower of register and ILIM pin | n/a | 0.79 to 0.98 A ceiling from ILIM |
| Safety timer | 12 h (Table 13) | recommended 2.5 h charge timer | Firmware sets 6 h; 12 h default is accepted as a last resort |
| Thermal regulation | 120 C (Table 14) | n/a | OK |
| Charge cut-off 50 mA or 2.5 h (cell) | termination current default not read | | ASSUMPTION: firmware sets 70 mA |

Firmware sets at boot (firmware-engineer, WP-020): ICHG 1000 mA, VREG 4.20 V, termination 70 mA, timer 6 h, JEITA warm-band voltage reduced, watchdog serviced. None of that is relied on for safety.

## 7. States, ship mode, wake

| State | What is on | How entered | How left |
|---|---|---|---|
| Ship mode (hard off) | Charger BATFET off; gauge and PCM only | MCU sets BATFET_DIS; the charger acts 10 to 15 s later (8.6) | Power button on QON low 0.9 to 1.3 s, or plugging VBUS |
| Sleep (P1) | MCU Stop 2; radios asleep; display and SD gated off; 3V3 buck-boost idle | MCU | Button, charger INT, gauge ALRT, RTC alarm |
| Idle | Display on, MCU awake | | |
| Active (P2) | Tools as per budget profile | | |
| TX peak | CC1101 TX, NFC field, IR | | |

- REQ-253 (button response in 100 ms with Linux off) is met trivially on T1: the MCU is the only processor.
- REQ-307 low-battery thresholds for the MCU domain: warn at 3.5 V, save state at 3.3 V, ship mode at 3.2 V or gauge SOC <= 2% (cell recommended cut-off 3.0 V + 0.2 V margin for sag at 1 A across ~0.2 ohm; PCM UV 2.3 V is the hard backstop).
- RTC (REQ-311, Should): ship mode removes the cell from SYS, so the RTC stops. Option: a nano-power LDO from the cell side feeding the STM32 VBAT pin, about 1.5 uA (ASSUMPTION; included in the ship-mode drain).
- Cold (REQ-609, Should): the cell sheet and the distributor page disagree on the discharge limit (-20 C vs -10 C; section 9). At -10 C the cell is at the edge of its range and capacity falls (not budgeted). **Treat -10 C as the limit until Varta confirms.**

## 8. USB-C input (REQ-302, 310, 319)

- Sink only: CC1 and CC2 each 5.1 kohm to GND (Rd; value is from my memory of the USB Type-C specification: ASSUMPTION, spec not opened). No PD controller on T1 (plain 5 V from any charger: REQ-302). A 15 W charger offers 5 V at up to 3 A; T1 pulls at most 0.98 A.
- VBUS: ESD diode, then the eFuse. The ESD diode must stand off 20 V steady state (REQ-319) yet clamp 8 kV contact discharge (REQ-608) below the eFuse's 28 V absolute maximum: these two do not fit in one common TVS. electrical-lead selects; flag for the layout and ESD review.
- BQ25896 D+/D- detection (BC1.2) is automatic after plug-in (AUTO_DPDM_EN, ASSUMPTION from memory); it shares the connector's D+/D- with the MCU USB. Needs a decision (section 12).

## 9. Battery

| # | Cell | Capacity | Size (mm) | NTC | Certificates | Charge / discharge limits | Status |
|---|---|---|---|---|---|---|---|
| 1 | **Varta LPP 523450 S PCM W, 56457 201 016** (datasheet titled LPP 503759 8HH) | 1320 min / 1400 typ mAh | 34.5 W x 52 D (cpc.farnell page); thickness not listed, ASSUMPTION about 5.3 (sibling 56457 201 012 is 5.3) | 10 k +/-1%, B 3380 | IEC 62133 ed. 2, UN 38.3, cell UL 1642 (datasheet 2026384 section 4) | 4.2 V, 1980 mA max charge; 0 to 45 C charge; discharge 2000 mA, -20 to 60 C (sheet) vs -10 to 60 C (page) | Price GBP 12.50 (qty 1, 2 in stock at CPC); lead time 28 weeks seen at another listing; status not stated |
| 2 | Varta LPP 523450 S PCM, 56457 201 012 | 950 / 1000 mAh | 34.5 W x 52 D x 5.3 | 10 k, B 3380 (2026383) | IEC 62133 ed. 2, UN 38.3, UL 1642 | 1000 mA charge | **No longer manufactured** |
| 3 | Varta LPP 503562 S PCM PC, 56456 701 099 | 1150 / 1200 mAh | 36.6 x 64.5 x 6.4 | 10 k, B 3435 (2026390) | IEC 62133 ed. 2, UN 38.3, battery UL 2054 | 1150 mA charge, -10 to 60 C | **No longer manufactured**; too long |
| 4 | Varta EZPack XL 2P/LPP503562 S, 56456 702 099 | 2300 / 2400 mAh | not read; 48 g | 10 k, B 3435 (2026391) | IEC 62133 ed. 2, UN 38.3, UL 2054 | 2300 mA charge | Too large and heavy for T1; sizing reference for T2 and T3 |
| 5 | Renata ICP622540PMT | 550 min / 600 mAh | 42.5 x 25.7 x 6.5 max | **not shown** | IEC 62133 in the title; UN 38.3 not shown | 600 mA charge (1C), 0 to 45 C | Fits the old bay; capacity and NTC fail; not compliant until an NTC variant and UN 38.3 are shown |

- All Varta values come from the Farnell datasheet extracts; none of the three Varta datasheets states dimensions (the extract found none). The Jauch LP523450JU of WP-015 line 23 shows no NTC or certificate and is not a candidate.
- Recommended: **#1**. It carries the NTC the charger needs and the certificates REQ-408 asks for. Capacity covers P2 at about 2x and P1 at about 16x the targets.
- **Bay request (mechanical-engineer):** at least 54 L x 36.5 W x 8.5 T mm inside, against the concept's 34 x 46 x 8. The calculation: 52 + 2 = 54 and 34.5 + 2 = 36.5 for end stop and side ribs; thickness 5.3 + 0.6 swelling (10%, REQ-354) + 1.6 foam = 7.5, rounded up for the unconfirmed thickness. Cell mass 20 g (page) to 25 g (sheet) against the concept's 30 g allowance. ASSUMPTION until datasheet-researcher reads the drawing.
- **Flag (charter):** the cell's certificates are quoted from the datasheet; the certificates and test reports themselves were not seen. compliance-engineer must obtain them (REQ-408, WP-014) before purchase approval.
- Lifecycle risk: two sibling Varta parts are marked "No longer manufactured". The recommended part's status is not shown.

## 10. First power-up and bring-up order (REQ-409 and the charter's lithium rules)

Rules for all steps: bench supply with current limit set before connecting; no cell until step 5; cells only on a fire-safe surface (metal tray, LiPo bag); charging attended, never unattended; stop at any smell, swelling, or cell above 40 C. Record each step.

1. **Cold inspection, no power.** Resistance VBUS, SYS, BAT, 3V3, 5V0 to GND (none below 1 kohm except the divider paths); reverse-diode polarity; confirm RT1, R_ILIM and TS parts against the BOM.
2. **Input stage.** Lab supply to VBUS, limit 50 mA, no cell, no loads fitted (charger and boost not populated for the first board if the layout allows, otherwise EN lines held low). Raise 0 to 5.0 V: eFuse closes. Then 6.5 V: output opens (OVLO). Then 20 V with limit 100 mA: survives, output stays off. Reverse: apply 5 V on the load side with VBUS open: no back-feed.
3. **Charger with a battery simulator, no cell.** Second lab supply at 3.8 V, limit 200 mA with a 4.7 ohm series resistor, on BAT. TS fed from a decade resistance box set to the 25 C value. VBUS 5 V limit 300 mA. Check REGN, SYS, ILIM, I2C ACK, default registers. Fault injection: decade box to the 0 C, 45 C and 60 C values, **with the MCU held in reset**: charging must stop at the predicted trip points (section 5).
4. **Rails.** Enable 3V3 then 5V0 (MCU order) from the simulator, limit 300 mA; check 3.3 V, ripple, soft start; short each header output with the limit applied; 10 min short per REQ-085.
5. **First cell.** Only now. Cell with its own PCM inside a fire-safe container, in-line ammeter, attended. VBUS limit 500 mA. Firmware limit ICHG 250 mA (0.2C), then 500 mA, then 1 A in later sessions. Cell surface temperature logged. Observe cut-off at the 4.2 V and the timer.
6. **Fault injection on the cell side** (REQ-314 to 318, 320): MCU in reset; MCU hung; charger registers at default; TS at 0 and 46 C; reversed cell simulator; VBUS 20 V; PCM short on a sacrificial cell. Pass criteria are the table in section 4.
7. **Full cycles** (20 forced low-battery cycles, REQ-307) with the loads of the budget profile, attended.

## 11. Open items by owner

- **Datasheets not opened (ASSUMPTION marks):** ST25R3916 reader field-on current; display backlight current; BQ25896 TJ-to-ambient thermal resistance and the rest of the register map; BQ25896 efficiency below 2 A; NTC R-T table; cell short-circuit threshold, self-discharge and thickness; STM32WB55 I/O current limits (Table 21) and I2C instance count; USB Type-C Rd tolerance. These feed the budget as marked.
- datasheet-researcher (not spawned): the items above. sourcing-scout (not spawned): Varta 56457 201 016 price and stock in CAD, lifecycle, and 2 or more distributors.

## 12. Conflicts and requests for other owners (DECISIONS NEEDED)

- **electrical-lead (WP-019):** BOM `bom/t1-should-cost.csv` line 23 (cell) and line 24 (2-pin connector) change; new lines: eFuse TPS259470A, boost TPS61023, reverse-battery P-FET, NTC network resistors, ILIM resistor, RTC LDO option, a third TPS2553 if the SD card gets one. Line 21 TPS2553-class qty 2 stands. Also: (a) REQ-071 and REQ-085 cannot both be met with bare MCU pins; (b) STM32WB55 has two I2C controllers (ASSUMPTION, from memory), the design wants power bus, chip-slot bus and header bus: the power bus stays private, slot and header may share; (c) D+/D- sharing between the MCU's USB and the charger's detection.
- **mechanical-engineer:** the bay in section 9.
- **firmware-engineer (WP-020):** the RF arbiter (one of NFC, 125 kHz, Sub-GHz TX at a time) is also a power requirement: without it the all-on corner is 2.09 A with margin against the cell's 2 A minimum trip (budget section 2); TPS63802 MODE high while any radio is on (section 14); the boot register settings in section 6; low-battery thresholds in section 7; MCU independent watchdog; BATFET_DIS handling; TS polling for REQ-315.
- **compliance-engineer:** cell certificates and test reports (REQ-408, WP-014); shipping class of the pack.
- **architect:** options a to c in section 5 and the hardware discharge cut-off in section 4.

## 13. Conflicts with `docs/hardware/block-diagram.md` (electrical-lead, WP-019; not edited)

Read at the end of the task, after this design was drawn. electrical-lead decides; I list what differs.

| Their file | This design | Reason |
|---|---|---|
| `+5V_HDR` from the charger's OTG boost (lines 21, 43) | Separate TPS61023 boost off SYS; OTG never enabled | REQ-310: the OTG boost drives the VBUS node; on a sink-only port that is a back-feed hazard. Also lets the header be off while VBUS is present. |
| Input protection disconnects above 14 V (line 132) | eFuse OVLO about 6.0 V, behind it the charger's 14 V ACOV | 14 V would pass 12 V to a 5 V-only board's input; the eFuse protects at 6 V and survives 23 V (abs max 28 V) |
| microSD and IR receiver on `+3V3_AON` (line 15) | Both gated by a load switch | SD cards idle at 100s of uA (A), the IR module 0.35 mA (A): they would be about 90% of the 116 uA standby budget |
| `+3V3_RF`, `+3V3_LCD` switched rails | Adopted as drawn | Matches my standby arithmetic (radios asleep and unpowered) |
| `+3V3_LF` for the 125 kHz driver (line 17) | Becomes `5V_LF` off the 5V0 boost | rf-plan D-RF4 and the EM4095 datasheet: VDD 4.1 to 5.5 V; 3.3 V cannot run it (section 14) |
| I2C1 charger and gauge, I2C4 slot, I2C3 header (lines 77, 96, 97) | Power bus private: same as theirs | I memory-recall that the STM32WB55 has only I2C1 and I2C3 (ASSUMPTION; not opened): check that I2C4 exists |
| REQ-315 "second tap or ADC on the NTC" (lines 146, 149) | Use the charger's own TS reading over I2C (percentage of REGN); no second tap | A second divider on the NTC would load the TS network and shift the cut-off. Register details of the ADC (conversion start, rate) are not opened: ASSUMPTION |
| Header pins with 330 ohm series resistors (line 63) | Conflicts with REQ-071 | 20 mA through 330 ohm drops 6.6 V, more than the 3.3 V rail: the resistors cannot be that value and also meet 20 mA per pin |
| P1 budget on a 950 mAh cell (line 150) | 1320 mAh minimum, 1400 typical | The recommended cell differs; P1 holds on either |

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
- **Budget effect** (budget file section 4): 155 mA battery while the field is on (290 mA at the ceiling, 3.2 V), 7.7 mA average at 5% duty, P2 worst case 14.3 h. Thermal: TPS61023 flagged at 5V0 load above 300 mA (budget section 7).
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
