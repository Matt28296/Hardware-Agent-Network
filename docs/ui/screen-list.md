# T1 screen list and navigation (WP-027)

- Owner: ui-engineer. Date: 2026-12-02. Version 0.1 (draft). Companion: `docs/ui/ui-architecture.md` (layers, input conventions, prompt layout, strings).
- Status: **proposal.** industrial-designer's WP-009 flows had not landed; this list comes from `docs/requirements.md` 1.0.1, `docs/security/tool-specs.md`, `docs/navi/t1-scripted-navi.md` and `docs/firmware/architecture.md`. Section 7 lists what to reconcile.
- All names are placeholders. Words such as COMPANION, CHIP and DEVICE stand for tokens that wait for WP-021's screen and Matthew's brand step (REQ-421). Tool names in tiles (Sub-GHz, NFC, 125 kHz, IR, iButton, GPIO) are factual technology names, not product names; the "USB script" tile name is a placeholder.
- Priority column: T1 priority of the requirements the screen serves (M Must, S Should, C Could); "proposal" marks a screen with no T1 requirement of its own.
- **Drawn by:** `MCU` = secure compositor, `NS` = LVGL in the non-secure world. Standard buttons are in architecture section 7.5; the Inputs column lists only what is specific to a screen. Every tool screen has a one-line status row (`OTA: off` while REQ-417 holds, `raw capture: off` by default, REQ-418) and a softkey row (16 px, F1) that no toast covers.

## 1. System screens (drawn by the MCU, always available)

| ID | Screen | Purpose | Inputs | REQ | Drawn by | Pri. |
|---|---|---|---|---|---|---|
| SYS-01 | System bar | Battery percent and charge state, SD present, USB mode, quiet mode, key chip present, lab banner, **tool-activity marker** | none (display only) | 255, 256, 306, 459 | MCU | M |
| SYS-02 | Confirm prompt | Show exactly what will happen, wait for the physical button (layout in architecture 8.2). Chip routines show "step n of m" | Confirm = go; Back = cancel; 15 s timeout | 158, 159, 172, 214, 252 | MCU | M |
| SYS-03 | Prompt refused or busy | One line naming the reason code when a request is refused or a prompt is already open | none; clears itself after 2 s | 172, 205 | MCU | M |
| SYS-04 | Rate-limit cool-down | "Too many confirm requests, wait 30 s", counted down on screen | Back dismisses early only after the time is up | 159 (firmware 6.1 [A]) | MCU | M |
| SYS-05 | Gate fault | The confirm line is stuck; the gate is disabled until a power cycle | none | 159, 252 | MCU | M |
| SYS-06 | Recovery | Button-combination recovery: instructions, source (USB or microSD), progress, result | Up and Down to choose source; Confirm is not used here | 501, 512 | MCU | M |
| SYS-07 | Shutdown | "Shutting down to protect the battery" at critical charge; power-off animation | none | 307, 320 | MCU | M |
| SYS-08 | Boot | Device name token, version line, reset cause when it was a watchdog or brown-out reset | none | 506, 508 | MCU | M |
| SYS-09 | Lab test mode entry and banner | Names the mode and its conducted-only rule; 3 s hold, then the gate; banner while it runs | Hold OK 3 s; Back leaves | 420 | MCU | M |
| SYS-10 | Stray confirm toast | "Nothing to confirm" for 1 s when Confirm is pressed outside a prompt (proposal) | none | 253 | MCU | proposal |

## 2. Home and companion

| ID | Screen | Purpose | Inputs | REQ | Drawn by | Pri. |
|---|---|---|---|---|---|---|
| HOME-01 | Home | The 3 x 3 tile grid (Sub-GHz, NFC, 125 kHz, iButton, IR, GPIO, USB script, Chips, Settings) with wrap-around, the animated companion region (120 x 120) and its speech box above the grid. Focus returns to the last tile used | D-pad moves focus; OK opens; OK long = companion menu; Power long = power menu | 164, 250, 258, 263 | NS | M |
| HOME-02 | Companion toast | Speech band (3 lines of 26 characters, 8 x 16) with a static mood icon on every non-Home screen; never over the system bar, softkeys or a prompt | none; any press dismisses and is delivered | 164, 212 | NS | M |
| CMP-01 | Companion menu | Status, Tips, Chips, Name and notes, Quiet, About (Navi spec 6.2). Opened from Home with a long press of OK (Up and Down wrap inside the grid) or from Settings | List | 164 | NS | M |
| CMP-02 | Status | Fixed template with real numbers: battery, charge state, tool runs, last tool, chips seen | Back | 161, 164 | NS | M |
| CMP-03 | Tips | One of about 40 fixed tips; Right shows the next | Left, Right | 164 | NS | proposal |
| CMP-04 | Name and notes | Edit companion name (16), owner name (16), tone (plain or warm), notes (120) with the on-screen keyboard | Keyboard (E1: Back deletes) | 168, 254 | NS | S |
| CMP-05 | About the companion | The Navi spec's fixed lines about being scripted | Back | 150 | NS | M |
| CMP-06 | Companion record | View, edit and erase the stored record (events, chips seen, progress); erase needs a UI confirmation dialog with focus on Cancel | List, OK | 161, 460 | NS | S |
| PWR-01 | Power menu | Power off, restart, screen off | List, OK | 263, 305 | NS | M |

## 3. First run (UC-13)

Shown at boot while the region is unset or the policy not accepted (REQ-401). Transmit stays locked until the end. Security steps use the MCU prompt (Table 8.4a A9).

| ID | Screen | Purpose | Inputs | REQ | Drawn by | Pri. |
|---|---|---|---|---|---|---|
| FR-01 | Welcome | Companion greeting; short explanation of the steps | OK next | 164, 401 | NS | M |
| FR-02 | Owner name | "What should I call you?" Skip allowed | Keyboard | 168, 254 | NS | S |
| FR-03 | Region | Canada (ISED) is the only entry (AS-02, REQ-400); changing it later is a gated security setting | OK; prompt follows | 400, 401, 462 | NS, then MCU prompt | M |
| FR-04 | Lawful-use policy | Scrollable policy text (receive rules, third-party radios, Canada-only use of transmit); accept only after the last page | Up, Down scroll; OK accept (prompt follows) | 401, 418, 419 | NS, then MCU prompt | M |
| FR-05 | Owner keys | Enrol the owner signing key; show its fingerprint | OK; prompt follows | 455, 462 | NS, then MCU prompt | M |
| FR-06 | Offline key backup | Make the offline backup (write to microSD or show for writing down: format is security-engineer's); the step is not skippable | OK | 465 | NS | M |
| FR-07 | Done | Transmit features unlock; companion line; go to Home | OK | 401 | NS | M |

## 4. Tools (one app per tool, REQ-504)

Each tool landing screen has tabs switched with Left and Right (the first tab is the most used function). Saved items carry an ownership label chosen at save time (tool-specs C-6): **mine** or **authorised test** plus a note up to 40 characters; the label is shown in every later prompt and an item with no label cannot be emulated, written or replayed.

### 4.1 Sub-GHz (tool-specs section 2; A2, A10, A11)

| ID | Screen | Purpose | Inputs | REQ | Pri. |
|---|---|---|---|---|---|
| SG-01 | Receive (landing, tab 1) | Signal strength over frequency, signal list, raw record when turned on (default off), decode of the fixed-code protocols | OK toggles raw capture (A11: free from the UI); Right next tab | 050, 418 | M |
| SG-02 | Analyser (tab 2) | Frequency of the strongest nearby signal, within 50 kHz [A] | | 052 | S |
| SG-03 | Captures (tab 3) | Saved captures with class (fixed-code, rolling, encrypted, unclassified) and origin | OK opens detail | 050, 084 | M |
| SG-04 | Capture detail | Class, origin, label, data. **Send** is shown only for class fixed-code with origin own-capture or owner-signed; otherwise a view-only note with the reason text | OK on Send raises SYS-02 | 051, 084, 172 | M |
| SG-05 | Save capture | Name and ownership label (mine or authorised test and note) | Keyboard | 080, 401 | M |
| SG-06 | Send result | Done or refused, with the reason text (limit, view-only, over-the-air off, region) | Back | 051, 400, 417 | M |

### 4.2 NFC 13.56 MHz (tool-specs section 3; A3, A4)

| ID | Screen | Purpose | Inputs | REQ | Pri. |
|---|---|---|---|---|---|
| NFC-01 | Read (landing) | Hold a card to the antenna; progress | Right next tab | 055, 417 | M |
| NFC-02 | Card detail | Type, UID, what was readable and what was not, origin. **Payment card found: the screen says only that a payment card was found**, nothing else, and keeps nothing | OK Save, Emulate, Write | 055, 403 | M |
| NFC-03 | Saved | Saved cards and tags | OK opens | 055, 080 | M |
| NFC-04 | Emulate | Choose a saved card; the MCU prompt follows; running screen while emulating (marker lit; Back stops) | OK raises SYS-02 | 056, 256 | M |
| NFC-05 | Write | Choose content and a blank; MCU prompt; result | OK raises SYS-02 | 057 | M |
| NFC-06 | Save card | Name and ownership label | Keyboard | 080, 401 | M |

### 4.3 125 kHz (tool-specs section 4)

| ID | Screen | Purpose | Inputs | REQ | Pri. |
|---|---|---|---|---|---|
| LF-01 | Read (landing) | Read EM4100 and H10301 tags | | 060, 417 | M |
| LF-02 | Saved and detail | List, ID, origin, label; Emulate and Write raise SYS-02 | OK | 060, 086 | M |
| LF-03 | Emulate and write | As NFC-04 and NFC-05 | | 060 | M |

### 4.4 Infrared (tool-specs section 5; A1: free from the UI)

| ID | Screen | Purpose | Inputs | REQ | Pri. |
|---|---|---|---|---|---|
| IR-01 | Remotes (landing, tab 1) | Saved remotes and their buttons; a direct press in the UI sends at once (no gate from the UI) | OK sends one code; no repeat-sweep | 063 | M |
| IR-02 | Learn (tab 2) | Point a remote at the receiver and press; name and save | Keyboard for the name | 063, 080 | M |
| IR-03 | Library (tab 3) | Universal-remote library by device type | | 065 | S |
| IR-04 | Send by chip or companion | The request arrives as SYS-02 because the initiator is not the UI | | 158, 172 | M |

### 4.5 iButton (tool-specs section 6; A3, A4)

| ID | Screen | Purpose | Inputs | REQ | Pri. |
|---|---|---|---|---|---|
| IB-01 | Read (landing) | Touch the key to the probe; family code and ID | | 067 | M |
| IB-02 | Saved and detail | List with label; Emulate and Write raise SYS-02; write names the blank type | OK | 067, 087 | M |

### 4.6 GPIO (tool-specs section 7; REQ-072 and A12: free from the UI)

| ID | Screen | Purpose | Inputs | REQ | Pri. |
|---|---|---|---|---|---|
| GP-01 | Pin monitor (landing, tab 1) | Each header pin's level, refreshed at least 10 Hz [A] | | 073 | M |
| GP-02 | USB-UART bridge (tab 2) | Pick baud rate and pins; bridge on. Needs a USB mode (SET-06) | Left, Right change baud | 073, 459 | M |
| GP-03 | I2C scanner (tab 3) | Scan the header bus and list addresses | OK scan | 073 | M |
| GP-04 | SPI flash | Detected chip ID and size, read, write, erase. **Write and erase ask for a typed confirmation** (a short word on the keyboard) | Keyboard | 073 | M |
| GP-05 | Power outputs | 3.3 V and 5 V, off by default; turning one on shows the pin and the voltage and lights the indicator. Needs the key chip when Matthew has required it | OK | 072, 216 | M |
| GP-06 | Logic capture | At least 4 channels at 1 MS/s, 256 ms deep | | 074 | S |

### 4.7 USB script (tool-specs section 8; A5)

| ID | Screen | Purpose | Inputs | REQ | Pri. |
|---|---|---|---|---|---|
| BU-01 | Scripts (landing) | Scripts on microSD; never run on connect | OK opens | 076, 078 | M |
| BU-02 | Script detail | Name, first lines, length, short hash, keyboard layout (US English and Canadian French, S), target computer label, estimated duration, flags "modified by the companion" and "outside content". Then SYS-02 | OK raises SYS-02 | 076, 077, 160 | M |
| BU-03 | Running | Progress; marker lit; **Back stops input within 100 ms** | Back | 076, 256 | M |

## 5. Chips

| ID | Screen | Purpose | Inputs | REQ | Pri. |
|---|---|---|---|---|---|
| CH-01 | Chip library (Home tile) | Chips seen, kind, name, validation state, times seen | OK opens detail | 212 | S |
| CH-02 | Chip detail | Kind, name (label style), what it holds, validation state, seen count | Back | 203, 212 | S |
| CH-03 | Chip in | The kind's screen opens (tool chip opens the tool with its preset); the companion reacts within 300 ms [A]. A chip never starts a gated step | none | 200, 203, 205 | M |
| CH-04 | Routine | Up to 16 steps from one insertion or tap; each gated step pauses and raises SYS-02 with "step n of m" | Back stops | 214 | M |
| CH-05 | Chip notices | Unknown or malformed (shown within 1 s); bad signature or unsigned (restricted mode, cosmetic and read-only); needs hardware (names the capability and the model that has it); forbidden change ignored | Back | 204, 207, 209, 210, 222 | M |
| CH-06 | Make a chip | Pick kind, content, name, ownership; hold a blank; SYS-02; result. The chip is signed with the owner key | Keyboard | 057, 206, 207 | M |
| CH-07 | Key chip status | Shows a key chip is present and which modes it unlocks | none | 216 | S |

## 6. Settings and system

| ID | Screen | Purpose | Inputs | REQ | Drawn by | Pri. |
|---|---|---|---|---|---|---|
| SET-01 | Settings root | Display, Sound, Region and policy, Security, USB mode, Companion, Data, Updates, Action log, About | List | 263 | NS | M |
| SET-02 | Display | Brightness (5 steps), dim timeout, screen-off timeout | Left, Right change | 263 | NS | M |
| SET-03 | Sound and feedback | Sound on or quiet, vibration, LED; warnings keep vibration and LED in quiet mode | Left, Right | 255, 263 | NS | M |
| SET-04 | Region and policy | Shows the region and the policy text again; changing the region is a security setting and raises SYS-02 | OK | 400, 401, 462 | NS, then MCU | M |
| SET-05 | Security | Owner key fingerprints, repeat the offline backup, PIN (S), key chip requirement (S), debug unlock; every change raises SYS-02 (A9) | OK | 216, 454, 455, 462, 465 | NS, then MCU | M |
| SET-06 | USB mode | Charging only until Matthew picks a mode: charge only, serial (log and bridge), storage, keyboard (USB script), tether (EVT) | OK | 459, 514, 557 | NS | M |
| SET-07 | Data | microSD status, export and encrypted backup by data class (S), erase the companion record, factory reset (states what it erases and that boot keys stay; raises SYS-02) | OK | 080, 460, 510 | NS, then MCU | M |
| SET-08 | Updates | Install an update from microSD or USB; shows signature check, progress, result; power loss leaves the device bootable | OK | 455, 500, 502, 503 | NS | M |
| SET-09 | Action log | The MCU's gated-action log: time, tool, target, initiator, outcome; export by USB. T1 has no REQ-163 (Navi log), so this viewer is a proposal under REQ-051 and tool-specs C-5 | Up, Down | 051, 557 | NS | proposal |
| SET-10 | About | MCU firmware, boot stage, TX table and companion pack versions; open-source notices | Back | 508, 411 | NS | M |
| SET-11 | Lab test mode | A deep entry in Security that opens SYS-09 | | 420 | NS, then MCU | M |

## 7. Navigation

### 7.1 Whole device

```mermaid
flowchart TD
  BOOT["SYS-08 Boot"] -->|region unset or policy not accepted| FR["First run FR-01 to FR-07"]
  BOOT -->|ready| HOME["HOME-01 Home"]
  FR --> HOME
  HOME -->|tile| SG["Sub-GHz SG-01"]
  HOME -->|tile| NFC["NFC NFC-01"]
  HOME -->|tile| LF["125 kHz LF-01"]
  HOME -->|tile| IB["iButton IB-01"]
  HOME -->|tile| IR["IR IR-01"]
  HOME -->|tile| GP["GPIO GP-01"]
  HOME -->|tile| BU["USB script BU-01"]
  HOME -->|tile| CH["Chips CH-01"]
  HOME -->|tile| SET["Settings SET-01"]
  HOME -->|OK long| CMP["Companion menu CMP-01"]
  HOME -->|Power long| PWR["PWR-01 Power menu"]
  SG & NFC & LF & IB & IR & GP & BU & CH & SET -->|Back| HOME
  SG & NFC & LF & IB & IR & GP & BU & CH & SET -->|Back long| HOME
  ANY["Any screen"] -. "gated action, chip routine step" .-> PROMPT["SYS-02 Confirm prompt (MCU)"]
  PROMPT -. "close, then redraw" .-> ANY
  ANY -. "chip tapped" .-> CHIN["CH-03 Chip in, opens the kind's screen"]
  ANY -. "critical battery" .-> SHUT["SYS-07 Shutdown"]
```

### 7.2 A tool with a gated action (pattern for Sub-GHz, NFC, 125 kHz, iButton, USB script)

```mermaid
flowchart LR
  L["Landing tab: read or list"] --> S["Saved list"]
  L -->|"save"| SV["Save: name and ownership label"]
  SV --> S
  S --> D["Detail: class, origin, label"]
  D -->|"Send, Emulate, Write, Run"| P["SYS-02 prompt (MCU)"]
  D -->|"view-only or no label"| N["Reason text, no action"]
  P -->|"Confirm"| R["Running screen, marker lit, Back stops"]
  P -->|"Back, timeout, refused"| D
  R --> RES["Result: done or reason text"]
  RES --> D
```

### 7.3 First run

```mermaid
flowchart LR
  A["FR-01 Welcome"] --> B["FR-02 Owner name (skip)"] --> C["FR-03 Region"] --> D["FR-04 Policy"] --> E["FR-05 Owner keys"] --> F["FR-06 Offline backup"] --> G["FR-07 Done"]
  C -. prompt .-> C
  D -. prompt .-> D
  E -. prompt .-> E
```

### 7.4 Three presses (REQ-258, Should)

`software/ui/tools/nav_check.py` models the 3 x 3 home grid. Each D-pad move is one press and OK is one press.

| Grid | Worst case from any focus | Worst case from the centre |
|---|---|---|
| No wrap-around | 5 presses | 3 |
| **With wrap-around (proposed)** | **3 presses** | 3 |

So every tool's landing screen opens in 3 presses or fewer from Home, whichever tile has focus. The second tab of a tool is one more press (Right). Deeper actions (for example one saved IR button) are two or three more; a chip reaches the same place in one tap, which is the REQ's other route. This reads "tool" as "a tool's landing screen" (DECISIONS NEEDED 3 in the architecture file).

## 8. To reconcile with WP-009 (industrial-designer)

1. Home layout (companion above the grid) and the tile order and icons.
2. Button legends and the system bar's contents.
3. Palette and icon style (placeholder: lime accent on graphite, `software/ui/tools/palette.py`).
4. Whether the companion appears on tool screens beyond the toast band.
5. The tool and screen names, once WP-021 has screened them.

## 9. Mock-ups

`docs/ui/mockups/home.png` (Home with the 120 x 120 companion placeholder, speech box and tile grid) and `docs/ui/mockups/confirm-prompt.png` (an IR send prompt) are drawn at 3x by `software/ui/tools/mockup.py`. They check that every string fits its 8 x 16 cell row. The typeface in them is a stand-in (DejaVu Sans Mono) and the companion box is a placeholder; neither is the product art.
