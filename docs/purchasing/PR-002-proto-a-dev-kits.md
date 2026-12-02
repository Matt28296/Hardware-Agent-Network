# PR-002: Proto-A dev kits and modules for T1

- Status: **PENDING** (not approved; nothing ordered)
- Requested by: program-manager (WP-004), for Matthew. Date prepared: 2026-12-02. Every "checked" date below is 2026-12-02.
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
| A | Non-RF dev kits: MCU board, display, charger, fuel gauge, cells, IR, iButton, tags, breadboard parts | 248.60 to 339.60 | 164.60 | WP-024 refresh of ESTIMATE lines; cells need datasheet and UN 38.3 summary |
| B | RF dev kits: NFC reader board, 125 kHz reader, Sub-GHz module | 130.66 to 170.66 | 110.66 | **V1b logged on the day of approval (WP-014); O-1 accepted; Matthew's sign-off under REQ-404**; O-5 decided |
| C | Tethered Navi dev kit (Q2) | 250 to 500, **placeholder** | 0 | WP-007 report; priced from opened pages then; not approvable now |
| All | A + B + C | 629.26 to 1,010.26 | 275.26 | |
| All with shipping and duties (15 to 25%) | | 723.65 to 1,262.83 | | |

## Part A: non-RF

Spare rule (charter): at least one spare of every IC and 20% on passives. Dev boards are bought as single units except the cheap ones; spare boards are listed under "Not requested" for Matthew to decide.

| # | Item and pick | Qty | Unit (CAD) | Line (CAD) | Status | Source, stock, checked | Why it is needed | Proves |
|---|---|---|---|---|---|---|---|---|
| A1 | STMicroelectronics NUCLEO-WB55RG (the T1 MCU family, STM32WB55) | 1 | 97.52 | 97.52 | VERIFIED | [digikey.ca](https://www.digikey.ca/en/products/detail/stmicroelectronics/NUCLEO-WB55RG/13684823): 337 in stock; page also shows a 99-week standard lead time (stock is what counts); status Active; 2026-12-02 | Runs the MCU-domain firmware, the UI and every other dev kit from one board. ASSUMPTION: includes an on-board debug probe (datasheet not opened), which would remove the separate debug probe in requirements section 9.2. Leave the board's 2.4 GHz radio stack unloaded (R-17) | REQ-004, 005, 253, 550 |
| A2 | Adafruit 5580, MAX17048 fuel gauge breakout | 2 (1 spare) | 8.91 | 17.82 | VERIFIED | [digikey.ca](https://www.digikey.ca/en/products/detail/adafruit-industries-llc/5580/16719287): 406 in stock, Active, 2026-12-02 | WP-015 picks the MAX17048; proves the gauge on a real cell and the I2C bus | REQ-306 (accuracy ±5% [A]) |
| A3 | Adafruit 4410, USB-C LiPo charger breakout | 2 (1 spare) | 8.84 | 17.68 | VERIFIED | [digikey.ca](https://www.digikey.ca/en/products/detail/adafruit-industries-llc/4410/10673110): 3,176 in stock, Active, 2026-12-02 | Charges the dev cells from USB-C at 5 V. ASSUMPTION: no thermistor input and no I2C control (datasheet not opened), so it does **not** prove the charge-temperature limit; that waits for the EVT charger (BQ25896 in WP-015, to be confirmed by WP-005) | REQ-302, 304 (partial). Not REQ-301, 314 to 317 |
| A4 | Adafruit 4311, 2.0 in IPS TFT, 320 x 240, ST7789 | 1 | 31.58 | 31.58 | VERIFIED | [digikey.ca](https://www.digikey.ca/en/products/detail/adafruit-industries-llc/4311/10313914): 351 in stock, 2026-12-02 | Proves SPI display drive, 20 fps Navi animation and the UI with the same ST7789 controller family while the T1 panel (single source, R-03) is open | REQ-250, 253 |
| A5 | LiPo cell, 3.7 V, about 1,200 mAh, with protection circuit and JST-PH lead (PiShop 603450 PCM, 6 x 34 x 50 mm) | 2 (1 spare) | 11.95 | 23.90 to 50 | ESTIMATE | [pishop.ca](https://www.pishop.ca/product/lithium-ion-polymer-battery-3-7v-1200mah-603450): CAD 11.95 read, but **out of stock** and the page gives no UN 38.3 or other certificate, so the price is not usable for approval. Range assumes a substitute | Powers the charger and gauge tests; no custom cell exists yet (R-04) | REQ-305, 306, 301 (protection circuit only) |
| A6 | IR parts: 38 kHz receiver module, 2 IR LEDs, driver transistor, resistors | 1 set (extras) | n/a | 8 to 15 | ESTIMATE | none opened | Proves capture and replay with an MCU timer | REQ-063, 064 |
| A7 | iButton: reader contact probe and 3 blank or test keys of the DS199x family | 1 set | n/a | 10 to 25 | ESTIMATE | none opened | Proves the 1-Wire read; blank types are WP-011's list, so confirm before buying | REQ-067 |
| A8 | NTAG215 stickers or cards for ordinary chips | 12 (10 + 20%) | n/a | 12 to 25 | ESTIMATE | search only; [gototags.com](https://store.gototags.com/nfc-sticker-ntag215-25-mm-circle/) found, page not opened | Chip prototypes and tap tests (passive tags are not RF hardware under REQ-404). Also tests REQ-208's price target of at most CAD 2 a tag at 10 or more [A] | REQ-208, 201 (with B1) |
| A9 | Breadboards, jumper wires, pin headers, USB-C cables, microSD card | lot | n/a | 30 to 60 | ESTIMATE | none opened | Wiring the dev kits together | REQ-070 (header outputs, early check) |
| | **Part A total** | | | **248.60 to 339.60** | 164.60 verified | | | |

Cell rule (REV-001 F34): do not order A5 until the cell's datasheet and a UN 38.3 test summary [A] are in hand, and store it part-charged in the Overlander sack (PR-001 line 9). If no cell with those documents is found, hold A5; A2 and A3 can still be tested from a bench supply.

## Part B: RF dev kits (hold: V1b, O-1, O-5)

Every Part B line is "Sub-GHz, NFC 13.56 MHz or 125 kHz radio hardware", so REQ-404 applies: check V1b logged on the day of approval, and Matthew signs off. **V1b log: not done (blank until compliance-engineer records it).** REQ-417 and AS-09: treat all three as uncertified unless a grant for Canada is shown. They are conducted only, into a load or attenuator in a shielded enclosure, until compliance-engineer records the legal basis (routes R2, R3 or R4 in WP-014). Reading a tag means emitting a field, so B1 and B2 cannot read a tag over the air until then (REV-002 F47). Buying them does not release over-the-air use.

| # | Item and pick | Qty | Unit (CAD) | Line (CAD) | Status | Source, stock, checked | Why it is needed | Proves |
|---|---|---|---|---|---|---|---|---|
| B1 | STMicroelectronics X-NUCLEO-NFC08A1 (ST25R3916B reader board, Arduino UNO R3 connector, 47 x 34 mm PCB antenna) | 1 | 56.79 | 56.79 | VERIFIED | [digikey.ca (fr)](https://www.digikey.ca/fr/products/detail/stmicroelectronics/X-NUCLEO-NFC08A1/16962233): 373 in stock; price shown as 56,79 $ CAD, 2026-12-02. Board facts from [st.com](https://www.st.com/en/evaluation-tools/x-nucleo-nfc08a1.html): Active; reader modes ISO 14443 A and B, ISO 15693, FeliCa, Type 1 to 5 tags; "FCC certified", **no ISED or CE statement found** | Same NFC IC as T1 (WP-015), so antenna tuning, tap detection and chip-slot coupling (AA-4) can be tried while the IC's own stock is zero (R-02). ASSUMPTION: fits the Nucleo-WB55RG's Arduino headers and 3.3 V logic (electrical-lead to confirm) | REQ-055, 057, 058, 201, 202 (over the air only after REQ-417) |
| B2 | SparkFun RFID Reader Module 125 kHz (ID-12LA, 11827) plus ID-12LA breakout board (13030) | 1 + 1 | 48.26 + 5.61 | 53.87 | VERIFIED | [digikey.ca 11827](https://www.digikey.ca/en/products/detail/sparkfun-electronics/11827/7364971): 375 in stock, Active, 12-week lead listed for restock. [digikey.ca 13030](https://www.digikey.ca/en/products/detail/sparkfun-electronics/13030/7364974): **2 in stock**, 12-week lead, 2026-12-02 | Proves reading an EM4100-type tag with a ready-made module. It is a closed reader (ASSUMPTION: read only, no emulation or writing, datasheet not opened), so it does **not** prove T1's front end (discrete or EM4095, WP-008). **Lowest priority in this PR; can be dropped and 125 kHz proved at EVT** | REQ-060 (read only); REQ-058 range idea |
| B3 | CC1101 Sub-GHz module, 915 MHz band (candidate: RadioControlli RC-CC1101-SPI-SMT-915, DK UK listing; a 433 MHz variant exists) | 2 (1 spare) | n/a | 20 to 60 | ESTIMATE | [digikey.co.uk](https://www.digikey.co.uk/en/products/detail/radiocontrolli/RC-CC1101-SPI-SMT-915/16634430): 192 in stock, Active, GBP only, **price not read**, flat shipping GBP 18.68, antenna not included, surface mount; the .ca page says it is unavailable in CAD. No certification statement found | WP-015's Sub-GHz IC is the CC1101 (stock 33,288 at Digi-Key, low supply risk). A module proves SPI drive, band filters and receive-only scans (REQ-050 to 052). Lower-cost: the Waveshare CC1101 board is US$5.99, 433 MHz only and marked discontinued, so not recommended. WP-024 to pick a module with a through-hole or breakout form and confirm price | REQ-050, 052 (receive and analyse); transmit features stay barred until REQ-417 |
| | **Part B total** | | | **130.66 to 170.66** | 110.66 verified | | | |

Receive-only RF test gear (RTL-SDR, VNA, tinySA) is not in PR-002. REV-002 F42 asks whether REQ-404 covers it; the architect has not ruled. Until then these are treated as REQ-404 items (see budget Plan B, which moves them to EVT).

## Part C: tethered Navi dev kit (placeholder; not approvable)

| # | Item | Range (CAD) | Status | Depends on |
|---|---|---|---|---|
| C1 | Linux dev kit with an 8 GB NPU-equipped board, storage, cooling, power supply, microphones and a speaker, tethered to T1 over USB (Q2, REQ-514) | **250 to 500 (goods)** | ESTIMATE placeholder from requirements section 9.2: an 8 GB module from about CAD 164 (S5, price dated September 2025) plus carrier | embedded-linux-engineer's survey (WP-007, running). Price from opened pages when it reports. WP-006 also needs this kit |

## Fit against the CAD 2,500 envelope (D-03)

Forecast = goods plus 15 to 25% shipping and duties (ESTIMATE). Sales tax excluded.

| Plan | Contents | Goods low (CAD) | Goods high (CAD) | With shipping low | With shipping high | Fits 2,500? |
|---|---|---|---|---|---|---|
| A | PR-001 Essential 397 to 607; bench supply 199.35; Saleae-class logic analyser 450 to 750; VNA 393.80; SDR 50 to 80; PR-002 Parts A, B, C | 2,119.41 | 3,040.41 | 2,437.32 | 3,800.51 | **No** except at the very bottom (63 spare); middle and top exceed it |
| B | PR-001 Essential 397 to 607; low-cost logic analyser 15 to 40 (ESTIMATE, no page opened); PR-002 Parts A, B, C. Bench supply, VNA, SDR deferred to EVT | 1,041.26 | 1,657.26 | 1,197.45 | 2,071.58 | **Yes**, CAD 428 to 1,303 spare |
| B1 (now) | Essential tools plus Part A only | 645.60 | 946.60 | 742.44 | 1,183.25 | Yes |
| B2 (Plan B without RF) | Plan B minus Part B | 910.60 | 1,486.60 | 1,047 | 1,858 | Yes |

Verified within Plan B: 101.74 (Pinecil) plus 275.26 (PR-002 verified lines) = 377.00 of the goods.

PR-001 plus PR-002 therefore does **not** fit CAD 2,500 as PR-001 is written (Plan A) and does fit if the tools that are not needed until EVT move there (Plan B). Moving them shifts cost, it does not remove it: EVT rises by about CAD 740 to 841 (goods 643.15 to 673.15 with shipping).

### Lower-cost options (all ESTIMATE unless stated; Matthew picks)

| Option | Saves (goods, CAD) | Cost to the project |
|---|---|---|
| Defer bench supply KA3005PE+ (199.35 verified) to EVT. It is out of stock until about 2027-01-18 anyway | 199.35 | Proto-A charger tests run from USB power with the power meter, not a current-limited supply. REQ-409 is written for each custom board revision, so none is breached; confirm with power-engineer |
| Defer VNA (393.80 verified) to EVT antenna tuning | 393.80 | No antenna measurement in Proto-A; NFC board tuning uses ST's tuned antenna |
| Defer SDR (50 to 80) until O-1, O-5 and F42 are decided | 50 to 80 | Cannot check transmitted bands in Proto-A (nothing transmits over the air yet anyway) |
| Logic analyser: use a low-cost 8-channel sigrok-compatible unit (15 to 40) instead of the Logic 8 (450 to 750) | 410 to 735 | Fewer channels and lower speed; fine for SPI, I2C and UART at MCU speeds. ESTIMATE: no product page opened |
| Drop B2 (125 kHz reader) and prove 125 kHz at EVT | 53.87 verified | One more unproven block at EVT (R-19) |
| Hold Part B entirely until O-1 and O-5 | 130.66 to 170.66 | RF subsystems unproven in Proto-A; NFC and 125 kHz would have no over-the-air test until the legal basis exists anyway |

## Not requested here (Matthew may add)

| Item | Goods (CAD) | Note |
|---|---|---|
| Spare of each main board (Nucleo 97.52, NFC08A1 56.79, display 31.58, ID-12LA and breakout 53.87) | 239.76 verified | Charter asks for one spare of every IC. The dev boards are the exception I propose, because a spare is a second copy of the whole kit; first builds do break parts, so Matthew should choose |
| T3 trial extras (USB Ethernet adapters, HDMI cable, M.2 adapter) | 50 to 200 | Could, not a T1 need; leave for the T2 or T3 phase |
| Debug probe | 0 | ASSUMPTION: on-board probe on the Nucleo (A1) |
| ISED-certified NFC reader module (WP-014 route R2, REV-002 F47) | not priced | WP-024 to search; it could let Proto-A chip work happen over the air without waiting for V4 and V6 |

## Checklist before this PR can be approved

- [ ] WP-024 has refreshed A5 to A9 and B3, with page links, and PR-002 shows no ESTIMATE in lines Matthew approves (or he accepts the estimate).
- [ ] For Part B: V1b logged by compliance-engineer on the day of approval; O-1 and O-5 answered; Matthew's sign-off recorded.
- [ ] Cell datasheet and UN 38.3 summary [A] attached for A5.
- [ ] Matthew chooses Plan A or Plan B.

## Pages not read
- adafruit.com/product/1578 (permission request not answered, not retried).
- waveshare.com CC1101 page read once; a second read was rate limited (price US$5.99, discontinued, from the first read).
- A bulk price check by command line was refused by the permission system and not retried; all prices come from pages opened with the fetch tool.
- Digi-Key.ca prices for lines A5 to A9 and B3 were not found. The DK UK page for B3 showed GBP and no price.

## Approval
Matthew's decision: **PENDING**.
