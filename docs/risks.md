# Hardline risk register

- Owner: program-manager. First issue: 2026-12-02 (WP-004). Reviewed at every gate (G2 to G6) together with check V1b.
- Scale: likelihood (L) 1 rare to 5 almost certain; impact (I) 1 minor to 5 stops or endangers the project. Score = L x I. Score 15 or more is "red": it needs a named mitigation before the next gate.
- Status: Open, Mitigating, Accepted, Closed. Owners are agents; decisions marked "Matthew" are his.
- Sources: `docs/architecture.md` section 10 (WP-018, commit 10e1983), `docs/STATUS.md`, `bom/t1-should-cost.md` (WP-015, updated by WP-019), `docs/compliance/WP-014-legal-status-canada.md`, `docs/reviews/REV-002-requirements-delta.md`, requirements v1.0 section 10, `budget.md`, `plan.md`.

## 1. Register

### Supply and cost

| ID | Risk | L | I | Score | Owner | Mitigation | Trigger | Status |
|---|---|---|---|---|---|---|---|---|
| R-01 | STM32WB55RGV6 (T1 MCU): Digi-Key stock 0, 52-week lead (WP-015). Was L4 x I5 = 20 | - | - | - | electrical-lead | Replaced by the radio-free STM32U585ZIT6 (ADR-0003, architecture section 10). The U585 has its own supply risk: R-26 | - | Closed 2026-12-02 |
| R-02 | ST25R3916B (NFC), silicon risk. The NRND flag is on the AQWT package only; ST25R3916B-AQET is Active at two distributors (Digi-Key.ca 1,213 in stock, LCSC 723; ADR-0004, `bom/t1-should-cost.md`). Was L4 x I5 = 20. Buying it stays under REQ-404 (R-11, R-13) | - | - | - | electrical-lead | Buy the AQET package, not AQWT; use the X-NUCLEO-NFC08A1 kit in Proto-A to prove the antenna (R-30) | - | Closed 2026-12-02 (silicon only) |
| R-03 | Display Orient AFR240320A0-2.0INTM (ADR-0005): datasheet open, but one distributor (Digi-Key, 14 in stock). The DLC-T2.0ASC#1 alternative has no datasheet found, 18 in stock at one distributor. Was L3 x I3 = 9 | 2 | 3 | 6 | electrical-lead; mechanical-engineer | Buy the EVT quantity plus spares (at least 20%) with the first EVT order; prove the UI on the 2 in IPS dev display (PR-002 line 5) first; keep the DLC panel only if its datasheet is found | Stock under 10 at the EVT order, or Orient lifecycle change | Open (reduced) |
| R-04 | Cell: one certified candidate, Varta LPP 523450 S PCM W (datasheet shows IEC 62133, UN 38.3, 10k NTC; WP-005). It needs a bay of about 54 x 36.5 x 8.5 mm; thickness unconfirmed; 2 in stock at one listing; 28-week lead seen; price is a carried-over ESTIMATE (CAD 16.26). Was L4 x I4 = 16 (certification gap, now closed) | 4 | 3 | 12 | power-engineer (FU-01); mechanical-engineer (FU-10) | Varta drawing through datasheet-researcher (FU-13) before the bay is frozen; name a second certified cell; dev-kit cells only with datasheet and UN 38.3 summary [A], stored part-charged (F34); Overlander sack (PR-001 line 9) | Drawing thickness above 8.5 mm, or no stock for EVT by schematic freeze (about 2027-02-26) | Open (reduced) |
| R-05 | Proto-A spend against the CAD 2,500 envelope (D-03): Plan A forecast CAD 2,437 to 3,801 (low end leaves CAD 63 headroom); Plan B forecast CAD 1,197 to 2,072. About two thirds of Plan B's value is still ESTIMATE (verified 377 of 1,041 to 1,657 goods) | 4 | 3 | 12 | program-manager | Plan B: defer bench supply, VNA, SDR and full logic analyser to EVT; split PR-002 into Parts A, B, C; any approval that takes forecast above 2,500 returns to Matthew; refresh estimates (WP-024) | Cumulative approved Proto-A spend plus verified forecast above CAD 2,250 (90%) | Mitigating |
| R-06 | Stale or unverified prices: of PR-001's 9 Essential lines only 1 is verified; PR-002 estimate lines and the Navi kit placeholder are more than half of its goods value; prices over 30 days cannot be used | 4 | 2 | 8 | program-manager; sourcing-scout | WP-024 refresh before approval; PR-002 prices expire 2027-01-01 | Any approval later than 2027-01-01 | Open |
| R-07 | KA3005PE+ bench supply: 0 in stock, 1 unit expected 2027-01-18, 17-week lead (PR-001) | 5 | 2 | 10 | program-manager | Not needed before EVT; Plan B moves it there. Re-check stock at the EVT purchase request; name a second model (WP-024) | Not in stock by 2027-03 | Mitigating |
| R-08 | T1 BOM near the top of the range (CAD 195 per unit at 5 when opened). Was L3 x I3 = 9 | - | - | - | electrical-lead; program-manager | Superseded by R-32, which carries the CAD 218.19 figure | - | Closed 2026-12-02 (superseded by R-32) |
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
| R-17 | F48: the STM32WB55 radio on the T1 board and on the Nucleo-WB55 in PR-002 line A1. Was L3 x I3 = 9 | - | - | - | electrical-lead; firmware-engineer | T1 MCU is now the U585, which has no radio (ADR-0003). PR-002 line A1 is to change to a U5 kit (FU-07; PR-002 is not edited in this update) | PR-002 line A1 approved while it still names the Nucleo-WB55: reopen, and leave the radio stack unloaded | Closed 2026-12-02 (T1); Nucleo line pending the PR-002 change |
| R-18 | F42: scope of REQ-404 for RF test equipment is not stated. RTL-SDR receives in Sub-GHz; VNA and tinySA can transmit. PR-001 could be approved without V1b | 3 | 3 | 9 | chief-architect; compliance-engineer | Until stated, treat these three as REQ-404 items: V1b and Matthew's sign-off, transmit-capable gear conducted only, never into an antenna. Plan B moves them out of Proto-A. RTL-SDR listing at Digi-Key.ca is also marked obsolete | PR-001 Advanced tier approved without a ruling | Open |

### Schedule, process and technical

| ID | Risk | L | I | Score | Owner | Mitigation | Trigger | Status |
|---|---|---|---|---|---|---|---|---|
| R-19 | Too many new risks in EVT: first custom RF front-ends (Sub-GHz, NFC, 125 kHz), flex antenna and chip-slot coupling, charger and gauge path, colour display, hardware charge window and interlock. The MCU radio is gone (R-17). The program rule is one new risk per revision | 4 | 4 | 16 | chief-architect; electrical-lead | Exception accepted in ADR-0012 with its conditions; prove each block in Proto-A; consider a certified CC1101 module and a charger module at EVT; REV-003 confirms the conditions | More than two unproven custom blocks without an ADR condition, or any condition of ADR-0012 not met at schematic freeze | Open (exception accepted, ADR-0012) |
| R-20 | WP-006 (Navi benchmark) due at G2 but needs the Navi dev kit. Was L4 x I2 = 8 | - | - | - | chief-architect | WP-006 moved to G3 (plan section 2, architecture section 10) | - | Closed 2026-12-02 |
| R-21 | Navi dev kit price and choice not known until WP-007 reports. Placeholder CAD 250 to 500 (requirements section 9.2) | 3 | 3 | 9 | embedded-linux-engineer; program-manager | List as PR-002 Part C placeholder; price it from opened pages after WP-007 | Quote above CAD 500 | Open |
| R-22 | Lithium safety during bring-up (REQ-409): unattended charging, damaged cells, wrong polarity (REQ-318) | 2 | 5 | 10 | power-engineer; test-engineer | Overlander sack, current-limited supply, fire-safe surface, never unattended; cells part-charged on arrival | Any swelling, heat or smell | Open |
| R-23 | Single approver: every purchase and gate waits for Matthew | 3 | 3 | 9 | program-manager | Batch purchases; split PR-002 so non-RF can go ahead alone; give dates in plan section 5 | An approval older than 7 days blocks a milestone | Open |
| R-24 | Holiday period shipping and review delays between 2026-12-18 and 2027-01-05 (ESTIMATE) | 3 | 2 | 6 | program-manager | Order Part A early in the week of 2026-12-07 | Delivery quoted after 2027-01-05 | Open |
| R-25 | GPL-3.0 reuse of Flipper firmware (O-6) obliges installation information if units are ever given or sold; Flipper hardware files carry no found licence (WP-015) | 2 | 3 | 6 | firmware-engineer; compliance-engineer (WP-021) | ADR-0018 writes the firmware fresh; no Flipper files reused. Closes when Matthew accepts ADR-0018 (architecture section 9, item 4) | Any file copied without a register entry | Open (closes on Matthew's acceptance) |

### Phase 2 additions (R-26 onward, 2026-12-02)

Added from architecture section 10 and the Phase 2 reports. Likelihood and impact are the program-manager's judgement; the owner confirms or re-rates at the next gate.

| ID | Risk | L | I | Score | Owner | Mitigation | Trigger | Status |
|---|---|---|---|---|---|---|---|---|
| R-26 | STM32U585ZIT6 (T1 MCU) stock is thin: 270 units each at Mouser and ST direct, 120 at Avnet Silica, 41,340 at EBV with a 60-unit minimum (aggregator page); Digi-Key 52-week lead; LCSC out of stock. Price is an ESTIMATE (`bom/t1-should-cost.md`) | 3 | 4 | 12 | electrical-lead (FU-02) | Buy the EVT quantity in one order at schematic freeze: 5 boards plus at least 1 spare IC; read the qty-1 price and stock at Mouser.ca and ST direct before then; name a second MCU in the same family as fallback | Stock at both Mouser and ST direct under 100, or no confirmed 6 units by schematic freeze (about 2027-02-26) | Open |
| R-27 | Board area: parts may not fit the 45 x 105 mm outline (X-12, ADR-0012). Fallbacks in order: parts and copper over the coil zone; a second board stacked in the 3.9 mm spare thickness; a wider body, which breaks REQ-351's 50 mm Should and goes to Matthew | 4 | 4 | 16 | pcb-layout-engineer (FU-04); rf-engineer (FU-03); mechanical-engineer | Placement feasibility study before schematic freeze; coupled-coil measurement decides fallback 1; any second board adds cost and one new risk (program rule) | Study cannot place every part within fallbacks 1 and 2 by about 2027-02-12 | Open (red) |
| R-28 | F50: Wi-Fi regulatory domain on T2 and T3 is unproven; root can change the region on stock Linux and no fix is proven (WP-007). REQ-419(c) may need rewording or a radio co-processor. No effect on T1 | 3 | 4 | 12 | embedded-linux-engineer (FU-12); chief-architect; Matthew (O-10) | Carried to the T2 architecture step; ADR-0017 decision rule; Proto-A experiment E1; module survey. O-10 only if ADR-0017's first branch fails | First branch of ADR-0017 fails at the T2 step | Open (carried to T2 step) |
| R-29 | EM4095 (125 kHz front end): lifecycle, price and stock unchecked; BOM line is an ESTIMATE | 3 | 3 | 9 | electrical-lead; datasheet-researcher (FU-13) | Full datasheet and stock check before schematic freeze; discrete front end as fallback (rf-plan D-RF4) | Obsolete, NRND or no distributor stock | Open |
| R-30 | Metal behind the NFC coil zone (behind the display and ferrite) may cut tap reliability and read range (REQ-201, REQ-058; AA-4). Ferrite of at least 34 x 34 mm proposed (rf-plan) | 3 | 4 | 12 | rf-engineer (FU-03) | Coupled-coil measurement with metal behind the ferrite; prove the antenna on the X-NUCLEO-NFC08A1 in Proto-A (conducted or lawful use only, R-13); fallback 1 of X-12 | Tap read fails, or range falls under the REQ-201 limit, in the measurement | Open |
| R-31 | VBUS ESD: no part found that stands off 20 V and clamps 8 kV under the eFuse's 28 V absolute maximum (X-19; REQ-319, REQ-608) | 3 | 4 | 12 | power-engineer (FU-01); electrical-lead (FU-02) | Close at schematic with clamp evidence, or bring a change request to REQ-319's [A] 20 V with the evidence | Not closed at schematic freeze | Open |
| R-32 | T1 BOM at the CAD 220 top: CAD 218.19 per unit at 5 (CAD 1.81 under), CAD 487.32 one-off; 28.5% of value verified (target 80%); ESTIMATE and ASSUMPTION lines are CAD 155.98 of it. Sensitivity CAD 171 to 296; the top figure crosses REQ-010's CAD 264. Architecture additions (interlock and transmit-enable parts, charge-window comparator, VBUS clamp, battery connector, slot contacts) are not yet costed. Replaces R-08 | 4 | 3 | 12 | electrical-lead (WP-025, FU-02); program-manager | WP-025 JLCPCB quotes and LCSC tables; cost every ADR addition before G2; levers: DLC display (-6.16), fewer ESD arrays, board trimmed to 100 mm | Verified unit BOM above CAD 220 (ADR needed above CAD 264) | Open |
| R-33 | Process: two server restarts stopped agents partway during Phase 2 runs (STATUS.md); each was resumed from its transcript. A partial file or lost hand-off block could pass unnoticed | 3 | 2 | 6 | chief-architect | Resume from the transcript; check owned files for partial writes after any restart; commit after each delivered package; hand-off block lists files | Another restart, or a file found cut off | Open |
| R-34 | Tearing: full-region companion writes at a 60 Hz scan can show a seam (architecture section 10) | 3 | 2 | 6 | ui-engineer (FU-11) | Bench test before the companion region is frozen | Visible seam in the bench test | Open |
| R-35 | Gauge accuracy: MAX17048 has no numeric accuracy figure; REQ-306 cannot be proved from the datasheet | 3 | 3 | 9 | power-engineer; test-engineer (FU-06) | Prove REQ-306 on the bench in Proto-A; BQ27220 as alternative (bom note) | Bench error above the REQ-306 limit | Open |
| R-36 | Firmware split unproven: Zephyr non-secure with a custom secure image (ADR-0008) | 3 | 4 | 12 | firmware-engineer (FU-05) | Phase 3 spike on the U5 kit; FreeRTOS fallback | Spike fails or exceeds its time-box | Open |

Red (score 15 or more) after this update: R-13, R-19, R-27 (three; was five). Closed this update: R-01, R-02, R-08, R-17, R-20 (R-09 was already closed in `budget.md`).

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
| O-2 | Accept the 38 team-derived Musts (37 plus REQ-321) | They stay Musts | Phase 1 sign-off (still open per F46) | none on schedule; record answer at G2 | Matthew |
| O-3 | Parity exceptions beyond Q7 | Stay T3 Shoulds | T3 architecture | none for T1 | Matthew |
| O-4 | Product-facing names | Internal terms in docs; no UI strings | before UI strings | UI work (ui-engineer) stalls on strings only | Matthew |
| O-5 | Send the ISED written enquiry (V6); lawyer opinion | No over-the-air use of uncertified radios | first RF purchase; lawyer before RF publication | Unknown ISED reply time; blocks verification of 11 REQs at EVT (R-13) | Matthew |
| O-6 | Reuse Flipper firmware under GPL-3.0 | No Flipper code copied | before MCU firmware work | Firmware work starts original; slower | Matthew; firmware-engineer |
| O-7 | Where RF firmware and schematics live until lawyer review | Nothing RF pushed to the public repo | before RF commits | RF work waits or goes to a private branch | Matthew |

## 4. Review log

| Date | Gate | Reviewer | Notes |
|---|---|---|---|
| 2026-12-02 | Opened (Phase 2 start) | program-manager | 25 risks; 5 red (score 15 or more): R-01, R-02, R-04, R-13, R-19 |
| 2026-12-02 | Pre-G2 update (FU-07, after WP-018) | program-manager | Architecture section 10 applied: 5 closed (R-01, R-02, R-08, R-17, R-20), 2 re-rated down (R-03, R-04), R-19 stays open and red, R-25 closes on Matthew's acceptance of ADR-0018, 11 added (R-26 to R-36). 3 red: R-13, R-19, R-27. Ratings of new risks are program-manager judgement; REV-003 confirms. Not the G2 review itself |
