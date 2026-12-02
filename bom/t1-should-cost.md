# T1 should-cost BOM (WP-015): candidate parts, for costing and sourcing only

- Owner: electrical-lead. Date: 2026-12-01. Status: **candidate, not final part selection.** Phase 2 may change every line.
- Second pricing pass (2026-12-01) done by sourcing-scout; findings in `bom/sourcing/2026-12-01-t1-second-pass.md`. No costed price changed.
- Data: `bom/t1-should-cost.csv` (39 lines). Currency CAD, tax excluded. US$ converted at 1.4265 (AS-04). **EUR to CAD at 1.60 is my ASSUMPTION** (AS-04 gives no euro rate); it touches the MCU and the battery only.
- Costing rule: for each line I used the cheapest price that came with an explicit quantity-break table on a page I opened. Where a page showed only a "from" price with no tiers (LCSC for BQ25896, TPS63802, ST25R3916), I did not use it, because the tier is unknown.
- 5-unit build: lines use the qty-10 price when 5 x qty per unit is 10 or more, otherwise the qty-1 price.
- Workers: I had no tool to spawn sourcing-scout or datasheet-researcher, so I did all lookups myself with WebSearch and WebFetch (about 50 tool calls).

## Roll-up (CAD per unit)

| Group | One-off build (1 unit, full minimum runs charged) | Per unit, 5-unit build |
|---|---|---|
| core (MCU, crystals, SD, debug, test points, GPIO, iButton) | 19.45 | 19.05 |
| RF (Sub-GHz, NFC, 125 kHz, IR, antenna flex, ferrite) | 72.58 | 32.18 |
| power (charger, gauge, regulators, USB-C, cell) | 43.74 | 43.14 |
| UI (display, buttons, LEDs, motor, speaker, passives allowance) | 36.14 | 35.74 |
| mechanical (filament, acrylic, inserts, screws, foam, 3 chip tags) | 11.38 | 9.40 |
| PCB and PCBA (JLCPCB) | 277.87 | 55.57 |
| **Total** | **461.15** | **195.07** |

Computed by `/tmp/t1calc/build.py` and re-checked by a second Python pass over the CSV (195.08 and 461.16 from rounded line totals; the difference is rounding).

- **One-off** means one unit when the supplier minimum forces a 5-board PCB and PCBA run and a 5-piece antenna flex run: the whole run is charged to that one unit. A single unit cannot be bought for less.
- Not included: shipping and duties (ESTIMATE 15-25% of parts, CAD 21-35 per unit at 5; the 15-25% is from requirements §9.2 and unverified), sales tax, tools, respin reserve, assembly labour for through-hole and flex parts.

## Comparison with the T1 range (CAD 100-220, requirements §9.1)

- 5-unit build: **CAD 195 per unit**, inside the range but near the top. With 15-25% shipping and duty on parts it reaches about CAD 216-230, which touches or exceeds CAD 220.
- Sensitivity: if the ESTIMATE lines (CAD 111 of the 195) land 30% lower or 50% higher, the 5-unit figure is CAD 162 to 251. The range edge CAD 220 is therefore about even odds, not safe.
- At qty-10 prices for every line the figure is CAD 172, so the range holds comfortably once a second run is bought.
- The prototype BOM rule REQ-010 (overrun above 20% needs an ADR) trips above CAD 264. It does not trip on current numbers.

## Verification coverage (Definition of Done: not met)

| Measure | Result | Target |
|---|---|---|
| Value (5-unit build) with a VERIFIED price from a page I opened | 42.9% (second pass: not recalculated, no costed price changed) | 80% |
| Value with two sources | 14.0% (second pass: not recalculated) | 80% |

The target was missed for these reasons:
- LCSC pages I built from memory (C401505, C7519, C318884, C91145, C165948) were blocked and not retried, so those lines are ESTIMATE.
- LCSC pages found through search often show only a "from" price, which I did not count as a second source with tiers.
- The PCB, PCBA, flex, passives, crystals, switches and mechanical lines (CAD 111 per unit, 57% of cost) are ESTIMATE because JLCPCB quotes are dynamic and I did not open them.
- Datasheet URLs come from distributor pages; I did not open any datasheet. Treat the datasheet column as pointers, not verified facts. Pin and rating facts are not stated anywhere in the BOM.

Closing the gap needs a follow-up batch: JLCPCB instant quote for the 4-layer board, FPC and PCBA; LCSC quantity tables; Mouser pages; and a decision on whether the architect will grant the blocked LCSC URLs.

## Top cost drivers (per unit, 5-unit build)

| Line | CAD | Note |
|---|---|---|
| JLCPCB assembly run share | 33.57 | ESTIMATE: setup, stencil, ~16 extended part types, placement |
| JLCPCB 4-layer fab share | 22.00 | ESTIMATE; board is ~45 x 103 mm, over JLC's 100 x 100 mm price tier |
| DLC-T2.0ASC#1 display | 20.74 | VERIFIED Digi-Key; 18 in stock |
| Jauch LP523450JU cell | 16.26 | VERIFIED EUR price; fit and NTC unresolved |
| STM32WB55RGV6 | 12.05 | VERIFIED EUR price; no stock |
| Antenna flex | 10.00 | ESTIMATE |
| BQ25896 charger | 9.80 | VERIFIED Digi-Key |
| ST25R3916(B) NFC | 9.29 | VERIFIED Digi-Key (B variant) |

## Single-source, long-lead and end-of-life risks

- **STM32WB55RGV6:** Digi-Key stock 0, next 260 units 2027-06-07, standard lead 52 weeks. LCSC C401505 exists per search title but its stock is unread. This can block EVT. Check Mouser and LCSC before the gate.
- **ST25R3916B-AQWT:** Digi-Key stock 0, 4,000 expected 2028-01-10, lead 28 weeks. LCSC lists 243 of the non-B variant. Single-source in practice.
- **Display DLC-T2.0ASC#1:** 18 in stock at one distributor; outline, FPC pitch and datasheet not found. Single-source. SparkFun 27501 is a breakout on backorder and does not fit the concept.
- **Battery:** the one candidate found (Jauch LP523450JU-PCM, 950 mAh, 52.5 x 34.8 x 5.8 mm, EUR 10.16 from a Digi-Key marketplace seller) is **longer than the concept's 46 mm bay**. The page states no thermistor lead and no IEC 62133 or UN 38.3 certificate, so REQ-301 and REQ-408 are not proved. A 3-wire certified cell of about 34 x 46 x 8 mm was not found. Mechanical-engineer must resize the bay or the cell changes.
- CC1101: 26-week standard lead at Digi-Key but 33,288 in stock, and 14,562 at LCSC. Low risk.
- No end-of-life flags found on the parts opened (all listed Active on Digi-Key). Lifecycle for estimated lines is unchecked.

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
- firmware-engineer: STM32WB55 stock risk; hardware TX-indicator gating (REQ-256).
- architect: whether to grant access to blocked LCSC pages for a second pricing pass.

## Source log (opened 2026-12-01)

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
