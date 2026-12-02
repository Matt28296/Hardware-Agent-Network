# Hardline architecture: T1 baseline candidate and the T2/T3 direction

- Owner: chief-architect (WP-018). Date: 2026-12-02. Phase 2 (Architecture).
- Status: **baseline candidate for the architecture gate (G2, review REV-003). Not baselined until Matthew signs off.** Requirements: v1.0.2 (`docs/requirements.md`). Decisions: ADR-0003 to ADR-0018 in `docs/decisions/`, all "Proposed, for the architecture gate".
- This document integrates the Phase 2 work packages; the detail lives in the documents each section links. Facts are quoted from those documents, which cite their datasheets and pages; their ASSUMPTION marks carry over. Numbers labelled "architect's cross-check" come from throwaway arithmetic listed in §13, not from a new source. Nothing is bought; no RF schematic, RF layout or RF firmware is in this file (REQ-422, O-7).

## 1. Summary

| Question | Answer |
|---|---|
| What is T1? | One always-on MCU domain. A radio-free STM32U585 (Cortex-M33, TrustZone) owns every tool radio and emitter, the confirm button, the display's top layers, the power system and every limit (ADR-0012, ADR-0003, ADR-0008) |
| Main parts | CC1101 Sub-GHz; ST25R3916B-AQET NFC; EM4095 with a wound coil at 125 kHz; Orient 2.0 in ST7789V display; BQ25896 charger; Varta 1,320 mAh certified cell with NTC; MAX17048 gauge; TPS63802, TPS61023, TPS259470A eFuse, TPS2553 limiters (ADR-0004, 0005, 0013, 0015) |
| Does it fit? | Board 45 x 105 mm, 4 layers; case 50 x 110 x 23.15 mm (24.15 mm with the Confirm guard), about 109 g, inside REQ-351. Board area is tight and unproven (decision X-12) |
| Battery | P1 standby 230 days and P2 tools 14.3 h worst case (WP-005); 13.0 h after the real backlight and MCU are put in (architect's cross-check); peak battery current with the RF arbiter and the 20% margin 1.74 A, against the cell protection's 2 A minimum trip |
| Cost | CAD 218.19 a unit for a 5-unit build, CAD 487.32 one-off; 28.5% of the value verified against an 80% target |
| Enforcement | One MCU path (`policy_execute()`) for every action from every initiator; a signed default-deny TX table; an RF arbiter; an MCU-drawn confirm prompt; a hardware conducted-path interlock; signed updates verified only by the MCU (§6) |
| T2 and T3 | RK3576-family module on tier-specific carriers that reuse the T1 MCU-domain sheets; Wi-Fi regulatory domain held below Linux if a module allows it, else on a signed release image with REQ-419(c) revised (ADR-0016, ADR-0017) |
| Not ready at this gate | WP-014 part 2 (TX limits table, checks V4 to V6) not delivered; check V1b not re-logged; BOM verification 28.5%; board-area feasibility; REV-002 F50 carried to the T2 step (§12.1) |
| Matthew decides | Sign-off of ADR-0003 to ADR-0018; O-9 (header drive), O-11 (security priorities), O-6 (ADR-0018), the lost-key remedy, concept A, plus the earlier open items (§9) |

## 2. Scope, inputs and how to read

- Scope: T1 in full (D-02); T2 and T3 as a platform direction (WP-007). Phases: Proto-A next, then T1 EVT.
- Inputs: requirements 1.0.1 (now 1.0.2), ADR-0001, ADR-0002, REV-001, REV-002 and the Phase 2 deliverables WP-004, 005, 007 to 012, 014, 015, 019 to 023 and 027, as listed in §12.2.
- Cross-domain items are numbered X-01 to X-40 (§7); threat-model proposals G-1 to G-13 are ruled on in §8; follow-up packages are FU-01 to FU-13 (§11). Decisions for Matthew are gathered in §9.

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
    EF["eFuse, OVLO 6 V"] --> CHG["BQ25896 charger, ILIM ceiling,<br/>TS network + hardware charge window"]
    CELL["Varta cell, PCM, NTC"] --- CHG
    CHG --> REG["3V3_MAIN always on; 5V0 boost;<br/>switched rails, all default off"]
  end
  subgraph MCU["MCU domain: STM32U585 (ADR-0003, 0008)"]
    SEC["Secure world: policy, gate, TX table,<br/>RF arbiter, provenance, keys, update, log,<br/>display compositor"]
    NS["Non-secure world: Zephyr, LVGL UI,<br/>apps, scripted companion, USB, FAT"]
    NS -- "veneers only" --> SEC
  end
  RADIO["CC1101, ST25R3916B, EM4095,<br/>IR, iButton (secure-only)"]
  UI["Display, D-pad, Back, Power,<br/>Confirm (secure input), LEDs, sound"]
  USB --> EF
  USB <-->|"USB data to the MCU only"| NS
  SEC --> RADIO
  RADIO --- TAGS
  RADIO --- AIR
  SEC --- UI
  NS --- ACC
  REG --> MCU
  SEC -->|"enables, private I2C"| PWR
```

| Subsystem | Choice | ADR | Detail | Owner |
|---|---|---|---|---|
| MCU and buses | STM32U585ZIT6, LQFP144; I2C1 power (private), I2C4 slot, I2C3 header; SPI1 display, SPI2 RF, SPI3 header | ADR-0003, ADR-0007 | `docs/hardware/part-selection-t1.md`, `docs/interfaces/t1-buses.md` | electrical-lead |
| Power | Varta 56457 201 016, BQ25896, MAX17048, eFuse, boost, limiters, hardware charge window | ADR-0013 | `docs/hardware/power-architecture.md`, `power-budget.md` | power-engineer |
| Tool radios | One CC1101 (two-chip fallback), ST25R3916B-AQET, EM4095 with wound coil, 940 nm IR, iButton | ADR-0004, ADR-0015 | `docs/hardware/rf-plan.md` | rf-engineer |
| Enforcement | Secure enforcement core; TX table, arbiter, interlock | ADR-0008, ADR-0014 | `docs/firmware/architecture.md` | firmware-engineer |
| Display and UI | Orient 2.0 in, SPI at most 15 MHz; LVGL 9 plus a secure renderer; MCU-owned bar and prompt | ADR-0005, 0010, 0011 | `docs/ui/ui-architecture.md`, `screen-list.md` | ui-engineer |
| Header | 2 x 9, 2.54 mm; 330 ohm and ESD per pin; 200 and 250 mA outputs | ADR-0006 (O-9) | part-selection §8 | electrical-lead |
| Enclosure | Concept A "Crest", PETG and TPU on the MK3 | (Matthew picks the concept, §9) | `design/t1/industrial-design.md`, `docs/mechanical/t1-enclosure.md` | industrial-designer, mechanical-engineer |
| Companion | Scripted, animated; tethered conversational Navi on a dev kit at EVT | ADR-0016 (dev kit) | `docs/navi/t1-scripted-navi.md`, `behaviour-spec.md` | edge-ai-engineer |

### 3.2 Hardware

- **Pin and bus budget:** 97 of 114 MCU I/O used, 17 spare; all three SPI and all four I2C controllers in use; seven pins reserved for the compute interface (t1-buses.md §7). EXTI wake lines are 16 of 16 unless three sources are polled (§4 there).
- **Protection at every connector (REQ-608):** USBLC6-2SC6 on the USB data lines, TPD4E05U06 arrays on the header and the slot contacts, ESD parts at the microSD socket (part not named yet); the VBUS clamp is open (X-19).
- **Debug and test (REQ-550 to 556):** 1 x 8 1.27 mm SWD and console header, BOOT0 and RESET buttons inside the case, rail test points, bus pads, shunt links on the switched rails (block-diagram.md §5).
- **BOM (`bom/t1-should-cost.csv`, 44 lines):** CAD 218.19 a unit at 5 (1.81 under the CAD 220 top of the requirements §9.1 range), CAD 487.32 one-off, 28.5% of value verified (target 80%, WP-025). Estimate lines are CAD 155.98 of it; at -30% to +50% the figure is CAD 171 to 296, which can cross REQ-010's CAD 264 trigger. This document adds a charge-window comparator and interlock sense parts, about CAD 1 to 3 [A] (FU-01, FU-02).
- **Supply status of key parts:** MCU at two distributors, thin (Mouser 270, ST 270); NFC IC at two (Digi-Key.ca 1,213, LCSC 723); CC1101 at three; display at one with 14 in stock; cell at one listing with 2 in stock and a 28-week lead seen; EM4095 not checked.

### 3.3 Power

| Hazard | Layer that works with no firmware | Further layers | REQ |
|---|---|---|---|
| Over-charge, over-discharge, over-current, short | Cell PCM (4.275 V, 2.3 V, 2 to 4.5 A) | Charger VREG default 4.208 V; firmware stops discharge at 3.2 V | 301, 314, 317 |
| Charge current above the cell's 1.98 A | ILIM resistor ceiling: worst-case 1.59 A | Firmware sets 1.0 A | 314 |
| Charging outside 0 to 45 C | **Hardware window comparator:** charging allowed only inside a window that lies within 0 to 45 C at worst-case tolerances (ADR-0013, X-05) | BQ25896 TS comparators (worst case 0.70 to 45.68 C); JEITA bands | 301, 316, 317, 601 |
| Hot cell while discharging | (none by design; REQ-316 allows the MCU) | MCU reads TS over I2C1 and enters ship mode; independent watchdog; PCM; charger thermal regulation (X-06) | 315, 316 |
| VBUS over-voltage, back-feed | eFuse OVLO about 6 V, survives 23 V; reverse-current blocking; OTG never enabled | Charger ACOV about 14 V | 310, 319 |
| Reversed cell | Keyed 3-pin connector and P-FET | — | 318 |
| Header short | TPS2553 limit and thermal shutdown | — | 072, 085, 309 |
| Peak current above the 2 A PCM trip | Rails default off | **RF arbiter and sustained-load rules in the secure world (REQ-321)** | 321 |
| Brown-out | MCU brown-out reset; switched rails pulled off | Charger watchdog returns registers to defaults | 320 |

- Budget (WP-005, `tools/power_budget.py`, re-run 2026-12-02): P1 230 days worst case, P2 14.3 h worst case, charge 2.0 to 2.4 h, ship mode keeps about 70% after 6 months at 3% a month (58% at 5%). The budget still models the STM32WB55 (with Bluetooth duty) and a 150 mW backlight; architect's cross-check with the STM32U585 at 160 MHz and the Orient backlight at 256 mW: P2 13.0 h worst case (10.4 h with the backlight at 100%); corner with the arbiter 1,742 mA with margin; all-on corner 2,134 mA with margin. power-engineer re-runs the official budget (FU-01).
- Header outputs: 200 mA at 3.3 V and 250 mA at 5 V typical (217 and 268 mA worst trip), off by default (REQ-072 as amended in 1.0.2). The cell's protection sets these limits; more needs a cell that trips higher.
- Low battery: warn 3.5 V, save state 3.3 V, ship mode 3.2 V or 2%. First power-up and fault injection follow power-architecture.md §10 and the charter's lithium rules (never unattended, current-limited, no real cell for abuse tests).

### 3.4 RF

| Radio | Front end | Band use in the Canada region | Status under the law (WP-014) |
|---|---|---|---|
| Sub-GHz | One CC1101, matching per band group, pi network and switched test connector; antenna in Zone A | 315, 433, 915 MHz transmit candidates subject to the TX table; 868 MHz receive-only | Receive allowed with conditions; conducted transmit allowed with conditions; over the air on hold (REQ-417) |
| NFC 13.56 MHz | ST25R3916B, 28 mm flex coil, ferrite at least 34 x 34 mm (Zone B), chips read through the slot | Reader field rows in the TX table | Over the air on hold for uncertified hardware; certified readers within grant allowed |
| 125 kHz | EM4095 on 5V_LF, wound 100 to 150 uH coil, emulation FET | Reader field rows | As NFC |
| IR | 940 nm emitter, 38 kHz receiver, top-face window | Outside the TX table (not radio) | Allowed |

- Coexistence by time, not filtering: the 32nd harmonic of 13.56 MHz is exactly 433.92 MHz, so the arbiter keeps the NFC field apart from Sub-GHz use (rf-plan §10; REQ-321).
- Switching converters run in forced PWM whenever a radio or the 125 kHz field is on; shielded inductors at least 15 mm from Zones A and B [A] (power-architecture §14).
- Conducted-test setup, leakage threshold (-70 dBm EIRP at 1 m in 1 kHz [A], rf-engineer's proposal in REQ-417) and measurement plan M1 to M17: rf-plan §12 and §14. Proto-A chip work over the air uses a certified reader (route R2) until compliance-engineer rules on shielded-box reads (F47).
- Purchases of RF hardware and RF test equipment wait for check V1b and Matthew's sign-off (REQ-404).

### 3.5 Firmware

- Secure world: bare-metal, event-driven C11 enforcement core; non-secure world: Zephyr behind a thin OS layer, FreeRTOS fallback, decided by a Phase 3 spike on a U5 dev kit (ADR-0008).
- Every action goes through `policy_execute()`: validate the descriptor, look up Table 8.4a, check region and policy acceptance, provenance and class, the TX table and the arbiter, build and freeze the prompt, wait for the button, set and read back the indicator, run exactly the frozen action, append to the hash-chained log (firmware architecture §5.2).
- Boot, update and recovery (ADR-0009): immutable boot stage and recovery, two 864 KB internal slots, Ed25519 and BLAKE2b (Monocypher 4.0.2), anti-rollback counters, MCU-only verification, owner-only physical paths.
- Chip format v1 is open and versioned; the reference library passes 4,492 host checks under AddressSanitizer and UndefinedBehaviorSanitizer and optimised (re-run on a scratch copy 2026-12-02).
- Budgets [A]: flash 192 KB secure, 672 KB non-secure; RAM 458 KB planned of 786 KB.
- Written fresh; no Flipper code (ADR-0018, Matthew's O-6).
- The firmware documents still number Table 8.4a's last rows as in an earlier draft (A12 for cloud off); requirements 1.0.2 is authoritative (X-22).

### 3.6 UI and companion

- LVGL 9 in partial mode (non-secure) plus a 12 KB secure renderer for the system bar, prompt, fault, recovery and lab screens (ADR-0010, ADR-0011).
- Timing (ui_budget.py, re-run): SPI1 at most 15 MHz (panel limit), 10 MHz at bring-up; companion region 120 x 120 at 20 fps uses 15.6 ms of 50 at 15 MHz and 23.3 ms at 10 MHz; full screen 82 ms (12 fps); worst input response 35 ms at 15 MHz and 48 ms at 10 MHz with the companion and a screen-change chunk in flight; cold panel wake about 219 ms to a picture. Requirements 1.0.2 records the REQ-250 and REQ-253 readings these numbers force (X-07, X-08).
- Home is a 3 x 3 grid with wrap-around: every tool's landing screen in 3 presses (nav_check.py).
- Strings carry term tokens; a release build fails while any used token is not cleared by WP-021 and the brand step (REQ-421).
- T1 companion: scripted state machine within a 64 KB flash and 11 KB RAM cap; the tethered dev kit adds conversation during EVT through the REQ-505 protocol over USB (REQ-514), using the same gate and limits.

### 3.7 Mechanical and industrial design

- Concept A "Crest" (portrait, one hand): antenna and IR "forehead", display in the middle, D-pad, Back and guarded Confirm (3.5 N, below the surface) in the lower third; power on the left edge; chip bay in the upper back entered from the right edge; chip 41 x 28 x 2.6 mm.
- Enclosure CAD (`mechanical/t1/`, build123d): 13 printed parts, all valid solids with watertight STL, all printable without supports (a 0.8 mm TPU overhang and a 4.4 mm bridge are the only exceptions); one interference left (microSD against the D-pad south switch, 25.8 mm3, X-14).
- Stack: 23.15 mm body, set by the 5.08 mm GPIO socket under the display (X-13); a 7.5 mm cell would make it 25.5 mm, still inside 28 mm.
- Board outline and keep-outs (DXF): Zone A x 10 to 45, y 92.5 to 105; coil zone 34 x 34 at (23.5, 73.7); battery bay 36.5 x 54 under the board; four M2 holes, one on the right.
- PETG and TPU only; ASA reserved for a later T2 or T3 case beside a heatsink with an enclosed printer (F33).

### 3.8 Security

- Threat model v0.1 (STRIDE per trust boundary, goals SG-1 to SG-5, residual risks RU-1 to RU-10 for Matthew), tool specs with the fixed-code list and classification method, negative tests NT-001 to NT-154 (`docs/security/`).
- Architecture answers: TrustZone split (PH-5, PH-6), MCU-drawn prompt (GT-2, GT-6), gate-line rules (GT-5), hash-chained log (R-1), signed default-deny TX table and provenance MAC (FW-2, FW-3), isolated slot bus (CH-8), USB charge-only until a mode is picked (US-1). Rulings on G-1 to G-13 are in §8.
- The threat model was written before the MCU was chosen; security-engineer re-runs it against ADR-0003, 0008, 0009 and 0014 (FU-09).

### 3.9 Test and verification

- Verification matrix (WP-012): every requirement of the 1.0.1 draft has a method, phase and criterion; 23 requirements need a radio field and cannot be verified until REQ-417 is met or a certified module is used, 12 more are conducted-only for now. It was generated from a draft with 229 requirements and 10 Table 8.4a rows; test-engineer regenerates it from 1.0.2 (232 requirements, 13 rows; FU-06).
- Table 8.4a cases: one per cell plus the first-run negative matrix; the A11 to A13 rows are still provisional in that file.
- Proto-A bring-up plan: lithium rules, current-limited first power-ups, conducted-only radio work, one subsystem at a time; it names the STM32WB55 Nucleo, which ADR-0003 replaces with a U5 kit (FU-06, FU-07).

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
| AA-4 chips read by the main NFC front end | **Holds** | ADR-0015 | Slot over the coil; tag about 1.7 mm from it | Tap rate and read range with metal behind the coil zone (X-12) |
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
    POL["policy_execute: Table 8.4a,<br/>region, provenance, TX table, arbiter"]
    GATE["Confirm gate: MCU-drawn prompt,<br/>frozen parameters, physical button"]
    EMIT["Emitters, header power, flash"]
  end
  subgraph HW["Hardware backstops"]
    RAIL["Rails default off"]
    IND["Activity LED: OR of TX enables,<br/>read back"]
    ILK["Conducted-path interlock"]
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
| No over-the-air use before a legal basis (REQ-417) | MCU secure world | Table rows "barred" or "conducted only" | Conducted-path interlock (ADR-0014) | Interlock-open tests |
| Fixed-code only, provenance (REQ-051, 084) | MCU secure world | Classification re-derived at transmit; provenance MAC from a hardware-unique key | — | NT suite, imported and unsigned cases |
| Confirm gate (REQ-159, 172, 419(b)) | MCU secure world | Single secure input, MCU-drawn prompt, frozen parameters, press-then-release rules | Button wired only to the MCU | Table 8.4a cases; gate-line fault tests |
| Barred features (REQ-402) | Absent from code; MCU refuses (A10) | No code path; matrix row A10 | — | Negative tests NT-001 to NT-154, with and without the Navi |
| Lab test mode (REQ-420) | MCU secure world | Settings UI only, owner action plus gate, 10 min time-out, no exported entry point | Interlock must read "test load attached" | Entry-point enumeration test; M16 |
| One emitter at a time; current (REQ-321) | MCU secure world | RF arbiter, sustained-load rules | PCM trips at 2 A minimum as the last layer | Peak-current test |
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
| X-01 | RF arbiter as a power requirement (WP-005, rf-plan D-RF7) | Secure-world arbiter; derived Must REQ-321; hardware interlock on enables reconsidered when transmit-enable signals are confirmed | Architect (REQ-321 joins O-2 for Matthew) | ADR-0014; REQ-321 |
| X-02 | EM4095 needs 5 V (WP-005, WP-008) | 5V_LF from the 5V0 boost through its own limiter, default off; 5V0 sustained load at most 300 mA; EVT ripple acceptance 10 mV p-p [A], LDO post-regulation as fallback; discrete front end if lifecycle fails | Architect | ADR-0013, ADR-0015 |
| X-03 | Header limits 200 mA at 3.3 V, 250 mA at 5 V (WP-005) | Adopted; bench-verified at EVT | Architect | REQ-072 (1.0.2) |
| X-04 | REQ-071 against REQ-085 (WP-005, WP-019) | 330 ohm and ESD recommended; footprints take 330 ohm or 0 ohm | **Matthew (O-9)** | ADR-0006 |
| X-05 | Charge-temperature window 0.70 to 45.68 C worst case (WP-005) | Hardware window comparator that disables charging outside a window lying within 0 to 45 C at worst-case tolerances, with the MCU absent, hung or in reset; TS network kept as a second layer; real NTC table needed | Architect | ADR-0013 |
| X-06 | Firmware-independent discharge cut-off (WP-005) | Not added at EVT: REQ-316 allows the MCU; watchdog, PCM and thermal regulation are further layers; fault injection with the MCU running and hung; revisit at DVT | Architect (Matthew may ask for it, about 3 to 5 parts) | ADR-0013 |
| X-07 | REQ-253 wake (WP-027) | LED within 100 ms with the screen off; picture within 300 ms [A]; screen within 100 ms when on | Architect | REQ-253 (1.0.2) |
| X-08 | REQ-250 20 fps (WP-027, WP-022 D10) | Applies to the companion region, 120 x 120 on T1 [A]; tearing bench test before the region size is frozen | Architect | REQ-250 (1.0.2) |
| X-09 | Backlight 256 mW against 150 mW budgeted (WP-027) | Panel accepted; budget re-run; cross-check keeps P2 above 10 h | Architect | FU-01 |
| X-10 | Boot and reset lines off the Linux domain (WP-020) | No Linux line to MCU reset, BOOT0, SWD or debug UART; MCU drives Linux power and reset; no soft jump to the ROM bootloader | Architect | ADR-0016, ADR-0009 |
| X-11 | Conducted-path interlock for the lab mode (WP-020, WP-011 X-2) | Sense path on each antenna connection; without it, conducted-only rows and A8 behave as barred | Architect | ADR-0014 |
| X-12 | Board area against 45 x 105 mm (WP-009, WP-010) | Placement feasibility study before schematic freeze. Fallbacks in order: (1) parts and copper over the coil zone if rf-engineer's coupled-coil measurement shows slot and tap reads still pass; (2) a second board stacked in the 3.9 mm spare thickness; (3) a wider body, which breaks REQ-351's 50 mm Should and goes to Matthew | Architect (fallback 3: Matthew) | ADR-0012; FU-03, FU-04 |
| X-13 | GPIO socket against the display (WP-010) | Display raised 5.4 mm; body 23.15 mm; foam retention, snap hooks as a tested fallback | Architect | t1-enclosure.md §11 |
| X-14 | microSD, D-pad switch and speaker slots overlap (WP-010) | Control positions stay (ergonomics first); microSD and sound slots move | Architect | FU-10 |
| X-15 | Activity LED colour: red (WP-009) against amber (board outline) | Red; the status LED never shows red or magenta | Architect | FU-10 |
| X-16 | Chip channel: open (WP-009) against closed (WP-010) | Closed channel for EVT (built and checked); open channel is a DVT option | Architect | FU-10 |
| X-17 | Chip detent and the five slot contacts not designed (WP-010) | Assigned; REQ-202 "holds a chip" unproven until the detent exists | Architect | FU-10, FU-02 |
| X-18 | Zone A depth on the board: 12.5 mm against 15 mm (WP-010) | 12.5 mm at EVT [A]; rf-engineer measures with the VNA; 15 mm leaves 0.4 mm of length slack | Architect | FU-03 |
| X-19 | VBUS ESD part that stands off 20 V and clamps 8 kV under the eFuse's 28 V absolute maximum (WP-019) | Not found; power-engineer and electrical-lead close it at schematic with clamp evidence, or bring a change request to REQ-319's [A] 20 V with the evidence | Architect | FU-01 |
| X-20 | USB D+ and D- shared with the charger's detection (WP-019) | Not connected to the charger; USB data to the MCU only; legacy 500 mA sources tested | Architect | ADR-0013 |
| X-21 | Thermistor sensing (WP-005, WP-019) | MCU reads the charger's TS value over I2C1; the window comparator must not shift the TS thresholds | Architect | ADR-0013 |
| X-22 | Table 8.4a numbering in the firmware documents (WP-020) | Requirements 1.0.2 is authoritative: A12 header power and SPI flash, A13 cloud off | Architect | FU-05 |
| X-23 | A13's Linux cell; one initiator class on the link (WP-020) | Linux cell Free; note on where cells are enforced | Architect | Requirements 1.0.2 C-09 |
| X-24 | REQ-419(c) on T2 and T3 (WP-007, F50) | ADR-0017 decision rule at the T2 step; F50 carried | Architect; **Matthew (O-10)** if only the fallback works | ADR-0017 |
| X-25 | Monocypher missing from the licence register (WP-020, WP-021) | compliance-engineer adds it, with LVGL, Zephyr, FreeRTOS, ST HAL, CMSIS and RFAL as candidates and RKNPU and RKLLM for T2 | Architect | FU-08 |
| X-26 | Flipper firmware reuse (O-6) | Write fresh recommended | **Matthew (O-6)** | ADR-0018 |
| X-27 | ROM bootloader and REQ-512 (WP-019, WP-020) | SWD plus a BOOT0 button inside the case; REQ-501 recovery by a button combination from outside; ROM USB DFU confirmed from AN2606 in the spike | Architect | ADR-0009 |
| X-28 | WP-006 due at G2 but needs the dev kit (WP-004, R-20) | Moved to the Proto-A exit gate | Architect | Requirements §11.1 |
| X-29 | PR-002 line A1 is the NUCLEO-WB55RG (WP-004) | Replace with a U5 kit; Matthew approves the purchase | Architect (purchase: Matthew) | FU-07 |
| X-30 | Low-battery thresholds: companion percentages against power voltages (WP-009) | Voltages are the hard limits; percentage warnings are cosmetic and sit above them | Architect | FU-11 |
| X-31 | Navi spec layout (WP-027 decision 6) | Speech box 8 x 16 font; the MCU's fixed hint replaces the T1 GATE_HINT line; term tokens in sample lines | Architect | FU-11 |
| X-32 | Stray Confirm toast; arming rule (WP-027, WP-009) | "Nothing to confirm" toast accepted (it grants nothing); press-then-release after the 400 ms arming time; the `tool.direct` rule goes to security-engineer | Architect | FU-05, FU-09 |
| X-33 | RF part numbers and datasheet facts in the public repo (WP-019 decision 10) | Part numbers, block diagrams and constraints quoted from public datasheets and application notes are not RF schematics, RF layout or RF firmware under REQ-422; board-specific matching designs, schematic sheets, layout files and capture or replay code follow O-7's default | Architect's reading; Matthew confirms with O-7 | §9 |
| X-34 | Power budget models the WB55 (WP-005 written before WP-019) | Re-run with the U585 and the Orient backlight | Architect | FU-01 |
| X-35 | Verification matrix and Table 8.4a cases built from a 229-requirement draft (WP-012) | Regenerate from 1.0.2 | Architect | FU-06 |
| X-36 | REQ-258 reading (WP-027 decision 3) | A tool's landing screen | Architect | REQ-258 (1.0.2) |
| X-37 | Lost signing key (WP-020 decision 7) | Physical re-provisioning over SWD with data erased, recommended | **Matthew** | ADR-0009 |
| X-38 | Concept A, B or C; 110 mm length; 41 x 28 mm chip (WP-009) | A "Crest" recommended; the CAD is built on it | **Matthew** | §9 |
| X-39 | `danger` and MCU-only red are close (WP-009) | security-engineer decides whether `danger` moves | Architect | FU-09 |
| X-40 | Display retention by foam (WP-010) | Print a coupon; snap hooks only after a strain test | Architect | FU-10 |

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

New at this gate:

| # | Decision | Recommendation | Default until decided | Needed by |
|---|---|---|---|---|
| 1 | Sign off the architecture: ADR-0003 to ADR-0018 (MCU, radios, battery, display, firmware split, UI, power and RF enforcement, T2/T3 direction) | Accept, with REV-003's actions | ADRs stay Proposed; no EVT schematic work | G2 (about 2026-12-23) |
| 2 | O-9: header pins 20 mA (REQ-071) against short survival (REQ-085) | Amend REQ-071 to 2 mA logic drive; loads on the power pins | 330 ohm fitted; REQ-071 recorded as not met | EVT schematic freeze |
| 3 | O-11: raise REQ-457 and REQ-221 (key and link chips) to Must; keep REQ-454 a Should | Yes, yes, keep | Shoulds; design meets the first two anyway | Phase 3 |
| 4 | O-6 (ADR-0018): reuse Flipper firmware or write fresh | Write fresh | No Flipper code copied | Before MCU firmware work (now) |
| 5 | Lost signing key: physical re-provisioning with user data erased (ADR-0009) | Accept | As recommended | Before keys are generated |
| 6 | Industrial design: concept A, B or C; 110 mm; 41 x 28 mm chip; magenta ring around Confirm | A, 110 mm, 41 x 28 mm, ring yes | Concept A (the CAD is built on it) | Before EVT enclosure prints |
| 7 | Accept the threat model's residual risks RU-1 to RU-10 | Accept; RU-3 is the one that a mandatory PIN would close | Unaccepted | G2 |
| 8 | Confirm X-33's reading of REQ-422 with O-7 | Confirm | Files stay as they are | With O-7 |

Later: O-10 (only if ADR-0017's first branch fails, at the T2 step); a wider body if the board-area study needs fallback 3 (X-12).

Still open from before (requirements §10.2 and `docs/STATUS.md`): O-1, O-2 (now 38 Musts with REQ-321), O-3, O-4, O-5 (time-critical: it starts the ISED clock that blocks EVT RF verification), O-7, O-8; D-09's confirmation; Proto-A Plan A or B; PR-001 and PR-002 (with line A1 changed, X-29); the Navi dev kit; WP-011's tool-scope items D-A to D-D; the companion's name and look and the cloud provider.

## 10. Open risks

The register is `docs/risks.md` (program-manager). This architecture changes it as follows; program-manager applies the changes and scores (FU-07).

| Risk | Change proposed by this architecture |
|---|---|
| R-01 STM32WB55 stock | Close: replaced by the STM32U585 (ADR-0003). New risk: U585 stock thin (270 units at each of two sellers; Digi-Key 52 weeks) |
| R-02 ST25R3916B | Close for the silicon: AQET is Active at two distributors (ADR-0004); purchase still under REQ-404 |
| R-03 display single source | Reduce: datasheet open, but one distributor with 14 in stock |
| R-04 cell | Change: one certified candidate; thickness unknown, 2 in stock at one listing, 28-week lead seen |
| R-13 no over-the-air tests before V4 and V6 | Unchanged, red; O-5 is the lever |
| R-17 WB55 radio | Close: no radio on the U585 |
| R-19 too many new risks in EVT | Exception accepted in ADR-0012 with conditions; stays open |
| R-20 WP-006 at G2 | Close: moved to G3 |
| R-25 GPL-3.0 reuse | Close if Matthew accepts ADR-0018 |
| New: board area | 45 x 105 mm may not hold the parts (X-12); could force a second board or a wider body |
| New: Wi-Fi regulatory lock (F50) | Unproven for T2 and T3; ADR-0017's rule; O-10 |
| New: EM4095 | Lifecycle, price and stock unchecked; discrete fallback |
| New: coil zone behind the display | Metal behind the ferrite may cut tap reliability and range (REQ-201, 058) |
| New: tearing | Full-region companion writes at a 60 Hz scan can show a seam; bench test |
| New: gauge accuracy | MAX17048 has no numeric accuracy figure; REQ-306 proved on the bench |
| New: VBUS ESD clamp | No part found that meets REQ-319 and REQ-608 under the eFuse's rating (X-19) |
| New: BOM near the cap | CAD 218.19 plus this architecture's additions against CAD 220; sensitivity to CAD 296 crosses REQ-010's CAD 264 |
| New: firmware split unproven | Zephyr non-secure with a custom secure image; Phase 3 spike, FreeRTOS fallback |

## 11. Follow-up work packages

Numbers are issued by program-manager in `docs/plan.md` (next free WP-028). Each is briefed with `docs/templates/work-package.md` when it starts.

| FU | Owner | Scope | Needed before |
|---|---|---|---|
| FU-01 | power-engineer | Re-run `tools/power_budget.py` with the U585, the Orient backlight, chip-detect current in P1 and the companion's animation duty; design the hardware charge window (ADR-0013); battery connector (3-pin, keyed, at most 1.2 mm); VBUS ESD with electrical-lead (X-19); REQ-321 limits; Varta drawing, PCM short-circuit data and self-discharge through datasheet-researcher | EVT schematic freeze |
| FU-02 | electrical-lead | `docs/interfaces/compute-interface.md` per ADR-0016 (by the T1 EVT gate); transmit-enable OR gate inputs and the interlock sense lines with rf-engineer; Confirm-line pull and filter (G-5); slot contact wiring; WP-025 sourcing to 80% verified; part-selection and BOM updated with ADR numbers and the new parts | EVT schematic freeze |
| FU-03 | rf-engineer | Interlock mechanism (ADR-0014); transmit-enable signals (CC1101 GDO list, ST25R3916B field-on); coupled-coil measurement with metal behind the ferrite (X-12); Zone A depth (X-18); TPU band over Zone A | Board-area study |
| FU-04 | pcb-layout-engineer, with rf-engineer and mechanical-engineer | Placement feasibility study on the 45 x 105 mm outline, with the fallback order of X-12 | EVT schematic freeze |
| FU-05 | firmware-engineer | Align Table 8.4a numbering and the link class with 1.0.2; REQ-321 arbiter; interlock-gated rows; event and reason-code header; AN2606 and flash page size; U5 spike plan | Phase 3 spike |
| FU-06 | test-engineer | Regenerate the verification matrix and Table 8.4a cases from 1.0.2 (REQ-321, A7, A13, REQ-217, 250, 253); bring-up plan on the U5 kit; peak-current and interlock tests | EVT gate (REQ-558) |
| FU-07 | program-manager | Number FU-01 to FU-13; apply §10 to `docs/risks.md`; PR-002 line A1 to a U5 kit; WP-006 to G3; BOM additions into `docs/budget.md` | Proto-A start |
| FU-08 | compliance-engineer | Licence-register rows (Monocypher 4.0.2 in the tree; candidates in X-25); WP-014 part 2 (TX table, V4 to V6, leakage level, shielded-box view); V1b at G2, with the lead session or Matthew, who have browser access to the Canada Gazette and ISED sites (WP-014 §6); view on the interlock as REQ-420's enforcement | G2 (V1b, part 2) |
| FU-09 | security-engineer | Threat model re-run against ADR-0003, 0008, 0009, 0014; key hierarchy; AES chip design for key and link chips; `tool.direct` rule; Monocypher review; colour question X-39 | EVT gate |
| FU-10 | mechanical-engineer with industrial-designer | microSD and speaker positions (X-14); LED colour note (X-15); detent; slot contact block; display retention coupon; changes after FU-04 | EVT enclosure prints |
| FU-11 | ui-engineer with edge-ai-engineer | Navi spec layout items (X-31); low-battery mapping (X-30); tearing bench test; companion region freeze | Phase 3 |
| FU-12 | embedded-linux-engineer | Proto-A experiment E1 and the module survey for ADR-0017; follow-up lookups (platform survey §8); REQ-101 vendor-kernel path; G-13 rules | T2 architecture step |
| FU-13 | datasheet-researcher (through each owner) | Varta drawing; AN2606 U5 section; ST25R3916B datasheet; CC1101 GDO list; full EM4095 datasheet; TSOP382 series; ST7789V sleep-out time | EVT schematic freeze |

## 12. Gate package for REV-003

### 12.1 G2 entry criteria (`docs/plan.md` §1)

| Criterion | Status |
|---|---|
| ADRs for AA-1 to AA-5 and the module regulatory domain; compute-interface form chosen | Done: ADR-0012, 0015, 0016, 0017 (Proposed) |
| T1 block diagram and parts with a second source or a recorded reason (R-01 to R-04) | Done, with residuals: display at one distributor, cell thin, EM4095 unchecked |
| T1 BOM verified coverage at 80% or more | **Not met:** 28.5% (WP-025) |
| REV-002 actions F36 to F46 applied | Done in 1.0.1 (WP-023); REV-003 confirms |
| STATUS.md updated | Lead session |
| Check V1b logged again (C6) | **Not done:** needs a browser on the Canada Gazette and ISED sites |
| `docs/risks.md` reviewed | **Not done:** §10 gives the changes (FU-07) |
| WP-014 part 2 | **Not delivered** |
| WP-012 skeleton | Delivered from a 1.0.1 draft; regenerate (FU-06) |
| Matthew's sign-off and decisions | Pending (§9) |

### 12.2 Review inputs

| Area | Files |
|---|---|
| Requirements | `docs/requirements.md` 1.0.2 (REV-002 actions in 1.0.1; 1.0.2 delta C-01 to C-14) |
| Architecture and decisions | `docs/architecture.md`; `docs/decisions/ADR-0003` to `ADR-0018`; ADR-0002 correction (F52(b)) |
| Hardware | `docs/hardware/block-diagram.md`, `part-selection-t1.md`, `power-architecture.md`, `power-budget.md`, `rf-plan.md`; `docs/interfaces/t1-buses.md`; `tools/power_budget.py`; `bom/t1-should-cost.md` and `.csv`; `bom/sourcing/` |
| Firmware | `docs/firmware/architecture.md`, `chip-format-v1.md`, `o6-flipper-reuse-options.md`, `third-party.md`; `firmware/mcu/` (`test-host.sh`) |
| UI and design | `docs/ui/ui-architecture.md`, `screen-list.md`, `docs/ui/mockups/`; `software/ui/tools/`; `design/t1/` |
| Mechanical | `docs/mechanical/t1-enclosure.md`, `t1-board-outline.md`; `mechanical/t1/` (`build_all.py`, `exports/t1-metrics.json`) |
| Security, Navi, Linux | `docs/security/` (four files); `docs/navi/` (three files); `docs/linux/platform-survey.md` |
| Test | `docs/test/verification-matrix.md` and `.csv`, `table-8-4a-cases.md`, `proto-a-bring-up.md`; `test/tools/` |
| Compliance and program | `docs/compliance/` (four files); `docs/plan.md`, `docs/risks.md`, `docs/budget.md`, `docs/purchasing/PR-001-starter-tools.md`, `PR-002-proto-a-dev-kits.md` |
| Earlier gates | `docs/reviews/REV-001-requirements.md`, `REV-002-requirements-delta.md` |

### 12.3 Checks run for this package (2026-12-02)

| Check | Result |
|---|---|
| Requirements counts by script (throwaway, §13) | 232 IDs, no duplicates; Musts T1 121, T2 151, T3 157; 73 with [A], 42 of them Musts; O-2 list 38; verb rule and REQ-003 order clean. The same script reproduces 1.0.1's stated counts exactly |
| Cross-references by script | Every REQ, ADR, O-, D-, AA-, X-, FU- and WP reference in this file, the ADRs and requirements 1.0.2 resolves; every repository path named exists |
| `tools/power_budget.py` | Reproduces the figures quoted in §3.3 |
| `software/ui/tools/ui_budget.py`, `nav_check.py` | All checks pass |
| `firmware/mcu/test-host.sh` (scratch copy) | 4,492 checks pass, sanitizer and optimised builds |
| BOM CSV sums | CAD 218.19 a unit, CAD 487.32 one-off, 28.5% verified: match `bom/t1-should-cost.md` |
| `mechanical/t1/exports/t1-metrics.json` | 50.0 x 110.0 x 24.15 mm, 108.8 g, one interference (25.84 mm3): match §3.7 |

Not done: the enclosure CAD was not rebuilt (it writes into another owner's exports); no datasheet was re-opened for this document; no KiCad files exist yet (no ERC or DRC).

## 13. Sources and throwaway checks

- Repository documents as listed in §12.2, read 2026-12-02 at commit 3dc28e6.
- External facts appear only as quoted by those documents, with their URLs and sections; none was re-opened for this document. See each document's own source list.
- Architect's throwaway scripts, kept outside the repository and not committed: a requirements counter (IDs, priorities, [A] tags, O-2 list, verb rule), a cross-reference and path checker, and a power cross-check that repeats `tools/power_budget.py`'s P2 and corner formulas with the backlight at 256 mW (Orient datasheet figure in ui-architecture.md §2) and the STM32U585's 19.5 uA/MHz run current at 160 MHz (ST page figure in firmware architecture §2), without the Bluetooth lines.
