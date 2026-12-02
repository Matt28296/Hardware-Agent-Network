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

## What the concept follows

| Requirement | How the concept meets it |
|---|---|
| REQ-351 size | T1 108 × 50 × 24 mm (target ≤ 110 × 50 × 28); T2 134 × 66 × 28 (≤ 140 × 70 × 32); T3 156 × 74 × 38 (≤ 160 × 75 × 42) |
| REQ-357 original design | 45° chamfered "hard line" corners, graphite shells, lime TPU bumper band; no Capcom PET or Flipper shapes, logos or trade dress |
| REQ-252 controls | 5-way D-pad, back, power, confirm button recessed inside a TPU guard ring |
| REQ-202 chip slot | Side slot in the back shell over the NFC and 125 kHz coils; the chip stops 3 mm proud for a grip |
| REQ-352 printing | Two printed shells, heat-set inserts, no glue |
| REQ-353 antennas | No metal over the coil flex or the top-right Sub-GHz and IR corner (marked keep-out on the PCB art) |
| REQ-355 access | USB-C, microSD and the 18-pin GPIO header open to the outside |
| REQ-359 repair | Four M2 screws from the back; boards and battery come out with a screwdriver |

## Assumptions (to be replaced by datasheets in Phase 2)

- ASSUMPTION: 2.0 in IPS display, module about 36 × 50 × 2.5 mm (screen size is open question Q5).
- ASSUMPTION: Li-ion pouch about 34 × 46 × 8 mm, with 2 mm left for swelling (REQ-354 asks for at least 10 % of the cell's thickness).
- ASSUMPTION: battle chip 24 × 30 × 2.6 mm, keyed by one 6 mm corner chamfer.
- ASSUMPTION: M2 heat-set inserts (3.2 mm outside diameter, 4 mm long) and M2 × 20 screws.
- Component positions on the PCB are illustrative, not a layout.

## Re-render

Needs Node.js, Python 3 with Playwright, and Chrome.

```
cd src
npm install
python3 shoot.py '[["hero","out/hero.png",1600,1000],["views6","out/views6.png",1600,1060],["parts","out/parts.png",1600,1200],["exploded","out/exploded.png",1600,1500],["lineup","out/lineup.png",1600,1000]]'
```

Views: `hero`, `views6`, `parts`, `exploded`, `lineup`, `step1` to `step6` (render the steps at 800 × 600 and tile them two across). Set `CHROME` if Chrome is not at `/usr/bin/google-chrome`. The model is `src/hardline/model.js` (all dimensions in mm, one spec object per tier), the views are `src/hardline/scene.js` and the screen, PCB, coil, battery and chip art is `src/hardline/textures.js`.
