# PR-002: Proto-A dev kits and modules for T1

- Status: **PENDING** (not approved; nothing ordered)
- Requested by: program-manager (WP-004), for Matthew. Date prepared: 2026-12-02. Every "checked" date below is 2026-12-02.
- **Revised 2026-12-02 (REV-003 fix round, R3-F10 and R3-F05):** line A1 is now an STM32U5 kit (the Nucleo-WB55RG is gone); new Part D (Tier 0 measurement route) and Part E (Tier 1, VNA moved into Proto-A) follow rf-plan 12.4 and WP-014 section 13. Still PENDING; nothing ordered. The earlier Plan A and Plan B figures in this file are restated below.
- **Revised 2026-12-02 (REV-003a fix round, R3a-F08; architect's decision):** line A1 is now the **NUCLEO-U575ZI-Q** (CAD 39.56, VERIFIED at Digi-Key.ca on 2026-12-02; no radio; TrustZone per ST's [STM32U575ZI page](https://www.st.com/en/microcontrollers-microprocessors/stm32u575zi.html)). The earlier assumption that the U575 lacks TrustZone was wrong. The B-U585I-IOT02A (133.91) stays as A1-alt. Part A falls by CAD 94.35 to **190.64 to 281.64**; every plan below is restated. Still PENDING; nothing ordered.
- Currency: CAD, tax excluded. Shipping and duties are shown separately as an ESTIMATE of 15 to 25% of goods (one basis for all lines, REV-002 F45). Digi-Key.ca showed free shipping on orders of CAD 100 or more and CAD 15 below that (read 2026-12-02 on the X-NUCLEO-NFC08A1 page), so a single Digi-Key.ca order should cost less than the estimate.
- **Prices expire 2027-01-01** (30-day rule). Refresh with sourcing-scout (WP-024) if approval comes later, and before ordering any ESTIMATE line.
- Why now: Phase 3 (Proto-A) proves each T1 subsystem on dev kits before the first custom board (EVT). It cannot start without a board to run firmware on (Nucleo), a display, and a charger and fuel gauge. The design review at G2 (about 2026-12-23) uses Proto-A evidence for the display, charger and gauge choices.

## Price status codes
- **VERIFIED**: read on 2026-12-02 from a product page I opened (price, currency and stock quoted from that page).
- **ESTIMATE**: planning range only. No page read, or the page gave no usable price. Not counted as verified.
- **ASSUMPTION**: a fact not confirmed from a datasheet or page opened today.

## How PR-002 is split

Approve any part on its own. RF lines are separate because REQ-404 needs check V1b and Matthew's sign-off, and over-the-air use is further gated by REQ-417.

| Part | Content | Goods (CAD) | Verified within | Gate before ordering |
|---|---|---|---|---|
| A | Non-RF dev kits: MCU board (STM32U5 kit), display, charger, fuel gauge, cells, IR, iButton, tags, breadboard parts | 190.64 to 281.64 | 106.64 | WP-024 refresh of ESTIMATE lines; cells need datasheet and UN 38.3 summary; A1 is settled (architect, R3a-F08); electrical-lead confirms the Arduino header fit for B1 |
| B | RF dev kits: NFC reader board, 125 kHz reader, Sub-GHz module | 130.66 to 170.66 | 110.66 | **V1b logged on the day of approval (WP-014); O-1 accepted; Matthew's sign-off under REQ-404**; O-5 decided |
| C | Tethered Navi dev kit (Q2) | 250 to 500, **placeholder** | 0 | WP-007 report; priced from opened pages then; not approvable now |
| D | Tier 0 measurement route: LCR meter, certified reader, coil coupons and ferrite, dummy loads, entry oscilloscope | 653.56 to 1,188.56 | 238.56 | A0 acknowledged in writing (WP-014); the reader's FCC ID and IC number confirmed; **V1b on the day (the reader is 125 kHz and 13.56 MHz hardware, REQ-404) and Matthew's sign-off** |
| E | Tier 1 route: VNA (PR-001 line 19, moved here), shielded box with pads and terminations, spectrum analyser | 673.80 to 893.80 | 393.80 | **Ruling A accepted by Matthew and conditions VN-1 to VN-8 met (WP-014 section 13); V1b on the day**. Not approvable now |
| A + B + C | Dev kits and the Navi placeholder | 571.30 to 952.30 | 217.30 | |
| A + B + C with shipping and duties (15 to 25%) | | 657.00 to 1,190.38 | | |
| A to E | everything in this PR | 1,898.66 to 3,034.66 | 849.66 (VNA listed once) | |
| A to E with shipping and duties | | 2,183.46 to 3,793.33 | | |

## Part A: non-RF

Spare rule (charter): at least one spare of every IC and 20% on passives. Dev boards are bought as single units except the cheap ones; spare boards are listed under "Not requested" for Matthew to decide.

| # | Item and pick | Qty | Unit (CAD) | Line (CAD) | Status | Source, stock, checked | Why it is needed | Proves |
|---|---|---|---|---|---|---|---|---|
| A1 | **STMicroelectronics NUCLEO-U575ZI-Q** (STM32U575ZIT6Q; no radio; STM32U5 line, TrustZone) | 1 | 39.56 | 39.56 | VERIFIED | [digikey.ca (fr)](https://www.digikey.ca/fr/products/detail/stmicroelectronics/NUCLEO-U575ZI-Q/15218436): CAD 39.56 at qty 1, 59 in stock, read 2026-12-02. [st.com STM32U575ZI](https://www.st.com/en/microcontrollers-microprocessors/stm32u575zi.html), opened by the architect's check and the REV-003a board 2026-12-02: "Arm Cortex-M33 MCU with TrustZone". [st.com board page](https://www.st.com/en/evaluation-tools/nucleo-u575zi-q.html), opened 2026-12-02: integrated ST-LINK debugger, Arduino Uno V3 connector (extended as ST Zio on some variants), ST morpho headers, wired Ethernet only, no radio or wireless module listed; the board page does not mention TrustZone itself | Runs the MCU-domain firmware, the ADR-0008 spike (R-36) and the UI. **The spike (firmware architecture 4.3: a secure image owning one GPIO and one SPI, a non-secure Zephyr image that faults on them, USB CDC with a FAT card, flash write to the staging slot) needs none of the U585's extra crypto (AES, PKA, SAES).** The key work that needs the hardware unique key waits for the EVT board (R-36). No radio, so R-37 does not apply. ASSUMPTIONS for electrical-lead and firmware-engineer to confirm before ordering: the exact ST-LINK variant, the Arduino header pinout fit for B1, a user USB port for CDC, and whether a microSD socket is on the board (if not, an SD breakout from the A9 lot) | REQ-004, 005, 253, 550; ADR-0008 spike (steps 1 to 4) |
| A1-alt | STMicroelectronics B-U585I-IOT02A discovery kit (STM32U585AII6Q, ST-LINK V3E on board; MXCHIP Wi-Fi 802.11 b/g/n and a Bluetooth LE module on the board) | 1 | 133.91 | 133.91 | VERIFIED | [digikey.ca](https://www.digikey.ca/en/products/detail/stmicroelectronics/B-U585I-IOT02A/15218435): CAD 133.91 at qty 1, 441 in stock, Active, lead time shown 99 weeks (stock is what counts); read 2026-12-02. Board facts from [st.com](https://www.st.com/en/evaluation-tools/b-u585i-iot02a.html), opened 2026-12-02. The page states no certification for the radios | Only if firmware-engineer finds the spike needs U585-only hardware (AES, PKA, SAES or the hardware unique key), or Matthew wants the exact T1 MCU part on the bench. **If it is ever chosen (R-37): mass-erase the kit under reset over ST-LINK before its first free run, so no factory demo can start the radios; load no radio stack; keep both modules unpowered or held in reset.** **Not counted in any total below** (+94.35 on Part A if swapped in) | as A1, plus the U585's crypto and hardware-unique-key work |
| A2 | Adafruit 5580, MAX17048 fuel gauge breakout | 2 (1 spare) | 8.91 | 17.82 | VERIFIED | [digikey.ca](https://www.digikey.ca/en/products/detail/adafruit-industries-llc/5580/16719287): 406 in stock, Active, 2026-12-02 | WP-015 picks the MAX17048; proves the gauge on a real cell and the I2C bus | REQ-306 (accuracy ±5% [A]) |
| A3 | Adafruit 4410, USB-C LiPo charger breakout | 2 (1 spare) | 8.84 | 17.68 | VERIFIED | [digikey.ca](https://www.digikey.ca/en/products/detail/adafruit-industries-llc/4410/10673110): 3,176 in stock, Active, 2026-12-02 | Charges the dev cells from USB-C at 5 V. ASSUMPTION: no thermistor input and no I2C control (datasheet not opened), so it does **not** prove the charge-temperature limit; that waits for the EVT charger (BQ25896 in WP-015, to be confirmed by WP-005) | REQ-302, 304 (partial). Not REQ-301, 314 to 317 |
| A4 | Adafruit 4311, 2.0 in IPS TFT, 320 x 240, ST7789 | 1 | 31.58 | 31.58 | VERIFIED | [digikey.ca](https://www.digikey.ca/en/products/detail/adafruit-industries-llc/4311/10313914): 351 in stock, 2026-12-02 | Proves SPI display drive, 20 fps Navi animation and the UI with the same ST7789 controller family while the T1 panel (single source, R-03) is open | REQ-250, 253 |
| A5 | LiPo cell, 3.7 V, about 1,200 mAh, with protection circuit and JST-PH lead (PiShop 603450 PCM, 6 x 34 x 50 mm) | 2 (1 spare) | 11.95 | 23.90 to 50 | ESTIMATE | [pishop.ca](https://www.pishop.ca/product/lithium-ion-polymer-battery-3-7v-1200mah-603450): CAD 11.95 read, but **out of stock** and the page gives no UN 38.3 or other certificate, so the price is not usable for approval. Range assumes a substitute | Powers the charger and gauge tests; no custom cell exists yet (R-04) | REQ-305, 306, 301 (protection circuit only) |
| A6 | IR parts: 38 kHz receiver module, 2 IR LEDs, driver transistor, resistors | 1 set (extras) | n/a | 8 to 15 | ESTIMATE | none opened | Proves capture and replay with an MCU timer | REQ-063, 064 |
| A7 | iButton: reader contact probe and 3 blank or test keys of the DS199x family | 1 set | n/a | 10 to 25 | ESTIMATE | none opened | Proves the 1-Wire read; blank types are WP-011's list, so confirm before buying | REQ-067 |
| A8 | NTAG215 stickers or cards for ordinary chips | 12 (10 + 20%) | n/a | 12 to 25 | ESTIMATE | search only; [gototags.com](https://store.gototags.com/nfc-sticker-ntag215-25-mm-circle/) found, page not opened | Chip prototypes and tap tests (passive tags are not RF hardware under REQ-404). Also tests REQ-208's price target of at most CAD 2 a tag at 10 or more [A] | REQ-208, 201 (with B1) |
| A9 | Breadboards, jumper wires, pin headers, USB-C cables, microSD card | lot | n/a | 30 to 60 | ESTIMATE | none opened | Wiring the dev kits together | REQ-070 (header outputs, early check) |
| | **Part A total** (A1 = NUCLEO-U575ZI-Q; A1-alt excluded) | | | **190.64 to 281.64** (was 284.99 to 375.99 with the B-U585I-IOT02A at 133.91; change -94.35; was 248.60 to 339.60 with the Nucleo-WB55RG) | 106.64 verified | | | |

Cell rule (REV-001 F34): do not order A5 until the cell's datasheet and a UN 38.3 test summary [A] are in hand, and store it part-charged in the Overlander sack (PR-001 line 9). If no cell with those documents is found, hold A5; A2 and A3 can still be tested from a bench supply.

## Part B: RF dev kits (hold: V1b, O-1, O-5)

Every Part B line is "Sub-GHz, NFC 13.56 MHz or 125 kHz radio hardware", so REQ-404 applies: check V1b logged on the day of approval, and Matthew signs off. **V1b log: not done (blank until compliance-engineer records it).** REQ-417 and AS-09: treat all three as uncertified unless a grant for Canada is shown. They are conducted only, into a load or attenuator in a shielded enclosure, until compliance-engineer records the legal basis (routes R2, R3 or R4 in WP-014). Reading a tag means emitting a field, so B1 and B2 cannot read a tag over the air until then (REV-002 F47). Buying them does not release over-the-air use.

| # | Item and pick | Qty | Unit (CAD) | Line (CAD) | Status | Source, stock, checked | Why it is needed | Proves |
|---|---|---|---|---|---|---|---|---|
| B1 | STMicroelectronics X-NUCLEO-NFC08A1 (ST25R3916B reader board, Arduino UNO R3 connector, 47 x 34 mm PCB antenna) | 1 | 56.79 | 56.79 | VERIFIED | [digikey.ca (fr)](https://www.digikey.ca/fr/products/detail/stmicroelectronics/X-NUCLEO-NFC08A1/16962233): 373 in stock; price shown as 56,79 $ CAD, 2026-12-02. Board facts from [st.com](https://www.st.com/en/evaluation-tools/x-nucleo-nfc08a1.html): Active; reader modes ISO 14443 A and B, ISO 15693, FeliCa, Type 1 to 5 tags; "FCC certified", **no ISED or CE statement found** | Same NFC IC as T1 (WP-015), so antenna tuning, tap detection and chip-slot coupling (AA-4) can be tried while the IC's own stock is zero (R-02). ASSUMPTION: fits the Nucleo-WB55RG's Arduino headers and 3.3 V logic (electrical-lead to confirm) | REQ-055, 057, 058, 201, 202 (over the air only after REQ-417) |
| B2 | SparkFun RFID Reader Module 125 kHz (ID-12LA, 11827) plus ID-12LA breakout board (13030) | 1 + 1 | 48.26 + 5.61 | 53.87 | VERIFIED | [digikey.ca 11827](https://www.digikey.ca/en/products/detail/sparkfun-electronics/11827/7364971): 375 in stock, Active, 12-week lead listed for restock. [digikey.ca 13030](https://www.digikey.ca/en/products/detail/sparkfun-electronics/13030/7364974): **2 in stock**, 12-week lead, 2026-12-02 | Proves reading an EM4100-type tag with a ready-made module. It is a closed reader (ASSUMPTION: read only, no emulation or writing, datasheet not opened), so it does **not** prove T1's front end (discrete or EM4095, WP-008). **Lowest priority in this PR; can be dropped and 125 kHz proved at EVT** | REQ-060 (read only); REQ-058 range idea |
| B3 | CC1101 Sub-GHz module, 915 MHz band (candidate: RadioControlli RC-CC1101-SPI-SMT-915, DK UK listing; a 433 MHz variant exists) | 2 (1 spare) | n/a | 20 to 60 | ESTIMATE | [digikey.co.uk](https://www.digikey.co.uk/en/products/detail/radiocontrolli/RC-CC1101-SPI-SMT-915/16634430): 192 in stock, Active, GBP only, **price not read**, flat shipping GBP 18.68, antenna not included, surface mount; the .ca page says it is unavailable in CAD. No certification statement found | WP-015's Sub-GHz IC is the CC1101 (stock 33,288 at Digi-Key, low supply risk). A module proves SPI drive, band filters and receive-only scans (REQ-050 to 052). Lower-cost: the Waveshare CC1101 board is US$5.99, 433 MHz only and marked discontinued, so not recommended. WP-024 to pick a module with a through-hole or breakout form and confirm price | REQ-050, 052 (receive and analyse); transmit features stay barred until REQ-417 |
| | **Part B total** | | | **130.66 to 170.66** | 110.66 verified | | | |

Receive-only RF test gear (RTL-SDR, tinySA) and the VNA were not in this PR before the REV-003 round. REV-002 F42 asks whether REQ-404 covers them; the architect has not ruled, so they stay treated as REQ-404 items. The VNA and tinySA now sit in Part E; the RTL-SDR stays in PR-001 and in Plan A only.

## Part C: tethered Navi dev kit (placeholder; not approvable)

| # | Item | Range (CAD) | Status | Depends on |
|---|---|---|---|---|
| C1 | Linux dev kit with an 8 GB NPU-equipped board, storage, cooling, power supply, microphones and a speaker, tethered to T1 over USB (Q2, REQ-514) | **250 to 500 (goods)** | ESTIMATE placeholder from requirements section 9.2: an 8 GB module from about CAD 164 (S5, price dated September 2025) plus carrier | embedded-linux-engineer's survey (WP-007, running). Price from opened pages when it reports. WP-006 also needs this kit |

## Part D: Tier 0 measurement route (lawful now, subject to the gates below; R3-F05)

Source: rf-plan 12.4 (Tier 0), WP-014 sections 13.2 to 13.4. Tier 0 is what can start before any ruling beyond a one-line A0 acknowledgement: an LCR meter on coils, conducted checks, and a **passive coil coupon** (no chip, no source, no battery) in the field of a **certified reader used inside its grant**. Nothing the project builds transmits. It feeds FU-03 part 1 and the X-12 decision rule (rf-plan 12.4: pickup within 3 dB [A] of the ferrite-only stack lets FU-04 plan fallback 1).

Gates before ordering: (1) compliance-engineer writes the A0 acknowledgement (is an LCR meter and an unpowered coupon in a certified reader's field outside REQ-417; WP-014 13.4 treats the LCR as ordinary instrument use, ASSUMPTION); (2) the reader's FCC ID and IC number for the exact order code are confirmed (D2); (3) V1b logged on the day (the reader is 125 kHz and 13.56 MHz radio hardware, REQ-404); (4) Matthew signs off. **V1b log for Part D: not done.**

| # | Item and pick | Qty | Unit (CAD) | Line (CAD) | Status | Source, stock, checked | Why it is needed | Proves |
|---|---|---|---|---|---|---|---|---|
| D1 | Tenma 72-10465 handheld LCR meter (100 Hz to 100 kHz test frequencies, Q and D, 0.5% basic accuracy) | 1 | 238.56 | 238.56 | VERIFIED (price); the page shows "$" only, on the Canadian site, currency code not stated | [canada.newark.com](https://canada.newark.com/tenma/72-10465/lcr-meter/dp/26W7021): 238.56, 35 in stock, manufacturer lead time 16 weeks, read 2026-12-02. **Lead risk:** if stock runs out the 16-week lead puts delivery after the schematic freeze; order from stock and check on the day | L, ESR and Q of the 125 kHz coil at 100 kHz, L and R_DC of the NFC coil (coarse: 0.6 to 1 uH is about 0.4 to 0.6 ohm at 100 kHz, rf-plan 12.4), dummy-load values. Drop this first if money is short (rf-plan): the reader and coupons give the X-12 screening | REQ-060 (coil values); input to REQ-058, 201 |
| D2 | ELATEC TWN4 MultiTech 2 LF HF desktop reader, order code T4BT-FB2BEL6-P (125 kHz and 13.56 MHz) | 1 | 200 to 330 | 200 to 330 | ESTIMATE in CAD. Source prices are EUR 189.25 ex VAT (295 in stock, sources S-AIO and S-BCI in rf-plan 12.4) and USD 146.15 "starting at" at Barcodes Inc. for a TWN4 LF/HF reader (variant not identified); EUR rate assumed by me, shipping and duty extra | Not re-priced today (the retailer pages were not reopened). [ELATEC data sheet](https://www.ELATEC-rfid.com/fileadmin/Documents/Data-Sheet/elatec-twn4-multitech-2-lf-hf-data-sheet-en.pdf), opened 2026-12-02: frequencies 125 kHz and 13.56 MHz; certifications listed as "CE/RED, FCC, IC, UL listed" with **no FCC ID and no IC number given**; order code -P is in the covered list. **Certification for the exact part is not confirmed (RF-R11)** | The certified field source for the passive pickup test, and the route-R2 reader for over-the-air chip work inside its grant. A reader that is not shown to be certified for Canada cannot be used this way (REQ-417) | REQ-055, 060, 201 (chip compatibility, relative range; not the T1 coil) |
| D3 | Coil coupons: 2-layer board or flex, two designs (28 mm NFC spiral, 125 kHz wound-coil fixture), small run, plus ferrite sample sheets (parts named in rf-plan 4.2) | 1 lot | n/a | 45 to 120 | ESTIMATE | none opened; sourcing-scout to price JLCPCB or PCBWay and a Wurth or TDK sample sheet | The passive pickup test stack: coil alone, plus ferrite, plus copper plane, plus 0.5 mm aluminium, plus mock-up | R-27, R-30 (X-12 fallback 1) |
| D4 | Dummy coil load boards and 50 ohm terminations for the VNA-on-a-network rows | 1 lot | n/a | 20 to 50 | ESTIMATE | none opened; built in-house from D1 readings | Lets the filter and matching checks run with the coil removed (rf-plan 12.2) | REQ-417 compliant conducted checks |
| D5 | Entry oscilloscope, at least 50 MHz, low-capacitance probe (the pickup voltage at 13.56 MHz is read on a scope). **PR-001 line 18 is the Siglent SDS1104X-E at CAD 1,421.21, UNVERIFIED and in no Proto-A plan.** The need was not costed before this revision | 1 | n/a | 150 to 450 | ESTIMATE | none opened (sourcing-scout to price a 50 to 100 MHz bench or handheld scope; no model chosen) | Reads the coupon's open-circuit pickup voltage; also useful for every later bring-up | the pickup test |
| | **Part D total** | | | **653.56 to 1,188.56** | 238.56 verified (D1) | | | |

If Matthew wants to buy in steps: D2, D3 and D5 first (core of the X-12 screening, 395 to 900 goods), D1 second. The full Tier 0 route fits the CAD 2,500 envelope only at the favourable end (see the fit table).

## Part E: Tier 1 route, VNA inside the shielded box (not approvable until ruling A is accepted)

Source: rf-plan 12.4 (Tier 1), WP-014 13.3. Interim ruling: a VNA may stimulate an NFC coil, a 125 kHz coil or the Sub-GHz antenna only with the DUT inside a closed shielded enclosure, the VNA outside, chips unpowered, leakage recorded (conditions VN-1 to VN-8). Gate: **Matthew accepts the interim ruling (WP-014 13.5), VN-1 is met (V1b re-run on the purchase day, Matthew's approval) and rf-engineer states the enclosure size (VN-8).** A VNA into an antenna outside the box stays barred (REQ-417). No tag read is in Tier 1.

| # | Item and pick | Qty | Unit (CAD) | Line (CAD) | Status | Source, stock, checked | Why it is needed | Proves |
|---|---|---|---|---|---|---|---|---|
| E1 | Seeed 113991034 handheld VNA, 50 kHz to 3 GHz, **moved from EVT into Proto-A**. It is PR-001 line 19: buy it once, from whichever PR Matthew approves first; counted once in every total | 1 | 393.80 | 393.80 | VERIFIED (PR-001 and the earlier PR-002 note, read 2026-12-01 at 246 in stock; not re-read today) | [digikey.ca](https://www.digikey.ca/en/products/detail/seeed-technology-co-ltd/113991034/15976342) | S11, Q and SRF of the NFC coil, 125 kHz resonance, Sub-GHz antenna S11 inside the box (M1, M2, M4, M12); box shielding effectiveness | REQ-051, 058 (coil values); ADR-0015 acceptance as relabelled |
| E2 | Shielded box with gasket lid, 2 SMA bulkheads, filtered feedthrough, below-cutoff tube, 10 and 20 dB pads (2 each), 50 ohm terminations, cables. **Home-built in an aluminium case is the planned route** | 1 lot | n/a | 80 to 200 | ESTIMATE | no page opened for parts. A catalogue box was found: Ramsey STE2200 from US$525 at [Saelig](https://www.saelig.com/RWTTE/ste2200.htm) (about CAD 749 at 1.4265; the page gives -90 dB at 3 GHz only, no low-frequency figure) and 23.3 x 17.2 x 23.6 in internal at [everythingrf](https://everythingrf.com/products/shielded-test-enclosures/ramsey-electronics/718-640-ste2200) with 1 to 6 GHz stated, so it is oversize and not shown to shield at 125 kHz or 13.56 MHz. Not recommended | Every Tier 1 and conducted chain, and the leakage record REQ-417 needs. Leakage is proven by rf-plan 12.3 whichever box is used | REQ-417 leakage record |
| E3 | tinySA Ultra spectrum analyser (PR-001 line 21): measures the VNA's actual output (VN-3) and the leakage (VN-4) | 1 | n/a | 200 to 300 | ESTIMATE (PR-001: NOT CHECKED; no page opened). ASSUMPTION: covers the low and high bands needed (125 kHz to the 5th harmonic of 915 MHz), rf-plan 12.1 says to confirm | none opened | VN-3 and VN-4 cannot be met without a way to measure output and leakage | REQ-417 |
| | **Part E total** | | | **673.80 to 893.80** | 393.80 verified (E1) | | | |

Tier 2 (the board's own tag reads in the box) needs ruling B and the BOX interlock state. It buys nothing extra beyond Part D's reader and tags.

## Fit against the CAD 2,500 envelope (D-03)

Forecast = goods plus 15 to 25% shipping and duties (ESTIMATE). Sales tax excluded.

| Plan | Contents | Goods low (CAD) | Goods high (CAD) | With shipping low | With shipping high | Fits 2,500? |
|---|---|---|---|---|---|---|
| A (restated; A1 now 39.56) | PR-001 Essential 397 to 607; bench supply 199.35; Saleae-class logic analyser 450 to 750; VNA 393.80; SDR 50 to 80; PR-002 Parts A, B, C | 2,061.45 | 2,982.45 | 2,370.67 | 3,728.06 | **Only at the very bottom** (CAD 129 spare; high end CAD 1,228 over). Was CAD 21 spare with the B-U585I-IOT02A |
| A with measurement route | Plan A plus Part D 653.56 to 1,188.56 and Part E's box and spectrum analyser 280 to 500 (VNA already in Plan A); no oscilloscope bigger than D5 | 2,995.01 | 4,671.01 | 3,444.26 | 5,838.76 | **No**, CAD 944 to 3,339 over |
| B (restated, no route) | Essential 397 to 607; low-cost logic analyser 15 to 40 (ESTIMATE); PR-002 Parts A, B, C. Bench supply, VNA, SDR to EVT. **This is the plan that left no VNA and no certified reader before the freeze (R3-F05)** | 983.30 | 1,599.30 | 1,130.80 | 1,999.13 | Yes, CAD 501 to 1,369 spare |
| **B-T0 (recommended route)** | Plan B plus Part D (Tier 0). Part E and the VNA wait for ruling A | 1,636.86 | 2,787.86 | 1,882.39 | 3,484.83 | **Low end yes (CAD 618 spare); high end no (CAD 985 over)**. Buy D in steps and return to Matthew above CAD 2,250 (R-05) |
| B-T0-T1 | B-T0 plus Part E (VNA moved into Proto-A, box, spectrum analyser) | 2,310.66 | 3,681.66 | 2,657.26 | 4,602.08 | **No**: CAD 157 over at the bottom. Needs Matthew's decision against D-03 |
| B1 (now) | Essential tools plus Part A only | 587.64 | 888.64 | 675.79 | 1,110.80 | Yes |
| B2 (Plan B without RF) | Plan B minus Part B | 852.64 | 1,428.64 | 980.54 | 1,785.80 | Yes |

How the numbers move: A1 now takes 94.35 off the B-U585I-IOT02A version (and 57.96 off the original Nucleo-WB55RG at 97.52). Part D adds 653.56 to 1,188.56; of that only the LCR meter (238.56) is a price read from a page, and D2 is a CAD estimate from EUR and USD. Part E adds 673.80 to 893.80, of which the VNA (393.80) was already in PR-001 and Plan B had deferred it to EVT. **Items not in any earlier plan, because PR-001 left them out (rf-plan 12.1): LCR meter, certified reader, coupons, dummy loads, entry oscilloscope and shielded box: 733.56 to 1,388.56 goods.** The entry oscilloscope (D5) was a hidden need: the pickup test reads 13.56 MHz on a scope, and the only scope listed is the CAD 1,421 PR-001 line 18.

Verified within Plan B: 101.74 (Pinecil) plus 217.30 (PR-002 verified lines, A1 now 39.56) = 319.04 of the goods. Verified within B-T0: 319.04 + 238.56 = 557.60 (20 to 34% of goods).

PR-001 plus PR-002 therefore does **not** fit CAD 2,500 as PR-001 is written (Plan A) and does fit if the tools that are not needed until EVT move there (Plan B). Moving them shifts cost, it does not remove it. With the VNA now in Proto-A, what Plan B defers to EVT is the bench supply and the SDR: goods 249.35 to 279.35, shipping included 286.75 to 349.19 (was 643.15 to 673.15 and 740 to 841). The measurement route is the one place where the envelope and the schedule conflict: it fits only if Part E waits (B-T0) or Matthew lifts the envelope.

### Lower-cost options (all ESTIMATE unless stated; Matthew picks)

| Option | Saves (goods, CAD) | Cost to the project |
|---|---|---|
| Defer bench supply KA3005PE+ (199.35 verified) to EVT. It is out of stock until about 2027-01-18 anyway | 199.35 | Proto-A charger tests run from USB power with the power meter, not a current-limited supply. REQ-409 is written for each custom board revision, so none is breached; confirm with power-engineer |
| Defer VNA (Part E) to EVT | 393.80 | **Not the earlier plan any more (R3-F05):** without the VNA no SRF, Q or S11 exists before the freeze; Tier 0 still screens X-12 and Zone A defaults to 15 mm (rf-plan 12.4). Tier 1 data would then arrive on EVT hardware |
| Drop D1 (LCR meter) first if money is short | 238.56 | 125 kHz coil values come from model and coupon only; the reader and coupons keep the X-12 screening (rf-plan 12.4) |
| Buy A1-alt (B-U585I-IOT02A) instead of A1: **not a saving now; it costs** | -94.35 | Adds the U585's crypto and the exact T1 MCU, and two uncertified radio modules (R-37). Not needed for the spike (R3a-F08) |
| Defer SDR (50 to 80) until O-1, O-5 and F42 are decided | 50 to 80 | Cannot check transmitted bands in Proto-A (nothing transmits over the air yet anyway) |
| Logic analyser: use a low-cost 8-channel sigrok-compatible unit (15 to 40) instead of the Logic 8 (450 to 750) | 410 to 735 | Fewer channels and lower speed; fine for SPI, I2C and UART at MCU speeds. ESTIMATE: no product page opened |
| Drop B2 (125 kHz reader) and prove 125 kHz at EVT | 53.87 verified | One more unproven block at EVT (R-19) |
| Hold Part B entirely until O-1 and O-5 | 130.66 to 170.66 | RF subsystems unproven in Proto-A; NFC and 125 kHz would have no over-the-air test until the legal basis exists anyway |

## Not requested here (Matthew may add)

| Item | Goods (CAD) | Note |
|---|---|---|
| Spare of each main board (A1 39.56, NFC08A1 56.79, display 31.58, ID-12LA and breakout 53.87) | 181.80 verified | Charter asks for one spare of every IC. The dev boards are the exception I propose, because a spare is a second copy of the whole kit; first builds do break parts, so Matthew should choose |
| T3 trial extras (USB Ethernet adapters, HDMI cable, M.2 adapter) | 50 to 200 | Could, not a T1 need; leave for the T2 or T3 phase |
| Debug probe | 0 | The NUCLEO-U575ZI-Q integrates an ST-LINK debugger (st.com board page, 2026-12-02); the exact variant is an ASSUMPTION to confirm. The B-U585I-IOT02A (A1-alt) has an on-board STLINK-V3E. Not separately bought |
| ISED-certified NFC reader module (WP-014 route R2, REV-002 F47) | now D2: 200 to 330 | Priced in Part D (ELATEC TWN4); its FCC ID and IC number are still unconfirmed. A certified reader cannot measure the board's own coil, so it does not replace ruling A |

## Checklist before this PR can be approved

- [ ] WP-024 has refreshed A5 to A9 and B3, with page links, and PR-002 shows no ESTIMATE in lines Matthew approves (or he accepts the estimate).
- [ ] For Part B: V1b logged by compliance-engineer on the day of approval; O-1 and O-5 answered; Matthew's sign-off recorded.
- [ ] Cell datasheet and UN 38.3 summary [A] attached for A5.
- [ ] Matthew chooses Plan A, Plan B, B-T0 or B-T0-T1 (see the fit table).
- [ ] Part D: A0 acknowledgement from compliance-engineer; FCC ID and IC number of the exact ELATEC order code; V1b on the day; sourcing-scout prices D2 (CAD), D3, D4, D5 and E2, E3 from pages.
- [ ] Part E: ruling A accepted by Matthew; VN-1 to VN-8 met; enclosure size from rf-engineer; V1b on the day.
- [ ] A1: electrical-lead confirms the Arduino header fit for B1, and firmware-engineer the ST-LINK variant, user USB port and microSD socket on the NUCLEO-U575ZI-Q (ASSUMPTIONS above). The TrustZone question is closed (R3a-F08). If A1-alt is chosen instead, add the erase-under-reset step (R-37).

## Pages not read
- 2026-12-02 revision (REV-003a): st.com's STM32U575 TrustZone line was taken from the architect's decision and the REV-003a board's reading (opened by them), not re-opened by me; I re-opened the NUCLEO-U575ZI-Q board page (WebFetch summary: no radio, integrated ST-LINK, Arduino connector; no TrustZone statement on that page). The U575 datasheet was not opened. tequipment.net Ramsey page failed to load. testequity.com's STE2200M page returned no product data. The ELATEC reader's CAD price was not re-read (EUR and USD figures are carried from rf-plan 12.4).
- adafruit.com/product/1578 (permission request not answered, not retried).
- waveshare.com CC1101 page read once; a second read was rate limited (price US$5.99, discontinued, from the first read).
- A bulk price check by command line was refused by the permission system and not retried; all prices come from pages opened with the fetch tool.
- Digi-Key.ca prices for lines A5 to A9 and B3 were not found. The DK UK page for B3 showed GBP and no price.

## Approval
Matthew's decision: **PENDING**.
