# T1 UX flows (WP-009)

- Owner: industrial-designer. Date: 2026-12-02. Phase 2 (Architecture). Status: **proposal for the architecture gate, not a baseline.** Revised after `docs/ui/ui-architecture.md` and `docs/ui/screen-list.md` (WP-027) landed: screen IDs (HOME-01, SYS-02, FR-01 and so on) and button conventions below are theirs; where I differ it is said.
- Companions: `industrial-design.md` (controls, chip slot, LEDs), `screen-visual-spec.md` (layouts, colours, strings), `screens.svg` (mock-ups). Behaviour that belongs to others is cited, not redefined: `docs/navi/t1-scripted-navi.md`, `docs/security/tool-specs.md` (C-1 to C-12), requirements 1.0.1 Table 8.4a.
- Names the user sees: "companion", "chip" with the kinds tool, profile, ability, key and link chip, and "link up" (REQ-421, `docs/compliance/WP-021-names-screen.md`). Internal terms never appear in a quoted screen string. The companion's own name is Matthew's decision (REQ-168); `[name]` stands for it. The UI itself writes these words as tokens (`{T:companion}` and so on, ui-architecture 9.2).
- Every flow is a UI contract. The MCU enforces limits, the gate and the refusals (REQ-159, 172, 419); a screen never grants anything.

## 1. Input model (ui-architecture 7.5)

| Control | Short press | Long press (600 ms [A]) | Notes |
|---|---|---|---|
| Up, Down, Left, Right | Move focus; Left and Right also switch tabs and change values. Lists and the home grid wrap | none; held buttons repeat after 400 ms, then every 100 ms [A] | Wrapping is what makes the home grid reach any tile in two moves |
| OK (D-pad centre) | Select | Options menu of the focused item; on Home, the companion menu | Never starts a gated action: those raise the MCU prompt (REQ-159) |
| Back | Cancel, or up one level; stops a running tool | Home (stops a running tool first) | In text entry Back deletes a character |
| Confirm | Answers an open confirm prompt only | none | Read only by the MCU. A stray press outside a prompt shows "Nothing to confirm" for 1 s in the system bar (proposal, SYS-10) |
| Power (left edge) | Screen off, or wake | Power menu at 2 s [A] (power off, restart, screen off) | Ship-mode wake is hardware (1 s on QON) |

"Press" in the three-press rule (REQ-258) is any one of these. The first press that wakes a dimmed or sleeping screen is consumed and is not navigation (ui-architecture R-IN-4).

## 2. Screen map

```mermaid
flowchart TD
    BOOT["SYS-08 Boot"] --> REC{"Region set and policy accepted?"}
    REC -- "no" --> FR["First run FR-01 to FR-07 (section 3)"]
    REC -- "yes" --> HOME["HOME-01 Home: companion, speech, 3 x 3 tile grid"]
    FR --> HOME
    HOME --> TOOLS["Tool landing screens: Sub-GHz, NFC, 125 kHz, iButton, IR, GPIO, USB script"]
    HOME --> CHIPS["Chips: library CH-01"]
    HOME --> SET["Settings SET-01"]
    HOME -- "OK long" --> COMP["Companion menu CMP-01"]
    HOME -- "Power long" --> PWR["Power menu PWR-01"]
    SET --> SEC["Security SET-05 (gate, REQ-462)"]
    SEC --> LAB["Lab test mode SET-11 (section 8)"]
    TOOLS --> GATE["SYS-02 Confirm prompt, drawn by the MCU (section 7)"]
    CHIPIN["CH-03 Chip in (slot or tap, section 6)"] --> HOME
    CRIT["SYS-07 Shutdown at critical charge (section 9)"]
```

## 3. First run (UC-13, REQ-401, 455, 462, 465; screens FR-01 to FR-07)

The region and the policy are set before anything else is usable. First run is shown at every boot until it is finished, so Home and the tools cannot be reached early, and the MCU still refuses every transmitter in the meantime from every initiator (REQ-401 negative tests). The security steps use the MCU prompt (Table 8.4a A9).

```mermaid
flowchart TD
    S1["FR-01 Welcome: companion greets, what the steps are"] --> S2["FR-02 Owner name (skip allowed)"]
    S2 --> S3["FR-03 Region: Canada (ISED) is the only entry"]
    S3 --> G3["MCU prompt: set region (security setting, A9)"]
    G3 -- "Back or 15 s" --> S3
    G3 -- "Confirm" --> S4["FR-04 Lawful-use policy: scroll to the last page"]
    S4 --> A4{"Last page shown for 2 s?"}
    A4 -- "no" --> S4
    A4 -- "yes" --> G4["OK, then MCU prompt: accept the policy (A9)"]
    G4 -- "Back or 15 s" --> S4
    G4 -- "Confirm" --> S5["FR-05 Owner keys: create on device, show fingerprint"]
    S5 --> G5["MCU prompt: enrol key (A9)"]
    G5 -- "Confirm" --> S6["FR-06 Offline key backup (REQ-465): not skippable"]
    S6 --> V6{"Check: re-enter 3 words the device picks"}
    V6 -- "wrong" --> S6
    V6 -- "right" --> S7["FR-07 Done: setup record written"]
    S7 --> HOME["HOME-01 Home"]
    HOME --> OTA{"Over-the-air basis recorded (REQ-417)?"}
    OTA -- "no" --> BANNER["Tool status rows say OTA: off. Actions that emit a field or a signal are refused (OTA_OFF)"]
    OTA -- "yes" --> READY["Tools available as the region table allows"]
```

Rules:

- FR-04 cannot be accepted by scrolling alone. OK stays inactive until the last page has been on screen for 2 s [A]; acceptance then also goes through the MCU prompt, so the owner's accept is a physical Confirm press. The policy text is compliance-engineer's (REQ-401); `screens.svg` screen 6 shows layout only.
- FR-03 offers only Canada while it is the only prototype region (REQ-400, AS-02). A later change is a gated security setting (SET-04).
- FR-05 and FR-06 write only to the device and to a card or paper that Matthew chooses. Nothing leaves the device.
- FR-06 is not skippable, as the screen list has it. The check at V6 makes sure the backup was really made.
- The companion says only the `FIRST_RUN` line. It never runs setup logic (`t1-scripted-navi.md` 6.1).

## 4. Home to any tool in three presses (REQ-258)

Home is the 3 x 3 grid of HOME-01: Sub-GHz, NFC, 125 kHz / iButton, IR, GPIO / USB script, Chips, Settings. The companion sits above the grid in its 120 x 120 region with its speech box beside it. Focus wraps on both axes and Home remembers the last tile used. On a ring of three, any two positions are at most one step apart, so from any tile any other tile needs at most 2 moves plus OK: **3 presses worst case, whatever had focus** (`software/ui/tools/nav_check.py` gives 3 with wrap-around and 5 without). A tool tile opens the tool's landing screen.

```mermaid
flowchart LR
    subgraph G["Home grid, focus wraps on both axes"]
      direction TB
      R0["Sub-GHz | NFC | 125 kHz"]
      R1["iButton | IR | GPIO"]
      R2["USB script | Chips | Settings"]
    end
    G --> P1["Same tile: OK = 1 press"]
    G --> P2["Neighbour or wrapped neighbour: 1 move + OK = 2 presses"]
    G --> P3["Diagonal: 2 moves + OK = 3 presses"]
```

| Tile | Opens | Worst case from any focus |
|---|---|---|
| Sub-GHz | SG-01 Receive (free); Send only from a saved fixed-code capture | 3 |
| NFC | NFC-01 Read (hold a card to the back) | 3 |
| 125 kHz | LF-01 Read | 3 |
| iButton | IB-01 Read | 3 |
| IR | IR-01 Remotes | 3 |
| GPIO | GP-01 Pin monitor | 3 |
| USB script | BU-01 Scripts (never run on connect, REQ-078) | 3 |
| Chips | CH-01 Chip library | 3 |
| Settings | SET-01 | 3 |
| Companion menu | OK long on Home (CMP-01) | 1 long press |

A tool's second tab is one more press. With one chip, a tool opens in zero presses (section 6). Test in WP-012: for each of 9 start tiles and 9 target tiles the press count is at most 3. This reads "tool" as the landing screen (ui-architecture decision 3).

### Tool entry checks

Every tool runs the same checks before it acts. The MCU decides; the UI only shows the result.

```mermaid
flowchart TD
    T0["OK on a tool tile"] --> C2["Open the landing screen: status row shows OTA and raw-capture state"]
    C2 --> ACT["User picks an action"]
    ACT --> C3{"Action emits a field or a signal, or writes?"}
    C3 -- "no (view, receive, saved items)" --> RUN["Run it, no prompt"]
    C3 -- "yes" --> C4{"MCU: region and TX table allow it? Over-the-air basis recorded? Item class and origin allow it?"}
    C4 -- "no" --> REF["Refusal screen with the reason (section 7.2)"]
    C4 -- "yes" --> C5{"Table 8.4a says Gate for this initiator?"}
    C5 -- "no (for example IR from the buttons)" --> TX["Run: activity LED and marker on"]
    C5 -- "yes" --> GATE["SYS-02 Confirm prompt"]
```

## 5. Home states

| State | What the user sees |
|---|---|
| Active | System bar, companion region (animates at 20 fps only while something moves), speech box, tile grid |
| Ambient after 30 s idle [A] | The grid and speech box clear once (drawn in chunks); the companion stays in its 120 x 120 region and the backlight dims. Any press restores the grid and is consumed. **Nothing animates full screen**: a full frame takes 82 ms at 15 MHz, 12 fps (ui-architecture U4) |
| Screen off after 90 s idle [A] | Nothing drawn. Emitting or a running script keeps the screen at least dim, with the marker visible |
| Over-the-air off | Each tool's status row says `OTA: off` |

## 6. Chip insert (REQ-200 to 222; CH-03 to CH-07)

Detection is the MCU's job and acts within 1 s (REQ-200). The reaction on screen starts within 300 ms [A]. A seated chip and a tapped chip give the same flow; the slot switch only wakes the device (REQ-213, 219).

```mermaid
flowchart TD
    D0["Chip detected: slot switch or tap on the back"] --> W{"Screen off?"}
    W -- "yes" --> WAKE["Wake, then continue"]
    W -- "no" --> V
    WAKE --> V["MCU validates: format and version, signature, kind, needed hardware"]
    V --> R{"Result"}
    R -- "unknown or malformed" --> U1["Message within 1 s: Not a chip I know. No action (REQ-204)"]
    R -- "bad signature" --> U2["Warning: signature does not match. Restricted mode only (REQ-171, 222)"]
    R -- "unsigned" --> U3["Note: not signed by you. Cosmetic and read-only content only (REQ-207, 222)"]
    R -- "needs hardware this unit lacks" --> U4["Message names the capability and the model that has it (REQ-209)"]
    R -- "content tries a protected change" --> U5["Refused: chips never change region, limits or security settings (REQ-210)"]
    R -- "ok" --> K{"Kind"}
    K -- "tool chip" --> K1["Open the tool preset, or show the routine steps (up to 16)"]
    K -- "profile chip" --> K2["Show what will load: OK loads, Back ignores"]
    K -- "ability chip" --> K3["Unlock the pack, play the unlock animation"]
    K -- "key chip" --> K4["Key glyph in the system bar while it stays; protected modes available (REQ-216)"]
    K -- "link chip" --> K5["Link up flow (section 6.2)"]
    K1 --> RT{"Routine step transmits, emulates, writes or sends data?"}
    RT -- "yes" --> G1["Pause at SYS-02 showing that step, step n of m (REQ-214)"]
    RT -- "no" --> NEXT["Run the step"]
    G1 --> NEXT
```

### 6.1 What the user sees for each kind

| Kind | Band colour and glyph | First screen | What OK does | Gate? |
|---|---|---|---|---|
| Tool chip | Lime (accent), tool glyph | Name in brackets, signed-by line, step list; a step that sends is tagged "asks" | Opens the preset or starts the routine | Per transmitting step (Table 8.4a A1 to A5, Chip column) |
| Profile chip | Cyan (info), profile glyph | What loads (settings, saved signals) | Loads it | Only if a step would send or write; changes to region, limits or security are refused (REQ-210) |
| Ability chip | Violet, ability glyph | Name of the pack | Unlocks the animation, line or skill pack by ID | No |
| Key chip | White, key glyph | "Protected modes available while this chip stays" | Nothing to choose; removing it re-locks | No. It only adds a requirement (REQ-216) |
| Link chip | Teal, link glyph | Identity line and what linking up needs | Starts link up if the tether or a second device is present | Yes: moving the companion is a send-off-device action (A7, Chip: Gate) |

Chip kind colours match the physical chips (`industrial-design.md` section 6). Colour is never the only cue: each kind also has a glyph and a word.

### 6.2 Link up (link chip on T1)

T1 has no radio for linking. A link chip read on T1 shows whose it is and what it needs. Moving the companion works only over the tether or to a second device. The transfer itself is specified elsewhere; this flow fixes the screens.

```mermaid
flowchart TD
    L0["Link chip valid"] --> L1{"Tether or second device present?"}
    L1 -- "no" --> L2["Message: Link chip found. Linking up needs a second device. Nothing moved."]
    L1 -- "yes" --> L3["Show: from this unit to the other device, what moves (companion record), over an encrypted local link"]
    L3 --> G["SYS-02 Confirm prompt (A7, Chip)"]
    G -- "Confirm" --> L4["Transfer: progress bar, marker on, result line"]
    G -- "Back or 15 s" --> L5["Cancelled. Nothing moved."]
```

### 6.3 Other chip rules

- A second chip while a prompt is open is ignored by the screen and the companion (`t1-scripted-navi.md` 5.1).
- Removing a chip shows nothing, except a key chip: its glyph leaves the system bar, protected modes lock again, and any running protected mode stops.
- A chip never causes a transmit by itself (REQ-205). A chip holding a transmitting step says "Nothing is sent yet".
- Chip names are label text in brackets, printable ASCII, 20 characters at most, never part of a sentence.
- CH-01 lists chips seen (name, kind glyph, times seen, last seen). Matthew can clear it (REQ-161).

## 7. Confirm gate (REQ-159, 172, 256; SYS-02; tool-specs C-1 to C-6)

One press covers one action, shown on a prompt the MCU wrote from the frozen action descriptor and drew itself. It is **full screen below the system bar**, in a magenta frame with a white panel: a colour pair the non-secure theme may not use, so nothing else can look like it (ui-architecture 8.3). Free text from the companion, a chip, an app or Linux appears only in the boxed "Text from source" area.

```mermaid
stateDiagram-v2
    [*] --> Frozen: action requested, descriptor frozen
    Frozen --> Showing: prompt drawn by the MCU, non-secure strips refused
    Showing --> Armed: 400 ms shown, footer says wait until then
    Armed --> Running: Confirm pressed and released, at least 30 ms
    Armed --> Cancelled: Back pressed
    Armed --> TimedOut: 15 s without a press
    Showing --> Cancelled: Back pressed
    Running --> Done: action finished
    Running --> Stopped: Back (scripts stop within 100 ms)
    Done --> [*]
    Stopped --> [*]
    Cancelled --> [*]
    TimedOut --> [*]
```

| Step | Screen | Physical | Log |
|---|---|---|---|
| Showing | Prompt, countdown bar running, footer "wait" | Confirm ring off; one 120 ms vibration; `gate_prompt` earcon | no |
| Armed | Footer "[CONFIRM] go   [BACK] cancel" | Confirm ring breathes magenta (if fitted) | no |
| Running | Prompt closes; tool running screen; marker in the system bar | Activity LED on while emitting (REQ-256) | MCU log entry (C-5) |
| Cancelled, timed out | Redraw of the tool screen (`EVT_REDRAW_ALL`), one line "Cancelled. Nothing was done." only on a real cancel or timeout | Ring off | Entry: cancelled |
| Done | Result line, then tool screen | Activity LED off | Outcome added |

Rules (the prompt layout, 18 rows of 8 x 16, is in ui-architecture 8.2; `screen-visual-spec.md` 9.3 gives colours):

1. **One at a time.** A second request while a prompt is open is refused (`BUSY`) and changes nothing. After 6 prompts in a minute a 30 s cool-down screen shows (SYS-04, firmware [A]).
2. **Arming.** Presses in the first 400 ms are ignored (ui-architecture 8.3). I also propose that Confirm must be seen released after the prompt appears, so a press already under way cannot answer it; ui-architecture's "press then release of at least 30 ms" covers the same case if the release must follow the arming time. Firmware to confirm.
3. **Frozen set.** If the inputs change, the prompt is cancelled and redrawn from scratch, never edited in place.
4. **No companion pixels** while a prompt is open (ui-architecture 8.1). The fixed hint is the MCU's own: "Confirm only if it's right." This replaces the companion's `GATE_HINT` line; the Navi spec needs the matching change (ui-architecture decision 6).
5. **Fields.** Action, Target (name in brackets plus ID), Via, Data, Amount, From, Origin, Label, Outside content. `From` reads `You (buttons)`, `Companion`, `Chip [name]`, `App [name]`, `Linux or tether`, `USB host`. `Outside content` reads `no`, or `YES: tag, file, network or web`. Keyboard scripts add "modified by the companion" and the script hash.
6. **No default action.** There is no on-screen button to move to. Only the physical Confirm button answers; OK and the on-screen keyboard cannot.
7. `imported` and `unknown` items never reach a prompt: they are view-only and refused earlier (section 7.2).

### 7.1 Never covered

Nothing from the companion, a chip, a battery notice or an app can cover the prompt, the system bar or the marker. A critical battery event cancels the prompt first, then shows SYS-07 (section 9).

### 7.2 Refusal screens

When the MCU refuses, the tool screen shows a danger-coloured band and says what was decided, why, and what did or did not happen. The words come from the same source as the companion's `REFUSE_*` lines so they cannot disagree. A refusal of the prompt itself (`BUSY`, cool-down) is the MCU's one-line SYS-03 or SYS-04.

| Reason (event) | Band | Body | Last line |
|---|---|---|---|
| `VIEWONLY_ROLLING` | REFUSED | Reason: rolling code. This capture is view-only, in every build. | Nothing was sent. |
| `VIEWONLY_ENCRYPTED` | REFUSED | Reason: encrypted signal. View-only. | Nothing was sent. |
| `VIEWONLY_UNCLASSIFIED` | REFUSED | Reason: not known to be a fixed code. View-only. | Nothing was sent. |
| `LIMIT` | REFUSED | Reason: this channel is outside the limits for Canada. | Nothing was sent. |
| `OTA_OFF` | REFUSED | Reason: over-the-air use is off on this unit. | Nothing was sent. |
| `REGION` | REFUSED | Reason: region not set. | Nothing was sent. |
| `BARRED` | REFUSED | Reason: this action is not available on this device. | Nothing was done. |
| `PAYMENT_DETECTED` | CARD FOUND | A payment card was found. Nothing was kept. | Nothing was read. |

Each refusal has a "Rule" line in the note area with a plain label, never an internal code, and says it was logged on this device. Back closes. No refusal offers a way round itself.

## 8. Lab test mode (REQ-405, 420; Table 8.4a A8, A10; SYS-09, SET-11)

Continuous transmission on a set channel and power, for measurement. It starts only from the device's own controls by an owner action plus the confirm gate, times out after 10 minutes [A], logs every use, and is unreachable from the companion, apps, chips, Linux and the USB host. It is for a conducted output or a shielded chamber at an accredited lab, never over the air outside one. The device cannot tell where it is used; the screens say so and the record of use is the evidence (REQ-420).

```mermaid
flowchart TD
    I0{"Who asks for lab test mode?"}
    I0 -- "companion, app, chip, Linux or USB host" --> X1["MCU refuses. Refusal: BARRED, This action is not available on this device. Logged."]
    I0 -- "key chip alone" --> X2["Nothing: a key chip can only add a requirement (REQ-216)"]
    I0 -- "the owner, on the device" --> O1["Settings, Security, Lab test mode (SET-11)"]
    O1 --> O2["SYS-09 entry screen (MCU): names the mode and the conducted-only rule"]
    O2 --> O3["Hold OK for 3 s"]
    O3 --> O4["Choose channel and power from the lab list (TX table); no value outside it is offered"]
    O4 --> O5["SYS-02 Confirm prompt: channel, power, 10 min limit"]
    O5 -- "Back or 15 s" --> X4["Cancelled. Nothing was done."]
    O5 -- "Confirm" --> RUN["Running: lab banner in the system bar, marker on, activity LED on, screen stays on, countdown"]
    RUN -- "Back" --> END["Stopped, logged"]
    RUN -- "10 min" --> END
    RUN -- "critical battery or fault" --> END
```

- The running screen cannot be left for another tool. Back stops the transmission first.
- A refused request from any other initiator shows the standard BARRED screen and nothing else; it does not say how the mode could be reached.
- Hardware enforcement of "conducted only" (an antenna disconnect) is not a UI matter and stays with rf-engineer and firmware-engineer (REQ-420 note).
- Matthew can see the use log (date, channel, power, duration, how it ended) under Settings, Action log (SET-09).

## 9. Low battery and charging (REQ-171, 301, 303, 306, 307, 315, 316, 320)

State of charge comes from the fuel gauge (REQ-306, about 5 percent [A], not proved before bench validation). The companion's steps are 20, 10 and 5 percent; power-architecture's voltage thresholds (warn 3.5 V, save state 3.3 V, ship mode 3.2 V or 2 percent) are the hard limits. The two sets need reconciling (listed in the hand-off).

```mermaid
stateDiagram-v2
    [*] --> Normal
    Normal --> Low20: charge at or below 20
    Low20 --> Low10: charge at or below 10
    Low10 --> Low5: charge at or below 5
    Low5 --> Saving: save-state threshold (3.3 V)
    Saving --> Off: ship-mode threshold (3.2 V or 2 percent)
    Low20 --> Normal: charger in and above 20
    Normal --> Charging: charger in
    Low10 --> Charging: charger in
    Low5 --> Charging: charger in
    Charging --> Normal: unplugged
    Charging --> ChargePaused: cell too hot or too cold
    ChargePaused --> Charging: cell back in range
    Charging --> Full: charge done
    Full --> Normal: unplugged
    Off --> [*]
```

| Event | System bar (MCU) | Screen | Status LED | Sound, vibration | Companion |
|---|---|---|---|---|---|
| Charger plugged in | Cyan bolt beside the battery icon | Banner "Charging" for 3 s | Cyan, slow breathe | `chg_on`, one short vibration | `CHG_ON` |
| Charge done | Lime check on the icon | Banner "Charged" | Lime, solid 10 s, then off | `chg_done` | `CHG_DONE` |
| Charge paused (hot or cold) | Icon turns danger-coloured with "!" | Banner "Charging paused: cell too cold" or "too hot" | Amber, double blink every 4 s | `warn` | `CHG_PAUSED_*`: reports what the charger did; the companion has no part in the protection (REQ-316) |
| 20 percent | Icon and percent turn warn-coloured | Notice for 3 s, never over a prompt | none | `low_batt` once | `BATT_20` |
| 10 percent | same | Low battery screen (mock-up 5), dismissible with OK | Amber, single blink every 10 s | `low_batt`, vibration | `BATT_10` |
| 5 percent | Danger-coloured | Low battery screen stays up | Amber, blink every 5 s | `low_batt`, vibration | `BATT_5` |
| Critical | Icon empty | SYS-07 (MCU): "Shutting down to protect the battery" | Amber, steady | `crit` | `CRIT`; final record commit |
| Over-temperature on discharge | "!" glyph | Warning screen, TOO HOT | Amber | `warn` | `TEMP_WARN` |

Rules:

- Below 10 percent the radios stay asleep and the screen dims one step; the screen says so only if firmware does it (WP-020).
- If a prompt is open at a critical event, the prompt is cancelled with no action, any emitting tool is stopped, the activity LED goes off, and then SYS-07 shows. Nothing is sent half-way through a save.
- Charging never blocks a tool (REQ-303). A charging banner never covers a prompt.
- If the gauge is not ready after a fresh cell, the icon shows "?" and no percent; the companion does not guess.
- The status LED never shows red or magenta; those belong to the activity LED and the Confirm ring (`industrial-design.md` 7).

## 10. Traceability

| Flow | Requirements |
|---|---|
| Input model | REQ-252, 253, 076, 501 |
| First run | REQ-401, 400, 455, 462, 465, 168, 417; UC-13 |
| Three presses | REQ-258 |
| Chip insert | REQ-200 to 222; Table 8.4a A1 to A5, A7 |
| Confirm gate | REQ-159, 172, 256; tool-specs C-1 to C-6 |
| Refusals | REQ-084, 400, 402, 403, 417; `t1-scripted-navi.md` 5.2 |
| Lab test mode | REQ-405, 420, 216; Table 8.4a A8, A10 |
| Low battery and charging | REQ-171, 301, 303, 306, 307, 315, 316, 320 |
