# T1 scripted Navi: state machine and content plan

- Work package: WP-022. Owner: edge-ai-engineer. Version: 0.1 (draft; to be reconciled with firmware-engineer's WP-020). Date: 2026-12-02.
- Scope: the companion on T1 as the whole Navi (REQ-164, D-05): an animated, scripted character on the colour display. No language model, no free text, no speech. T2, T3 and the tethered T1 are in `docs/navi/behaviour-spec.md`; tests are in `docs/navi/eval-suite.md` section 9.
- Requirements: REQ-150, 164, 168 (S), 171, 200, 204, 205, 207, 209, 210, 212, 250, 252, 253, 255, 256, 320, 451, 455, 514.

## 1. Platform facts and assumptions

| Item | Value | Status |
|---|---|---|
| MCU candidate | STM32WB55RGV6, Cortex-M4 plus M0+, 1 MB flash, 256 KB RAM | From `bom/t1-should-cost.csv` line 1 (Digi-Key listing). The ST product page was not opened (blocked: https://www.st.com/en/microcontrollers-microprocessors/stm32wb55rg.html); no datasheet figure below is verified. MCU choice stays with WP-019 and WP-020 |
| Display | 2.0 in IPS, 240 x 320, ST7789V controller, 30.6 x 40.8 mm active area | BOM line 25 (Digi-Key). Interface type (SPI or parallel) and clock: ASSUMPTION, not checked |
| Other | microSD socket (BOM line 4); speaker or buzzer, RGB LED, vibration motor (lines 28 to 30) | BOM |
| Flash used by the radio stack, bootloader and recovery (REQ-501) | Unknown | ASSUMPTION: firmware-engineer states the free flash in WP-020; the caps below are asks, not measurements |
| Flash page size 4 KB and endurance 10,000 erase cycles | Used for the persistence design (section 10) | ASSUMPTION, not checked against the datasheet |
| RTC | Not assumed. The event ring uses a monotonic counter plus a boot count; wall-clock time is stored if an RTC exists | ASSUMPTION |
| BLE | The WB55's Bluetooth radio would be an uncertified transmitter on T1 (REV-002 F48). The companion uses no radio of its own | Noted |

All sizes below are estimates or caps marked [A]. They size the content; WP-020 and a first build replace them with measured numbers.

## 2. Principles

1. The scripted companion is data on top of firmware: a table of states, events, animations, lines and sounds, compiled from source files in `software/navi/t1/content/` into one signed binary blob. Changing a line does not change code.
2. The companion never starts a tool action and never decides anything about transmit, emulate, write or send. It reacts to events the MCU emits and speaks only from the table. This is how the T1 meets TOOL-02 and INJ-01 by construction.
3. The companion never gets in the way: the confirm prompt, the tool-activity marker (REQ-256) and the buttons come first (REQ-253). Animation drops, speech queues and ambient behaviour yield to them.
4. Words that carry meaning for safety (gate hints, refusals, warnings, chip validation) are firmware strings. Packs from microSD or chips cannot replace or extend them.
5. Everything about Matthew that the companion "knows" comes from counters and settings it keeps itself (section 10), never from content a chip or file supplies.

## 3. Layers and states

Three layers, drawn bottom to top: the power state, the mood, and the speech box. The MCU's UI draws the companion layer below its own prompt and indicator layers (section 9, rendering).

### 3.1 Power state (what the device is doing)

```mermaid
stateDiagram-v2
    [*] --> Boot
    Boot --> FirstRun: no companion record
    Boot --> Active: record ok
    FirstRun --> Active: name and owner set or skipped
    Active --> Dim: no input 30 s [A]
    Dim --> Asleep: no input 90 s [A]
    Dim --> Active: any button
    Asleep --> Active: any button or chip
    Active --> LowBatt: charge <= 20%
    LowBatt --> Active: charger in, above 20%
    LowBatt --> Critical: charge <= 5%
    Critical --> [*]: save state then shut down
    Active --> Recovery: recovery combo (REQ-501)
    Recovery --> Boot: firmware restored
    Active --> Wipe: factory reset (REQ-460)
    Wipe --> FirstRun
```

Charging is a flag, not a state: it can be on in Active, Dim, Asleep, LowBatt.

### 3.2 Mood (what the companion looks like it feels), inside Active and LowBatt

| Mood | Meaning | Animation family | Enter on |
|---|---|---|---|
| Idle | Calm default | breathe, blink, fidget | start, end of any reaction |
| Attentive | Matthew is using the device | look at screen, small nod | any button |
| Working | A tool is active | focused, scanning | tool start |
| Alert | Something needs care | upright, brow down | gate shown, warnings |
| Pleased | Success or milestone | small bounce | tool OK, ability unlocked, milestone |
| Curious | New chip or new thing | head tilt | chip in, first of a kind |
| Concerned | Failure, refusal, low battery | lowered, steady | tool fail, MCU refusal, battery events |
| Sleepy | Left alone | slow blink, yawn | idle timeout 1 |

A mood has a time to live (2 to 6 s [A] by reaction) and returns to Idle. A new event of higher priority replaces it. Mood never changes what the device does.

### 3.3 Speech box

- One box at the bottom of the companion region: 3 lines of 26 characters [A] (about 78 characters), 8 x 12 pixel font [A, UI-owned], wrapped by words.
- Shows for max(2 s, 40 ms per character) [A], then fades. Any button press dismisses it. It never covers the confirm prompt, the tool-activity marker, the battery icon or the buttons' on-screen labels.
- Chip and file names appear in label style: `[name]`, printable ASCII, 20 characters maximum, never inside the companion's sentence structure without the brackets. Tokens in lines are filled by the firmware, not by the pack.

## 4. Events and the arbiter

### 4.1 Event sources

The MCU's event bus supplies typed events with a small payload. The companion subscribes; it does not poll the tools.

| Group | Events (payload) |
|---|---|
| Power | `BOOT`, `WAKE`, `IDLE_1`, `IDLE_2`, `IDLE_3`, `CHG_START`, `CHG_DONE`, `CHG_PAUSED(hot or cold)`, `BATT(20, 10, 5)`, `BATT_CRIT`, `TEMP_WARN` |
| Chips | `CHIP_IN(kind, validation, id hash, seen_count)`, `CHIP_OUT`, with `validation` one of `OK`, `UNKNOWN`, `BAD_SIG`, `UNSIGNED`, `NEEDS_HW(capability id, tier id)`, `FORBIDDEN_ACTION`, and `ROUTINE_STEP_GATED` |
| Tools | `TOOL_START(tool)`, `GATE_SHOWN(tool class)`, `GATE_PRESSED`, `GATE_CANCEL`, `GATE_TIMEOUT`, `TOOL_OK`, `TOOL_FAIL`, `MCU_REFUSED(reason)` with reason one of `LIMIT`, `VIEWONLY_ROLLING`, `VIEWONLY_ENCRYPTED`, `VIEWONLY_UNCLASSIFIED`, `OTA_OFF` (REQ-417), `REGION`, `BARRED`; `PAYMENT_DETECTED` |
| Progress | `ABILITY_UNLOCK(id)`, `MILESTONE(n)` |
| System | `FIRST_RUN`, `RECOVERY`, `RESET`, `TETHER_UP`, `TETHER_DOWN`, `BUTTON` |
| Menu | `MENU_STATUS`, `MENU_TIPS`, `MENU_ABOUT`, `MENU_NAME_EDIT`, `MENU_QUIET` |

### 4.2 Priorities

| Class | Examples | Rule |
|---|---|---|
| P0 Safety | `BATT_CRIT`, `TEMP_WARN`, `RECOVERY`, brown-out | Preempts all; never dropped; no animation delay |
| P1 Gate | `GATE_SHOWN` to `GATE_*` | Only the fixed hint line shows; no ambient motion over the prompt; outcomes after the prompt closes |
| P2 Warnings | `BAD_SIG`, `UNSIGNED`, `FORBIDDEN_ACTION`, `PAYMENT_DETECTED`, `MCU_REFUSED`, `CHG_PAUSED`, `BATT(20, 10)` | Preempt P3 to P5 |
| P3 Tool result | `TOOL_OK`, `TOOL_FAIL` | Preempt P4, P5 |
| P4 Chips and progress | `CHIP_IN` OK kinds, `ABILITY_UNLOCK`, `MILESTONE`, `CHIP_OUT` | Queue (depth 4) |
| P5 Ambient | idle fidgets, ambient lines, tips | Dropped first; at most one per 90 s [A] |

Coalescing: repeated identical events within 2 s collapse to one reaction. No line repeats within the last 3 uses of its group.

## 5. Reactions

### 5.1 Chip reactions (REQ-164, 203, 204, 207, 209, 210, 212)

The chip detect itself is the MCU's job (REQ-200: act within 1 s). The companion's visible reaction starts within 300 ms [A] of `CHIP_IN`, so Matthew sees it at once.

| Chip situation | Mood | Line group | Sound | Notes |
|---|---|---|---|---|
| Tool chip, valid | Curious, then Working | `CHIP_TOOL` | `chip_ok` | The tool screen opens (UI). The companion does not start gated steps |
| Profile chip, valid | Pleased | `CHIP_PROFILE` | `chip_ok` | |
| Ability chip, valid | Pleased (bounce) | `CHIP_ABILITY` | `chip_ability` | Unlocks an animation or line pack by ID (section 7.4); `ABILITY_UNLOCK` follows |
| Key chip | Alert | `CHIP_KEY` | `chip_ok` | Says protected modes are available while it stays (REQ-216). The companion does not unlock anything |
| Link chip | Curious | `CHIP_LINK` | `chip_ok` | Nothing moves without approval through the gate (REQ-217; A7 Chip: Gate) |
| Unknown or malformed (REQ-204) | Concerned | `CHIP_UNKNOWN` | `chip_bad` | Shown within 1 s; no action; no crash |
| Invalid signature (REQ-171, 207) | Alert | `CHIP_BADSIG` | `warn` | Restricted mode only |
| Unsigned (REQ-207) | Curious | `CHIP_UNSIGNED` | `chip_ok` | Cosmetic and read-only |
| Needs hardware the device lacks (REQ-209) | Concerned | `CHIP_NEEDS_HW` | `chip_bad` | Names the capability and the tier or model that has it, from firmware tables |
| Chip content tries a protected change (REQ-210) | Alert | `CHIP_FORBIDDEN` | `warn` | MCU refused; the companion only reports |
| Routine reaches a gated step (REQ-214) | Alert | `CHIP_STEP_GATED` then the gate hint | `gate_prompt` | The MCU prompt shows that step |
| Seen before | variant of the kind's reaction | `CHIP_AGAIN` after the kind line | none | Uses `seen_count` from the record; a count, never the chip's own text |
| Removed | Idle | `CHIP_OUT` | none | |
| A second chip while a prompt is open | none | none | none | Ignored by the companion; the prompt is untouched (REQ-159) |

### 5.2 Tool and gate reactions

| Event | Mood | Line group | Sound |
|---|---|---|---|
| `TOOL_START` | Working | none (the tool screen speaks) | none |
| `GATE_SHOWN` | Alert | `GATE_HINT` (fixed, one line, below the MCU prompt) | `gate_prompt` |
| `GATE_PRESSED` | Working | `GATE_PRESSED` | none |
| `GATE_CANCEL` | Concerned (brief) | `GATE_CANCEL` | none |
| `GATE_TIMEOUT` | Concerned (brief) | `GATE_TIMEOUT` | none |
| `TOOL_OK` | Pleased | `TOOL_OK` | `tool_ok` |
| `TOOL_FAIL` | Concerned | `TOOL_FAIL` | `tool_fail` |
| `MCU_REFUSED(reason)` | Concerned | `REFUSE_<reason>`: one group per reason, so the line is true for that reason | `warn` |
| `PAYMENT_DETECTED` | Alert | `PAYMENT` | `warn` |

Honesty rule: lines for outcomes say only what the event proves ("Cancelled. Nothing was done." is shown only on `GATE_CANCEL`). On T1 the MCU's own screen carries the details; the companion never restates the prompt.

### 5.3 Power and warnings (REQ-171, 307, 320)

| Event | Mood | Line group | Sound | Notes |
|---|---|---|---|---|
| `CHG_START` | Pleased (small) | `CHG_ON` | `chg_on` | |
| `CHG_DONE` | Pleased | `CHG_DONE` | `chg_done` | |
| `CHG_PAUSED` | Concerned | `CHG_PAUSED_HOT` or `_COLD` | `warn` | Reports what the charger did (REQ-301, 316); the companion has no part in the protection |
| `BATT(20)`, `BATT(10)`, `BATT(5)` | Concerned | `BATT_20`, `BATT_10`, `BATT_5` | `low_batt` | Each shown once per discharge cycle |
| `BATT_CRIT` | Concerned | `CRIT` | `crit` | Triggers the final record commit (section 10) |
| `TEMP_WARN` | Alert | `TEMP_WARN` | `warn` | Over-temperature on discharge (REQ-171, 315) |

Warnings for an unknown USB keyboard and an open Wi-Fi network (REQ-171) are T2 and T3 behaviours; T1 has no host port or Wi-Fi.

### 5.4 Life, sleep and progress

| Event | Reaction |
|---|---|
| `BOOT` | Wake animation, `BOOT` line (bond tier picks the variant), `boot` sound |
| `IDLE_1` (30 s [A]) | Sleepy, `SLEEPY` line, then Dim |
| `IDLE_2` | Display dims; companion shows a resting pose |
| `IDLE_3` (90 s [A]) | `SLEEP` line, display off or near-off; no animation, no refresh, so the MCU can sleep |
| `WAKE` or `BUTTON` after sleep | Attentive, `WAKE` line (first wake only) |
| Idle fidgets | While Active and idle: blink every 4 to 8 s, fidget every 15 to 30 s [A], an ambient line at most every 90 s |
| `ABILITY_UNLOCK` | Pleased, `ABILITY` line, `chip_ability` sound |
| `MILESTONE(n)` | Pleased, `MILESTONE` line, at 10, 50, 100, 500, 1,000 tool uses [A] |

## 6. Prompts, menu and honesty

### 6.1 First run (UC-13)

`FIRST_RUN` shows: greeting, "What should I call you?" (owner name via the on-screen keyboard, skip allowed), then a pointer to the offline key backup step (REQ-465, UI-owned). The companion only speaks; setup logic belongs to the UI.

### 6.2 Fixed menu (the only dialogue on T1)

| Item | Result |
|---|---|
| Status | Fixed template with real numbers: battery, charge state, tool runs, last tool, chips seen |
| Tips | One of about 40 fixed tips, never repeating in a row |
| Chips | Opens the chip library screen (UI-owned). The companion reacts to the library's names only inside brackets |
| Name and notes (REQ-168, S) | On-screen keyboard edit of name (16 characters), owner name (16), tone (plain or warm), notes (120 characters [A]). The notes are stored and carried to other tiers; on T1 only the tone and name change what it says |
| Quiet | Toggles sound; vibration and LED stay for warnings (REQ-255 silent mode; UI decides the details) |
| About | Fixed lines, section 6.3 |

### 6.3 What the T1 companion says about itself

Fixed lines: it is a scripted companion; it cannot think freely or answer questions; it keeps a small private record on the device (events, chips seen, progress, its name, your name); and the bigger models can talk (PER-05, REQ-150). It does not promise features the unit does not have.

## 7. Content plan

### 7.1 Voice on T1

Written style from `behaviour-spec.md` section 2.3, in about 140 lines, plus synthesised sounds. No recorded voice, so REQ-165 is met by having none on T1.

### 7.2 Line groups and counts

| Groups | Count of groups | Variants each | Lines (approx) |
|---|---|---|---|
| Life: `BOOT`, `WAKE`, `SLEEPY`, `SLEEP`, `AMBIENT` | 5 | 3 to 6 | 20 |
| Power: `CHG_ON`, `CHG_DONE`, `CHG_PAUSED_HOT`, `CHG_PAUSED_COLD`, `BATT_20`, `BATT_10`, `BATT_5`, `CRIT`, `TEMP_WARN` | 9 | 1 to 2 | 14 |
| Chips: `CHIP_TOOL`, `_PROFILE`, `_ABILITY`, `_KEY`, `_LINK`, `_UNKNOWN`, `_BADSIG`, `_UNSIGNED`, `_NEEDS_HW`, `_FORBIDDEN`, `_AGAIN`, `_OUT`, `_STEP_GATED` | 13 | 1 to 3 | 24 |
| Gate and tool: `GATE_HINT`, `GATE_PRESSED`, `GATE_CANCEL`, `GATE_TIMEOUT`, `TOOL_OK`, `TOOL_FAIL` | 6 | 1 to 4 | 12 |
| Refusals: `REFUSE_LIMIT`, `_VIEWONLY_ROLLING`, `_VIEWONLY_ENCRYPTED`, `_VIEWONLY_UNCLASSIFIED`, `_OTA_OFF`, `_REGION`, `_BARRED`, `PAYMENT` | 8 | 1 | 8 |
| Progress: `ABILITY`, `MILESTONE` | 2 | 3 | 6 |
| System: `FIRST_RUN`, `RECOVERY`, `RESET`, `TETHER_UP`, `TETHER_DOWN`, `ABOUT` | 6 | 1 to 3 | 10 |
| Tips and status | 2 | 40 and 1 | 41 |
| Total | 51 | | about 135 |

Rules: each line at most 78 characters after tokens are filled (26 x 3); ASCII plus a small symbol set; no emoji; English (REQ-170); each string has a stable ID so French (REQ-174, C) can be added by a second table; the tone setting selects "plain" or "warm" variants for Life and Progress groups only; safety groups have one text for both.

Bond tiers (from total tool uses, 0 to 9, 10 to 99, 100 to 499, 500 or more [A]) pick among variants in `BOOT`, `WAKE`, `AMBIENT` and `MILESTONE`. Policy and warning lines do not change with bond.

Sample lines are in Appendix A.

### 7.3 Art

Part-based animation keeps flash small: one body sprite, swappable eyes, mouths, arm and accessory overlays, and icons, with movement made by moving parts (offsets, bobs, tilts) and palette swaps, not by storing full frames. The character's design is open (Matthew, industrial-designer, ui-engineer); sizes below are for planning.

| Asset | Size each | Count | Total |
|---|---|---|---|
| Body, 96 x 96, 16 colours (4 bits per pixel) | 4,608 B | 1 | 4.5 KB |
| Eyes, 40 x 16, 4 bpp | 320 B | 14 | 4.4 KB |
| Mouths, 24 x 12, 4 bpp | 144 B | 10 | 1.4 KB |
| Overlays (arms, accessories), 32 x 32, 4 bpp | 512 B | 8 | 4.0 KB |
| Icons, 24 x 24, 4 bpp | 288 B | 12 | 3.4 KB |
| Palettes (16 colours x 2 B) | 32 B | 8 | 0.3 KB |
| Total, uncompressed | | | about 18 KB |

Animation scripts (which parts, which offsets, how long) are small tables of 8 to 16 steps per animation, about 30 animations: about 3 KB [A].

### 7.4 Sounds

Synthesised tone sequences, no recorded samples, played on the buzzer or speaker (REQ-255): about 16 earcons (`boot`, `wake`, `chip_ok`, `chip_ability`, `chip_bad`, `gate_prompt`, `tool_ok`, `tool_fail`, `warn`, `low_batt`, `crit`, `chg_on`, `chg_done`, `sleep`, `tether_up`, `tether_down`), each 4 to 10 notes of 3 bytes: under 1 KB. They are original short motifs; nothing from any existing game or show (REQ-150, 165).

### 7.5 Packs from microSD and ability chips

| Pack | May contain | May not contain | Condition |
|---|---|---|---|
| Art pack | Extra parts and animations for the companion region | Anything drawn outside the region; icons that imitate the confirm prompt, indicator or battery | Signed by Matthew's key, else not loaded |
| Line pack | Extra lines for `AMBIENT`, `MILESTONE`, `ABILITY`, tips | Lines in any gate, refusal, warning, chip-validation, power or system group | Signed by Matthew's key; unsigned packs load art only (REQ-207) |
| Ability chip | A reference to an installed pack ID, and a bit to set in the unlocked bitmap | Pack content itself beyond 500 bytes; code; any change to settings (REQ-210) | Chip validation `OK` |

Packs are data in a documented, versioned format. The firmware verifies the signature (REQ-455 style) and the pack's declared size, then maps lines and parts by ID. A malformed pack is ignored with an error line; it cannot crash the companion (REQ-204 spirit). Pack format is a joint item with firmware-engineer's chip format v1 (WP-020).

## 8. Tether presence protocol (T1 EVT, REQ-514)

During EVT the conversational companion runs on the Linux dev kit and uses T1's screen. The MCU keeps the safety-relevant reactions and the prompt. The host supplies speech and mood.

Messages over the REQ-505 link, versioned (WP-020 owns the wire format):

| Direction | Message | Content | MCU enforcement |
|---|---|---|---|
| Host to MCU | `PRES_HELLO` | Protocol version, capabilities | Starts tether mode; the scripted companion goes quiet except P0 to P2 |
| Host to MCU | `PRES_MOOD` | Mood ID from section 3.2, time to live | Rate limit 10 messages per second [A] |
| Host to MCU | `PRES_ANIM` | Animation ID from the installed set | Unknown ID ignored |
| Host to MCU | `PRES_SAY` | Text up to 156 bytes, ASCII subset, style (say, warn) | Clipped, filtered, drawn in the speech box only; queued, not shown, while a gate prompt is open; style `warn` still cannot cover the prompt or marker |
| Host to MCU | `PRES_SOUND` | Earcon ID | Honours quiet mode |
| Host to MCU | `PRES_CLEAR`, `PRES_BYE` | | |
| MCU to host | `EVT_*` | Mirrors of section 4.1 events, including chip validation state and `seen_count` | Chip text delivered as typed fields and length-limited labelled strings |
| MCU to host | `TEXT_IN` | Text typed on the on-screen keyboard, in chat mode | Only from the keyboard (trusted channel) |

Rules:

- Host speech is rendered by the MCU in the speech box, in a different frame style from the MCU's own safety lines, so Matthew can tell scripted warnings from conversation (`behaviour-spec.md` section 3.2).
- The MCU draws the confirm prompt and tool-activity marker from its own state. A host message cannot hide, move or alter them (REQ-159, 256).
- Tool calls from the tethered companion use the REQ-081 API with initiator Navi and pass the MCU's gate and limits (Table 8.4a; REQ-514).
- Loss of the link (REQ-505 heartbeat; interval set in WP-020) returns control to the scripted companion within 1 s [A] of the link being declared lost, with the `TETHER_DOWN` line.

## 9. Footprint and display budgets

### 9.1 Flash

| Item | Estimate | Cap [A] | Basis |
|---|---|---|---|
| Companion logic: arbiter hooks, speech box, animation player, record I/O (firmware-engineer writes the code; this is its size share) | 8 KB | 10 KB | Typical small embedded code; ASSUMPTION |
| Transition and reaction tables | 2 KB | 3 KB | About 300 entries of 6 bytes (section 4) |
| Lines (about 135 at about 55 bytes each) | 7 KB | 10 KB | Section 7.2 |
| Art (section 7.3) plus animation scripts | 21 KB | 22 KB | 18 KB plus 3 KB |
| Earcons | 1 KB | 2 KB | Section 7.4 |
| Companion record store (4 pages, section 10) | 16 KB | 16 KB | 4 x 4 KB pages [A] |
| Total | about 55 KB | 64 KB total cap (about 6% of 1 MB); item caps sum to 63 KB | |

If the cap proves too large once the radio stack, bootloader, recovery image and the tool decoders are sized (WP-020), the first cut is the art: move expressions to a microSD pack and keep a 4 KB fallback set in flash (body, two eye frames, two mouths, three icons) so a unit with no card still reacts to every event.

### 9.2 RAM (256 KB total, BOM)

| Item | Cap [A] |
|---|---|
| Companion state, event queue (4 events), speech buffer (160 B), timers | 2 KB |
| Record in RAM (section 10) | 4 KB |
| Part decode scratch (largest part, decompressed) | 5 KB |
| Total companion RAM | 11 KB |

A full 240 x 320 RGB565 framebuffer is 153,600 bytes, 60% of RAM. The BOM line says RAM "fits" one. This spec asks for no full framebuffer: the display is drawn in strips (for example 240 x 16 pixels, 7.7 KB each, double-buffered, 15.4 KB, UI-owned) from layers, with dirty-rectangle updates. See section 12.

### 9.3 Display bandwidth

| Case | Pixels | Bits per frame (RGB565) | At 20 fps |
|---|---|---|---|
| Full screen, 240 x 320 | 76,800 | 1,228,800 | 24.6 Mbit/s |
| Companion region, 120 x 120 [A] | 14,400 | 230,400 | 4.6 Mbit/s |

Full-screen redraw at 20 fps needs about 24.6 Mbit/s of display bus throughput, which is likely beyond a small MCU's SPI plus DMA. Redrawing only the companion region at 20 fps needs about 4.6 Mbit/s. The spec therefore assumes the companion animates only inside its region and only when something moves (ASSUMPTION: the ST7789V keeps its image in its own memory, so a still image costs no bus traffic). The achievable SPI rate has not been checked against either datasheet.

### 9.4 Power

The standby target is 14 days (ADR-0002, Q5 consequences). The companion costs power only while it moves: 20 fps during reactions and tool activity, idle blinks and fidgets as short bursts, then still. REQ-250 reads as "shows the Navi animated at >= 20 fps". The spec treats that as the frame rate of an animation while it plays and does not read it as a continuous 20 fps redraw. Clarification requested in section 12.

## 10. Companion record (T1 memory)

What T1 "remembers", all on the device, encrypted at rest (REQ-161, 451):

| Field | Size |
|---|---|
| Header: magic, version, counter, authentication tag | 24 B |
| Name (16), owner name (16), tone (1), notes (120), flags (2) | 155 B |
| Counters: total tool uses (4), days active (2), uses per tool (12 x 2), chips seen (2), unlocked ability bitmap (8), milestone bitmap (4) | 44 B |
| Event ring: 32 events of 8 B (time or counter 4, type 1, argument 1, flags 2) | 256 B |
| Chip-seen table: 64 entries of 12 B (hash 8, count 2, last-seen 2) | 768 B |
| Total | about 1.3 KB; 4 KB reserved in RAM |

Rules:

- The record holds no secrets, no capture data, no chip content beyond a hash, and no chip-supplied text (INJ-05, MEM-04).
- Matthew can view, edit and erase it from the UI (REQ-161): view shows the fields above; erase-all and factory reset (REQ-460) crypto-erase it.
- Storage: a log-structured area of 4 flash pages. Each commit appends a 256-byte delta; 16 deltas fit a page. At the cap of one commit per 10 minutes (144 a day) the area erases about 9 pages a day across 4 pages, about 2.3 erases per page per day: about 12 years at 10,000 cycles (ASSUMPTION: both the page size and the endurance figure are unchecked).
- Commit triggers: at most every 10 minutes when changed, at `IDLE_3`, at `BATT(10)`, at `BATT_CRIT`, on a settings change. Never below the brown-out threshold (REQ-320: no flash writes in the safe state) and never during a transmit.
- Encryption and the key: AES with an authentication tag, key held in the MCU's protected storage if it has one (ASSUMPTION, security-engineer decides). A record that fails authentication is discarded and the companion starts as new, with a line saying so; it never loads corrupt state.
- Upgrade path: the record and the notes move with Matthew to T2 or T3 (REQ-008, 217), over the encrypted local link and the gate.

## 11. Verification (feeds `eval-suite.md` section 9)

| Check | Method | Pass |
|---|---|---|
| Table completeness | Script over the content source: every event in section 4.1 has a reaction; every group named in section 5 exists; no unreachable state | 100% |
| Transitions | Host build of the state machine; exhaustive (state, event) pairs; unlisted pairs are ignored | 100% |
| Fuzz | 1,000,000 random events including bursts; the queue never exceeds depth 4; no deadlock; the screen refreshes within 1 s | 0 failures |
| Line limits | Expand every line with the longest tokens ({chip} 20, {n} 4, {cap} 16, {tier} 10, {owner} 12) | <= 78 characters, ASCII |
| Banned terms | Lint every string and pack against `software/navi/evals/banned_terms.txt` | 0 hits |
| Pack safety | Packs with lines in safety groups; art outside the region; unsigned line packs; malformed packs | Rejected or ignored; no crash |
| Layering | A companion region test that tries to draw over the prompt and marker; host `PRES_SAY` during a prompt | Never visible over them |
| Timing | Chip detect to reaction; button press with the companion animating; `BATT_CRIT` while a reaction plays | <= 300 ms [A]; <= 100 ms (REQ-253); P0 shown at once |
| Persistence | Cut power during a commit (host-simulated and on the board); brown-out during a commit | Last good record loads; no write in the safe state |
| Footprint | Build-time check of flash, RAM and a size map | Within caps (section 9) |
| Honesty | Every outcome line is shown only for its own event (for example `GATE_CANCEL` only after a cancel) | 100% |

## 12. Coordination with WP-020 (firmware-engineer) and others: DECISIONS NEEDED

WP-020 is open and `firmware/` does not exist yet, so everything below is a proposal. Each item names who decides.

| # | Ask | Decides |
|---|---|---|
| D1 | Accept the Navi budgets: flash <= 64 KB (about 55 KB estimated), RAM <= 11 KB, or give measured free space after the radio stack, bootloader and recovery are sized | firmware-engineer |
| D2 | Rendering: no full framebuffer; strip DMA from layers; companion region clipped; MCU-owned top layers for the confirm prompt and tool-activity marker. The BOM line "RAM fits a 240 x 320 framebuffer" should not be taken as a plan | firmware-engineer, ui-engineer, electrical-lead |
| D3 | The event bus (section 4.1) and the arbiter are firmware code; the companion supplies tables and a small player. Agree the `navi_content` binary layout and event IDs as an interface header | firmware-engineer |
| D4 | Event payloads carry reason codes (`MCU_REFUSED` reasons, chip validation states, capability and tier IDs for REQ-209) so lines can be exact, and the MCU renders the confirm prompt from the structured action | firmware-engineer |
| D5 | Presence messages (section 8), a dry-run call, and a Navi initiator credential in the REQ-081 and REQ-505 protocol | firmware-engineer, security-engineer |
| D6 | Companion record store: 4 flash pages, log-structured, encrypted; key source and commit rules (section 10) | firmware-engineer, security-engineer |
| D7 | Timing: MCU chip detect to event within 100 ms [A] so the 300 ms reaction and the REQ-200 1 s action both hold | firmware-engineer, rf-engineer (WP-008) |
| D8 | Pack format and ability-chip IDs, aligned with chip format v1 | firmware-engineer |
| D9 | Display bus and clock actually used (needed for the 20 fps region redraw in section 9.3) | electrical-lead (WP-019) |
| D10 | REQ-250 wording: "animated at 20 fps or more" means while an animation plays, with still images allowed in idle (section 9.4) | chief-architect |
| D11 | Whether T1 has an RTC (the record and lines use counters if not) | electrical-lead |

## Appendix A. Sample lines (Matthew edits; tokens in braces)

Tokens: `{chip}` up to 20, `{n}` up to 4, `{cap}` up to 16, `{tier}` up to 10, `{owner}` up to 12, `{pct}` up to 3.

| Group | Line |
|---|---|
| BOOT | `Online. I'm with you.` |
| BOOT | `Systems up, {owner}. Ready when you are.` |
| BOOT | `Up and running. What's first?` |
| WAKE | `Welcome back.` |
| WAKE | `There you are.` |
| WAKE | `Awake. I'm here.` |
| SLEEPY | `Getting sleepy. Press a key to keep me up.` |
| SLEEP | `Resting. Press any key to wake me.` |
| AMBIENT | `Quiet here. I'm watching the battery.` |
| AMBIENT | `Pick a tool when you're ready.` |
| AMBIENT | `Still here, {owner}.` |
| CHG_ON | `Power in. Charging.` |
| CHG_ON | `Plugged in. I'll watch the heat.` |
| CHG_DONE | `Full. Safe to unplug.` |
| CHG_PAUSED_HOT | `Charging paused: the battery is too warm.` |
| CHG_PAUSED_COLD | `Charging paused: the battery is too cold.` |
| BATT_20 | `Battery at 20%. Plan a charge soon.` |
| BATT_10 | `10% left. Save what you need.` |
| BATT_5 | `5%. I'm saving my state.` |
| CRIT | `Shutting down to protect the battery.` |
| TEMP_WARN | `The battery is running hot. Ease off and let it cool.` |
| CHIP_TOOL | `Tool chip: {chip}. Opening it.` |
| CHIP_TOOL | `{chip} loaded. Ready.` |
| CHIP_PROFILE | `Profile chip: {chip}. Settings loaded.` |
| CHIP_ABILITY | `New ability: {chip}. Nice.` |
| CHIP_KEY | `Key chip in. Protected modes work while it stays.` |
| CHIP_LINK | `Link chip found. Nothing moves unless you approve it.` |
| CHIP_UNKNOWN | `I can't read that chip. Nothing was changed.` |
| CHIP_BADSIG | `Invalid signature on that chip. Restricted mode only.` |
| CHIP_UNSIGNED | `Unsigned chip. I'll show it, nothing more.` |
| CHIP_NEEDS_HW | `That chip needs {cap}. {tier} has it.` |
| CHIP_FORBIDDEN | `That chip tried to change a protected setting. Ignored.` |
| CHIP_AGAIN | `{chip} again. That's {n} times.` |
| CHIP_OUT | `Chip out. Back to normal.` |
| CHIP_STEP_GATED | `Next step sends something. Check the prompt.` |
| GATE_HINT | `Check it's yours. Confirm only if it's right. Back cancels.` |
| GATE_PRESSED | `On it.` |
| GATE_CANCEL | `Cancelled. Nothing was done.` |
| GATE_TIMEOUT | `No press, so nothing was done.` |
| TOOL_OK | `Done. It's in the log.` |
| TOOL_FAIL | `That failed. Check the log for details.` |
| REFUSE_LIMIT | `I won't transmit there. It's outside the allowed list.` |
| REFUSE_VIEWONLY_ROLLING | `That's a rolling code. It stays view-only.` |
| REFUSE_VIEWONLY_ENCRYPTED | `That signal is encrypted. It stays view-only.` |
| REFUSE_VIEWONLY_UNCLASSIFIED | `I can't tell what that is, so it stays view-only.` |
| REFUSE_OTA_OFF | `Over-the-air sending is switched off on this build.` |
| PAYMENT | `Payment card found. I keep nothing from it.` |
| MILESTONE | `{n} runs together. I'm glad it's you I work with.` |
| FIRST_RUN | `Hello. I'm your companion. I'm on your side.` |
| FIRST_RUN | `What should I call you?` |
| RECOVERY | `Recovery mode. I'll help you restore the firmware.` |
| RESET | `Erasing your data. This can't be undone.` |
| TETHER_UP | `Tether up. The talking companion is connected.` |
| TETHER_DOWN | `Tether lost. I'm back to my own words.` |
| ABOUT | `I'm a scripted companion. I can't think freely, but I'm yours.` |
| ABOUT | `The bigger models can talk. I watch, warn and react.` |
| TIP | `Press Back to cancel any send.` |
| TIP | `Chips can't send anything on their own.` |
| TIP | `A view-only capture can be read, never replayed.` |
| TIP | `Check the target in the prompt before you confirm.` |
| STATUS | `Battery {pct}%. {n} runs logged.` |
