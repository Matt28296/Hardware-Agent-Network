# RF plan, T1 (architecture level)

- Work package: WP-008. Owner: rf-engineer. Requested by: chief-architect. Date: 2026-12-02. Phase 2 (Architecture).
- Status: **architecture proposal, not a design baseline.** No schematic, no layout, no firmware, no capture or replay code (REQ-422). Nothing is bought. No regulatory limit is quoted as fact: power and duty-cycle numbers wait for WP-014 part 2 (V5).
- Revision 2026-12-02 (REV-003 fix round, R3-F05 and R3-F13, rf-engineer part): sections 12.4 to 12.6 are new; M1, M2, M4, M12 (section 14), the acceptance line in 3.2, the VNA lines in 3.3 and 12.2, D-RF10 and D-RF11 are relabelled so that **no test implies over-the-air use or stimulus into an antenna before a legal basis exists**. Still architecture only (REQ-422).
- Scope: T1, the shared core board. T2 and T3 reuse the same tool-radio block (REQ-419(a)); their Wi-Fi, Bluetooth and cellular modules are pre-certified (REQ-405) and are out of scope here except where they touch coexistence (section 10).
- Rule used throughout: a number without a source tag is mine. "ASSUMPTION" means not read in a source opened during this task. Source tags are defined in section 17.

## 0. Answer in one page

| # | Decision proposed | Why | Open |
|---|---|---|---|
| D-RF1 | **Sub-GHz: one CC1101, one antenna port, matching chosen by BOM population per band group, with a pi network and a switched test connector on the antenna path.** EVT measures a compromise network across 315, 433.92 and 868/915 MHz; fallback is a second CC1101 for 868/915 | TI's reference design gives a different balun and filter for 315, 433 and 868/915 (S-CC Table 21, p.26), so the bands cannot be switched at the chip pins with one switch | Risk RF-R1. Architect picks fallback at the architecture gate if EVT loss is too high |
| D-RF2 | **868 MHz is receive-only in the Canada region, enforced in MCU firmware (REQ-400, 419).** Hardware cannot enforce it (same transceiver, same network as 915) | WP-014 section 9 item 6; REQ-050 | Firmware rule, not an RF-hardware feature |
| D-RF3 | **NFC: ST25R3916 family (as WP-015), coil 28 x 28 mm on the antenna flex, 3 to 4 turns, 0.6 to 1.0 uH (estimate), 0.3 mm ferrite sheet at least 34 x 34 mm** (the concept's 20 x 30 mm sheet is too small) | AN5276 gives 200 to 1500 nH and an 8 to 17 MHz EMC cutoff (S-AN5276); ferrite behind the coil is needed near metal (S-TDK, S-WE) | REQ-058's 30 mm for a card is at risk (section 6) |
| D-RF4 | **125 kHz: EM4095 reader IC (candidate, replaces the "discrete" BOM line) with a wound 100 to 150 uH coil, not a printed flex spiral.** A printed 28 mm spiral on flex has Q about 2 (my estimate), a wound coil about 20 | EM4095 is a complete 125 kHz reader front end that can also modulate for writable tags (S-EM-FS); coil guidance in S-EM-AN404 | EM4095 needs 5 V (S-EM-FS pin list); lifecycle and price unchecked. Tag emulation needs a separate FET (section 5) |
| D-RF5 | **Chip detection: slot switch for insertion plus ST25R3916 wake-up (amplitude or phase) for taps.** | REQ-219, S-ST3916 | Average current is a budget item for power-engineer |
| D-RF6 | **IR: 940 nm emitter at 100 mA burst, 38 kHz receiver, window at least 80 percent transmissive at 940 nm [A].** Margin at 5 m is only about 4 to 7 dB before window loss | S-TSAL, S-TSOP | Window material test |
| D-RF7 | **Coexistence is by time, not by filtering:** an MCU radio arbiter allows only one of {NFC field, 125 kHz field, Sub-GHz TX} at a time. 13.56 MHz x 32 lands exactly on 433.92 MHz (section 10) | Arithmetic, section 10.2 | Firmware (WP-020) |
| D-RF8 | **Conducted-test setup with a shielded box, wall attenuators and a leakage threshold of -70 dBm EIRP at 1 m (proposal).** Whether a tag read inside a shielded box satisfies REQ-417 needs compliance-engineer's written view | REQ-417, 420; WP-014 section 7 row 6 | **Time-critical (F47)** |
| D-RF9 | **Over-the-air route R2 for Proto-A: ELATEC TWN4 MultiTech 2 LF HF** (125 kHz and 13.56 MHz reader; the module datasheet lists CE/RED, FCC, IC; the desktop product page links only an EU declaration). No certified Sub-GHz module found that fits capture and replay; use a receive-only SDR. **Priced in 12.4: about CAD 200 to 330 goods (ASSUMPTION on exchange rate)** | S-ELATEC; S-ELATEC-PG; S-AIO; S-BCI; WP-014 section 8 | FCC ID and IC number for the exact part number are not in any page I opened; compliance-engineer to get them **before** purchase. If there is no IC number, it is not an R2 device in Canada |
| D-RF10 | **Measurement route in three tiers (12.4):** Tier 0 works under REQ-417 as written (LCR meter on the coils as components, conducted network measurements, a passive T1-geometry coil coupon picking up the field of a certified reader used inside its grant). Tier 1 (VNA stimulus into coils and antennas inside the shielded box) and Tier 2 (tag reads by the T1 board inside the box) wait for **two named rulings** in WP-014 part 2 | R3-F05; REQ-417 last sentence | Rulings A and B (12.4). FU-03 part 1 may start now, part 2 waits |
| D-RF11 | **Interlock gets a third state, BOX (12.5):** antenna state sensed as OPEN, LOAD, BOX or FAULT; BOX is used only by TX-table rows that the compliance ruling marks `box-only`, and until such a row exists BOX grants nothing | R3-F13; ADR-0014 decision 3 | firmware-engineer's table schema and naming win; compliance-engineer's ruling B |

## 1. Radio inventory and block diagram

| Radio | Band | Chip (candidate) | Direction | Domain | Legal status now (Canada, WP-014) |
|---|---|---|---|---|---|
| Sub-GHz | 300 to 348, 387 to 464, 779 to 928 MHz (chip range) | CC1101 | RX and TX | MCU only (REQ-419) | RX allowed with conditions (row 14); OTA TX on hold (row 9); conducted TX allowed with conditions (row 6) |
| NFC | 13.56 MHz | ST25R3916 or 3916B | reader field, emulation | MCU only | OTA hold for uncertified hardware (row 10); conducted or shielded only (REQ-417) |
| LF RFID | 125 kHz | EM4095 (or discrete) | reader field, emulation | MCU only | same as NFC (row 10) |
| IR | 940 nm | LED plus TSOP-class receiver | TX and RX | MCU only | allowed (row 13); not radiocommunication |
| 2.4 GHz | 2.4 GHz | STM32WB55 on-chip radio (F48) | none planned on T1 | MCU | uncertified if chip-down: stays off (REQ-400 default deny) |

```mermaid
flowchart LR
  MCU[MCU domain: region lock, TX table, arbiter] -->|SPI, GDO| CC[CC1101]
  MCU -->|SPI, IRQ| NFC[ST25R3916]
  MCU -->|enable, demod, mod| LF[EM4095 + emulation FET]
  MCU -->|PWM 38 kHz| IRT[IR LED driver]
  IRR[38 kHz IR receiver] --> MCU
  CC --> BAL[balun + matching per band group]
  BAL --> PI1[pi network P1]
  PI1 --> TP1[switched test connector]
  TP1 --> ANT1[Sub-GHz antenna, top-right corner]
  NFC --> EMC[EMC filter + matching, footprints]
  EMC --> TP2[coil test pads]
  TP2 --> L13[13.56 MHz coil, 28 mm]
  LF --> LCOIL[125 kHz wound coil, series R, CRES]
  L13 --- FER[ferrite sheet >= 34 x 34 x 0.3 mm]
  LCOIL --- FER
  WB[STM32WB55 RF pin] --> PI2[pi network P2 to 50 ohm termination, no antenna]
```

Pi-network footprints (0 ohm or not fitted at first) sit on every antenna path: P1 on the Sub-GHz antenna feed, P2 on the WB55 RF pin, and the equivalent series and parallel footprints in the NFC matching and LF resonant networks (sections 4 and 5). The IR path has none.

## 2. Legal gating applied to this plan

- Buying any Sub-GHz, NFC or 125 kHz part needs check V1b logged on the day and Matthew's sign-off (REQ-404). This plan buys nothing.
- No over-the-air transmission from an uncertified radio until compliance-engineer records the legal basis (REQ-417). A reader emits a field, so NFC and 125 kHz reading are covered too. Receive is not covered.
- TX limits table (WP-014 part 2) is the only source for channels, power and duty cycle. Everything numeric about transmit in this file is a **hardware capability** from a datasheet, not a permission.
- Rolling-code, hopping-code, encrypted and vehicle-key protocols, relay, and continuous or swept carriers over the air are barred in every band (REQ-084, 402, 404, 420). Nothing in this plan needs them. The only continuous carrier is the lab test mode, conducted only (section 12).
- A VNA port, a signal generator and any other source that can transmit are used only into a load, an attenuator or the conducted input of the device under test, **never into an antenna or coil**, until WP-014 records a legal basis for that use (REQ-417, last sentence). In this file a coil on a board is an antenna. Every VNA, generator or reader-stimulus line below is tagged with its tier (12.4) so the dependency is visible.
- Phases: Proto-A and EVT radio work is **conducted or shielded only** until V4 and V6 close, except certified modules used within their grant (route R2, section 13).

## 3. Sub-GHz (CC1101)

### 3.1 Band plan, Canada region

| Band group | Channel region used | Chip range | RX | TX | Basis and note |
|---|---|---|---|---|---|
| 315 MHz | about 315 MHz | 300 to 348 MHz (S-CC Table 3, p.8) | yes, free tuning, REQ-418 applies | **candidate, subject to WP-014 part 2** | Conducted only in Proto-A (REQ-404 table note). Band is commonly used by keyless entry (ASSUMPTION, general knowledge) |
| 433 MHz | about 433.92 MHz | 387 to 464 MHz (lower limit 392 MHz with a 27 MHz crystal, S-CC Table 3) | yes | **candidate, subject to WP-014 part 2** | same note |
| 868 MHz | about 868 MHz | 779 to 928 MHz | yes | **receive-only** | WP-014 section 9 item 6; REQ-050 |
| 902 to 928 MHz | about 915 MHz | 779 to 928 MHz | yes | **candidate, subject to WP-014 part 2** | same note. 868 and 915 share one matching network in TI's design (S-CC Table 21) |
| 348 to 387 and 464 to 779 MHz | none | not covered | no | no | Outside the chip. Not needed by REQ-050 |

Fixed-code only for any retransmission (REQ-084); view-only for the rest. The frequency analyser (REQ-052, +/-50 kHz [A]) is receive only.

### 3.2 Front end

- Chip facts used (S-CC): bands as above (Table 3, p.8); balanced RF_P and RF_N with an on-chip RX/TX switch, so no external RX/TX switch (Sec. 7.2, p.23); 26 to 27 MHz crystal, +/-40 ppm total (Table 13, p.18); reference design matched for 50 ohm, SMA replaceable by the antenna (Sec. 7.7, p.24).
- Matching networks (S-CC Table 21, p.26): the balun and filter parts differ by band. Examples: C121 = 6.8, 3.9, 1.0 pF and L121 = 33, 27, 12 nH for 315, 433 and 868/915 MHz. The 315 and 433 networks use L121, L131, C121, C131; the 868/915 network adds L122, C122, L132. **One balun cannot serve all three by switching at the chip pins.** The table's footnote on L124 is ambiguous in my extraction; layout must use the full table from the datasheet, not my summary.
- Architecture options for covering all three bands (REQ-050 is Must on all tiers):

| Option | What | Cost and size | Performance | Verdict |
|---|---|---|---|---|
| A | One CC1101, one network, BOM-selected per build, plus EVT trial of a compromise network | lowest | unknown loss at the far bands; EVT measures it | **Baseline for EVT** |
| B | Two CC1101: one for 315 and 433, one for 868/915, each with its own network and the shared crystal or two crystals | +1 chip (CC1101 about CAD 2.79 at LCSC to 7.38 at Digi-Key per WP-015), +4 x 4 mm, +1 chip select | best match per group; two bands can be monitored at once | **Fallback**, decide at the architecture gate if A fails |
| C | One CC1101 and differential-side RF switches | switch loss and symmetry at 300 to 930 MHz | risky; not evaluated | Not recommended |
| D | CC1101 module per band group | module cost and size | modules from TI-type references are not certified (section 13) | Proto-A only |

- Acceptance for A on EVT: **antenna S11 on the VNA, measured at the pi network input with the chip unpowered; needs WP-014's legal basis for VNA stimulus into an antenna (ruling A, 12.4), taken as Tier 1 inside the shielded box.** Target: -10 dB or better in the band of the populated network and -6 dB or better across the compromise network's bands [A]. If the compromise network misses by more than 6 dB at either far band, take option B. Before ruling A the acceptance is **not claimed**; what can be measured is conducted only: the matching network and balun from the chip side into a 50 ohm load or reference termination at the switched u.FL (no antenna attached), and the antenna S11 stays "unmeasured" in the record (12.4 fallback).
- Harmonics: TI reports radiated harmonics for the reference design at maximum power: 433 MHz 2nd -49 dBm, 3rd -40 dBm; 868 MHz -47 and -55 dBm; 915 MHz -50 and -54 dBm (S-CC p.16, CW). Conducted values were not readable in my extraction. Design response: keep TI's low-pass filter, add one optional extra LC low-pass footprint per path (not fitted), and set the target after measurement. Target [A]: conducted 2nd and 3rd harmonic at least 10 dB lower than TI's figures; the real limit comes from WP-014 part 2.
- Optional 169 MHz filter (C126, L125 with C125, S-CC Sec. 7.5, p.24) is an ETSI measure for 868/915; footprint only, not fitted.
- Power control: only PATABLE values listed in the TX table are reachable; firmware whitelist (REQ-400). Reference points from TI at the datasheet's maximum: +10 dBm at 315 and 433, +12 at 868, +11 at 915 (S-CC Table 10, p.16); Flipper reference -20 dBm (requirements section 8.2, F30). Optional 3 dB pi-pad footprint in the antenna path as a hardware backstop, not fitted; it also costs 3 dB of receive sensitivity, so populate only if EVT shows the lowest allowed PATABLE step is still above the table limit (ASSUMPTION: the lowest step is far below the table limit; the datasheet's PATABLE steps for 315 and 433 were not in my extract).
- Crystal and frequency accuracy: +/-40 ppm is +/-12.6 kHz at 315 MHz, +/-17.4 kHz at 433.92 MHz and +/-36.6 kHz at 915 MHz (my arithmetic from Table 13). REQ-052's +/-50 kHz is therefore mostly consumed at 915 MHz. Use the chip's frequency-offset estimate and trim register (S-CC Sec. 14.1, p.36) and a one-time factory trim measured against the SDR on EVT. Not supported for ASK or OOK (same section): the analyser reads carrier frequency on a FSK reference signal only [A].
- Sensitivity references (S-CC Sec. 4.2, Table 7, p.12): -111 dBm (315, 2-FSK, 1.2 kBaud), -112 dBm (433 and 868/915, GFSK), -116 dBm at 433 MHz and 0.6 kBaud. EVT target [A]: within 3 dB of these with the board's own supply and display running, measured by the conducted method in section 12.
- Receiver protection: absolute maximum RF input +10 dBm (S-CC Table 1, p.8). Every conducted test chain has at least 20 dB of attenuation in front of any instrument.
- Wake-on-radio is available (0.5 uA sleep with WOR, S-CC p.9) and is a candidate for background scanning; any background receive is subject to REQ-418 and REQ-464.

### 3.3 Antenna

- Quarter wavelength is 238 mm at 315, 173 mm at 433.92 and 82 mm at 915 MHz (my arithmetic). The device is 108 x 50 mm, so the antenna is electrically small at 315 and 433 MHz. Expect efficiency well below that of a full-size whip (ASSUMPTION: about -6 to -12 dB; to be measured).
- Proposal: one printed meander monopole in the top-right corner (concept keep-out), fed through the pi network P1 and a **switched u.FL test connector** (the connector breaks the antenna path when a probe is plugged in, so every chain can be measured conducted without the antenna). One antenna, resonant near 433 MHz, matched per build; an end-fed half-wave behaviour near 868 to 915 MHz is a possibility (ASSUMPTION, general RF practice) that the pi network can help with.
- Initial keep-out for mechanical and layout (ASSUMPTION, refined on EVT with the VNA): 35 x 15 mm in the top-right corner with no copper on any PCB layer under the radiating part, no metal, metal-filled or carbon-filled material above it (REQ-353), no display frame or FPC within 10 mm, battery not under it, clear of the IR emitter by at least 10 mm.
- Enclosure: PETG or ASA, no conductive coating, no metallised finish over the keep-out. Dielectric loading by the shell detunes a small antenna, so tune with the shell on.
- Antenna efficiency cannot be measured over the air before V4 and V6 (REQ-417). S11 and the Wheeler-cap method with the VNA (ASSUMPTION: known technique, no source opened) drive the antenna, so both are **Tier 1 (ruling A, inside the shielded box)**; an accredited lab (route R5) is the later route for efficiency. Before ruling A, Zone A is frozen at the full **15 mm depth** in the board-area study (12.4, X-18 fallback), not the 12.5 mm [A] of ADR-0015.

## 4. NFC 13.56 MHz (ST25R3916 family)

### 4.1 Chip and front-end architecture

- Facts (S-ST3916, a distributor product page, not the datasheet): up to 1.6 W differential output power; core supply 2.4 to 5.5 V; NFC-A/B reader to 848 kbit/s, NFC-F reader to 424, NFC-V to 53; NFC-A and NFC-F card emulation; low-power capacitive sensor and amplitude or phase wake-up; SPI to 10 Mbit/s, 512-byte FIFO.
- Antenna design rules from ST's AN5276 (S-AN5276, ST25R3916/3917/3920): coil inductance 200 to 1500 nH (Sec. 5.2, p.25); one-stage EMC low-pass, series L and parallel C, cutoff 8 to 17 MHz and not in 13 to 14 MHz (Sec. 3.3, p.12); inductor ESR below about 1 ohm for high power; antenna Q must exceed the system target Q, damping resistor lowers it (Sec. 3.6, p.13); 106 kbit/s type A needs Q of 41 or less, worked example Q = 8 with R_Q = 820 ohm (Sec. 4.3, pp.18 to 19); receive input at most 3 Vpp, 2.8 Vpp recommended (Sec. 3.5, p.13); keep the antenna away from batteries, displays and large ground planes (Sec. 5.1, p.20).
- Power control is by matching impedance, driver output resistance (register 0x28) and regulator voltage (S-AN5276 Sec. 3.2, p.10). The device does not need 1.6 W: a chip sits 1 to 3 mm from the coil (REQ-202). Target [A]: matched for about 5 ohm to 10 ohm at the driver (ASSUMPTION), field set by firmware to the lowest level that passes the tap test (section 6), which also minimises leakage and battery draw.
- Footprints on the NFC path: EMC L and C pair, series C_S, two parallel C_P, damping R, and an R_Q footprint at the antenna pins (S-AN5276 Secs. 3.3, 3.4, 4.3); 2-pad VNA access with ground; the antenna flex connector. Automatic antenna tuning exists in the family (S-ST3916 page); not planned for T1.
- Crystal: 27.12 MHz (WP-015 line 12; ASSUMPTION, not confirmed in a datasheet I opened).
- Lifecycle: the B variant is listed not recommended for new designs at Mouser and out of stock until 2028 at Digi-Key (STATUS, WP-015). The ST25R3918 (S-ST3918, DS13490 Rev 7, April 2026, "in full production") is a sibling. Its excerpt lists NFC-A/B reader, NFC-V reader and NFC-A/F card emulation but **no NFC-F reader**; REQ-055 needs FeliCa, so do not substitute without reading its datasheet. ASSUMPTION: electrical differences (supply 2.6 to 5.5 V, VDD_RF regulator limited to 85 mArms, S-ST3918 Sec. 4.2.9) also apply to the 3916.

### 4.2 Coil size, flex and ferrite (for mechanical-engineer and industrial-designer)

Concept geometry: chip 24 x 30 x 2.6 mm in a side slot (ASSUMPTION in the concept), flex 30 x 30 mm (WP-015 line 14), ferrite 20 x 30 x 0.3 mm (concept).

| Item | Proposal | Basis |
|---|---|---|
| NFC coil | 28 mm outer, 3 to 4 turns, trace 0.3 mm, space 0.3 mm, on the 2-layer flex | Estimated 0.6 to 1.0 uH (modified Wheeler, K1 = 2.34, K2 = 2.75; ASSUMPTION, formula from memory) which sits inside 200 to 1500 nH (S-AN5276 p.25). Measure on EVT; tune with C_S and C_P |
| Coil position | centred under the chip's tag, aligned within +/-2 mm of the slot centre | ASSUMPTION |
| Chip-to-coil gap (slot floor thickness plus shell) | 3 mm or less | ASSUMPTION; metal and distance both cut range (S-TDK) |
| Ferrite | 0.3 mm sintered or flexible sheet, **at least 34 x 34 mm** (coil plus 3 mm each side), between coil flex and PCB or battery | S-TDK p.7: make shield and loop as large as the layout allows; no overhang figure given, so 3 mm is mine. S-WE: WE-FSFS 364 has mu' 120 and mu'' 2 at 13.56 MHz, 0.1 to 0.3 mm, squares of 60 and 120 mm (cut to size: ASSUMPTION it can be cut) |
| Ferrite material | mu' 45 to 120 with mu'' about 1 to 2 at 13.56 MHz | S-TDK pp.4, 6 (IFL04 45 and 1.1; IFL05K 50 and 1.5; IFQ06 55 and 2.0); S-WE |
| Copper under the coil | none on any PCB layer in the 34 x 34 mm zone (preferred) | S-WE: a conductive surface near a coil lowers inductance and detunes; S-TDK Table 1: with metal behind, range falls 39 to 59 percent even with the sheet |
| Battery | not behind the coil zone | S-AN5276 Sec. 5.1 (batteries detune); S-TDK |
| Marked NFC area on the shell | the coil footprint plus 2 mm | REQ-201 "anywhere on the marked area" |

The concept's ferrite (20 x 30 mm) cannot cover a 28 mm coil, let alone the second coil. **Mechanical-engineer to enlarge the shelf to at least 34 x 34 mm.**

## 5. 125 kHz (EM4095 candidate)

- EM4095 facts (S-EM-FS, fact sheet only; the full datasheet 4095-ds.pdf was not opened): carrier 100 to 150 kHz; PLL adapts the carrier to the antenna's resonance; modes SHD (sleep, 1 uA), MOD (OOK 100 percent via bridge driver, or AM with adjustable index via single-ended driver), DEMOD_OUT; compatible with writable tags EM4450 and EM4205/4305; SO16; -40 to +85 C; pin list shows two +5 V pins and "USB compatible power supply range". ASSUMPTION: 5 V supply needed; power-engineer to confirm from the full datasheet.
- Coil and resonance (S-EM-AN404): inductance usually 300 to 800 uH; worked example 725 uH, Q 40, CRES 2.2 nF, overall practical Q about 10 to 15, series resistor RSER 33 ohm cuts antenna current from 315 to about 120 mA; keep peak antenna current under 250 mA; demo board LA = 120 uH, RSER 15 ohm, about 11 cm range (that board's own antenna; not comparable to T1). Resonance f0 = 1/(2 pi sqrt(L C)); 131 uH needs about 12 nF in total after CDV1 and CDV2 (my arithmetic).
- **Printed spiral is not suitable.** A 28 mm outer, 0.1 mm track and space, two-layer flex spiral gives about 77 to 158 uH but 37 to 56 ohm of copper resistance, so Q at 125 kHz is about 2 (my estimate, 18 um copper, modified Wheeler; ASSUMPTION). A wound air-core coil of about 60 turns of 0.15 mm wire, 25 mm mean diameter, is about 131 uH (Wheeler multilayer, ASSUMPTION) and about 5 ohm, Q about 22. **Proposal: a wound or purchased coil on the flex or glued behind it, with pads on the flex for it, 100 to 150 uH, 3 to 4 mm thick.** The concept's total thickness (24 mm) has room; mechanical-engineer to confirm.
- Supply noise: filter the 5 V LF supply to below about 20 kHz and raise the AGND capacitor from 220 nF toward 1 uF (S-EM-AN404 Secs. 3.2, 3.3). This is a power-engineer item (DECISIONS NEEDED).
- Emulation (REQ-060, EM4100 and H10301) is **not** done by the EM4095: use an MCU-driven FET that detunes or loads the coil while the reader is in SHD (ASSUMPTION: SHD leaves the driver high impedance; check the full datasheet). Footprint only on EVT.
- Writing blanks (REQ-060): AM modulation exists; which blank types work is for security-engineer (WP-011) and the full datasheet.
- Coil-to-coil: the 13.56 MHz field at up to 1.6 W will induce a voltage in the LF coil. Required: input clamps and a series element at the LF coil terminals, and an EVT measurement of the induced voltage with the scope while the NFC field is on (conducted or shielded, section 12).
- Stack order proposal: chip, slot floor, NFC flex coil, LF coil, ferrite, shelf, PCB. An LF coil under the NFC loop detunes it somewhat; measure S11 of the NFC coil with the LF coil connected and open. ASSUMPTION: LF coil self-resonance is far below 13.56 MHz, so it acts as a capacitor there.
- Fallback: a discrete front end as in WP-015 line 13 (ESTIMATE CAD 2.50). The EM4095 price and lifecycle are not checked (sourcing-scout).

## 6. Read range and tap reliability

### 6.1 Targets

| Item | Requirement | Plan target | Risk |
|---|---|---|---|
| Card-size ISO 14443A card read range | REQ-058: at least 30 mm [A], Should | 20 mm or more is the expected result with a 28 mm coil (ASSUMPTION); 30 mm is a stretch | **High.** TDK's 50 x 50 mm loop reads 32 to 49 mm with no metal and 13 to 30 mm with metal behind it (S-TDK Table 1, one commercial reader). A 28 mm loop is smaller. Ask the architect to keep 30 mm as [A] and measure |
| 25 mm round tag read range | REQ-058: at least 10 mm [A] | 10 mm with margin | Low to medium |
| Chip tap | REQ-201: 99 of 100 taps recognised within 1 s anywhere on the marked area | see 6.2 | Medium; depends on gap and ferrite |
| Chip in slot | REQ-200, 202 | read within 1 s of insertion, 100 percent in slot | Low |
| 125 kHz EM4100 card or fob | no range requirement | report the measured range; target 20 mm or more [A] | Wound coil needed (section 5) |

### 6.2 Tap statistics

100 clean taps only show 97.0 percent as a 95 percent lower bound; 99 of 100 shows 95.3 percent (Clopper-Pearson, my calculation). To show 99 percent with 95 percent confidence needs 299 taps with no failure (rule of three, 3/0.01 = 300). **EVT screening: 100 taps per chip type. DVT formal: 300 taps with zero failures per chip type.**

### 6.3 Method (test-engineer; shielded or certified-reader route only until REQ-417 is met)

- Fixtures: PETG jig with standoffs in 1 mm steps and an x-y offset plate; chips and tags from REQ-208 (NTAG215 class in printed shells), an ISO 14443A ID-1 card, a 25 mm round tag. Position the tag, not the device, so the device stays in the shielded box.
- Read range: maximum distance with 10 of 10 reads at the centre, then at +/-10 mm offsets. Record the field level used.
- Tap: 100 or 300 approaches at random positions inside the marked area, hand speed about 0.3 m/s [A], success means REQ-200 recognised in 1 s, the log read after the run.
- Calibration (optional, DVT): ISO/IEC 10373-6 calibration coil (S-AN5276 Sec. 7.3) with the scope.
- **The legal route is the blocker.** Reading a tag in a shielded box is not "conducted into a load" in the plain sense; the WP-014 definition of radiocommunication is propagation in space without an artificial guide (WP-014 section 7 row 6), and a coupled coil is not guided. Compliance-engineer must state in writing whether a shielded-box tag test is covered by REQ-417 (DECISIONS NEEDED 1). If not, EVT cannot test REQ-058, 200, 201, 202, 206, 214 and 215 until V4 and V6 close (REV-002 F47); Proto-A uses route R2 (section 13).

## 7. Low-power chip detection (REQ-219, Should)

| Layer | Method | Idle cost | Notes |
|---|---|---|---|
| 1 | Slot switch (mechanical lever, tact switch or optical interrupter at the slot throat) wakes the MCU, which turns the NFC field on and reads | 0 RF, a pull-up | Detects insertion only. REQ-219 allows a slot sensor. Needs mechanical-engineer to provide the lever. REQ-220's reserved "detect" contact is for later active chips, not this |
| 2 | ST25R3916 wake-up: periodic amplitude or phase measurement of the antenna, scheduled by a low-power RC oscillator and a wake-up timer (S-ST3916 page; community thread S-ST-COMM says both are inductive) | duty-cycled; current figure not in a source I opened | For taps. ST25R3918 sibling: timeouts 10 to 800 ms, 100 ms default, 600 nA power-down typical at 5 V (S-ST3918 Secs. 2.2.9, 4.2.3, 4.2.9; ASSUMPTION it applies to the 3916) |
| 3 | Capacitive sensor (S-ST3916 page: detects a card without turning on the field) | lowest | Needs a sensing electrode on the flex; it also detects a hand (poster's view in S-ST-COMM, unconfirmed). Evaluate on EVT with a spare pad; ST application note not opened |

- Proposed budget [A]: average chip-detect current at most 50 uA, set with power-engineer from the standby budget; false wake rate at most one an hour in a pocket [A]. Measure with a microamp-capable meter or a shunt and scope; the PR-001 power meter is not microamp-class (ASSUMPTION), so test-engineer needs a suitable meter.
- Layers 2 and 3 emit or sense with the antenna in short bursts. Treat wake-up bursts as field emissions for REQ-417 (ASSUMPTION: the amplitude and phase methods pulse the carrier; AN4985 for the 3911B is the likely description and was not opened).
- The wake-up reference drifts with temperature and with the battery nearby; firmware recalibrates on each boot and on a timer (firmware-engineer).

## 8. Infrared (REQ-063, 064)

- Receiver: 38 kHz module, TSOP38238-class. Distributor listing (search title, not opened): 950 nm, 45 m range, 2.5 to 5.5 V. Family datasheet for the sibling TSOP21/23/25/41/43/45 series (S-TSOP, opened; **not** the 382xx datasheet): minimum irradiance Ee min 0.12 to 0.25 mW/m2, 45 m with a TSAL6200 at 200 mA, half-sensitivity angle +/-45 degrees, supply 2.5 to 5.5 V, optional 100 ohm and 0.1 uF at the supply. ASSUMPTION: the 382xx values are similar.
- Emitter: TSAL6200, 940 nm, 15 mW/sr (test current not stated), half-intensity angle 17 degrees, 100 mA average forward current (S-TSAL, a distributor page). VSLY5850 (S-VSLY, opened) is 850 nm, 600 mW/sr typical at 100 mA, +/-3 degrees; it is off the receiver's 940 to 950 nm peak and too narrow to aim, so it is not proposed.
- Link budget at the TSAL6200's 15 mW/sr (my arithmetic, E = Ie / d squared): irradiance 0.60 mW/m2 at 5 m, 1.67 at 3 m. Range at Ee min of 0.25 and 0.12 mW/m2 is 7.8 m and 11.2 m. **Margin at 5 m is 3.8 dB (worst case) to 7.0 dB, before window loss and aiming error.** REQ-064 (5 m, Should) is met on paper with little spare.
- Proposal: one 940 nm emitter at 100 mA in 38 kHz bursts, footprint for a second in parallel (+3 dB); IR window at least 80 percent transmissive at 940 nm [A] (measure the acrylic; the material is the industrial designer's choice) and no more than 2 mm thick [A]; emitter and receiver behind the same window in the top-right corner with the emitter at least 10 mm from the Sub-GHz antenna feed [A].
- Learning range: not a requirement; target 3 m from a typical remote [A].
- Edge control: gate resistor on the LED FET to slow edges; separate local decoupling; IR TX is not run during Sub-GHz receive (arbiter, section 10).
- Test (REQ-064): 5 m, line of sight, a typical TV or a reference IR receiver, 20 of 20 commands at 0 and +/-15 degrees; and a lower-level test with a calibrated attenuator (neutral-density filter, ASSUMPTION) to measure margin.

## 9. 2.4 GHz (STM32WB55 on-chip radio, F48)

- ST product page (from REV-002 F48): 2.4 GHz, Bluetooth LE 5.4, 802.15.4, up to +6 dBm. ASSUMPTION: WP-015's STM32WB55RGV6 has the same radio (page not opened for that variant).
- T1 has no Bluetooth requirement (Table 8.2a). Placed chip-down, the radio is an uncertified transmitter; REQ-400 default deny keeps it off while the TX table has no 2.4 GHz row.
- Plan: if WP-019 keeps the chip, put a pi network P2 on its RF pin into a 50 ohm termination with no antenna, never enable the radio in firmware, and keep it out of the antenna keep-outs. ASSUMPTION: the RF pin may be left terminated; the WB55 datasheet was not opened.
- Certified alternative (S-WB5): **STM32WB5MMG** module, LGA86 7.3 x 11 mm, contains the WB55VGY, +6 dBm, FCC ID YCP-STM32WB5M001 (Rev Y), ISED 8976A-STM32WB5M01 (Rev Y), CE marked (Sec. 11 Table 6). Integrated antenna: no metal in its near field, large ground plane with vias about 2 mm apart, no tracks to its right side (Sec. 6.2). The grant text says co-located simultaneous transmitters need multi-transmitter evaluation (KDB 996369, a US procedure). Whether this module alone is certifiable in our product is for compliance-engineer. WP-019 decides the MCU.

## 10. Coexistence

### 10.1 Which radios may run at once (MCU arbiter, firmware owns it, WP-020)

| | NFC field | 125 kHz field | Sub-GHz TX | Sub-GHz RX | IR TX | 2.4 GHz |
|---|---|---|---|---|---|---|
| NFC field | - | no | no | **no by default** (433.92 and 867.84 MHz collision, section 10.2) | allowed | off |
| 125 kHz field | no | - | no | allowed after check | allowed | off |
| Sub-GHz TX | no | no | - | n/a | no (supply droop) | off |
| Sub-GHz RX | no by default | allowed after check | n/a | - | no during bursts | off |
| IR TX | allowed | allowed | no | no during bursts | - | off |

"Allowed after check" means allowed once EVT desense measurements pass (10.3).

### 10.2 Harmonic collisions (my arithmetic)

| Source | 315 MHz | 433.92 MHz | 868 MHz (RX only) | 902 to 928 MHz |
|---|---|---|---|---|
| 13.56 MHz NFC carrier | 23x = 311.88 (3.1 below) | **32x = 433.92 (exact)** | 64x = 867.84 (0.5 below) | 67x = 908.52, 68x = 922.08 |
| 27.12 MHz NFC crystal (ASSUMPTION) | 12x = 325.44 | **16x = 433.92 (exact)** | 32x = 867.84 | 34x = 922.08 |
| 26 MHz CC1101 crystal | 12x = 312.00 (3.0 below) | 17x = 442.00 | 33x = 858.00 | 35x = 910.00 |
| 32 MHz WB55 oscillator (ASSUMPTION) | 10x = 320.00 | 14x = 448.00 | 27x = 864.00 | 29x = 928.00 |

The 13.56 MHz EMC filter (8 to 17 MHz cutoff) attenuates a 32nd harmonic, but a square-wave driver and a 1.6 W capability make it worth measuring. Mitigation by time (arbiter) and by filter; do not assume it is fine.

### 10.3 Desense sources and EVT checks

| Source | Concern | Rule or check |
|---|---|---|
| Switching regulators (WP-005) | harmonics and burst-mode ripple into Sub-GHz and the LF supply | fixed-frequency or forced-PWM while any radio is active; power-engineer states fsw and the harmonics at 315, 433.92, 868, 915 MHz |
| Display and backlight PWM, SPI or MIPI | clock harmonics, backlight PWM near 125 kHz multiples | route away, spread PWM off 125 kHz, check LF noise |
| SoC and MCU clocks (WB55 32 MHz, 26 and 27.12 MHz crystals) | spurs, table 10.2 | keep crystals and their traces away from RF paths and keep-outs |
| USB (T1 USB 2.0 and charging) | noise on VBUS | ferrite and filter at VBUS |
| IR LED pulses | supply droop and 38 kHz harmonics | local decoupling, slow edges |
| NFC field on | harmonics at 433.92 and 867.84 MHz | measure CC1101 RSSI noise floor with the field on into the dummy load; pass if desense is 3 dB or less [A] |
| 125 kHz field | induced voltage in the NFC coil and v.v. | scope the induced voltage; add clamps |
| Battery charger | switching noise and cell proximity | no charge during a read test |

### 10.4 2.4 and 5 GHz (T2 and T3, for later)

None of 315, 433.92, 868.3 or 915 MHz has an integer harmonic inside 2400 to 2483.5 MHz (my arithmetic); 6 x 915 = 5490 MHz and 6 x 868.3 = 5210 MHz land in the 5 GHz Wi-Fi range at a high harmonic order. The certified module grants and co-location rules apply (section 9).

## 11. RF layout rules for pcb-layout-engineer (constraints, not a layout)

1. **Stackup:** 4 layers (WP-015 assumes JLCPCB 4-layer): L1 RF and signals, L2 unbroken ground, L3 power, L4 signals. No power or signal splits under any RF part, matching network or the Sub-GHz feed. The RF feed is a controlled-impedance 50 ohm line on L1 referencing L2; width from the fab's stackup, not my guess.
2. **CC1101:** follow TI's CC1101EM reference layout closely; top layer for signals with open areas filled with ground and tied with several vias; exposed pad to the bottom ground with several vias; each decoupling capacitor next to its pin with separate vias; keep sharp-edged digital traces away from XOSC_Q1 and the crystal; solder-paste coverage under 100 percent (S-CC Secs. 7.8 and 4.9, pp.20, 26 to 27).
3. **Matching networks:** footprint sets for the 315, 433 and 868/915 values of S-CC Table 21, all 0402, selectable by population (0 ohm or not fitted); pi network P1 at the antenna feed; optional extra low-pass and 3 dB pad footprints; no 0201.
4. **Test connector:** a switched u.FL (or equivalent) in series between P1 and the antenna, one per chain (Sub-GHz and, if kept, WB55 P2). Mark it on silkscreen. Add ground-ringed probe pads on the CC1101 side of the network.
5. **Zones:** Zone A, top-right corner: Sub-GHz antenna, IR emitter and receiver, nothing else. Zone B, under the chip slot: NFC and LF coils, ferrite, copper-free. Zone C, the rest: switching regulators, charger, display driver, MCU. Switching regulator inductors at least 15 mm from Zone A feed and from Zone B [A] and on the opposite end of the board from Zone A if the outline allows.
6. **NFC:** EMC filter and matching close to the RFO pins, symmetrical differential routing, short, with a ground guard; RFI divider traces away from SPI and clocks; the 27.12 MHz crystal and its load capacitors close to the chip and away from the coil pads; FPC connector near the flex exit; route the coil flex out the nearest board edge. The NFC driver current return must not run under RF paths. All values from S-AN5276 Secs. 3.3, 3.4, 5.1 (batteries, displays and large ground planes away from the antenna).
7. **125 kHz:** 100 nF DVDD to DVSS next to the chip; capacitors on DC2, AGND and DMOD_IN on a dedicated ground trace to the chip's VSS pin, separate from DVSS; short traces to the sensitive pins; DEMOD_OUT away from DEMOD_IN, FCAP, CDEC, DC2, AGND (S-EM-AN404 Sec. 3.1). RSER, CRES, CDV1 and CDV2 footprints in 0603 with 1 percent or better (C0G) capacitors [A].
8. **IR:** emitter and its FET return loop small; receiver module at the window with its own RC filter footprint (100 ohm, 0.1 uF per S-TSOP).
9. **WB55 radio pin:** P2 footprint to a 50 ohm termination (no antenna) and a ground guard, kept away from Zone A and B.
10. **Ground-via fences** along RF lines at 3 mm pitch or closer [A] (lambda/20 at 915 MHz is about 16 mm, so 3 mm is conservative).
11. **Test points:** shared with the TP1 to TP12 plan; add VNA access pads for each coil (2 pads and ground), RFO test points, the CC1101 GDO pins, and the NFC IRQ.
12. **Keep-outs to publish on the PCB art:** Zone A as in 3.3, Zone B 34 x 34 mm copper-free on all layers, with a third zone for the slot switch.

## 12. Conducted-test setup (REQ-417, REQ-420)

### 12.1 Equipment (no purchase is made here)

- Shielded box with a conductive-gasket lid, aluminium or steel, large enough for the T1 and its USB lead. Aluminium skin depth is 0.24 mm at 125 kHz and 0.023 mm at 13.56 MHz (my arithmetic), so 1.5 to 2 mm walls are plenty for absorption; leakage is set by the lid seam and penetrations. A steel box helps more at 125 kHz (ASSUMPTION).
- Penetrations: a bulkhead SMA for each RF test chain, a **filtered** USB or DC feedthrough (or run on an internal battery under REQ-314 rules), and a **below-cutoff tube** (plastic push rod) for the owner action and the confirm gate. For a 6 mm tube the cutoff frequency is about 29 GHz and attenuation is about 32 dB per tube diameter of length (standard formula, my ASSUMPTION), so a 30 mm tube gives far more than needed. Log to microSD (REQ-163); read after the run.
- Attenuators (SMA, DC to 6 GHz [A]): 10 dB and 20 dB, at least two of each; 50 ohm terminations rated 2 W or more; SMA cables; a directional coupler or a -30 dB tap for long CW runs; DC blocks.
- Instruments from PR-001 Tier 3: NanoVNA-class VNA (item 19), tinySA Ultra (item 21, ASSUMPTION: frequency range up to the 5th harmonic of 915 MHz, i.e. 4.6 GHz, must be confirmed from its specification), RTL-SDR (item 20, receive only), oscilloscope (item 18). Missing from PR-001: attenuator and termination set, shielded box, a calibrated small H-field loop, a microamp meter, the dummy antenna load boards (section 12.3), **an LCR meter, a coil coupon set and a certified reader (all three priced in 12.4)**. Program-manager to add.
- The VNA, tinySA and SDR are listed here for the conducted chains and receive. Their use into a coil or antenna is Tier 1 and is gated by ruling A (12.4).

### 12.2 Chains

| Chain | Path | Protection |
|---|---|---|
| Sub-GHz TX | CC1101 > matching > P1 > switched u.FL > 20 dB pad inside the box at the bulkhead > bulkhead > 10 dB pad > tinySA input | at least 30 dB total; chip maximum +12 dBm (S-CC Table 10) so the analyser sees -18 dBm or less; analyser input stays well under its rating (ASSUMPTION) |
| Sub-GHz RX | calibrated source (a second CC1101 module at its lowest power, through at least 80 dB of fixed attenuation, or the NanoVNA's low-level output) > attenuators > bulkhead > pad > u.FL | the source never sees an antenna |
| NFC | **dummy coil load board** in place of the coil: equivalent L, R and Q, with a pickup winding to the scope (Tier 0, LOAD state); or the real coil with a tag in the box (**Tier 2, ruling B**, BOX state, 12.5) | field stays inside the box |
| 125 kHz | dummy coil load of 120 uH and 5 ohm with CRES; coil current by a current probe (Tier 0, LOAD state); or the real coil with a tag in the box (**Tier 2, ruling B**, BOX state) | same |
| Lab test mode (REQ-420) | CW on a TX-table channel into a 50 ohm termination with a -30 dB tap, 10-minute timeout, owner action plus confirm gate through the tube | check the timeout stops the carrier and the log shows the use |
| VNA on a network, coil or antenna disconnected (Tier 0) | VNA into the EMC filter, matching network or balun from the chip side, **coil or antenna removed and replaced by a 50 ohm or dummy load at the test pads**, reader off (AN5276: power off, and register 0x28 at 0xF for in-circuit measurements, S-AN5276 Secs. 4.2, 7.4) | the VNA drives a load, which REQ-417 allows; nothing radiates |
| VNA or LCR on a coil or antenna (Tier 1) | VNA (or LCR meter for L and Q at 100 kHz) onto the coil or antenna pads, **DUT and coil inside the closed shielded box**, VNA outside, cable through the bulkhead, reader off | **Not allowed until ruling A** (REQ-417 last sentence says never into an antenna). The VNA's output is test-equipment emission; its specification was not opened (ASSUMPTION: well below any limit). Leakage is recorded for every run (12.3) |

### 12.3 Leakage measurement and threshold (proposal, for compliance-engineer to replace after V5)

- Method: (1) with the box lid closed and the DUT running its TX at the highest level the test needs, measure at 1 m from every face and seam with a small calibrated antenna (a whip above 100 MHz, a 1-turn loop at 125 kHz and 13.56 MHz) connected to the tinySA or RTL-SDR, RBW 1 kHz [A], and record the instrument noise floor; (2) measure the box's shielding effectiveness separately with the VNA's low-level output into a small antenna inside the box and the same receive antenna outside, closed against open, per frequency (125 kHz, 13.56, 315, 433.92, 868, 915 MHz) (**step 2 drives a test antenna, so it is Tier 1 and waits for ruling A; before ruling A only step 1 is done, and its recorded leakage with the DUT's conducted transmission running is the REQ-417 record**); (3) repeat after any change to the box or cables.
- **Proposed threshold: leakage no higher than -70 dBm EIRP at 1 m in any 1 kHz resolution bandwidth for the Sub-GHz chains; for 13.56 MHz and 125 kHz, no carrier detectable at 30 cm from any surface with the loop and instrument noise floor recorded.** The required shielding effectiveness is the highest power in the box plus 70 dB: 82 dB for a +12 dBm worst case, 60 dB if the test power is -10 dBm. -70 dBm EIRP at 1 m is about 35 dBuV/m at 1 m (my conversion, free space). It is my proposal; no ISED figure was read (V5).
- Record every run: date, equipment, power level, duration, leakage result (REQ-417 asks that leakage is recorded).
- If the threshold cannot be met, shorten the test, lower the power, or use a conducted-only path with the DUT's antenna feed on a coax and the board in the box.

### 12.4 Measurement route before EVT schematic freeze (R3-F05)

**Problem.** The coupled-coil result (FU-03, decides X-12 fallback 1) and the Zone A depth (X-18) are needed before FU-04 freezes the board area. A coil and the Sub-GHz antenna are antennas, and REQ-417 bars a VNA or generator into an antenna until WP-014 records a basis. The old plan (VNA at EVT, "conducted S11", "no TX") did not respect that and had no equipment funded before the freeze.

**Rulings I need from compliance-engineer in WP-014 part 2 (to be written in parallel; I do not decide them).**

| ID | Question | Used by |
|---|---|---|
| A0 | Is an LCR meter (test signal up to 100 kHz, bench component tester) outside REQ-417's "RF test equipment that can transmit"? Is a passive coil coupon (no source, no chip) in the field of a certified reader used inside its grant outside REQ-417? Both are ASSUMPTION here | Tier 0 |
| A | May a VNA or signal generator at its stated low output drive a coil or antenna of the DUT **with the DUT inside the closed shielded box meeting the REQ-417 leakage record**, the instrument outside the box and the reader or transmitter off? Record the instrument's output level in the ruling (its specification was not opened) | Tier 1, including M17 step 2 |
| B | May the DUT's own reader field read tags **inside the closed box** (leakage recorded; field level capped by the TX-table row)? | Tier 2, interlock BOX state (12.5) |

**Tiers.** Each measurement is placed in the lowest tier that can do it.

| Tier | Needs | What it measures | What it cannot measure |
|---|---|---|---|
| 0 | REQ-417 as written, plus a one-line written A0 acknowledgement | (a) 125 kHz coil: L, ESR, Q by LCR meter at 100 kHz, plus the same at 10 kHz and 1 kHz for a trend; self-resonance estimated from L and a measured capacitor; (b) NFC coil coupon: L and R_DC by LCR (a 0.6 to 1 uH coil is only 0.4 to 0.6 ohm at 100 kHz, so the reading is coarse: ASSUMPTION, report the error bar); (c) **passive pickup test**: the coil coupon, unpowered, on a scope, in the field of the certified reader (R2), with and without the ferrite and the metal stack behind it; (d) filters, baluns and matching networks by VNA with the coil or antenna replaced by a load (12.2 first VNA row); (e) all conducted chains (M8 to M11, M13) | Antenna S11, coil SRF and Q at 13.56 MHz, absolute read range with the T1 board, antenna efficiency |
| 1 | Ruling A, shielded box, VNA (PR-001 item 19) | SRF, Q, S11 of the NFC coil, 125 kHz resonance with CRES, Sub-GHz antenna S11 (M12), box shielding effectiveness (12.3 step 2) | Over-the-air range and efficiency (accredited lab, route R5) |
| 2 | Ruling B, interlock BOX state, shielded box | Tag taps and range with the real T1 coil and board (M5, M6) | Anything outside the box |

**Passive pickup test (Tier 0 core, for X-12).**

1. Coupon: a 2-layer board or flex with the planned NFC coil geometry (28 mm outer, 3 to 4 turns, 0.3 mm trace and space, 4.2) and a second coupon with the 125 kHz wound coil on the same fixture. Passive: no chip, no source, no battery.
2. Source: the certified reader's own field, used as supplied at its own antenna (route R2, inside its grant). Nothing the project built transmits.
3. Pickup: open-circuit voltage at the coupon terminals on the oscilloscope (PR-001 item 18) with a low-capacitance probe, at fixed standoffs of 10 and 20 mm [A] and with the PETG jig of 6.3. A resonated variant (fixed C from the LCR-measured L) is optional.
4. Stack, the reader on the coil side and the metal behind the ferrite (Zone B geometry from ADR-0015: display and frame 3.6 to 10 mm behind the ferrite): (i) coil alone; (ii) coil and ferrite 34 x 34 x 0.3 mm; (iii) plus a copper-clad FR4 plane 1 mm behind the ferrite [A]; (iv) plus a 0.5 mm aluminium sheet at 3.6 mm to stand in for the display frame [A]; (v) plus a populated-board mock-up (a scrap board with parts) if it exists. Mechanical-engineer confirms the spacings.
5. Output: the pickup ratio in dB of each stack against (ii), and the LCR inductance and ESR shift for information only (eddy-current loss grows with frequency, so 100 kHz understates the effect at 13.56 MHz: ASSUMPTION).
6. Meaning (reciprocity for a passive linear coil, ASSUMPTION; a screening result, not an acceptance): pickup within **3 dB [A]** of (ii) is read as "fallback 1 is worth trying". A small-loop argument gives about an 11 percent range loss for 3 dB (field falls as the cube of distance; at 10 to 30 mm from a 28 mm coil this is only approximate, my arithmetic). TDK's measured loss with metal behind a sheet was 39 to 59 percent for one reader (S-TDK Table 1), so the test is meant to separate the cases, not to predict the range.
7. It does not see detuning of an active, matched coil, or the reader chip's behaviour. It is repeated at Tier 1 or 2 on EVT hardware before DVT, and C_S and C_P footprints retune.

**Decision rule for FU-04 and the board-area study (my proposal, architect decides).**

| Evidence available at freeze | Zone B (X-12) | Zone A depth (X-18) |
|---|---|---|
| Tier 0 pickup within 3 dB [A] with the stack | Fallback 1 may be planned (parts and copper over the coil zone), to be confirmed on EVT at Tier 1 or 2 | 15 mm; 12.5 mm only after Tier 1 S11 |
| Tier 0 worse than 3 dB, or no Tier 0 data | Copper-free Zone B (current baseline); fallback 2 or 3 as the architect chooses; fallback 3 goes to Matthew | 15 mm |

X-18's own note says 15 mm leaves 0.4 mm of length slack, so Zone A at 15 mm is a lawful default that needs no measurement.

**Fallback if ruling A is not given (or is limited).** Tier 0 only, and then:
- The NFC and 125 kHz coil values are LCR-based and model-based. SRF, Q and S11 stay unmeasured and are recorded as such; the tuning footprints (pi networks, C_S, C_P, R_Q, CRES) stay on the board so tuning can happen later without a respin.
- Zone A is 15 mm. The Sub-GHz match is checked conducted at the chip side only (12.2 first VNA row). The antenna match is closed by an accredited lab (route R5) or by WP-014 route R3 or R4 when they exist.
- Read-range work uses the certified reader (chip and tag compatibility, relative range) and the passive pickup test. The T1 board's own tap and range numbers (REQ-058, 201) wait for Tier 2 or V4 and V6. The risk is RF-R4 and R-27, already open.

**Equipment, price class and status** (nothing is bought; Matthew approves; REQ-404 and check V1b apply to any radio part and compliance-engineer says whether a bare coil coupon counts, ASSUMPTION that it does not).

| Item | Tier | Pick | Price (CAD goods unless stated) | Status |
|---|---|---|---|---|
| LCR meter, 100 Hz to 100 kHz, Q and D, 0.5 percent | 0 | Tenma 72-10465 at Newark Canada | 238.56, 35 in stock, manufacturer lead time 16 weeks stated (S-NEWARK) | VERIFIED price; the currency is not labelled on the page, it is the Canadian site |
| Higher-accuracy alternative, 0.1 percent | 0 | B&K Precision 880 at ITM | 899.79 sale (regular 1,011.00) (S-ITM) | VERIFIED; only if 0.5 percent proves too coarse for the NFC coil (ASSUMPTION) |
| **Certified reader, 125 kHz and 13.56 MHz (route R2)** | 0 | **ELATEC TWN4 MultiTech 2 LF HF** desktop reader, part T4BT-FB2BEL6-P | EUR 189.25 without VAT, 228.99 with, 295 in stock (S-AIO); USD 146.15 "starting at" for a TWN4 MultiTech LF/HF/NFC reader at Barcodes Inc., variant not identified (S-BCI). **About CAD 200 to 330 goods** (ASSUMPTION: my exchange rates, no converter opened), shipping and duty extra | VERIFIED in EUR and USD; CAD is an estimate. **Certification not confirmed:** the product page links an EU declaration only (S-ELATEC-PG); the module datasheet lists FCC and IC (S-ELATEC); FCC ID and IC number for this exact part are unknown. compliance-engineer to confirm before purchase |
| Coil coupons, 2-layer board or flex, 2 designs, a small run, plus ferrite sample sheets (parts named in 4.2) | 0 | JLCPCB or PCBWay for the coupons; a WE or TDK sheet | **ESTIMATE CAD 45 to 120** for coupons and ferrite (no page opened) | ESTIMATE; sourcing-scout to price |
| Oscilloscope, low-capacitance probe | 0 | PR-001 item 18 | already in PR-001 | in PR-001 |
| NanoVNA-class VNA | 1 | PR-001 item 19 (Seeed 113991034) | 393.80 (PR-001 and PR-002, VERIFIED) | Plan B defers it to EVT; **Tier 1 needs it only after ruling A**, so the cost moves, it does not grow |
| Shielded box with SMA bulkhead, filtered feedthrough, below-cutoff tube (12.1) | 1, 2 and every conducted chain | not chosen | **Not priced.** The one catalogue page I tried failed to load (S-EVRF). Nothing to quote | sourcing-scout to price a catalogue box against a home-built gasketed aluminium case; leakage is proven by 12.3 either way |
| Dummy coil load boards (12.2) | 0 | built in-house from the LCR measurements | board cost only, ESTIMATE under CAD 50 | ESTIMATE |

Tier 0 adds about **CAD 484 to 689 goods** (LCR 238.56 + reader 200 to 330 + coupons 45 to 120, my sum; only the LCR line is verified in CAD), and about CAD 556 to 861 with the budget file's 15 to 25 percent shipping and duty convention (my arithmetic). PR-002 reports Plan B's spare as CAD 428 to 1,303 against the CAD 2,500 envelope, so Tier 0 fits at the favourable end and not at 428; program-manager and Matthew decide. If the cost is too high, drop the LCR first (the coupon and reader give the X-12 screening; the LCR gives the 125 kHz coil values) and keep the reader and coupons.

**Dates and sequencing (for program-manager and the architect).**
- FU-03 part 1 (Tier 0) may start once A0 is acknowledged in writing and Matthew approves the purchases. It must finish before the FU-04 freeze, with margin for the 16-week stated lead on the LCR meter (S-NEWARK; check stock and lead on the day).
- FU-03 part 2 (Tier 1) does not start before ruling A is dated and filed. FU-03 part 3 (Tier 2) does not start before ruling B and the interlock BOX state exist.
- If neither ruling exists at the freeze, the decision rule above applies and the freeze goes ahead on the worst case.

### 12.5 Interlock state for a shielded-enclosure test (R3-F13)

ADR-0014 decision 3 gives each antenna connection a sense path that tells an antenna from a test load. That has two states, so a tag read with the real coil fitted, inside the box, has no state of its own. Proposal, written with firmware-engineer (their table schema and names win over mine):

| State | Meaning | How it is sensed (mechanism chosen at schematic time by rf-engineer and electrical-lead; this is architecture) |
|---|---|---|
| OPEN | Antenna or coil fitted, no fixture: the open-air product | no identity present on the sense input |
| LOAD | Antenna disconnected, dummy load or terminated test port attached (existing) | existing: sense contact on the switched u.FL, or the identity pin on a dummy-load board |
| BOX | Real coil fitted, DUT inside the closed shielded enclosure | **a fixture-tied identity**: the box's internal harness ties a coded resistor to the sense input through the **filtered feedthrough** already planned in 12.1, in series with a **lid-closed switch**, so the code appears only while the lid is closed. A different code per box ties the log to that box's leakage record (12.3) |
| FAULT | Code outside tolerance, shorted, drifting or unreadable | treated as OPEN |

Rules proposed:
1. **Rows.** The TX table gets a status `box-only` next to `barred`, `conducted-only` and `permitted`. `box-only` rows exist only for NFC 13.56 MHz and 125 kHz reads (modulated read polling, field level capped by the row), and only after ruling B. Until a `box-only` row exists, BOX grants nothing and default deny holds.
2. **Matrix.** `barred`: refused in OPEN, LOAD, BOX and FAULT. `conducted-only`: allowed in LOAD only. `box-only`: allowed in LOAD and BOX. `permitted` (a recorded legal basis): allowed in every state except FAULT. FAULT behaves as OPEN.
3. **Sub-GHz is never BOX.** The Sub-GHz leakage budget (the highest in-box power plus 70 dB, 12.3) rests on the conducted path, so Sub-GHz transmit stays LOAD-only: the switched u.FL test cable is in, the antenna is out, even inside the box.
4. **Lab test mode (REQ-420)** stays LOAD-only. BOX does not open it.
5. **Lid opens or the code is lost during a run:** the arbiter (REQ-321) drops the field within 100 ms [A], the row reverts to refusing, and the event is logged with the state and the box code.
6. **Session limit:** 10 minutes [A], the same as the lab mode, with a log entry for each start and stop.
7. **Reading the sense is MCU-only** (REQ-419): Linux, USB and the app API cannot present, spoof or read the sense, and they cannot change a row's status.
8. **Honest limit:** a coded resistor is a guard against accidental operation by the owner, not a lock against someone who wants to defeat it. The owner can build one. Security-engineer reviews this next to X-2 (ASSUMPTION, no review yet), and compliance-engineer decides whether the ruling is satisfied by it.
9. **Verification (test-engineer, EVT):** with each state presented in turn and with FAULT cases (open, short, wrong code, partial lid), the arbiter refuses every row it should and the leakage record of 12.3 exists for the box code in use.

BOX adds one sense input and one filtered feedthrough path to the interface list (electrical-lead). FU-03 and FU-05 carry it.

### 12.6 Wording inputs for ADR-0015 (chief-architect edits the ADR)

ADR-0015 is not mine to edit. Replacements for its two lines:
- **Decision, Sub-GHz bullet.** Replace "acceptance on EVT by conducted S11 (-10 dB in the populated band, -6 dB across the compromise network's bands [A])" with: "acceptance on EVT by **antenna S11 on the VNA, which needs WP-014's basis for stimulus into an antenna (ruling A) and is measured inside the shielded box** (-10 dB in the populated band, -6 dB across the compromise network's bands [A]); until ruling A the match is recorded as unmeasured, the matching network is checked conducted into a 50 ohm load, and Zone A is 15 mm."
- **Consequences, NFC paragraph.** Replace "rf-engineer measures the coupled case on Proto-A hardware with a metal plate behind the ferrite before the board area study decides what may sit over Zone B" with: "rf-engineer measures the coupled case before the board-area study with a **passive coil coupon in the field of a certified reader used inside its grant, with the ferrite and a metal plate behind it** (rf-plan 12.4, Tier 0). VNA and tag-read measurements on the real coil follow only after rulings A and B. Until Tier 0 data exist FU-04 assumes no copper over Zone B."
- **NFC bullet, "2-pad VNA access".** Add "(coil test pads; use of a VNA into the coil is gated by ruling A)".
- **Proto-A line.** X-NUCLEO-NFC08A1 and the CC1101 module are uncertified: conducted or shielded use only. The ELATEC reader is the over-the-air route, inside its grant.

## 13. Certified-module alternatives (route R2, over-the-air use within the grant)

| Function | Candidate | What the sources say | Fit | Limits |
|---|---|---|---|---|
| 125 kHz and 13.56 MHz read and write | **ELATEC TWN4 MultiTech 2 M LF HF** (S-ELATEC) | reads and writes more than 60 LF and HF technologies including NFC; range up to 100 mm (their antenna); 76 x 49 x 8.2 mm, about 10 g; USB 4.3 to 5.5 V or 3.3 V +/-5 percent on X1; USB, RS-232, TTL serial, I2C, GPIO; datasheet lists CE/RED, FCC, IC; -25 to +80 C | **Proto-A for chip, tag and key work (F47)** | Integrated antenna, used as supplied. Larger than T1's board region, so not for T1 itself. FCC ID and IC number not in the datasheet. No card emulation described. Does not replace the T1 coil for REQ-200 to 202 testing. **Priced in 12.4** (about CAD 200 to 330 goods, ASSUMPTION on exchange rate; desktop variant T4BT-FB2BEL6-P, 295 in stock at one EU distributor). The module datasheet and the desktop product page differ in what they state about FCC and IC, so the grant for the exact part is unconfirmed. Besides chip work it is the field source for the passive pickup test (12.4), still used as supplied |
| 2.4 GHz | STM32WB5MMG module (section 9) | FCC ID and ISED ID in the datasheet | T1 if Bluetooth is kept | Integrated antenna rules; co-location evaluation |
| Sub-GHz | none found for capture and replay | A module's grant covers its own frequency, modulation, power and antenna; replaying arbitrary signals on 315 or 433 MHz would be outside it (ASSUMPTION). TI's forum gave no certification statement for CC1101 designs (S-TI-E2E) | no | Use a **receive-only SDR** (RTL-SDR, PR-001 item 20) for Proto-A band monitoring |
| Sub-GHz certified low-rate modules | e.g. FCC-ID Si4463 modules (listing titles only, not opened) | within their own protocol only | no | Not useful for the tools |

## 14. Measurements for test-engineer

| # | Measurement | Target (plan) | Equipment | Phase | Route |
|---|---|---|---|---|---|
| M1 | NFC coil L, R_DC, SRF, Q. **Split:** M1a = L and R_DC by LCR meter at 100 kHz, Tier 0, coupon or board; M1b = SRF and Q at 13.56 MHz by VNA, **Tier 1 (ruling A, inside the shielded box)** | L 200 to 1500 nH; SRF well above 13.56 MHz (AN5276 example 62.67 MHz); loaded Q 8 to 15 [A], never above 41 | M1a LCR meter; M1b VNA, calibrated cable, 1 to 300 MHz sweep (S-AN5276 Secs. 4.1 to 4.3) | M1a Proto-A or EVT; M1b EVT, not before ruling A | M1a: component test, no field. M1b: **the VNA drives the coil, so it is not "unpowered, no field"**; gated |
| M2 | EMC filter cutoff, **coil removed and replaced by a load at the test pads** | 8 to 17 MHz, not 13 to 14 | VNA into the filter | EVT | Tier 0, conducted into a load; allowed now |
| M3 | NFC field strength and drive current at the dummy coil | lowest level that passes M5 | scope, current probe | EVT | dummy load |
| M4 | 125 kHz coil L, Q, resonance with CRES. **Split:** M4a = L, ESR and Q by LCR meter at 100 kHz (and 10 kHz, 1 kHz), plus f0 computed from the measured L and C, Tier 0; M4b = resonance with CRES by VNA from 50 kHz, **Tier 1 (ruling A)** | 100 to 150 uH; Q over 10 [A]; f0 within +/-1.5 percent of the cell (S-EM-AN404 Sec. 4.3 gives +/-1.5 percent for 2 percent caps) | M4a LCR meter; M4b VNA (from 50 kHz) | M4a Proto-A or EVT; M4b EVT, not before ruling A | M4a component test; M4b VNA into the coil, gated |
| M5 | NFC read range and tap | section 6 | jig, shielded box or R2 reader | EVT screening, DVT formal | R2 reader: Tier 0 (chip and tag compatibility, not the T1 board). T1 board in the box: **Tier 2, ruling B and the BOX state (12.5)** |
| M6 | 125 kHz read range, EM4100 card and fob | report; 20 mm or more [A] | jig | EVT | same |
| M7 | Induced voltage across coils | below the EM4095 and ST25R3916 input ratings with margin | scope | EVT | dummy load |
| M8 | Sub-GHz conducted TX power, per PATABLE step, per band | matches the TX table (WP-014 part 2) | tinySA through pads | EVT, DVT | conducted |
| M9 | Sub-GHz harmonics to the 5th | target section 3.2 | tinySA | EVT, DVT | conducted |
| M10 | Sub-GHz RX sensitivity, 1.2 kBaud | within 3 dB of datasheet; display and charger on | reference source, attenuators, CC1101 error counter | EVT | conducted |
| M11 | Crystal frequency error | trim to under +/-5 kHz at 915 MHz [A] | SDR or tinySA with a reference | EVT | conducted |
| M12 | **Antenna S11 on the VNA** of each antenna, each build (Sub-GHz antenna; NFC and 125 kHz coils as M1b and M4b) | section 3.2 | VNA, DUT inside the closed shielded box | EVT, not before ruling A | **Tier 1: the VNA drives the antenna; this is stimulus, not "no TX".** Before ruling A the result is recorded as "unmeasured" and only the conducted network check (M2-type, load at the u.FL) is done |
| M18 | Passive pickup test: coil coupon with ferrite and metal stack, in a certified reader's field | pickup within 3 dB [A] of the ferrite-only case (12.4) | certified reader (R2), scope, coupon, jig | Proto-A, before the FU-04 freeze | Tier 0; reader used inside its grant, coupon passive; A0 acknowledgement first |
| M13 | Desense with NFC, LF, SMPS, display, IR active | 3 dB or less [A] | CC1101 RSSI log | EVT, DVT | conducted |
| M14 | Chip-detect average current and false wakes | 50 uA or less [A] | microamp meter, 24 h log | EVT, DVT | per REQ-417 |
| M15 | IR range and margin | 5 m 20 of 20 commands | jig | EVT | allowed |
| M16 | Lab test mode: timeout, log, unreachable from Navi, apps, chips, Linux, USB | REQ-420 | box, tap | DVT | conducted |
| M17 | Shielding effectiveness and leakage. M17a = leakage with the DUT's conducted transmission running (12.3 step 1), Tier 0; M17b = shielding effectiveness with a VNA into a test antenna (12.3 step 2), **Tier 1, ruling A** | section 12.3 | M17a SDR, tinySA, loop; M17b VNA | before every conducted RF test (M17a) | M17a n/a; M17b gated |

## 15. Traceability

| Requirement | Where addressed |
|---|---|
| REQ-050, 052 | 3.1, 3.2 |
| REQ-051, 084 | 2 (fixed-code only; no capture or replay code here) |
| REQ-055 to 060 | 4, 5; FeliCa note in 4.1 |
| REQ-058, 201 | 6 |
| REQ-063, 064 | 8 |
| REQ-200, 202, 219, 220 | 4.2, 7; REQ-220's contacts are not part of the RF plan |
| REQ-353 | 3.3, 4.2 |
| REQ-400, 404, 417, 419, 420 | 2, 12, 12.4 (tiers and rulings), 12.5 (interlock BOX state), 14 |
| REQ-321 | 12.5 (arbiter drops the field when the BOX code is lost) |
| REQ-405 | 9, 13 |
| REQ-422 | no RF firmware, schematic or layout in this file |

## 16. Risks and open items

| ID | Item | Owner |
|---|---|---|
| RF-R1 | A single CC1101 may not cover 315, 433 and 868/915 with an acceptable match; fallback is two chips | rf-engineer, architect |
| RF-R2 | A 28 mm NFC coil may not reach 30 mm for a card (REQ-058) | rf-engineer, architect |
| RF-R3 | Printed 125 kHz spiral has too much resistance; wound coil needed | rf-engineer, mechanical |
| RF-R4 | EVT cannot test the tag path until the REQ-417 view or V4 and V6 | compliance-engineer, architect |
| RF-R5 | 13.56 MHz x 32 equals 433.92 MHz | firmware, rf-engineer |
| RF-R6 | ST25R3916B lifecycle and stock (WP-015, STATUS) | sourcing-scout, electrical-lead |
| RF-R7 | EM4095 supply and lifecycle unchecked | power-engineer, sourcing-scout |
| RF-R8 | IR margin only 4 to 7 dB at 5 m before window loss | industrial-designer |
| RF-R9 | The leakage threshold is my proposal | compliance-engineer |
| RF-R10 | Rulings A0, A and B (12.4) not yet written; without A and B, SRF, Q, antenna S11 and the T1 board's own tap numbers stay unmeasured at the board-area freeze, so FU-04 plans for the worst case | compliance-engineer, architect |
| RF-R11 | Certified reader's FCC ID and IC number unconfirmed for the exact part; the passive pickup test is a screening result, not an acceptance (it does not see detuning of an active coil) | compliance-engineer, rf-engineer |
| RF-R12 | The BOX identity is a guard against accidents, not a lock; it needs a security-engineer view and compliance-engineer acceptance (12.5) | security-engineer, compliance-engineer |

## 17. Sources and what could not be opened

Opened 2026-12-02 (through WebFetch, the extract is the fetch tool's answer to my prompt, not a raw read):

| Tag | Source | Notes |
|---|---|---|
| S-CC | CC1101 datasheet SWRS061H, copy at https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/310/CC1101RTx.pdf | Characters 0 to 100,000 of 239,611 read. Sections cited: Table 1, 3, 4, 7, 10, 13, 21; Secs. 4.2, 4.3, 4.9, 7.2 to 7.8, 14.1. Sections 19.5 and 24 and PATABLE tables for 315 and 433 MHz were not in the extract |
| S-ST3916 | Digi-Key product highlight https://www.digikey.com/en/product-highlight/s/stmicroelectronics/st25r3916-high-performance-device | Product page, not a datasheet |
| S-ST3918 | https://st.com/resource/en/datasheet/dm00738681.pdf | This is the **ST25R3918**, DS13490 Rev 7 (April 2026), not the 3916. Characters 0 to 100,000 of 237,112 read |
| S-AN5276 | https://www.st.com/resource/ja/application_note/dm00591454-antenna-design-for-st25r3916-st25r3917-and-st25r3920-devices-stmicroelectronics.pdf | Japanese edition, page labels x/43; the extractor paraphrased the text |
| S-ST-COMM | https://community.st.com/t5/st25-nfc-rfid-tags-and-readers/st25r3916-inductive-wake-up/td-p/762663 | Forum thread |
| S-EM-FS | https://www.emmicroelectronic.com/sites/default/files/products/datasheets/4095-fs.pdf | Fact sheet only |
| S-EM-AN404 | https://www.emmicroelectronic.com/sites/default/files/products/datasheets/an404.pdf | |
| S-TDK | https://product.tdk.com/system/files/dam/doc/content/wp/wp_magnetic_shields_nfc_applications.pdf | One reader and one 50 x 50 mm loop |
| S-WE | https://www.we-online.com/components/media/o109045v410%20ANP016c%20EN.pdf | ANP016 |
| S-TSOP | https://www.farnell.com/datasheets/1911413.pdf | Covers TSOP21/23/25/41/43/45 only, not 382xx |
| S-TSAL | https://uk.farnell.com/vishay/tsal6200/ir-emitter-940nm-5mm-17deg/dp/1779662 | Distributor page; intensity test current not stated |
| S-VSLY | https://www.farnell.com/datasheets/2050070.pdf | VSLY5850, 850 nm |
| S-WB5 | https://www.st.com/resource/en/datasheet/stm32wb5mmg.pdf | |
| S-ELATEC | https://www.elatec-rfid.com/fileadmin/Documents/Data-Sheet/elatec-twn4-multitech-2-m-lf-hf-data-sheet-en.pdf | |
| S-TI-E2E | https://e2e.ti.com/support/wireless-connectivity/sub-1-ghz-group/sub-1-ghz/f/sub-1-ghz-forum/1437945/cc1101-grants | No certification statement |
| S-ELATEC-PG | https://www.elatec-rfid.com/int/product-detail/twn4-multitech-2-lf-hf | Opened 2026-12-02, fetch-tool extract. Desktop reader; links an EU declaration; no FCC or IC number stated; no frequency values stated |
| S-AIO | https://aio.lv/en/product--elatec-t4bt-fb2bel6-p--7347665.md | Opened 2026-12-02. T4BT-FB2BEL6-P, EUR 228.99 with VAT, 189.25 without, 295 in stock |
| S-BCI | https://www.barcodesinc.com/elatec/twn4.htm | Opened 2026-12-02. TWN4 MultiTech LF/HF/NFC reader, "starting at" USD 146.15, 125 and 134.2 kHz and 13.56 MHz; the variant is not identified |
| S-NEWARK | https://canada.newark.com/tenma/72-10465/lcr-meter/dp/26W7021 | Opened 2026-12-02. Tenma 72-10465: 238.56 (site is Canadian, currency not labelled), 35 in stock, 100 Hz to 100 kHz, 0.5 percent, Q and loss factor selectable, lead time 16 weeks |
| S-ITM | https://www.itm.com/product/bk-precision-880-220v-handheld-lcr-meter | Opened 2026-12-02. B&K Precision 880 version for 220 V (check mains version before purchase): CAD 899.79 sale, 0.1 percent, 100 Hz to 100 kHz, D, Q and ESR |
| S-EVRF | https://www.everythingrf.com/products/shielded-test-enclosures/atxtel/718-2693-bench-top-multi-purpose-rf-isolation-unit | Fetch failed (client error); nothing read. Shielded-box price and shielding effectiveness are not sourced |

Project files read: `docs/requirements.md` v1.0, `docs/compliance/WP-014-legal-status-canada.md`, `bom/t1-should-cost.md` and `.csv`, `docs/reviews/REV-002-requirements-delta.md`, `docs/purchasing/PR-001-starter-tools.md`, `design/concepts/t1-concept/README.md`, `docs/STATUS.md`.

**Not opened (ASSUMPTION wherever used):** ti.com CC1101 datasheet and st.com ST25R3916 datasheet (WebFetch permission requests were not answered; direct downloads returned 403 for ti.com, st.com, emmicroelectronic.com and vishay.com); the ST25R3916 datasheet itself (so no supply current, no wake-up current, no crystal confirmation); ST's wake-up application note; the full EM4095 datasheet; the TSOP382xx and TSAL6200 datasheets; the STM32WB55 datasheet; tinySA Ultra and RTL-SDR specifications; ISED RSS-210, RSS-Gen and the standards list (V5, owned by WP-014 part 2); the TI CC1101 PATABLE tables for 315 and 433 MHz.
