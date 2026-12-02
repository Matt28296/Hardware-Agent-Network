# T1 part selection (WP-019)

- Owner: electrical-lead. Date: 2026-12-02. Phase 2 (Architecture). Status: **proposal for the architecture gate, not a baseline.** Nothing is bought (REQ-404). No schematic or layout.
- Companions: `docs/hardware/block-diagram.md`, `docs/interfaces/t1-buses.md`, `bom/t1-should-cost.csv` and `.md` (updated, 44 lines). Power-engineer's `docs/hardware/power-architecture.md` (WP-005) and rf-engineer's `docs/hardware/rf-plan.md` (WP-008) were read; where they decide a block I adopt their choice and say so.
- **How the facts were read.** `curl` to st.com, ti.com and analog.com returned proxy 403 and was not retried. Datasheets and product pages were read through WebFetch, which returns a summary of the page, so section and page numbers are the summary's. A first WebFetch on a URL I had constructed went unanswered and was skipped. Stock and prices come from distributor pages (Digi-Key.ca, LCSC, Future Electronics) and one aggregator page (findchips), read 2026-12-02 unless stated. Anything not opened is marked **ASSUMPTION**. No datasheet file was downloaded to disk.
- No RF schematic, matching network or antenna topology is in this file (REQ-422, O-7). Part numbers are BOM facts only.

## 1. Summary

| Block | Recommended | Alternate or second source | Lifecycle | Stock (two sources) | Price (CAD) | Status |
|---|---|---|---|---|---|---|
| MCU | **STM32U585ZIT6** (LQFP144, radio-free) | STM32U585VIT6 (LQFP100, too few I/O); STM32U575ZIT6; STM32WB55RGV6 or STM32WB5MMG module (radio) | Active | Mouser 270, ST direct 270, Avnet Silica 120, EBV 41,340 (min 60) | 16.00 qty 1 ESTIMATE | ADR-T1-01 |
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

## 2. MCU

### 2.1 Question from rf-plan section 9 and F48

Keep the STM32WB55's radio, use the certified STM32WB5MMG module, or use an MCU without a radio.

| Option | Pros | Cons | Verdict |
|---|---|---|---|
| A STM32WB55RGV6 chip-down | Same family as the Flipper Zero (WP-015); 256 KB RAM | On-chip 2.4 GHz radio is an uncertified transmitter (F48; ST page: 2.4 GHz, BLE 5.4, 802.15.4, up to +6 dBm); needs rf-plan's P2 pi network and a rule that firmware never enables it; Digi-Key stock 0, 52 week lead; LCSC 17 | Rejected |
| B STM32WB5MMG module | Certified module (FCC ID YCP-STM32WB5M001, ISED 8976A-STM32WB5M01 per rf-plan section 9, from its datasheet) | T1 has no Bluetooth requirement; module is LGA86 with an integrated antenna and keep-outs; grant terms and co-location in our product are for compliance-engineer; price and stock not read; RAM 256 KB | Rejected for T1; keep as the fallback if firmware-engineer needs the Flipper stack (O-6) |
| C **STM32U585ZIT6** (no radio) | No transmitter on the MCU, so REQ-400 default deny has nothing to guard and no P2 network is needed; 2 MB flash, 786 KB SRAM; TrustZone, AES, PKA, hash, TRNG (ST page); Stop 2 3.90 uA typ with SMPS and 8 KB RAM retained (datasheet Table 55 p176); stocked at two or more distributors | No Flipper-firmware compatibility (O-6 default is no Flipper code, so no loss today); 114 I/O only in LQFP144; qty-1 price not read | **Recommended** |

### 2.2 Facts used (STM32U585 datasheet through the Mouser copy, https://www.mouser.com/pdfDocs/stm32u585ai.pdf, opened 2026-12-02)

- Cortex-M33 to 160 MHz; 2 MB flash; 786 KB SRAM (722 KB with ECC) (Features p1); supply 1.71-3.6 V; 3 SPI, 4 I2C, 6 U(S)ART, 2 SDMMC, USB OTG FS, 2 op-amps, 2 comparators (Features p1-2).
- Absolute max current: IIO sunk by one pin 20 mA; total sunk and total sourced 120 mA each; injection on FT pins -5/+0 mA; **no per-pin sourced limit is listed** (Table 31, p153). FT pins take up to 5.5 V input, and internal pull-ups and pull-downs **must be disabled to sustain more than 4 V** (Table 30 p152, footnote 5).
- Stop 2, 25 C, 3.0 V: 9.05 uA (LDO) or 3.90 uA (SMPS), 8 KB SRAM2 and ICACHE retained (Tables 53 and 55, pp175-176).
- ST product page https://www.st.com/en/microcontrollers-microprocessors/stm32u585vi.html: Active, "in volume production"; LQFP100 variants list 79-81 I/Os. ST ZI page: Active. Future Electronics page: STM32U585ZIT6 has **114 I/O** and 13 week factory lead.
- LQFP144 20 x 20 mm needs about 22 x 22 mm of board; mechanical-engineer and pcb-layout-engineer to confirm it fits the 45 x 103 mm board with the display FPC and the coil flex.

### 2.3 Why LQFP144 and not LQFP100

The pin budget in `docs/interfaces/t1-buses.md` section 7 needs 97 I/O. The LQFP100 offers about 79. Dropping the 7 reserved compute-interface pins and the 2 optional ones (SWO, TE) still leaves 88, so LQFP100 does not fit without an I/O expander. LQFP144 (114 I/O) leaves 17 spare. UFBGA132 and UFBGA169 exist but are not proposed for a first-time builder (X-ray-only inspection).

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

Qty-1 and qty-10 prices were **not read**; BOM line 1 uses CAD 16.00 / 14.50 as an ESTIMATE (range CAD 14-28). The EVT quantity should come from one order at Mouser or ST direct, because 270 is thin. The aggregator page carries no snapshot date.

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

## 9. WP-015 risks, and what happened to each

| WP-015 risk | Result |
|---|---|
| STM32WB55 stock and uncertified radio | **Closed.** Replaced by STM32U585ZIT6 (no radio; stocked at two distributors, thin). New risk: 270 units at each of two sellers; qty-1 price unread |
| ST25R3916B NRND | **Closed for the silicon.** NRND is on the AQWT package; AQET is Active with 1,213 and 723 in stock |
| Single-source display | **Reduced.** Orient panel with an open datasheet; DLC as alternate; both at one distributor under 20 each |
| No cell for the 46 mm bay | Not mine. power-engineer picked a Varta cell needing about 54 x 36.5 x 8.5 mm; mechanical-engineer resizes |
| Verified-price coverage 43% | Fell to 28.5% (MCU price unread, new power lines unpriced). Needs a sourcing pass: MCU qty-1/10, EM4095, eFuse, boost, Varta, Orient at a second seller |

## 10. Proposed ADRs (the architect turns these into ADRs; template `docs/templates/adr.md`)

### ADR-T1-01: T1 MCU is the radio-free STM32U585ZIT6

- Status: Proposed. Date 2026-12-02. Decider: architect, with Matthew's approval at the gate. Trigger: REV-002 F48, rf-plan section 9.
- Context: T1 has no Bluetooth requirement; the WB55's radio is an uncertified transmitter; WB55 stock is nil. Hard to reverse: it fixes the footprint, the debug and boot path, and the firmware port.
- Options: see section 2.1 table (A chip-down WB55, B WB5MMG module, C U585).
- Decision: C, in LQFP144 (114 I/O).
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

## 12. Sources opened (2026-12-02 unless noted)

- STM32U585 datasheet (Mouser copy) https://www.mouser.com/pdfDocs/stm32u585ai.pdf; ST pages https://www.st.com/en/microcontrollers-microprocessors/stm32u585vi.html and .../stm32u585zi.html; Digi-Key.ca STM32U585VIT6 .../18085808, STM32U575VIT6 .../18085469, STM32U585ZIT6 .../18085401; LCSC C5271031; Future Electronics STM32U585ZIT6; findchips https://www.findchips.com/search/u585.
- CC1101 https://www.ti.com/lit/gpn/CC1101; Si4463 https://WWW.SILABS.COM/documents/public/data-sheets/Si4464-63-61-60.pdf.
- ST25R3916B https://www.st.com/en/nfc/st25r3916b.html; ST25R3916 https://www.st.com/en/nfc/st25r3916.html; Digi-Key.ca ST25R3916B-AQET; LCSC C17315217; NXP PN5180 https://www.nxp.com/docs/en/data-sheet/PN5180A0XX_C3_C4.pdf.
- EM4095 fact sheet https://www.emmicroelectronic.com/sites/default/files/products/datasheets/4095-fs.pdf.
- Display: Digi-Key.ca https://www.digikey.ca/en/products/detail/orient-display/AFR240320A0-2-0INTM/22531944; datasheet mirror https://cdn.eicom.ru/media/PDF/8048942.pdf.
- BQ25896 https://ti.com/lit/gpn/BQ25896; BQ24074 https://www.ti.com/lit/gpn/bq24074; MAX17048 Mouser copy above; TPS63802 https://www.ti.com/document-viewer/TPS63802/datasheet; USBLC6-2 https://st.com/en/protections-and-emi-filters/usblc6-2.html; TPD4E05U06 https://www.ti.com/lit/gpn/tpd4e05u06.
- Repo inputs: requirements v1.0, REV-002 (F47-F49), WP-014, WP-015 files, power-architecture.md, rf-plan.md, t1-scripted-navi.md.
- Not opened or blocked: ST25R3916B datasheet PDF; AN2606 U5 section (extract cut off before it); STM32U585 Table 2 and I/O characteristics (Section 5.3.14); TPS63802 absolute maximum and EN/PG; CC1101 Sec 26 and 31; EM4095 full datasheet; TPS259470A, TPS61023, TPS2553 (read by power-engineer, not by me); Orient and Si4463 distributor stock; DLC datasheet.
