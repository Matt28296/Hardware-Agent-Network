# T1 should-cost BOM (WP-015): candidate parts, for costing and sourcing only

- Owner: electrical-lead. Date: 2026-12-01; **updated 2026-12-02 by WP-019** (part selection, `docs/hardware/part-selection-t1.md`). Status: **candidate, not final part selection.**
- **WP-019 changes (2026-12-02):** line 1 MCU STM32WB55RGV6 to STM32U585ZIT6 (radio-free, 114 I/O); line 2 HSE crystal not fitted; line 11 NFC ST25R3916-AQWT to ST25R3916B-AQET (the NRND flag is on the AQWT package only); line 13 125 kHz to EM4095 per rf-plan D-RF4; line 21 load switches qty 2 to 4; line 22 USB ESD named; line 23 cell to power-engineer's Varta pick (price carried over, ESTIMATE); line 25 display DLC-T2.0ASC#1 to Orient AFR240320A0-2.0INTM (datasheet open); new lines 40 to 44 (ESD arrays, eFuse, 5 V boost, reverse-battery FET, gating load switches). Lines not named are unchanged. Roll-up re-run in Python (`/tmp/t1calc2/update_bom.py`, `update_bom2.py`; before-file copy `/tmp/t1calc2/t1-should-cost.before.csv`).
- **WP-029 / REV-003 R3-F01 (2026-12-02, power-engineer):** line 23 cell data corrected (1,000 mAh typical, 1,000 mA charge, 5.4 mm max thickness, new datasheet source) and line 24 changed to a 3-pin keyed connector (NTC on the third wire). No price changed by that round (the roll-up then was CAD 218.19 per unit for 5, CAD 487.32 one-off, estimate lines CAD 155.98; **superseded by the REV-003 electrical round below: CAD 244.65**) (re-summed from the CSV with Python; before-file kept outside the repo).
- **REV-003 fix round (2026-12-02, electrical-lead; R3-F03, F08, F09, F12):** CSV now 52 lines (was 44). Line 1 MCU repriced from a CAD 16.00 ESTIMATE to the Digi-Key.ca table (CAD 22.83 at qty 1; that seller has zero stock). Lines 7, 8, 15, 21, 24, 28, 35, 38, 44 aligned to the design (R3-F09 a). New lines 45 to 52 cost the header and slot isolation switch (R3-F03), the iButton interface (R3-F12) and the ADR additions R3-F09 (c) listed: charge-window comparator, interlock sense, switched u.FL, VBUS TVS, slot contact block, RTC LDO (the 5V_LF switch is line 21 qty 5). Line 39 assembly rises from 16 to 23 extended part types. Roll-up re-run in Python (`/tmp/rev003_el/update_bom3.py`, before-file `/tmp/rev003_el/t1-should-cost.before-rev003.csv`). **The 5-unit figure is CAD 244.65, CAD 24.65 over the CAD 220 top of the range and CAD 19.35 under the CAD 264 REQ-010 trigger.**
- Second pricing pass (2026-12-01) done by sourcing-scout; findings in `bom/sourcing/2026-12-01-t1-second-pass.md`. No costed price changed.
- Data: `bom/t1-should-cost.csv` (52 lines). Currency CAD, tax excluded. US$ converted at 1.4265 (AS-04). **EUR to CAD at 1.60 is my ASSUMPTION** (AS-04 gives no euro rate); it touches the MCU and the battery only.
- Costing rule: for each line I used the cheapest price that came with an explicit quantity-break table on a page I opened. Where a page showed only a "from" price with no tiers (LCSC for BQ25896, TPS63802, ST25R3916), I did not use it, because the tier is unknown.
- 5-unit build: lines use the qty-10 price when 5 x qty per unit is 10 or more, otherwise the qty-1 price.
- Workers: I had no tool to spawn sourcing-scout or datasheet-researcher, so I did all lookups myself with WebSearch and WebFetch (about 50 tool calls).

## Roll-up (CAD per unit)

| Group | One-off build (1 unit, full minimum runs charged) | Per unit, 5-unit build |
|---|---|---|
| core (MCU, crystals, SD, debug, test points, GPIO, iButton, ESD arrays, isolation switches, slot contacts) | 42.67 | 38.83 |
| RF (Sub-GHz, NFC, 125 kHz, IR, antenna flex, ferrite, interlock, switched u.FL) | 79.22 | 38.82 |
| power (charger, gauge, regulators, eFuse, boost, USB-C, cell, comparator, VBUS TVS, RTC LDO) | 55.49 | 53.69 |
| UI (display, buttons, LEDs, motor, speaker, passives allowance) | 42.60 | 42.20 |
| mechanical (filament, acrylic, inserts, screws, foam, 3 chip tags) | 11.38 | 9.40 |
| PCB and PCBA (JLCPCB) | 308.53 | 61.71 |
| **Total** | **539.89** | **244.65** |

Before this round (WP-019): CAD 487.32 one-off, CAD 218.19 per unit at 5. The rise of CAD 26.46 per unit is, by line: MCU repriced +6.83 (line 1); assembly +6.14 for 7 more extended part types (line 39); isolation switches +2.70 (line 45); ferrite 34 x 34 mm +1.39 (line 15); charge-window comparator +1.50; switched u.FL +1.50; slot contact block +1.50; VBUS TVS +1.20; interlock sense +1.00; fifth load switch +0.90 (line 21); iButton interface semiconductors +0.90; RTC LDO +0.80; OR gate +0.30; iButton contacts +0.10; gating switches -0.30 (line 44). **Of the CAD 26.46, CAD 9.53 is the two items that were read or recomputed from sources (MCU 6.83 and isolation switches 2.70); the other CAD 16.93 is new ESTIMATE lines and the assembly-fee extrapolation.**

- **One-off** means one unit when the supplier minimum forces a 5-board PCB and PCBA run and a 5-piece antenna flex run.
- Not included: shipping and duties (ESTIMATE 15-25% of parts), sales tax, tools, respin reserve, through-hole assembly labour.
- The earlier counting rules stand (qty-10 price when 5 x qty per unit is 10 or more, otherwise qty-1 price).

## Comparison with the T1 range (CAD 160-220, requirements section 9.1 v1.0)

- 5-unit build: **CAD 244.65 per unit: CAD 24.65 OVER the CAD 220 top of the range** (it was CAD 1.81 under). REQ-010's ADR trigger (CAD 264, 220 plus 20%) is **not** reached on point values, with CAD 19.35 to spare. The architect must record that the T1 range is exceeded.
- Sensitivity: ESTIMATE and ASSUMPTION lines are CAD 156.91 of the 244.65. If they land 30% lower or 50% higher the figure is CAD 197.60 to CAD 323.10. **The upper figure exceeds CAD 264, so REQ-010 can trip**; the lower figure is inside the range.
- At qty-10 prices for every line the figure is CAD 213.78 (below CAD 220), but a 5-unit EVT build buys 5 of each part, so qty-10 prices are not available to it.
- **Route B (requirements change, no isolation switch; part-selection 8.4):** CAD 241.07 per unit, CAD 3.58 less (switches 2.70 plus one assembly part type 0.88). It still exceeds CAD 220.
- Levers if cost must fall: ST eStore MCU price if it is a qty-1 price (US$13.93, about CAD 19.87, saves 2.96); DLC display (-6.16, datasheet needed); fewer ESD arrays; one TPS2553-class fewer; trim the board to 100 mm; JLCPCB quotes to replace the CAD 55-62 per unit PCB and PCBA ESTIMATE.

## Verification coverage (Definition of Done: not met)

| Measure | Result | Target |
|---|---|---|
| Value (5-unit build) with a VERIFIED price from a page I opened | 35.9% (CAD 87.74 of 244.65; was 28.5%) | 80% |
| Value with two sources | 14.4% (CAD 35.31; was 16.2%) | 80% |

The share rose because the MCU (CAD 22.83) and the isolation switch (CAD 2.70) now carry prices read from a Digi-Key.ca table, but it stays far below 80%. 25 of the 52 lines still have no firm MPN (R3-F09 b counted 25 of 44): the lines that name a part are the MCU, CC1101, ST25R3916B, BQ25896, MAX17048, TPS63802, display, TPD4E05U06, the isolation switch and the iButton ESD diode; the rest are TBD. WP-025 has to read JLCPCB quotes (CAD 61.71 per unit, 25% of the total), the flex quote (10.00) and LCSC or Mouser tables to reach 80%.

## Top cost drivers (per unit, 5-unit build)

| Line | CAD | Note |
|---|---|---|
| JLCPCB assembly run share (line 39) | 39.71 | ESTIMATE; 23 extended part types assumed |
| Orient AFR240320A0-2.0INTM display | 26.90 | VERIFIED Digi-Key.ca; 14 in stock |
| STM32U585ZIT6 | 22.83 | VERIFIED price at Digi-Key.ca, zero stock there; Mouser and ST direct 270 each, qty-1 price unread |
| JLCPCB 4-layer fab share | 22.00 | ESTIMATE |
| Varta LPP523450S cell | 16.26 | carried-over ESTIMATE |
| ST25R3916B-AQET NFC | 10.04 | VERIFIED Digi-Key.ca; 1,213 in stock |
| Antenna flex | 10.00 | ESTIMATE |
| BQ25896 charger | 9.80 | VERIFIED Digi-Key |

## Single-source, long-lead and end-of-life risks

- **MCU (WP-015 risk closed, new one opened):** STM32WB55 was 0 stock at Digi-Key and carried an uncertified 2.4 GHz radio. STM32U585ZIT6 has no radio. REV-003 round: Digi-Key.ca prices it at CAD 22.83 (1) and 17.91 (10) with zero stock and a 52 week lead; the SMPS variant ZIT6Q is the same price and also zero stock. Stock: Mouser 270, ST direct 270, Avnet Silica 120, EBV 41,340 (min order 60) per an aggregator page; Digi-Key 52 week lead, LCSC out of stock. Buy the EVT quantity in one order.
- **ST25R3916B (WP-015 risk closed):** the NRND listing is on the AQWT package (wettable flanks). The AQET package is Active (ST product page) with 1,213 at Digi-Key.ca and 723 at LCSC.
- **Display (WP-015 risk reduced):** both candidate panels sit at Digi-Key only (Orient 14, DLC 18). Orient's datasheet is open; DLC's was not found.
- **Battery (REV-003 R3-F01, 2026-12-02):** Varta 56457 201 016 is 1,000 mAh typical (950 mAh minimum is an ASSUMPTION from the sibling sheet) with a 1,000 mA maximum charge, not the 1,320/1,400 mAh and 1,980 mA of the Farnell 3770113 table (that table is the LPP 503759 8HH pack's). Thickness is 5.4 mm max (drawing note), so the bay of about 54 x 36.5 x 8.5 mm stands. Price and stock in CAD not read (carried-over ESTIMATE, roll-up unchanged). Varta's MOQ is 600 pcs in multiples of 120, OEM only: a small-quantity route and written confirmation of capacity, charge limit and lifecycle are open (sourcing-scout, compliance-engineer for certificates).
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
