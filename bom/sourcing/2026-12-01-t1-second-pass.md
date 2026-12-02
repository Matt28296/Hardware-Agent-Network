# T1 should-cost: second pricing pass (WP-015)

- Prepared by: sourcing-scout (Haiku worker) for electrical-lead. Date read: 2026-12-01 for every page below.
- Currency: CAD unless marked. US$ converted at 1.4265 (AS-04). Euro rate not needed in this pass.
- Tooling note: no shell tool was available, so the arithmetic below was done by hand and not run in Python. No csv line total changed, so the totals are unchanged.
- Scope limit: about 40 tool calls. Lines 2-4, 22 and 27 were not searched. Mouser was not searched for lines 1, 18, 19, 20 or 25. Mouser showed no product page for lines 18 and 19 in search.

## 1. Flags (read first)

- **ST25R3916B-AQWT (line 11): lifecycle conflict.** The Mouser.ca page (https://www.mouser.ca/ProductDetail/STMicroelectronics/ST25R3916B-AQWT?qs=Znm5pLBrcAK6gbJpvnT4Gw%3D%3D) shows lifecycle NRND ("Not recommended for new designs"). The csv says Active, from Digi-Key. The Mouser page header says "In Stock" but its availability field reads 0, with 3,591 on order (2027-03-01) and 4,000 on order (2027-10-18). Digi-Key also shows 0 in stock. Not changed in the csv; electrical-lead to decide.
- **STM32WB55RGV6 (line 1): still no stock.** LCSC C401505 shows 17 in stock at "From $9.5021" with no quantity table. Digi-Key shows 0 in stock. Stock risk unchanged.
- **MAX17048G+T10 (line 19): csv mismatch.** The csv lcsc_no field says "not found". LCSC C2682616 exists (617 in stock, "From $1.1695", no quantity table).
- **Battery (line 23) and display (line 25): no same-size certified cell found; display second sources lack price or stock.** See sections 4 and 5.
- **CC1101RGPR (line 9): Mouser lead time.** Mouser shows 26-week factory lead time and "Long lead time reported on this product", with Moisture Sensitive: Yes.

## 2. Price and stock table (qty 1, 10; currency stated)

| Line | MPN | Distributor / SKU | URL | Currency | Qty 1 | Qty 10 | Stock (as read) | Lifecycle | Used for costing? |
|---|---|---|---|---|---|---|---|---|---|
| 1 | STM32WB55RGV6 | LCSC C401505 | https://www.lcsc.com/product-detail/C401505.html | USD | from 9.5021 (no tiers) | not shown | 17 | not shown | No, no tier table |
| 9 | CC1101RGPR | LCSC C29953 | https://www.lcsc.com/product-detail/C29953.html?s_z=t_TI | USD | 1.9549 (CAD 2.79) | 1.6731 (CAD 2.39) | 14,562 | not shown | Yes, matches csv (2 tiers: 1+, 10+; 30+ 1.4967; 100+ 1.3154) |
| 9 | CC1101RGPR | Mouser 595-CC1101RGPR | https://www.mouser.com/ProductDetail/Texas-Instruments/CC1101RGPR/?qs=OHhYoCux73lreNWI41kZ9Q%3D%3D | USD | 4.52 (CAD 6.45) | 3.40 (CAD 4.85) | 32,131 ships now; 51,000 on order (8/9/2027 as printed) | not shown | No, LCSC and Digi-Key are lower |
| 11 | ST25R3916B-AQWT | Mouser (B variant) | https://www.mouser.ca/ProductDetail/STMicroelectronics/ST25R3916B-AQWT?qs=Znm5pLBrcAK6gbJpvnT4Gw%3D%3D | CAD | 9.37 | 8.45 | 0 (conflicts with "In Stock" header); 3,591 on order (2027-03-01); 4,000 on order (2027-10-18) | NRND | No, Digi-Key 9.29 is lower |
| 11 | ST25R3916B-AQWT | LCSC C5267436 (B variant) | https://www.lcsc.com/product-detail/C5267436.html | USD | from 3.696 (no tiers) | not shown | 1,279 | not shown | No, no tier table |
| 19 | MAX17048G+T10 | LCSC C2682616 | https://www.lcsc.com/product-detail/Battery-Management-ICs_Analog-Devices-Inc-Maxim-Integrated-MAX17048G-T10_C2682616.html | USD | from 1.1695 (no tiers) | not shown | 617 | not shown | No, no tier table |
| 38, 39 | JLCPCB fab and PCBA | see section 3 | https://jlcpcb.com/help/article/pcb-assembly-price ; https://jlcpcb.com/news/discount-on-quality-4-layer-pcbs | USD | see section 3 | see section 3 | interactive quote only | n/a | No, stays ESTIMATE |

Not re-read in this pass: lines 18 (BQ25896, LCSC C181475 and Digi-Key RTWT listing), 20 (TPS63802, LCSC C2845237), and 25 (DLC display). These keep their csv values.

Lines 2-4, 22 and 27: no LCSC search run (budget).

## 3. JLCPCB (lines 38 and 39)

Fabrication (line 38):
- JLCPCB article (https://jlcpcb.com/news/discount-on-quality-4-layer-pcbs), read 2026-12-01. Prices in USD. The page gives 4-layer board charge $70.60 per m² (cut from $75.1/m² by a $4.5/m² discount dated Oct 30, 2026). Example: 100 x 100 mm, 100 pcs, basic parameters, 1 m²: board $70.60, total $106.30. Example: 100 x 100 mm, 500 pcs, 5 m²: board $353, total $421.10.
- No 5-piece price at about 45 x 103 mm is stated.
- LCSC PCBA price page (https://www.lcsc.com/pcba/price), read 2026-12-01: no 4-layer 5-piece figure. The $2 figure there applies to 1-2 layer boards.
- Result: line 38 stays ESTIMATE. The JLCPCB quote tool is needed.

Assembly (line 39), JLCPCB help article (https://jlcpcb.com/help/article/pcb-assembly-price), read 2026-12-01, USD:
- Standard PCBA: setup $25.56 single-side or $51.12 double-side; stencil $8.21 single or $16.42 double; pre-reflow soldering $0.016 per joint; SMT $0.0016 per joint (1-50,000); feeder loading for basic and extended parts $1.53 each; confirm parts placement $0.45; hand-soldering labour $3.58 per order.
- Economic PCBA: setup $8.18; stencil $1.53; feeder loading for extended parts $3.07.
- The article gives no separate per-part-type extended fee beyond feeder loading. It gives no placement fee per board.
- Mismatch with csv line 39: it combines Standard setup ($25.56) with the Economic extended fee ($3.07 per part type). Under Standard rates the extended fee is $1.53. The "placement ~US$35" figure is not on the page; the page charges per joint instead.
- Joint count per board and extended part count are not known to this pass, so the line cannot be fully computed.
- Illustrative arithmetic (ASSUMPTIONS: single-side Standard PCBA, 5 boards, 16 extended feeder loads as in the csv, J joints per board, confirm-placement fee charged once):
  - Run (USD) = 25.56 + 8.21 + 1.53 x 16 + (0.016 + 0.0016) x 5J + 0.45 = 58.70 + 0.088J
  - J = 200: USD 76.30; CAD 108.84; per unit (÷5) CAD 21.77.
  - J = 1,000: USD 146.70; CAD 209.27; per unit (÷5) CAD 41.85.
  - csv current: CAD 167.87 per run, CAD 33.57 per unit.
- Result: line 39 stays ESTIMATE. The per-joint figure is the largest unknown.

## 4. Battery candidates (line 23, not picked)

Target: about 34 x 46 x 8 mm, with NTC, IEC 62133 or UL 2054, and UN 38.3 documents named on the page. Two cells were opened. No cell that matched all criteria was found.

1. **Jauch 503759 8HH PCM W (certified, size not on page)** — datasheet https://www.farnell.com/datasheets/2026384.pdf, read 2026-12-01. Rated capacity 1320 mAh min, 1400 mAh typical, 3.7 V, about 25 g. PCM: yes. NTC: 10 kOhm ±1%, B-value 3380. Certified to IEC 62133 edition 2 and UN 38.3, as stated on the page. UL 2054: not shown (the page cites UL 1642 for the cell only). Dimensions: not on the page. ASSUMPTION from Jauch part-code convention: about 5 x 37 x 59 mm, which does not fit 34 x 46 x 8. Price and stock: no distributor page opened.
2. **Batteryspace custom 383562-2C 800 mAh (fails certification)** — https://www.batteryspace.com/custom-polymer-li-ion-battery-3-7v-800mah-2-96wh-with-ntc.aspx, read 2026-12-01. PCM: yes. NTC: 10K. Pack 66 x 38 x 8 mm (cell dimensions not shown). IEC 62133: not stated. UN 38.3: page states the pack is "for testing (prototype) only" and "has not been UN38.3 tested yet". Price $20.13, currency not named (ASSUMPTION: USD). No quantity tiers. Status: "non stock item", lead time TBC, hazmat fee.
- Seen in search, not opened (not candidates until read): Digi-Key LP523450JU-PCM-2-WIRES-70MM (already the csv line 23; no NTC or certification stated on its page), Farnell 2026383 datasheet, TI e2e LPHD cell PDFs.
- Shortfall: the request asked for 3 to 5 cells. Only 2 were opened, and only 1 has certification. Mechanical-engineer and electrical-lead need a dedicated battery search.

## 5. Display second sources (line 25, not picked)

Current costed part: DLC-T2.0ASC#1 (csv: Digi-Key CAD 20.74, 18 in stock). Neither candidate below is that part, so each counts as an alternate, not a second source for line 25.

1. **Waveshare 2inch LCD Module, SKU 17344** — https://www.waveshare.com/2inch-LCD-Module.htm, read 2026-12-01. Driver: embedded ST7789VW, 4-wire SPI, 240 x 320 IPS, 262K colours. Module 58.0 x 35.0 mm; display area 30.60 x 40.80 mm (matches the concept window). Outline dimensions image on the page (text not readable). Datasheet: no link on the page; a wiki page is linked instead. Price USD 10.99 per unit; tiers $10.59 (1-9), $10.39 (10-49), $10.31 (50-99), $10.31 (100+). CAD at 1.4265: 15.68 (qty 1 at 10.99); 15.11 (at 10.59); 14.82 (at 10.39). Stock: not shown.
2. **DFRobot DFR0664 (Fermion 2.0 in, 320 x 240 IPS)** — https://wiki.dfrobot.com/dfr0664/, read 2026-12-01. Driver: ST7789. 240 x 320, SPI, 16-bit RGB565. Module 60.00 x 35.70 mm; display area 40.8 x 30.6 mm. Dimension drawing: https://dfimg.dfrobot.com/wiki/21137/DFR0664_st7789-240-320-ips-lcd-display-module_dimension_v1.pdf . Datasheet: https://dfimg.dfrobot.com/wiki/21137/DFR0664_st7789-240-320-ips-lcd-display-module_datasheet_v1.pdf . Price and stock: not shown; no distributor URL found on the page.

## 6. Mismatches found

- Line 1: stock conflict. Digi-Key 0; LCSC 17 (no tiers). csv keeps Digi-Key.
- Line 11: lifecycle. csv Active; Mouser NRND. csv lcsc_no points at the non-B LCSC part (C2908147); LCSC C5267436 is the B variant (1,279 in stock, no tiers).
- Line 19: csv lcsc_no "not found", but LCSC C2682616 exists.
- Line 39: extended-part rate is the Economic figure, mixed with Standard setup. "Placement ~US$35" is not on the JLCPCB page.
- Line 25: csv second-source note says SparkFun 27501 (a different product). Waveshare and DFRobot are ST7789-class alternates, not in the csv.

## 7. Sources read (2026-12-01)

- https://www.lcsc.com/product-detail/C29953.html?s_z=t_TI
- https://www.lcsc.com/product-detail/C29953.html
- https://www.lcsc.com/product-detail/C401505.html
- https://www.lcsc.com/product-detail/C5267436.html
- https://www.lcsc.com/product-detail/Battery-Management-ICs_Analog-Devices-Inc-Maxim-Integrated-MAX17048G-T10_C2682616.html
- https://www.lcsc.com/pcba/price
- https://www.mouser.com/ProductDetail/Texas-Instruments/CC1101RGPR/?qs=OHhYoCux73lreNWI41kZ9Q%3D%3D
- https://www.mouser.ca/ProductDetail/STMicroelectronics/ST25R3916B-AQWT?qs=Znm5pLBrcAK6gbJpvnT4Gw%3D%3D
- https://jlcpcb.com/help/article/pcb-assembly-price
- https://jlcpcb.com/news/discount-on-quality-4-layer-pcbs
- https://www.farnell.com/datasheets/2026384.pdf
- https://www.batteryspace.com/custom-polymer-li-ion-battery-3-7v-800mah-2-96wh-with-ntc.aspx
- https://www.waveshare.com/2inch-LCD-Module.htm
- https://wiki.dfrobot.com/dfr0664/

Not opened (refused or not fetched): none refused. Mouser product pages for lines 1, 18, 19, 20, 25 were not found in search.
