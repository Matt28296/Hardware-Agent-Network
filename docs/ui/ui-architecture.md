# T1 UI architecture (WP-027)

- Owner: ui-engineer. Requested by: chief-architect. Date: 2026-12-02. Phase 2 (Architecture). Version 0.1 (draft).
- Status: **proposal for the architecture gate, not a baseline.** No code beyond the arithmetic and mock-up scripts. Nothing is bought (REQ-404).
- Companions: `docs/ui/screen-list.md` (screens and navigation); `software/ui/tools/ui_budget.py` (every number in sections 5 to 8 and 10; `python3 -I`, exits non-zero if a check fails); `software/ui/tools/nav_check.py` (REQ-258); `software/ui/tools/palette.py`; `software/ui/tools/mockup.py` (draws `docs/ui/mockups/*.png`).
- Inputs read: `docs/requirements.md` 1.0.1 (REQ-250 to 264, 159, 172, 401, 421, Table 8.4a); `docs/hardware/part-selection-t1.md`; `docs/interfaces/t1-buses.md`; `docs/navi/t1-scripted-navi.md` (D1 to D11); `docs/security/tool-specs.md` (C-2, C-3, C-6, per-tool UI flows); `docs/firmware/architecture.md` (WP-020, landed; used throughout); `docs/hardware/power-budget.md`, `power-architecture.md`, `block-diagram.md`.
- **Not available:** industrial-designer's WP-009 flows and visual spec had not landed (`design/` holds only the lead's concept renders). The screen list is built from requirements, tool specs and the Navi spec, and section 15 lists what to reconcile when WP-009 arrives.
- Labels: **(V)** = read from a source opened during this task, with its location. **ASSUMPTION** = anything else. **[A]** = a number that is a proposal, not a measurement. Names for the product, the companion and chips are placeholders (section 9, REQ-421).

## 1. Summary of decisions

| # | Decision | Reason in one line |
|---|---|---|
| U1 | **LVGL 9.x in partial-render mode** for everything the non-secure world draws; **a tiny custom renderer** (text, rectangles, 4 bpp icons) inside the secure compositor for the MCU-owned layers. Proposed ADR-UI-01 | Open licence (REQ-511), widget and text-entry code we do not write, runs on a host for the simulator; TouchGFX is ruled out by its licence (section 3) |
| U2 | **No full framebuffer.** Two 240 x 16 RGB565 strips (15 KB) in the non-secure world, dirty rectangles, strips handed to the secure compositor, which sends them to the panel by DMA on SPI1 | Navi spec D2 and firmware decision 6; the MCU-owned layers must be drawn last |
| U3 | **SPI1 clock at most 15 MHz** (ST7789V write cycle 66 ns, datasheet v1.3 Table 6 p44 (V)); bring-up at 10 MHz | The panel, not the MCU (50 MHz, DS13086 Table 146 (V)), sets the limit. This answers Navi D9 |
| U4 | The companion runs at **20 fps inside a region of at most about 28,000 dirty pixels per frame at 15 MHz (18,700 at 10 MHz)**. A full-screen frame takes 82 ms at 15 MHz (12.1 fps), so **nothing animates full screen** | Section 6 |
| U5 | **Input:** the secure world debounces and timestamps, the UI task is the top non-secure priority, and no single draw step exceeds 21 ms at 15 MHz (31 ms at 10 MHz). Worst-case response is 35 ms (48 ms at 10 MHz) against the 50 ms firmware budget and REQ-253's 100 ms | Section 7 |
| U6 | **MCU-owned layers:** the system bar (top 16 px, holds the tool-activity marker) and a **full-screen modal confirm prompt**. While a prompt is open the compositor refuses every non-secure strip | Section 8; REQ-159, 256, 419 |
| U7 | Three **original pixel fonts** (6 x 12, 8 x 16, 12 x 24); the secure image holds its own 6 x 12 and 8 x 16 | No third-party font licence to track |
| U8 | **String tables with stable IDs and term tokens.** No product-facing name appears in a string until WP-021 and the brand step; a release build fails while any token is unscreened | REQ-421 |
| U9 | UI asks: **non-secure flash 224 KB, secure flash 12 KB, non-secure RAM 67.5 KB, secure RAM 7.5 KB** (the 15 KB of strips is already in firmware 11.2) | Section 10 |
| U10 | **Home is a 3 x 3 tile grid with wrap-around**, so every tool opens in 3 presses or fewer from any focus (REQ-258) | `nav_check.py`: 3 with wrap-around, 5 without |
| U11 | A **host simulator** runs the same toolkit and the same compositor logic and dumps PNG screenshots | Section 12 |

## 2. Facts used

| Fact | Value | Source |
|---|---|---|
| Panel | Orient AFR240320A0-2.0INTM, 240 x 320, ST7789V, 4-wire SPI on SPI1, active area 30.60 x 40.80 mm | `docs/hardware/part-selection-t1.md` section 6 |
| Pixel pitch | 0.1275 mm (199 ppi): my arithmetic, `ui_budget.py` section 1 | |
| Backlight | 4 white LEDs, IF 60 mA min, 80 mA typ, VF 3.2 V typ, luminance 430 min and 480 typ cd/m2, "constant current driving suggested"; VCI 2.4 to 3.6 V; typical IDD 9 mA | Orient datasheet Rev V1.0, Sections 6.2 and 6.3 pp13-14 (V), via https://cdn.eicom.ru/media/PDF/8048942.pdf |
| **Serial write timing** | **TSCYCW 66 ns min** (15.15 MHz), TSHW and TSLW 15 ns min, 4-line SPI | ST7789V datasheet v1.3, Section 7.4.3 Table 6 p44 (V), https://dl.espressif.com/dl/schematics/LCD_ST7789.pdf. The Orient module datasheet gives its serial timing only as diagrams (pp18-19), so that the module matches the controller datasheet is an ASSUMPTION |
| MCU SPI limit | Master fSCK 80 MHz (50 MHz on PA5, PA9, PC10, PB3, PB13) at 2.7 to 3.6 V | STM32U585 DS13086 Rev 2 Table 146 p288 (V), https://www.mouser.com/pdfDocs/stm32u585ai.pdf |
| DMA | "16- and 4-channel DMA controllers, functional in Stop mode" | same datasheet, Features p1 (V). Which controller serves SPI1 is not read: ASSUMPTION (GPDMA) |
| LVGL needs | Flash above 64 kB minimum and above 180 kB recommended; heap above 2 KB minimum and above 48 KB recommended (many widgets); stack above 2 kB minimum and above 8 kB recommended; draw buffer at least one row, recommended more than 10 rows | LVGL requirements page (V), https://lvgl.io/docs/open/introduction/requirements.mdx |
| TouchGFX licence | ST Software Licence SLA0048: use limited to ST devices (Clause 4); no use "in any manner that would subject the SOFTWARE PACKAGE to any Open Source Terms", defined to include GPL, Apache, BSD and MIT (Clause 5); source for the framework not stated | https://www.st.com/resource/en/additional_license_terms/additional-license-terms-x-cube-touchgfx.html (V, read through WebFetch, which summarises) |
| Firmware split | Secure enforcement core owns SPI1, the confirm GPIO and the display top layers; non-secure Zephyr runs the UI; UI sends strips; display strips 2 x 240 x 16 RGB565 = 15.4 KB; non-secure image 672 KB, secure 192 KB; 328 KB RAM free; input to redraw budget 50 ms | `docs/firmware/architecture.md` sections 3, 5, 11, 13 (V) |
| Not read | LVGL licence file (MIT is ASSUMPTION, from memory); LVGL 9 indexed-colour image and DMA-flush details (ASSUMPTION); Zephyr's LVGL integration (ASSUMPTION); RM0456 (SPI kernel clock choices, GPDMA byte exchange: ASSUMPTION); ST7789V SLPOUT wait (120 ms from memory; Section 9.1.12 p184 was not in the extract) and FRCTRL2 (Section 9.2.16 p284, not in the extract). WebFetch of https://docs.lvgl.io/master/intro/introduction.html was refused; not retried | |

## 3. Toolkit choice

### 3.1 Comparison

| | **A. LVGL 9.x (proposed, non-secure world)** | B. Custom renderer for everything | C. TouchGFX | D. Commercial MCU GUI (Embedded Wizard, Qt for MCUs) |
|---|---|---|---|---|
| Licence | MIT (ASSUMPTION: licence file not opened; compliance-engineer records it in WP-021's register) | Ours | ST SLA0048: **ST devices only, and no combination with MIT, BSD, Apache or GPL code (Cl. 4, 5) (V)** | Paid or restricted (not opened) |
| Fit with REQ-511 (open-source release) and O-6 (GPL-3.0 questions) | Good | Good | **Poor**: Clause 5 conflicts with an open repository and a Zephyr base | Poor or unknown |
| Hardware lock-in | None | None | ST only | Vendor-defined |
| Footprint | Flash above 64 kB minimum, above 180 kB recommended; heap above 48 KB recommended (V). Plan 120 KB flash trimmed, 48 KB heap [A] | Smallest: 20 to 40 KB [A] | Small | Small to medium |
| Partial rendering into small strips | Yes, partial mode; draw buffer above 10 rows recommended (V); our strips are 16 rows | We write it | Yes | Yes |
| Widgets, focus handling, keyboard, lists, scrolling | Included (D-pad focus groups, text area, keyboard widget) | We write all of it: 4 to 8 weeks [A] for a first-time builder | Included | Included |
| Host simulator | Yes (the same C code on SDL or a plain framebuffer) | Yes, we write it | Yes (designer tool) | Yes |
| Split with a secure compositor | The toolkit stays non-secure; its flush callback calls one veneer | Same | Needs ST HAL and ST display drivers | Unknown |
| Verdict | **Use** | **Use only for the MCU-owned layers** (about 12 KB of code and fonts), because they must be small enough to audit and must not share a toolkit with apps | Rejected | Not evaluated: cost and licence unknown, and C is not better than A on REQ-511 |

### 3.2 Proposed ADR-UI-01 (for the architect to file under `docs/decisions/`)

```
# ADR-UI-01: T1 UI toolkit is LVGL 9.x (non-secure world) plus a custom renderer for the MCU-owned layers
- Status: Proposed. Date: 2026-12-02. Decider: chief-architect, with Matthew's approval at the gate.
- Trigger: WP-027. Hard to reverse because every screen, string table and asset format follows from it.
Context: T1 has a 240 x 320 panel on SPI, no full framebuffer (Navi D2), a secure/non-secure split (firmware decision 2), and an open-source release (REQ-511).
Options: A LVGL; B all custom; C TouchGFX; D commercial. See ui-architecture.md section 3.1.
Decision: A for everything non-secure. B only for the secure compositor's system bar, confirm prompt, fault, recovery and lab screens.
Consequences: Phase 3 spike measures flash, RAM, 20 fps of a 120 x 120 region and input latency with LVGL in Zephyr non-secure (pass criteria in section 12); LVGL version is pinned (REQ-507); the licence is recorded in WP-021; if the spike fails, fallback is B for all screens, which costs weeks, not the architecture, because the strip interface and the string and asset pipeline do not change.
Sources: ui-architecture.md sections 2 and 3.
```

## 4. Layers and who owns them

```mermaid
flowchart TB
  subgraph NS["Non-secure world (Zephyr): LVGL, apps, companion player"]
    SCR["Screens and widgets (L1)"]
    TOAST["Companion speech toast (L2)"]
    COMP["Companion view: parts player, 20 fps while animating"]
    FLUSH["flush_cb: one 240 x 16 strip at a time"]
    SCR --> FLUSH
    TOAST --> FLUSH
    COMP --> FLUSH
  end
  subgraph S["Secure world: display_comp (L3, drawn last)"]
    CLIP["Clip against reserved rectangles; refuse all strips while a prompt is open"]
    BAR["System bar and tool-activity marker"]
    PROMPT["Confirm prompt, fault, rate-limit, recovery, lab and shutdown screens"]
    DMA["GPDMA to SPI1 (secure peripheral)"]
  end
  FLUSH -- "veneer ui_display_submit(area, pixels)" --> CLIP --> DMA
  BAR --> DMA
  PROMPT --> DMA
  DMA --> LCD["ST7789V panel"]
  GATE["gate_svc state"] --> PROMPT
  IND["TX indicator readback, gauge, charger, SD, USB state"] --> BAR
```

| Layer | Owner | Content | Rule |
|---|---|---|---|
| L3 | secure `display_comp` | System bar rows 0 to 15 (battery and charge state, SD present, USB mode, quiet mode, key chip present, lab banner; **the tool-activity marker in the right-hand 40 x 16 px**); confirm prompt; gate fault and rate-limit screens; recovery, shutdown and boot screens | Non-secure strips are **clipped away** from the bar; while a prompt is open they are **refused** with `E_PROMPT_OPEN`. Drawn from secure state only |
| L2 | non-secure | Companion speech toast, notices | Never drawn over the bar; Navi spec 3.3 already keeps it clear of the battery icon and softkeys |
| L1 | non-secure | Screens (rows 16 to 319) | Widgets and tool apps |
| L0 | non-secure | Background fill | |

Why the whole bar is MCU-drawn: every item in it is already known to the secure world (gauge and charger on I2C1, TX indicator readback, SD detect, USB mode, key chip), so no non-secure message can make it lie, and REQ-256 allows "a screen marker that apps cannot cover" as the indicator. The hardware LED stays the primary indicator (block diagram: TX-active OR gate with readback); the screen marker adds a second one at no security cost. Marker states: idle = hollow dot; active = filled red with "TX" (placeholder glyph), set before the emission starts (firmware 12 rule: set the flag, read back, abort if not lit).

## 5. Rendering strategy

### 5.1 Pipeline

1. A 20 Hz toolkit tick runs only while something animates; otherwise the UI task sleeps until the next event or timer (nothing is drawn for a still image: the panel keeps its own picture, assumed from the Navi spec 9.3 and firmware 11.3, not tested).
2. LVGL invalidates dirty rectangles and renders them into strip buffer A while the secure compositor sends strip B (double buffering: CPU render and DMA overlap).
3. `flush_cb` calls `ui_display_submit(area, pixels)`. The secure veneer checks that the pointer range lies in non-secure RAM (cmse range check, firmware's job), clips against the reserved rectangles, sets the window (CASET, RASET, RAMWR) and starts a DMA transfer to SPI1.
4. RGB565 goes out most-significant byte first. Either render pre-swapped or let the DMA exchange bytes (ASSUMPTION: GPDMA byte exchange and SPI 16-bit frames; RM0456 not opened).
5. Strip size: 240 x 16 = 7,680 B each (15,360 B for two). LVGL recommends more than 10 rows (V); 16 rows keeps a strip transfer at 4.1 ms at 15 MHz, so input can interleave between strips.

### 5.2 Rules

- R-RND-1: the sum of dirty pixels in one 50 ms frame stays at or below 28,000 at 15 MHz and 18,700 at 10 MHz (60% duty, section 6). The companion region is at most 120 x 120 (Navi spec 9.3), plus the speech toast when it changes.
- R-RND-2: a screen change is invalidated in chunks of at most 80 rows (240 x 80 = 19,200 px, 20.6 ms at 15 MHz). Between chunks the UI task reads input (section 7).
- R-RND-3: no full-screen animation, scroll effect or fade. List scrolling moves by whole rows with a redraw of the list area only (about 240 x 240).
- R-RND-4: tool screens that stream data (spectrum, logic monitor) update their plot at 10 fps or less [A]: a 240 x 120 plot at 10 fps is 4.6 Mbit/s.
- R-RND-5: while the panel is in Asleep, nothing is drawn (REQ-250).

### 5.3 Tearing (risk, to be bench-tested)

At a 60 Hz scan [A: ST7789V default; FRCTRL2 not read] the panel reads a row every 52.1 us; writing 120 px at 15 MHz takes 128.0 us per row, 2.5 times slower. A scan that outruns the write can show a seam. The quiet window between the scan leaving row 140 and reaching row 20 again is 10.4 ms; a full 120 x 120 write needs 15.6 ms, so **timing alone cannot avoid a seam for a full-region update at 60 Hz**. Small parts fit (eyes 0.71 ms; a 96 x 100 body bob takes 10.4 ms against 10.4 ms: marginal). Mitigations, in order: (1) animate by part so most frames dirty a small rectangle (Navi spec 7.3 already does); (2) wire the optional TE line (already in the pin budget) and start writes on its edge; (3) lower the panel's own frame rate (30 Hz would give a 20.8 ms window; FRCTRL2 and flicker not checked); (4) smaller companion region. Test on the first bench panel before the region size is frozen.

## 6. Frame rate and SPI bandwidth

`python3 -I software/ui/tools/ui_budget.py`, sections 2 to 4. Each window costs 11 command bytes (CASET, RASET, RAMWR) and 20 us of setup [A].

| Region | Pixels | ms at 10 MHz | ms at 15 MHz | ms at 20 MHz (out of spec) | ms at 40 MHz (out of spec) | Max fps at 15 MHz |
|---|---|---|---|---|---|---|
| eyes 40 x 16 | 640 | 1.05 | 0.71 | 0.54 | 0.28 | 1,411 |
| mouth 24 x 12 | 288 | 0.49 | 0.33 | 0.25 | 0.14 | 3,002 |
| body bob 96 x 100 | 9,600 | 15.56 | 10.42 | 7.85 | 4.00 | 96.0 |
| **companion 120 x 120** | 14,400 | **23.27** | **15.57** | 11.72 | 5.94 | 64.2 |
| 160 x 160 | 25,600 | 41.25 | 27.57 | 20.72 | 10.46 | 36.3 |
| 240 x 120 plot | 28,800 | 46.31 | 30.93 | 23.24 | 11.70 | 32.3 |
| **full 240 x 320** | 76,800 | 123.46 | **82.44** | 61.93 | 31.16 | **12.1** |

What the numbers say:

- **Clock.** The ST7789V needs at least 66 ns per bit (15.15 MHz). From a 160 MHz SPI kernel clock the prescalers give 80, 40, 20, 10 and 5 MHz, so only 10 MHz is in spec; **15 MHz needs a 60 MHz kernel clock** (66.7 ns, 0.7 ns of margin) [A: kernel clock sources not read]. Running at 20 MHz or more is out of the controller's written spec, even though such panels often work; it cannot be the baseline. Pulse widths allow 15 MHz (33 ns half period against 15 ns minimum).
- **Companion.** 120 x 120 at 20 fps is 4.61 Mbit/s (Navi spec 9.3: 4.6, reproduced). It takes 15.6 ms of every 50 ms frame at 15 MHz (31%) and 23.3 ms at 10 MHz (47%). So **REQ-250 holds at both clocks** for the region the Navi spec asks for.
- **Full screen.** 24.6 Mbit/s at 20 fps (reproduced). At the spec clock a full frame takes 82.4 ms (12.1 fps) at 15 MHz and 123.5 ms (8.1 fps) at 10 MHz. **20 fps full-screen is impossible within the panel's specification**; this settles Navi D2 and D9 and part-selection 2.5's "SPI1 at or above 24.6 MHz" open point (it would be out of spec). If Matthew ever wants full-screen animation, the route is an 8-bit parallel interface (the panel's IM pins allow it; the pin budget has 17 spare, a bus needs about 11): ASSUMPTION, not designed, electrical-lead's decision.
- **Dirty-pixel budget.** At 60% duty (leaves 40% of every frame for input redraws, the marker and a retry): about 28,080 px at 15 MHz (167 x 167) and 18,706 px at 10 MHz (136 x 136). The 120 x 120 region and the 96 x 100 body plus eyes and mouth both fit at 10 MHz.
- **Prompt.** A full prompt (240 x 304) draws in 78.8 ms at 15 MHz and 117.8 ms at 10 MHz, inside the 400 ms arming delay (firmware 6.1). The system bar redraws in 4.15 ms; the countdown digits in 0.87 ms.
- **CPU.** A full 120 x 120 frame blit is 2.70 ms at 64 MHz (12 cycles per pixel [A]), 5.4% of a frame. Rendering is not the limit; the bus is.

## 7. Input and the 100 ms rule

### 7.1 Path

```mermaid
sequenceDiagram
  participant B as Button (EXTI)
  participant SW as Secure input service
  participant Q as Event queue
  participant UI as UI task (top NS priority)
  participant C as Secure compositor
  B->>SW: edge
  SW->>SW: debounce 5 ms [A], timestamp
  SW->>Q: BUTTON(id, press or release, t)
  Q->>UI: wake
  UI->>UI: long-press and repeat logic, focus change, render focus area
  UI->>C: ui_display_submit(focus strip)
  C->>C: DMA to panel
  Note over B,C: Confirm never goes to the queue as input. Only the secure gate reads it.
```

### 7.2 Budget (`ui_budget.py` section 6)

| Step | 15 MHz | 10 MHz |
|---|---|---|
| Debounce, ISR to queue to task wake, toolkit event and layout | 9.0 ms | 9.0 ms |
| Render a 160 x 24 focus area (CPU) | 1.5 ms | 1.5 ms |
| Flush it | 4.15 ms | 6.2 ms |
| **Sum with nothing in flight** | **14.65 ms** | **16.70 ms** |
| + a 120 x 120 companion frame in flight | 30.2 ms | 40.0 ms |
| + one 80-row screen-change chunk in flight | **35.3 ms** | **47.6 ms** |
| + an unchunked full-screen redraw in flight (rejected) | 97.1 ms | 140.2 ms |

Both chunked cases are under the firmware's 50 ms budget (`docs/firmware/architecture.md` section 13, REQ-253 row) with the display running. The unchunked case would not be, hence R-RND-2.

### 7.3 Rules

- R-IN-1: UI task above every app task (firmware 13).
- R-IN-2: no run-to-completion step in the UI task over 30 ms [A]; LVGL timer handlers that could exceed it are split.
- R-IN-3: the event queue holds 16 events; on overflow the oldest repeat events are dropped, never presses or releases of Back or Power.
- R-IN-4: **wake press is consumed.** The first press from Dim or Asleep only wakes; it is not delivered as input (prevents an accidental select).
- R-IN-5: Back stops a running tool within 100 ms; the secure side does that itself (REQ-076, firmware 13); the UI only mirrors the state.

### 7.4 The cold-wake case (REQ-253 needs a decision)

Power-architecture gates the panel's rail off in standby (LCD_EN off, "display and SD gated off"), so a press in Asleep starts from a dead panel. The sum in `ui_budget.py` section 6: debounce 5 ms, rail and reset about 10 ms [A], **SLPOUT wait 120 ms (from memory; not verified)**, init 2 ms, first full frame 82.4 ms = **219 ms to the first picture**. REQ-253 says "a visible response within 100 ms". Proposal, for the architect to accept or reject (DECISIONS NEEDED 2): in Asleep the **RGB status LED** is the 100 ms response (secure power service, within 50 ms [A]); the screen follows within 300 ms [A]; in Active and Dim the screen answers within 50 ms. Keeping the rail on and the controller in SLPIN does not help (the 120 ms wait applies to leaving sleep too) and costs standby current (power-budget line 80 assumes 20 uA for the panel asleep, against a 116 uA standby total).

### 7.5 Button conventions

| Button | Short press | Long press (600 ms [A]) | Hold | Notes |
|---|---|---|---|---|
| Up, Down | Move focus or value | none | Repeat after 400 ms, then every 100 ms [A] | Lists wrap at the ends |
| Left, Right | Move focus; switch tab or page in a tabbed tool; change a value | none | Repeat as above | |
| OK (D-pad centre) | **Select** | Options menu of the focused item where one exists, else same as select | none | Never starts a gated action by itself: those raise the MCU prompt |
| Back | **Cancel or go up one level**; stops a running tool | **Home** (stops a running tool first) | none | Exception E1: in text entry Back deletes a character, and on an empty field it cancels; long Back cancels at once |
| Power | Screen off, or wake | Power menu at 2 s [A] (power off, restart, screen off) | | Ship-mode wake is hardware (QON, power-architecture) |
| Confirm | Only meaningful inside a prompt, read only by the MCU | | | A stray press outside a prompt shows "Nothing to confirm" for 1 s from the secure compositor in the system bar (proposed, DECISIONS NEEDED 4) so that every button gives a visible response (REQ-253). It reveals nothing and grants nothing |

- Consistency rules: select is always OK; cancel is always Back; destructive choices are never the default focus; a confirmation dialog in the UI (not the MCU gate) puts focus on "Cancel".
- Text entry (REQ-254): a 10-column on-screen keyboard (24 x 24 px keys, three rows plus an action row), pages abc, ABC, 123 and symbols; D-pad moves, OK types, Back deletes (E1), a Done key accepts. Field limits: names 16, notes 120 (Navi spec 6.2), item names 20, ownership note 40 [A]. Printable ASCII only on T1.
- A toast never takes input; a press both dismisses it and is delivered normally (the Navi spec says any button dismisses it).
- No touch on T1.

## 8. The MCU-owned confirm prompt

### 8.1 Model

The MCU writes the prompt from the frozen action descriptor (REQ-159; tool-specs C-2, C-3; firmware 6.1). The secure compositor draws it with its own renderer and fonts, **full screen below the system bar**, with a 4 px frame in a colour the non-secure theme may not use. The non-secure world gets `EVT_PROMPT_OPEN`, stops drawing (strips are refused), and on close gets `EVT_PROMPT_CLOSED(result, reason)` and `EVT_REDRAW_ALL`, then redraws in 80-row chunks. The companion shows nothing while a prompt is open: the Navi spec P1 rule ("no ambient motion over the prompt") is met by having no companion pixels at all.

```mermaid
sequenceDiagram
  participant A as Caller (UI, app, companion, chip, link)
  participant P as policy_execute (secure)
  participant G as gate_svc
  participant D as display_comp
  participant U as UI task (non-secure)
  A->>P: action descriptor (initiator stamped by the veneer)
  P->>G: Gate: freeze descriptor, hash
  G->>D: draw prompt from frozen fields
  D-->>U: EVT_PROMPT_OPEN (strips now refused)
  Note over G: 400 ms arming, then wait up to 15 s
  alt press then release (at least 30 ms)
    G->>P: token, run
  else Back, timeout, link lost, fault
    G->>P: cancelled, reason code
  end
  G->>D: close
  D-->>U: EVT_PROMPT_CLOSED(result, reason), EVT_REDRAW_ALL
```

### 8.2 Layout (`docs/ui/mockups/confirm-prompt.png`; 29 columns of 8 x 16 px inside the frame)

| Row | Field (label, value) | Source and REQ |
|---|---|---|
| 0 | Header band: "CONFIRM ACTION", seconds left right-aligned (step "n of m" for chip routines) | REQ-159 (15 s), REQ-214 |
| 1 | Action: verb and tool | REQ-158, 159 |
| 2 | Target: saved item name (20 characters, middle ellipsis) and its ID | REQ-159; tool-specs C-3 |
| 3 | Via: band or interface | REQ-159 |
| 4 to 5 | Data: payload summary (two rows of 21 characters) | REQ-159 |
| 6 | Amount: count or duration | REQ-159 |
| 7 | From: initiator and its label (UI, companion, chip, app name, Linux link) | C-3 |
| 8 | Origin: own capture, owner-signed, imported, unknown | C-3; REQ-051, 084 |
| 9 | Label: mine, or authorised test with its note | C-6; REQ-401 |
| 10 | Outside content: no, or "YES: tag, file, network or web" | C-3; REQ-160 |
| 11 to 14 | Boxed area "Text from SOURCE:" with up to 3 rows of 29 characters of outside text, ASCII only, source named, never in the fields above | C-2 |
| 15 | Fixed hint: "Confirm only if it's right." | secure string |
| 16 | Arming and countdown bar | firmware 6.1 |
| 17 | Footer: "[CONFIRM] go   [BACK] cancel" | |

Values are 21 columns (labels take 8). A name longer than the field is cut in the middle and the ID is always shown. BadUSB adds "modified by the companion" and a script-hash row by dropping row 5 (tool-specs BadUSB UI flow); the layout table above is the default and each tool's descriptor selects among fixed row sets (firmware's `policy` module owns which).

### 8.3 Behaviour

- Colours (`palette.py`; contrast checked in `ui_budget.py` section 10): black ink on white (21:1), header ink on the frame colour 6.5:1, frame 5.9:1 on the background. **The frame colour, the white panel and the active-marker red are MCU-only**: a build lint fails if the non-secure theme uses those values.
- One prompt at a time; a second request is refused (`BUSY`) and does not change the screen (firmware 6.1).
- Presses in the first 400 ms are ignored, and the footer shows "wait" until armed.
- Rate limit: after 6 prompts in a minute a "cool-down 30 s" screen is drawn by the compositor (firmware 6.1 [A]).
- Gate fault (line held over 5 s): a fault screen stays until power cycle; the compositor draws it.
- Recovery, shutdown (critical battery) and boot screens are also compositor-drawn, so they work when the non-secure image is absent, hung or being replaced (REQ-501, 512).
- Lab test mode (REQ-420): the entry hold screen, and a banner in the system bar for as long as it runs (firmware 7.2).
- The MCU draws every prompt string from a secure string table (about 40 strings, section 9); free text from outside appears only in the boxed area.

### 8.4 Anti-spoof rules (for security-engineer's review)

1. While a prompt is open the veneer refuses all strips; nothing non-secure can be on screen.
2. The system bar and the marker are never accepted from non-secure strips (clip, not trust).
3. The prompt text comes only from the frozen descriptor and secure strings; a text field from an app, chip or the Navi can only fill the boxed, labelled area.
4. A look-alike screen drawn by non-secure code cannot grant anything: only the physical button read by the MCU inside a real prompt does. The reserved colours make a look-alike easy to spot, nothing more.
5. After the prompt closes the screen content is unknown to the compositor; it asks for a full redraw rather than restoring from a buffer that non-secure code could have written.
6. `plan()` (dry run) may drive a non-secure preview ("this will ask you to confirm: send IR code") that is informational only.

Tests (test-engineer, WP-012, host simulator): strip submitted during a prompt is refused; strip overlapping the bar is clipped; prompt rows never exceed 29 columns with the longest field values; marker lit before the first emission and still lit when a strip tries to cover it; screenshots compared byte for byte for a fixed descriptor.

## 9. Fonts and strings (REQ-170, 174, 421)

### 9.1 Fonts

| Font | Cell | Use | Size (ASCII 95 / Latin-1 191 glyphs) | Licence |
|---|---|---|---|---|
| F1 | 6 x 12 (1.53 mm) | System bar, tile labels, captions, dense lists | 1.1 / 2.2 KB | Original, drawn for this project |
| F2 | 8 x 16 (2.04 mm) | Body text, lists, prompts, speech box | 1.5 / 3.0 KB | Original |
| F3 | 12 x 24 (3.06 mm) | Screen titles, large numbers | 4.6 KB (ASCII) | Original |

- All three are monospaced bitmaps, so every string width is known at build time and the "fits in its box" check is exact. The prompt uses F2 only; F2 and F1 (ASCII) are duplicated in the secure image so the prompt never depends on non-secure flash.
- 2.04 mm is the smallest cell used for text the owner must act on; 1.53 mm is for secondary text only. That threshold is a design judgement, not a sourced standard (ASSUMPTION; check on the first panel at arm's length).
- **The Navi spec's speech box assumed an 8 x 12 font; F2 is 8 x 16.** Three lines of 26 characters then need 48 px, not 36 (DECISIONS NEEDED 6, a layout note for edge-ai-engineer).
- Original means drawn by ui-engineer from scratch (no copy of a licensed face). If drawing 191 glyphs proves too slow, an OFL-licensed face is the fallback, after compliance-engineer records its licence (WP-021). Latin-1 is only needed for REQ-174 (Could).

### 9.2 String tables

- Source: `software/ui/strings/en.csv` (planned) with columns ID, class, max length, text, note. IDs are stable: `UI_<screen>_<name>`, `SEC_<name>` (secure), `RSN_<reason code>` (reason texts, one per firmware reason code, firmware 6.4), `TIP_n`. French (REQ-174, Could) would be a second file with the same IDs.
- Two classes: **S** (secure image, immutable by packs and apps: prompt labels and hint, fault, recovery, shutdown and lab texts, the system bar's words) and **N** (non-secure). The companion's lines are the Navi spec's own tables and are not duplicated here; reason texts in the UI and the companion's `REFUSE_*` lines come from one source file so they cannot disagree.
- **Term tokens.** Product-facing words are never typed into a string. A string uses a token such as `{T:companion}`, `{T:chip}`, `{T:chip.tool}`, `{T:device}`, `{T:patch_in}`. `software/ui/strings/terms.csv` maps each token to: the internal working term (documentation only, never shipped), a **development placeholder** that renders in upper case (`COMPANION`, `CHIP`, `DEVICE`) so a screenshot is visibly provisional, a status (`unscreened`, `screened`, `final`) and the WP-021 reference. The release build **fails while any used token is not `final`**; the dev build accepts `unscreened`.
- Lints in CI: no string contains an internal working term or a banned term (the Navi spec's `software/navi/evals/banned_terms.txt` is reused, including Capcom and Flipper names and logos, REQ-412); every string fits its container at the font's width with the longest token expansion; ASCII only on T1; IDs unique; no S-class string is reachable from a pack.
- **Note for edge-ai-engineer:** the Navi spec's sample lines (Appendix A) type "chip" and "companion" literally. They should use the same tokens so the one screen from WP-021 changes them in one place. Not blocking.

## 10. Memory (all [A] until WP-020 measures; `ui_budget.py` sections 7 and 8)

| RAM item | KB | Note |
|---|---|---|
| Two 240 x 16 strips | 15.0 | already in firmware 11.2 |
| LVGL heap | 48.0 | "above 48 KB recommended for many widgets" (V) |
| UI task stack | 8.0 | "above 8 kB recommended" (V) |
| Static data, queue, string index | 4.0 | |
| Secure compositor: two 240 x 8 strips | 7.5 | secure RAM |
| **Total** | **82.5** | **new ask 67.5 KB** against 328 KB free (firmware 11.2); companion 11 KB is separate |

| Flash item | KB |
|---|---|
| LVGL core, trimmed | 120.0 |
| Screens and glue code | 60.0 |
| Fonts (6 x 12 and 8 x 16 Latin-1, 12 x 24 ASCII) | 9.7 |
| 40 UI icons (24 x 24, 4 bpp) and 12 home tiles (32 x 32, 4 bpp) | 17.2 |
| English strings (about 450 at 38 bytes) | 16.7 |
| Secure compositor, mini renderer, secure fonts and strings | 12.0 (secure) |
| **Total** | **235.6: non-secure 223.6 of 672 KB (33%), secure 12.0 of 192 KB** |

A full 240 x 320 framebuffer would be 150 KB (19.1% of SRAM); firmware allows one up to 160 KB if the toolkit needed it, and it does not. Footprint is checked at build time against these lines (Navi spec 11 style).

## 11. Performance and power

- **Frame-time budget (50 ms at 20 fps):** bus at most 60% (30 ms), CPU render under 10% (2.7 ms for a full companion frame), the rest idle so the MCU can sleep between frames.
- **Stillness:** no timers run while the screen is off or the picture is still; the toolkit's next-timer value sets the sleep time.
- **States (Navi spec 3.1):** Active, then Dim after 30 s, then Asleep after 90 s [A]. Settings offer dim at 15, 30, 60 s, never; off at 30, 90, 300 s, never (REQ-263). Neither fires during a prompt or a running tool. A prompt forces the backlight to at least 60% [A].
- **Backlight:** constant-current PWM at 20 kHz [A], away from multiples of 125 kHz (power-architecture, backlight note), five brightness steps. The panel's 80 mA typ at 3.2 V is **256 mW** (60 mA min is 192 mW), against 150 mW at 100% in `docs/hardware/power-budget.md` line 99 (Orient datasheet Section 6.3 p14 (V)); the budget should be re-run (DECISIONS NEEDED 7). 430 cd/m2 (REQ-251, Should) is specified at rated current, so a lower drive current may not reach it.
- **Dim and the companion:** idle animations are bursts (Navi spec 9.4); the duty cycle goes to power-engineer for the budget as "companion animates at most 20% of Active time [A]".

## 12. Simulator, tests and the asset pipeline

- **Simulator (`software/ui/sim/`, planned):** host C build of LVGL plus the secure compositor's logic (pure C, host-testable per firmware 3) writing the 240 x 320 frame buffer to PNG; a script feeds button sequences and saves a screenshot per step; the same build runs the layout checks. SDL is optional (not installed here; `gcc` is).
- **Phase 3 spike pass criteria:** LVGL non-secure on Zephyr, one veneer for strips; flash within 150 KB for toolkit plus a hello screen; heap within 48 KB for the Home screen; a 120 x 120 animated region at 20 fps at 10 MHz with the bus under 60% duty (measured with a logic analyser on D/C); input response at most 50 ms with the companion animating; no tear visible at arm's length (section 5.3).
- **Asset pipeline:** `software/ui/assets/src/*.png` (original art only, 1 licence line per file in `assets/LICENCE-TRACKING.md`) to a script that quantises to a 16-colour palette, packs 4 bpp, and writes C arrays and an index; icons 24 x 24 and 32 x 32; palette swaps share one 16-colour table per sprite (Navi spec 7.3); a size report is part of the build; no Capcom or Flipper character, logo, font or icon (REQ-412). Companion parts are edge-ai-engineer's content in the same format.
- **Verification list (feeds WP-012):** layout (every screen's strings fit at the longest token), contrast (palette pairs, done: all 13 pass in `ui_budget.py`), input latency, bandwidth, footprint, prompt rules (section 8.4), REQ-258 (done, `nav_check.py`), banned-term lint, release-gate token lint.

## 13. Carry-over to T2 and T3

Not designed here. The MCU keeps the system bar and the prompt on every tier (REQ-253 requires the buttons to answer with Linux off or hung), so the layer model carries over; Linux would draw L0 to L2 through the same veneer and strip interface, and T2 and T3 add radio-on icons to the system bar (REQ-264) and a microphone indicator (REQ-257). A bigger panel (2.8 in, REQ-250) changes the geometry, not the model.

## 14. Answers to the Navi spec items

| Item | Answer |
|---|---|
| D2 (strips, MCU-owned top layers) | Accepted and detailed in sections 4 and 5 |
| D9 (display bus and clock) | SPI1, at most 15 MHz by the panel's write cycle; 10 MHz at bring-up; 60 MHz kernel clock needed for 15 (section 6) |
| D10 (REQ-250 in idle) | No objection; stills between animations cost no bus time |
| Speech box font | F2 8 x 16, not 8 x 12; 3 lines of 26 characters need 48 px |
| `GATE_HINT` below the MCU prompt (Navi 5.2) | On T1 the prompt is full screen and the hint is the MCU's own secure string, so the companion shows no hint line during a prompt (edge-ai-engineer to drop that row for T1, or the tethered companion keeps it for the EVT case, drawn by the MCU) |
| Companion region | 120 x 120 on Home only; other screens get a toast band with a static mood icon (screen-list.md) |

## 15. DECISIONS NEEDED, RISKS and ASSUMPTION register

### 15.1 Decisions

| # | Decision | For |
|---|---|---|
| 1 | Accept ADR-UI-01 (LVGL plus custom secure renderer) and ADR-UI-02 (below) | chief-architect, Matthew at the gate |
| 2 | REQ-253 for Asleep: the RGB LED answers within 100 ms and the screen within 300 ms [A], because a gated panel cannot show a picture in 100 ms (section 7.4); or reject and pay standby current for no gain | chief-architect, power-engineer, test-engineer |
| 3 | REQ-258 is read as "presses from Home to a tool's landing screen, with wrap-around on the 3 x 3 grid"; deeper functions are one more press per tab. Or "one chip" as the REQ says | chief-architect, test-engineer |
| 4 | Secure compositor interface: `ui_display_submit`, brightness, sleep and wake, `EVT_PROMPT_OPEN/CLOSED`, `EVT_REDRAW_ALL`, `EVT_STRAY_CONFIRM` (information only), button events; system bar drawn by the MCU; secure fonts and strings (12 KB, 7.5 KB RAM); SPI1 kernel clock 60 MHz | firmware-engineer |
| 5 | Reserved MCU-only colours and "no companion pixels during a prompt"; third-party apps (REQ-463, 515) get a canvas inside the content area only, never the veneer directly (ties to firmware decision 8, `tool.direct`) | security-engineer |
| 6 | Navi spec: speech box 8 x 16; drop the T1 `GATE_HINT` line; use term tokens in sample lines | edge-ai-engineer |
| 7 | Backlight at rated current is 192 to 256 mW, not 150 mW; re-run power-budget; confirm the companion duty cycle | power-engineer |
| 8 | The Orient module's serial timing equals the ST7789V controller's (66 ns); get it from Orient; whether the TE line and an 8-bit parallel option stay open | electrical-lead |
| 9 | Term token list, font licence entries, LVGL and Zephyr licence entries, release gate on unscreened tokens | compliance-engineer (WP-021) |
| 10 | Visual direction: palette (placeholder lime on graphite), icon style, button legends, home layout; reconcile with WP-009 | industrial-designer |

### 15.2 ADR-UI-02 (proposed)

```
# ADR-UI-02: MCU-owned display layers and the strip interface
- Status: Proposed. Date: 2026-12-02. Decider: chief-architect with firmware-engineer and security-engineer.
Context: REQ-159, 256 and 419 need a prompt and an indicator that apps, the companion and Linux cannot cover or fake; firmware decision 2 puts the display in the secure world.
Options: (1) non-secure toolkit draws everything and the MCU only overlays a corner marker; (2) MCU owns a system bar and a full-screen modal prompt and refuses non-secure strips while it is open; (3) MCU owns the whole display and the UI sends draw commands.
Decision: 2. Option 1 lets a bug cover the prompt. Option 3 puts a toolkit's worth of code in the trusted base.
Consequences: about 12 KB secure flash and 7.5 KB secure RAM for the compositor; a veneer with five calls and five events; every prompt string is secure; the non-secure world redraws after each prompt; tests are host-runnable.
```

### 15.3 Risks

| # | Risk | Response |
|---|---|---|
| R-UI-1 | 20 fps full screen is impossible within the panel spec; a requirement reader may expect it | REQ-250 reads "while an animation plays"; the companion region carries it; D10 already clarifies |
| R-UI-2 | Panel timing is taken from the controller datasheet, not the module's text | Ask Orient; keep 10 MHz as the bring-up default |
| R-UI-3 | Tearing at 60 Hz scan | Section 5.3, bench test before freezing the region |
| R-UI-4 | Cold wake cannot show a picture in 100 ms | Decision 2 |
| R-UI-5 | LVGL in a non-secure Zephyr image with a veneer flush is unproven | Phase 3 spike, fallback B |
| R-UI-6 | Backlight power is underestimated in the budget | Decision 7 |

### 15.4 ASSUMPTION register

1. LVGL is MIT; its 9.x partial mode, indexed 4 bpp images and flush API behave as remembered; Zephyr carries an LVGL integration.
2. A 60 MHz SPI kernel clock is available; GPDMA serves SPI1 with byte exchange or 16-bit frames.
3. ST7789V: SLPOUT wait 120 ms; default 60 Hz scan; the panel keeps its image with no bus traffic; the module's timing matches the controller's.
4. Debounce 5 ms, ISR to wake 1 ms, layout 3 ms, 12 cycles per pixel for sprite blits, 20 us per window.
5. Memory and flash sizes in section 10; font cell thresholds in section 9.1.
6. Long press 600 ms, repeat 400 and 100 ms, power long press 2 s, dim 30 s, off 90 s.

## 16. Sources

Opened 2026-12-02: ST7789V datasheet v1.3 https://dl.espressif.com/dl/schematics/LCD_ST7789.pdf; Orient AFR240320A0-2.0INTM datasheet https://cdn.eicom.ru/media/PDF/8048942.pdf; STM32U585 datasheet https://www.mouser.com/pdfDocs/stm32u585ai.pdf; LVGL requirements https://lvgl.io/docs/open/introduction/requirements.mdx; TouchGFX licence https://www.st.com/resource/en/additional_license_terms/additional-license-terms-x-cube-touchgfx.html. WebFetch returns a summary, so page and table numbers are the summary's. Refused or not opened: https://docs.lvgl.io/master/intro/introduction.html; RM0456; ST7789V pages 132-133, 182-202 and 284 (not in the extract); LVGL licence file; the LVGL and Zephyr source.
