# Budget

- Owner: program-manager
- Currency: CAD, sales tax excluded everywhere (AS-04); US$ at 1.4265 where converted
- Last updated: 2026-12-02 (WP-004; REV-003 fix round: PR-002 line A1 to a U5 kit (R3-F10), measurement route Tier 0 and Tier 1 priced (R3-F05), T1 BOM re-read at CAD 244.65 per unit; REV-003a fix round: A1 is now the NUCLEO-U575ZI-Q at CAD 39.56, every Proto-A plan restated, R3a-F08; T1 BOM re-read after electrical-lead's commit afbc586: 53 lines, CAD 267.58 per unit, EVT and through-DVT forecasts restated)
- Matthew has set one envelope: **Proto-A CAD 2,500** (D-03). Any purchase that would take Proto-A above it returns to him as a purchase decision. No other phase has a budget; figures for later phases are decision support only.

## Summary

| Item | Amount (CAD) |
|---|---|
| Approved | 0.00 |
| Spent | 0.00 |
| Committed (ordered, not yet paid or delivered) | 0.00 |
| Pending approval, VERIFIED lines only: PR-001 (906.67, includes the VNA) + PR-002 Parts A to C (217.30) + PR-002 Part D (238.56, the LCR meter). The VNA is counted once (was 1,456.88 before A1 fell by 94.35) | 1,362.53 |
| Proto-A envelope (D-03) | 2,500.00 |
| T1 unit BOM, 5-unit build (`bom/t1-should-cost.md`, 53 lines, commit afbc586; decision support, not a commitment) | **267.58 per unit; 568.35 one-off** (was 244.65 and 539.89 before the cell was priced at CAD 38.79; 218.19 and 487.32 in the first pass) |

Pending counts only lines with a price read from a page. The rest are ESTIMATE ranges below, not quotes. Prices in PR-002 expire 2027-01-01 (A1 and the LCR meter were read 2026-12-02); PR-001's were read 2026-12-01 (expire 2026-12-31).

## Cost basis (one basis for every line, REV-002 F45)

1. Goods are priced from a page opened on the date shown, or marked ESTIMATE.
2. **Shipping and duties: ESTIMATE of 15 to 25% of goods on every tool and kit line in every phase** (requirements section 9.2's Proto-A basis, now also applied to EVT and DVT tools). Board runs use WP-015's own estimate (CAD 21 to 35 per unit at 5, which is the same 15 to 25% of parts). A consolidated Digi-Key.ca order of CAD 100 or more showed free shipping on 2026-12-02, so actual shipping may be below the estimate; duties and customs on US, UK or Chinese lines are the unknown.
3. Sales tax is excluded from all figures. It adds on top (provincial rates vary).

## Purchase requests

| PR | Description | Status | Verified (CAD) | Goods range, all lines (CAD) | Approved | Spent |
|---|---|---|---|---|---|---|
| [PR-001](purchasing/PR-001-starter-tools.md) Essential | Starter tools | PENDING | 101.74 | 397 to 607 | 0 | 0 |
| PR-001 Recommended | EVT and SMD tools | PENDING | 411.13 | 1,631 to 2,501 | 0 | 0 |
| PR-001 Advanced | RF and power validation | PENDING | 393.80 | 2,065 to 2,195 | 0 | 0 |
| [PR-002](purchasing/PR-002-proto-a-dev-kits.md) Part A | Non-RF dev kits; A1 is now the NUCLEO-U575ZI-Q at 39.56 (was B-U585I-IOT02A 133.91, now A1-alt; first Nucleo-WB55RG 97.52) | PENDING | 106.64 | 190.64 to 281.64 | 0 | 0 |
| PR-002 Part B | RF dev kits (V1b, O-1, O-5) | PENDING, held | 110.66 | 130.66 to 170.66 | 0 | 0 |
| PR-002 Part C | Tethered Navi dev kit | PLACEHOLDER (WP-007) | 0 | 250 to 500 | 0 | 0 |
| PR-002 Part D | Tier 0 measurement route: LCR meter, certified reader, coupons, dummy loads, entry oscilloscope | PENDING, held (A0, reader FCC ID and IC, V1b) | 238.56 | 653.56 to 1,188.56 | 0 | 0 |
| PR-002 Part E | Tier 1: VNA (also PR-001 line 19), shielded box, spectrum analyser | PENDING, not approvable until ruling A is accepted | 393.80 (VNA, counted once with PR-001) | 673.80 to 893.80 | 0 | 0 |

PR-001 note: the Advanced verified figure excludes the oscilloscope (CAD 1,421.21 on Newegg.ca, currency and seller unconfirmed). Matthew's Essential tools have only 1 of 9 lines verified (WP-024 refreshes them).

## Proto-A against the CAD 2,500 envelope

Restated 2026-12-02 for the measurement route (REV-003 R3-F05) and again after the REV-003a fix round for line A1 (NUCLEO-U575ZI-Q 39.56, -94.35 against the B-U585I-IOT02A; R3a-F08). Workings and line sources are in PR-002 (fit table).

| Plan | Goods (CAD) | With 15 to 25% shipping and duties | Fits? |
|---|---|---|---|
| A: PR-001 Essential + bench supply + Logic 8-class analyser + VNA + SDR + PR-002 A, B, C | 2,061.45 to 2,982.45 | 2,370.67 to 3,728.06 | Only at the very bottom (CAD 129 spare; was 21); high end CAD 1,228 over |
| A with the measurement route (Plan A + Part D + Part E box and spectrum analyser) | 2,995.01 to 4,671.01 | 3,444.26 to 5,838.76 | No: CAD 944 to 3,339 over |
| B: Essential + low-cost analyser (15 to 40) + PR-002 A, B, C; bench supply, VNA, SDR to EVT. **No VNA, no certified reader, no scope before the freeze** | 983.30 to 1,599.30 | 1,130.80 to 1,999.13 | Yes, 501 to 1,369 spare; but leaves R3-F05 open |
| **B-T0: Plan B + Part D (Tier 0 route)** | 1,636.86 to 2,787.86 | 1,882.39 to 3,484.83 | **Low end yes (618 spare); high end no (985 over).** Part D is bought in steps; return to Matthew above CAD 2,250 |
| B-T0-T1: B-T0 + Part E (VNA moves into Proto-A, box, spectrum analyser) | 2,310.66 to 3,681.66 | 2,657.26 to 4,602.08 | **No**, CAD 157 over at the bottom: Matthew's decision against D-03 |
| B1: Essential + PR-002 Part A only (approve now) | 587.64 to 888.64 | 675.79 to 1,110.80 | Yes |

**Recommendation (program-manager):** B-T0, in steps: Part A now; Part D after A0, the reader's FCC ID and IC number and V1b; Part B after V1b, O-1 and O-5; Part C after WP-007; Part E only after Matthew accepts ruling A, and then as a decision against the envelope (it does not fit). The freeze does not need Tier 1 (rf-plan 12.4 defaults Zone A to 15 mm). Trigger to return to Matthew: cumulative approved plus forecast above CAD 2,250 (R-05).

Cost levers inside Part D, in order of what to drop first: LCR meter (238.56, rf-plan), then the entry oscilloscope down to the low end, then the dummy-load boards. The reader and coupons stay: they are the X-12 screening.

Verified share of B-T0 goods: 557.60 of 1,637 to 2,788 (20 to 34%). Of Part D only the LCR meter (CAD 238.56) is a price from a page; the reader is a CAD estimate from EUR and USD prices, and the coupons, dummy loads and oscilloscope are ESTIMATE ranges with no page opened. Treat the forecast as a range, not a quote.

What PR-001 left out (rf-plan 12.1) and no earlier plan costed: LCR meter, certified reader, coupons, dummy loads, entry oscilloscope, shielded box. Goods 733.56 to 1,388.56. The oscilloscope is the surprise: the only scope in PR-001 is line 18 at CAD 1,421.21 (unverified, outside every Proto-A plan).

## T1 BOM roll-up (electrical-lead's REV-003 round, 2026-12-02; candidate parts, not final)

Source: `bom/t1-should-cost.md` and `bom/t1-should-cost.csv` (53 lines; commit afbc586, electrical-lead's REV-003a round; **per-unit figure used: CAD 267.58 at 5 units, CAD 568.35 one-off**; 47.3% verified). power-engineer or electrical-lead may still change the files; re-read before any gate pack.

| Group | One-off build (1 unit; full minimum runs charged) | Per unit, 5-unit build |
|---|---|---|
| Core (MCU, crystals, SD, debug, test points, GPIO, iButton, ESD arrays, isolation switches, slot contacts) | 43.27 | 39.23 |
| RF (Sub-GHz, NFC, 125 kHz, IR, antenna flex, ferrite, interlock, switched u.FL) | 79.22 | 38.82 |
| Power (charger, gauge, regulators, eFuse, boost, USB-C, cell, comparator, VBUS TVS, RTC LDO) | 83.35 | 76.22 |
| UI (display, buttons, LEDs, motor, speaker, passives allowance) | 42.60 | 42.20 |
| Mechanical (filament, acrylic, inserts, screws, foam, 3 chip tags) | 11.38 | 9.40 |
| PCB and PCBA (JLCPCB) | 308.53 | 61.71 |
| **Total** | **568.35** | **267.58** |

REV-003a round (afbc586): +CAD 28.46 one-off and +CAD 22.93 per unit against 539.89 and 244.65: the cell moves from the CAD 16.26 placeholder to CAD 38.79 (Farnell: US$ 27.189 at the 5+ tier x 1.4265; +22.53) and a 3V3_ISO load switch with a slot-detect sense (line 53, +0.40) re-powers the isolation switches (R3a-F01). Core group +0.40 per unit (39.23), power group +22.53 (76.22); the other groups are unchanged. Sum check (Python): 39.23 + 38.82 + 76.22 + 42.20 + 9.40 + 61.71 = 267.58; one-off 43.27 + 79.22 + 83.35 + 42.60 + 11.38 + 308.53 = 568.35.

Earlier change, from the first roll-up (WP-019: 487.32 one-off, 218.19 per unit): **+52.57 one-off, +26.46 per unit.** Per the BOM file: MCU repriced to the Digi-Key.ca table +6.83, assembly +6.14 (23 extended part types), isolation switches +2.70, ferrite +1.39, and new ADR lines (charge-window comparator, switched u.FL, slot contact block, VBUS TVS, interlock sense, fifth load switch, iButton interface, RTC LDO, OR gate). Only CAD 9.53 of the 26.46 comes from prices read or recomputed from sources.

- **Above the T1 range and over REQ-010's trigger:** CAD 267.58 is **CAD 47.58 over** the CAD 220 top of requirements section 9.1 and **CAD 3.58 over REQ-010's CAD 264 trigger** on point values (it was 19.35 under at 244.65). The BOM file and ADR-0019 (Proposed; decided with O-13) record the overrun and recommend keeping the range and the trigger and deciding again at 80% verified. With a CPC cell (GBP 12.15 at 3+, rate 1.80 to 1.90 an ASSUMPTION, delivery to Canada unverified) the BOM file gives CAD 250.66 to 251.88 [A], which is 12.12 to 13.34 under the trigger. Shipping and duties on parts at the 15 to 25% basis: parts are 267.58 - 61.71 = 205.87 per unit, so CAD 30.88 to 51.47 per unit, CAD 298.46 to 319.05 landed (Python).
- The BOM change notes say the ADR additions are now costed; I did not re-check each against the CSV. Tools and the Navi dev kit are separate.
- 5-unit EVT build, parts and boards: 5 x 267.58 = **CAD 1,338** (was 1,223), against requirements section 9.2's 800 to 1,100 line: **CAD 238 over the top** (237.90; was 123). Shipping and duties on the 5 x 205.87 = 1,029.35 of parts: CAD 154 to 257.
- Verified share of value: 47.3% (CAD 126.53 of 267.58; was 35.9%; target 80%). ESTIMATE and ASSUMPTION lines are CAD 141.05 of 267.58. Sensitivity in the BOM file: CAD 225.27 to 338.11 if those lines land 30% lower or 50% higher (Python re-run: 225.26 to 338.11); both the point value and the top figure exceed CAD 264. WP-025 closes the gap.
- Cost risks: STM32U585 stock is thin and its qty-1 price is now CAD 22.83 at a distributor with zero stock (R-26); the cell and the display are single source (R-04, R-03); the NFC IC is no longer a cost risk. Register: R-32 (over the trigger on point values; ADR-0019).

## Phase totals, requirements section 9.2 restated on one shipping basis (F45)

Top-down figures from requirements v1.0, with shipping added to the EVT tools (15 to 25% of 1,432 to 2,452 = 215 to 613) and to the DVT pre-compliance kit (15 to 25% of 200 to 600 = 30 to 150).

| Phase | v1.0 range | Added | Restated range (CAD) |
|---|---|---|---|
| Proto-A | 2,404 to 4,288 | none (already on this basis) | 2,404 to 4,288 |
| EVT (T1) | 2,682 to 4,802 | 215 to 613 | 2,897 to 5,415 |
| DVT (T1) | 1,180 to 3,300 | 30 to 150 | 1,210 to 3,450 |
| **Proto-A through T1 DVT** | 6,266 to 12,390 | | **about 6,500 to 13,200** (6,511 to 13,153) |
| T2 EVT (alongside T1 DVT) | 1,700 to 3,700 | | 1,700 to 3,700 |
| **Through T2 EVT** | | | **about 8,200 to 16,900** |

Program-manager's bottom-up forecast on **Plan B-T0** (Proto-A from PR-001 and PR-002 Parts A to D; the bench supply, VNA and SDR stay deferred to EVT, goods 643.15 to 673.15, with shipping 740 to 841; Part E is a separate decision below):

| Phase | Forecast (CAD) | Basis |
|---|---|---|
| Proto-A | 1,882 to 3,485 | B-T0 above (was 1,991 to 3,603 with the B-U585I-IOT02A; Plan B 1,197 to 2,072 before A1 and the measurement route) |
| EVT (T1) | 3,911 to 6,553 | restated 2,897 to 5,415 plus 740 to 841 deferred (3,637 to 6,256), plus the BOM excess over section 9.2's line: 237.90 goods, 273.59 to 297.38 with shipping (Python; was 3,778 to 6,410 at 123 over) |
| DVT (T1) | 1,210 to 3,450 | restated |
| **Through T1 DVT** | **about 7,000 to 13,500** (7,003 to 13,488: Proto-A 1,882 to 3,485 + EVT 3,911 to 6,553 + DVT 1,210 to 3,450; was 6,870 to 13,345 before the BOM moved to 267.58) | up from about 6,000 to 11,800: the measurement route (Part D, 750 to 1,490 landed) and the BOM rise. About two thirds of Proto-A value is still ESTIMATE |

If Matthew approves Part E in Proto-A: Proto-A rises by 775 to 1,117 landed (Part E goods 673.80 to 893.80); EVT falls by 453 to 492 (the VNA with shipping). ASSUMPTION: the EVT tool range of 1,432 to 2,452 already holds the spectrum analyser and a box, so only the VNA moves. Net program change about +283 to +664 (my arithmetic), which is mostly the box and the timing of the spectrum analyser.

## Cost roll-up per board revision

| Revision | BOM | PCB/PCBA | Shipping and duties (ESTIMATE) | Tools | Total (CAD) |
|---|---|---|---|---|---|
| Tools (PR-001) | n/a | n/a | 15 to 25% | Essential 397 to 607 goods; Recommended 1,631 to 2,501; Advanced 2,065 to 2,195 | see phases |
| Proto-A (dev kits, PR-002; Plan B-T0) | 321 to 452 goods for A and B (A1 now 39.56); Navi kit 250 to 500 placeholder; Part D 653.56 to 1,188.56 | n/a | 246 to 697 (15 to 25%) | Plan B tools 412 to 647 goods | **1,882 to 3,485** (Plan B without Part D: 1,131 to 1,999) |
| EVT (T1, 5 units) | 205.87 per unit parts x 5 = 1,029 (was 915) | 61.71 per unit x 5 = 309 (was 278) | about 154 to 257 for boards (15 to 25% of parts) | EVT tools 1,432 to 2,452 goods plus deferred 643 to 673; shipping 15 to 25% | 3,911 to 6,553 with enclosure and respin reserve (300 to 800); the unit BOM now exceeds section 9.2's 800 to 1,100 line by 238 (1,338 for 5 units) |
| DVT (T1, 5 to 10 units) | 5 x 160 to 10 x 220 | included in unit BOM | 100 to 300 | pre-compliance kit 200 to 600 | 1,210 to 3,450 |

Cell A5 rule (REV-001 F34): dev-kit cells are bought only with a datasheet and a UN 38.3 summary [A].
Chip-tag price (REQ-208, target at most CAD 2 at 10 or more [A]): ESTIMATE CAD 1 to 2.10 each from PR-002 line A8; unverified. WP-024.

PR-002 line A1 history, 2026-12-02: Nucleo-WB55RG (97.52) to the B-U585I-IOT02A (133.91, +36.39) in the REV-003 fix round; then to the radio-free **NUCLEO-U575ZI-Q (39.56, 59 in stock at Digi-Key.ca, read 2026-12-02; TrustZone per ST's STM32U575ZI page)** in the REV-003a fix round on the architect's decision (R3a-F08): -94.35 on Part A, -108.50 to -117.93 on the Proto-A forecast (B-T0). The spike in firmware architecture 4.3 needs none of the U585's extra crypto; key work that needs the hardware unique key waits for the EVT board. The B-U585I-IOT02A (133.91) is A1-alt and is not counted; if it is ever chosen, R-37's erase-under-reset step applies and Part A rises by 94.35.
