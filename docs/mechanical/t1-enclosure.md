# T1 enclosure (WP-010)

- Owner: mechanical-engineer. Date: 2026-12-02. Phase 2 (Architecture). Status: **proposal for the architecture gate, not a baseline.** Nothing is printed or bought.
- CAD: `mechanical/t1/` (build123d 0.13, one source file per part, parameters in `params.py`). Rebuild and re-check everything with `cd mechanical/t1 && python3 -I build_all.py`. Results land in `mechanical/t1/exports/` (`t1-metrics.json` has every number below).
- Companion: `docs/mechanical/t1-board-outline.md` (board outline, holes, keep-outs, height limits) and `mechanical/t1/exports/t1-board-outline.dxf`.
- Layout source: `design/t1/industrial-design.md` (WP-009, read as it was on 2026-12-02; it is still being revised). Where I moved something away from it the reason is in section 10.
- How facts were read: the Orient display datasheet through a WebFetch summary of the mirror https://cdn.eicom.ru/media/PDF/8048942.pdf (outline p4 section 1.2 and p6 drawing: 35.80 +/-0.2 x 52.10 +/-0.2 x 2.65 +/-0.3 mm, active area 30.60 x 40.80, FPC on the bottom side, weight 9 g). The Varta cell from https://cpc.farnell.com/varta/56457-201-016/rechargeable-batt-1ah-3-7v-li/dp/BT07248 (width 34.5, depth 52, weight 20 g, **no thickness**). The Varta datasheet link on that page (https://www.farnell.com/datasheets/3770113.pdf) was blocked in this session, so the cell thickness is still an ASSUMPTION. Everything else is from repo files named in the text or marked ASSUMPTION.

## 1. Answer

| Question | Answer |
|---|---|
| Does T1 meet REQ-351 (110 x 50 x 28 mm, 150 g, Should)? | **Yes with margin.** Overall 50.0 x 110.0 x 24.15 mm (23.15 mm body, plus 1.0 mm for the Confirm guard). About 109 g estimated. If the cell turns out to be 7.5 mm thick instead of 5.3, the body grows to 25.5 mm (26.5 with the guard) and the mass to about 117 g: still inside |
| Does the bigger Varta cell break the Should? | No. The 54 x 36.5 mm bay fits in the 105 mm board length with the coil zone and antenna zone (section 3). The risk is the cell **thickness**, not its length |
| Is everything printable on the MK3 without supports? | Yes for all 13 parts in the orientation of section 8. One 0.8 mm overhang in the TPU band and a 4.4 mm counterbore bridge are the only exceptions, both small |
| Do the exports open and hold water? | All 13 printed parts are single valid solids and their STL meshes are watertight (section 9) |
| What still does not fit? | Four layout conflicts between WP-009's positions and the board (section 11): GPIO header against the display, microSD against the D-pad switch, the speaker slots against the microSD, and the coil zone against copper under the display. Plus two mechanisms that are specified but not yet designed: the chip detent and the five slot contacts |

## 2. Layout used

The 45 x 105 mm board sits inside a 49.2 x 109.2 mm shell. The TPU band adds 0.4 mm on each side, so the finished body is 50.0 x 110.0 mm. Positions follow WP-009 (its `y from top` values map to `y_b = 107.5 - y`).

| Side | What | Where (board frame, mm) |
|---|---|---|
| Top end | Zone A, Sub-GHz antenna and IR emitter and receiver | x 10 to 45, y 92.5 to 105 (35 mm wide, 15 mm from the body edge as WP-009 counts it) |
| Top end | IR window 14 x 4.9 mm in the flat end wall | x 26.5 |
| Front | Display, 35.8 x 52.1 mm, window through a 40 x 48.4 lens | y 30.4 to 82.5 |
| Front | D-pad 19 mm, Back, Confirm with 16.6 mm guard | (12, 18.5), (36, 24.8), (36, 12.5) |
| Back | Battery bay 36.5 x 54 mm | y 1 to 55 |
| Back | Chip slot, coil carrier, ferrite zone 34 x 34 mm | y 56.7 to 90.7, centre (23.5, 73.7), slot opens in the right wall |
| Left wall | GPIO 2 x 9 socket, power button | y 40.05, y 66.9 |
| Bottom end | USB-C, microSD, iButton contact | x 22.5, x 11.5, x 37.5 |

## 3. Stack-up (z measured from the back face)

Every layer, in order. Source column: D = datasheet or vendor page read, R = repo file, A = ASSUMPTION.

| z from to (mm) | Layer | Thickness | Source |
|---|---|---|---|
| 0 to 1.6 | Back wall | 1.6 | design (rule: at least 1.2) |
| 1.6 to 4.8 | **Battery column:** foam pad 1.6, then cell 5.3 (3.2 to 8.5), then swelling reserve 0.6 (to 9.1) | 7.5 | foam R (concept), cell thickness A, swelling REQ-354 (10 %, rounded up to 0.6) |
| 1.6 to 4.8 | **Chip column:** chip channel (chip 2.6 plus 0.6 play) | 3.2 | chip thickness R (WP-009 6.1) |
| 4.8 to 6.0 | Coil carrier plate | 1.2 | design |
| 5.8 to 6.0 | NFC antenna flex in a 0.2 mm pocket | 0.2 | WP-015 line 14 size, thickness A |
| 6.0 to 10.0 | 125 kHz wound coil, held by four posts | 4.0 | rf-plan section 5 ("3 to 4 mm"), upper end used |
| 10.5 to 10.8 | Ferrite sheet, stuck to the PCB underside (the 0.3 mm gap to the coil takes tolerance) | 0.3 | rf-plan 4.2 |
| 9.1 to 10.8 | Battery column: 0.5 clearance, then PCB underside components up to 1.2 mm | 1.7 | design |
| **10.8 to 12.4** | **PCB** | 1.6 | A (standard 4-layer, WP-015) |
| 12.4 to 17.8 | Space under the display for top-side parts (header 5.08, inductors, MCU 1.6) | 5.4 | set by the 2 x 9 header (WP-009 left edge) |
| 17.8 to 20.45 | Display module | 2.65 +/-0.3 | D (datasheet p4, p6) |
| 20.45 to 20.85 | Gap, plus 0.5 mm foam frame compressed to 0.4 | 0.4 | design |
| 20.85 to 21.85 | Cover lens, 1.0 mm acrylic | 1.0 | A (WP-009 section 9 lists laser-cut acrylic) |
| 21.85 to 21.95 | Lens play | 0.1 | design |
| 21.95 to 23.15 | Front lip over the lens | 1.2 | design |
| **0 to 23.15** | **Body** | **23.15** | |

```mermaid
flowchart TB
  subgraph FRONT["Front, z 12.4 to 23.15"]
    L["lip 1.2"] --> LE["lens 1.0 + 0.1"] --> G["gap 0.4"] --> D["display 2.65"] --> C["parts under display 5.4"] --> P["PCB 1.6 (top face = seam z 12.4)"]
  end
  subgraph BACK["Back, z 0 to 10.8"]
    P --> F["ferrite 0.3 / battery side parts 1.2 + 0.5"] --> LF["LF coil 4.0 or cell 5.3 + swell 0.6"] --> PL["plate 1.2 + flex 0.2 or foam 1.6"] --> CH["chip 2.6 + 0.6 or (cell column)"] --> BW["back wall 1.6"]
  end
```

Both back columns land on the same PCB underside height, 10.8 mm (battery column 10.8, coil column 10.8), so one flat board serves both.

### 3.1 Length budget (why the body is 110 mm)

Back side, along the board's 105 mm: Zone A 12.5 (measured from the board edge, see DECISIONS NEEDED 7) + carrier plate 34.4 + the bay's top end stop 1.2 + battery bay 54 = 102.1 mm, so the slack is 2.9 mm (1.0 at the bottom end, 0.3 behind the bay, 1.6 in front of Zone A). On a 108 mm body there would be about 0.9 mm. If Zone A has to be 15 mm of PCB the slack falls to 0.4 mm. This agrees with WP-009 section 4.2.

### 3.2 Worst-case cell

| Cell thickness | PCB underside | Body T | With Confirm guard | Mass |
|---|---|---|---|---|
| 5.3 mm (sibling part, ASSUMPTION) | 10.8 | 23.15 | 24.15 | about 109 g |
| 6.4 mm (Varta 56456 701 099, power-architecture section 9) | about 12.0 | about 24.3 | about 25.3 | about 112 g |
| 7.5 mm (same footprint scaled to 1,400 mAh, my arithmetic) | 13.15 | 25.5 | 26.5 | about 117 g |

All three stay under the 28 mm limit. The datasheet title (LPP 503759) and the page footprint (34.5 x 52) disagree, so the real thickness must be read from the drawing (datasheet-researcher, DECISIONS NEEDED 3).

## 4. Size and mass against REQ-351

| Item | Value | Limit | Verdict |
|---|---|---|---|
| Length x width, band included | 110.0 x 50.0 mm | 110 x 50 | at the limit; no feature outside the band: the power cap is recessed 0.6 mm, the chip tab is removable |
| Thickness, guard included | 24.15 mm (worst-case cell 26.5) | 28 | 3.85 mm spare (1.5 mm in the worst case) |
| Mass | 108.8 g | 150 | 41 g spare |

Mass table (`t1-metrics.json`): printed parts 36.1 g (solid upper bound; real prints at 20 to 25 % infill will be lighter, about 28 g), display 9.0 g (datasheet), cell 22.5 g (page 20 g, datasheet sheet 25 g per power-architecture 9), PCB with parts 22 g (A), lens 2.6, IR window 0.3, ferrite flex and coil 5.0 (A), foam 0.8 (A), inserts and screws 2.0 (A), GPIO socket, USB-C and microSD 3.5 (A), switches, speaker and motor 3.5 (A), wiring 1.5 (A). Filament densities: PETG 1.27, TPU 1.21 g/cm3 (A, typical values; not read from a spool datasheet).

## 5. Parts and fasteners

| Part | File | Material | Notes |
|---|---|---|---|
| Front shell | `front_shell.py` | PETG | lens pocket and lip, display wedges and end rims, four insert bosses, button holes, five sound slots, status LED hole, U-notches at the seam for USB-C, microSD, GPIO, power, IR and the activity LED slit |
| Back shell | `back_shell.py` | PETG | PCB seats, battery ribs and stops, chip rails with pegs and end stop, seam tongue, tap groove, iButton opening |
| Coil carrier | `coil_carrier.py` | PETG | plate over the chip channel, upright closing the wall notch, flex pocket, four coil posts |
| Bumper band | `bumper_band.py` | TPU 95A [A] | 0.4 mm belt, 5 mm tall, plus a 0.6 mm flange clamped in the seam gap; cut at every port |
| D-pad petals x 4, centre | `btn_dpad.py` | PETG | one flange and one post each |
| Back, Confirm | `btn_round.py` | PETG | |
| Confirm guard | `confirm_guard.py` | TPU | three mushroom pegs, no glue |
| Power cap | `btn_power.py` | PETG | |

Bought, not printed: 4 x M2 heat-set inserts (hole 3.0 x 4.5 deep, ASSUMPTION: confirm on a coupon), 4 x M2 x 14 pan-head screws (A), 1.0 mm acrylic lens 40 x 48.4 with the black mask (WP-009 section 9), IR-pass window about 14.4 x 5 x 1.5 (WP-009: 14 x 4.4 x 1.5), 1.6 mm foam pad about 30 x 44, 0.5 mm foam frame for the lens, two 3 mm foam strips for the display (section 7).

Assembly order: foam and cell into the back-shell bay; carrier plate on the rails with the flex and coil in place; PCB with ferrite onto the back-shell seats; front shell (with lens, gasket, display and button caps already seated from the inside) over the board; band slid over the seam before the shells meet; four screws from the back into the inserts. A screwdriver is the only tool (REQ-359).

## 6. Clearances and tolerances

| Interface | Nominal | Basis |
|---|---|---|
| PCB edge to inside wall | 0.5 per side | print +/-0.2, PCB outline +/-0.2 (A) |
| Button cap to hole | 0.2 per side | MK3 PETG, to be proved on the coupon |
| Lens to pocket | 0.15 per side, 0.1 in height | |
| Display to rim | 0.2 per side (datasheet outline +/-0.2) | datasheet p6 |
| Display to lens | 0.4 air, 0.1 at the datasheet's +0.3 thickness limit | |
| Chip to channel | 0.4 each side, 0.3 above and below | chip 28 x 28 head, 26 x 13 tab |
| Carrier peg to hole | 0.6 pin in 0.8 hole | |
| Tongue to recess | 0.1 outside, 0.2 at the top | |
| Seam gap | 0.6, filled by the TPU flange | |

Wall rules and the places they are not met: walls 1.6 (rule 1.2). Exceptions, each flagged for the print coupon: the seam tongue is 0.7 mm thick and 1.0 tall (it is a locator, not a structural wall); the front insert bosses have a 1.0 mm wall around the 3.0 mm hole (boss radius 2.5 is capped by the display rim, 0.2 mm clear); the TPU belt is 0.4 mm (one perimeter). Fasteners: M2 screws into inserts, never into bare plastic (REQ-352).

## 7. Mechanisms

### 7.1 Battery bay (REQ-354)

Bay 36.5 x 54 mm, floor foam 1.6 mm, ribs 1.2 mm thick in two segments per side (open gaps at the bosses), end stops 1.2 mm, a 13 mm lead exit in the top stop. The cell is 34.5 x 52 mm, so it has 1.0 mm of play per side and 1.0 mm at each end; the PCB underside is 1.7 mm above the swollen cell face (0.5 clearance plus up to 1.2 mm of component height). No edge inside the bay is sharp: ribs and stops are flat-topped and the cell never touches the PCB parts. Drop retention: the ribs and stops limit sideways travel to 1.0 mm; the PCB and its 1.2 mm part limit stop vertical lift; the foam supports the cell and absorbs the swelling. Not analysed: the 1 m drop (REQ-605 is verified by test). Open: where the cell leads reach the PCB (DECISIONS NEEDED 6).

### 7.2 Chip slot, wear plan and what is not done (REQ-202, 220, 356)

- Slot: a closed channel under a 1.6 mm back skin (WP-009 section 6.2's fallback "tunnel under a skin"; its preferred open channel with the chip face flush is DECISIONS NEEDED 2). Opening 28.8 x 3.2 mm in the right wall, 31.4 mm deep to the end stop. The chip is 41 x 28 x 2.6 (head 28 x 28 over the coil, grip tab 13 x 26), so about 3.4 mm of the tab stays outside when seated.
- Tag-to-coil distance: chip top at z 4.5 to carrier underside 4.8, plate 1.2 and flex 0.2: about 1.7 mm to the NFC coil (rf-plan: 3 mm or less; WP-009 expected 2.5 mm).
- Why the carrier is a separate flat plate: the 31 mm roof of the channel would otherwise be a bridge. The plate prints flat, rests on two rails with four pegs, and carries an upright that fills the wall notch above the chip. The notch is open at the seam, so the back shell has no bridge either.
- **Wear plan (REQ-356, 5,000 insertions, A):** the sliding faces are the bed-printed underside of the carrier plate and the bed-printed floor of the back skin, both printed against the smooth sheet, with 0.3 mm of vertical play so the chip does not squeeze. Prediction: PETG on PETG wears slowly at this load, but nothing here is measured. Test (test-engineer): a motor-driven rig, 5,000 cycles at 20 cycles per minute with a PETG chip, measure channel height and chip width before and after on three samples; pass if the channel grows by less than 0.2 mm, the chip still enters with 4 N or less and is held by the detent at 5 N or more. Fallback if it fails: a 0.3 mm PTFE or TPU liner on the plate and floor, or a metal leaf-spring detent on the end stop.
- **Not done:** the detent (WP-009: a printed PETG flexure holding 5 N or more) and the five spring contacts of REQ-220 in the end stop (1.27 mm pitch). The end stop is 1.2 mm thick, too thin for a contact block; it must grow to about 4 mm and the PCB needs a flex or pogo path to the contacts. The contact keep-out is in the DXF; the contact design waits for security-engineer (WP-011, F49) and electrical-lead. Until the detent exists the chip is held by friction only, so REQ-202's "holds a chip" is unproven.
- Marked tap area: a 0.4 x 0.4 mm groove square, 32 x 32 mm, on the back face. A groove this narrow bridges on the first layer, which a recessed pad would not.

### 7.3 Buttons (REQ-252)

| Button | Cap | Stroke | Force target | Mechanism |
|---|---|---|---|---|
| D-pad | four 90-degree petals, outer radius 9.5 | 0.2 gap plus 0.3 switch travel = 0.5 | 1.6 N switch (WP-009) | one post per petal over a switch at radius 7.0 |
| Centre | 7 mm | same | firmer switch (WP-009) | centre post |
| Back | 6.8 mm | same | 2.0 N | |
| Confirm | 6.4 mm, 0.4 below the face, in a 1.0 mm proud guard (opening 9.0) | switch stroke 0.8 (WP-009) | **3.5 N nominal, 3.0 to 4.5** (REQ-252 floor 2 N) | post to the switch; the guard ring is TPU |
| Power | 9.2 x 4.8 mm, recessed 0.6 | switch stroke | 3.0 N (WP-009) | side-push switch face at x_b = 0.2 |

Each cap is held by a flange 0.6 mm wider than its hole, pressed against the wall's inside face by the switch spring. Rest gap to the switch top is 0.2 mm (SW_PRE) so a loose cap rattles by that much and no more. The tact-switch height (2.5 mm) is an ASSUMPTION; the post length follows `params.py` if the part is different. A 4.5 N press on the Confirm switch bends a 45 mm wide, 1.6 mm FR4 board by about 0.02 mm over a 40 mm span (my arithmetic, E 20 GPa assumed), so no back-shell post is needed there; the cell is behind it.
The D-pad is four separate petals, not WP-009's single rocker, because a rocker needs a pivot and a clearance study that I could not do in this task. Look: the gaps between petals are 2.4 mm.

### 7.4 Display retention

The display is located by the front shell: two end rims and two long-side wedges, all joined to the shell ceiling, with a 45 degree shoulder under the lens frame. It is pushed forward against the lens gasket by two 3 mm foam strips on the PCB (keep-out in the DXF). **Risk:** the 5.4 mm gap needs soft foam about 5.8 mm thick, and its compression set over time is not known. Fallback: four snap hooks on the long wedges (strain in a 4.35 mm arm 1.2 mm thick and 0.5 mm of engagement is about 4 to 7 percent, my arithmetic, which is at or above PETG yield, so hooks need a test first). A thinner gap is possible if the 2 x 9 header moves: the gap would then be 2.0 mm and the body 19.75 mm.

## 8. Printing on the MK3 (offline, SD card)

Files: `exports/3mf/t1-plate-petg.3mf` and `t1-plate-tpu.3mf` hold the parts already face-down; press Arrange in PrusaSlicer because the plate coordinates are only a convenience. `exports/stl/<part>.stl` are single parts in print orientation. G-code is not shipped: slice in PrusaSlicer for the MK3, write to the SD card.

| Part | Orientation | Supports | Print size (mm) |
|---|---|---|---|
| Front shell | front face on the bed | none | 49.2 x 109.2 x 10.75 |
| Back shell | back face on the bed | none (counterbore floors bridge 4.4 mm) | 49.2 x 109.2 x 13.7 |
| Coil carrier | chip-side face on the bed, upright rising | none | 40.6 x 34.4 x 7.3 |
| D-pad petals, centre, Back, Confirm | top face on the bed, flange then post rising | none | up to 13.1 x 6.6 x 8.85 |
| Power cap | outer face on the bed | none | 5.2 x 11.2 x 1.6 |
| Bumper band | flat | none | 50.0 x 110.0 x 5.0 |
| Confirm guard | ring face on the bed, pegs rising | none | 16.6 x 16.6 x 3.2 |

PETG starting settings (ASSUMPTION: Prusa's generic PETG profile on a 0.4 mm nozzle, not yet printed or tuned): layer 0.2 mm (0.15 mm for the caps), 4 perimeters on the shells (1.6 mm wall is 4 lines of 0.45 mm), 3 perimeters elsewhere, 5 top and 4 bottom layers, infill 20 % gyroid (shells), 40 % on the carrier and caps, nozzle 240 degrees C (first layer 240), bed 85 degrees C, fan 30 to 50 %, outer perimeter 40 mm/s, no brim (use a 3 mm brim only if the shells lift at the corners), no ironing. TPU 95A [A]: 0.2 mm layers, 1 perimeter, 0 % infill, 225 to 230 degrees C, bed 50 degrees C, 20 mm/s, no retraction or 1 mm at most, fan 50 %.
Filament choices: PETG, natural or tinted, no carbon, metal or glitter fill anywhere (REQ-353; nothing conductive near Zone A or Zone B). The IR window and lens are not printed.

**ASA on an open-frame MK3 (F33).** ASA needs a 100 to 110 degrees C bed, little draught and an enclosure to stop warping on a 109 mm shell, and it releases styrene fumes that call for ventilation. The open-frame MK3 has none of that unless a tent is added. PETG is the default and nothing in T1 needs more: the hottest internal point is a regulator junction (power-architecture section 7, ASSUMPTION: 85 degrees C at 50 degrees C inside), and no part touches the shell except the PCB seats. PETG heat softening is near 80 degrees C [A: generic figure, not a spool datasheet]; if a bring-up test shows the shell near a regulator above 70 degrees C, the fix is copper area and spacing, not ASA. Choose ASA only for a later T2 or T3 case beside a heatsink, with an enclosure for the printer.

Thermal note for T1 (my arithmetic, h = 10 W/m2K and 0.014 m2 of outside area, both ASSUMPTION): the P2 average of 0.22 W (power-budget) warms the shell by about 1.5 K, far under REQ-603's 45 degrees C. The charging-plus-all-tools corner is seconds long and not a steady state.

## 9. Checks run (build_all.py, 2026-12-02)

| Part | Material | Volume (CAD) mm3 | Volume (STL) mm3 | Mass (solid) g | Bounding box in print pose, mm | Valid solid, watertight |
|---|---|---|---|---|---|---|
| front_shell | PETG | 9,967 | 9,967 | 12.7 | 49.2 x 109.2 x 10.75 | yes, yes |
| back_shell | PETG | 14,780 | 14,780 | 18.8 | 49.2 x 109.2 x 13.7 | yes, yes |
| coil_carrier | PETG | 1,783 | 1,783 | 2.26 | 40.6 x 34.4 x 7.3 | yes, yes |
| bumper_band | TPU | 631 | 631 | 0.8 | 50.0 x 110.0 x 5.0 | yes, yes |
| dpad_petal (x4) | PETG | 168 each | 168 | 0.21 each | 13.1 x 6.6 x 8.85 | yes, yes |
| dpad_centre | PETG | 162 | 162 | 0.21 | 8.2 x 8.2 x 8.85 | yes, yes |
| btn_back | PETG | 155 | 155 | 0.20 | 8.0 x 8.0 x 8.85 | yes, yes |
| btn_confirm | PETG | 101 | 101 | 0.13 | 7.6 x 7.6 x 7.65 | yes, yes |
| confirm_guard | TPU | 167 | 167 | 0.20 | 16.6 x 16.6 x 3.2 | yes, yes |
| btn_power | PETG | 79 | 79 | 0.10 | 5.2 x 11.2 x 1.6 | yes, yes |

(`t1-metrics.json` has the exact values, including the carrier's.) Watertight means `trimesh` reports a closed, consistently wound mesh for the STL; the 3MF files were written through lib3mf, which rejected invalid meshes while I was fixing the CAD, so the ones that exist passed its check. The STEP files and the zip containers were read back without error; no slicer was run (none on this machine), so slicing is the first thing to do on Matthew's PC.

Interference check: 13 printed parts and 33 reference bodies (PCB, display, lens, cell, foam, chip, ferrite, flex, coil, USB-C, GPIO socket, microSD, switches, screws) tested pairwise in the assembled pose. One overlap remains, between the microSD reference body and the D-pad south switch (25.8 mm3): it is a layout conflict between WP-009 positions (section 11), not a CAD fault. An overhang scan of each print-pose STL found no face steeper than 45 degrees above the bed apart from the 45 degree chamfers (exactly at the limit), the counterbore floors (bridge 4.4 mm), the display wedge shoulders (exactly 45 degrees), the 4.4 mm bridge and the TPU flange (0.8 mm overhang: print the first band as a test and add a 45 degree underside if it droops).

Problems the checks found and I fixed: D-pad petal holes had no tangential clearance; the display end rims were joined to the lens frame by 0.1 mm; the long display rim bars would have printed as 50 mm bridges (replaced by wedges); the coil ring floated over the flex pocket (replaced by four posts through holes in the flex); the carrier plate cut into the battery end stop; the Back flange hit the display rim; and the seam tongue hit the front bosses.

## 10. What changed from the concept and from WP-009

| # | Concept (lead) or WP-009 | This design | Why |
|---|---|---|---|
| 1 | Body 108 x 50 x 24 (concept); 110 x 50 x 22 (WP-009) | 110 x 50 x 23.15 | the 2 x 9 socket is 5.08 mm tall, so the display must sit 5.4 mm above the PCB; with the display 2.0 mm up the body would be 19.75 mm |
| 2 | Wall 1.8 | 1.6 | width budget: 50 - 2 x 0.4 band - 2 x 1.6 wall - 2 x 0.5 gap = 45.0 mm board |
| 3 | Band 1.65 mm thick at the seam | 0.4 mm belt with a clamped 0.6 mm flange | keeps the width at 50.0 mm and holds with no glue |
| 4 | Lens recessed from the front | lens captured from the inside behind a 1.2 mm lip | no glue, retained by the lip and the gasket; the lens is 40 x 48.4 instead of 40 x 54 |
| 5 | Slot box with a 3 mm proud chip, shelf 20.6 mm wide | 41 x 28 chip with a 13 mm tab (from WP-009), 28.8 mm wide channel, separate carrier plate | a 34 mm ferrite cannot be centred under a 24 mm chip at the edge of a 45 mm board; the tab solves it |
| 6 | Ferrite 20 x 30 | 34 x 34 on the PCB underside | rf-plan 4.2 |
| 7 | Bay 34 x 46 x 8 | 36.5 x 54 x 9.1 | power-architecture section 9 |
| 8 | Slot low on the right edge | slot at the upper back, coil behind the display | WP-009 |
| 9 | IR on the 45 degree corner (concept), flat top (WP-009) | flat top end wall | WP-009 |
| 10 | D-pad radius 11 at y_b 21.5, Back at y_b 28.5 | radius 9.5 at y_b 18.5, Back at 24.8 | the radius-11 dish and the Back flange cut into the display rim and lens frame; see 11 |
| 11 | D-pad single rocker | four petals and a centre cap | a rocker pivot is not designed |
| 12 | Four screws from the back, M2 x 20 | M2 x 14 | thinner body |

## 11. DECISIONS NEEDED and open conflicts

1. **GPIO header against the display (architect, industrial-designer, electrical-lead).** The 2 x 9 socket (8.5 mm deep, 5.08 mm tall) on the left wall at y_b 28.6 to 51.5 sits under the display's left edge (x_b 4.6 to 8.5). I cleared it by raising the display 5.4 mm, which costs 3.4 mm of thickness and leaves the display held by foam (7.4). Alternatives: a 2 x 8 socket on the bottom end; move the display 3.9 mm to the right (leaves 0.7 mm on that side, not enough for the rim and wall); or lose the dedicated left-wall header and use a 1.27 mm pitch header.
2. **Chip channel (industrial-designer).** WP-009 prefers an open channel with the chip face flush to the back. I built the closed channel (WP-009's fallback) because the open one needs a separate screwed lip plate that I have not designed.
3. **Cell thickness (datasheet-researcher).** Read the Varta drawing (https://www.farnell.com/datasheets/3770113.pdf was blocked here) and tell me the thickness. 5.3 mm is a guess from the sibling part.
4. **microSD, D-pad south switch and the speaker slots overlap (industrial-designer, pcb-layout-engineer).** WP-009 puts microSD at x 14 from the left on the bottom end, the D-pad at x 14.5, and the sound slots at x 8.5 to 20.5, y 100 to 105 from the top: all three in the same lower-left 20 x 15 mm. Move the slots right of x_b 23 or the microSD to the bottom-right (where USB-C is) or accept a smaller D-pad.
5. **Coil zone against copper (rf-engineer, pcb-layout-engineer).** The coil zone (34 x 34 mm) sits behind the upper display, so the display and its metal frame are 3.6 to 10 mm in front of the ferrite and the zone's top side holds display-side parts. rf-plan wants it copper-free on all layers (preferred, not required). With the ferrite between, the loss should be modest, but TDK's table (rf-plan 4.2) says metal behind a sheet still cuts range by 39 to 59 percent. rf-engineer to decide what is acceptable; it also affects the slot contacts, which sit inside the zone.
6. **Battery leads and connector (power-engineer, electrical-lead).** The connector must be 1.2 mm tall or less (underside limit), or the bay deepens. A wire exit 13 mm wide is in the top end stop; where the leads land on the PCB is not defined.
7. **Antenna zone measured from the body edge (rf-engineer).** WP-009 counts the 15 mm of Zone A from the body edge, so the PCB zone is 12.5 mm. rf-plan 3.3's 35 x 15 is an ASSUMPTION; if it means 15 mm of PCB, the display and the carrier move down by 2.5 mm and the length budget (3.1) drops to a slack of 0.4 mm, with no room for a longer cell.
8. **TPU band and ports (industrial-designer).** The belt is cut at every port, so it is five strips joined by a 2 mm strap below the seam.
9. **Display retention (architect).** Foam strip or snap hooks (7.4); needs a prototype to choose.
10. **Detent and contacts (architect to assign).** Not designed (7.2).

## 12. Requirements trace

| REQ | Status |
|---|---|
| 202, 220 | channel and keep-out done; detent and five contacts open (7.2) |
| 350 | printed, MK3, PETG; no glue |
| 351 | met with margin (section 4) |
| 352 | PETG, no glue, heat-set inserts, no supports on any part (one 0.8 mm TPU overhang) |
| 353 | no printed metal, metal-filled or carbon-filled part anywhere; no screw or insert inside Zone B (nearest: M2 at x_b 43.2, y_b 40, 17 mm below it) or Zone A; the M2 at (1.8, 95.5) is 8 mm from Zone A's edge, which rf-engineer should confirm |
| 354 | swelling 0.6 mm reserve, no pressure points, ribs and stops; drop test open |
| 355 | USB-C, microSD, GPIO open to the outside |
| 356 | wear plan written, not measured |
| 359 | screwdriver only, two-part shell, board lifts out |
| 600 to 609 | 602, 604: nothing in the materials limits them (PETG, A); 603: about 1.5 K shell rise on the P2 average; 605: test |

## 13. Assumptions list

Cell thickness 5.3 mm; chip thickness 2.6 mm; LF coil 28.5 x 4.0 mm; NFC flex 30 x 30 x 0.2 with four 2.4 mm holes; tact switch height 2.5 mm; connector sizes (USB-C 8.94 x 7.3 x 3.26 mm, microSD 12 x 15 x 1.9, 2 x 9 socket 22.9 x 8.5 x 5.08); the USB-C front 1.2 mm past the board edge; M2 insert hole 3.0 mm; PETG and TPU properties and print settings; PCB 1.6 mm and 4-layer; lens and window materials; the display's active area centred in its outline (the datasheet drawing labels the centre but gives no edge offsets in the part I could read; the lens opening is 3.5 mm bigger than the active area on every side, so a 2 mm shift does no harm); display FPC length (not in the part I read).
