# T1 industrial design (WP-009)

- Owner: industrial-designer. Date: 2026-12-02. Phase 2 (Architecture). Status: **proposal for the architecture gate, not a baseline.** Dimensions are design intent in millimetres; final dimensions and tolerances belong to mechanical-engineer (WP-010, running in parallel).
- Drawings: `layout-t1.svg` (dimensioned front, back and both edges), `chip-and-slot.svg` (chip, kinds, bay section), `concepts-abc.svg` (three concepts), `screens.svg` (screen mock-ups). Companions: `ux-flows.md`, `screen-visual-spec.md`.
- Original design: no Capcom or Flipper shape, name, logo or trade dress (REQ-357, 412). Product-facing words are "companion", "chip" (tool, profile, ability, key, link) and "link up" (REQ-421, WP-021).
- Sourcing: inputs read are requirements 1.0.1, the lead's concept (`design/concepts/t1-concept/`), `docs/hardware/part-selection-t1.md`, `power-architecture.md` section 9, `rf-plan.md` sections 3 and 4, `docs/navi/t1-scripted-navi.md`, `docs/security/tool-specs.md`. One new fact was fetched: the 25 mm NTAG215 inlay is 25 mm diameter, 0.20 mm thick, antenna 22 mm (https://store.gototags.com/simple-nfc-inlay-ntag215-25-mm-circle/, spec table, opened 2026-12-02). Everything else I state about parts is from those files; anything I assumed is marked **ASSUMPTION**. No datasheet for a switch, LED or light pipe was opened, so forces and optics below are targets, not facts.

## 1. Summary

T1 stays a one-hand slab with 45 degree "hard line" chamfers, graphite shells and a lime TPU band. The new internals force five real changes to the concept (section 2): a longer body, a display that moves down, a chip slot that moves to the upper back and a bigger chip, the antenna kept clear of metal and display, and the IR window moved onto the flat top face. The recommended direction is **A, Crest** (section 3). Overall size is **110 x 50 mm** (the REQ-351 limit) and **22 mm thick as a target, 24 mm as the ceiling**.

| Item | Value |
|---|---|
| Body | 110 x 50 x 22 to 24 mm (REQ-351: 110 x 50 x 28 and 150 g, a Should) |
| Mass | The concept estimate was 106 g. The recommended cell is 20 to 25 g against the 30 g that estimate allowed, so about 105 g is expected. ASSUMPTION; mechanical-engineer recomputes |
| Display window | 32 x 42.4 mm over a 30.6 x 40.8 mm active area, 2.0 in diagonal (51.0 mm), 240 x 320 pixels (part-selection-t1 section 6) |
| Controls | 5-way D-pad, Back, guarded Confirm, power on the left edge |
| Chip | Slot on the back plus a marked tap area; 41 x 28 x 2.6 mm chip |
| Indicators | Dedicated red activity LED, status RGB LED, magenta ring around Confirm, screen marker in the MCU's system bar |

## 2. What changed from the concept

| # | Concept | Now | Why |
|---|---|---|---|
| 1 | 108 x 50 x 24 | 110 x 50 x 22 (24 ceiling) | The 54 x 36.5 cell bay, the 34 x 34 coil zone and the 15 mm antenna zone add up to 103 mm of the 104.4 mm inside length (section 4). Two more millimetres give slack. Stack arithmetic (section 4.3) shows 22 mm is enough |
| 2 | Display window starts 7.8 mm from the top | Window starts 29.9 mm from the top | rf-plan section 3.3: keep the display frame and flex at least 10 mm from the Sub-GHz antenna's zone (ASSUMPTION there, to be measured on EVT). The antenna zone is the top 15 mm |
| 3 | Chip slot low on the right edge, chip 24 x 30 | Chip bay in the upper back, centred on the body; chip 41 x 28 with a grip tab | rf-plan section 4.2 wants a ferrite sheet of 34 x 34 mm and a coil centred under the chip. A chip seated at the edge of a 50 mm body cannot centre a 34 mm zone. A 25 mm inlay (0.20 mm thick) does not fit a 24 mm wide chip |
| 4 | Battery bay 34 x 46 x 8 | 54 x 36.5 x 8.5, behind the lower display and the controls | power-architecture section 9 (Varta LPP 523450 class cell, thickness an ASSUMPTION) |
| 5 | IR window on the 45 degree corner | IR window on the flat top face | An emitter facing 45 degrees off the pointing axis loses most of the 4 to 7 dB margin rf-plan D-RF6 gives at 5 m |
| 6 | Power button on the right edge | Power button on the left edge | The right edge now carries the chip opening |
| 7 | D-pad, Back, Confirm at y 80, 68, 85 from the top | y 86, 79, 95 | The display moved down 22 mm; the controls moved down 6 to 11 mm and stayed in the lower third |
| 8 | Screws near the top right | Screws kept out of the antenna and coil zones | rf-plan: no metal over an antenna (REQ-353) |
| 9 | Two LEDs at the top left | Activity LED on the top-left chamfer; status LED beside it | REQ-256 asks for a dedicated, MCU-driven indicator that apps cannot cover |
| 10 | Confirm: lime ring and cap | Same, plus a magenta ring light (Should) | The ring ties the physical button to the magenta frame of the MCU prompt on screen |
| 11 | Labels "Battle chip", "Battle-chip slot" in renders | "chip", "chip slot" in all design documents | WP-021 finding F-N1. The renders themselves are the lead's files and have not been re-rendered |

## 3. Three concepts (sketches in `concepts-abc.svg`)

| | A Crest (portrait) | B Twin-pad (portrait) | C Landscape grip |
|---|---|---|---|
| Idea | The lead's concept refined: a "forehead" at the top holds antenna, IR and LEDs; display in the middle; controls in the lower third | D-pad centred, Back and Confirm side by side on a low row | Held sideways like a game console: D-pad left, buttons right, display between |
| Size | 110 x 50 x 22 | 114 x 50 x 22 (the controls row adds 4 mm) | 110 x 50 x 22 held sideways |
| One-handed use | Yes. Thumb reaches D-pad and Back; Confirm is a deliberate reach | Yes | No. Two thumbs needed |
| Left-handed use | Reachable but not optimised | Equal reach for both hands | Good |
| Guarded Confirm | Guard 16.6 mm | Guard shrinks to about 12 mm to fit the row | Easy |
| Antenna and IR | Top end: IR points where the device points | Same | Antenna on a short edge; IR on the long edge |
| Fit with the internals | Fits with 2 mm of slack | Needs 4 mm more length | Same internal fit as A |
| Verdict | **Recommended** | Choose this if left-handed use matters to you | Rejected: fails the one-handed rule of the brief |

Matthew picks (DECISIONS NEEDED). Everything below is written for A.

## 4. Form and proportions

### 4.1 Silhouette

Eight-sided outline, 50 x 110 mm: 5 mm 45 degree chamfers at three corners and a 12 mm chamfer at the top right. The big chamfer is the signature and also sits over the Sub-GHz antenna zone, which is plastic only. A lime TPU band runs round the seam at mid-thickness. Front face: dark smoked lens over the display with chamfered corners. Back face: flat, with one marked square (the chip bay and tap area) and four small screw heads kept clear of the RF zones.

### 4.2 Plan budget, top to bottom (y from the top edge, body 110 mm, inside wall 1.8 mm, so inside 1.8 to 108.2)

| y (mm) | What | Source and note |
|---|---|---|
| 0 to 15 | **Zone A**: Sub-GHz antenna and IR, top right 35 mm wide (x 15 to 50). No copper, metal or battery under it | rf-plan 3.3, 8 (ASSUMPTION: 35 x 15) |
| 15 to 25 | Clearance between Zone A and the display frame, 10 mm | rf-plan 3.3 (ASSUMPTION: 10 mm, to be measured on EVT) |
| 17 to 51 | **Zone B**: coil and ferrite, 34 x 34 mm, copper-free (back side). Chip head sits at y 19.8 to 48.2 | rf-plan 4.2, 8 |
| 25 to 77.1 | Display module 35.8 x 52.1 mm (front side) | part-selection-t1 section 6 |
| 29.9 to 72.3 | Window 32 x 42.4 | active area 30.6 x 40.8 plus 0.7 mm margin each side |
| 52 to 106 | **Battery bay**, 54 mm long, behind the lower display and the controls | power-architecture section 9; 2 mm of slack at 110 mm |
| 75 to 97 | D-pad, Back (75.6 to 82.4), Confirm guard (86.7 to 103.3), speaker slots (100 to 105) | front face |

The check: Zone A 15 + Zone B 34 + battery 54 = 103 mm of 104.4 mm inside at 108 mm length, which leaves 1.4 mm and nothing for a cell that is 1 mm longer than the distributor page says. At 110 mm the slack is 3.4 mm. That is why the length goes to the REQ-351 limit. **There is no room left to grow**: any later part that needs length breaks REQ-351.

The D-pad's outer edge (y 75) overlaps the display module's lower edge (y 77.1) by 2.1 mm in plan. The four direction switches sit at about y 79 and 93, clear of the module, so this is an arrangement note for pcb-layout-engineer and mechanical-engineer, not a conflict yet.

### 4.3 Thickness stack (mm from the back face; ASSUMPTION values from the concept and the files above)

| Layer | mm | Total |
|---|---|---|
| Back skin and rails (chip zone) | 0.8 | 0.8 |
| Chip channel (chip 2.6 + 0.3 clearance) | 2.9 | 3.7 |
| Channel floor | 1.0 | 4.7 |
| NFC coil flex, 125 kHz wound coil, ferrite, shelf | 0.2 + 1.6 + 0.3 + 0.3 | 7.1 |
| Main PCB | 1.6 | 8.7 |
| Parts on the front side of the PCB under the display | 1.5 | 10.2 |
| Display adhesive, module, lens gap, lens (1.5 acrylic) | 0.3 + 2.65 + 0.3 + 1.5 | 14.95 |

In the battery zone the stack is back wall 1.6, foam pad 1.6, cell 5.3 plus 0.6 swelling (REQ-354) = 9.1 mm behind the PCB, which gives about 17 to 18 mm with the PCB and the front stack. So 22 mm is a comfortable target, and the concept's 24 mm is the ceiling. The cell thickness (5.3 mm) is an ASSUMPTION until datasheet-researcher reads the drawing; a thicker cell moves the target up.

## 5. Controls and ergonomics

Coordinates are from the top-left of the front view (`layout-t1.svg`). Forces and travels are **[A]** targets pending a switch datasheet.

| Control | Position | Size and form | Force, travel [A] | Feel |
|---|---|---|---|---|
| D-pad | centre (14.5, 86) | 22 mm dish, four raised direction ticks, a domed 7 mm centre (OK). A printed rocker over five SMD tact switches | 1.6 N, 0.25 mm switch travel | Soft and quick; the centre is firmer to tell it from a direction |
| Back | (38.5, 79) | 6.8 mm round cap, 0.4 mm proud | 2.0 N, 0.3 mm | Light click |
| Confirm | (38.5, 95) | 6.4 mm cap inside a 16.6 mm TPU guard ring, opening 9.0 mm | **3.5 N nominal, 3.0 to 4.5 N**, 0.8 mm | The only sharp, heavy click on the device |
| Power | left edge, y 36 to 45.2 | 9.2 x 5 mm oblong, recessed 0.6 mm | 3.0 N | Long press by design |

### 5.1 One-handed use

- Hold: the hand wraps the left edge and the back, the thumb lies across the lower face. Thumb reach is an ASSUMPTION (general ergonomics, not a measured study of Matthew's hand): the D-pad centre is 24 mm from the bottom edge and 14.5 mm from the left edge, so the thumb tip rests on it without stretching; Back is 31 mm from the bottom.
- Confirm is 15 mm from the bottom and 11.5 mm from the right edge. The thumb pad can reach it, but not by accident while navigating; it needs a short, deliberate move to the lower right corner.
- Power on the left edge is pressed by the holding hand's fingers. Nothing on the right edge except the chip opening, so the thumb never presses a side button by accident.
- Left-handed use works but is not optimised: the left thumb crosses to Confirm on the right. Concept B fixes that at the cost of 4 mm of length. A mirrored front shell with the display rotated 180 degrees is a possible later variant (Could).
- Every operation that matters has a screen alternative: nothing needs two hands except inserting a chip, and a chip can be tapped on the back instead.

### 5.2 The guarded Confirm (REQ-252, 159)

REQ-252 asks for a press force of at least 2 N [A: WP-009] and a button below the case surface. This is the design:

| Property | Value | Why |
|---|---|---|
| Actuation force | 3.5 N nominal (3.0 to 4.5 N) [A] | Above REQ-252's 2 N floor; a fingertip rests on a button at well under 1 N, a deliberate press is 3 to 5 N |
| Cap height | 0.5 mm below the surrounding face, 1.5 mm below the top of the ring | "Below the case surface" |
| Ring | Lime TPU (95A [A]), outer 16.6 mm, opening 9.0 mm, 1.0 mm above the face | A flat fingertip bridges the ring and does not reach the cap |
| Cap | 6.4 mm, translucent natural PETG over a magenta LED (Should) | The cap lights while a prompt waits |
| Travel and click | 0.8 mm, tactile snap | The feel differs from every other button so it cannot be pressed by habit |
| Mark | Chamfered-square glyph embossed beside it, repeated in the prompt's footer | One shape, one meaning |

Pocket-carry test (REQ-252, procedure in WP-012): my proposed acceptance values, for compliance with the rule that Confirm "is not pressed in a pocket-carry test": a 12 mm flat probe pressed on the ring at 10 N must not actuate the switch; and 30 minutes of carry in a pocket with keys and coins gives no actuation. These are [A]; WP-012 owns the procedure.

Firmware proposals tied to this part (`ux-flows.md` section 7; they are MCU matters and need the architect): the prompt's 400 ms arming time and press-then-release rule (ui-architecture 8.3), which stop a press already under way from answering a new prompt.

## 6. Chip slot and tap (REQ-200 to 202, 213, 216, 219, 220, 356)

### 6.1 The chip

| Property | Value |
|---|---|
| Size | 41 x 28 x 2.6 mm: a 28 x 28 head over the coil and a 13 x 26 grip tab (`chip-and-slot.svg`) |
| Tag | 25 mm NTAG215-class circular inlay, 0.20 mm thick, antenna 22 mm, in a pocket in the head (ASSUMPTION: part from the gototags page; REQ-208 allows any NTAG215-class tag) |
| Key | A 6 mm chamfer on the leading corner so the chip enters one way only |
| Kinds | Colour, tab shape and an embossed glyph (never colour alone): tool, lime, flat tab; profile, blue, one notch; ability, violet, two notches; key, white, lanyard hole; link, teal, cut corner |
| Making | Printed in PETG with a pause at the layer that closes the tag pocket (MK3 pause), 0.4 mm embossed glyph; 0.8 mm minimum line width |
| Names and art | Original, no Capcom chip names or art (REQ-211) |

### 6.2 The slot

- The bay is an open channel in the back face, entered from the **right edge** at y 19.8 to 48.2, 28.4 mm wide, 38 mm long, with a leading end stop at x 12. The chip face sits flush with the back, so its colour and glyph are visible when it is seated. When it is in, the 13 mm tab stands 3 mm proud of the right edge as a grip, with 45 degree ends so it does not snag a pocket.
- Rails: 1.0 mm lips each side, on a separate flat plate screwed to the back shell, so nothing overhangs during printing. A tunnel under a skin is the fallback (mechanical-engineer's call); it hides the chip face.
- The chip head centres over the coil: tag to coil gap about 2.5 mm (rf-plan wants 3 mm or less). The coil, the ferrite sheet (at least 34 x 34 mm) and the copper-free window in the PCB are the rf-engineer's and pcb-layout-engineer's; the slot just has to hold the chip within 2 mm of the coil centre (rf-plan 4.2).
- Marked tap area: the same square, 32 x 32 mm, outlined by a 0.4 mm groove with corner ticks. A tap on it must read in 99 of 100 tries (REQ-201).
- Feel: insertion force 2 to 4 N [A], a click at the end stop, a detent that holds at 5 N or more [A] so a chip stays in a pocket and in a drop. The detent is a printed PETG flexure; wear is the risk (REQ-356, 5,000 insertions [A]): fall back to a TPU pad if the flexure fatigues. Test with a jig.
- Sensing: a lever or tact switch at the end stop wakes the device on insertion (REQ-213, 219). It must not sit on the antenna or in Zone B copper; a flex tail brings it to the board.
- Contacts (REQ-220, Must): a row of five pads on the chip's leading edge and five spring contacts in the end stop, 1.27 mm pitch, for power, ground, I2C and detect. EVT fits the footprint and the space only. The contacts carry no power (REQ-220), sit behind a 0.6 mm shroud so a coin cannot bridge them, and are ESD-protected (REQ-608). First chips have no pads.
- Left alone, an empty bay has no moving parts to dirty.

### 6.3 Feedback when a chip goes in

1. Within 300 ms: the status LED blinks white once, one short vibration, the `chip_ok` earcon, the companion looks (`ux-flows.md` section 6).
2. The screen shows the chip's first screen in the chip kind's colour.
3. Refusals: two red LED blinks, two short vibrations, `chip_bad`.

## 7. LEDs, indicators and sound

### 7.1 Transmit indicator (REQ-256)

- **Activity LED**: one red LED, not part of the RGB LED, on the top-left chamfer behind a 1.6 x 5 mm slit window cut across the 45 degree face, so it can be seen from the front and from above. Red, steady, on for as long as the device transmits Sub-GHz or IR, emulates or writes NFC, 125 kHz or iButton, or runs a keyboard script. Nothing but the MCU drives it.
- **Screen marker**: the red "TX" marker in the right-hand 40 x 16 px slot of the 16 px system bar, drawn by the MCU (ui-architecture section 4). Apps and the companion cannot draw there (REQ-256 "a screen marker apps cannot cover"). While anything emits, the screen stays at least dim so the marker stays visible.
- Both are on at once, because the LED works with the screen off and the marker works when the LED is out of sight.
- Proposal for electrical-lead (DECISIONS NEEDED): supply the LED from an OR of the switched radio and transmit-enable rails, not from a free GPIO, so a firmware fault cannot transmit without the light. This is a suggestion, not something I could check against the schematic (none exists).

### 7.2 Status LED and the Confirm ring

| Event | Status RGB LED (front, beside the activity slit) | Confirm ring |
|---|---|---|
| Idle | Off (battery) | Off |
| Charging | Cyan, slow breathe | Off |
| Charged | Lime, solid 10 s | Off |
| Charge paused, fault | Amber, double blink every 4 s | Off |
| Low battery (10, 5 percent) | Amber, single blink every 10 s, then every 5 s | Off |
| Chip accepted | White, one blink | Off |
| Chip or action refused | Amber, two blinks | Off |
| Confirm prompt waiting | Off | Magenta, slow breathe, until answered or 15 s |
| First run | Cyan pulse | Off |

Rule: the status LED never shows red or magenta, so it cannot be mistaken for the activity LED or the Confirm ring. Red, magenta and the white prompt panel are MCU-only colours (ui-architecture 8.3); amber is the ordinary warning colour. Silent mode keeps the LEDs and the vibration for warnings (REQ-255, `t1-scripted-navi.md` 6.2).

### 7.3 Sound and vibration

- Sound port: five slots, 1.2 x 5 mm, at y 100 to 105 under the D-pad (x 8.5 to 20.5), driving a speaker or buzzer behind the front shell. A second small vent keeps the sound from being muffled by the lens. Part choice is electrical-lead's.
- Vibration motor: a small coin or bar motor at the bottom of the case, away from the display flex. Patterns: chip accepted, one 60 ms pulse; refusal, two; gate prompt, one 120 ms pulse; low battery, one 200 ms pulse at 10 and 5 percent.
- Earcons are the companion's list (`t1-scripted-navi.md` 7.4); the case just has to let them out.

## 8. Edges and ports

| Face | Feature | Position | Note |
|---|---|---|---|
| Top end | IR window, 14 x 4.4 mm, emitter and 38 kHz receiver behind it | x 22 to 36 | Flat top face, pointing along the axis. Window at least 80 percent transmissive at 940 nm and at most 2 mm thick (rf-plan D-RF6 [A]) |
| Top end | Antenna | corner behind the 12 mm chamfer | Plastic only; pigmented TPU band expected to be acceptable (rf-engineer to confirm), no conductive TPU, no metal paint (REQ-353) |
| Left edge | Power | y 36 to 45.2 | Recessed 0.6 mm |
| Left edge | GPIO header 2 x 9, 2.54 mm | y 56 to 78.9 | Opening 24.5 x 7.5 mm; pins face outward; a tethered TPU plug keeps dust out |
| Right edge | Chip opening | y 19.8 to 48.2, z 0.2 to 3.1 | Section 6 |
| Bottom end | microSD | x 14 | 12 x 2.2 mm opening |
| Bottom end | USB-C | x 25 | 9.2 x 3.6 mm opening; plug clearance of 5 mm (ASSUMPTION) so a thick cable overmould fits |
| Bottom end | iButton contact | x 40 | 6 mm recessed pad; touched, not plugged |
| Bottom-left chamfer | Lanyard slot | corner | 2.5 x 6 mm slot with a 1.6 mm bar, load path through the shell wall, not a screw boss. Position is mechanical-engineer's |

GPIO pins are too small and too many to label on the case in FDM (letters need at least 3 mm). The pinout shows on screen in the GPIO tool, and a printed sticker can sit beside the opening.

## 9. Colour, material and finish (CMF)

| Part | Material and process | Colour | Finish |
|---|---|---|---|
| Front and back shells | PETG, FDM on the MK3 (REQ-352). No carbon-filled or metal-filled filament anywhere (REQ-353) | Graphite 1 `#2B2F36` front, Graphite 2 `#353A44` back (the concept's values) | Outer face printed down on a textured PEI sheet for a matte grain, if Matthew's MK3 has one (ASSUMPTION: unknown) |
| Seam band | TPU 95A [A], lime | Lime `#A8DE2C` (nearest available filament; match by eye) | Smooth |
| D-pad and Back caps | PETG | Graphite 0 `#1C1F25` | Matte, with a polished dish if a vapour smoothing is ever used (not planned) |
| Confirm ring | TPU, lime | `#A8DE2C` | Smooth |
| Confirm cap | Natural PETG, translucent | Natural | Matte underside for even glow |
| Lens | 1.5 mm cast acrylic (hard-coated [A]), chamfered corners, cut or printed in clear | Smoked, about 40 percent transmission [A] | Clear hard coat |
| IR window | IR-pass dark acrylic or similar, 14 x 4.4 x 1.5 mm | Dark red-black | Material and transmission curve to be found (datasheet-researcher); ASSUMPTION: at least 80 percent at 940 nm |
| Light pipes | Clear acrylic or natural PETG, 0.8 mm minimum | Clear | Edge polished |
| Chips | PETG | By kind (section 6) | Matte, 0.4 mm emboss |

Rules:

- Nothing metallic, plated, metallised or carbon-filled over Zone A, Zone B or the IR and LED optics (REQ-353).
- Print orientation (for mechanical-engineer): shells outer-face down so the 45 degree chamfers print as 45 degree overhangs, which need no support; 0.4 mm nozzle, 0.15 to 0.20 mm layers; wall at least 1.6 mm (four perimeters); emboss 0.4 mm high and 0.8 mm wide at minimum. The chip rails are a separate flat plate. TPU parts print flat.
- Brand marks: none yet. The product name comes from the brand step (O-4, REQ-413). The codename "Hardline" is not a product name.

## 10. Printability and fit notes for mechanical-engineer

1. The chip channel under a skin needs a bridge across 28 mm. The open channel with a rail plate avoids it.
2. A flexure detent printed in PETG is a wear item; test 5,000 cycles (REQ-356).
3. The activity LED slit and the status LED need a light pipe through a 1.6 to 1.8 mm wall; a graphite PETG wall of 0.8 mm or more is probably opaque (ASSUMPTION), so the light needs a pipe or a thin window.
4. The Confirm ring is a flexible part around a rigid cap; it needs a captive seat so it does not peel.
5. The TPU band passes over Zone A. rf-plan 3.3 allows plastic only and bars metal, metal-filled and carbon-filled material; plain pigmented TPU is plastic, but rf-engineer should confirm it (ASSUMPTION), and the band is tuned with the shell on.
6. USB-C and microSD openings need real connector drawings; mine are placeholders.

## 11. Requirements trace

| Requirement | How T1 meets it | Where |
|---|---|---|
| REQ-200, 201, 202 | Chip bay with a slot and a 32 mm tap square | Section 6 |
| REQ-213, 219 | End-stop switch wakes the device | 6.2 |
| REQ-216 | Key chip kind with its own tab shape | 6.1 |
| REQ-220 | Reserved five-pad contact row and space | 6.2 |
| REQ-250, 251 | 2.0 in colour display, 430 cd/m2 min backlight (part-selection) | 1 |
| REQ-252 | Guarded Confirm, 3.5 N, below the surface | 5.2 |
| REQ-253 | Not a case matter (MCU) | `ux-flows.md` 1 |
| REQ-255 | RGB LED, vibration, sound port | 7 |
| REQ-256 | Red activity LED plus the system-bar marker | 7.1 |
| REQ-258 | Home grid wraps; three presses | `ux-flows.md` 4 |
| REQ-351 | 110 x 50 x 22 to 24 mm | 1, 4 |
| REQ-352 | PETG, TPU, no glue, heat-set inserts (mechanical) | 9, 10 |
| REQ-353 | No metal or carbon over antennas; Zones A and B | 4, 9 |
| REQ-354 | Battery bay with slack | 4.2 |
| REQ-355 | USB-C, microSD, GPIO open to the outside | 8 |
| REQ-356 | Slot wear test | 6.2 |
| REQ-357, 412, 421 | Original shape; no Capcom or Flipper terms | header |
| REQ-359 | Screws from the back, assumed | 10 |

## 12. Conflicts and open points

For mechanical-engineer (WP-010), to settle between us:

1. The 10 mm display-to-antenna clearance and the 35 x 15 mm Zone A are rf-plan ASSUMPTIONs. They set the 25 mm forehead. If rf-engineer's EVT measurement shows a smaller clearance, the display and controls can move up 4 to 6 mm and the body can shorten.
2. Battery bay: 54 mm long at a 54.2 mm inside, with no slack at 108 mm. The 110 mm length uses the REQ-351 limit entirely.
3. Cell thickness 5.3 mm is unconfirmed; it sets 22 against 24 mm.
4. D-pad cap overlaps the display module in plan by 2.1 mm (section 4.2).
5. The four screws I drew are illustrative. Metal in Zone A or Zone B is not allowed; use positions outside the zones or nylon fasteners.
6. Rail plate versus tunnel (section 6.2).

For rf-engineer and pcb-layout-engineer: the PCB loses a copper-free window under Zone B (34 x 34) and Zone A on top of the 10 mm clearance. That takes about 1,700 mm2 of a 45 x 103 mm board (about 36 percent) and the MCU alone needs about 22 x 22 mm. Board area is the biggest layout risk I can see; a second small board or a longer body may be needed.

For electrical-lead: the activity-LED drive (7.1), the Confirm ring LED, the end-stop switch, the reserved contact row and the lever's flex tail.

For Matthew (via the architect): concept A, B or C; the 110 mm length; the chip's size (41 x 28 mm is bigger than the concept's 24 x 30 mm); whether left-handed use matters; the chip kind colours; the companion's look and name (see `screen-visual-spec.md` section 7); and whether the magenta ring around Confirm is worth one more LED.
