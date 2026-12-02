# PR-001: Starter tools

- Status: **PENDING** (not approved; no order placed)
- Requested by: program-manager (WP-003), for Matthew
- Date prepared: 2026-12-01 (all "checked" dates below are this date)
- Currency: CAD. Retailers listed ship to Canada. Duties/shipping/tax not included unless stated.
- Why now: Matthew owns no gear. Proto-A bring-up (dev kits) cannot start safely without Essential. Recommended is needed before EVT boards (about Phase 4). Advanced is needed for RF and power validation (about Phases 4-5), so it can wait.

## Price status (read first)
Only a few prices could be verified in this session's lookup budget. Status codes:
- **VERIFIED**: price read from the retailer page on 2026-12-01.
- **UNVERIFIED**: product page found, but price was not shown or readable. Not usable for approval.
- **NOT CHECKED**: no lookup done. Part pick is from general knowledge (ASSUMPTION), no link.
- **ESTIMATE**: planning range only, not a quote. Never counts toward a total labelled VERIFIED.

Per the 30-day rule, nothing here may be approved or ordered until every line in the chosen tier is VERIFIED (ask sourcing-scout to refresh). Estimate ranges exist only so Matthew can pick a price point.

## Tier 1: Essential (start Proto-A safely)

| # | Item | Used for | Product pick | Price (CAD) | Status | Retailer / checked |
|---|---|---|---|---|---|---|
| 1 | Soldering iron | Header and wire soldering on dev kits (Proto-A) | Pine64 Pinecil v2 (USB-C powered; needs a USB-C PD supply, ASSUMPTION: 12-20 V PD charger, not in this list) | 101.74 | VERIFIED | [handyskook.ca](https://handyskook.ca/products/pinecil-smart-mini-portable-soldering-iron-fast-heat-adjustable-temp-usb-c-power), 2026-12-01 (stock not stated on page) |
| 2 | Multimeter | Continuity, rail voltage, short checks, every phase | Fluke 101 | est. 80-120 | UNVERIFIED | [bestbuy.ca](https://www.bestbuy.ca/en-ca/product/fluke-101-basic-digital-multimeter-pocket-portable-meter-equipment-industrial/19754572), 2026-12-01: price and seller not shown on page |
| 3 | USB-C power meter | Measure dev-kit current and PD negotiation; power budget | ChargerLAB POWER-Z KM003C | est. 90-130 | NOT CHECKED | none |
| 4 | ESD mat + wrist strap | Protect ICs, radios, M.2 and SBC boards | Generic ESD mat kit with strap and ground cord (pick at purchase) | est. 30-60 | NOT CHECKED | none |
| 5 | Solder | Through-hole and SMD | Kester 63/37 rosin-core, 0.5 mm (lead-bearing; Matthew to confirm leaded vs lead-free preference) | est. 25-40 | NOT CHECKED | none |
| 6 | Flux | Fixes and rework | Chip Quik SMD291 no-clean flux syringe | est. 15-30 | NOT CHECKED | none |
| 7 | Tweezers | Handling small parts | ESD-safe fine-point tweezers (Hakko CHP series, model to confirm) | est. 15-40 | NOT CHECKED | none |
| 8 | Magnification | Inspect joints on dev-kit headers and modules | LED headband loupe (generic) | est. 30-60 | NOT CHECKED | none |
| 9 | Lithium safety bag | Any LiPo charging, storage and bring-up (charter rule) | Overlander LiPo Safety Charge Sack, about 23 x 30 cm | est. 10-25 | UNVERIFIED | [pimoroni.com (en-ca)](https://shop.pimoroni.com/en-ca/products/lipo-safety-charge-sack), 2026-12-01: ships to Canada, tracked, duties not included; price not shown |
| 10 | Fume control | Solder fumes | No purchase now: work with an open window and a fan pulling air away. Hakko FA-430 is in Tier 2. | 0 | n/a | n/a |

Tier 1 total:
- VERIFIED: **CAD 101.74** (1 of 9 purchasable lines).
- Full tier, ESTIMATE only: about CAD 397-607 (101.74 plus estimated lines). Not a quote.

## Tier 2: Recommended (EVT boards, SMD work)

| # | Item | Used for | Product pick | Price (CAD) | Status | Retailer / checked |
|---|---|---|---|---|---|---|
| 11 | Soldering station | Temperature-controlled SMD soldering and rework | Hakko FX-888DX (Digi-Key part FX888DX-010BY) | 211.78 (189.90 at Solarbotics) | VERIFIED | [digikey.ca](https://www.digikey.ca/en/products/detail/american-hakko-products-inc/FX888DX-010BY/24390014): 211.78, 624 in stock, 2026-12-01. Cheaper: [Solarbotics FX-888D](https://www.solarbotics.com/product/44162/) 189.90, backorder, 2026-12-01. Used 211.78 in total. |
| 12 | Bench power supply (current-limited) | First power-up of every EVT board; battery and charger bring-up | Korad KA3005PE+ (0-30 V, 0-5 A, 150 W) | 199.35 | VERIFIED | [digikey.ca](https://www.digikey.ca/en/products/detail/sra-soldering-products/KA3005PE/21293129), 2026-12-01. **0 in stock; 1 unit expected 2027-01-18; page shows 17-week lead time.** Schedule risk. |
| 13 | Logic analyser | Debug SPI, I2C, UART, GPIO between MCU, radios and NFC | Saleae Logic 8 | est. 450-750 | UNVERIFIED | [saleae.com](https://www.saleae.com/products/logic-8), 2026-12-01: CAD selectable at checkout, price not shown; ships from Texas |
| 14 | Fume extraction | Protect lungs during longer SMD sessions | Hakko FA-430 | est. 250-400 | NOT CHECKED | none |
| 15 | Hot-air rework | Remove and place QFN/BGA and modules | Quick 861DW | est. 250-400 | NOT CHECKED | none |
| 16 | Stereo microscope | Inspect fine-pitch SMD, find bridges | AmScope SE400-Z (model to confirm) | est. 250-500 | NOT CHECKED | none |
| 17 | Solder wick, IPA, Kapton tape | Cleanup and masking | Generic consumables | est. 20-40 | NOT CHECKED | none |

Tier 2 total:
- VERIFIED: **CAD 411.13** (211.78 + 199.35; 2 of 7 lines).
- Full tier, ESTIMATE only: about CAD 1,631-2,501. Not a quote. The logic analyser is the largest swing; a lower-cost analyser can be offered if Matthew wants a lower price point.

## Tier 3: Advanced (RF and power validation)

| # | Item | Used for | Product pick | Price (CAD) | Status | Retailer / checked |
|---|---|---|---|---|---|---|
| 18 | Oscilloscope | Rail ripple, switching nodes, charger and boost validation (DVT) | Siglent SDS1104X-E (100 MHz, 4 ch) | 1,421.21 | UNVERIFIED currency/seller | [newegg.ca](https://www.newegg.ca/p/2A7-00YA-00009), 2026-12-01: page shows "$" without naming currency, third-party seller (Mystery Gate), ships from China. Digi-Key.ca lists it as no longer available. Excluded from VERIFIED total. |
| 19 | Handheld VNA | Antenna match and filter tuning (Sub-GHz, NFC, Wi-Fi/BT bands) | Seeed SKU 113991034, 50 kHz-3 GHz handheld VNA (identity as NanoVNA-type not confirmed) | 393.80 | VERIFIED | [digikey.ca](https://www.digikey.ca/en/products/detail/seeed-technology-co-ltd/113991034/15976342), 246 in stock, 2026-12-01 |
| 20 | SDR receiver | Check what the device actually transmits (RX only) | RTL-SDR Blog V4 | est. 50-80 | UNVERIFIED | SparkFun listing on Digi-Key.ca is marked obsolete with no price (2026-12-01). Alternative: rtl-sdr.com shop (USD; not checked). |
| 21 | Spectrum analyser | Transmit-power and harmonic pre-checks for ISED/FCC | tinySA Ultra | est. 200-300 | NOT CHECKED | none |

Tier 3 total:
- VERIFIED: **CAD 393.80** (1 of 4 lines).
- With the unconfirmed scope price: CAD 1,815.01 (not verified).
- Full tier, ESTIMATE only: about CAD 2,065-2,195 (the 1,815.01 plus estimated SDR and spectrum analyser). Not a quote.

## Summary

| Tier | VERIFIED subtotal (CAD) | Lines still without a verified price | Full-tier ESTIMATE (CAD) |
|---|---|---|---|
| Essential | 101.74 | 8 | 397-607 |
| Recommended | 411.13 | 5 | 1,631-2,501 |
| Advanced | 393.80 | 3 (scope price unconfirmed) | 2,065-2,195 |
| All | 906.67 | 16 | about 4,100-5,300 |

## Risks and notes
- The KA3005PE+ is out of stock until about 2027-01-18; not needed before first custom board power-up.
- Pinecil needs a PD source; confirm Matthew has one, else add a charger (not listed).
- Radio testing tools (SDR, spectrum analyser) are for measuring Matthew's own device; use within ISED/FCC rules.
- Customs and shipping: Pimoroni (UK) and Saleae (US) will add duties/shipping; Canadian stock (Digi-Key.ca, Solarbotics) preferred.

## Approval
Matthew's decision: PENDING. Suggested: approve Tier 1 only after prices are verified, defer Tier 2 and 3 to the EVT gate.
