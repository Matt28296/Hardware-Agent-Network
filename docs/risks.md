# Hardline risk register

- Owner: program-manager. First issue: 2026-12-02 (WP-004). Reviewed at every gate (G2 to G6) together with check V1b.
- Scale: likelihood (L) 1 rare to 5 almost certain; impact (I) 1 minor to 5 stops or endangers the project. Score = L x I. Score 15 or more is "red": it needs a named mitigation before the next gate.
- Status: Open, Mitigating, Accepted, Closed. Owners are agents; decisions marked "Matthew" are his.
- Sources: `bom/t1-should-cost.md` (WP-015), `docs/compliance/WP-014-legal-status-canada.md`, `docs/reviews/REV-002-requirements-delta.md`, requirements v1.0 section 10, `budget.md`, `plan.md`.

## 1. Register

### Supply and cost

| ID | Risk | L | I | Score | Owner | Mitigation | Trigger | Status |
|---|---|---|---|---|---|---|---|---|
| R-01 | STM32WB55RGV6 (T1 MCU): Digi-Key stock 0, next 260 units 2027-06-07, 52-week lead (WP-015). EVT cannot be built without it | 4 | 5 | 20 | electrical-lead (WP-019) | Check LCSC and Mouser stock now (WP-025); name a second MCU or a certified module before G2; buy EVT quantity at schematic freeze, not later | No confirmed stock of at least 10 units for EVT by schematic freeze (about 2027-02-26) | Open |
| R-02 | ST25R3916B-AQWT (NFC): Digi-Key stock 0, 4,000 expected 2028-01-10, 28-week lead; LCSC lists the non-B variant only. Single source in practice. Also needed for chip slot (REQ-202) | 4 | 5 | 20 | electrical-lead (WP-019) | Decide non-B variant or a different NFC IC; use the X-NUCLEO-NFC08A1 dev kit in Proto-A to prove the antenna while the IC question is open; check Mouser.ca page found by WP-015 second pass | Same as R-01 | Open |
| R-03 | Display DLC-T2.0ASC#1: 18 in stock at one distributor, no outline or FPC pitch found, single source (WP-015) | 3 | 3 | 9 | electrical-lead; mechanical-engineer | Prove the UI on a 2 in IPS ST7789 dev display (PR-002 line 5); pick a second panel with a datasheet before G2 | Datasheet not opened by G2 | Open |
| R-04 | Cell: the only candidate (Jauch LP523450JU-PCM, 52.5 mm) is longer than the 46 mm bay, shows no thermistor lead and no IEC 62133 or UN 38.3 evidence, so REQ-301, 315 and 408 are not proved. PiShop 603450 cell found is out of stock and also shows no UN 38.3 statement | 4 | 4 | 16 | power-engineer (WP-005); mechanical-engineer (WP-010) | Resize the bay or change the cell; buy dev-kit cells only with a datasheet and a UN 38.3 summary [A], stored part-charged (F34); Overlander sack (PR-001 line 9) before any cell arrives | No certified 3-wire cell that fits by G2 | Open |
| R-05 | Proto-A spend against the CAD 2,500 envelope (D-03): Plan A forecast CAD 2,437 to 3,801 (low end leaves CAD 63 headroom); Plan B forecast CAD 1,197 to 2,072. About two thirds of Plan B's value is still ESTIMATE (verified 377 of 1,041 to 1,657 goods) | 4 | 3 | 12 | program-manager | Plan B: defer bench supply, VNA, SDR and full logic analyser to EVT; split PR-002 into Parts A, B, C; any approval that takes forecast above 2,500 returns to Matthew; refresh estimates (WP-024) | Cumulative approved Proto-A spend plus verified forecast above CAD 2,250 (90%) | Mitigating |
| R-06 | Stale or unverified prices: of PR-001's 9 Essential lines only 1 is verified; PR-002 estimate lines and the Navi kit placeholder are more than half of its goods value; prices over 30 days cannot be used | 4 | 2 | 8 | program-manager; sourcing-scout | WP-024 refresh before approval; PR-002 prices expire 2027-01-01 | Any approval later than 2027-01-01 | Open |
| R-07 | KA3005PE+ bench supply: 0 in stock, 1 unit expected 2027-01-18, 17-week lead (PR-001) | 5 | 2 | 10 | program-manager | Not needed before EVT; Plan B moves it there. Re-check stock at the EVT purchase request; name a second model (WP-024) | Not in stock by 2027-03 | Mitigating |
| R-08 | T1 BOM near the top of the range: CAD 195 per unit for 5 (range 160 to 220), 461 one-off; with 15 to 25% shipping and duty CAD 216 to 230; only 42.9% of value verified (target 80%); REQ-010 ADR trigger is CAD 264 | 3 | 3 | 9 | electrical-lead; program-manager | WP-025; trim board to 100 mm and cut extended part types (WP-015 levers) | Verified unit BOM above CAD 264 | Open |
| R-09 | One shipping basis missing (REV-002 F45): EVT and DVT tool lines had no shipping; Proto-A had 15 to 25% | 5 | 2 | 10 | program-manager | Done in `budget.md`: one basis (15 to 25% of goods on every tool and kit line; board runs as WP-015); totals restated to CAD 6,500 to 13,200 through T1 DVT. Sales tax stays excluded everywhere (AS-04) and could add several percent | Matthew disagrees with the basis | Closed in `budget.md`, pending Matthew's reading |
| R-10 | Customs, duty and shipping time on RF modules and tools from the US, UK or China (RadioControlli module ships from the UK with a flat GBP 18.68 fee; adafruit.com and Saleae are US) | 3 | 2 | 6 | program-manager | Prefer Digi-Key.ca and other Canadian stock; one consolidated Digi-Key.ca order (free shipping at CAD 100 or more on the date read) | Any line quoted in a non-CAD currency | Open |

### Legal and compliance (conditions C1 to C6 from WP-014)

| ID | Risk | L | I | Score | Owner | Mitigation | Trigger | Status |
|---|---|---|---|---|---|---|---|---|
| R-11 | C1: an order under Radiocommunication Act s.5.01 appears, which would put Sub-GHz, NFC and 125 kHz purchases back on hold. No order found as of 2026-12-01 (evidence of absence; the Gazette index and ISED orders list not yet read directly) | 2 | 5 | 10 | compliance-engineer (WP-014) | Check V1b on the day of each RF purchase approval, logged in the WP-014 memo; fallback is a full legal hold | Any s.5.01 order or ISED announcement | Open |
| R-12 | C2 and C3: barred functions (rolling-code, relay, continuous carrier) are enforced in firmware, not only in requirements. If REQ-084, 401, 402, 419 are met late or weakly, the device could do what the law bars | 2 | 5 | 10 | firmware-engineer (WP-020); security-engineer (WP-011) | Enforcement boundary in the MCU; negative test suite; REV at G2 and G5 | Any bypass found as root or from the Navi | Open |
| R-13 | C4: no over-the-air transmission from uncertified radios until V4 and V6 give a legal basis. NFC and 125 kHz reading emit a field, so tag tests cannot be done conducted. REQ-051, 055, 056, 057, 060, 200, 201, 202, 206, 214 and 215 cannot be fully verified until the basis exists (REV-002 F47) | 4 | 4 | 16 | compliance-engineer; Matthew (O-5) | Send the ISED enquiry (O-5) before any RF purchase; prefer a certified NFC reader module (route R2) for Proto-A chip work (WP-024); buy RF kits only in PR-002 Part B, after O-1 and O-5 | O-5 undecided at PR-002 Part B approval, or no ISED reply by G3 | Open |
| R-14 | C5: a Canadian lawyer must review before RF firmware or schematics are published or a unit is given or sold. The GitHub repo is public and doubles as a portfolio, so an early push is easy | 3 | 4 | 12 | Matthew (O-7); chief-architect | Keep RF work in a private repo or branch until review (O-7 recommendation (a)); lawyer brief ready by G5 | Any RF commit on the public branch | Open |
| R-15 | C6: check V1b is forgotten at a gate or at the second RF purchase | 3 | 3 | 9 | program-manager | V1b is a line in every gate checklist and every RF purchase request (plan section 1; PR-002) | A gate or PR without a logged V1b | Mitigating |
| R-16 | s.4(4) jammer definition could reach a continuous-carrier lab test mode (WP-014) | 2 | 4 | 8 | firmware-engineer; compliance-engineer | REQ-420: owner action plus gate, conducted only, 10-minute time-out; F43 wording fix (WP-023) | Lab mode reachable from the Navi, apps or USB | Open |
| R-17 | F48: the STM32WB55 has a built-in 2.4 GHz radio (Bluetooth LE, 802.15.4, up to +6 dBm). On the T1 board it is an uncertified transmitter; T1 has no Bluetooth requirement. The Nucleo-WB55RG in PR-002 carries the same chip (ASSUMPTION: same radio, datasheet not opened) | 3 | 3 | 9 | electrical-lead (WP-019); firmware-engineer | Record in WP-019: default deny in REQ-400 keeps it off, or choose a certified module or another MCU. On the Nucleo, leave the radio stack unloaded | The radio stack is loaded on any Proto-A board | Open |
| R-18 | F42: scope of REQ-404 for RF test equipment is not stated. RTL-SDR receives in Sub-GHz; VNA and tinySA can transmit. PR-001 could be approved without V1b | 3 | 3 | 9 | chief-architect; compliance-engineer | Until stated, treat these three as REQ-404 items: V1b and Matthew's sign-off, transmit-capable gear conducted only, never into an antenna. Plan B moves them out of Proto-A. RTL-SDR listing at Digi-Key.ca is also marked obsolete | PR-001 Advanced tier approved without a ruling | Open |

### Schedule, process and technical

| ID | Risk | L | I | Score | Owner | Mitigation | Trigger | Status |
|---|---|---|---|---|---|---|---|---|
| R-19 | Too many new risks in EVT: first custom RF front-ends (Sub-GHz, NFC, 125 kHz), flex antenna and chip-slot coupling, charger and gauge path, colour display, and MCU radio all arrive on one board. The program rule is one new risk per revision | 4 | 4 | 16 | chief-architect; electrical-lead | Use Proto-A to prove each block; consider a certified CC1101 module and a charger module at EVT; accept any exception explicitly in an ADR | Architecture shows more than two unproven custom blocks | Open |
| R-20 | WP-006 (Navi benchmark) is due at G2 but needs the Navi dev kit, which needs WP-007 and Matthew's approval. T1 does not run the model | 4 | 2 | 8 | chief-architect | Move WP-006's gate to G3 (plan section 2) | G2 review date reached without a dev kit | Open |
| R-21 | Navi dev kit price and choice not known until WP-007 reports. Placeholder CAD 250 to 500 (requirements section 9.2) | 3 | 3 | 9 | embedded-linux-engineer; program-manager | List as PR-002 Part C placeholder; price it from opened pages after WP-007 | Quote above CAD 500 | Open |
| R-22 | Lithium safety during bring-up (REQ-409): unattended charging, damaged cells, wrong polarity (REQ-318) | 2 | 5 | 10 | power-engineer; test-engineer | Overlander sack, current-limited supply, fire-safe surface, never unattended; cells part-charged on arrival | Any swelling, heat or smell | Open |
| R-23 | Single approver: every purchase and gate waits for Matthew | 3 | 3 | 9 | program-manager | Batch purchases; split PR-002 so non-RF can go ahead alone; give dates in plan section 5 | An approval older than 7 days blocks a milestone | Open |
| R-24 | Holiday period shipping and review delays between 2026-12-18 and 2027-01-05 (ESTIMATE) | 3 | 2 | 6 | program-manager | Order Part A early in the week of 2026-12-07 | Delivery quoted after 2027-01-05 | Open |
| R-25 | GPL-3.0 reuse of Flipper firmware (O-6) obliges installation information if units are ever given or sold; Flipper hardware files carry no found licence (WP-015) | 2 | 3 | 6 | firmware-engineer; compliance-engineer (WP-021) | Decide in an ADR before MCU firmware work; no Flipper files reused | Any file copied without the register entry | Open |

## 2. Proto-A budget against the CAD 2,500 envelope (D-03)

Full workings in `budget.md`. Goods plus 15 to 25% shipping and duty; sales tax excluded.

| Plan | What is bought in Proto-A | Forecast (CAD) | Against 2,500 |
|---|---|---|---|
| A: PR-001 Essential and bench supply, logic analyser, VNA, SDR, plus all PR-002 | everything in requirements section 9.2 | 2,437 to 3,801 | Low end CAD 63 under; mid and high over |
| B: Essential tools, low-cost analyser, PR-002 Parts A, B, C; bench supply, VNA, SDR deferred to EVT | what Proto-A needs | 1,197 to 2,072 | CAD 428 to 1,303 under |
| B without RF (Part B held) | Plan B minus RF kits | about 1,047 to 1,858 | under |

Trigger: if cumulative approved plus forecast spend passes CAD 2,250, stop and return to Matthew (D-03). Moving items to EVT raises EVT by about CAD 740 to 841 (budget.md), so total program cost does not fall.

## 3. Open decisions O-1 to O-7 as risks

| ID | Decision (requirements section 10.2) | Default if undecided | Needed by | Schedule or cost effect if late | Owner |
|---|---|---|---|---|---|
| O-1 | Accept C1 to C6 | REQ-404 holds every RF purchase | first RF purchase | PR-002 Part B and all RF kits wait; Proto-A RF bring-up slips day for day | Matthew |
| O-2 | Accept the 37 team-derived Musts | They stay Musts | Phase 1 sign-off (still open per F46) | none on schedule; record answer at G2 | Matthew |
| O-3 | Parity exceptions beyond Q7 | Stay T3 Shoulds | T3 architecture | none for T1 | Matthew |
| O-4 | Product-facing names | Internal terms in docs; no UI strings | before UI strings | UI work (ui-engineer) stalls on strings only | Matthew |
| O-5 | Send the ISED written enquiry (V6); lawyer opinion | No over-the-air use of uncertified radios | first RF purchase; lawyer before RF publication | Unknown ISED reply time; blocks verification of 11 REQs at EVT (R-13) | Matthew |
| O-6 | Reuse Flipper firmware under GPL-3.0 | No Flipper code copied | before MCU firmware work | Firmware work starts original; slower | Matthew; firmware-engineer |
| O-7 | Where RF firmware and schematics live until lawyer review | Nothing RF pushed to the public repo | before RF commits | RF work waits or goes to a private branch | Matthew |

## 4. Review log

| Date | Gate | Reviewer | Notes |
|---|---|---|---|
| 2026-12-02 | Opened (Phase 2 start) | program-manager | 25 risks; 5 red (score 15 or more): R-01, R-02, R-04, R-13, R-19 |
