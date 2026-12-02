# Budget

- Owner: program-manager
- Currency: CAD, sales tax excluded everywhere (AS-04); US$ at 1.4265 where converted
- Last updated: 2026-12-02 (WP-004)
- Matthew has set one envelope: **Proto-A CAD 2,500** (D-03). Any purchase that would take Proto-A above it returns to him as a purchase decision. No other phase has a budget; figures for later phases are decision support only.

## Summary

| Item | Amount (CAD) |
|---|---|
| Approved | 0.00 |
| Spent | 0.00 |
| Committed (ordered, not yet paid or delivered) | 0.00 |
| Pending approval, VERIFIED lines only: PR-001 (906.67) + PR-002 (275.26) | 1,181.93 |
| Proto-A envelope (D-03) | 2,500.00 |

Pending counts only lines with a price read from a page. The rest are ESTIMATE ranges below, not quotes. Prices in PR-002 expire 2027-01-01; PR-001's were read 2026-12-01 (expire 2026-12-31).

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
| [PR-002](purchasing/PR-002-proto-a-dev-kits.md) Part A | Non-RF dev kits | PENDING | 164.60 | 248.60 to 339.60 | 0 | 0 |
| PR-002 Part B | RF dev kits (V1b, O-1, O-5) | PENDING, held | 110.66 | 130.66 to 170.66 | 0 | 0 |
| PR-002 Part C | Tethered Navi dev kit | PLACEHOLDER (WP-007) | 0 | 250 to 500 | 0 | 0 |

PR-001 note: the Advanced verified figure excludes the oscilloscope (CAD 1,421.21 on Newegg.ca, currency and seller unconfirmed). Matthew's Essential tools have only 1 of 9 lines verified (WP-024 refreshes them).

## Proto-A against the CAD 2,500 envelope

| Plan | Goods (CAD) | With 15 to 25% shipping and duties | Fits? |
|---|---|---|---|
| A: PR-001 Essential + bench supply + Logic 8-class analyser + VNA + SDR + PR-002 A, B, C | 2,119 to 3,040 | **2,437 to 3,801** | Only at the very bottom (63 spare) |
| B: Essential + low-cost analyser (15 to 40) + PR-002 A, B, C; bench supply, VNA, SDR to EVT | 1,041 to 1,657 | **1,197 to 2,072** | Yes, 428 to 1,303 spare |
| B1: Essential + PR-002 Part A only (approve now) | 646 to 947 | 742 to 1,183 | Yes |

Recommendation: Plan B, approved in steps (Part A now, Part B after V1b, O-1 and O-5, Part C after WP-007). Trigger to return to Matthew: cumulative approved plus forecast above CAD 2,250 (R-05).

Verified share of Plan B goods: 377.00 of 1,041 to 1,657 (23 to 36%). Treat the forecast as a range, not a quote.

## T1 BOM roll-up (WP-015, 2026-12-01; candidate parts, not final)

| Group | One-off build (1 unit; full minimum runs charged) | Per unit, 5-unit build |
|---|---|---|
| Core (MCU, crystals, SD, debug, test points, GPIO, iButton) | 19.45 | 19.05 |
| RF (Sub-GHz, NFC, 125 kHz, IR, antenna flex, ferrite) | 72.58 | 32.18 |
| Power (charger, gauge, regulators, USB-C, cell) | 43.74 | 43.14 |
| UI (display, buttons, LEDs, motor, speaker, passives) | 36.14 | 35.74 |
| Mechanical (filament, acrylic, inserts, screws, foam, 3 chip tags) | 11.38 | 9.40 |
| PCB and PCBA (JLCPCB) | 277.87 | 55.57 |
| **Total** | **461.15** | **195.07** |

- Inside the T1 unit BOM range of 160 to 220 [A] (requirements section 9.1) but near the top. With 15 to 25% shipping and duties on parts the 5-unit figure is about CAD 216 to 230. REQ-010 ADR trigger: CAD 264.
- 5-unit EVT build: 5 x 195.07 = CAD 975 (requirements section 9.2 range 800 to 1,100).
- Only 42.9% of value is verified (target 80%); PCB, PCBA, flex, passives, crystals, switches and mechanical (CAD 111 per unit, 57%) are ESTIMATE. WP-025 closes the gap.
- Cost risks: STM32WB55RGV6 and ST25R3916B-AQWT have zero stock at Digi-Key (R-01, R-02); the cell and the display are single source with unresolved fit (R-03, R-04).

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

Program-manager's bottom-up forecast with Plan B (Proto-A from PR-001 and PR-002; the deferred bench supply, VNA and SDR added to EVT: goods 643 to 673, with shipping 740 to 841):

| Phase | Forecast (CAD) | Basis |
|---|---|---|
| Proto-A | 1,197 to 2,072 | Plan B above |
| EVT (T1) | 3,637 to 6,256 | restated 2,897 to 5,415 plus 740 to 841 deferred |
| DVT (T1) | 1,210 to 3,450 | restated |
| **Through T1 DVT** | **about 6,000 to 11,800** | below the top-down figure because Proto-A bottom-up is lower than the 2,404 to 4,288 top-down; about two thirds of Proto-A value is still ESTIMATE |

## Cost roll-up per board revision

| Revision | BOM | PCB/PCBA | Shipping and duties (ESTIMATE) | Tools | Total (CAD) |
|---|---|---|---|---|---|
| Tools (PR-001) | n/a | n/a | 15 to 25% | Essential 397 to 607 goods; Recommended 1,631 to 2,501; Advanced 2,065 to 2,195 | see phases |
| Proto-A (dev kits, PR-002) | 379 to 510 goods for A and B; Navi kit 250 to 500 placeholder | n/a | 94 to 253 | Plan B tools 412 to 647 goods | **1,197 to 2,072** |
| EVT (T1, 5 units) | 139.50 per unit parts x 5 = 698 | 55.57 per unit x 5 = 278 | 105 to 175 for boards (WP-015) | EVT tools 1,432 to 2,452 goods plus deferred 643 to 673; shipping 15 to 25% | 3,637 to 6,256 with enclosure and respin reserve (300 to 800) |
| DVT (T1, 5 to 10 units) | 5 x 160 to 10 x 220 | included in unit BOM | 100 to 300 | pre-compliance kit 200 to 600 | 1,210 to 3,450 |

Cell A5 rule (REV-001 F34): dev-kit cells are bought only with a datasheet and a UN 38.3 summary [A].
Chip-tag price (REQ-208, target at most CAD 2 at 10 or more [A]): ESTIMATE CAD 1 to 2.10 each from PR-002 line A8; unverified. WP-024.
