# T1 part selection (WP-019)

- Owner: electrical-lead. Date: 2026-12-02. Phase 2 (Architecture). Status: **proposal for the architecture gate, not a baseline.** Nothing is bought (REQ-404). No schematic or layout.
- **REV-003 fix round, 2026-12-02 (electrical-lead):** R3-F03 adds sections 8.3 to 8.6 (unpowered header case, options, recommendation, text for O-9 and ADR-0006); R3-F08 corrects the I/O count and adds 2.6 (ZIT6 or ZIT6Q); R3-F12 adds 8.5 (iButton). Facts read this round: STM32U585 DS13086 Table 30 and 31 pp151-152 (Mouser copy via WebFetch); SN74CB3Q3245 datasheet (ti.com/lit/gpn/sn74cb3q3245) Sec 1, 2, 4.1, 4.3, 4.5, 4.6 and package addendum; TPD1E05U06 (ti.com/lit/gpn/tpd1e05u06); DS1990A (analog.com); DS9092 pages; Digi-Key.ca pages for the MCU (both variants) and the switch. WebFetch returns summaries, so page numbers are the summary's. Datasheet Table 2 and the ordering page were not retrievable this round (the fetch cut off before them): the 113 and 111 figures are as read by REV-003 and are marked so.
- **REV-003a fix round, 2026-12-02 (electrical-lead; R3a-F01, R3a-F09):** the SN74CB3Q3245 switches may not sit on 3V3_MAIN: their datasheet ICC is 1 mA typ and 2 mA max each, switch on or off, which breaks REQ-305 P1. Section 8.4a compares two routes and recommends route 1 (same part, powered from a load-switched 3V3_ISO rail, slot DETECT sensed around the switches by a P-FET). Sections 8.4, 8.6, 11 and 12 updated; P1 and P2 figures are quoted from `docs/hardware/power-budget.md` section 10 (power-engineer's script, controlling); BOM and edge-time figures come from `python3 -I bom/rollup_r3a.py`. The cell is repriced in `bom/t1-should-cost.csv` line 23.
- Companions: `docs/hardware/block-diagram.md`, `docs/interfaces/t1-buses.md`, `bom/t1-should-cost.csv` and `.md` (updated, 44 lines). Power-engineer's `docs/hardware/power-architecture.md` (WP-005) and rf-engineer's `docs/hardware/rf-plan.md` (WP-008) were read; where they decide a block I adopt their choice and say so.
- **How the facts were read.** `curl` to st.com, ti.com and analog.com returned proxy 403 and was not retried. Datasheets and product pages were read through WebFetch, which returns a summary of the page, so section and page numbers are the summary's. A first WebFetch on a URL I had constructed went unanswered and was skipped. Stock and prices come from distributor pages (Digi-Key.ca, LCSC, Future Electronics) and one aggregator page (findchips), read 2026-12-02 unless stated. Anything not opened is marked **ASSUMPTION**. No datasheet file was downloaded to disk.
- No RF schematic, matching network or antenna topology is in this file (REQ-422, O-7). Part numbers are BOM facts only.

## 1. Summary

| Block | Recommended | Alternate or second source | Lifecycle | Stock (two sources) | Price (CAD) | Status |
|---|---|---|---|---|---|---|
| MCU | **STM32U585ZIT6** (LQFP144, radio-free, LDO, 113 I/O) | STM32U585ZIT6Q (SMPS, 111 I/O, rejected 2.6); STM32U585VIT6 (LQFP100, too few I/O); STM32U575ZIT6; STM32WB55RGV6 or STM32WB5MMG module (radio) | Active | Mouser 270, ST direct 270, Avnet Silica 120, EBV 41,340 (min 60); Digi-Key.ca 0 (52 wk) | 22.83 qty 1, 17.91 qty 10 (Digi-Key.ca table) | ADR-T1-01 |
| Sub-GHz | CC1101RGPR | Si4463 (not stock-checked); CC1101EM module for Proto-A | Active | Digi-Key 33,288; Mouser 32,131; LCSC 14,562 (WP-015, second pass) | 2.79 / 7.38 (LCSC / Digi-Key) | adopted from WP-015 |
| NFC 13.56 MHz | **ST25R3916B-AQET** | ST25R3916-AQET (non-B); NXP PN5180 | Active (AQWT package is NRND) | Digi-Key.ca 1,213; LCSC 723 | 10.04 / 8.69 at 10 | ADR-T1-02 |
| 125 kHz | EM4095 + wound coil (rf-plan D-RF4) | discrete FET driver and MCU timer | not stated | not checked | 4.50 ESTIMATE | rf-engineer's choice |
| Display | **Orient AFR240320A0-2.0INTM** | DLC-T2.0ASC#1 (datasheet not found); Waveshare 2inch LCD Module (Proto-A) | Active | Digi-Key.ca 14 (DLC: 18) | 26.90 / 21.13 | ADR-T1-03 |
| Charger | BQ25896 (power-engineer) | BQ25895 (ASSUMPTION); BQ24074 rejected as primary | Active | Digi-Key 164; LCSC 726 (WP-015) | 9.80 | power-engineer |
| Fuel gauge | MAX17048G+T10 | BQ27220 (ASSUMPTION, not opened) | Active | Digi-Key 21,519; LCSC 617 | 7.30 | adopted |
| 3V3 regulator | TPS63802 | TPS63900 (not opened) | Active | Digi-Key 12,968; LCSC 10,601 | 5.38 | adopted |
| USB-C ESD | USBLC6-2SC6 (data lines) | TPD4E05U06 | Active | not read | ESTIMATE | see 7 |
| VBUS protection | TPS259470A eFuse (power-engineer) | TPS259470L, TPS259474A | not checked | not read | 1.90 ESTIMATE | power-engineer |
| GPIO ESD | TPD4E05U06 x4 + series resistors | USBLC6-4SC6 (not opened) | Active | not read | 0.80 ESTIMATE | ADR-T1-04 |
| Header and slot isolation | **2 x SN74CB3Q3245RGYR on a load-switched 3V3_ISO rail** (R3-F03, re-powered by R3a-F01) | SN74CB3T3245PWR (route 2, compared in 8.4a and not chosen); SN74CB3Q3345RGYR | Active | Digi-Key.ca 2,456 (second seller not read) | 1.87 qty 1, 1.349 qty 10 | 8.3 to 8.4 |
| iButton ESD | TPD1E05U06 (R3-F12) | TPD4E05U06 channel | Active | not read | ESTIMATE | 8.5 |

## 2. MCU

### 2.1 Question from rf-plan section 9 and F48

Keep the STM32WB55's radio, use the certified STM32WB5MMG module, or use an MCU without a radio.

| Option | Pros | Cons | Verdict |
|---|---|---|---|
| A STM32WB55RGV6 chip-down | Same family as the Flipper Zero (WP-015); 256 KB RAM | On-chip 2.4 GHz radio is an uncertified transmitter (F48; ST page: 2.4 GHz, BLE 5.4, 802.15.4, up to +6 dBm); needs rf-plan's P2 pi network and a rule that firmware never enables it; Digi-Key stock 0, 52 week lead; LCSC 17 | Rejected |
| B STM32WB5MMG module | Certified module (FCC ID YCP-STM32WB5M001, ISED 8976A-STM32WB5M01 per rf-plan section 9, from its datasheet) | T1 has no Bluetooth requirement; module is LGA86 with an integrated antenna and keep-outs; grant terms and co-location in our product are for compliance-engineer; price and stock not read; RAM 256 KB | Rejected for T1; keep as the fallback if firmware-engineer needs the Flipper stack (O-6) |
| C **STM32U585ZIT6** (no radio) | No transmitter on the MCU, so REQ-400 default deny has nothing to guard and no P2 network is needed; 2 MB flash, 786 KB SRAM; TrustZone, AES, PKA, hash, TRNG (ST page); Stop 2 3.90 uA typ with SMPS and 8 KB RAM retained (datasheet Table 55 p176); stocked at two or more distributors | No Flipper-firmware compatibility (O-6 default is no Flipper code, so no loss today); 113 I/O only in LQFP144 (datasheet Table 2, per REV-003); qty-1 price CAD 22.83 at Digi-Key.ca, which has zero stock | **Recommended** |

### 2.2 Facts used (STM32U585 datasheet through the Mouser copy, https://www.mouser.com/pdfDocs/stm32u585ai.pdf, opened 2026-12-02)

- Cortex-M33 to 160 MHz; 2 MB flash; 786 KB SRAM (722 KB with ECC) (Features p1); supply 1.71-3.6 V; 3 SPI, 4 I2C, 6 U(S)ART, 2 SDMMC, USB OTG FS, 2 op-amps, 2 comparators (Features p1-2).
- Absolute max current: IIO sunk by one pin 20 mA; total sunk and total sourced 120 mA each; injection on FT pins -5/+0 mA; **no per-pin sourced limit is listed** (Table 31, p153). FT pins take up to 5.5 V input, and internal pull-ups and pull-downs **must be disabled to sustain more than 4 V** (Table 30 p152, footnote 5).
- Stop 2, 25 C, 3.0 V: 9.05 uA (LDO) or 3.90 uA (SMPS), 8 KB SRAM2 and ICACHE retained (Tables 53 and 55, pp175-176). **The 3.90 uA applies only to the Q (SMPS) part number; the ZIT6 chosen here is the LDO part at 9.05 uA** (REV-003 R3-F08 b; ordering information p322: "Q = Dedicated pinout supporting SMPS step-down converter", via REV-003).
- ST product page https://www.st.com/en/microcontrollers-microprocessors/stm32u585vi.html: Active, "in volume production"; LQFP100 variants list 79-81 I/Os. ST ZI page: Active. Future Electronics and Digi-Key.ca pages say **114 I/O**, but datasheet DS13086 Rev 2 Table 2 p19 ("GPIOs (legacy/SMPS)") gives **113** for the LDO part and **111** for the SMPS part in LQFP144 (REV-003 R3-F08; not re-read by me this round); the datasheet governs. Future Electronics lists a 13 week factory lead.
- LQFP144 20 x 20 mm needs about 22 x 22 mm of board; mechanical-engineer and pcb-layout-engineer to confirm it fits the 45 x 103 mm board with the display FPC and the coil flex.

### 2.3 Why LQFP144 and not LQFP100

The pin budget in `docs/interfaces/t1-buses.md` section 7 now needs 104 I/O (97 plus 7 added for REV-003: iButton +2, isolation enable +1, interlock sense +3, charge-window status +1). The LQFP100 offers 82 (legacy) or 79 (SMPS). Dropping the 7 reserved compute-interface pins and the 2 optional ones (SWO, TE) still leaves 95, so LQFP100 does not fit without an I/O expander. LQFP144 (113 I/O) leaves 9 spare (7 on the SMPS part). UFBGA132 and UFBGA169 exist but are not proposed for a first-time builder (X-ray-only inspection).

### 2.4 Stock and price

| Part | Distributor | Stock | Lead | Price | Read |
|---|---|---|---|---|---|
| STM32U585ZIT6 | Mouser | 270 | not listed | US$6.45 at 1,080+ | findchips, 2026-12-02 |
| | ST direct | 270 | not listed | US$6.45 at 360+ | findchips |
| | Avnet Silica / EBV | 120 / 41,340 | 16 wk | min order 60 | findchips |
| | Digi-Key.ca | none shown | 52 wk | not shown | 2026-12-02 |
| | LCSC C5271031 | out of stock | | from US$19.6066 | 2026-12-02 |
| | Future Electronics | 0 | 13 wk | 360+ at $5.64 | 2026-12-02 |
| STM32U585VIT6 | Mouser 535, Avnet Americas 540, Avnet Silica 720 | | | US$5.88 at 1,080+ | findchips |
| STM32U575VIT6 | Digi-Key.ca | none, Active | 52 wk | not shown | 2026-12-02 |

Digi-Key.ca (table read 2026-12-02, offset 90000 of the page): STM32U585ZIT6 CAD 22.83 (1), 17.912 (10), 15.9384 (50), 15.3274 (100), 14.46858 (360), 14.11772 (720); stock 0, 360 expected 23-Jun-2027, 52 week lead, Active. The ZIT6Q page shows the identical table, stock 0, 360 expected 01-Dec-2027. ST eStore (https://estore.st.com/en/stm32u585zit6-cpn.html) shows a meta price of US$13.93 with no quantity (about CAD 19.87: not costed). BOM line 1 now uses CAD 22.83 / 17.91 (was a CAD 16.00 ESTIMATE): +CAD 6.83 per unit. The EVT quantity should come from one order at Mouser or ST direct, because 270 is thin. The aggregator page carries no snapshot date.

### 2.5 Check against the scripted-Navi caps (docs/navi/t1-scripted-navi.md sections 9 and 12)

- Flash cap 64 KB is 3.1% of 2 MB; RAM cap 11 KB is 1.4% of 786 KB. Both caps hold with a wide margin, whatever the radio stack, bootloader and recovery take (WP-020 gives the measured free space).
- A full 240 x 320 RGB565 framebuffer is 153.6 KB, or 19.5% of the SRAM; double buffering is 307 KB (39%). So the BOM line's old claim "RAM fits a framebuffer" is true on the U585, but the Navi spec's strip-and-dirty-rectangle plan is still the better one for **bus time**: a full frame at 20 fps needs 24.6 Mbit/s, so SPI1 must run at or above 24.6 MHz (my arithmetic; the ST7789V maximum write clock and the U585 SPI kernel clock limit were not read: ASSUMPTION). Navi D2 stands as a bus-throughput decision, not a RAM one.
- Navi spec assumes a 4 KB flash page and 10,000 erase cycles. For STM32U5 the flash page is 8 KB (ASSUMPTION, from memory, not read); firmware-engineer sizes the 4-page record store from the reference manual.
- Navi section 10 wants the record key in protected storage. The U585 has TrustZone, AES, PKA and secure boot (ST page); a hardware-unique key or protected key store is **not confirmed**. security-engineer decides.

## 3. Sub-GHz (CC1101, adopted)

- Datasheet SWRS061I via https://www.ti.com/lit/gpn/CC1101, opened 2026-12-02: bands 300-348, 387-464, 779-928 MHz (Table 3 p8); 2-FSK, 4-FSK, GFSK, MSK, OOK, ASK shaping (Features p2); 0.6-600 kbps (Features p2); supply 1.8-3.6 V, absolute max 3.9 V (Table 2 p8); output +10 dBm at 315 and 433, +11 at 915, +12 at 868 (Section 4.3 Table 10 p16); 4-wire SPI, SCLK to 10 MHz for single access (Section 10 p29); asynchronous and synchronous serial modes with GDO0 as the TX data input (Section 11.2 p34); QLP 20-pin 4 x 4 mm (Features p2). The extract did not include the GDO signal list (Sec 26), PA_PD, ordering or document history.
- Lifecycle: Active at Digi-Key (WP-015). A TI search result flags CC1100 (not CC1101) as not recommended for new designs.
- Stock and price: Digi-Key 33,288, CAD 7.38/6.38 (WP-015); Mouser 32,131, US$4.52/3.40; LCSC C29953 14,562, US$1.9549/1.6731. Costed at LCSC.
- Alternate: **Si4463** (Silicon Labs, datasheet Si446x Rev 1.4, https://WWW.SILABS.COM/documents/public/data-sheets/Si4464-63-61-60.pdf, opened 2026-12-02): 142-1050 MHz in bands 142-175, 284-350, 420-525, 850-1050 (Table 2 p5), which covers 315, 433, 868 and 915 MHz; (G)FSK, 4(G)FSK, OOK (Features p1); direct mode on GPIO bypassing the FIFOs (Sec 4.3.2.2 p27); 4-wire SPI to 10 MHz; +20 dBm for the Si4463 (Features p1); QFN-20. Lifecycle and stock **not checked**. It is a different register map and driver, so it is a redesign alternate, not a drop-in. The +20 dBm capability is higher than CC1101's +10 to +12 dBm, so firmware and hardware power limits matter more (WP-014 TX table).
- Certified Sub-GHz module option: not suitable as the main path, because a module's grant fixes frequencies and use, while REQ-050 needs free receive tuning and raw capture. For Proto-A conducted work TI's CC1101EM module is named in the datasheet (Section 7.8). rf-plan option D agrees.
- One CC1101 or two (rf-plan D-RF1) is rf-engineer's call at the architecture gate; the bus map reserves a second chip select either way.

## 4. NFC 13.56 MHz

### 4.1 Lifecycle resolution (WP-015 risk, rf-plan RF-R6)

ST product pages, opened 2026-12-02:

- https://www.st.com/en/nfc/st25r3916b.html: ST25R3916B-AQET (UFQFPN32 5 x 5 x 0.55 mm) **Active**; ST25R3916B-BWLT (WLCSP36) Active; ST25R3916B-AQWT (VFQFPN32 5 x 5 x 1 mm, wettable flanks) **NRND**.
- https://www.st.com/en/nfc/st25r3916.html: non-B ST25R3916-AQET Active; ST25R3916-AQWT NRND; ST25R3916-BWLT Active.

So the NRND flag (Mouser's, and WP-015's single-source concern) belongs to the **wettable-flank package, not the silicon**. WP-015 costed the AQWT. The AQET is Active, and on sale: Digi-Key.ca https://www.digikey.ca/en/products/detail/stmicroelectronics/ST25R3916B-AQET/18085395, 1,213 in stock, Active, 26 week lead, CAD 10.04 / 8.685 at 10 / 8.2172 at 25 / 7.5742 at 100; LCSC C17315217 723 in stock, from US$3.3771, no tier table. Two distributors: criterion met. Avoid the -AQWT part numbers.

Datasheet note: the Digi-Key page links the ST25R3919B datasheet for this part; the ST25R3916B datasheet (https://www.st.com/resource/en/datasheet/st25r3916b.pdf) was not opened. Facts below are from the ST product page.

### 4.2 Facts

NFC-A and B reader to 848 kbit/s, NFC-F to 424, NFC-V to 53; NFC-A and NFC-F card emulation; low-level mode for MIFARE Classic-type protocols; low-power card detection and wake-up; 512-byte FIFO; supply 2.6-5.5 V (2.4 V above -20 C); peripheral I/O 1.65-5.5 V; SPI to 10 Mbit/s or I2C to 3.4 Mbit/s; 27.12 MHz crystal. This covers REQ-055 to 057 (including FeliCa), REQ-200, 219.

### 4.3 Alternates

- **ST25R3916-AQET** (non-B): Active per its ST page. Register and feature differences from the B variant not checked (ASSUMPTION: same package, same driver family).
- **NXP PN5180** (datasheet https://www.nxp.com/docs/en/data-sheet/PN5180A0XX_C3_C4.pdf, opened 2026-12-02): ISO 14443 A and B, FeliCa-class, ISO 15693, ISO 18092 (Sec 2 p2); **Type A card emulation to 848 kbit/s** (Sec 2 p2, Sec 3 p3); MIFARE Classic communication; SPI to 7 Mbit/s, PVDD 1.8 or 3.3 V only (Sec 11.4.1 p16); VBAT 2.7-5.5 V, TVDD 2.7-5.5 V (Table 1 p5); raw frames through WRITE_DATA and SEND_DATA (Tables 15-16 pp25-26); HVQFN40 6 x 6 mm (Table 2 p7). Different driver and a larger package. Stock and lifecycle **not checked**. A true second silicon source if ST supply fails.
- Not a substitute: ST25R3918, whose excerpt in rf-plan lists no NFC-F reader (REQ-055 needs FeliCa).

## 5. 125 kHz

rf-engineer recommends the EM4095 with a wound coil (rf-plan D-RF4, because a printed flex spiral has Q about 2). I adopt it for the BOM (line 13). Facts from the EM fact sheet v1.0 (https://www.emmicroelectronic.com/sites/default/files/products/datasheets/4095-fs.pdf, opened 2026-12-02): 125 kHz base-station front end, 100-150 kHz carrier, compatible with EM4102, EM4200, EM4450, EM4205/4305, SO16; the page states **no lifecycle** ("subject to change without notice"), supply voltage not stated numerically (diagrams show +5 V). Stock and price **not checked**; the line is an ESTIMATE. Consequences for me:

- It needs a 5 V rail: I add `5V_LF` from the 5V0 boost through a switch (block diagram). The boost is sized for 250 mA of header; the EM4095 antenna current can be 250 mA peak (rf-plan section 5). power-engineer must size the boost for both (DECISION).
- MCU side: SHD, MOD, DEMOD_OUT, RDY_CLK and an emulation FET gate: 5 pins plus LF_EN, with DEMOD_OUT on a timer-capture pin. No comparator or ADC pin is needed (pin budget updated).
- Fallback if the EM4095 lifecycle is poor: the WP-015 discrete design (MCU timer, FET driver, comparator) uses the same MCU timer and COMP resources, which the U585 has (2 comparators, Features p2).

## 6. Display

### 6.1 Candidates

| | Orient AFR240320A0-2.0INTM | DLC-T2.0ASC#1 | Waveshare 2inch LCD Module (SKU 17344) |
|---|---|---|---|
| Datasheet | **open** (Rev V1.0, read through https://cdn.eicom.ru/media/PDF/8048942.pdf, a mirror) | not found | wiki only |
| Active area | 30.60 x 40.80 mm | 30.6 x 40.8 mm (Digi-Key text) | 30.60 x 40.80 mm (sourcing-scout) |
| Outline | 35.8 x 52.1 x 2.65 mm | unknown | module 58.0 x 35.0 mm (with PCB) |
| Driver, interface | ST7789V; 8/9/16/18-bit MCU, 3- or 4-line SPI, 16/18-bit RGB, chosen by IM2:0 | ST7789V | ST7789VW, 4-wire SPI |
| Connector | 45-pin 0.5 mm ZIF FPC | unknown | breakout header |
| Supply | VCI 2.4-3.6 V; IOVCC 1.65-3.3 V | unknown | module |
| Backlight | edge-lit, 4 white LEDs (LEDK1-4), 3.2 V typ, 60 mA min / 80 mA typ, 430-480 cd/m2 | unknown | module |
| Temp | -20 to +70 C operating | unknown | unknown |
| Stock, price | Digi-Key.ca 14; CAD 26.90 / 21.133 / 17.7792 at 100 | Digi-Key 18; CAD 20.74 | US$10.99 (sourcing-scout); stock not shown |

Notes: Digi-Key's text for the Orient part says 32.4 x 42.4 mm "viewing area"; the datasheet's active area is 30.60 x 40.80 mm, the same as the concept window. REQ-250 (at least 1.9 in) and the 400 cd/m2 Should (REQ-251) are met on paper (430 min).

### 6.2 Decision

Design the schematic around the Orient panel, because it is the one whose connector, pinout and supplies I can read. DLC stays as a cheaper alternate until someone finds its datasheet and confirms a pin-compatible FPC; **both are at one distributor with under 20 in stock**, so "single-source" is reduced, not removed. For Proto-A the Waveshare module is the quick way to test SPI and the Navi on a bench board. Standard interface: 4-wire SPI on SPI1, with IM pins strapped on the flex connector pads (or by resistors) and an optional TE line.

## 7. Charger, gauge, regulators, USB-C and protection (power-engineer's blocks)

These are decided in `docs/hardware/power-architecture.md`. My checks, from datasheets I opened:

- **BQ25896** (SLUSC76C, https://ti.com/lit/gpn/BQ25896, 2026-12-02): VBUS abs max 22 V (Sec 8.1 p7); ACOV about 14 V; defaults ICHG 2.048 A, VREG 4.208 V, IINLIM 500 mA, 40 s watchdog resetting registers to defaults (Sec 9.2.7.1, 9.4.8, 9.3.1); ILIM pin cap K = 320-390 A*ohm (Sec 9.2.12); I2C address 0x6B; 24-pin WQFN 4 x 4. This **confirms power-engineer's finding** that the default charge current needs a hardware ceiling (the ILIM resistor) to meet REQ-314. I retire my earlier BQ24074-class suggestion as primary: its TS window is fixed near 0-50 C (power-architecture finding 3). BQ24074 facts I read (SLUS810N, https://www.ti.com/lit/gpn/bq24074): ICHG = 890/RISET, up to 1.5 A; pin-controlled with no I2C; 28 V absolute max on IN; active.
- **MAX17048** (https://www.mouser.com/datasheet/2/609/MAX17048_MAX17049-3126952.pdf): address 0x6C/0x6D write/read, so **7-bit 0x36** (p16); 23 uA active, 3 uA hibernate typ; ALRT open-drain; supply 2.5-4.5 V; no sense resistor; **no numeric SOC accuracy in the text** (plots only, p5, 7). REQ-306 (+/-5%) is unproved until bench validation at 0, 25 and 45 C.
- **TPS63802** (SLVSEU9D, https://www.ti.com/document-viewer/TPS63802/datasheet): 1.3-5.5 V in, 1.8-5.2 V out, 2 A at 3.3 V for VI at least 2.3 V, Iq 11 uA typ, DLA 10-pin. Absolute max VIN, EN and PG details were not in the extract.
- **USBLC6-2SC6** (https://st.com/en/protections-and-emi-filters/usblc6-2.html): Active, IEC 61000-4-2 level 4 (15 kV air, 8 kV contact), 3.5 pF max per line, SOT-23-6. **TPD4E05U06** (https://www.ti.com/lit/gpn/tpd4e05u06, SLVSBO7O): +/-12 kV contact, +/-15 kV air (Sec 5.2 p6); VRWM 5.5 V; 0.5 pF per line; 4 channels in USON-10; Active (addendum 19-Nov-2026).
- **Conflict, VBUS ESD versus eFuse (power-architecture.md, USB-C section):** a diode that stands off 20 V steady state (REQ-319) and clamps an 8 kV strike below the eFuse's 28 V abs max may not exist in one part. Neither datasheet I read gives the TLP clamp at 8 kV for a 20 V-standoff diode. Open: see DECISIONS NEEDED 5.

## 8. GPIO header protection (REQ-070, 071, 072, 085, 608) and the chip slot (REQ-220)

### 8.1 The conflict power-engineer flagged is real

Numbers (my arithmetic, `/tmp/t1calc2/pins.py`; output resistance of the MCU pin assumed 25-50 ohm, because the VOL/VOH tables (datasheet Section 5.3.14) were not read):

| Series R | Pin low, shorted to 5 V | Pin high, shorted to GND | Logic drive to VOH 2.4 V | Within 20 mA sink limit (Table 31)? |
|---|---|---|---|---|
| 100 ohm | 33-40 mA | 22-26 mA | 6 mA | **No** |
| 220 ohm | 18-20 mA | 12-14 mA | 3.7 mA | marginal |
| 330 ohm | 13-14 mA | 9 mA | 2.5 mA | yes |
| none (bare pin) | far above 20 mA | | 20 mA | **No** |

With the sink limit at 20 mA per pin (Table 31) and a shorted 5 V node, a passive series resistor of at least about 270 ohm is needed, and then the pin can deliver only about 2-3 mA at logic-high. **REQ-071 (at least 20 mA source or sink per pin) and REQ-085 (survive any 10 minute short) cannot both hold on a passive per-pin design.** Also the FT pin must have its internal pulls off when a 5 V short is possible (Table 30 footnote 5), which is a firmware rule.

Options: A 330 ohm series plus a 4-channel ESD array (TPD4E05U06) per four pins: meets REQ-085 and 608, cuts REQ-071 to about 2.5 mA of logic drive (loads use the current-limited 3V3_HDR and 5V_HDR pins); B active per-pin current limiting or buffered pins, about 13 devices, price and part not researched; C bare pins meeting REQ-071 and breaking REQ-085. **Recommendation: A, with REQ-071 amended** (see ADR-T1-04 and DECISIONS NEEDED 2). Schematic default: resistor-array footprints that take 330 ohm or 0 ohm, so the choice does not block Phase 4.

### 8.2 Chip-slot contacts and isolation of the charger and gauge (F49)

Five contacts: VSLOT (load-switched, current-limited, default off), GND, SDA, SCL, DETECT. SDA, SCL and DETECT go through TPD4E05U06 and series resistors to **MCU I2C4 and an EXTI pin**. The power bus I2C1 (BQ25896 0x6B, MAX17048 0x36) shares no net, no pin and no peripheral with I2C4, so a chip cannot reach a register-programmed charger or gauge by any wire; the only path is firmware forwarding, which firmware-engineer must forbid and security-engineer's threat model (REQ-461) must cover. The BQ25896's ILIM-resistor ceiling and hardware temperature cut-off also hold with the registers at default. Test: drive SDA and SCL at the slot to 5 V and to GND with the bench supply and confirm I2C1 traffic and charge current are unchanged. I2C4 pins must be FT (5 V tolerant) pins: ASSUMPTION, checked in Phase 4 against datasheet Table 27.

### 8.3 The unpowered case (REV-003 R3-F03)

**Finding confirmed.** DS13086 Rev 2 Table 30 (p151): input voltage on FT_xx pins is VSS - 0.3 to Min(min(VDD, VDDA, VDDUSB, VDDIO2) + 4.0, 6.0), and footnote 6 (p152) says the formula applies to the supplies of that I/O. With VDD at 0 the limit is **4.0 V**. Table 31 (p152) lists injected current on FT pins as -5/+0 mA and footnote 3 says positive injection "is not possible on these I/Os and does not occur for input voltages lower than the specified maximum value", so a pin held above the limit is outside the datasheet, not clamped. A 5 V source on a header pin through 330 ohm therefore exceeds the absolute maximum by 1.0 V in any state where VDD is 0: ship mode, a flat or disconnected cell (the PCM can also open), and the first power-up before 3V3_MAIN rises. The series resistor limits current only; the TPD4E05U06 array stands off 5.5 V (VRWM, Sec 5.4 p7), so it does not conduct at 5 V. The RTC LDO on the VBAT pin does not help: the FT_t row takes Min(min(VBAT, VDDA, VDDUSB, VDDIO2) + 4.0, 6.0) and VDDA and VDDUSB are 0 too. The same holds for I2C4 (SDA, SCL, DETECT) once a powered chip is in the slot.

**What the chosen design did before this round** (ADR-0006 option A): met REQ-085 only with the MCU powered. In the off state it meets neither REQ-085 ("in any pin state") nor REQ-071's 5 V tolerance.

### 8.4 Options, cost, recommendation

All costs are per unit at the 5-board run, from `bom/t1-should-cost.csv` (lines 45 and 39). The assembly figure adds one extended part type at US$3.07 per run (requirements 9.1 method).

| # | Option | Parts | MCU pins | Cost per unit | Area | REQ-085 and REQ-071 (5 V tolerance) |
|---|---|---|---|---|---|---|
| 1 | **Two 8-channel 5 V-tolerant FET bus switches, VCC = 3V3_ISO (load-switched from 3V3_MAIN, off in standby and ship mode), OE pulled up to 3V3_ISO** (SN74CB3Q3245RGYR) | 2 + 1 load switch + 1 P-FET sense + 1 pull-up + 2 decoupling | +2 (HDR_ISO_EN, HDR_BUS_OE; section 8.4a) | **+CAD 3.98** (2 x 1.349 = 2.70, assembly type 0.88, rail switch and slot sense 0.40) | about 60 mm2 for the switches (courtyard, decoupling, escape; ASSUMPTION from the earlier round) plus about 12 mm2 for the rail switch and sense (ASSUMPTION) | Met in every state, if the Ioff row holds: 1 uA max at VCC = 0 and VO up to 5.5 V (Sec 4.5 p5). **Standby cost 0.** (Before R3a-F01 this row powered the switches from 3V3_MAIN, +2 to 4 mA in standby: P1 11.5 to 6.0 days per power-budget section 10, a fail) |
| 1b | Same, low-current part SN74CB3T3245PWR on 3V3_MAIN (route 2) | 2 + 1 P-FET sense + pull-up + decoupling | +1 (HDR_BUS_OE) | **+CAD 5.60** (2 x 2.31 = 4.62, assembly type 0.88, slot sense 0.10) | 83 mm2 of body in TSSOP (PW), 64 in TVSOP (DGV), 50 in VSSOP (DGS), against 31.5 mm2 for route 1 | Met if Ioff 10 uA max holds (10 times route 1's figure); standby 2 x 40 uA max always |
| 2 | Requirements change: 5 V must not be applied to any header pin or slot contact while the device is off | none | 0 | 0 (CAD 241.07 per unit total instead of 244.65) | 0 | **Not met in the off state**, by decision; silent MCU damage if violated |
| 3 | Directional Ioff buffers or translators per pin | 2 octal parts or more | +13 direction pins (only 9 are spare), or direction per group | not priced (no datasheet opened) | similar to 1 | Header pins are bidirectional (I2C, SPI MISO, GPIO): ASSUMPTION that per-pin direction control is unworkable; rejected on reasoning only |
| 4 | One N-FET and two pull-ups per pin (the classic bidirectional shifter) | 13 FETs, 26 resistors | 0 | not priced | about 13 x (SOT-23 plus 2 resistors) | Unpowered-safe by the body-diode direction (my analysis), but the rise time is the pull-up: 10 kohm x 30 pF = 0.3 us, so SPI3 and USART edges above about 0.5 MHz fail: rejected |
| 5 | Zener or Schottky clamp at each pin | 13 or more | 0 | small | small | A clamp must conduct below 4.0 V yet leak nothing up to 3.6 V: a 0.4 V window that no zener knee fits (my arithmetic); a clamp to the supply rail instead back-powers the MCU from the accessory: rejected |

Facts for option 1 from the SN74CB3Q3245 datasheet (https://ti.com/lit/gpn/sn74cb3q3245, opened 2026-12-02): "5V Tolerant I/Os With Device Powered Up or Powered Down" (Sec 1 p1); "The device has isolation during power off. The Ioff circuitry prevents damaging current backflow through the device when the device is powered down." (Sec 2 p1); VCC 2.3 to 3.6 V; absolute maximum VI/O -0.5 to 7 V (Sec 4.1 p4); recommended VI/O 0 to 5.5 V (Sec 4.3 p5); Ioff max 1 uA at VCC = 0, VO = 0 to 5.5 V, VI = 0 (Sec 4.5 p5); ron 4 ohm typ (Features p1); Cio(on) 9 pF typ, 11 max at VCC = 3.3 V (Sec 4.5 p5); 500 MHz bandwidth; tpd 0.12 to 0.20 ns (Sec 4.6 p6); rail-to-rail 0 to 5 V at VCC = 3.3 V (TI product page); "OE must be tied to VCC through a pullup resistor" so the outputs are high impedance during power up and power down (Sec 2 p1; the minimum resistor is set by the driver's sink current: 10 kohm is my ASSUMPTION, the MCU pin pulls OE low with its own drive); VQFN-20 RGY 4.5 x 3.5 mm and TSSOP-20 PW; Active; 2 kV HBM (so the ESD array and the 330 ohm go on the connector side of the switch). Digi-Key.ca: stock 2,456, CAD 1.87 (1), 1.349 (10), 1.2196 (25), 1.0781 (100), 26 week lead. LCSC and Mouser were not read: JLCPCB stock is unconfirmed (ASSUMPTION extended part).

**Circuit (route 1, as revised by REV-003a R3a-F01).** Connector, then TPD4E05U06, then 330 ohm, then switch channel, then the MCU pin. 13 header plus SDA and SCL fill 15 of 16 channels of two parts; **slot DETECT no longer uses a switch channel** (see Slot DETECT below). VCC is **3V3_ISO**: the output of one small load switch fed from 3V3_MAIN, enable HDR_ISO_EN (MCU output, 100 kohm pull-down, so default off), output discharge wanted. OE of both parts is pulled up (100 kohm) to **3V3_ISO**, not to 3V3_MAIN, and the MCU drives it as an open-drain output (low or high-impedance, never driven high). Consequences, each with its datasheet basis: (a) with 3V3_MAIN at 0 (ship mode, flat or disconnected cell, first power-up before the rail rises) 3V3_ISO is 0, VCC = 0, and the channels are open by Ioff (1 uA max at VCC = 0, VO 0 to 5.5 V, Sec 4.5 p5; "isolation during power off", Sec 2 p1); (b) with 3V3_MAIN up and HDR_ISO_EN low (standby, boot, a header that is not in use) VCC is also 0 and the MCU pins are isolated while the MCU is powered, which Table 30 allows anyway; (c) while 3V3_ISO ramps up, OE is tied to VCC through the pull-up, which is the datasheet's condition for high-impedance channels during power-up (Sec 2 p1), so the channels stay open until the MCU pulls OE low; (d) in standby and ship mode the switches draw nothing: ICC is a VCC current and VCC is 0 (CB3Q ICC is 1 mA typ and 2 mA max EACH with the switch on or off, Sec 4.5 p5, so a part on 3V3_MAIN could never be quiet).

**Sequencing (firmware-engineer, REQ-085).** Turn-on: boot with HDR_ISO_EN low and OE high-impedance; after VDD is stable and the header or slot is wanted, set HDR_ISO_EN high; wait for the rail (the load switch rise time is not read: wait at least 2 ms, ASSUMPTION); then drive HDR_BUS_OE low (open drain). Turn-off, in this order: release OE (pull-up opens the channels within about 1.4 us, 100 kohm x 14 pF, my arithmetic), then HDR_ISO_EN low. Reset or brown-out: the MCU pins go high-impedance, OE floats up to 3V3_ISO and EN falls to its pull-down, so the channels open without firmware. Why the MCU pin is safe through a power-down: Table 30 limit is Min(VDD + 4.0, 6.0) V, which is 5.0 V or more while VDD is 1.0 V or more, so the channels only need to be open before VDD falls below 1.0 V, and the OE pull-up opens them as soon as the MCU stops driving OE low (about 1.7 V on the MCU pin). **Not covered by any datasheet row I opened:** Ioff is specified with VCC = 0 and the far side at 0 V (VI = 0). Both sides above 0 with VCC = 0 (MCU side at 3.3 V, header at 5 V, ISO off) is not a test condition: firmware must park the 15 MCU pins as inputs without pulls (analog) while ISO is off, and test (6) of 8.6 proves it. Rail-switch requirements for power-engineer: input 3V3_MAIN, load at most 4 mA plus OE, reverse-current blocking, output discharge, EN pull-down, off-state leakage of about 1 uA or less (ASSUMPTION; nothing opened).

**Slot DETECT (REQ-213) without a switch channel.** The DET contact goes through the TPD4E05U06 and 330 ohm to the **gate of a P-FET** (BSS84-class, ASSUMPTION basic part, not opened): source on 3V3_MAIN, gate held to 3V3_MAIN by 2.2 Mohm through a series Schottky, drain to the MCU pin SLOT_DETECT (EXTI row 14 of `docs/interfaces/t1-buses.md`) with 2.2 Mohm to GND. A chip's ground strap on DET pulls the gate low, the P-FET conducts and SLOT_DETECT rises: wake from Stop 2. With no chip nothing flows (zero standby cost); with a chip seated about 3.0 uA (2 x 3.3 V / 2.2 Mohm). A 5 V contact with VDD at 0 reaches only the gate, an insulated node, and the Schottky blocks the pull-up from feeding 5 V into 3V3_MAIN; with VDD up, a 5 V gate is Vgs = +1.7 V, off. DETECT therefore **cannot wake the device from ship mode** (VDD is 0; the only wake from ship mode is the QON button, power-architecture), and it is a ground-strap or open-drain insertion sense, not a bidirectional line: a later active chip can only pull it low (ASSUMPTION, REQ-220 states no DET protocol). The mechanical slot switch of rf-plan D-RF5 can pull the same node low in parallel if mechanical-engineer fits one (FU-10); it is not required and has no BOM line.

**Why VCC is a dedicated 3V3_ISO and not 3V3_MAIN or 3V3_HDR.** 3V3_MAIN is always on (the MCU is the whole device on T1), so any VCC current there is a standby current (R3a-F01). 3V3_HDR is off by default and turning it on is a confirm-gated action (Table 8.4a A12), but the logic-level monitor (REQ-073) and the bench I/O tools need no gate: a switch on 3V3_HDR would close the signals behind a gate. A rail switch of its own, enabled by firmware after boot, makes the isolation track the MCU's supply (it collapses with 3V3_MAIN) and costs nothing in standby.

**Recommendation: route 1 (section 8.4a), the CB3Q on 3V3_ISO.** The failure it prevents is silent, likely (bench users keep 5 V Arduino-class gear on the header, and every EVT board powers up with the header attached) and destroys the only MCU. It costs CAD 3.98 per unit, two MCU pins, and about 72 mm2 on the board where area is already the largest layout risk (R-27, FU-04). **Fallback:** if FU-04 shows no room, take option 2 and put the warning on the printed pinout and the on-screen GPIO page. Cost to the cap: with the cell repriced (R3a-F09) the BOM is CAD 267.58 per unit with option 1 and CAD 263.60 with option 2 (`bom/t1-should-cost.md`): the CAD 264 REQ-010 trigger is crossed by the cell, not by the isolation.

### 8.4a Route comparison for R3a-F01 (REV-003a): power the CB3Q from a switched rail, or use a low-current part

Source datasheets, both opened 2026-12-02: SN74CB3Q3245 https://ti.com/lit/gpn/sn74cb3q3245 (Sec 2, 4.5, package addendum 4-Nov-2026); SN74CB3T3245 https://www.ti.com/lit/gpn/sn74cb3t3245 (Rev E, May 2026; Sec 1, 3, 5.1, 5.3, 5.5, 5.6, 7.1 to 7.3, package addendum 29-Apr-2026) and its product page https://www.ti.com/product/SN74CB3T3245. Both through a summarising fetch: row values below are as the fetch quoted them. **P1 and P2 rows quote power-budget section 10 (`tools/power_budget.py` section 15; margin x1.2, base standby 151.1 uA, base P2 65.4 mA, worst cell 722 mAh, fresh 950 mAh).** That budget is the single source of truth; an earlier cross-check of mine used a different base (140.2 uA, 722 mAh) and is withdrawn. BOM cost and edge-time arithmetic: `python3 -I bom/rollup_r3a.py`.

| Item | Route 1: SN74CB3Q3245RGYR on 3V3_ISO | Route 2: SN74CB3T3245PWR on 3V3_MAIN |
|---|---|---|
| Supply current ICC | 1 mA typ, 2 mA max each, VCC = 3.6 V, II/O = 0, "Switch ON or OFF" (Sec 4.5 p5); dI_CC 30 uA max per input at 3 V. **Zero in standby: VCC is 0** | **40 uA max each**, same conditions, no typical listed (Sec 5.5 p5; Features p1); dI_CC 300 uA per TTL-level control input (label typ or max not shown). Always on: 80 uA max for two |
| Ioff (VCC = 0, VO 0 to 5.5 V, VI = 0) | **1 uA** (Sec 4.5 p5) | **10 uA** (Sec 5.5 p5; the column was not labelled in the fetch) |
| 5 V tolerance | "5V Tolerant I/Os With Device Powered Up or Powered Down"; VI/O -0.5 to 7 V absolute maximum (Sec 4.1 p4), 0 to 5.5 V recommended (Sec 4.3 p5) | Same wording (Sec 1 p1); -0.5 to 7 V absolute maximum (Sec 5.1 p4), 0 to 5.5 V recommended (Sec 5.3 p4); inputs to 7 V at any valid VCC (Sec 8.2.2 p10) |
| Level behaviour with VCC = 3.3 V | Pass gate is rail to rail: a 5 V node reaches the MCU pin (Table 30 allows min(VDD + 4.0, 6.0) V with VDD up; the 330 ohm limits the current to 13 to 14 mA in a pin-low short, section 8.1) | **Output tracks VCC**: for VIH from VCC + 1 V to 5.5 V, VOH is "approximately the VCC voltage level" (Sec 7.2 p8), so the MCU pin sees about 3.3 V from a 5 V accessory (the numeric VO at VI = 5 V is in curves only: not read). That is gentler on the MCU pin; in both parts an MCU output high reaches the header at about 3.3 V (neither is a 3.3 V to 5 V driver) |
| On-resistance | 4 ohm typ, 9 ohm max (Sec 4.5) | 5 ohm typ, 7 to 8.5 ohm max (Sec 5.5) |
| Capacitance | Cio(on) 9 pF typ, 11 max; Cio(off) 3.5 typ, 5 max | Cio(on) 5 pF at VI/O 3.3 or 5.5 V, **13 pF at VI/O = GND**; Cio(off) 5 pF |
| Bandwidth and speed | "up to 500 MHz" (Features); tpd 0.12 to 0.20 ns (Sec 4.6) | **Not specified**; tpd 0.15 to 0.25 ns, calculated from ron x CL (Sec 5.6 p5) |
| Edge time through 330 ohm + ron + 17.5 to 21.5 pF (ASSUMPTION 8 pF pin) | tau 5.8 to 6.6 ns, 10-90% 12.9 to 14.5 ns, f3dB 24 to 27 MHz | tau 4.5 to 7.3 ns, 10-90% 9.9 to 16.0 ns, f3dB 22 to 35 MHz |
| Against the header's UART, SPI and I2C | 10 MHz SPI (50 ns half period), UART to several Mbaud and I2C at 400 kHz (300 ns rise limit) all pass with 3 to 5 times margin; **the 330 ohm dominates (98%), not the switch**; the accessory's own load still limits SPI to about 10 MHz (section 8.1) | Same; the 13 pF worst case is the low-level case and is slower by 1 to 2 ns |
| Package | VQFN-20 RGY **4.5 x 3.5 mm** (15.75 mm2); also DBQ, DGV, PW | **No VQFN**: PW 6.5 x 6.4 mm (41.6 mm2), DGV 5.0 x 6.4 (32), DGS 5.1 x 4.9 (25), DBQ 8.65 x 6 (52), DW 12.8 x 10.3 (132). Two parts: 50 to 83 mm2 against 31.5 mm2 |
| Lifecycle | All orderables Active (package addendum 4-Nov-2026) | Active, but **SN74CB3T3245PW (tube) is "Obsolete"** in the 29-Apr-2026 addendum; PWR is Active on Digi-Key.ca |
| Stock and price (Digi-Key.ca, read 2026-12-02) | RGYR 2,456, CAD 1.87 (1) / 1.349 (10), 26 wk (BOM line 45) | PWR 6,355, CAD 3.13 (1) / 2.31 (10) / 2.1044 (25) / 1.8778 (100), 26 wk, Active. DGVR page showed 1,645 and CAD 3.40 / 2.524 but the page text did not tie the stock to the part: not used. findchips: SN74CB3T3245DW at Newark CAD 2.03 (500); no stock row for LCSC, Mouser or Digi-Key. LCSC C15298 (PWR) and C1547227 (PW) exist, stock not read |
| Second source | Digi-Key only read | Digi-Key and Newark (DW only); LCSC and Mouser not read |
| Extra parts | Load switch (same MPN as line 44), 100 kohm OE pull-up | OE pull-up only |
| MCU pins | **+2** (HDR_ISO_EN, HDR_BUS_OE): 105 of 113, 8 spare | +1 (HDR_BUS_OE only): 104 used, 9 spare, as in the pin budget before this round |
| Per-unit cost | switches 2.70 + assembly type 0.88 + rail switch and slot sense 0.40 = **3.98** | switches 4.62 + assembly type 0.88 + slot sense 0.10 = **5.60** (+1.62 against route 1) |
| P1 standby, worst cell 722 mAh (REQ-305, 14 d; no switches 142.3 d; as designed on 3V3_MAIN 11.5 typ / 6.0 max d, a fail), power-budget section 10 | **141.5 d** (fresh 950 mAh cell 178.2 d; +1 uA switch off-state; 110.4 d with the budget's +50 uA chip-detect sensitivity). My P-FET sense adds 0 with no chip and about 3 uA with a chip seated, inside that sensitivity | **97.9 d** (80 uA, no typical given; fresh 124.9 d; 81.9 d with +50 uA). Its row 2b, OE low through a 100 kohm pull-up (113 uA), is 86.7 d |
| P2 active, worst cell (REQ-305, 8 h; no switches 9.19 h; as designed 8.91 / 8.65 h), power-budget section 10 | 9.13 / 9.07 h with the switches on 20% of the time; 8.86 / 8.60 h if 3V3_ISO is on 100% (row 1f). With backlight 100% 7.32 / 7.28 h (7.15 / 6.98 h at 100% ISO): below 8 h with or without any switch | 9.17 h (7.35 h at full backlight) |
| Slot DETECT wake from standby | P-FET sense around the switches (section 8.4); not from ship mode | The same P-FET sense is the better choice (OE stays high in standby, which power-budget section 10 requires: with OE low through 100 kohm it is row 2b, 113 uA, 86.7 d); through-the-switch wake needs OE low and VCC on |

**Slot DETECT in both routes** is the P-FET sense of section 8.4. Alternatives rejected: a divider (a passive chip ground strap cannot pull a divided node without a standing current; 3.3 V / 115 kohm = 29 uA always); a direct pin (5 V at the pin with VDD at 0 breaks Table 30); a channel of the switch (needs VCC on in standby, which is the problem).

**Recommendation: route 1.** Reasons: (1) standby cost is zero against 80 uA always on (power-budget section 10: route 1 P1 141.5 d against 97.9 d for route 2, both pass 14 d, but the CB3T's 80 uA is a 53% standing addition to the 151 uA base for a protection feature); (2) the verified, smaller, cheaper part: 31.5 mm2 against 50 to 83 mm2 while R-27 calls board area the largest layout risk, and CAD 1.62 less per unit; (3) Ioff 1 uA against 10 uA; (4) it costs one more MCU pin (8 spare remain) and one firmware sequence. Against it: the isolation now depends on a load switch and a firmware order, where route 2 is a rail and a part; and in route 1 the current of 2 to 4 mA is paid in P2 whenever the header or slot is used. **When route 2 wins:** if FU-04 shows no room for the rail switch, or the architect prefers no firmware dependence, route 2 meets P1 (97.9 d) and P2 (9.17 h) with a bigger part. Do not take route 2 on the DGV or DGS packages without reading their stock (not read).

**Always-on pull-ups and leakage on the header and slot, with current (for power-engineer's P1 table).** Route 1 values; route 2 differences are in the last two rows.

| Item | Current in standby | Basis |
|---|---|---|
| TPD4E05U06 leakage, 15 channels | 0.15 uA max (10 nA max each at 2.5 V, typ 0.01 nA) | datasheet Sec 5.4 p7 |
| HDR_BUS_OE 100 kohm pull-up | 0 (pulls to 3V3_ISO, which is 0 V); 33 uA only while ISO is on and OE is low | arithmetic |
| HDR_ISO_EN 100 kohm pull-down | 0 (MCU drives it low: 0 V across it) | arithmetic |
| 3V3_ISO load switch, off-state leakage | about 1 uA (ASSUMPTION; part not chosen, datasheet not opened) | power-engineer to replace |
| Slot DETECT sense | 0 with no chip; 3.0 uA with a chip seated (2 x 3.3 V / 2.2 Mohm) | arithmetic, P-FET leakage not read |
| I2C3 pull-ups | 0: they go to 3V3_HDR, off by default | t1-buses section 3 |
| I2C4 pull-ups | 0: they go to VSLOT, off by default | t1-buses section 3 |
| I2C1 pull-ups (4.7 kohm to 3V3_MAIN, charger and gauge) | 0 when idle; 0.7 mA only during a low phase of a transaction | arithmetic, ASSUMPTION value |
| OW_PU_N P-FET gate, 100 kohm to 3V3_MAIN | 0 (gate to a rail, no DC path) | part-selection 8.5 |
| OW_DRV gate, 100 kohm to GND | 0 | 8.5 |
| OW sense divider 47 + 68 kohm | 0 with no key (the pad is at 0 V); about 29 uA if the pad is held at 3.3 V | arithmetic; D1 reverse leakage not read |
| Interlock sense INTLK_SUBG, INTLK_NFC, INTLK_LF (ADR-0014) | **unknown: resistor values and strap polarity are not in any file** (BOM line 48 is TBD). A 100 kohm pull-up to 3V3_MAIN with a strap to ground is 33 uA per input. Ask: use the MCU's internal pull-ups, enabled only during the lab-mode poll, so standby is 0 | ASSUMPTION; rf-engineer and power-engineer |
| CHG_WIN_OK window comparator | **unknown: part not chosen** (BOM line 47). Its supply current is a standing load whenever it is on 3V3_MAIN or SYS | power-engineer |
| Route 2 only: CB3T ICC | 80 uA max for two | Sec 5.5 p5 |
| Route 2 only: OE pull-up to 3V3_MAIN | 0 with OE high; 3.3 V / 220 kohm = 15 uA with OE low; 330 uA with the old 10 kohm | arithmetic |

### 8.5 iButton interface and ESD (REV-003 R3-F12): shown to work

**Facts (DS1990A datasheet, https://www.analog.com/media/en/technical-documentation/data-sheets/DS1990A.pdf, opened 2026-12-02 through a summarising fetch).** IO absolute maximum -0.5 to +6.0 V; VPUP 2.8 to 6.0 V (DS1990AA 3.0 to 5.25 V); RPUP 0.6 to 5 kohm (DS1990AA 0.3 to 2.2 kohm); reset low at least 480 us; presence detect: tPDH 15 to 60 us then tPDL 60 to 240 us; time slot at least 61 us; recovery at least 1 us; write-1 low 1 to 15 us, write-0 low 60 to 120 us; master sample 60 to 75 us; no ESD rating is stated; case is stainless steel; package figure text lists 17.35 mm and 5.89 mm (F5) and 16.25 mm and 3.10 mm (F3), the labels unclear in the extract. The DS9092 probe datasheet (https://www-cce.cldnet.analog.com/media/cn/technical-documentation/data-sheets/2974.pdf) says the round probe is "a self-aligning interface that readily matches the circular rim of the iButton's MicroCan package" and refers to the reader's centre contact; neither text says which face is data. **ASSUMPTION (iButton convention, not stated in the texts read): the lid is the data (IO) contact and the can, including its rim, is ground.**

**Circuit (nodes from the pad inward).**
- PAD (DATA contact) goes to node N. TPD1E05U06 from N to GND: +-12 kV contact, +-15 kV air (Sec 1 p1), VRWM 5.5 V, 0.42 pF, leakage 10 nA max at 2.5 V (Sec 5.4 p7), TLP clamp 10 V at 1 A and 14 V at 5 A (p8). The GND contacts go to board GND.
- Drive: N-FET Q1 (drain N, source GND, gate OW_DRV with 100 kohm to GND). It only pulls low, so the bus is open drain in both roles.
- Sense: RA = 47 kohm from N to the sense node, RB = 68 kohm from the sense node to GND, sense node to OW_SENSE (a comparator input, threshold about 1.0 V; ASSUMPTION that the U585 comparator offers a suitable internal reference, RM0456 not opened).
- Pull-up (master role only): 3V3_MAIN to P-FET Q2 (source on 3V3_MAIN, gate OW_PU_N with 100 kohm to 3V3_MAIN, so off by default), then R_PU = 2.2 kohm, then a low-Vf Schottky D1 (anode on R_PU, cathode on N).

**Checks.**
1. Master read, high level. D1 drops Vf; ASSUMPTION Vf <= 0.25 V at 1.4 mA (part not chosen). Unloaded pad = 3.3 - 0.25 = 3.05 V; with the divider (115 kohm) the pad is 3.05 x 115 / (115 + 2.2) = 2.99 V, which is above the 2.8 V VPUP minimum (margin 0.19 V). A DS1990AA-class key (3.0 V minimum) is **not** guaranteed; test with a 3.3 V rail at its low tolerance (not read). R_PU 2.2 kohm is inside 0.6 to 5 kohm, and just at the 2.2 kohm limit of the AA part.
2. Master edges. Rise: R_PU x (key and wiring, ASSUMPTION 50 pF, plus 0.42 pF TVS, plus Q1 drain) = about 0.11 us, so the line is high long before the 15 us read sample and the 1 us minimum recovery. Q1 sinks (3.3 - 0.25) / 2.2 kohm = 1.4 mA when pulling low: negligible against any small N-FET.
3. Sense levels. Pad at or below 0.4 V reads 0.24 V; pad at 2.99 V reads 1.77 V; threshold 1.0 V leaves 0.7 V either way. Sense node impedance 47 kohm || 68 kohm = 27.8 kohm times an assumed 7 pF is 0.2 us: inside the 1 us slot edges.
4. Slave emulation against a reader. The reader supplies its own pull-up, normally to 5 V through 1 to 5 kohm (DS1990A RPUP range). OW_PU_N stays high (Q2 off): no pull-up of ours is on the bus. Q1 sinks at most 5 V / 0.6 kohm = 8.3 mA in the worst case; the pad swings to 5 V and the sense node to 5 x 68 / 115 = 2.96 V (inside the MCU's 6.0 V with VDD on). Reset low at least 480 us and the 60 to 240 us presence pulse are timer-measured edges from the comparator.
5. Device off, pad on a 5 V reader (the R3-F03 case). Q1 gate is 0 V so Q1 is off; Q2 is off and D1 is reverse-biased so nothing reaches 3V3_MAIN; the TVS stands off 5.5 V. The sense node sits at 2.96 V at 5 V and 3.25 V at the 5.5 V TVS limit, below the 4.0 V limit of Table 30 with VDD at 0, with 0.75 V of margin. Current drawn from the reader is about 5 V / 115 kohm = 43 uA plus leakage (D1 reverse leakage unread). **Without the divider the pad would reach the MCU pin at 5 V and break the limit; the divider is what makes this pin safe off.**
6. Pad shorted to the rim (sweat, a coin). In master role, 1.4 mA flows only while OW_PU_N is low; firmware turns the pull-up off outside a read or write window, so standby current is zero (Q2 off). ESD: the TVS sees the strike first. IEC 61000-4-2 8 kV contact is about 30 A first peak (standard value, not from a document opened here); the datasheet gives the clamp only to 5 A (14 V), so the residual at Q1's drain is not known to me; RA (47 kohm) and the 7 pF pin cap form a 0.33 us filter against a 60 ns tail, an order-of-magnitude attenuation only. **EVT test: 8 kV contact and 15 kV air at the pad and at the GND rim, then re-read a key.**

**Geometry hand-off to mechanical-engineer (FU-10; not decided here).** The board outline has one spring under the board behind a 6 mm opening (board outline section 4). That cannot be a working iButton contact: (a) the key is 16.25 or 17.35 mm across (DS1990A figure text), so the 6 mm opening can be at most the DATA window, and a key cup of at least about 17.9 mm (17.35 mm plus 0.5 mm, ASSUMPTION) is needed; (b) the GND contact must touch the can or rim, so it needs at least 3 spring points or a ring on a circle of 16.3 to 17.4 mm diameter (ASSUMPTION: 3 points hold any rotation); (c) the DATA contact needs enough travel to reach a lid that may sit recessed inside the rim (recess depth not read; measure a real key); (d) to **emulate** against a reader, the device has to present a key-like boss to a cup-shaped probe ("self-aligning with cup-shaped probes", DS1990A), which a recessed cup cannot do: reading and emulating may need two geometries or one raised boss. BOM line 8 is now 4 spring contacts and line 46 the interface semiconductors.

### 8.6 Text for the architect: O-9 restated and the ADR-0006 addendum

**Restated O-9 (two questions).**

*O-9a (unchanged in substance): REQ-071 against REQ-085 with the device on.* No passive per-pin design carries 20 mA per pin and survives a 10 minute short. Recommended: amend REQ-071 to at least 2 mA of logic-level drive per pin, with loads on the current-limited 3V3_HDR and 5V_HDR pins (ADR-0006 option A). Cost: no parts. What Matthew gives up: Flipper-class accessories that hang a load above about 2 mA on a signal pin (LEDs, small relays) need the power pins or their own driver.

*O-9b (new, REV-003 R3-F03; restated by REV-003a R3a-F01): 5 V on a header pin or slot contact while the device is off.* Option A's 330 ohm plus ESD array does **not** survive this: the series resistor limits current, not voltage, and the MCU's limit is 4.0 V with VDD at 0 (DS13086 Table 30). Without a change, REQ-085 "in any pin state" and REQ-071 "tolerate 5 V inputs" fail whenever the device is in ship mode, has a flat or disconnected cell, or is powering up. Matthew chooses: (i) **two isolation switches on their own switched rail (recommended, route 1 of 8.4a)**: **+CAD 3.98 per unit** (2 x SN74CB3Q3245 at CAD 1.349 each at 10, one JLCPCB extended part type, a 3V3_ISO load switch and a slot-detect P-FET sense at an ESTIMATE of CAD 0.40), **two MCU pins, about 72 mm2 of board**, **standby cost +1 uA** (P1 141.5 days worst cell against 142.3 without them, power-budget section 10), **2 mA typ and 4 mA max while the header or slot is in use** (P2 9.13 / 9.07 h with the switches on 20% of the time, 8.86 / 8.60 h if on all through P2, against 9.19 h; REQ-305 needs 8 h); REQ-085 and 5 V tolerance then hold in every state, the header and slot signals are disconnected from the MCU until firmware enables them after boot, and slot insertion still wakes the device from standby (not from ship mode). The first version of this option put the switches on 3V3_MAIN and cost 2 to 4 mA in standby (P1 11.5 to 6.0 days): do not quote it. (i-b) The same with a low-current part on 3V3_MAIN (SN74CB3T3245, route 2): +CAD 5.60 per unit, one pin, about 83 mm2 of body, standby +80 uA max (P1 97.9 days, P2 9.17 h), Ioff 10 uA. Or (ii) **a requirements change**: "5 V shall not be applied to any header pin or slot contact while the device is off"; no cost, no pin, no area (CAD 263.60 per unit total); he gives up the guarantee and accepts silent damage to the only MCU if a self-powered 5 V accessory is left connected while the device is off, flat or being powered up for the first time, with a printed warning as the only mitigation. Option (b) of the old O-9 (active per-pin limiting, about 13 parts) is no longer needed for (i) and does not fix (ii).

**ADR-0006 addendum (for the architect to apply; replaces the first version).** Add: *Unpowered case.* With VDD at 0 the FT limit is 4.0 V (DS13086 Table 30); option A as drawn exceeds it for a 5 V source on a header pin. Decision: header and slot signals (13 header pins, SDA, SCL) pass two SN74CB3Q3245 switches powered from **3V3_ISO, a rail that a load switch (enable HDR_ISO_EN, pull-down, default off) takes from 3V3_MAIN and that is off in standby and ship mode**, with OE pulled up to 3V3_ISO and driven open-drain by HDR_BUS_OE (part-selection 8.4 and 8.4a). Slot DETECT is sensed around the switches by a P-FET on its gate (insertion wakes Stop 2). Firmware sequence: ISO on, wait at least 2 ms, OE low; off in the reverse order; MCU pins parked as inputs without pulls while ISO is off. Unless Matthew chooses the requirements change. Tests (REQ-085, TP-05): (1) device in ship mode, each header pin and each slot signal tied to 5 V for 10 minutes: header-side current at most 1 uA per pin (Ioff, plus array leakage), MCU-side pin voltage at most 0.3 V, device then boots and the header works; (2) cell disconnected, same; (3) 3V3_MAIN ramped from 0 to 3.3 V over 1 ms with 5 V on all pins and HDR_ISO_EN held high by a test jumper (the worst case: the rail switch follows 3V3_MAIN up): MCU-side pins stay at or below VDD until HDR_BUS_OE goes low; (4) MCU on, ISO on, OE low, each pin set low and shorted to 5 V: pin current at most 15 mA (section 8.1), no change in I2C1 transactions or charge current; (5) slot contacts as 1 to 4 with SLOT_EN low and high; (6) MCU on, HDR_ISO_EN low (switches unpowered), 5 V on every header pin and MCU pins parked: no current from the MCU pins above 1 uA and no change in VDD (covers the case Ioff does not: both sides above 0 with VCC = 0); (7) **standby current (REQ-305 P1)**: device in Stop 2 with the header and slot idle, battery current with and without the isolation parts fitted differs by at most 2 uA (route 1 budget: 1.2 uA); (8) slot DETECT: a ground strap on DET in Stop 2 wakes the device; no chip draws no current (below 0.2 uA); 5 V on DET in ship mode leaves 3V3_MAIN at 0 V (the Schottky blocks it).

## 9. WP-015 risks, and what happened to each

| WP-015 risk | Result |
|---|---|
| STM32WB55 stock and uncertified radio | **Closed.** Replaced by STM32U585ZIT6 (no radio; stocked at two distributors, thin). New risk: 270 units at each of two sellers; qty-1 price unread |
| ST25R3916B NRND | **Closed for the silicon.** NRND is on the AQWT package; AQET is Active with 1,213 and 723 in stock |
| Single-source display | **Reduced.** Orient panel with an open datasheet; DLC as alternate; both at one distributor under 20 each |
| No cell for the 46 mm bay | Not mine. power-engineer picked a Varta cell needing about 54 x 36.5 x 8.5 mm; mechanical-engineer resizes |
| Verified-price coverage 43% | Fell to 28.5% (MCU price unread, new power lines unpriced). Needs a sourcing pass: MCU qty-1/10, EM4095, eFuse, boost, Varta, Orient at a second seller |

## 10. Proposed ADRs (the architect turns these into ADRs; template `docs/templates/adr.md`)

### 2.6 STM32U585ZIT6 or ZIT6Q (REV-003 R3-F08)

| | ZIT6 (LDO, chosen) | ZIT6Q (SMPS) |
|---|---|---|
| GPIO, LQFP144 | 113 | 111 (spare pins 9 against 7) |
| Stop 2, 25 C, 3.0 V, 8 KB SRAM2 | 9.05 uA | 3.90 uA (Tables 53 and 55 pp175-176) |
| Extra parts | none | step-down inductor and capacitors on a dedicated pinout (ASSUMPTION: about 1 inductor and 2 to 3 capacitors, about CAD 0.5 and 20 mm2; values not read) |
| Price and stock, Digi-Key.ca | CAD 22.83 / 17.91, stock 0 | identical table, stock 0 |
| Swappable on one footprint | no: the SMPS part has its own pinout (datasheet figures "LQFP144 SMPS pinout"), so the choice is made before the schematic | |

Standby effect: the 5.15 uA difference is 2.5% of the 202 uA typical standby total in power-budget section 3 (about 5 days of the 196 days there; that budget still models the WB55's 4.2 uA Stop 2, so power-engineer's re-run under R3-F10 will move both numbers). REQ-305 asks for 14 days, so the margin is about 11 times either way. **Decision: ZIT6 (LDO).** Reasons: the saving is 2.5% of standby and 11 times margin remains; the SMPS part loses 2 I/O of 9 spare; it adds a switching converter (frequency not read) next to the radios, where power-architecture section 14 already finds no switching frequency that keeps clear of the bands; and it adds an inductor on the tightest board. Revisit at DVT only if standby life becomes the constraint. ADR-0003's "3.90 uA" must say 9.05 uA (LDO) for this part number.

### ADR-T1-01: T1 MCU is the radio-free STM32U585ZIT6

- Status: Proposed. Date 2026-12-02. Decider: architect, with Matthew's approval at the gate. Trigger: REV-002 F48, rf-plan section 9.
- Context: T1 has no Bluetooth requirement; the WB55's radio is an uncertified transmitter; WB55 stock is nil. Hard to reverse: it fixes the footprint, the debug and boot path, and the firmware port.
- Options: see section 2.1 table (A chip-down WB55, B WB5MMG module, C U585).
- Decision: C, in LQFP144, **ZIT6 (LDO) with 113 I/O** (REV-003 R3-F08; section 2.6).
- Consequences: no 2.4 GHz row is needed in the TX table; rf-plan's P2 network is dropped; Flipper-firmware reuse (O-6) would need a port; LQFP144 footprint; stock watch; firmware-engineer confirms the ROM bootloader (REQ-512) and the flash page size; security-engineer may use TrustZone for the REQ-419 limits (opportunity, not a decision).
- Sources: section 2.

### ADR-T1-02: NFC front end is the ST25R3916B in the AQET package

- Context: Mouser and WP-015 flagged the AQWT package NRND. Options: AQET, BWLT (WLCSP, not for a first build), non-B AQET, PN5180.
- Decision: ST25R3916B-AQET; avoid AQWT part numbers on the BOM and in sourcing requests. PN5180 is the silicon fallback.
- Consequences: footprint is plain UFQFPN32 5 x 5 mm (not wettable-flank, so inspect solder by X-ray or accept no side fillets: pcb-layout-engineer notes); two distributors in stock.
- Sources: section 4. Hold under WP-014 and REQ-404 unchanged.

### ADR-T1-03: Display design basis is the Orient AFR240320A0-2.0INTM on 4-wire SPI

- Options: Orient, DLC, Waveshare module, a monochrome panel (Q5(b), rejected by D-05).
- Decision: Orient as the basis (open datasheet); DLC an unverified alternate; SPI1 interface; 45-pin 0.5 mm ZIF connector; backlight driver for 4 LEDs at 3.2 V and 80 mA from SYS (power-engineer).
- Consequences: +CAD 6.16 per unit against DLC; outline 35.8 x 52.1 mm for mechanical-engineer; one distributor with 14 in stock.

### ADR-T1-04: Header pins are 330 ohm series plus ESD; REQ-071 is amended

- Options: section 8.1 A, B, C.
- Decision proposed: A. Requires a requirements change to REQ-071 (for example: "signal pins source or sink at least 2 mA at logic levels; the 3V3_HDR and 5V_HDR pins give the current-limited power; MCU pin ratings are not the header ratings") through the architect's change control, with Matthew's approval.
- Consequences: Flipper-class accessories that load a pin with more than 2 mA need the power pins; SPI and I2C edges on the header are slowed by the series resistor (a 330 ohm and 20 pF pin has about 6.6 ns time constant: fine to about 10 MHz, my arithmetic); firmware keeps header pull-ups off.
- **Amendment (REV-003 R3-F03):** option A alone fails the device-off state; the decision now also includes the isolation switches of section 8.4 (or Matthew's requirements change). Text for the architect: section 8.6. **REV-003a R3a-F01:** the switches are powered from a load-switched 3V3_ISO rail, not 3V3_MAIN (their ICC of 1 mA typ and 2 mA max each would break REQ-305 P1); text for the architect is in 8.6.

### ADR-T1-05: Three isolated I2C buses and one shared RF SPI bus

- Decision: I2C1 private power bus (charger, gauge); I2C4 chip-slot bus; I2C3 header bus; SPI1 display; SPI2 Sub-GHz and NFC (separate chip selects); SPI3 header; SDMMC1 microSD. Reasons: F49 and REQ-314 (slot cannot reach the charger); U585 has the four I2C and three SPI that this needs (Features p2). Detail: `docs/interfaces/t1-buses.md`.
- Consequences: all three SPI and four I2C are used; a fourth SPI user would need OCTOSPI or a shared bus.

## 11. DECISIONS NEEDED (cross-domain; not decided here)

| # | For | Question |
|---|---|---|
| 1 | architect, firmware-engineer | Accept ADR-T1-01 (radio-free U585). Does firmware-engineer need Flipper-firmware compatibility (O-6)? If yes, the WB5MMG module is the route |
| 2 | architect, Matthew | REQ-071 versus REQ-085: accept ADR-T1-04 (amend REQ-071) or ask for active limiting (about 13 parts, cost unknown) |
| 3 | power-engineer | (a) size the 5V0 boost for header 250 mA plus the EM4095 (up to 250 mA peak); (b) backlight driver for 4 LEDs, 3.2 V, 80 mA; (c) confirm TS read over I2C1 satisfies REQ-315 |
| 4 | power-engineer | D+/D- sharing: I propose **not** connecting the BQ25896 D+/D- detection (use the Type-C Rd and the ILIM ceiling), so USB data go to the MCU only. Cost: a legacy 500 mA source may sag VBUS (VINDPM handles it; test) |
| 5 | power-engineer, compliance-engineer | VBUS ESD diode that stands off 20 V (REQ-319) and clamps 8 kV (REQ-608) below the eFuse's 28 V absolute maximum: part not found. Option: lower REQ-319's [A] 20 V |
| 6 | rf-engineer | TX-active hardware tie (REQ-256): which radio outputs exist (CC1101 GDO, ST25R3916B field-on); one or two CC1101 (D-RF1); EM4095 lifecycle and 5 V rail |
| 7 | firmware-engineer | ROM bootloader USB DFU on the U585 (REQ-512); flash page size for the Navi record store; EXTI line budget (16 candidates, table in t1-buses.md section 4); SPI1 clock for 20 fps (ST7789V write clock) |
| 8 | mechanical-engineer | LQFP144 20 x 20 mm and the display FPC fit on 45 x 103 mm; display outline 35.8 x 52.1 mm; Varta bay; ferrite at least 34 x 34 mm (rf-plan) |
| 9 | sourcing-scout | qty-1 and qty-10 for STM32U585ZIT6; EM4095, TPS259470A, TPS61023, Varta 56457 201 016, Orient display at a second seller; Si4463 and PN5180 stock and lifecycle |
| 10 | architect | RF part numbers appear in this public-repo file; confirm that is acceptable under REQ-422 and O-7 (they were already in WP-015) |
| 11 | architect, Matthew | O-9b (restated, REV-003a): isolation switches on a switched rail (+CAD 3.98 per unit, two pins, about 72 mm2, standby 0) or the low-current part (+CAD 5.60, one pin, standby +80 uA max) or a requirements change for the device-off state (sections 8.4, 8.4a, 8.6). Also: with the cell repriced the T1 BOM is **CAD 267.58 per unit, CAD 3.58 over REQ-010's CAD 264 trigger** (`bom/t1-should-cost.md`) |
| 12 | mechanical-engineer | iButton: key cup of at least about 17.9 mm, GND rim contacts, data travel, and a raised boss for emulation (section 8.5) |
| 13 | power-engineer | (a) choose the 3V3_ISO load switch (up to 4 mA plus OE, reverse-current block, output discharge, off leakage at most about 1 uA) and add its leakage and the always-on list of 8.4a to P1; (b) the iButton pull-up (about 1.4 mA when active); (c) the window comparator's status output (CHG_WIN_OK) and its standing supply current; (d) the interlock sense pull-ups with rf-engineer (zero in standby) |
| 14 | sourcing-scout | SN74CB3Q3245RGYR at LCSC and Mouser; SN74CB3T3245PWR at LCSC (C15298) and Mouser; STM32U585ZIT6 at Mouser and ST direct qty 1 and 10; TPD1E05U06 prices; Varta 56457 201 016 at CPC (does it ship to Canada, and is the cell in stock beyond 2), a Varta or Novapart quote at 120 and 600, and a GBP to CAD rate page |
| 15 | firmware-engineer | the 3V3_ISO sequence of 8.4 (ISO on, 2 ms, OE low; reverse to turn off; pins parked while off), HDR_ISO_EN and HDR_BUS_OE as outputs with pull-downs and open drain, SLOT_DETECT as the P-FET drain input on an EXTI line |

## 12. Sources opened (2026-12-02 unless noted)

- STM32U585 datasheet (Mouser copy) https://www.mouser.com/pdfDocs/stm32u585ai.pdf; ST pages https://www.st.com/en/microcontrollers-microprocessors/stm32u585vi.html and .../stm32u585zi.html; Digi-Key.ca STM32U585VIT6 .../18085808, STM32U575VIT6 .../18085469, STM32U585ZIT6 .../18085401; LCSC C5271031; Future Electronics STM32U585ZIT6; findchips https://www.findchips.com/search/u585.
- CC1101 https://www.ti.com/lit/gpn/CC1101; Si4463 https://WWW.SILABS.COM/documents/public/data-sheets/Si4464-63-61-60.pdf.
- ST25R3916B https://www.st.com/en/nfc/st25r3916b.html; ST25R3916 https://www.st.com/en/nfc/st25r3916.html; Digi-Key.ca ST25R3916B-AQET; LCSC C17315217; NXP PN5180 https://www.nxp.com/docs/en/data-sheet/PN5180A0XX_C3_C4.pdf.
- EM4095 fact sheet https://www.emmicroelectronic.com/sites/default/files/products/datasheets/4095-fs.pdf.
- Display: Digi-Key.ca https://www.digikey.ca/en/products/detail/orient-display/AFR240320A0-2-0INTM/22531944; datasheet mirror https://cdn.eicom.ru/media/PDF/8048942.pdf.
- BQ25896 https://ti.com/lit/gpn/BQ25896; BQ24074 https://www.ti.com/lit/gpn/bq24074; MAX17048 Mouser copy above; TPS63802 https://www.ti.com/document-viewer/TPS63802/datasheet; USBLC6-2 https://st.com/en/protections-and-emi-filters/usblc6-2.html; TPD4E05U06 https://www.ti.com/lit/gpn/tpd4e05u06.
- Repo inputs: requirements v1.0, REV-002 (F47-F49), WP-014, WP-015 files, power-architecture.md, rf-plan.md, t1-scripted-navi.md.
- Not opened or blocked: ST25R3916B datasheet PDF; AN2606 U5 section (extract cut off before it); STM32U585 Table 2 and I/O characteristics (Section 5.3.14); TPS63802 absolute maximum and EN/PG; CC1101 Sec 26 and 31; EM4095 full datasheet; TPS259470A, TPS61023, TPS2553 (read by power-engineer, not by me); Orient and Si4463 distributor stock; DLC datasheet.
- Round REV-003 (2026-12-02): STM32U585 datasheet Table 30 and 31 via https://www.mouser.com/pdfDocs/stm32u585ai.pdf (characters 230,000 to 330,000 of the fetch); SN74CB3Q3245 https://ti.com/lit/gpn/sn74cb3q3245 and https://ti.com/product/SN74CB3Q3245; Digi-Key.ca https://www.digikey.ca/en/products/detail/texas-instruments/SN74CB3Q3245RGYR/864133, .../stmicroelectronics/STM32U585ZIT6/18085401, .../STM32U585ZIT6Q/18085920; ST eStore https://estore.st.com/en/stm32u585zit6-cpn.html; TPD1E05U06 https://www.ti.com/lit/gpn/tpd1e05u06; DS1990A https://www.analog.com/media/en/technical-documentation/data-sheets/DS1990A.pdf; DS9092 https://www-cce.cldnet.analog.com/media/cn/technical-documentation/data-sheets/2974.pdf and https://www.analog.com/en/products/ds9092.html. Not retrievable: DS13086 Table 2 and ordering page, SN74CB3T3245 body text, LCSC and Mouser pages for the switch, STM32U585 I/O static characteristics (so VIH and VIL for the sense pin are unread).
- Round REV-003a (2026-12-02): SN74CB3T3245 https://www.ti.com/lit/gpn/sn74cb3t3245 and https://www.ti.com/product/SN74CB3T3245 (summarising fetch); SN74CB3Q3245 https://ti.com/lit/gpn/sn74cb3q3245 re-read; Digi-Key.ca https://www.digikey.ca/en/products/detail/texas-instruments/SN74CB3T3245PWR/770576 (page text from offset 100000: stock 6,355, price breaks) and .../SN74CB3T3245DGVR/864154; findchips https://www.findchips.com/search/cb3t3245; TPD4E05U06 https://www.ti.com/lit/gpn/tpd4e05u06 (Sec 5.4 p7 leakage); Varta cell: https://cpc.farnell.com/varta/56457-201-016/rechargeable-batt-1ah-3-7v-li/dp/BT07248, https://il.farnell.com/varta/56457-201-016/rechargeable-batt-1ah-3-7v-li/dp/4062501, https://www.sager.com/product/56457201020-varta-ag/7211875. **Blocked (permission unanswered), not retried:** https://www.bankofcanada.ca/valet/observations/FXGBPCAD/json?recent=3 and https://www.x-rates.com/average/?from=GBP&to=CAD&amount=1&year=2026 (no GBP rate); LCSC datasheet copy https://lcsc.com/datasheet/lcsc_datasheet_2410010304_Texas-Instruments-SN74CB3T3245PWR_C15298.pdf returned page metadata only. **Not read:** CB3T control-input current (II) and the OE minimum pull-up, the load switch and P-FET parts, LCSC and Mouser stock for either switch.
