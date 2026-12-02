# ADR-0004: T1 NFC front end is the ST25R3916B in the AQET package

- Status: Proposed, for the architecture gate
- Date: 2026-12-02
- Decider: Matthew at the architecture gate (G2), on chief-architect's recommendation. Prepared by electrical-lead as ADR-T1-02 (WP-019), with rf-engineer's front-end plan (WP-008)
- Reversible: until EVT schematic freeze; the PN5180 fallback is a redesign of the NFC block and its driver

## Context

One NFC front end reads tags (REQ-055 to 057, 083), emulates (REQ-056) and reads chips in the slot and by tap (REQ-200 to 202, 219; AA-4). WP-015 flagged the ST25R3916B as not recommended for new designs at Mouser, with Digi-Key stock 0 until 2028 (risk R-02). REQ-055 needs FeliCa (NFC-F) reading.

## Options considered

| Option | Pros | Cons | Cost and risk |
|---|---|---|---|
| **ST25R3916B-AQET, UFQFPN32 5 x 5 mm (chosen)** | Active on ST's page; the NRND flag belongs to the AQWT wettable-flank package, not the silicon; Digi-Key.ca 1,213 in stock (CAD 10.04 qty 1) and LCSC 723; NFC-A/B/F/V reader, NFC-A and F card emulation, low-power card detection, SPI to 10 Mbit/s | No side solder fillets (not wettable-flank): inspect by X-ray or accept; full datasheet not opened (product-page facts) | Two distributors in stock |
| ST25R3916B-BWLT (WLCSP36) | Active | Not for a first-time builder's assembly | Assembly risk |
| ST25R3916-AQET (non-B) | Active | Register and feature differences from the B variant not checked | Same driver family assumed |
| NXP PN5180 (HVQFN40, 6 x 6 mm) | True second silicon source; ISO 14443, FeliCa-class, ISO 15693, Type A emulation | Different driver, larger package; stock and lifecycle not checked | Redesign fallback |
| ST25R3918 | Sibling in production | Its datasheet excerpt lists no NFC-F reader, so REQ-055 fails | Not a substitute |

## Decision

Use the ST25R3916B-AQET. Never use AQWT part numbers on the BOM or in sourcing requests. The PN5180 is the silicon fallback if ST supply fails.

## Consequences

- R-02 closes for the silicon; the purchase stays under REQ-404 (check V1b and Matthew's sign-off), and over-the-air use under REQ-417.
- pcb-layout-engineer notes the non-wettable package for inspection.
- The X-NUCLEO-NFC08A1 (same IC, PR-002 line B1) proves the driver and the conducted chain in Proto-A. Antenna tuning with a VNA needs WP-014's interim ruling A accepted (O-14), and chip-slot reads in the shielded box need ruling B (WP-014 §13, rf-plan §12.4); until REQ-417 is met nothing is used over the air.
- firmware-engineer reads the ST25R3916B datasheet for SPI mode, IRQ polarity and wake-up current before the driver is written; the vendor library (RFAL) licence is unread (firmware third-party.md §2).

## Sources

`docs/hardware/part-selection-t1.md` §4 and §10 (ADR-T1-02), citing https://www.st.com/en/nfc/st25r3916b.html, https://www.st.com/en/nfc/st25r3916.html, the Digi-Key.ca and LCSC listings and the PN5180 datasheet (https://www.nxp.com/docs/en/data-sheet/PN5180A0XX_C3_C4.pdf, Sec 2, 3, 11.4.1), opened 2026-12-02; `docs/hardware/rf-plan.md` §4.1. Not re-opened for this ADR.

## Revisions

- 2026-12-02, revision 2 (WP-018 r2; REV-003 R3-F05, F17): the Proto-A use of the NFC dev board brought in line with WP-014's rulings on VNA stimulus and shielded-box reads; reversibility stated. Decision unchanged.
