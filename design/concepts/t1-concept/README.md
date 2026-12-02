# T1 concept renders

**Status:** concept for discussion (Phase 1), made by the lead session so Matthew can see the device before any CAD is final. industrial-designer and mechanical-engineer own the real design from Phase 2 and may replace any of it. Nothing here is a design baseline.

## Renders

| File | Shows |
|---|---|
| `renders/t1-hero.jpg` | Finished T1, front and back, with battle chips |
| `renders/t1-six-views.jpg` | Six views, numbered features, overall dimensions |
| `renders/t1-parts.jpg` | Every part of one T1 on a 10 mm grid |
| `renders/t1-exploded.jpg` | Exploded stack with every part labelled |
| `renders/t1-assembly-steps.jpg` | Six bench assembly steps |
| `renders/tier-lineup.jpg` | T1, T2 and T3 bodies to scale |
| `renders/tier-lineup-back.jpg` | T2 and T3 from the back and side: push-to-talk, mic mute, nano-SIM tray, M.2 service cover, heatsink |

## What the concept follows

| Requirement | How the concept meets it |
|---|---|
| REQ-351 size | T1 108 × 50 × 24 mm (target ≤ 110 × 50 × 28); T2 134 × 66 × 28 (≤ 140 × 70 × 32); T3 156 × 74 × 38 (≤ 160 × 75 × 42) |
| REQ-357 original design | 45° chamfered "hard line" corners, graphite shells, lime TPU bumper band; no Capcom PET or Flipper shapes, logos or trade dress |
| REQ-252 controls | 5-way D-pad, back, power, confirm button recessed inside a TPU guard ring |
| REQ-202 chip slot | Side slot in the back shell over the NFC and 125 kHz coils; the chip stops 3 mm proud for a grip |
| REQ-352 printing | Two printed shells, heat-set inserts, no glue |
| REQ-353 antennas | No metal over the coil flex or the top-right Sub-GHz and IR corner (marked keep-out on the PCB art); a 0.3 mm ferrite sheet on a printed shelf sits between the coil and the PCB copper so the board does not detune it |
| REQ-354 battery bay | Side ribs, an end stop and a 1.6 mm foam pad hold the cell in a drop; the pad compresses as the cell swells |
| REQ-551 test points | Labelled test points for every rail and for I2C, SPI and UART (TP1 to TP12 on the PCB art) |
| REQ-355 access | USB-C, microSD and the 18-pin GPIO header open to the outside |
| REQ-359 repair | Four M2 screws from the back; boards and battery come out with a screwdriver |
| REQ-252, 257, 453 (T2, T3) | Push-to-talk and a hardware mic mute on the left side; a third LED above the screen lights whenever a microphone is on |
| REQ-110, 355, 260, 358 (T3) | Nano-SIM tray on the left side, one-screw M.2 service cover on the back, 3.5 mm headset jack on top, passive aluminium heatsink |
| REQ-261 (T3, Should) | Touchpad not modelled; waits on question Q7 |

## Mass estimate (T1)

About 106 g against the 150 g limit in REQ-351. Volumes come from the closed meshes (`metrics` view); printed parts are counted solid, so they are an upper bound.

| Part | g | Basis |
|---|---|---|
| Front shell | 11.5 | PETG 1.27 g/cm³ |
| Back shell with ribs and shelf | 19.2 | PETG 1.27 g/cm³ |
| Bumper band and guard | 1.4 | TPU 1.21 g/cm³ |
| Button caps | 2.2 | PETG |
| Lens and IR window | 2.3 | acrylic 1.19 g/cm³ |
| Inserts and screws | 3.5 | brass 8.5, steel 7.9 g/cm³ |
| Ferrite sheet, foam pad, antenna flex | 1.5 | ASSUMPTION: 3.2, 0.3, 1.6 g/cm³ |
| Display module | 10.0 | ASSUMPTION |
| Main PCB, assembled | 19.3 | ASSUMPTION |
| USB-C, microSD and GPIO parts | 3.0 | ASSUMPTION |
| Battery | 30.0 | ASSUMPTION |
| Wiring and adhesive | 2.0 | ASSUMPTION |
| **Total** | **105.8** | |

## Assumptions (to be replaced by datasheets in Phase 2)

- ASSUMPTION: 2.0 in IPS display, module about 36 × 50 × 2.5 mm (screen size is open question Q5).
- ASSUMPTION: Li-ion pouch about 34 × 46 × 8 mm, with 2 mm left for swelling (REQ-354 asks for at least 10 % of the cell's thickness).
- ASSUMPTION: battle chip 24 × 30 × 2.6 mm, keyed by one 6 mm corner chamfer.
- ASSUMPTION: M2 heat-set inserts (3.2 mm outside diameter, 4 mm long) and M2 × 20 screws.
- ASSUMPTION: ferrite sheet 20 × 30 × 0.3 mm and foam pad 30 × 40 × 1.6 mm; the real ferrite grade and size come from rf-engineer's antenna design.
- Component positions on the PCB are illustrative, not a layout.

## Re-render

Needs Node.js, Python 3 with Playwright, and Chrome.

```
cd src
npm install
python3 shoot.py '[["hero","out/hero.png",1600,1000],["views6","out/views6.png",1600,1060],["parts","out/parts.png",1600,1260],["exploded","out/exploded.png",1600,1560],["lineup","out/lineup.png",1600,1000],["tiersBack","out/tiersback.png",1600,1000]]'
```

Views: `hero`, `views6`, `parts`, `exploded`, `lineup`, `tiersBack`, `step1` to `step6`, and `metrics` (sets `window.__metrics` to each part's volume in mm³) (render the steps at 800 × 600 and tile them two across). Set `CHROME` if Chrome is not at `/usr/bin/google-chrome`. The model is `src/hardline/model.js` (all dimensions in mm, one spec object per tier), the views are `src/hardline/scene.js` and the screen, PCB, coil, battery and chip art is `src/hardline/textures.js`.
