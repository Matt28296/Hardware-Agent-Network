# Hardline architecture: T1 baseline candidate and the T2/T3 direction

- Owner: chief-architect (WP-018; revision 2 for the REV-003 fix round, revision 3 for REV-003a). Date: 2026-12-02. Phase 2 (Architecture).
- Status: **baseline candidate for the architecture gate (G2). Not baselined until Matthew signs off.** REV-003 failed revision 1 (0 Blocker, 6 Major, 10 Minor, 8 Notes; `docs/reviews/REV-003-architecture.md`). Revision 2 integrated the owners' fixes (commits 9c82f85, bf51be3 and c77c721). REV-003a failed it on one new Major (0 Blocker, 1 Major, 8 Minor, 7 Notes; `docs/reviews/REV-003a-architecture-delta.md`): the isolation switches drained standby. This revision 3 integrates that round's fixes. REV-003b (`docs/reviews/REV-003b-architecture-delta.md`) gave **PASS WITH ACTIONS** (0 Blocker, 0 Major, 3 Minor, 3 Notes); its three Minors are applied in revision 3a (§12.6), so the package is ready for Matthew's G2 sign-off. Requirements: v1.0.4 (`docs/requirements.md`). Decisions: ADR-0003 to ADR-0019 in `docs/decisions/`, all "Proposed, for the architecture gate"; revision 3 changes ADR-0006 and ADR-0013 and adds ADR-0019 (BOM over REQ-010's trigger). The closure of every REV-003 finding is in §12.4 and of every REV-003a finding in §12.5.
- This document integrates the Phase 2 work packages; the detail lives in the documents each section links. Facts are quoted from those documents, which cite their datasheets and pages; their ASSUMPTION marks carry over. Numbers labelled "architect's re-base" or "architect's cross-check" come from throwaway arithmetic listed in §13, not from a new source. Nothing is bought; no RF schematic, RF layout or RF firmware is in this file (REQ-422, O-7).

## 1. Summary

| Question | Answer |
|---|---|
| What is T1? | One always-on MCU domain. A radio-free STM32U585 (Cortex-M33, TrustZone) owns every tool radio and emitter, the confirm button, the display's top layers, the power system and every limit (ADR-0012, ADR-0003, ADR-0008) |
| Main parts | CC1101 Sub-GHz; ST25R3916B-AQET NFC; EM4095 with a wound coil at 125 kHz; Orient 2.0 in ST7789V display; BQ25896 charger; Varta 1,000 mAh certified cell with NTC (1,000 mA maximum charge); MAX17048 gauge; TPS63802, TPS61023, TPS259470A eFuse, TPS2553 limiters; two SN74CB3Q3245 isolation switches on a gated 3V3_ISO rail for the header and slot signals (ADR-0004, 0005, 0006, 0013, 0015) |
| Does it fit? | Board 45 x 105 mm, 4 layers; case 50 x 110 x 23.15 mm (24.15 mm with the Confirm guard), about 109 g, inside REQ-351. Board area is tight and unproven, and the REV-003 fixes add about 150 mm2 to the demand (X-12, R-27) |
| Battery | Committed budget after REV-003a (the script now models the STM32U585 and the Orient backlight and counts every always-on item): P1 standby 141.5 days and P2 tools 9.19 h worst case, against 14 days and 8 h (7.4 h at full backlight; 8.60 h if the header isolation rail stays on throughout); charge 2.43 h typical, 3.07 h in the worst corner. Peak battery current with the 20% margin at the loaded 3.0 V is at most 1,687 mA under REQ-321's rules, against the cell protection's 2.0 A minimum trip (§3.3) |
| Cost | CAD 267.58 a unit for a 5-unit build: over the CAD 220 top of the T1 range and CAD 3.58 over REQ-010's CAD 264 trigger, so ADR-0019 records it (O-13). The cell's price decides it: CAD 38.79 from Farnell; from CPC about CAD 22, giving about CAD 251 [A]. CAD 568.35 one-off; 47.3% of the value verified against an 80% target |
| Enforcement | One MCU path (`policy_execute()`) for every action from every initiator; a signed default-deny TX table; an emitter arbiter (IR included) and load rules computed from switch states; an MCU-drawn confirm prompt; a conducted-path interlock with a shielded-enclosure state; signed updates verified only by the MCU (§6) |
| T2 and T3 | RK3576-family module on tier-specific carriers that reuse the T1 MCU-domain sheets; Wi-Fi regulatory domain held below Linux if a module allows it, else on a signed release image with REQ-419(c) revised (ADR-0016, ADR-0017) |
| Not ready at this gate | BOM verification 47.3% (target 80%); WP-014 part 2 (TX table, checks V4 to V6, the A0 acknowledgement, ruling B), of which only the interim ruling A exists; board-area feasibility (FU-04); the U585 inputs of the power budget re-read from DS13086 (FU-01); REV-002 F50, carried to the T2 step. Check V1b is now recorded complete for G2, with named residuals (§12.1) |
| Matthew decides | Sign-off of ADR-0003 to ADR-0019 (ADR-0019 with O-13); the treatment of the two unmet entry criteria; O-9a and O-9b (header), O-12 (cold limit), O-13 (BOM range), O-14 (interim VNA ruling); the readings C-01 and C-02; V1b's residuals; O-11, O-6, the lost-key remedy, concept A, RU-1 to RU-10; O-7 and O-8 before the first schematic commit (§9) |

## 2. Scope, inputs and how to read

- Scope: T1 in full (D-02); T2 and T3 as a platform direction (WP-007). Phases: Proto-A next, then T1 EVT.
- Inputs: requirements 1.0.1 (now 1.0.4), ADR-0001, ADR-0002, REV-001, REV-002, REV-003 and the Phase 2 deliverables WP-004, 005, 007 to 012, 014, 015, 019 to 023 and 027, with the REV-003 fix round (WP-029 power, WP-030 electrical, WP-031 RF, WP-033 firmware, WP-036 compliance, WP-035 program), as listed in §12.2.
- Cross-domain items are numbered X-01 to X-50 (§7); threat-model proposals G-1 to G-13 are ruled on in §8; follow-up packages are FU-01 to FU-13, numbered WP-029 to WP-041 in `docs/plan.md` (§11). Decisions for Matthew are gathered in §9; the REV-003 closure table is §12.4.

## 3. T1 architecture views

### 3.1 System

```mermaid
flowchart LR
  subgraph EXT["Outside the case"]
    USB["USB-C host, charger or Navi dev kit (tether)"]
    TAGS["Tags, cards, chips, iButton keys"]
    AIR["Sub-GHz and IR targets"]
    ACC["GPIO accessories, microSD"]
  end
  subgraph PWR["Power (ADR-0013)"]
    EF["eFuse, OVLO 6 V"] --> CHG["BQ25896 charger, ILIM ceiling 750 ohm,<br/>TS network + hardware charge window,<br/>OTG pin tied low"]
    CELL["Varta cell 1,000 mAh, PCM, NTC"] --- CHG
    CHG --> REG["3V3_MAIN always on; 5V0 boost;<br/>switched rails, all default off"]
  end
  subgraph MCU["MCU domain: STM32U585 (ADR-0003, 0008)"]
    SEC["Secure world: policy, gate, TX table,<br/>emitter arbiter, load budget, interlock,<br/>charger and thermal guards, provenance,<br/>keys, update, log, display compositor"]
    NS["Non-secure world: Zephyr, LVGL UI,<br/>apps, scripted companion, USB, FAT"]
    NS -- "veneers only" --> SEC
  end
  RADIO["CC1101, ST25R3916B, EM4095,<br/>IR, iButton (secure-only)"]
  UI["Display, D-pad, Back, Power,<br/>Confirm (secure input), LEDs, sound"]
  ISO["Isolation switches<br/>(open while the MCU is unpowered)"]
  USB --> EF
  USB <-->|"USB data to the MCU only"| NS
  SEC --> RADIO
  RADIO --- TAGS
  RADIO --- AIR
  SEC --- UI
  NS --- ISO --- ACC
  REG --> MCU
  SEC -->|"enables, private I2C"| PWR
```

| Subsystem | Choice | ADR | Detail | Owner |
|---|---|---|---|---|
| MCU and buses | STM32U585ZIT6 (LDO variant), LQFP144, 113 I/O; I2C1 power (private), I2C4 slot, I2C3 header; SPI1 display, SPI2 RF, SPI3 header | ADR-0003, ADR-0007 | `docs/hardware/part-selection-t1.md`, `docs/interfaces/t1-buses.md` | electrical-lead |
| Power | Varta 56457 201 016 (1,000 mAh, 1,000 mA charge), BQ25896 with a 750 ohm ILIM ceiling, MAX17048, eFuse, boost, limiters, hardware charge window, charger and discharge-temperature guards in the secure world | ADR-0013 | `docs/hardware/power-architecture.md`, `power-budget.md`; firmware architecture §12 | power-engineer |
| Tool radios | One CC1101 (two-chip fallback), ST25R3916B-AQET, EM4095 with wound coil, 940 nm IR, iButton | ADR-0004, ADR-0015 | `docs/hardware/rf-plan.md` | rf-engineer |
| Enforcement | Secure enforcement core; TX table, emitter arbiter (IR included) and load rules, interlock with three states | ADR-0008, ADR-0014 | `docs/firmware/architecture.md` | firmware-engineer |
| Display and UI | Orient 2.0 in, SPI at most 15 MHz; LVGL 9 plus a secure renderer; MCU-owned bar and prompt | ADR-0005, 0010, 0011 | `docs/ui/ui-architecture.md`, `screen-list.md` | ui-engineer |
| Header and slot | 2 x 9, 2.54 mm; per pin an ESD array, 330 ohm and an isolation-switch channel; 200 and 250 mA outputs; slot SDA and SCL through the same switches, which sit on the gated 3V3_ISO rail; slot DETECT bypasses them through a P-FET sense, so a chip still wakes the device from Stop 2 | ADR-0006 (O-9a, O-9b) | part-selection §8 | electrical-lead |
| Enclosure | Concept A "Crest", PETG and TPU on the MK3 (REQ-352 as amended in 1.0.3) | (Matthew picks the concept, §9) | `design/t1/industrial-design.md`, `docs/mechanical/t1-enclosure.md` | industrial-designer, mechanical-engineer |
| Companion | Scripted, animated; tethered conversational Navi on a dev kit at EVT | ADR-0016 (dev kit) | `docs/navi/t1-scripted-navi.md`, `behaviour-spec.md` | edge-ai-engineer |

### 3.2 Hardware

- **Pin and bus budget:**
  - 105 of 113 MCU I/O are used, 8 spare. REV-003 added 7 (iButton 2, isolation-switch output enable 1, interlock sense 3, charge-window status 1) and REV-003a 1 (HDR_ISO_EN, the 3V3_ISO enable). The shielded-enclosure sense and an optional 5V_LF fault input would leave 6.
  - All three SPI and all four I2C controllers are in use, and seven pins are reserved for the compute interface (t1-buses.md §7).
  - EXTI wake lines are 16 of 16 unless three sources are polled. The new status inputs are polled; the iButton sense uses a comparator line [A] (t1-buses.md §4).
- **Protection at every connector (REQ-608):**
  - USBLC6-2SC6 on the USB data lines.
  - On the header and the slot signals: TPD4E05U06 arrays, 330 ohm, then two SN74CB3Q3245 isolation switches powered from the gated 3V3_ISO rail, open whenever the MCU is unpowered and in standby, at no standby cost (ADR-0006 revision 3; REV-003a R3a-F01).
  - On the iButton data contact: TPD1E05U06, with a divider that keeps the MCU's sense pin under its 4.0 V off-state limit (part-selection §8.5).
  - microSD: ESD part not named yet. VBUS clamp: the TVS2200 is a marginal candidate (X-19).
- **Debug and test (REQ-550 to 556):** 1 x 8 1.27 mm SWD and console header, BOOT0 and RESET buttons inside the case, rail test points, bus pads, shunt links on the switched rails (block-diagram.md §5).
- **BOM** (`bom/t1-should-cost.csv`, 53 lines, aligned with the design by REV-003 R3-F09 and REV-003a R3a-F01 and F09):
  - CAD 267.58 a unit at 5: CAD 47.58 over the CAD 220 top of the requirements §9.1 range and CAD 3.58 over REQ-010's CAD 264 trigger, recorded in ADR-0019 (O-13). CAD 568.35 one-off.
  - The rise from CAD 244.65 is the cell's first real price (CAD 38.79 from the Farnell export page against the CAD 16.26 placeholder, +22.53; R3a-F09) and the 3V3_ISO load switch (+0.40). With the cell from CPC (GBP 12.15 at 1.80 to 1.90 [A]; shipping to Canada unconfirmed) the figure is CAD 250.66 to 251.88.
  - 47.3% of the value is verified (target 80%, WP-025), and 25 lines have no firm MPN. Estimate and assumption lines are CAD 141.05; at -30% to +50% on them the figure is CAD 225.27 to 338.11.
  - Earlier, the rise from the first pass's CAD 218.19 is the MCU's verified price (+6.83), seven more assembly part types (+6.14), the isolation switches (+2.70) and the architecture's additions, now costed: comparator, interlock sense, switched u.FL, VBUS TVS, slot contact block, fifth load switch, iButton parts and RTC LDO (`bom/t1-should-cost.md`).
- **Supply status of key parts:**
  - MCU: 270 each at Mouser and ST direct; Digi-Key.ca shows none (52 weeks) at CAD 22.83 for one.
  - NFC IC: two distributors (Digi-Key.ca 1,213, LCSC 723). CC1101: three.
  - Display: one distributor, 14 in stock.
  - Cell: one listing with 2 in stock and a 28-week lead (190 days indicative at another seller); Varta's minimum order is 600, OEM only.
  - EM4095HMSO16B+: Active at Digi-Key, 36,614 in stock (REV-003 R3-F20).
  - Isolation switch: Digi-Key.ca 2,456; second seller not read.

### 3.3 Power

| Hazard | Layer that works with no firmware | Further layers | REQ |
|---|---|---|---|
| Over-charge, over-discharge, over-current, short | Cell PCM (4.275 V, 2.3 V, 2.0 to 4.5 A with an 8 to 16 ms delay) | Charger VREG default 4.208 V; firmware stops discharge at 3.2 V | 301, 314, 317 |
| Charge current above the cell's 1.0 A | ILIM ceiling, 750 ohm: worst case 0.898 A at the charger's power-on defaults with VBUS up to the eFuse OVLO (power-budget §12) | Charger guard in the secure world: one writer, EN_ILIM held at 1, ICHG at most 896 mA with its accuracy (REV-003b R3b-F03), IINLIM at most 500 mA (ADR-0013) | 314 |
| Charging outside 0 to 45 C | **Hardware window comparator:** charging allowed only inside a window that lies within 0 to 45 C at worst-case tolerances (ADR-0013, X-05) | BQ25896 TS comparators (worst case 0.70 to 45.68 C); JEITA bands | 301, 316, 317, 601 |
| Hot or cold cell while discharging | Every load enable defaults off, so an MCU reset removes the loads; the independent watchdog ends a hang (rule T7) | Secure world reads the thermistor in every state the MCU runs in: SYS_MIN 3.0 V; every 1 to 2 s running, every 60 s in standby, in the boot stage and in recovery (T1 to T6). Hot stop about 58 C, cold stop about -6.5 C (O-12). No cut-off if the MCU cannot run (X-06) | 315, 316 |
| VBUS over-voltage, back-feed | eFuse OVLO about 6 V, survives 23 V; reverse-current blocking; the charger's OTG pin is tied to GND, so its boost cannot start | Charger ACOV about 14 V; OTG_CONFIG never set | 310, 319 |
| Reversed cell | Keyed 3-pin connector and P-FET | — | 318 |
| Header short | TPS2553 limit and thermal shutdown | — | 072, 085, 309 |
| 5 V on a header pin or slot contact with the device off or in standby | Isolation switches powered from the gated 3V3_ISO rail, open whenever 3V3_ISO is off: device off, ship mode, standby (Ioff at most 1 uA at 5.5 V) | Firmware closes them only after boot, through the 3V3_ISO sequence, and drives HDR_ISO_EN low before every Stop 2 entry (ADR-0006) | 071, 085, 305 |
| Peak current above the 2.0 A PCM trip | Rails default off; limiters bound each header output | **Emitter arbiter (IR included) and load rules computed from switch states in the secure world (REQ-321)** | 321 |
| Brown-out | MCU brown-out reset; switched rails pulled off | Charger watchdog returns most registers to defaults (IINLIM and the BATFET bits survive); the charger guard re-checks after any reset | 320 |

- **Budget** (WP-005, its REV-003 round and the REV-003a round; `tools/power_budget.py` re-run 2026-12-02 on the 1,000 mAh cell, now modelling the STM32U585 and the 256 mW backlight; base standby 151.1 uA with every always-on item found):
  - P1 standby 141.5 days worst case (722 mAh worst cell; 178 days on a fresh cell), including the thermistor sampling (+19 uA) and the isolation switches on the gated 3V3_ISO rail (+1 uA; power-budget §10). As first drawn, with the switches on 3V3_MAIN, P1 was 6.0 to 11.5 days and failed REQ-305 (R3a-F01).
  - P2 9.19 h worst case (12.1 h typical) against 8 h; 9.07 to 9.13 h with the isolation rail on 20% of the time, 8.60 h if it is on throughout.
  - Charge 2.43 h typical, and 3.07 h in the worst corner (minimum cell, minimum input, P2 running) against REQ-304's 3 h Should.
  - Ship mode keeps 65% after 6 months at 3% a month (53% at 5%).
  - The script's U585 inputs come from the firmware architecture and part-selection, not from a re-opened DS13086 (FU-01).
- **Architect's re-base (§13)** with the STM32U585 (19.5 uA/MHz at 160 MHz; Stop 2 9.05 uA for the LDO part) and the Orient backlight at its rated 256 mW:
  - P2 9.2 h worst case (12.1 h typical), 1.15 times the target; the script now reproduces it. The re-base's 152-day P1 is superseded by the REV-003a budget above.
  - Sensitivity: 7.4 h with the backlight at 100%, 8.0 h with the NFC field at 200 mA, 6.6 h with both.
  - The P2 target holds at the defined profile, but the margin that the withdrawn 1,320 mAh reading gave is gone. The backlight current and the NFC duty are measured in Proto-A and EVT, and the default brightness stays at or below the profile's 60% until then (X-09).
- **Peak current**, corners with the 20% margin at REQ-072's worst trips and the loaded 3.0 V (power-architecture §4b; §13 re-base):
  - The worst allowed corner is the NFC field at its 350 mA ceiling: 1,879 mA in the committed budget and 1,924 mA re-based (3.8% under the trip).
  - Rule (c) brings these to 1,549 and 1,594 mA.
  - **Rule (d) bounds every allowed combination at 1,687 mA**, or 1,868 mA if every converter were only 80% efficient (their curves are not read). Rule (d) is the guarantee; rules (a) to (c) are the explicit cases the test exercises.
  - Without IR in the arbiter, NFC plus IR was 2,104 mA (REV-003 R3-F04).
- **Header outputs:** 200 mA at 3.3 V and 250 mA at 5 V typical (217 and 268 mA worst trip), off by default (REQ-072 as amended in 1.0.2). Their limit is set by the cell protection's 2.0 A trip, now read from the correct cell sheet (R3-F01 item 4).
- **Low battery:** warn 3.5 V, save state 3.3 V, ship mode 3.2 V or 2%; the boot stage refuses to start below 3.3 V without VBUS. First power-up and fault injection follow power-architecture §4a and §10, firmware architecture §12.6 and the charter's lithium rules: never unattended, current-limited, no real cell for abuse tests.

### 3.4 RF

| Radio | Front end | Band use in the Canada region | Status under the law (WP-014) |
|---|---|---|---|
| Sub-GHz | One CC1101, matching per band group, pi network and switched test connector; antenna in Zone A, 15 mm deep on the board at EVT (X-18) | 315, 433, 915 MHz transmit candidates subject to the TX table; 868 MHz receive-only | Receive allowed with conditions; conducted transmit allowed with conditions; over the air on hold (REQ-417) |
| NFC 13.56 MHz | ST25R3916B, 28 mm flex coil, ferrite at least 34 x 34 mm (Zone B), chips read through the slot | Reader field rows in the TX table | Over the air on hold for uncertified hardware; certified readers within grant allowed; tag reads in the shielded box wait for ruling B |
| 125 kHz | EM4095 on 5V_LF, wound 100 to 150 uH coil, emulation FET | Reader field rows | As NFC |
| IR | 940 nm emitter, 38 kHz receiver, top-face window | Outside the TX table (not radio); inside the emitter arbiter (REQ-321) | Allowed |

- **Coexistence by time, not filtering.** The 32nd harmonic of 13.56 MHz is exactly 433.92 MHz, so the arbiter keeps the NFC field apart from Sub-GHz use (rf-plan §10; REQ-321). IR is now exclusive with every other emitter: rf-plan §10.1 still shows IR allowed with the two reader fields, and rf-engineer aligns it (FU-03).
- **Converters:** forced PWM whenever a radio or the 125 kHz field is on; shielded inductors at least 15 mm from Zones A and B [A] (power-architecture §14).
- **Test setup:** conducted-test setup, leakage threshold (-70 dBm EIRP at 1 m in 1 kHz [A], rf-engineer's proposal in REQ-417) and measurements M1 to M18 are in rf-plan §12 and §14.
- **Measurement route before the EVT freeze** (REV-003 R3-F05; rf-plan §12.4; WP-014 §13):
  - Tier 0 needs only compliance-engineer's one-line A0 acknowledgement and PR-002 Part D (LCR meter, coil coupons, the certified reader, a scope). It gives coil values by LCR, the conducted checks, and the passive pickup test: a coil coupon with the ferrite and a metal stack in a certified reader's field.
  - Tier 1 (S11, SRF and Q with a VNA inside the shielded box) needs Matthew's acceptance of interim ruling A (O-14), conditions VN-1 to VN-8 and PR-002 Part E.
  - Tier 2 (tag reads with the real coil in the box) needs ruling B and the `IL_SHIELD` state.
  - The freeze uses Tier 0 and the decision rule in X-12. Zone A is 15 mm unless a Tier 1 S11 result exists first (X-18).
- **Proto-A chip work over the air** uses a certified reader inside its grant (ELATEC TWN4 MultiTech 2 LF HF), whose FCC ID and IC number for the exact order code are still to be confirmed (RF-R11). The shielded box serves once ruling B exists.
- **Purchases** of RF hardware and RF test equipment wait for check V1b on the day and Matthew's sign-off (REQ-404).

### 3.5 Firmware

- Secure world: bare-metal, event-driven C11 enforcement core; non-secure world: Zephyr behind a thin OS layer, FreeRTOS fallback, decided by a Phase 3 spike on a U5 dev kit (ADR-0008).
- Every action goes through `policy_execute()`: validate the descriptor, look up Table 8.4a, check region and policy acceptance, provenance and class, the TX table, the emitter arbiter and the load budget, build and freeze the prompt, wait for the button, set and read back the indicator, run exactly the frozen action, append to the hash-chained log (firmware architecture §5.2, §7.4).
- Revision 2 of the firmware architecture specifies five secure modules that are not yet written or host-tested (firmware architecture §7.3, §7.4, §12.2 to §12.6):
  - `charger_guard`: the only charger writer; it holds the invariants.
  - `thermal_guard`: REQ-315 in every MCU state.
  - `emitter_arb`: four emitters, no queue.
  - `load_budget`: REQ-321's rail sums from switch states.
  - `interlock`: three states and the `shielded-ok` rows.
- firmware-engineer aligns three charger values and two discharge-guard rules with power-engineer's (X-41, X-42).
- Boot, update and recovery (ADR-0009): immutable boot stage and recovery, two 864 KB internal slots, Ed25519 and BLAKE2b (Monocypher 4.0.2), anti-rollback counters, MCU-only verification, owner-only physical paths. ROM USB DFU and the 8 KB flash page are confirmed from the datasheet (REV-003 R3-F21); behaviour with TrustZone on is still unread.
- Chip format v1 is open and versioned; the reference library passes 4,492 host checks under AddressSanitizer and UndefinedBehaviorSanitizer and optimised (re-run on a scratch copy 2026-12-02; `firmware/mcu/` is unchanged since).
- Budgets [A]: flash 192 KB secure, 672 KB non-secure; RAM 458 KB planned of 786 KB.
- Written fresh; no Flipper code (ADR-0018, Matthew's O-6).
- The firmware documents still number Table 8.4a's last rows as in an earlier draft (A12 for cloud off); requirements 1.0.3 is authoritative, including the new A14 (X-22).

### 3.6 UI and companion

- LVGL 9 in partial mode (non-secure) plus a 12 KB secure renderer for the system bar, prompt, fault, recovery and lab screens (ADR-0010, ADR-0011).
- Timing (ui_budget.py, re-run): SPI1 at most 15 MHz (panel limit), 10 MHz at bring-up; companion region 120 x 120 at 20 fps uses 15.6 ms of 50 at 15 MHz and 23.3 ms at 10 MHz; full screen 82 ms (12 fps); worst input response 35 ms at 15 MHz and 48 ms at 10 MHz with the companion and a screen-change chunk in flight; cold panel wake about 219 ms to a picture. Requirements 1.0.2 records the REQ-250 and REQ-253 readings these numbers force (X-07, X-08); Matthew is asked to accept them explicitly (§9 item 8).
- Home is a 3 x 3 grid with wrap-around: every tool's landing screen in 3 presses (nav_check.py).
- Strings carry term tokens; a release build fails while any used token is not cleared by WP-021 and the brand step (REQ-421).
- T1 companion: scripted state machine within a 64 KB flash and 11 KB RAM cap; the tethered dev kit adds conversation during EVT through the REQ-505 protocol over USB (REQ-514), using the same gate and limits.

### 3.7 Mechanical and industrial design

- Concept A "Crest" (portrait, one hand): antenna and IR "forehead", display in the middle, D-pad, Back and guarded Confirm (3.5 N, below the surface) in the lower third; power on the left edge; chip bay in the upper back entered from the right edge; chip 41 x 28 x 2.6 mm.
- Enclosure CAD (`mechanical/t1/`, build123d): 13 printed parts, all valid solids with watertight STL, all printable without supports (a 0.8 mm TPU overhang and a 4.4 mm bridge are the only exceptions); one interference left (microSD against the D-pad south switch, 25.8 mm3, X-14).
- Stack: 23.15 mm body, set by the 5.08 mm GPIO socket under the display (X-13). The cell is 5.4 mm at most (drawing note), inside the bay's 9.1 mm with foam and swelling reserve.
- Board outline and keep-outs (DXF): Zone A x 10 to 45, y 92.5 to 105 in the committed DXF. It becomes 15 mm deep (y 90 to 105) for EVT (X-18), which leaves 0.4 mm of length slack; mechanical-engineer updates the DXF (FU-10). Coil zone 34 x 34 at (23.5, 73.7); battery bay 36.5 x 54 under the board; four M2 holes, one on the right.
- iButton contact: a 16.25 or 17.35 mm key needs a cup of about 17.9 mm [A], ground contacts on the rim and enough travel to the data face, and emulation against a reader's cup-shaped probe needs a raised boss. The 6 mm opening in the outline can only be the data window (part-selection §8.5; FU-10, before EVT enclosure prints).
- PETG for the shells and TPU for the bumper band and the Confirm guard (REQ-352 as amended in 1.0.3); ASA reserved for a later T2 or T3 case beside a heatsink with an enclosed printer (F33).

### 3.8 Security

- Threat model v0.1 (STRIDE per trust boundary, goals SG-1 to SG-5, residual risks RU-1 to RU-10 for Matthew), tool specs with the fixed-code list and classification method, negative tests NT-001 to NT-154 (`docs/security/`).
- Architecture answers: TrustZone split (PH-5, PH-6), MCU-drawn prompt (GT-2, GT-6), gate-line rules (GT-5), hash-chained log (R-1), signed default-deny TX table and provenance MAC (FW-2, FW-3), isolated slot bus (CH-8), USB charge-only until a mode is picked (US-1). Rulings on G-1 to G-13 are in §8.
- The threat model was written before the MCU was chosen; security-engineer re-runs it against ADR-0003, 0008, 0009 and 0014, including the shielded-enclosure fixture identity of ADR-0014 (FU-09).

### 3.9 Test and verification

- Verification matrix (WP-012, regenerated from requirements 1.0.2 by FU-06, commit 5002d8e): 232 requirements, each with a method, phase and criterion, and 78 Table 8.4a cases. test-engineer updates it for 1.0.3 (REQ-321's rules, REQ-352 and Table 8.4a A14, which adds 6 cases) and adds, in FU-06:
  - one merged fault-injection list (FI-1 to FI-8 from power-architecture §4a; FD-1 to FD-12, FC-1 and FC-2 from firmware architecture §12.6);
  - the device-off header and slot tests of ADR-0006;
  - IR as the fourth emitter in REQ-321's peak-current test;
  - the 4 x 3 interlock table with the fixture-pull test;
  - REQ-251's luminance through the lens (R3-F22);
  - the session record VN-7 for any VNA use.
- Radio fields: in the matrix regenerated from 1.0.2, 24 requirements need a radio field and cannot be verified until REQ-417 is met or a certified module is used, and 14 more are conducted-only for now. Tier 2 in the shielded box may shorten this if ruling B allows.
- Proto-A bring-up plan: lithium rules, current-limited first power-ups, conducted-only radio work, one subsystem at a time, on the U5 kit that PR-002 line A1 now names.

## 4. T2 and T3 platform direction

| Item | T2 Partner | T3 Full | Source |
|---|---|---|---|
| MCU domain | T1's MCU-domain sheets and firmware, unchanged | Same | ADR-0012, ADR-0016 |
| Linux domain | RK3576 SoM (Radxa CM4 class) on a T2 carrier; 4 GB floor set by WP-006 | RK3576 module plus a USB 3 hub and a second Ethernet controller on the carrier, or a module exposing both MACs; RK3588S module as fallback | ADR-0016; platform survey §3, §4 |
| NPU stack | Vendor RKNPU and RKLLM (mainline RK3576 NPU support not ready) | Same | Platform survey §5 |
| Wi-Fi and Bluetooth | Separate pre-certified module; regulatory domain per ADR-0017's rule | Same; tri-band 2 x 2 is a Should | ADR-0017 |
| Compute interface | REQ-505 link on UART with flow control (or SPI), MCU-driven Linux power and reset, wake input; no Linux path to MCU reset, BOOT0 or SWD | Same | ADR-0016 |
| Display | 2.8 in or larger, driven through the MCU's compositor model | Same | ui-architecture §13 |
| Power and heat | Larger cell, USB PD as a Should, Linux rails switched by the MCU: not designed yet | Plus modem power and fanless feasibility (REQ-358): not studied | Power-budget §5; WP-010 |
| Navi dev kit (Proto-A) | Radxa ROCK 4D 8 GB, 6 GB fallback (PR-002 Part C, pending Matthew) | — | Platform survey §7 |

The T2 architecture step (after Proto-A) chooses the module, the Wi-Fi module and mechanism, the power design and the carrier stack-up. REQ-009 (a Could: upgrade a T1 to T2 by adding compute hardware without replacing its main board) is not supported by ADR-0016's form, because the T2 display, cell and case differ; recorded, not pursued. The requirements §9.1 T3 cost range is used only once the carrier parts are priced and the module price refreshed (F31).

## 5. Architecture assumptions AA-1 to AA-5

| ID | Result | ADR | Evidence | What remains |
|---|---|---|---|---|
| AA-1 two domains | **Holds** | ADR-0012 | T1 design is the MCU domain alone; Flipper One uses the same split | — |
| AA-2 SoM on a carrier | **Holds for T2; for T3 with conditions** | ADR-0016 | Radxa CM4 brings out one Ethernet port and shared lanes | T3 carrier silicon or another module (T2 step) |
| AA-3 one platform family | **Holds at SoC level** | ADR-0016 | RK3576 reaches the T3 list on the Flipper One | Module choice (T2 step) |
| AA-4 chips read by the main NFC front end | **Holds** | ADR-0015 | Slot over the coil; tag about 1.7 mm from it | Tap rate and read range with metal behind the coil zone: Tier 0 screening before the freeze, Tier 1 and 2 on EVT hardware after rulings A and B (X-12) |
| AA-5 pre-certified wireless modules | **Holds; REQ-419(c) mechanism carried** | ADR-0017 | Stock Linux lets root change the domain | E1 and module survey; O-10 if only the signed-image fallback works |

## 6. The enforcement boundary, end to end

```mermaid
flowchart LR
  subgraph INIT["Initiators"]
    UI["UI: buttons"]
    APP["Apps (non-secure)"]
    CHIP["Chips (NFC)"]
    USBH["USB host"]
    LNK["Navi and Linux:<br/>T1 tether, T2/T3 link"]
  end
  subgraph S["MCU secure world"]
    VEN["Veneers and link endpoint:<br/>initiator stamped here"]
    POL["policy_execute: Table 8.4a,<br/>region, provenance, TX table,<br/>emitter arbiter, load budget"]
    GATE["Confirm gate: MCU-drawn prompt,<br/>frozen parameters, physical button"]
    EMIT["Emitters, header power, flash"]
  end
  subgraph HW["Hardware backstops"]
    RAIL["Rails default off"]
    IND["Activity LED: OR of TX enables,<br/>read back"]
    ILK["Interlock: antenna,<br/>test load, shielded box"]
  end
  UI --> VEN
  APP --> VEN
  CHIP --> VEN
  USBH --> VEN
  LNK --> VEN
  VEN --> POL --> GATE --> EMIT
  RAIL -.-> EMIT
  ILK -.-> POL
  EMIT -.-> IND
```

| Limit | Enforced where | By what | Hardware backstop | Verified by |
|---|---|---|---|---|
| Region and TX limits, reader fields included (REQ-400(a)) | MCU secure world | Signed default-deny TX table; driver programmed only from table rows | Radio rails default off | Bypass tests as root and over USB (REQ-419); NT suite |
| No over-the-air use before a legal basis (REQ-417) | MCU secure world | Table rows "barred", "conducted only" or "shielded-ok" (ADR-0014) | Conducted-path interlock with three states | Interlock-open, fixture-pull and forged-identity tests |
| Fixed-code only, provenance (REQ-051, 084) | MCU secure world | Classification re-derived at transmit; provenance MAC from a hardware-unique key | — | NT suite, imported and unsigned cases |
| Confirm gate (REQ-159, 172, 419(b)) | MCU secure world | Single secure input, MCU-drawn prompt, frozen parameters, press-then-release rules | Button wired only to the MCU | Table 8.4a cases; gate-line fault tests |
| Barred features (REQ-402) | Absent from code; MCU refuses (A10) | No code path; matrix row A10 | — | Negative tests NT-001 to NT-154, with and without the Navi |
| Lab test mode (REQ-420) | MCU secure world | Settings UI only, owner action plus gate, 10 min time-out, no exported entry point | Interlock must read `IL_TESTLOAD` | Entry-point enumeration test; M16 |
| Shielded-enclosure test (Table 8.4a A14) | MCU secure world | Settings UI only, owner action plus gate, 10 min time-out, fixture sense polled every 10 ms; no effect without a `shielded-ok` row | Field off within 50 ms of the fixture leaving | Fixture-pull and entry-point enumeration tests |
| One emitter at a time; current (REQ-321) | MCU secure world | Emitter arbiter (IR included); load rules computed from switch states | Rails default off; limiters bound each header output; the PCM trips at 2.0 A minimum as the last layer | Peak-current test: every pair of the four emitters and each forbidden combination, header outputs loaded |
| Charge limits while firmware runs (REQ-314) | MCU secure world | `charger_guard`: the only writer; EN_ILIM, ICHG and IINLIM invariants | ILIM ceiling at power-on defaults; OTG pin tied to GND | Host test; bench read-back; second-master write test |
| Discharge temperature (REQ-315) | MCU secure world, boot stage, recovery | `thermal_guard` in every state the MCU runs in | Load enables default off; independent watchdog | Fault cases FI and FD (X-43) |
| Tool-activity indicator (REQ-256) | Hardware and MCU | Flag set and read back before emission | OR gate on transmit enables | Indicator readback test |
| Firmware and TX table integrity (REQ-419(e), 455) | MCU boot stage and update service | Ed25519, anti-rollback; Linux and USB deliver bytes only | No Linux or USB path to BOOT0, reset or SWD | Unsigned-image and modified-table tests from root and USB |
| Security settings (REQ-462, A9) | MCU secure storage | Settings UI plus gate only; Linux reads, never writes | — | A9 cases |
| Linux-owned actions for the Navi (A6, A7, A11 on Linux interfaces) | Navi tool layer on Linux | Tool layer asks the MCU for the prompt and button | — | A6, A7, A11 Navi cases |
| Wi-Fi and Bluetooth region on T2 and T3 (REQ-419(c)) | Module firmware, or the signed release image | ADR-0017 decision rule | — | E1 bypass test |

Initiator paths. UI presses arrive at a secure input service; Confirm never enters the non-secure event queue. Apps call veneers; a first-party tool screen counts as UI only while it holds a live key-event handle (security-engineer to confirm, X-32 note). Chips are read by the secure chip service and can only request; every gated step pauses at the prompt (REQ-205, 214). A USB host can drive only the device's own USB classes; every tool action from it is gated or barred, and the device offers only charging until Matthew picks a mode (REQ-459). The Navi and Linux share one link class on the MCU; the claimed label is shown, not trusted (requirements 1.0.2 Table 8.4a notes). The tether is paired by an owner action and a short code; a leaked pairing gives no more than root on the Linux side: every gated action still needs the press.

Outside the claim, by design: the physical owner paths (SWD, ROM bootloader by the BOOT0 button with the case open, the SoC's own recovery button on T2 and T3); third-party M.2 and USB radios, the dev kit's own Wi-Fi and software Matthew installs (REQ-419(d)); under ADR-0017's fallback, development images Matthew unlocks.

## 7. Cross-domain decision log

"Architect" means decided by chief-architect within the approved baseline; "Matthew" means listed for him in §9 of this document or in requirements §10.2.

| # | Item (raised by) | Ruling | Decided by | Recorded in |
|---|---|---|---|---|
| X-01 | RF arbiter as a power requirement (WP-005, rf-plan D-RF7; REV-003 R3-F04) | Secure-world emitter arbiter, IR included; load rules computed from switch states; derived Must REQ-321, reworded in 1.0.3; a hardware interlock on the enables is reconsidered when transmit-enable signals are confirmed | Architect (REQ-321 is on the O-2 list for Matthew) | ADR-0014; REQ-321 |
| X-02 | EM4095 needs 5 V (WP-005, WP-008) | 5V_LF from the 5V0 boost through its own limiter, default off; 5V0 worst-case sum at most 300 mA, and the 125 kHz field never with the 5 V header output (REQ-321 (b), (d)); EVT ripple acceptance 10 mV p-p [A], LDO post-regulation as fallback; discrete front end if lifecycle fails (now evidenced Active, R3-F20) | Architect | ADR-0013, ADR-0015 |
| X-03 | Header limits 200 mA at 3.3 V, 250 mA at 5 V (WP-005) | Adopted; bench-verified at EVT; re-checked against the correct cell sheet in the REV-003 round, unchanged (R3-F01) | Architect | REQ-072 (1.0.2) |
| X-04 | REQ-071 against REQ-085 (WP-005, WP-019; REV-003 R3-F03) | ESD, 330 ohm and two isolation switches recommended, so the header survives 5 V with the device off; footprints take 330 ohm or 0 ohm; restated as O-9a and O-9b | **Matthew (O-9a, O-9b)** | ADR-0006 |
| X-05 | Charge-temperature window 0.70 to 45.68 C worst case (WP-005) | Hardware window comparator that disables charging outside a window lying within 0 to 45 C at worst-case tolerances, with the MCU absent, hung or in reset; TS network kept as a second layer; real NTC table needed | Architect | ADR-0013 |
| X-06 | Firmware-independent discharge cut-off (WP-005; REV-003 R3-F02) | Not fitted at EVT, on three conditions: the merged fault cases (X-43) pass on EVT boards, every SYS load accepts 3.0 V (X-47), and the measured standby cost of thermistor sampling is acceptable. Otherwise, or if Matthew asks, a comparator on the NTC acting on the BATFET (about 3 to 5 parts [A]); unpopulated footprints on the EVT board if the placement study finds room | Architect (Matthew may ask for it now, §9 item 16) | ADR-0013 |
| X-07 | REQ-253 wake (WP-027) | LED within 100 ms with the screen off; picture within 300 ms [A]; screen within 100 ms when on | Architect | REQ-253 (1.0.2) |
| X-08 | REQ-250 20 fps (WP-027, WP-022 D10) | Applies to the companion region, 120 x 120 on T1 [A]; tearing bench test before the region size is frozen | Architect | REQ-250 (1.0.2) |
| X-09 | Backlight 256 mW against 150 mW budgeted (WP-027) | Panel accepted. Architect's re-base on the 1,000 mAh cell: P2 9.2 h worst case, 7.4 h at full backlight. The budget is re-run on the U585 (R3-F10); the backlight current is measured in Proto-A; ui-engineer keeps the default brightness at or below the P2 profile's 60% until then | Architect | FU-01, FU-11 |
| X-10 | Boot and reset lines off the Linux domain (WP-020) | No Linux line to MCU reset, BOOT0, SWD or debug UART; MCU drives Linux power and reset; no soft jump to the ROM bootloader | Architect | ADR-0016, ADR-0009 |
| X-11 | Conducted-path interlock for the lab mode (WP-020, WP-011 X-2; REV-003 R3-F13) | Sense path on each antenna connection; three states, `IL_ANTENNA`, `IL_TESTLOAD` and `IL_SHIELD`; without the sense, conducted-only rows and A8 behave as barred; `IL_SHIELD` is dormant until ruling B | Architect | ADR-0014 |
| X-12 | Board area against 45 x 105 mm (WP-009, WP-010; REV-003 R3-F05, F24) | Placement feasibility study before schematic freeze. Fallbacks in order: (1) parts and copper over the coil zone, planned only if the Tier 0 passive pickup test shows the metal stack within 3 dB [A] of the ferrite-only case, and confirmed on EVT at Tier 1 or 2; (2) a second board stacked in the 3.9 mm spare thickness; (3) a wider body, which breaks REQ-351's 50 mm Should. With no Tier 0 data at the freeze, Zone B stays copper-free and fallback 2 or 3 applies | Architect (fallbacks 2 and 3: Matthew, with ADR-0012 amended) | ADR-0012, ADR-0015; FU-03, FU-04 |
| X-13 | GPIO socket against the display (WP-010) | Display raised 5.4 mm; body 23.15 mm; foam retention, snap hooks as a tested fallback | Architect | t1-enclosure.md §11 |
| X-14 | microSD, D-pad switch and speaker slots overlap (WP-010) | Control positions stay (ergonomics first); microSD and sound slots move | Architect | FU-10 |
| X-15 | Activity LED colour: red (WP-009) against amber (board outline) | Red; the status LED never shows red or magenta | Architect | FU-10 |
| X-16 | Chip channel: open (WP-009) against closed (WP-010) | Closed channel for EVT (built and checked); open channel is a DVT option | Architect | FU-10 |
| X-17 | Chip detent and the five slot contacts not designed (WP-010) | Assigned; REQ-202 "holds a chip" unproven until the detent exists | Architect | FU-10, FU-02 |
| X-18 | Zone A depth on the board: 12.5 mm against 15 mm (WP-010; REV-003 R3-F05) | 15 mm at EVT: the lawful default that needs no measurement, with 0.4 mm of length slack. 12.5 mm only if a Tier 1 S11 result exists before the freeze | Architect | ADR-0015; FU-03, FU-10 |
| X-19 | VBUS ESD part that stands off 20 V and clamps 8 kV under the eFuse's 28 V absolute maximum (WP-019) | Not settled. Candidate TVS2200 (REV-003 R3-F19: 22 V working voltage, 28.4 V maximum clamp at 40 A, marginal against 28 V); power-engineer evaluates it with a small series impedance or a higher-rated eFuse before any change to REQ-319's [A] 20 V is proposed; BOM line 50 | Architect | FU-01 |
| X-20 | USB D+ and D- shared with the charger's detection (WP-019) | Not connected to the charger; USB data to the MCU only; legacy 500 mA sources tested | Architect | ADR-0013 |
| X-21 | Thermistor sensing (WP-005, WP-019; REV-003 R3-F02) | MCU reads the charger's TS value over I2C1, with SYS_MIN at 3.0 V so the reading works on battery down to 3.0 V, in every state the MCU runs in; the window comparator must not shift the TS thresholds | Architect | ADR-0013 |
| X-22 | Table 8.4a numbering in the firmware documents (WP-020) | The requirements are authoritative (1.0.2: A12 header power and SPI flash, A13 cloud off; 1.0.3 adds A14, arming the shielded-enclosure test) | Architect | FU-05 |
| X-23 | A13's Linux cell; one initiator class on the link (WP-020) | Linux cell Free; note on where cells are enforced | Architect | Requirements 1.0.2 C-09 |
| X-24 | REQ-419(c) on T2 and T3 (WP-007, F50) | ADR-0017 decision rule at the T2 step; F50 carried | Architect; **Matthew (O-10)** if only the fallback works | ADR-0017 |
| X-25 | Monocypher missing from the licence register (WP-020, WP-021) | Done: row L-11 (commit 5002d8e). LVGL, Zephyr, FreeRTOS, ST HAL, CMSIS and RFAL stay candidates, with RKNPU and RKLLM for T2 | Architect | FU-08 |
| X-26 | Flipper firmware reuse (O-6) | Write fresh recommended | **Matthew (O-6)** | ADR-0018 |
| X-27 | ROM bootloader and REQ-512 (WP-019, WP-020) | SWD plus a BOOT0 button inside the case; REQ-501 recovery by a button combination from outside; ROM USB DFU confirmed from the datasheet (DS13086 §3.7, REV-003 R3-F21); its behaviour with TrustZone on is read from AN2606 in the spike | Architect | ADR-0009 |
| X-28 | WP-006 due at G2 but needs the dev kit (WP-004, R-20) | Moved to the Proto-A exit gate | Architect | Requirements §11.1 |
| X-29 | PR-002 line A1 is the NUCLEO-WB55RG (WP-004) | Replaced by the B-U585I-IOT02A in the REV-003 round; its Wi-Fi and Bluetooth modules stay unpowered (R-37); Matthew approves the purchase | Architect (purchase: Matthew) | FU-07; PR-002 |
| X-30 | Low-battery thresholds: companion percentages against power voltages (WP-009) | Voltages are the hard limits; percentage warnings are cosmetic and sit above them | Architect | FU-11 |
| X-31 | Navi spec layout (WP-027 decision 6) | Speech box 8 x 16 font; the MCU's fixed hint replaces the T1 GATE_HINT line; term tokens in sample lines | Architect | FU-11 |
| X-32 | Stray Confirm toast; arming rule (WP-027, WP-009) | "Nothing to confirm" toast accepted (it grants nothing); press-then-release after the 400 ms arming time; the `tool.direct` rule goes to security-engineer | Architect | FU-05, FU-09 |
| X-33 | RF part numbers and datasheet facts in the public repo (WP-019 decision 10) | Part numbers, block diagrams and constraints quoted from public datasheets and application notes are not RF schematics, RF layout or RF firmware under REQ-422; board-specific matching designs, schematic sheets, layout files and capture or replay code follow O-7's default | Architect's reading; Matthew confirms with O-7 | §9 |
| X-34 | Power budget models the WB55 (WP-005 written before WP-019) | Still open after the REV-003 round (R3-F10): power-engineer re-runs it with the U585 and the Orient backlight; the architect's re-base in §3.3 stands in until then | Architect | FU-01 |
| X-35 | Verification matrix and Table 8.4a cases built from a 229-requirement draft (WP-012) | Regenerated from 1.0.2 (commit 5002d8e); updated for 1.0.3 in FU-06 | Architect | FU-06 |
| X-36 | REQ-258 reading (WP-027 decision 3) | A tool's landing screen | Architect | REQ-258 (1.0.2) |
| X-37 | Lost signing key (WP-020 decision 7) | Physical re-provisioning over SWD with data erased, recommended | **Matthew** | ADR-0009 |
| X-38 | Concept A, B or C; 110 mm length; 41 x 28 mm chip (WP-009) | A "Crest" recommended; the CAD is built on it | **Matthew** | §9 |
| X-39 | `danger` and MCU-only red are close (WP-009) | security-engineer decides whether `danger` moves | Architect | FU-09 |
| X-40 | Display retention by foam (WP-010) | Print a coupon; snap hooks only after a strain test | Architect | FU-10 |
| X-41 | Charger register values differ between power-architecture §4a and firmware architecture §12.2 (REV-003 round) | Power-engineer's values govern: IINLIM at most 500 mA (firmware had 1.0 A); the first ICHG write at most 512 mA until the cell reports a temperature inside the charge window; CHG_TIMER 5 h and never above 8 h. firmware-engineer aligns `charger_guard` | Architect | ADR-0013; FU-05 |
| X-42 | Discharge-guard details differ (power rules T2 and T3 against firmware §12.3 to §12.5) | Both sets apply: ship mode at 3.7 V if SYS_MIN cannot be set or read back (T2); the boot stage refuses to start below 3.3 V without VBUS (T3); a gauge reading at or below 3.05 V forces ship mode; readings every 1 to 2 s running and every 60 s in standby. Thresholds are generated from the cell's R-T table (firmware §12.3 rule 3); the 25.1% hot stop and firmware's code 9 are one ADC step apart and converge there | Architect | ADR-0013; FU-01, FU-05 |
| X-43 | Fault-injection lists FI-1 to FI-8 (power) and FD-1 to FD-12, FC-1, FC-2 (firmware) | One merged bench list owned by test-engineer; X-06's condition uses it; FD-12 (MCU held in reset) records the residual and is not a pass case | Architect | FU-06 |
| X-44 | Interlock state names, mechanism and timings differ (rf-plan §12.5 against firmware §7.3) | Firmware's names and row values govern (`IL_SHIELD`, `shielded-ok`; rf-plan defers to them). The mechanism is chosen at schematic time from the two candidates and reviewed by security-engineer. Session limit 10 minutes [A] (rf-plan's value; firmware had 30); field off within 50 ms [A] (firmware's value; rf-plan had 100). Sub-GHz never in the box. Arming is Table 8.4a A14 (requirements 1.0.3) | Architect | ADR-0014; FU-03, FU-05, FU-09 |
| X-45 | Header signal pins in REQ-321's sums (firmware §14.1 item 20) | Counted at 10 mA each when driven high (3.3 V across the 330 ohm series resistor, an upper bound [A]). With the 3V3 header output on and all 13 pins high, the NFC field is limited to 235 mA or refused. A time-limited allowance for the 5 V header with the 125 kHz field needs power-engineer's thermal basis and a REQ-321 change | Architect | REQ-321; FU-01, FU-05 |
| X-46 | Isolation-switch supply: 3V3_HDR (REV-003's suggestion), 3V3_MAIN (electrical-lead, revision 2) or a gated 3V3_ISO rail (REV-003a) | **3V3_ISO (route 1), revision 3.** 3V3_MAIN was rejected by REV-003a R3a-F01: the CB3Q's charge pump draws 1 to 2 mA per part, on or off, so P1 fell to 6.0 to 11.5 days. 3V3_ISO is a load switch from 3V3_MAIN with a pulled-down enable (HDR_ISO_EN), off in standby and whenever the MCU is unpowered; OE is pulled up to 3V3_ISO and driven open-drain. It powers no header pin, so the logic monitor and bench I/O still need no confirm gate (3V3_HDR stays gated). Slot DETECT bypasses the switches. Fallback: SN74CB3T3245PWR on 3V3_MAIN (route 2: +80 uA, P1 97.9 days) | Architect | ADR-0006 |
| X-47 | SYS_MIN at 3.0 V against the SYS loads (firmware §14.1 item 16) | The TPS63802 (1.3 to 5.5 V in) and the TPS61023 (0.5 to 5.5 V in) accept it (power-architecture §3). The backlight driver, not yet chosen, must accept 3.0 V (electrical-lead). The power-tree label "SYS 3.5-4.4 V" is corrected with the R3-F10 re-run | Architect | FU-01, FU-02 |
| X-48 | `guard_bench_mode` for bring-up without a cell (firmware §14.1 item 22) | Accepted under the charter's lithium rules: development units only (A9 "allow development builds"), a permanent banner, emitters barred outside the lab rules. It ends, and the guard runs, as soon as the gauge reports a voltage on BAT, so bring-up steps 3 and 4 run the guard against the decade box on TS | Architect | FU-05 |
| X-49 | Fault pins of the 3V3 header, 5V header and 5V_LF switches (firmware §14.1 item 19) | Route all three to MCU inputs if the pins allow (8 spare); otherwise OR the 5V_LF fault with the header faults. Not needed for the budget | Architect | FU-02 |
| X-50 | Detection latencies of the discharge guard as REQ-315's verification parameters (firmware §14.1 item 18) | Accepted [A]: at most 19 s running and in recovery, and at most 78 s in standby, from reaching the trip to ship mode | Architect | FU-06 |

## 8. Rulings on the threat-model proposals (WP-011 §8)

1.0.1 covered G-3's REQ-207 part, G-7, G-8 apart from the Navi-transfer gate, and G-10.

| ID | Proposal | Ruling |
|---|---|---|
| G-1 | Release-build debug lock a Must (REQ-457) | Design adopts it (ADR-0009 release posture). Priority raise: Matthew, O-11(a), recommended yes |
| G-2 | MCU writes the prompt; outside text labelled; parameters frozen; prompt rate limit | REQ-159 amended in 1.0.2; ADR-0011; rate limit (6 a minute then 30 s [A]) is firmware design |
| G-3 | REQ-221 (uncopyable tags) a Must for key and link chips | Design rule now: key and link chips only on AES challenge-response tags (NTAG 424 DNA class [A]); firmware implements the challenge. Priority raise: Matthew, O-11(b), recommended yes |
| G-4 | Anti-rollback and a lost-key path | Anti-rollback adopted (ADR-0009); lost-key remedy is Matthew's (X-37) |
| G-5 | Gate-line rules | Adopted (firmware architecture §6.1); electrical-lead adds a hardware pull and filter on the Confirm line; Table 8.4a and fault cases test it |
| G-6 | MCU-held append-only, hash-chained log | Adopted (log service, ADR-0008) |
| G-8 | Navi transfer gated from the UI as well | REQ-217 and Table 8.4a A7 amended in 1.0.2: gate on both devices, mutual authentication |
| G-9 | PIN rules, key hierarchy, REQ-454 a Must | Key hierarchy adopted as design (hardware-unique key plus an optional PIN-derived key); REQ-454 stays a Should, recommended (O-11(c)); residual risk RU-3 stays for Matthew |
| G-11 | External content in memory never becomes instructions; ability packs carry no tool grants | REQ-160 and REQ-203 amended in 1.0.2 |
| G-12 | Radio self-test receive-only or conducted | REQ-555 amended in 1.0.2 |
| G-13 | USB HID allow-list and no auto-mount on the T2/T3 host port | Adopted as T2/T3 design direction (embedded-linux-engineer, T2 step); no requirement change (REQ-171 warns already) |

## 9. Decisions for Matthew

New at this gate, revised after REV-003. Items 1, 2, 8, 9 and 14 are needed at G2; the others have defaults.

| # | Decision | Recommendation | Default until decided | Needed by |
|---|---|---|---|---|
| 1 | Sign off the architecture: ADR-0003 to ADR-0018 (MCU, radios, battery, display, firmware split, UI, power and RF enforcement, T2/T3 direction). REV-003 held ADR-0006, 0013, 0014 and 0015 for its Majors; they were revised. After REV-003b all of ADR-0003 to ADR-0019 can be signed; ADR-0019 goes with item 6 | Accept | ADRs stay Proposed; no EVT schematic work | G2 (about 2026-12-23) |
| 2 | The two entry criteria that cannot be met by G2: BOM verified to 80%, and WP-014 part 2 | Make both conditions with triggers, as REV-003 recommends. The 80% before the EVT purchase request (G3). WP-014 part 2 before PR-002 Part B (the RF dev kits), before FU-03 part 2 starts and before the first conducted RF test. Parts D and E keep their own gates in PR-002 (D: the A0 acknowledgement, the reader's FCC ID and IC number, V1b on the day; E: ruling A accepted and VN-1 to VN-8 met), so this condition does not hold up the Tier 0 route (REV-003a R3a-F02). Default deny keeps every emitter off without it | They stay blockers, and G2 cannot pass on its date | G2 |
| 3 | O-9a: header pins 20 mA (REQ-071) against short survival (REQ-085), with the device on | Amend REQ-071 to 2 mA logic drive; loads on the power pins | 330 ohm fitted; REQ-071's 20 mA recorded as not met | EVT schematic freeze |
| 4 | O-9b: 5 V on a header pin or slot contact while the device is off | Two isolation switches on the gated 3V3_ISO rail (route 1): +CAD 3.98 a unit, two MCU pins, about 72 mm2, no standby cost (P1 141.5 days), P2 8.60 h worst case if the header is in use throughout. REV-003b found route 1 sound | Switches in the design and the BOM | EVT schematic freeze |
| 5 | O-12: REQ-609 asks for -10 C on battery (Should); the thermistor reading saturates at about -6.5 C | Accept -6.5 C on T1; revisit with the cell's real R-T table | As recommended | EVT schematic freeze |
| 6 | O-13 and ADR-0019: T1 unit BOM CAD 267.58 against the CAD 220 top of the range and CAD 3.58 over REQ-010's CAD 264 trigger; the 5-unit build's CAD 1,338 against §9.2's EVT line of CAD 800 to 1,100. The overrun is the cell's first real price (R3a-F09) | Keep the range and the trigger; sourcing-scout confirms whether CPC ships the cell to Canada (about CAD 251 a unit [A]); decide again at 80% verified | As recommended; nothing is bought before he decides | EVT purchase request |
| 7 | O-14: accept WP-014's interim ruling A: a VNA drives the project's own coils and antennas only inside the shielded box, under VN-1 to VN-8 | Accept. The freeze does not depend on it | No VNA into any coil or antenna; antenna S11 unmeasured at the freeze | Before PR-002 Part E or any VNA use |
| 8 | Accept the readings C-01 (REQ-250: 20 fps applies to a 120 x 120 companion region) and C-02 (REQ-253: a picture within 300 ms from a dark screen) of requirements 1.0.2. Both narrow Musts under D-05 (REV-003 R3-F18) | Accept: the panel's 66 ns write cycle forces them | The readings stand as written | G2 |
| 9 | Accept check V1b as complete for G2 with its named residuals: ISED keeps no orders list that could be found, and the 2026-12-02 Gazette issue was not yet listed (WP-014 §12, second entry) | Accept; a full re-run on every RF purchase day | The G2 criterion counts as met only once he accepts | G2 |
| 10 | O-11: raise REQ-457 and REQ-221 (key and link chips) to Must; keep REQ-454 a Should | Yes, yes, keep | Shoulds; the design meets the first two anyway | Phase 3 |
| 11 | O-6 (ADR-0018): reuse Flipper firmware or write fresh | Write fresh | No Flipper code copied | Before MCU firmware work (now) |
| 12 | Lost signing key: physical re-provisioning with user data erased (ADR-0009) | Accept | As recommended | Before keys are generated |
| 13 | Industrial design: concept A, B or C; 110 mm; 41 x 28 mm chip; magenta ring around Confirm | A, 110 mm, 41 x 28 mm, ring yes | Concept A (the CAD is built on it) | Before EVT enclosure prints |
| 14 | Accept the threat model's residual risks RU-1 to RU-10 | Accept; RU-3 is the one that a mandatory PIN would close | Unaccepted | G2 |
| 15 | O-7 and O-8, and X-33's reading of REQ-422 (REV-003 R3-F23). The T1 board file will contain the RF layout, so under O-7's default the whole KiCad project and its fab outputs are private | O-7 (a), O-8 (a), confirm X-33 | Nothing RF is committed to this repository | Before the first schematic commit |
| 16 | X-06: fit a firmware-independent discharge cut-off now | Not now. It is added if an EVT fault case fails, and its footprints are placed if the area allows | Not fitted | Any time before EVT schematic freeze |

Later: O-10 (only if ADR-0017's first branch fails, at the T2 step); fallback 2 (a second board) or 3 (a wider body) if the board-area study needs one (X-12, ADR-0012).

Still open from before (requirements §10.2 and `docs/STATUS.md`):
- O-1, O-2 (38 Musts, including REQ-321 as reworded in 1.0.3), O-3, O-4, and O-5, which is time-critical: it starts the ISED clock that blocks EVT RF verification.
- D-09's confirmation.
- The Proto-A plan, and PR-001 and PR-002 Parts A to E (program-manager, `docs/plan.md` §5).
- The Navi dev kit; WP-011's tool-scope items D-A to D-D; the companion's name and look and the cloud provider.

## 10. Open risks

The register is `docs/risks.md` (program-manager). The REV-003 round changes it as follows; program-manager applies the changes and scores (FU-07). Rows marked "applied" were in the register at commit c77c721, which this revision read at the end.

| Risk | Change proposed by this revision |
|---|---|
| R-04 cell | Data settled from four agreeing sources at 1,000 mAh and 1,000 mA. Still open: written Varta confirmation, the lifecycle ("EOL" in the sheet header), a small-quantity route (minimum order 600, OEM only), 2 in stock at CPC, and a 28-week lead (190 days indicative elsewhere) |
| R-26 MCU stock | Unchanged; price now CAD 22.83 at quantity 1 (Digi-Key.ca, zero stock there) |
| R-27 board area | Partly applied (the Tier 0 route and its 2027-01-08 trigger). Still to add: Zone A at 15 mm adds about 88 mm2 of keep-out and the isolation switches with their 3V3_ISO load switch about 72 mm2; unpopulated comparator footprints would add more |
| R-29 EM4095 | Re-rate down: Active at Digi-Key, 36,614 in stock, 30-week factory lead (R3-F20) |
| R-31 VBUS ESD | The TVS2200 is a candidate but marginal against the eFuse's 28 V; power-engineer evaluates it (FU-01) |
| R-32 BOM over the range | Applied: red (L5 x I3 = 15). Now CAD 267.58, over the CAD 264 trigger on point values (R3a-F09); ADR-0019 and O-13 are the decision |
| R-37 PR-002 line A1 radios | Applied by program-manager; the B-U585I-IOT02A's Wi-Fi and Bluetooth modules stay unpowered |
| New: P2 battery-life margin (R3-F01) | At 1,000 mAh, P2 is 9.2 h worst case re-based against 8 h. Full backlight (7.4 h) or a doubled NFC duty (8.0 h) puts it at or under the target. Mitigations: measure both in Proto-A and EVT; keep the default brightness at or below 60%; a larger certified cell is power-engineer's lever |
| New: REQ-321 headroom on unread efficiencies (R3-F04) | The converters' efficiency curves are not read. Rule (d) holds the peak at 1,868 mA even at 80% efficiency, so the risk is in the rail limits, not the trip |
| New: REQ-315 residual (R3-F02) | No cut-off if the MCU cannot run; REGN's standby cost is unmeasured. EVT fault cases decide X-06, and the comparator footprints make the fallback a population change |
| The measurement route (R3-F05) | Applied as RF-R10 to RF-R12 (rf-plan's IDs) and in R-27 and R-05: Tier 0 depends on A0 in writing, the reader's FCC ID and IC number, the LCR meter's stock (a 16-week lead if it runs out) and Part D's approval date; Tier 1 depends on O-14 and Part E, which does not fit the CAD 2,500 envelope |
| Isolation-switch supply (R-44, R3a-F01) | Fixed in the design (route 1, 3V3_ISO); R-44 closes when REV-003b confirms it. Still open: JLCPCB stock of the SN74CB3Q3245 (an extended part assumed), a second seller, and the Ioff case with both sides above 0 V (part-selection §8.6 test 6) |
| New: pins and wake lines | 8 spare pins after HDR_ISO_EN, 6 if the shielded-box sense and a 5V_LF fault input are added; EXTI 16 of 16 GPIO lines |
| New: cell sourcing (R-04, R3a-F09) | Varta sells in multiples of 120 with a minimum of 600, OEM only; the Farnell export page shows no stock and a 28-week lead; CPC lists 2. EVT needs 6 to 10 cells in one order; a Varta or Novapart quote at 120 and 600 before DVT |
| New: REQ-609 on T1 | Not met at -6.5 C unless Matthew picks O-12 (b) |

## 11. Follow-up work packages

Numbers were issued by program-manager in `docs/plan.md` (WP-029 to WP-041; next free WP-042). Each package is briefed with `docs/templates/work-package.md` when it starts. Items added in revision 2 are marked "R2".

| FU | WP | Owner | Scope | Needed before |
|---|---|---|---|---|
| FU-01 | WP-029 | power-engineer | Re-run `tools/power_budget.py` with the U585, the Orient backlight, chip-detect current in P1 and the companion's animation duty (R3-F10); design the hardware charge window (ADR-0013); battery connector (3-pin, keyed, at most 1.2 mm); VBUS ESD with electrical-lead, evaluating the TVS2200 (X-19); REQ-321 limits; Varta drawing, PCM short-circuit data and self-discharge through datasheet-researcher. **R2:** written Varta confirmation of capacity, charge limit, timer and termination, lifecycle and a small-quantity route, with sourcing-scout; the cell NTC's R-T table, then RT1 and the TS codes (with firmware-engineer); BQ25896 REG10 layout, monitor current and conversion time; TPS63802 and TPS61023 efficiency at 0.5 to 1.5 A; eFuse limit tolerance; unpopulated footprints for the X-06 comparator if FU-04 finds room; the power-tree label "SYS 3.5-4.4 V" (X-47); a thermal basis if a time-limited allowance for the 5 V header with the 125 kHz field is ever wanted (X-45) REV-003b R3b-F02 and F03: choose the 3V3_ISO load switch (off leakage about 1 uA, pulled-down enable) and confirm the slot-detect P-FET sense against the divider or slot-switch options; settle whether SYS_MIN survives a charger watchdog reset; model the OE pull-up as designed (100 kohm to 3V3_ISO). | EVT schematic freeze |
| FU-02 | WP-030 | electrical-lead | `docs/interfaces/compute-interface.md` per ADR-0016 (by the T1 EVT gate); transmit-enable OR gate inputs and the interlock sense lines with rf-engineer; Confirm-line pull and filter (G-5); slot contact wiring; WP-025 sourcing to 80% verified; part-selection and BOM kept current. **R2:** isolation switches, the BQ25896 OTG pin to GND and pull-downs on every load enable (T7) in the schematic; the `IL_SHIELD` fixture sense input; fault inputs for the 3V3 header, 5V header and 5V_LF switches (X-49); the backlight driver accepts SYS down to 3.0 V (X-47); EM4095HMSO16B+ and its evidence on BOM line 13 (R3-F20); SN74CB3Q3245 stock at LCSC and Mouser; the "45 x 103" left in part-selection §2.2 REV-003b R3b-F02 and F06: the 3V3_ISO load switch and HDR_ISO_EN on the schematic; the pin-choice rule for HDR_BUS_OE (open drain) and HDR_ISO_EN (pull-down); a SLOT_DETECT filter footprint; one pricing basis for the BOM (R3b-F04). | EVT schematic freeze |
| FU-03 | WP-031 | rf-engineer | Interlock mechanism (ADR-0014); transmit-enable signals (CC1101 GDO list, ST25R3916B field-on); coupled-coil measurement with metal behind the ferrite (X-12); Zone A depth (X-18); TPU band over Zone A. **R2:** in three parts behind their rulings: part 1 Tier 0 (after A0 and PR-002 Part D), part 2 Tier 1 (after O-14, VN-1 to VN-8 and Part E), part 3 Tier 2 (after ruling B and `IL_SHIELD`). Also: rf-plan §10.1's IR cells set to "no" (REQ-321 (a)); interlock state names aligned with the firmware's (X-44); the enclosure size (VN-8) and the measurement margin of VN-4 | Board-area study (part 1) |
| FU-04 | WP-032 | pcb-layout-engineer, with rf-engineer and mechanical-engineer | Placement feasibility study on the 45 x 105 mm outline, with the fallback order and the Tier 0 decision rule of X-12. **R2:** Zone A 15 mm deep; the isolation switches and their 3V3_ISO load switch (about 72 mm2); unpopulated X-06 comparator footprints if they fit. Fallback 2 or 3 amends ADR-0012 and goes to Matthew | EVT schematic freeze |
| FU-05 | WP-033 | firmware-engineer | Align Table 8.4a numbering and the link class with the requirements (now 1.0.3, including A14); REQ-321 arbiter; interlock-gated rows; event and reason-code header; U5 spike plan. **R2:** write and host-test `charger_guard`, `thermal_guard`, `emitter_arb`, `load_budget` and `interlock`; align IINLIM at most 500 mA, the first ICHG write at most 512 mA and the timer at 5 to 8 h (X-41); the 3.7 V fallback and the 3.3 V boot refusal (X-42); the 10-minute shielded session and 50 ms field-off (X-44); header pins at 10 mA in the sums (X-45); `guard_bench_mode` conditions (X-48). AN2606 and RM0456 for the ROM bootloader with TrustZone on (the 8 KB page and USB DFU are now confirmed) REV-003b R3b-F02 and F03: the 3V3_ISO sequence (ISO on, wait, OE low; off in reverse), HDR_ISO_EN low and the switches open before every Stop 2 entry with a host test of every entry path, parking the 15 MCU-side pins while ISO is off, and ICHG_CAP at most 896 mA with an accuracy term. | Phase 3 spike |
| FU-06 | WP-034 | test-engineer | Matrix and Table 8.4a cases regenerated from 1.0.2 (done, commit 5002d8e); bring-up plan on the U5 kit; peak-current and interlock tests. **R2:** update for 1.0.3 (REQ-321, REQ-352, A14); one merged fault-injection list (X-43); the device-off header and slot tests (ADR-0006); IR as the fourth emitter; the 4 x 3 interlock table and fixture-pull test; detection latencies as REQ-315's parameters (X-50); REQ-251 through the lens (R3-F22); a VN-7 session record template REV-003b R3b-F01 and F02: ADR-0006 tests 1 to 8 in the matrix, with test 7 (standby current) run on every Stop 2 path. | EVT gate (REQ-558) |
| FU-07 | WP-035 | program-manager | Number FU-01 to FU-13 (done); apply §10 to `docs/risks.md`; PR-002 line A1 to a U5 kit (done in the REV-003 round); WP-006 to G3; BOM into `docs/budget.md`. **R2:** PR-002 Parts D and E and the Tier 0 dates; plan.md's G2 table for V1b (R3-F06); REQ-404 in the EVT purchase request's checklist (R3-F23); the certified reader priced (WP-024) | Proto-A start |
| FU-08 | WP-036 | compliance-engineer | Licence-register rows (L-11 done; X-25's other candidates); WP-014 part 2 (TX table, V4 to V6, leakage level); V1b at G2 (done, with residuals) and on every RF purchase day; view on the interlock as REQ-420's enforcement. **R2:** A0 in writing (LCR meter and passive coupon outside REQ-417) before Part D; ruling B (tag reads in the box) and the `shielded-ok` rows; the certified reader's FCC ID and IC number with sourcing-scout; the cell's certificates and test reports (REQ-408) | G2 conditions in §9 item 2 |
| FU-09 | WP-037 | security-engineer | Threat model re-run against ADR-0003, 0008, 0009, 0014; key hierarchy; AES chip design for key and link chips; `tool.direct` rule; Monocypher review; colour question X-39. **R2:** review of the `IL_SHIELD` fixture identity (ADR-0014; rf-plan §12.5 item 8: a coded resistor guards against accidents, not against the owner) | EVT gate |
| FU-10 | WP-038 | mechanical-engineer with industrial-designer | microSD and speaker positions (X-14); LED colour note (X-15); detent; slot contact block; display retention coupon; changes after FU-04. **R2:** Zone A 15 mm in the outline DXF (X-18); the iButton cup, rim ground contacts, data travel and an emulation boss (R3-F12); TPU confirmed at the print coupon (REQ-352) | EVT enclosure prints |
| FU-11 | WP-039 | ui-engineer with edge-ai-engineer | Navi spec layout items (X-31); low-battery mapping (X-30); tearing bench test; companion region freeze. **R2:** default brightness at or below 60% until the backlight is measured (X-09); the shielded-test banner and arming screen (A14) | Phase 3 |
| FU-12 | WP-040 | embedded-linux-engineer | Proto-A experiment E1 and the module survey for ADR-0017; follow-up lookups (platform survey §8); REQ-101 vendor-kernel path; G-13 rules | T2 architecture step |
| FU-13 | WP-041 | datasheet-researcher (through each owner) | Varta drawing; AN2606 U5 section; ST25R3916B datasheet; CC1101 GDO list; full EM4095 datasheet; TSOP382 series; ST7789V sleep-out time. **R2:** BQ25896 REG10 and REGN current; TPS63802 and TPS61023 efficiency curves; TVS2200 datasheet; STM32U585 Table 2 and Table 27 (FT pins for I2C4 and the slot) | EVT schematic freeze |

## 12. Gate package for REV-003 and its delta review

### 12.1 G2 entry criteria (`docs/plan.md` §1)

| Criterion | Status at revision 2 (2026-12-02) |
|---|---|
| ADRs for AA-1 to AA-5 and the module regulatory domain; compute-interface form chosen | Done: ADR-0012, 0015, 0016, 0017 (Proposed) |
| T1 block diagram and parts with a second source or a recorded reason (R-01 to R-04) | Done, with residuals: display at one distributor (R-03); cell data settled from four sources but not yet confirmed by Varta in writing (R-04, R3-F01); MCU stock thin (R-26); EM4095 now evidenced (R3-F20) |
| T1 BOM verified coverage at 80% or more | **Not met: 47.3%** (CAD 126.53 of 267.58; was 35.9%). REV-003 and REV-003a recommend a condition before the EVT purchase request (§9 item 2) |
| REV-002 actions F36 to F46 applied | Done except F46: STATUS.md and Matthew's O-2 and D-09 answers (lead session and Matthew at sign-off; R3-F15) |
| STATUS.md updated | Lead session (R3-F15) |
| Check V1b logged again (C6) | **Done for G2, with named residuals** (WP-014 §12, second entry, committed 9c82f85). No order under Radiocommunication Act s.5.01 appears in the Justice Laws list of regulations, the Gazette Part II indexes to 2026-11-18 or ISED's overview page. ISED keeps no orders list that could be found, and the 2026-12-02 issue was not yet listed. Matthew accepts the residuals (§9 item 9); a full re-run is due on every RF purchase day |
| `docs/risks.md` reviewed | Done at commit 5002d8e (FU-07); program-manager is applying the REV-003 round's changes (§10) |
| WP-014 part 2 | **Not delivered**, apart from the interim ruling A (WP-014 §13). REV-003 recommends a condition with three triggers (§9 item 2) |
| WP-012 skeleton | Regenerated from 1.0.2 (commit 5002d8e: 232 requirements, 78 Table 8.4a cases); FU-06 updates it for 1.0.3 |
| Matthew's sign-off and decisions | Pending (§9) |

### 12.2 Review inputs for the delta review

| Area | Files |
|---|---|
| The review | `docs/reviews/REV-003-architecture.md`; the closure table in §12.4 |
| Requirements | `docs/requirements.md` 1.0.3: "REV-003 fixes (1.0.3)" (C-15 to C-22); REQ-321, REQ-352; Table 8.4a A14 and its enforcement note; §10.2 O-9a, O-9b and O-12 to O-14 |
| Architecture and decisions | This file (revision 2); ADR-0003, 0004, 0005, 0006, 0007, 0009, 0010, 0012, 0013, 0014, 0015 and 0018, each with a "Revisions" section |
| Power (commit bf51be3) | `docs/hardware/power-architecture.md`, `docs/hardware/power-budget.md`, `tools/power_budget.py` |
| Electrical (commit bf51be3) | `docs/hardware/part-selection-t1.md` §1, §2.2, §2.6, §8.3 to §8.6; `docs/hardware/block-diagram.md`; `docs/interfaces/t1-buses.md`; `bom/t1-should-cost.csv` and `.md` |
| Firmware (commit bf51be3) | `docs/firmware/architecture.md` revision 2: §3.1, §6.4, §7.1 to §7.4, §12.1 to §12.8, §13 to §15 |
| RF and compliance (commit 9c82f85) | `docs/hardware/rf-plan.md` §12.4 to §12.6 and §14; `docs/compliance/WP-014-legal-status-canada.md` §12 and §13; `docs/compliance/ISED-enquiry-draft.md` (question 5) |
| Program (commit c77c721) | `docs/plan.md`, `docs/budget.md`, `docs/risks.md`, `docs/purchasing/PR-002-proto-a-dev-kits.md` |
| Unchanged since REV-003 | Everything else in the gate package REV-003 reviewed at commit 10e1983 |

### 12.3 Checks run for this revision (2026-12-02)

| Check | Result |
|---|---|
| Requirements counts by script (throwaway, §13) | 232 IDs, no duplicates; Musts T1 121, T2 151, T3 157; 73 with [A], 42 of them Musts; Table 8.4a 14 rows. The same script reproduces 1.0.2's stated counts on the pre-edit copy |
| Cross-references and figures by script | Every REQ, ADR, O-, X-, FU-, WP, R3-F, R-, FI, FD, VN, RF-R and Table 8.4a reference in this file, the ADRs and requirements 1.0.3 resolves ("O-9" survives only in the 1.0.2 records and in "restated as O-9a and O-9b"); every repository path named exists except the planned `docs/interfaces/compute-interface.md` (FU-02) and the charter's `hardware/fab/`; each figure quoted from a source document appears in it; the withdrawn figures appear only in revision notes |
| `tools/power_budget.py` | Re-run: reproduces every budget figure quoted in §3.3 |
| Architect's re-base | With the budget's own inputs it reproduces the committed NFC corner (1,879 mA); with the U585 and the 256 mW backlight it reproduces firmware-engineer's re-based corner (1,924 mA, firmware architecture §7.4) |
| BOM CSV sums | 53 lines; CAD 267.58 a unit, CAD 568.35 one-off, re-summed by the lead after REV-003a: match `bom/t1-should-cost.md` and `bom/rollup_r3a.py` |
| Verification matrix CSV | 232 rows; 24 need a radio field and 14 are conducted only |

Not run: the firmware host tests (`firmware/mcu/` is unchanged since the 2026-12-02 run), the UI budget scripts and the enclosure CAD (both unchanged); no datasheet was re-opened; no KiCad files exist yet (no ERC or DRC).

### 12.4 REV-003 closure (R3-F01 to R3-F24)

| Finding | Severity | Status | Fixed where | What remains, and who |
|---|---|---|---|---|
| R3-F01 cell data, ILIM ceiling | Major | Fixed, with a residual | power-architecture §0, §1, §6, §9; power-budget §1, §6; `tools/power_budget.py` §1; BOM line 23 (bf51be3); ADR-0013; requirements C-16, C-19 | Varta's written confirmation (FU-01, FU-13, sourcing-scout). The design uses the conservative reading meanwhile |
| R3-F02 discharge temperature below 3.5 V, in standby and in recovery | Major | Fixed, with a residual | power-architecture §4, §4a, §7; power-budget §3, §8; firmware architecture §12.1 to §12.8; ADR-0013; X-06, X-42, X-43, X-48, X-50; requirements C-17 | Bench evidence at EVT (FU-06). The case where the MCU cannot run is X-06's residual; REQ-609 is O-12 |
| R3-F03 5 V on the header with the device off | Major | Fixed in the design; Matthew decides | part-selection §8.3 to §8.6; block diagram; t1-buses §5 to §7; BOM line 45; ADR-0006, ADR-0007; requirements C-18 and §10.2 O-9a, O-9b; X-04, X-46 | O-9a and O-9b (Matthew); board area (FU-04) |
| R3-F04 REQ-321 fails its analysis | Major | Fixed | power-architecture §4b; power-budget §2, §7, §9 and the script's §10 and §14; firmware architecture §7.4; REQ-321 reworded (requirements C-15); ADR-0013, ADR-0014; §3.3; X-01, X-45 | rf-plan §10.1's IR cells (FU-03); efficiency curves (FU-01, FU-13); the budget's U585 re-base (R3-F10) |
| R3-F05 no lawful, funded measurement route before the freeze | Major | Fixed in the plan; Matthew decides | WP-014 §13 (interim ruling A, VN-1 to VN-8) and rf-plan §12.4, §12.6 and §14 (9c82f85); plan.md §3a and PR-002 Parts D and E (c77c721); ADR-0015, ADR-0004; X-12, X-18; requirements §10.2 O-14 | O-14 and Parts D and E (Matthew); A0 and ruling B (FU-08); the reader's FCC ID and IC number (FU-08) |
| R3-F06 V1b incomplete and uncommitted | Major | Fixed | WP-014 §12, second entry (committed 9c82f85); §12.1 | Matthew accepts the residuals (§9 item 9); plan.md's G2 table still says "Not met" at c77c721 (FU-07); a re-run on each RF purchase day |
| R3-F07 EN_ILIM and OTG | Minor | Fixed in the design | power-architecture §1 item 1, §2, §4a (I1 to I5); firmware architecture §12.2 (I-1 to I-8); ADR-0013; X-41 | Value alignment (FU-05); the OTG tie and pull-downs in the schematic (FU-02) |
| R3-F08 I/O count, package variant, pin budget | Minor | Fixed | part-selection §2.2, §2.6; t1-buses §4, §7; BOM line 1; ADR-0003 | DS13086 Table 2 re-read by electrical-lead's side (FU-13) |
| R3-F09 BOM against the design | Minor | Fixed; coverage open | `bom/t1-should-cost.csv` and `.md` (52 lines, additions costed); §3.2 | 80% verified (WP-025; §9 item 2); the range (O-13) |
| R3-F10 STM32WB55 still described | Minor | Partly fixed | PR-002 line A1 is the B-U585I-IOT02A (c77c721); the §3.3 re-base stands in for the budget | Budget and power-tree diagram re-run on the U585 (FU-01) |
| R3-F11 TPU outside REQ-352 | Minor | Fixed | REQ-352 (requirements C-20) | TPU confirmed at the EVT print coupon (FU-10) |
| R3-F12 iButton interface | Minor | Fixed electrically; geometry open | part-selection §8.5; block diagram; t1-buses; BOM lines 8 and 46; §3.2, §3.7 | Contact geometry before EVT enclosure prints (FU-10) |
| R3-F13 no shielded-enclosure state | Minor | Fixed in the design, dormant | firmware architecture §7.3; rf-plan §12.5; ADR-0014; Table 8.4a A14 (requirements C-21); X-44 | Mechanism at schematic time (FU-02, FU-03); security review (FU-09); ruling B (FU-08) |
| R3-F14 Monocypher register row | Minor | Fixed | Licence register row L-11 (commit 5002d8e); ADR-0018 | — |
| R3-F15 STATUS, O-2, D-09 | Minor | Assigned | — | Lead session (STATUS.md); Matthew's O-2 answer and D-09 confirmation at G2 sign-off |
| R3-F16 entry criteria | Minor | Partly fixed | Matrix from 1.0.2 and the risk review (5002d8e); V1b (R3-F06); §12.1 | BOM 80% and WP-014 part 2 as conditions (§9 item 2) |
| R3-F17 ADR form | Note | Fixed in the ADRs touched | A "Reversible" line in ADR-0003, 0004, 0005, 0006, 0007, 0009, 0010, 0012, 0013, 0014, 0015 and 0018 | The field in `docs/templates/adr.md` (outside this package's files: lead session); ADR-0008, 0011, 0016 and 0017 when next touched; the ST25R3916B datasheet (FU-13) |
| R3-F18 C-01, C-02 to Matthew | Note | Listed for Matthew | §9 item 8 | Matthew |
| R3-F19 VBUS clamp candidate | Note | Recorded | X-19; BOM line 50 | Evaluation (FU-01) |
| R3-F20 EM4095 evidence | Note | Recorded | ADR-0015; §3.2; §10 (R-29) | Part number on BOM line 13 (FU-02); R-29 re-rated (FU-07) |
| R3-F21 ASSUMPTION marks closable | Note | Applied to the ADRs | ADR-0003, 0005, 0009, 0010 | ASSUMPTION registers of firmware-engineer, ui-engineer and electrical-lead; TrustZone-on bootloader behaviour (FU-05, FU-13) |
| R3-F22 luminance through the lens | Note | Assigned | ADR-0005 | Measurement at EVT (FU-06) |
| R3-F23 O-7, O-8 before schematics | Note | Listed for Matthew | §9 item 15 | Matthew, before the first schematic commit; REQ-404 on the EVT purchase request checklist (FU-07) |
| R3-F24 ADR-0012 and fallback 2 | Note | Fixed | ADR-0012; X-12 | — |

### 12.5 REV-003a closure (R3a-F01 to R3a-F16)

REV-003a (`docs/reviews/REV-003a-architecture-delta.md`, WP-042): FAIL, 0 Blocker, 1 Major, 8 Minor, 7 Notes. The fixes below are for REV-003b (WP-043).

| Finding | Severity | Status | Where |
|---|---|---|---|
| R3a-F01 isolation switches on the always-on rail | Major | Fixed: route 1, the gated 3V3_ISO rail; P1 141.5 days | ADR-0006 revision 3; part-selection §8.4 to §8.6; power-budget §10; t1-buses; BOM lines 45 and 53; X-46; §9 item 4; requirements §10.2 O-9b |
| R3a-F02 §9 item 2 would block PR-002 Part D | Minor | Fixed: Parts D and E keep their own gates | §9 item 2; STATUS |
| R3a-F03 total MCU I/O current with several header pins faulted | Minor | Assigned: electrical-lead, firmware-engineer, test-engineer | EVT schematic freeze |
| R3a-F04 firmware values the architect overruled; the pin cap | Minor | Assigned: firmware-engineer, power-engineer (FU-05) | Before those modules or their host tests are written |
| R3a-F05 plan.md out of step with §9 and §12.1 | Minor | Fixed | `docs/plan.md` |
| R3a-F06 risk register | Minor | Fixed: R-38 to R-44 added; R-04, R-26 and R-29 corrected | `docs/risks.md` |
| R3a-F07 verification matrix behind 1.0.3 | Minor | Assigned: test-engineer | Before the first Proto-A power bring-up |
| R3a-F08 radio-free kit rejected on a false assumption | Minor | Fixed: PR-002 line A1 is the NUCLEO-U575ZI-Q (CAD 39.56); board facts in `docs/research/2026-12-02-nucleo-u575zi-q.md` | PR-002; `docs/budget.md` |
| R3a-F09 cell price a placeholder | Minor | Fixed: CAD 38.79; the BOM is CAD 267.58, over the CAD 264 trigger | BOM line 23; ADR-0019; requirements §10.2 O-13 |
| R3a-F10 worst-case charge current at the OVLO | Note | Fixed: 0.898 A at defaults; ICHG accuracy unread (FU-01) | power-budget §12; ADR-0013 |
| R3a-F11 REQ-321 figures stated three ways | Note | Assigned as REV-003a lists (FU-01, FU-05) | power-budget; firmware architecture |
| R3a-F12 Tier 0 lists work Part D cannot do | Note | Assigned: rf-engineer (FU-03) | rf-plan §12.4 |
| R3a-F13 connector part not found | Note | Fallback recorded | ADR-0013 |
| R3a-F14 independent watchdog in Stop 2 | Note | Assigned: firmware-engineer (FU-05) | firmware architecture §12 |
| R3a-F15 charge-window comparator supply | Note | Fixed: powered from REGN | power-budget §11; ADR-0013 |
| R3a-F16 residual inconsistencies | Note | power-engineer's items fixed; the rest with their owners at their gates | power-architecture; FU-02, FU-03 |

### 12.6 REV-003b closure (R3b-F01 to R3b-F06)

REV-003b (`docs/reviews/REV-003b-architecture-delta.md`, WP-043): **PASS WITH ACTIONS**, 0 Blocker, 0 Major, 3 Minor, 3 Notes. R3a-F01 is closed (P1 141.5 days; P2 9.07 to 9.13 h). ADR-0019 is the ADR REQ-010 asks for.

| Finding | Severity | Status | Where |
|---|---|---|---|
| R3b-F01 ADR-0006 lacked the route 1 tests; route 2 DETECT misstated | Minor | Fixed: tests 1 to 8 copied word for word from part-selection §8.6; route 2 cell corrected | ADR-0006 revision 3a |
| R3b-F02 the 3V3_ISO work had no owner | Minor | Scope assigned: FU-01, FU-02, FU-05, FU-06 (§11); the Stop 2 entry rule is in ADR-0006 and §3.3 | §11; ADR-0006 |
| R3b-F03 the 960 mA ICHG cap ignored the charger's accuracy | Minor | Fixed in the ADR: 896 mA (code 14); code before `charger_guard` (FU-05); SYS_MIN after a watchdog reset with FU-01 and FU-13 | ADR-0013 revision 3a; §3.3 |
| R3b-F04 the BOM breaks its own counting rule (CAD 273.11 under the rule) | Note | Disclosed in ADR-0019 and O-13; one pricing basis with electrical-lead before O-13 (WP-025) | ADR-0019; requirements §10.2 |
| R3b-F05 stale figures | Note | Architect's items fixed (O-13 option (c), O-9b P2 cost, §3.3 row); the rest with power-engineer and electrical-lead | requirements §10.2; §3.3 |
| R3b-F06 slot detect sees only chips that strap DET to ground | Note | Assigned: DET strap in the chip design, SLOT_DETECT filter footprint (mechanical-engineer, industrial-designer, electrical-lead) | EVT schematic freeze |

## 13. Sources and throwaway checks

- Repository documents as listed in §12.2, read 2026-12-02 at commit bf51be3; program-manager's `docs/plan.md`, `docs/budget.md`, `docs/risks.md` and PR-002 re-read at commit c77c721.
- External facts appear only as quoted by those documents and by REV-003, with their URLs and sections; none was re-opened for this document.
- Architect's throwaway scripts, kept outside the repository and not committed:
  - a requirements counter (IDs, priorities, [A] tags, Table 8.4a rows);
  - a cross-reference and figure checker (every ID resolves; quoted figures appear in their sources; withdrawn figures appear only in revision notes);
  - a BOM sum;
  - a re-base of `tools/power_budget.py`. It loads the script's inputs and repeats its P1, P2 and corner formulas with the STM32U585 (19.5 uA/MHz at 160 MHz, firmware architecture §2; Stop 2 9.05 uA, part-selection §2.2) and the Orient backlight at 256 mW (ui-architecture §2), without the Bluetooth lines. It also computes the rule (d) bound: 3V3_MAIN at 600 mA and 5V0 at 300 mA plus the backlight, at the budget's efficiencies and at 80%.
