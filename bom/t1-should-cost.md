# T1 should-cost BOM (WP-015): candidate parts, for costing and sourcing only

- Owner: electrical-lead. Date: 2026-12-01; **updated 2026-12-02 by WP-019** (part selection, `docs/hardware/part-selection-t1.md`). Status: **candidate, not final part selection.**
- **WP-019 changes (2026-12-02):** line 1 MCU STM32WB55RGV6 to STM32U585ZIT6 (radio-free, 114 I/O); line 2 HSE crystal not fitted; line 11 NFC ST25R3916-AQWT to ST25R3916B-AQET (the NRND flag is on the AQWT package only); line 13 125 kHz to EM4095 per rf-plan D-RF4; line 21 load switches qty 2 to 4; line 22 USB ESD named; line 23 cell to power-engineer's Varta pick (price carried over, ESTIMATE); line 25 display DLC-T2.0ASC#1 to Orient AFR240320A0-2.0INTM (datasheet open); new lines 40 to 44 (ESD arrays, eFuse, 5 V boost, reverse-battery FET, gating load switches). Lines not named are unchanged. Roll-up re-run in Python (`/tmp/t1calc2/update_bom.py`, `update_bom2.py`; before-file copy `/tmp/t1calc2/t1-should-cost.before.csv`).
- Second pricing pass (2026-12-01) done by sourcing-scout; findings in `bom/sourcing/2026-12-01-t1-second-pass.md`. No costed price changed.
- Data: `bom/t1-should-cost.csv` (44 lines). Currency CAD, tax excluded. US$ converted at 1.4265 (AS-04). **EUR to CAD at 1.60 is my ASSUMPTION** (AS-04 gives no euro rate); it touches the MCU and the battery only.
- Costing rule: for each line I used the cheapest price that came with an explicit quantity-break table on a page I opened. Where a page showed only a "from" price with no tiers (LCSC for BQ25896, TPS63802, ST25R3916), I did not use it, because the tier is unknown.
- 5-unit build: lines use the qty-10 price when 5 x qty per unit is 10 or more, otherwise the qty-1 price.
- Workers: I had no tool to spawn sourcing-scout or datasheet-researcher, so I did all lookups myself with WebSearch and WebFetch (about 50 tool calls).

## Roll-up (CAD per unit)

| Group | One-off build (1 unit, full minimum runs charged) | Per unit, 5-unit build |
|---|---|---|
| core (MCU, crystals, SD, debug, test points, GPIO, iButton, ESD arrays) | 29.20 | 26.80 |
| RF (Sub-GHz, NFC, 125 kHz, IR, antenna flex, ferrite) | 75.33 | 34.93 |
| power (charger, gauge, regulators, eFuse, boost, USB-C, cell) | 51.24 | 49.59 |
| UI (display, buttons, LEDs, motor, speaker, passives allowance) | 42.30 | 41.90 |
| mechanical (filament, acrylic, inserts, screws, foam, 3 chip tags) | 11.38 | 9.40 |
| PCB and PCBA (JLCPCB) | 277.87 | 55.57 |
| **Total** | **487.32** | **218.19** |

Before WP-019 (WP-015): CAD 461.16 one-off and CAD 195.08 per unit at 5. The rise of CAD 23.11 per unit is: MCU +3.95, NFC +0.75, display +6.16, load switches +1.80 (qty 2 to 4), ESD arrays +4.40, eFuse +1.90, boost +1.40, reverse FET +0.45, gating switches +0.90, 125 kHz +1.10, crystal -0.60, less rounding. Most new lines are ESTIMATEs with no price read.

- **One-off** means one unit when the supplier minimum forces a 5-board PCB and PCBA run and a 5-piece antenna flex run.
- Not included: shipping and duties (ESTIMATE 15-25% of parts), sales tax, tools, respin reserve, through-hole assembly labour.
- The earlier counting rules stand (qty-10 price when 5 x qty per unit is 10 or more, otherwise qty-1 price).

## Comparison with the T1 range (CAD 160-220, requirements §9.1 v1.0)

- 5-unit build: **CAD 218.19 per unit, CAD 1.81 below the top of the range.** With 15-25% shipping and duty on parts it is about CAD 245-265, but REQ-010's definition of unit BOM excludes shipping, so the ADR trigger (CAD 264, 220 plus 20%) is not reached.
- Sensitivity: ESTIMATE and ASSUMPTION lines are CAD 155.98 of the 218.19. If they land 30% lower or 50% higher the figure is CAD 171 to 296. **The upper figure exceeds CAD 264, so REQ-010 can trip.** Closing it needs JLCPCB quotes, qty-1 prices for the MCU, and prices for the power lines.
- At qty-10 prices for every line the figure is CAD 192.75.
- Levers if cost must fall: DLC display (-6.16, datasheet needed), drop the ESD arrays to the header only, one TPS2553-class fewer, trim the board to 100 mm.

## Verification coverage (Definition of Done: not met)

| Measure | Result | Target |
|---|---|---|
| Value (5-unit build) with a VERIFIED price from a page I opened | 28.5% (WP-015: 42.9%) | 80% |
| Value with two sources | 16.2% (WP-015: 14.0%) | 80% |

The share fell because WP-019 moved the MCU (CAD 16.00) from a verified EUR price to an ESTIMATE (no qty-1 or qty-10 price was read for any STM32U585 package) and added CAD 11.7 of unpriced power lines. The NFC (two sources) and display (one source) lines are now VERIFIED. Datasheets opened this task are listed in `docs/hardware/part-selection-t1.md` section 9; the datasheet column says which.

## Top cost drivers (per unit, 5-unit build)

| Line | CAD | Note |
|---|---|---|
| JLCPCB assembly run share | 33.57 | ESTIMATE |
| Orient AFR240320A0-2.0INTM display | 26.90 | VERIFIED Digi-Key.ca; 14 in stock |
| JLCPCB 4-layer fab share | 22.00 | ESTIMATE |
| Varta LPP523450S cell | 16.26 | carried-over ESTIMATE |
| STM32U585ZIT6 | 16.00 | ESTIMATE; Mouser and ST direct 270 each |
| ST25R3916B-AQET NFC | 10.04 | VERIFIED Digi-Key.ca; 1,213 in stock |
| Antenna flex | 10.00 | ESTIMATE |
| BQ25896 charger | 9.80 | VERIFIED Digi-Key |

## Single-source, long-lead and end-of-life risks

- **MCU (WP-015 risk closed, new one opened):** STM32WB55 was 0 stock at Digi-Key and carried an uncertified 2.4 GHz radio. STM32U585ZIT6 has no radio. Stock: Mouser 270, ST direct 270, Avnet Silica 120, EBV 41,340 (min order 60) per an aggregator page; Digi-Key 52 week lead, LCSC out of stock. Buy the EVT quantity in one order.
- **ST25R3916B (WP-015 risk closed):** the NRND listing is on the AQWT package (wettable flanks). The AQET package is Active (ST product page) with 1,213 at Digi-Key.ca and 723 at LCSC.
- **Display (WP-015 risk reduced):** both candidate panels sit at Digi-Key only (Orient 14, DLC 18). Orient's datasheet is open; DLC's was not found.
- **Battery:** power-engineer's Varta pick needs a bay of about 54 x 36.5 x 8.5 mm; thickness unconfirmed; price not read.
- CC1101: low risk (Digi-Key 33,288; Mouser 32,131; LCSC 14,562).
- EM4095: lifecycle and stock not checked.

## Lines held under WP-014

Seven lines carry "HOLD (WP-014)": CC1101, Sub-GHz antenna, ST25R3916, 27.12 and 26 MHz crystals, 125 kHz front end, antenna flex and ferrite. They total CAD 29.58 per unit. Pricing is allowed; purchase waits for V1-V3. IR, iButton, GPIO and the rest carry no hold (WP-014 table rows 1 and 13). 868 MHz stays receive-only in Canada.

## Lines that depend on open questions

- **Q5 (display):** costed on option (a), colour 2.0 in IPS, CAD 20.74 + FPC and backlight CAD 2.30. Option (b), a monochrome panel, would save roughly CAD 10-15 (ASSUMPTION, no price read), lose the animated Navi and shrink RAM need, so MCU alternatives widen.
- **Q6 (chip slot):** costed on option (a), slot plus tap. The slot adds no electronics (the NFC coil sits under it); it adds a printed part and shell time only. Option (b) changes nothing in this BOM.

## What moves the total most

1. PCB and PCBA: CAD 55.6 per unit at 5 units, CAD 277.9 for one unit. Quantity and JLCPCB fee choices (single versus double-sided assembly, extended-part count) swing this most. Trimming the board to 100 mm and cutting extended part types are the levers.
2. Distributor choice on the TI parts: Digi-Key CC1101 is 3.5 times the LCSC price (CAD 7.38 vs 2.79). If the LCSC "from" prices are real qty-1 prices, BQ25896, TPS63802 and ST25R3916 would save up to CAD 13.65 more per unit (unverified).
3. Battery and display, together CAD 37 per unit, both single-source and unresolved on fit.
4. The unverified estimates (57% of cost).

## Flipper Zero hardware reference

- Page opened: https://docs.flipper.net/zero/development/hardware/schematic (2026-12-01). It names the **STM32WB55** and **CC1101** in its schematic sections. I follow those two choices. It does not name the NFC, charger, gauge or display parts; my NFC (ST25R3916), charger (BQ25896) and 125 kHz discrete front-end choices are therefore **ASSUMPTION** about what Flipper uses, not copied from it.
- **Licence:** the page states none and says only that the schematics are "for educational purposes only". The PDFs are signed links that expire. I found no repository or licence for the design files, so **no Flipper design files are reused**: every block follows manufacturer datasheets and reference designs instead. If Matthew wants to reuse any Flipper schematic, a licence has to be found first (REQ-411 register). The GPL-3.0 firmware note does not apply to hardware reference use.

## DECISIONS NEEDED (other owners)

- power-engineer: confirm BQ25896 versus a simpler charger (BQ24074-class), the gauge (MAX17048 vs BQ27220) and the 3.3 V buck-boost; CAD 22 of the BOM is these three. Confirm GPIO current-limit parts.
- rf-engineer: Sub-GHz antenna approach for 315 and 915; whether a CC1101 module could replace the chip-down design; 125 kHz front-end (discrete or EM4095); coil flex design.
- mechanical-engineer: battery bay versus the only cell found (52.5 mm); display outline and FPC.
- firmware-engineer: STM32WB55 replaced by STM32U585 (WP-019 ADR-T1-01; Flipper-firmware compatibility is open decision O-6); hardware TX-indicator gating (REQ-256).
- architect: whether to grant access to blocked LCSC pages for a second pricing pass.

## Source log (opened 2026-12-01; WP-019 sources 2026-12-02 are in `docs/hardware/part-selection-t1.md` section 9)

- https://www.digikey.ie/en/products/detail/stmicroelectronics/STM32WB55RGV6/9919553
- https://www.lcsc.com/product-detail/C29953.html?s_z=t_TI
- https://www.digikey.ca/en/products/detail/texas-instruments/CC1101RGPR/3947323
- https://www.lcsc.com/product-detail/C2908147.html
- https://www.digikey.com/en/products/detail/stmicroelectronics/ST25R3916B-AQWT/16516573
- https://www.digikey.ca/en/products/detail/texas-instruments/BQ25896RTWT/5455630
- https://www.lcsc.com/product-detail/C181475.html
- https://www.digikey.ca/en/products/detail/analog-devices-inc-maxim-integrated/MAX17048G-T10/3758921
- https://www.digikey.ca/en/products/detail/texas-instruments/TPS63802DLAR/10715525
- https://lcsc.com/product-detail/C2845237.html
- https://www.digikey.ca/en/products/detail/dlc-display-co-ltd/DLC-T2-0ASC-1/26822650
- https://www.sparkfun.com/products/27501
- https://www.digikey.at/en/products/detail/jauch-quartz/LP523450JU-PCM-2-WIRES-70MM/13540156
- https://docs.flipper.net/zero/development/hardware/schematic
- Second pass, 2026-12-01 (sourcing-scout): https://www.lcsc.com/product-detail/C29953.html?s_z=t_TI ; https://www.lcsc.com/product-detail/C29953.html ; https://www.lcsc.com/product-detail/C401505.html ; https://www.lcsc.com/product-detail/C5267436.html ; https://www.lcsc.com/product-detail/Battery-Management-ICs_Analog-Devices-Inc-Maxim-Integrated-MAX17048G-T10_C2682616.html ; https://www.lcsc.com/pcba/price ; https://www.mouser.com/ProductDetail/Texas-Instruments/CC1101RGPR/?qs=OHhYoCux73lreNWI41kZ9Q%3D%3D ; https://www.mouser.ca/ProductDetail/STMicroelectronics/ST25R3916B-AQWT?qs=Znm5pLBrcAK6gbJpvnT4Gw%3D%3D ; https://jlcpcb.com/help/article/pcb-assembly-price ; https://jlcpcb.com/news/discount-on-quality-4-layer-pcbs ; https://www.farnell.com/datasheets/2026384.pdf ; https://www.batteryspace.com/custom-polymer-li-ion-battery-3-7v-800mah-2-96wh-with-ntc.aspx ; https://www.waveshare.com/2inch-LCD-Module.htm ; https://wiki.dfrobot.com/dfr0664/
- Blocked, not retried: LCSC C7519, C318884, C91145, C165948 (permission unanswered). C401505 was read in the second pass (from-price only). A bulk curl price check was denied by the permission classifier and not retried.
