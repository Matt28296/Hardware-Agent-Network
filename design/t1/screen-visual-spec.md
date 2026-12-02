# T1 screen visual spec (WP-009, for ui-engineer WP-027)

- Owner: industrial-designer. Date: 2026-12-02. Phase 2 (Architecture). Status: **proposal for the architecture gate, not a baseline.**
- Aligned with `docs/ui/ui-architecture.md` (layers, fonts, rendering limits, MCU-owned prompt) and `docs/ui/screen-list.md` (screen IDs). Where this spec changes something they assumed, section 12 says so. Mock-ups: `screens.svg` (six screens at 1:1) and `companion-direction.svg`. Flows: `ux-flows.md`. Case and indicators: `industrial-design.md`.
- Names: product-facing words are tokens (`{T:companion}`, `{T:chip}`, `{T:chip.tool}`); the strings below show the intended wording, not the literal text (REQ-421, WP-021). The companion's name and final look are Matthew's decision (REQ-168).
- Labels: **(V)** read from a file opened during this task. **[A]** my target, not a measurement. **ASSUMPTION** otherwise. Contrast ratios and pixel sizes are my arithmetic (WCAG relative luminance), run in this task.

## 1. Panel facts used (V: `docs/hardware/part-selection-t1.md` section 6, `ui-architecture.md` section 2)

| Fact | Value |
|---|---|
| Panel | Orient AFR240320A0-2.0INTM, 240 x 320, ST7789V, RGB565, active area 30.6 x 40.8 mm |
| Pixel pitch | 0.1275 mm (30.6 / 240 and 40.8 / 320) |
| Backlight | 430 to 480 cd/m2 at rated current; five brightness steps (ui-architecture 11) |
| Redraw limit | Full frame 82 ms at 15 MHz (12 fps). Companion region 120 x 120 at 20 fps. At most about 28,000 dirty pixels in a 50 ms frame at 15 MHz, 18,700 at 10 MHz |
| Layers | L3 MCU: system bar (rows 0 to 15) and the confirm prompt. L2 toast. L1 screens. L0 background |

Design consequence: **everything except the companion region is still or changes in small rectangles.** No full-screen animation, fade or scroll (ui-architecture R-RND-3).

## 2. Grid and regions

Base unit 4 px; text on an 8 px column grid (30 columns of 8 px). Outer margin 4 px. Gutter 4 px.

| Region | y (px) | Height | Owner | Notes |
|---|---|---|---|---|
| System bar | 0 to 15 | 16 | MCU (L3) | Battery and percent, charge, SD, USB mode, quiet, key chip, lab banner; **tool-activity marker in x 200 to 239 (40 x 16)**. Non-secure strips are clipped away here |
| Title band | 16 to 47 | 32 | NS | F3 title, band colour by screen class (section 5.3) |
| Status row | 48 to 63 | 16 | NS | F1, one line: `OTA: off`, `raw capture: off` (screen-list) |
| Content | 64 to 303 | 240 | NS | Lists, plots, forms. Lists scroll by whole rows |
| Softkey row | 304 to 319 | 16 | NS | F1 legends: `[OK] open  [BACK] up`; no toast covers it |
| Toast band | 248 to 299 | 52 | NS (L2) | Companion speech on every non-Home screen (HOME-02): static mood icon 24 x 24 at x 4, text 26 columns x 3 rows of F2 (208 x 48) at x 28 |

Home and the prompt use their own layouts (sections 9.1 and 9.3). Keyboard (REQ-254): ui-architecture 7.5 (10 columns of 24 x 24 keys); this spec adds only colours: key `surface`, focused key `surface_hi` with an `accent` 2 px ring, the Done key `accent` fill with `bg` ink.

## 3. Type (ui-architecture 9.1: three original bitmap fonts)

| Font | Cell | Cap height | Physical cap height | Angle at 350 mm | Columns | Use |
|---|---|---|---|---|---|---|
| F1 | 6 x 12 | 8 px [A] | 1.02 mm | 10 arcmin | 40 | System bar, softkeys, tile labels, captions. **Never** for text the owner must act on |
| F2 | 8 x 16 | 11 px [A] | 1.40 mm | 13.8 arcmin | 30 | Body, lists, prompt, speech, field values |
| F3 | 12 x 24 | 17 px [A] | 2.17 mm | 21.3 arcmin | 20 | Titles, large numbers (battery percent, countdown) |

Rules:

- The viewing distance (350 mm) and the 10 arcmin floor for secondary text are my judgements, not a sourced standard; check on the first panel at arm's length (ui-architecture says the same).
- Owner-critical text (prompt, refusals, warnings, policy) is F2 or larger.
- Monospaced, so every string's width is known at build time. Printable ASCII only on T1.
- Sentences are short. Sentence case. Labels are single words. No emoji and no exclamation marks. Numbers carry units (`15 s`, `433.92 MHz`).
- Truncation: a name longer than its field is cut in the middle with an ellipsis and its ID is always shown; **a safety field is never silently cut**. If a prompt value cannot fit, firmware chooses another fixed row set (ui-architecture 8.2).
- Chip and file names show as `[name]`, at most 20 characters, never inside a sentence.

## 4. Palette

Tokens come from `software/ui/tools/palette.py` (V) so nothing in code changes for the shared ones; the rows marked new are mine. RGB565 is the value after the display's rounding, so a mock-up and the panel agree.

| Token | Hex | RGB565 | Role |
|---|---|---|---|
| `bg` | `#0D1117` | 0x0882 | Screen background |
| `surface` | `#161B22` | 0x10C4 | Tiles, list rows, system bar |
| `surface_hi` | `#232B36` | 0x2146 | Focused tile or row fill, tracks |
| `line` (new) | `#3B4650` | 0x3A2A | Decorative borders only; never the only cue (2.0:1) |
| `text` | `#E6EDF3` | 0xE77E | Primary text |
| `text_dim` | `#9BA7B4` | 0x9D36 | Secondary text |
| `disabled` (new) | `#6B7885` | 0x6BD0 | Unavailable items (4.2:1; never for needed text) |
| `accent` | `#B8F23C` | 0xBF87 | Focus ring, success, brand |
| `warn` | `#FFB020` | 0xFD84 | Caution (non-secure) |
| `danger` | `#FF5C57` | 0xFAEA | Refusal, error (non-secure) |
| `info` (new) | `#52D0EC` | 0x569D | Neutral information, charging, first run band |
| `violet` (new) | `#B39DFF` | 0xB4FF | Ability chip, companion curiosity |
| `mcu_frame` | `#FF3FA4` | 0xF9F4 | **MCU only.** Prompt frame and header band |
| `mcu_panel` | `#FFFFFF` | 0xFFFF | **MCU only.** Prompt body |
| `mcu_ink` | `#000000` | 0x0000 | **MCU only.** Prompt text |
| `mcu_tx` | `#FF3B30` | 0xF9C6 | **MCU only.** Tool-activity marker, active |

### 4.1 Contrast (WCAG, my arithmetic)

| Pair | Ratio | Use |
|---|---|---|
| `text` on `bg` / `surface` / `surface_hi` | 16.0 / 14.6 / 12.1 | Body |
| `text_dim` on `bg` / `surface` / `surface_hi` | 7.7 / 7.1 / 5.8 | Secondary text |
| `accent` on `bg` / `surface_hi` | 14.2 / 10.8 | Focus, links |
| `warn` on `bg` | 10.4 | Caution text and bands |
| `danger` on `bg` / `surface` | 6.2 / 5.7 | Refusal text |
| `info` on `bg`, `violet` on `bg` | 10.4, 8.3 | Info, ability |
| `bg` ink on `accent` / `warn` / `danger` / `info` | 14.2 / 10.4 / 6.2 / 10.4 | Title bands |
| `mcu_ink` on `mcu_panel` | 21.0 | Prompt text |
| `mcu_ink` on `mcu_frame` | 6.5 | Prompt header |
| `mcu_frame` on `bg` | 5.9 | Frame edge against the dark UI |
| `mcu_tx` on `bg` | 5.3 | Marker outline |
| `disabled` on `bg` | 4.2 | Below 4.5: disabled items only, and each also says so in words |
| `line` on `bg` | 2.0 | Decorative |

Every text pair that carries meaning is 4.5:1 or better. Colour is never the only cue: each colour state also has a word, a glyph or a position.

### 4.2 Colour language

| Colour | Meaning | Who may draw it |
|---|---|---|
| `accent` (lime) | Focus, selected, success, tool chip, brand. Matches the lime band on the case | NS and MCU |
| `info` (cyan) | Neutral information, charging, setup | NS and MCU |
| `warn` (amber) | Caution: low battery, paused, "asks" on a routine step. Also the status LED's warning colour | NS and MCU |
| `danger` (coral red) | Refused or failed | NS and MCU |
| `mcu_frame` (magenta), white panel, black ink | **"The device itself is asking you."** Only the MCU confirm prompt, fault and rate-limit screens | MCU only |
| `mcu_tx` (red) | **"The device is transmitting now."** Marker and the activity LED | MCU only |

- The build lint rejects `mcu_*` values in the non-secure theme (ui-architecture 8.3). **Risk:** `danger` `#FF5C57` and `mcu_tx` `#FF3B30` are close. In the system bar they differ by position and the word `TX`; elsewhere `danger` appears only as a band with the word REFUSED. security-engineer should decide whether `danger` moves to a more orange coral (for example `#FF7A66`) to widen the gap (hand-off).
- The companion's palette excludes amber, `danger`, magenta and red (section 7.3), so it can never look like a warning, a refusal or the prompt.
- Dark UI throughout; the one white screen is the MCU prompt. A white panel in a dark device is the most visible and least copyable signal available, which is why it carries the gate.

### 4.3 Chip kind colours (physical and on screen)

| Kind | Colour | Token or hex |
|---|---|---|
| Tool | Lime | `accent` |
| Profile | Blue-cyan | `info` |
| Ability | Violet | `violet` |
| Key | White | `text` |
| Link | Teal | `#2EC4B6` (new, 9.0:1 on `bg` [A]) |

Each kind also has a glyph and a tab shape on the physical chip (`industrial-design.md` 6.1).

## 5. Components

### 5.1 Home tile (72 x 56)

`surface` fill, 1 px `line` border; focused: `surface_hi` fill, 2 px `accent` border, glyph and label in `accent`. Glyph 32 x 32 at (20, 4); label F1 centred at y 38 (up to 12 columns; "USB script" is 10). Unavailable tools are `disabled` with a padlock glyph at 12 x 12; a tool never disappears.

### 5.2 List row

24 px high: glyph 24 x 24 at x 4, label F2 at x 32, value F2 right-aligned. Focused: `surface_hi` fill with a 3 px `accent` bar at the left edge. Destructive items are never the default focus.

### 5.3 Title bands

32 px, F3 title in `bg` ink on the band colour: lime for tools and chips, cyan for setup and information, amber for cautions, coral for refusals. The band text is at most 20 characters.

### 5.4 Speech box

Home: 108 x 120 at (128, 18), `surface` fill with a 1 px frame, F2, 13 columns x 6 rows (78 characters, the same capacity as the companion spec's 3 x 26). Non-Home screens: the toast band of section 2. Frame styles tell the two sources apart (companion spec 3.2): scripted lines from the MCU image are a solid 1 px `accent` frame; conversation from the tether is a dashed `info` frame. Safety words (gate, refusal, warning, chip validation) are firmware strings and never take the conversation frame.

### 5.5 Progress and countdown

4 to 14 px bar: track `surface_hi`, fill `accent` (progress), `warn` (battery warning) or `mcu_frame` (prompt countdown only, MCU-drawn). No animation beyond width changes.

## 6. Icons

| Set | Size | Count (budget) | Form |
|---|---|---|---|
| Tile glyphs | 32 x 32 | 12 (9 used) | Monoline, 3 px stroke |
| UI icons | 24 x 24 | 40 | Monoline, 2 px stroke |
| Bar icons | up to 24 x 12 | about 10 | 1 to 2 px stroke, in the MCU image |

Style: strokes on the pixel grid, **45 degree and 90 degree lines only, mitred corners, no round caps**, which echoes the case's hard line; no gradients, no anti-aliasing; a 2 px safe margin; one idea per glyph. Original: nothing drawn from another product's marks (REQ-357).

Tile glyph set: Sub-GHz (mast with two chevrons), NFC (three nested chevrons), 125 kHz (rectangular coil), iButton (chamfered round key with a plus), IR (emitter with rays), GPIO (pin header), USB script (plug), Chips (chip with a keyed corner), Settings (three sliders). Companion tile: none; the companion is its own region.

UI icon set (24 px): back, up, down, left, right, ok, check, cross, caution triangle (chamfered), info, padlock, key, tool chip, profile chip, ability chip, key chip, link chip, SD card, USB, sound, mute, battery states, charge bolt, tether, save, delete, edit, list, tabs.

**Proposal for ui-engineer (a change to ui-architecture section 10):** store icons as **1-bit masks tinted at runtime** (focus, normal, disabled), not 4 bpp. Arithmetic: 12 x 32 x 32 / 8 = 1,536 B and 40 x 24 x 24 / 8 = 2,880 B, 4.4 KB in all, against 17.2 KB at 4 bpp in section 10: **12.8 KB saved**, and the monoline style loses nothing. Needs the toolkit to take 1-bit alpha images (LVGL's A1 format is my ASSUMPTION from memory; not opened). Two-colour glyphs, if ever wanted, can be two masks.

## 7. The companion's look direction

The name and the final look are Matthew's. I give a direction, three options and the technical frame. Sketches are in `companion-direction.svg`.

### 7.1 Options (all original)

| | A Facet (recommended) | B Tag | C Cub |
|---|---|---|---|
| Idea | A chamfered-octagon head with a dark visor and two eye parts; bone-coloured body, graphite shading | A small chip-shaped being: keyed corner, slot mouth | A small animal built from facets; ears show mood |
| For | Echoes the case's 45 degree hard line; the simplest to animate (eyes are small parts); reads clearly at 96 x 96 | Ties straight to the chip system; strong identity | Warmest; most characterful |
| Against | Could read as a generic robot | Less warmth; face is a rectangle | Hardest to animate; most art |
| Art cost | Lowest | Low | Highest |

### 7.2 Sprite frame (companion spec 7.3, V)

Body 96 x 96, eyes 40 x 16 (14 parts), mouths 24 x 12 (10), overlays 32 x 32 (8), 16-colour palettes (8) at 4 bpp, about 18 KB. Region **120 x 120** at (4, 18) on Home: the 96 x 96 body sits at an offset of 12 px, leaving 12 px of free movement for bobs. The region is the only 20 fps area. Ambient mode keeps the same region and dims the backlight; it does not scale the sprite up (a larger region would exceed the dirty-pixel budget).

### 7.3 Companion palette (16 entries, 8 sets by mood)

Key (transparent), outline `#0B0E11`, graphite `#2B2F36`, four greys from `#5A6672` to `#F2F6F8`, visor `#141A20`, three eye colours (`accent`, dimmed accent `#6F9A1E`, `info`), `violet`, and spares. **Amber, `danger`, magenta and red never appear in a companion palette**, and a signed pack that adds one fails the pack check (ui-architecture 8.3 lint extended to packs). That keeps every warning colour the system's.

### 7.4 State to look (companion spec 3.2, V)

| Mood | Eyes | Body | Colour set |
|---|---|---|---|
| Idle | Upright pills; blink every 4 to 8 s [A] | Slow breathe, 2 px | Base |
| Attentive | Taller pills | Small nod | Base |
| Working | Thin slits | Still, scan sweep across the visor | `info` eyes |
| Alert | Pills with a brow bar | Upright | Base with white brow |
| Pleased | Upturned arcs | Small bounce | Base |
| Curious | One eye higher | Head tilt | `violet` eyes |
| Concerned | Low, flat pills | Lowered, steady | Desaturated grey eyes |
| Sleepy | Thin lines | Slow blink, yawn | Dim eyes |

A mood lasts 2 to 6 s [A] and returns to Idle. It never changes what the device does and never covers the prompt, the system bar or the marker.

## 8. Animation principles

1. **Animate parts, not frames.** Move eyes, mouth and overlays as small rectangles, so most frames dirty far less than 14,400 pixels (ui-architecture 5.3: a full-region write at a 60 Hz scan can show a seam; small rectangles avoid it).
2. **Stepped, not smooth.** 3 to 4 keyframes per move with a hold; whole-pixel offsets; no blending. It suits the panel and the budget.
3. **20 fps only inside the region and only while something moves.** Still images between animations. Nothing is drawn with the screen off.
4. **Instant UI.** Focus moves redraw only the two tiles or rows involved (about 8,000 pixels, about 5 ms at 15 MHz); screens change by cut, in at most 80-row chunks; no fades, slides or scroll effects (ui-architecture R-RND-2 and 3).
5. **The reaction starts within 300 ms** of a chip event (companion spec 5.1), never delaying the system response (REQ-253).
6. **Motion yields.** Prompt, warnings and the marker come first; ambient behaviour is dropped before anything else (companion spec 4.2).
7. **Calm by default.** An idle fidget at most every 15 to 30 s and an ambient line at most every 90 s [A] (companion spec 5.4); a quiet setting removes sound but keeps LED and vibration for warnings.
8. **No flashing.** No element flashes faster than 3 Hz.

## 9. Screens

### 9.1 Home (HOME-01), `screens.svg` 1

| Element | Rectangle (x, y, w, h) |
|---|---|
| System bar | 0, 0, 240, 16 (MCU) |
| Companion region | 4, 18, 120, 120 |
| Speech box | 128, 18, 108, 120 |
| Tiles, row r, column c | x = 4 + 80c, y = 140 + 60r, 72 x 56 |

The tool order is fixed: Sub-GHz, NFC, 125 kHz / iButton, IR, GPIO / USB script, Chips, Settings. Focus wraps on both axes and remembers the last tile. OK long opens the companion menu. In Ambient the tile grid and speech box clear once and the backlight dims.

### 9.2 Tool landing screen

System bar, title band (lime), status row (`OTA: off`, `raw capture: off`), tab row 24 px if the tool has tabs (Left and Right), content, toast band when the companion speaks, softkey row. Saved items show their label (`mine` or `authorised test`) as a small tag after the name.

### 9.3 Confirm prompt (SYS-02, MCU), `screens.svg` 2

Drawn only by the secure compositor with its own fonts (ui-architecture 8). Rectangle: frame 0, 16, 240, 304 in `mcu_frame`, 4 px wide; panel inside in `mcu_panel`. Rows of 16 px from y = 20, 29 columns from x = 8:

| Row | y | Content | Ink |
|---|---|---|---|
| 0 | 20 | Header band `mcu_frame`: "CONFIRM ACTION", seconds left at the right (step "n of m" for routines) | `mcu_ink` |
| 1 to 10 | 36 to 180 | Action, Target, Via, Data (2 rows), Amount, From, Origin, Label, Outside content. Labels in `#333333` (12.6:1 on white), values in `mcu_ink`, 8 columns of label then 21 of value | |
| 11 to 14 | 196 to 244 | Dashed box "Text from SOURCE:" with up to 3 rows of outside text, source named, in `#555555` (7.5:1) | |
| 15 | 260 | Fixed hint: "Confirm only if it's right." | `mcu_ink` |
| 16 | 276 | Countdown bar (8 px), `mcu_frame` fill on `#DDDDDD` | |
| 17 | 292 | Footer: "[CONFIRM] go   [BACK] cancel"; "wait" until armed | `mcu_ink` |

The system bar stays visible above it with the marker. Nothing but the MCU draws any of this.

### 9.4 Refusals and cautions, `screens.svg` 3 and 5

Title band 32 px: coral for refusals ("REFUSED", glyph cross), amber for cautions. Body F2, at most 8 lines; first line says what was refused, then `Reason: ...`, then the truthful last line in `accent` ("Nothing was sent."). Note box at y 236: `Rule: ...` and "Logged on this device." in `disabled`. Softkey: `[BACK] close`. Wording is in `ux-flows.md` 7.2.

### 9.5 Chip screens, `screens.svg` 4

Band in the chip kind colour with "TOOL CHIP" (and so on). Left: the chip drawn as a 64 x 44 block in the kind colour with the kind word, tab 14 x 24. Right: name in brackets, signed-by line (`accent` when yours), seen count. Below: what it holds, with a tag "asks" in `warn` on steps that will raise the prompt. Softkeys: `[OK] run   [BACK] close`.

### 9.6 Low battery and charging, `screens.svg` 5

20 percent: notice in the toast band. 10 and 5 percent: screen with an amber band "LOW BATTERY", the percent in F3 (`warn`; `danger` at 5 percent), a 14 px bar, and four plain lines. Critical shutdown is SYS-07, drawn by the MCU. Charging banners are one line in the status row area for 3 s. The system bar's battery icon: `text_dim` normally, `warn` at 20 percent, `danger` at 5 percent, a cyan bolt while charging, a lime check when full.

### 9.7 First run, `screens.svg` 6

Cyan band "SET UP  n of 7", F3 heading, body F2, a 4 px scrollbar at x 232 for the policy, a hint row. The policy's OK stays inactive until the last page has been shown for 2 s [A]. Acceptance then raises the MCU prompt.

### 9.8 System bar and marker (SYS-01, MCU)

Left to right: battery icon (24 x 12) and percent, charge bolt, SD, USB mode, quiet, key chip, lab banner (while lab test mode runs; the banner text is `mcu_tx` on `surface`). Right, x 200 to 239: **the marker**. Idle: a hollow dot in `disabled` inside a 1 px `line` box. Active: `mcu_tx` fill with "TX" in `mcu_ink` (my arithmetic: black on `#FF3B30` is about 6:1 [A]). It is set before the emission starts and read back (firmware rule, ui-architecture 4). The activity LED on the case is the primary indicator; the marker is the second.

## 10. Strings

- Plain English (REQ-170), short, no jargon without a reason. The device speaks to Matthew as "you" and, for the companion, as "I".
- Required words: `chip`, `tool chip`, `profile chip`, `ability chip`, `key chip`, `link chip`, `link up`, `companion` (as tokens). Banned in anything the user sees: the Capcom-derived working terms in requirements 5.1, and any Capcom or Flipper name (REQ-412, 421). The build lints in ui-architecture 9.2 enforce it.
- "chip" can also mean an integrated circuit: say `tool chip` or `chip slot`, not a bare `chip` beside hardware words (WP-021 usability note).
- Refusals state the reason and what did or did not happen, and never claim more than the event proves (companion spec 5.2 honesty rule).
- Every string has an ID and a maximum length and fits its container at the font's width with the longest token expansion (ui-architecture 9.2).

## 11. Legibility checks to run on the first panel

1. F1 at arm's length in shade: is 1.0 mm cap height readable? If not, tile labels move to F2 and the tiles gain 4 px.
2. The dim `disabled` colour in sunlight.
3. Magenta frame and white panel against the dark UI in shade: the prompt must be recognised in under a second.
4. The 3 Hz flashing limit and the companion at the lowest backlight step.
5. Viewing angle of the panel at the thumb's natural tilt: unknown (the datasheet gave no angle).

## 12. What changes against ui-architecture and screen-list (for ui-engineer)

| # | Item | This spec | They had |
|---|---|---|---|
| 1 | Home layout | Companion 120 x 120 at (4, 18); speech box 108 x 120 beside it (13 x 6 characters); 72 x 56 tiles from y 140; **no companion tile** | Companion above the grid; layout open (screen-list 8.1) |
| 2 | Tile glyphs and labels | 32 x 32 glyph, F1 label | 32 x 32 at 4 bpp |
| 3 | Icon format | 1-bit masks, tinted at runtime; saves 12.8 KB | 4 bpp |
| 4 | Palette | Their tokens kept; added `line`, `disabled`, `info`, `violet`, a teal for the link chip | Placeholder palette |
| 5 | Marker | Red `mcu_tx` kept; the activity LED on the case is also red | Red |
| 6 | Speech box shape | 13 x 6 on Home, 26 x 3 on the toast band; capacity is the same 78 characters | 3 x 26 above the grid |
| 7 | Ambient | Region stays 120 x 120, backlight dims, grid cleared once | Not specified |
| 8 | Title and status rows | Title band 32 px, status row 16 px, softkeys 16 px | Status row and softkeys, sizes not given for the title |
| 9 | Prompt colours and layout | Taken as written; only ink greys for labels and the note box are added | Same |
| 10 | Fonts | Three fonts as written | Same |

## 13. Open items and risks

- Companion look and name: Matthew (REQ-168). Direction A is the recommendation.
- `danger` and `mcu_tx` are close; one of them should move (security-engineer).
- F1 legibility is the main readability risk (section 11).
- Icon format change (section 6) needs a toolkit check.
- Chip kind teal and the physical filament colours are Matthew's choices.
- The tearing risk in ui-architecture 5.3 applies to the companion region; the art must favour small part moves.
