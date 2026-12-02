# Sourcing report: PR-001 starter tools (checked 2026-12-01)

- Source request: docs/purchasing/PR-001-starter-tools.md (not edited)
- Currency: CAD unless a row says otherwise. Price status values follow PR-001: VERIFIED, UNVERIFIED, NOT CHECKED.
- Lookup budget: about 25 page or search calls used. Pages that failed to load are marked as such.
- KiCad symbol/footprint, LCSC/JLCPCB part numbers and Basic/Extended status: not applicable to these purchased tools (none are PCB parts). Left blank on purpose.
- Date checked for every row: 2026-12-01.

## Flags (read first)

- Line 20, RTL-SDR Blog V4: the Digi-Key.ca listing (SparkFun WRL-27543) says "no longer manufactured" (obsolete). No CAD price is shown at any quantity. Treat this pick as EOL on that listing.
- Line 2, Fluke 101: no Canadian authorised listing with a usable price was found. The only priced listing (Newegg.ca) is a third-party seller shipping from Hong Kong, with the currency unnamed and brand ambiguous. Single-source and not usable for approval.
- Line 3, POWER-Z KM003C: the only Canadian listing opened is titled "Replacement" and sold by a third-party seller, with no price shown. No genuine ChargerLAB listing with a price was verified.
- Newegg.ca product pages for the KM003C (2VH-024H-00K39), RTL-SDR V4 (2TP-005B-02X75) and tinySA Ultra (0G7-0570-004J8) returned client errors. Not verified.
- Line 5: the Kester alloy found is 63/37 but 0.79 mm (0.031 in), not the 0.5 mm in PR-001. Not a match for the pick.
- Line 7: the Hakko CHP-170 is a side cutter, not tweezers. Do not use it for line 7.
- Lines 13 to 18 and 19: not checked this run (budget). Line 18 scope price remains unconfirmed (see PR-001).

## Essential tier (lines 1 to 9)

| Line | Item (PR-001 pick) | Product / MPN | Manufacturer | Description | Package | Lifecycle | Retailer | Stock | Price 1 / 10 / 100 (CAD) | Status | Link | Pin-compatible or equivalent alternates | Checked |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Soldering iron | Pinecil v2 (carried from PR-001; not re-fetched this run) | Pine64 | USB-C powered soldering iron, needs PD source | not stated in PR-001 | not stated | handyskook.ca | not stated on page | 101.74 / not checked / not checked | VERIFIED (per PR-001 record, not re-checked) | https://handyskook.ca/products/pinecil-smart-mini-portable-soldering-iron-fast-heat-adjustable-temp-usb-c-power | none listed | 2026-12-01 (PR-001 record) |
| 2 | Multimeter | Fluke 101 | Fluke | Basic handheld DMM | handheld | not stated | Best Buy CA (product 19754572) | "Available online only"; no quantity | no price shown | UNVERIFIED | https://www.bestbuy.ca/en-ca/product/fluke-101-basic-digital-multimeter-pocket-portable-meter-equipment-industrial/19754572 | none usable (see Flags) | 2026-12-01 |
| 2 | Multimeter (alt, not usable) | Fluke 101 | Listed as Fluke; breadcrumbs say Testo | Mini DMM, brand ambiguous | not stated | not stated | Newegg.ca (p/2Z3-0026-00027), sold by Corn Electronics, ships from Hong Kong | not stated | 111.99 ("$", currency not named) / not checked / not checked | UNVERIFIED (currency unnamed; third-party) | https://www.newegg.ca/p/2Z3-0026-00027 | n/a | 2026-12-01 |
| 2 | Accessory only (not a meter) | Fluke C101 | Fluke | Hard carrying case, not the meter | case | not stated | Digi-Key.ca (p/1801721) | 0 in stock; 3 estimated 2026-12-29 | 194.71 / not checked / not checked | not applicable | https://www.digikey.ca/en/products/detail/fluke-electronics/C101/1801721 | n/a | 2026-12-01 |
| 3 | USB-C power meter | ChargerLAB POWER-Z KM003C | ChargerLAB (pick) | USB-C PD power and protocol meter | handheld | not stated | Best Buy CA (product 16971445), titled "Replacement", seller Esource Parts | "Available for delivery"; no quantity | no price shown | UNVERIFIED | https://www.bestbuy.ca/en-ca/product/replacement-chargerlab-power-z-portable-usb-pd-tester-km003c/16971445 | genuine listing needed | 2026-12-01 |
| 3 | USB-C power meter (not loaded) | POWER-Z KM003C | ChargerLAB | Newegg.ca p/2VH-024H-00K39 | n/a | n/a | Newegg.ca | page did not load (client error) | not checked | NOT VERIFIED | https://www.newegg.ca/p/2VH-024H-00K39 | n/a | 2026-12-01 |
| 4 | ESD mat kit with wrist strap | not chosen (generic kit) | n/a | Mat, strap, ground cord | kit | not checked | not checked | not checked | not checked | NOT CHECKED | candidates surfaced by search only, not opened: Digi-Key.ca SCS WSGR2 (p/1621651); Desco 16475 (p/405751); Chip Quik CQ-ESD-MAT-1X2 (p/25656538); Bertech 2059S series kits | candidates above | 2026-12-01 |
| 5 | Solder, 63/37 about 0.5 mm | Kester 24-6337-0027 (DK KE1102-ND), not 0.5 mm | Kester | Sn63Pb37 rosin-activated wire, 0.79 mm (0.031 in), 1 lb spool | 1 lb spool | Active | Digi-Key.ca | 1,503 | 166.02 / 134.141 / not shown | VERIFIED (alternate only; not a 0.5 mm match) | https://www.digikey.ca/en/products/detail/kester-solder/24-6337-0027/101926 | a 0.5 mm 63/37 part still needed | 2026-12-01 |
| 5 | Solder, lead-free SAC305 option | not checked | n/a | n/a | n/a | not checked | not checked | not checked | not checked | NOT CHECKED | n/a | n/a | 2026-12-01 |
| 6 | No-clean flux | Chip Quik SMD291 (DK SMD291-ND) | Chip Quik | No-clean, tacky flux, 10 g syringe | syringe, tube pack | Active | Digi-Key.ca | 2,617 | 25.47 / not shown / not shown | VERIFIED (qty 1 only) | https://www.digikey.ca/en/products/detail/chip-quik-inc/SMD291/355201 | SMD291NL (lead-free, DK p/1160000); not price-checked | 2026-12-01 |
| 7 | ESD-safe fine tweezers | Hakko CHP series (model not confirmed) | Hakko | Fine point tweezers; ESD not stated on listing | not stated | not stated | Canada Robotix brand page (first page only) | "In Stock" (both) | CHP 00D-SA (SKU 2557): 6.89 / n/a / n/a; CHP 7A-SA (SKU 3038): 8.19 / n/a / n/a | UNVERIFIED (ESD claim not confirmed) | https://www.canadarobotix.com/collections/all/brand_hakko | CHP 00D-SA; CHP 7A-SA (ESD not stated) | 2026-12-01 |
| 7 | Wrong item (do not use) | Hakko CHP-170 | Hakko | Side (diagonal) cutter, not tweezers | not stated | Active | Digi-Key.ca | 16,574 | 11.51 / 10.314 / not shown | not applicable | https://www.digikey.ca/en/products/detail/american-hakko-products,-inc/CHP-170/6228793 | n/a | 2026-12-01 |
| 8 | Headband or desk loupe | generic LED headband loupe | n/a | Magnifier | n/a | not checked | not checked | not checked | not checked | NOT CHECKED | n/a | n/a | 2026-12-01 |
| 9 | LiPo safety bag | Overlander LiPo Safety Charge Sack (from PR-001; not re-checked) | Overlander | Charge/storage bag, about 23 x 30 cm | bag | not stated | Pimoroni en-CA (per PR-001) | not stated | not shown / not checked / not checked | UNVERIFIED | https://shop.pimoroni.com/en-ca/products/lipo-safety-charge-sack | none checked | 2026-12-01 (PR-001 record) |
| 10 | Fume control | none (open window and fan) | n/a | n/a | n/a | n/a | n/a | n/a | 0 | n/a | n/a | Hakko FA-430 in Tier 2 | 2026-12-01 |

## Tier 2 and Tier 3 lines checked

| Line | Item | Product / MPN | Retailer | Stock | Price 1 / 10 / 100 (CAD) | Lifecycle | Status | Link | Checked |
|---|---|---|---|---|---|---|---|---|---|
| 20 | SDR receiver | RTL-SDR Blog V4 (SparkFun WRL-27543 listing) | Digi-Key.ca | not shown | not shown at any quantity | Obsolete ("no longer manufactured") | UNVERIFIED; EOL on this listing | https://www.digikey.ca/en/products/detail/sparkfun-electronics/WRL-27543/26769969 | 2026-12-01 |
| 20 | SDR receiver (alt) | RTL-SDR Blog V4 | Newegg.ca p/2TP-005B-02X75 | page did not load (client error) | not checked | not checked | NOT VERIFIED | https://www.newegg.ca/p/2TP-005B-02X75 | 2026-12-01 |
| 21 | Spectrum analyser | tinySA Ultra | Newegg.ca p/0G7-0570-004J8 | page did not load (client error) | not checked | not checked | NOT VERIFIED | https://www.newegg.ca/p/0G7-0570-004J8 | 2026-12-01 |

Not checked this run (budget spent on the essentials and the two tier-3 lines): lines 13, 14, 15, 16, 17, 18.

## Totals

- Lines in Essential tier (1 to 9) with a verified price for the PR pick: line 1 (carried from PR-001, not re-checked) and line 6 (read this run, qty 1 only).
- Essential verified subtotal: CAD 127.21 (101.74 + 25.47). This is not a complete tier total: lines 2, 3, 4, 5 (0.5 mm pick), 7, 8 and 9 still lack a verified price.
- Lines 20 and 21: no verified price.

## Notes

- Quantity 10 and 100 prices were not shown on the SMD291 or Kester pages; they are left blank, not estimated.
- Canada Robotix tweezer prices come from a brand index page (first page only); the ESD claim is not confirmed.
- No prices were estimated. Duties, shipping and tax are not included.
