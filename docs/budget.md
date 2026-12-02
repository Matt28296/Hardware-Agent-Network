# Budget

- Owner: program-manager
- Currency: CAD, sales tax excluded everywhere (AS-04); US$ at 1.4265 where converted
- Last updated: 2026-12-02 (WP-004; T1 BOM change after WP-018, FU-07)
- Matthew has set one envelope: **Proto-A CAD 2,500** (D-03). Any purchase that would take Proto-A above it returns to him as a purchase decision. No other phase has a budget; figures for later phases are decision support only.

## Summary

| Item | Amount (CAD) |
|---|---|
| Approved | 0.00 |
| Spent | 0.00 |
| Committed (ordered, not yet paid or delivered) | 0.00 |
| Pending approval, VERIFIED lines only: PR-001 (906.67) + PR-002 (275.26) | 1,181.93 |
| Proto-A envelope (D-03) | 2,500.00 |
| T1 unit BOM, 5-unit build (`bom/t1-should-cost.md`, 44 lines; decision support, not a commitment) | 218.19 per unit; 487.32 one-off |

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

## T1 BOM roll-up (WP-015 as updated by WP-019, 2026-12-02; candidate parts, not final)

Source: `bom/t1-should-cost.md` and `bom/t1-should-cost.csv` (44 lines; CSV sums checked by the architect in architecture §12.3).

| Group | One-off build (1 unit; full minimum runs charged) | Per unit, 5-unit build |
|---|---|---|
| Core (MCU, crystals, SD, debug, test points, GPIO, iButton, ESD arrays) | 29.20 | 26.80 |
| RF (Sub-GHz, NFC, 125 kHz, IR, antenna flex, ferrite) | 75.33 | 34.93 |
| Power (charger, gauge, regulators, eFuse, boost, USB-C, cell) | 51.24 | 49.59 |
| UI (display, buttons, LEDs, motor, speaker, passives allowance) | 42.30 | 41.90 |
| Mechanical (filament, acrylic, inserts, screws, foam, 3 chip tags) | 11.38 | 9.40 |
| PCB and PCBA (JLCPCB) | 277.87 | 55.57 |
| **Total** | **487.32** | **218.19** |

Change from the first roll-up (WP-015: 461.15 one-off, 195.07 per unit): **+26.17 one-off, +23.12 per unit.** Drivers: MCU STM32WB55 to STM32U585 +3.95, display to the Orient panel +6.16, ESD arrays +4.40, load switches +1.80, eFuse +1.90, boost +1.40, NFC +0.75, 125 kHz EM4095 +1.10, reverse FET +0.45, gating switches +0.90, crystal -0.60 (per the BOM file).

- Inside the T1 unit BOM range of 160 to 220 [A] (requirements section 9.1) but **CAD 1.81 below the top**. REQ-010's ADR trigger is CAD 264 (unit BOM excludes shipping). Shipping and duties on parts at the 15 to 25% basis: the BOM file states about CAD 245 to 265; my arithmetic on parts only (162.62 per unit) gives about 243 to 259. Either way the figures with shipping are not the REQ-010 test, but they are what a unit costs Matthew.
- Not yet costed: additions from the architecture (transmit-enable OR gate and interlock sense lines, hardware charge-window comparator, VBUS ESD clamp, 3-pin battery connector, slot contacts). Any net addition above CAD 1.81 takes the nominal figure over 220 (R-32).
- 5-unit EVT build, parts and boards: 5 x 218.19 = **CAD 1,091** (was 975), against requirements section 9.2's 800 to 1,100 line: CAD 9 under the top. Shipping and duties on the 5 x 162.62 = 813 of parts: about 122 to 203 (was 105 to 175).
- Verified share of value fell to **28.5%** (WP-015: 42.9%; target 80%). The MCU (16.00) moved from a verified EUR price to an ESTIMATE and about CAD 11.7 of new power lines have no price. ESTIMATE and ASSUMPTION lines are CAD 155.98 of 218.19. Sensitivity: CAD 171 to 296 if those lines land 30% lower or 50% higher; the top figure crosses CAD 264. WP-025 closes the gap.
- Cost risks: STM32U585 stock is thin (R-26); the cell and the display are single source (R-04, R-03); the NFC IC is no longer a cost risk (AQET Active, CAD 10.04 verified, R-02 closed). Register: R-32.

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
| EVT (T1, 5 units) | 162.62 per unit parts x 5 = 813 (was 698) | 55.57 per unit x 5 = 278 | about 122 to 203 for boards (15 to 25% of parts) | EVT tools 1,432 to 2,452 goods plus deferred 643 to 673; shipping 15 to 25% | 3,637 to 6,256 with enclosure and respin reserve (300 to 800); the top-down range is unchanged because the BOM rise is CAD 116 and 1,091 stays inside section 9.2 |
| DVT (T1, 5 to 10 units) | 5 x 160 to 10 x 220 | included in unit BOM | 100 to 300 | pre-compliance kit 200 to 600 | 1,210 to 3,450 |

Cell A5 rule (REV-001 F34): dev-kit cells are bought only with a datasheet and a UN 38.3 summary [A].
Chip-tag price (REQ-208, target at most CAD 2 at 10 or more [A]): ESTIMATE CAD 1 to 2.10 each from PR-002 line A8; unverified. WP-024.

PR-002 line A1 is to change from the Nucleo-WB55 to a U5 kit (architecture section 11, FU-07). PR-002 is not edited in this update, so the PR-002 figures above are unchanged until it is; re-total Part A and Plan B when it is.
