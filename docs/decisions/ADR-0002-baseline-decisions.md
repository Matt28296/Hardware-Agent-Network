# ADR-0002: Baseline decisions for requirements v1.0 (Q1 to Q8)

- Status: Accepted
- Date: 2026-12-02
- Decider: Matthew (options and recommendations by chief-architect; recorded in WP-016)

## Context

Requirements draft v0.1 (2026-12-01) left eight questions for Matthew whose answers shape every later phase: the tier line-up, the first build, the Proto-A budget, the prototype region, the T1 display and Navi, the chip form, T3 parity with the Flipper One, and active chips. REV-001 (FAIL: 1 Blocker, 12 Major) asked for the Q7 answer before baseline, and WP-014 part 1 cleared the Blocker (F01) with conditions.

On 2026-12-02 Matthew accepted the recommended option for every question ("Please proceed"), and gave his Phase 1 sign-off in advance, on condition that REV-002 passes.

These choices are hard to reverse. They fix what the first PCB is, the region the radio firmware is built for, the chip slot and its contacts, and how complex the first T3 carrier will be.

## Options considered

Recommended options are marked (chosen). Costs are [A] estimates from requirements §9 unless a source is named.

| Option | Pros | Cons | Cost and risk |
|---|---|---|---|
| Q1 (a) Three tiers on one core platform (chosen) | Gives the price points Matthew asked for ("different models for different price points always"); T2 is the natural home of the talking Navi; one firmware, chip format and Navi format (REQ-002) | Three products to keep in step; T1's Navi is scripted only, with no voice or text conversation | Most total effort, spread over time; the shared core limits it |
| Q1 (b) Two tiers, T1 and T3 | Less to build | Leaves a gap between about CAD 300 and CAD 650 positioning (requirements §7.1 price bands; corrected 2026-12-02, see the end of this ADR); the talking Navi only in the costliest tier | Lower effort; misses the price-point goal |
| Q1 (c) One device with everything | One product | No price points; the hardest board comes first | Highest first-board risk |
| Q2 (a) T1 core board first, Navi on a tethered dev kit (chosen) | No DDR, high-speed links or large-battery power path on the first board; T1's UI, tools, chips and firmware carry forward; the Navi is in the loop from EVT through the tether | High-speed layout, Linux-domain power and heat in a printed case are proved later, at T2 and T3 EVT | Cheapest respins (about CAD 300–800 for T1) |
| Q2 (b) T2 first | A talking Navi in one device sooner | The first board needs a SoM carrier, Linux power rails and Wi-Fi | More cost and risk for a first-time builder |
| Q2 (c) T3 first | Full feature set first | 8-layer impedance-controlled carrier with HDMI, PCIe, USB 3 and Gigabit Ethernet on the first board | About CAD 3,000–7,000 for that EVT alone; highest risk |
| Q3 Proto-A envelope of CAD 2,500 (chosen) | A ceiling that keeps Proto-A spending deliberate | REV-001 D4 puts Proto-A at about CAD 2,400–4,300 with PR-001's tools, mostly above the envelope | Overruns come back to Matthew as purchase decisions; WP-004 looks for lower-cost picks and later phasing |
| Q3 alternatives: no envelope (approve purchase by purchase), or an envelope at the cross-check's top (about CAD 4,300) | No early "over budget" calls | Less control of total spend | Same per-purchase approval either way |
| Q4 (a) Canada only for prototypes (chosen) | One TX limits table; WP-014 already covers Canada | Prototypes are not operated in the US | Least compliance work |
| Q4 (b) Canada and the US | Wider use | FCC research and a second table; more legal surface | More WP-014 work |
| Q5 (a) Colour display with an animated, scripted Navi on T1 (chosen) | The Navi is the heart of the PET idea; costed in WP-015 (2.0 in IPS, CAD 20.74 plus CAD 2.30 for FPC and backlight) | Costs standby time; WP-015 found the costed display at one distributor only | A few dollars a unit; standby target 14 days [A] |
| Q5 (b) Monochrome display like the Flipper Zero, simpler Navi | Saves about CAD 10–15 a unit (WP-015 ASSUMPTION); longer standby | A much weaker Navi | Lower cost; weaker product |
| Q6 (a) Chip slot plus tap (chosen) | The PET's signature gesture; no extra electronics, because the slot sits over the main NFC antenna (AA-4; WP-015) | The slot can detune the antenna (ferrite and tuning needed); slot wear | A printed part plus rf-engineer tuning |
| Q6 (b) Tap only | Simplest | Loses the PET gesture | None |
| Q7 (a) 1080p60 video as Must; 4K60, touchpad and headset jack as Should (chosen) | A simpler first T3 carrier; the Should items can come at T3 DVT | Not full Flipper One parity at Must level | Less high-speed design risk |
| Q7 (b) Every Flipper One feature a Must | Full parity (REQ-006 as first written) | 4Kp120 over HDMI 2.1 and DisplayPort 1.4, a touchpad, a headset jack and more on the first carrier | Higher cost and risk at T3 EVT |
| Q8 (a) NFC-only chips first, with contacts reserved in the slot (chosen) | Simple, cheap first chips; room for chips with real hardware later | Exposed contacts need ESD protection and must stay unpowered until designed | Small mechanical and protection cost |
| Q8 (b) Active chips with contacts in the first build | Chips with hardware sooner | More design, safety and test work now | Higher |
| Q8 (c) NFC only, no contacts | Simplest | Active chips later need a slot redesign | Rework later |

## Decision

| # | Question | Decision |
|---|---|---|
| D-01 | Q1 Tier line-up | (a) Three tiers on one core platform. T1's Navi is scripted and animated only |
| D-02 | Q2 First build target | (a) T1 core board first, with the Navi on a tethered Linux dev kit |
| D-03 | Q3 Proto-A envelope | CAD 2,500 (range 1,400–3,500 as first proposed), knowing REV-001 F13 puts Proto-A at about CAD 2,400–4,300 with PR-001's tools. Any overrun returns to Matthew as a purchase decision; every purchase still needs his approval |
| D-04 | Q4 Prototype region | (a) Canada (ISED) only |
| D-05 | Q5 T1 display and Navi | (a) Colour display with an animated, scripted Navi |
| D-06 | Q6 Chip form | (a) Chip slot plus tap |
| D-07 | Q7 T3 parity exceptions | (a) 1080p60 video as Must; 4K60, touchpad and headset jack as Should |
| D-08 | Q8 Active chips | (a) NFC-only chips first, with contacts reserved in the slot |
| D-09 | Phase 1 sign-off | Given in advance, on condition that REV-002 passes |

## Consequences

Requirements (v1.0-rc1, `docs/requirements.md`):

- REQ-202 (chip slot) and REQ-220 (reserved slot contacts) become Musts on every tier. REQ-220's contacts carry no power until a later, reviewed design enables it, and they are ESD-protected (REQ-608).
- REQ-109 keeps 1080p60 as the T3 Must; 4K60 moves to new REQ-121 (Should); REQ-260 and REQ-261 stay Shoulds. REQ-006 lists every parity exception by REQ ID (Table 7.3a). Gaps Q7 did not name are proposed as T3 Shoulds and wait for Matthew (requirements O-3).
- REQ-400 implements one region, Canada; another region needs a new decision. AS-02 and §3 changed to match.
- New REQ-011 (compute-interface spec in `docs/interfaces/` before the T1 EVT gate) and REQ-514 (the T1 tether, a T1 Should) make the T1-first path explicit.
- §9.2 records the CAD 2,500 envelope next to the recomputed Proto-A range of about CAD 2,400–4,300.

Work triggered:

- WP-004 (program-manager): fit Proto-A to the envelope with lower-cost picks or later phasing, and bring overruns back as purchase decisions.
- WP-019 (electrical-lead): compute-interface spec by the T1 EVT gate. WP-020 (firmware-engineer): MCU-to-Linux protocol and tether.
- WP-008, WP-009, WP-010 (rf-engineer, industrial-designer, mechanical-engineer): chip slot over the NFC antenna, its ferrite and its wear life.
- WP-014 part 2 (compliance-engineer): a Canada-only TX limits table; no FCC work.

Risks:

- Proto-A is more likely than not to exceed CAD 2,500 if every PR-001 tool is bought in Proto-A; the phase placement in §9.2 is the main lever.
- T1-first leaves high-speed layout, Linux-domain power and heat in a printed case to T2 and T3 EVT.
- The colour display WP-015 costed has a single source; the slot can detune the NFC antenna; the slot contacts add an ESD path.
- Under REQ-417 (from WP-014, not from these decisions), uncertified Proto-A radio boards, including NFC readers for chips, are limited to conducted tests until the legal basis is recorded.

Not decided here, and listed as open in requirements §10.2: acceptance of WP-014's "F01 cleared with conditions" (O-1), the team-derived Musts (O-2), the further parity exceptions (O-3), product-facing names (O-4), the ISED enquiry and a lawyer's opinion (O-5), GPL-3.0 reuse (O-6), and where RF code lives until REQ-422 is met (O-7).

Changing any decision here after baseline needs a new ADR that supersedes this one and a requirements revision reviewed by design-review-board.

## Sources

- `docs/requirements.md` v0.1, §10 (questions, options and recommendations), and v1.0-rc1, §10 and the findings closure table
- `docs/STATUS.md`, 2026-12-02 entry recording Matthew's "Please proceed" and his conditional Phase 1 sign-off
- `docs/reviews/REV-001-requirements.md`: F06 (parity), F13 and D4 (Proto-A cost cross-check)
- `docs/compliance/WP-014-legal-status-canada.md`: F01 conditions C1 to C6; REQ-417 basis
- `bom/t1-should-cost.md` (WP-015): display and chip-slot costing, sourcing risks
- `docs/purchasing/PR-001-starter-tools.md`: tool list and prices behind the Proto-A range

## Corrections

- 2026-12-02 (WP-018, REV-002 F52(b)): Q1 (b)'s price gap read "between about CAD 200 and CAD 700"; requirements §7.1's price bands (T1 CAD 200–300, T3 CAD 650–900) put it between about CAD 300 and CAD 650. Text only; no decision changed.
