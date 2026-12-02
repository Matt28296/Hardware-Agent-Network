# ADR-0015: T1 tool-radio front ends and chip reading (AA-4)

- Status: Proposed, for the architecture gate (revision 2 after REV-003; delta review pending)
- Date: 2026-12-02 (revision 2 the same day)
- Decider: Matthew at the architecture gate (G2), on chief-architect's recommendation (radios are a core architecture choice). Prepared from rf-engineer's WP-008 (rf-plan revised for REV-003 R3-F05 and F13) and electrical-lead's WP-019
- Reversible: partly. The chips, coil sizes and zones are fixed at EVT schematic freeze; matching and tuning footprints stay on the board so tuning can change without a respin

## Context

- REQ-050 needs Sub-GHz receive at 315, 433, 868 and 915 MHz. REQ-055 to 060 need 13.56 MHz and 125 kHz reading, writing and emulation. REQ-200 to 202 need chips read in a slot and by tap. AA-4 assumed the chips are read by the main NFC front end.
- All of it must fit a 45 x 105 mm board (ADR-0012).
- Purchases stay under REQ-404 and over-the-air use under REQ-417. No RF schematic, matching design or layout is in this public file (REQ-422, O-7).
- REV-003 R3-F05: the measurements that decide the board area (coupled coil, Zone A depth) drive a coil or an antenna with a VNA. For gating, WP-014 §13 treats that as an emission: it is allowed only inside the shielded enclosure under conditions VN-1 to VN-8 (interim ruling A), which Matthew has not yet accepted.

## Options considered

| Block | Options | Chosen and why |
|---|---|---|
| Sub-GHz | (a) one CC1101, matching populated per band group, plus an EVT trial of a compromise network; (b) two CC1101 (315/433 and 868/915); (c) one CC1101 with RF switches; (d) CC1101 modules per band; (e) Si4463 (142 to 1,050 MHz, up to +20 dBm, different driver) | **(a)** for EVT, with **(b)** as the fallback (a third SPI chip select is reserved, ADR-0007): TI's reference matching differs by band group, so one network cannot be switched at the pins; (c) not evaluated; (d) Proto-A only; (e) a redesign alternate whose higher power raises the stakes on limits |
| 125 kHz | (a) EM4095 reader IC with a wound 100 to 150 uH coil; (b) discrete MCU-timer driver and comparator; (c) printed flex spiral coil | **(a)**: a complete reader front end; a printed spiral has a Q near 2 (rf-plan §5); emulation by an MCU-driven FET while the EM4095 sleeps; the EM4095 needs 5 V (5V_LF, ADR-0013). **(b)** is the fallback if the EM4095's lifecycle or price fails (same MCU timer and comparator resources) |
| Chip reading (AA-4) | (a) the main NFC coil under the slot, with a ferrite sheet; (b) a second, dedicated slot reader | **(a)**: no extra reader; a chip seated in the slot sits about 1.7 mm from the coil (enclosure CAD) against rf-plan's 3 mm or less |
| Chip detection (REQ-219) | Slot switch at the end stop; ST25R3916B amplitude or phase wake-up; capacitive sensing | **Slot switch for insertion plus NFC wake-up for taps**; capacitive sensing evaluated on EVT with a spare pad |
| IR | 940 nm emitter at 100 mA bursts (150 mA in the power budget) and a 38 kHz receiver behind one window on the flat top face | Margin at 5 m is about 3.8 to 7.0 dB before window loss (REQ-064, Should). IR transmit is inside the emitter arbiter (REQ-321, ADR-0014) |
| Measurement route before freeze (R3-F05) | (a) VNA at EVT ("conducted S11"); (b) three tiers by what the law allows now: Tier 0 (LCR meter, conducted checks, a passive coil coupon in a certified reader's field), Tier 1 (VNA inside the shielded box, ruling A), Tier 2 (tag reads in the box, ruling B) | **(b)**, rf-plan §12.4: (a) drove an antenna under the label "no TX" and had no funded equipment before the freeze. Tier 0 alone is enough to decide the board area by the rule in architecture X-12 |

## Decision

- **Sub-GHz:**
  - One CC1101, one printed antenna in Zone A (35 x 15 mm, top right), a pi network and a switched test connector on the feed.
  - Zone A is 15 mm deep on the board at EVT. It moves to 12.5 mm only if a Tier 1 S11 result exists before the freeze (architecture X-18).
  - Acceptance on EVT is by **antenna S11 on the VNA**, which needs WP-014's basis for stimulus into an antenna (ruling A) and is measured inside the shielded box: -10 dB in the populated band and -6 dB across the compromise network's bands [A]. Until ruling A, the match is recorded as unmeasured and the matching network is checked conducted into a 50 ohm load.
  - If the compromise network misses by more than 6 dB at either far band, change to two CC1101 at the next revision.
- **NFC:** ST25R3916B (ADR-0004); 28 mm coil of 3 to 4 turns on a 2-layer flex (0.6 to 1.0 uH estimated); EMC filter and matching footprints; 2-pad VNA access (coil test pads; use of a VNA into the coil is gated by ruling A); ferrite sheet of at least 34 x 34 x 0.3 mm (Zone B).
- **125 kHz:** EM4095 on 5V_LF with a wound coil in the slot stack, input clamps against the induced 13.56 MHz voltage, and an emulation FET footprint.
- **Zones:**
  - A: Sub-GHz antenna and IR only.
  - B: coils and ferrite under the chip bay.
  - C: everything else; switching inductors at least 15 mm from Zones A and B [A].
  - No metal, metal-filled or carbon-filled material over Zones A and B (REQ-353).
- **AA-4 holds:** chips are read by the main NFC front end.

## Consequences

- **Metal behind Zone B.** Zone B sits behind the upper display, so the display and its frame are 3.6 to 10 mm in front of the ferrite, and the board top over Zone B carries display-side parts.
  - TDK's data shows metal behind a ferrite sheet cuts read range by 39 to 59%. The slot read (1.7 mm gap) is low risk; REQ-201's 99-of-100 tap rate and REQ-058's 30 mm card range (Should) are at risk.
  - Before the board-area study, rf-engineer measures the coupled case with a **passive coil coupon in the field of a certified reader used inside its grant, with the ferrite and a metal plate behind it** (rf-plan §12.4, Tier 0, after compliance-engineer's written A0 acknowledgement). VNA and tag-read measurements on the real coil follow only after rulings A and B.
  - Until Tier 0 data exist, FU-04 assumes no copper over Zone B.
- **Proto-A routes.** The X-NUCLEO-NFC08A1 and the CC1101 module are uncertified: conducted or shielded use only. The ELATEC TWN4 MultiTech 2 LF HF reader is the over-the-air route inside its grant, but its FCC ID and IC number for the exact order code are not yet confirmed (rf-plan RF-R11; compliance-engineer before purchase).
- **Milestones relabelled to match the tiers (rf-plan §14):** M1 and M4 split into an LCR part (Tier 0) and a VNA part (Tier 1); M12 is antenna S11 on the VNA (Tier 1); M18 is the passive pickup test (Tier 0).
- **Risks carried:**
  - RF-R1: one CC1101 across bands.
  - RF-R2: 30 mm card range.
  - RF-R5: 433.92 MHz collision, handled by the arbiter.
  - RF-R7: EM4095. Now evidenced by REV-003 R3-F20: EM4095HMSO16B+ Active at Digi-Key with 36,614 in stock, a 30-week factory lead and a 4.1 to 5.5 V supply. electrical-lead records the full part number on BOM line 13 (FU-02), and R-29 can be re-rated.
- **Zone A depth.** Zone A at 15 mm takes about 88 mm2 more of the board than 12.5 mm (35 x 2.5 mm, my arithmetic) and leaves 0.4 mm of length slack (`docs/mechanical/t1-enclosure.md` §3). It feeds the board-area study (FU-04, R-27), and mechanical-engineer moves the Zone A keep-out in the outline DXF (FU-10).

## Sources

- `docs/hardware/rf-plan.md` §0, §3 to §8, §10 to §14 and §16. It cites the CC1101 datasheet (SWRS061H copy at Digi-Key, Tables 3, 4, 10, 13, 21), ST AN5276, the EM4095 fact sheet, EM AN404, TDK and Wurth ferrite notes, the TSOP and TSAL pages and the ELATEC TWN4 data sheet, opened 2026-12-02.
- `docs/compliance/WP-014-legal-status-canada.md` §13 (interim ruling A, VN-1 to VN-8).
- `docs/hardware/part-selection-t1.md` §3 to §5; `docs/mechanical/t1-enclosure.md` §3 and §7.2; `docs/mechanical/t1-board-outline.md` §3.
- REV-003 R3-F20 (Digi-Key EM4095HMSO16B+ page, opened by design-review-board 2026-12-02).
- None of these sources was re-opened for this ADR.

## Revisions

- 2026-12-02, revision 2 (WP-018 r2; REV-003 R3-F05, F20):
  - Sub-GHz acceptance renamed from "conducted S11" to antenna S11 on the VNA, gated by ruling A, with the unmeasured fallback; Zone A set to 15 mm at EVT.
  - The coupled-coil measurement becomes the Tier 0 passive coupon test.
  - VNA access on the NFC coil is gated; the Proto-A routes are stated.
  - IR joins the arbiter; RF-R7 evidence added.
