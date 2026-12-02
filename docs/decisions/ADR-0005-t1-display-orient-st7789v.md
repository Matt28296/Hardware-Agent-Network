# ADR-0005: T1 display basis is the Orient AFR240320A0-2.0INTM on 4-wire SPI

- Status: Proposed, for the architecture gate
- Date: 2026-12-02
- Decider: Matthew at the architecture gate (G2), on chief-architect's recommendation. Prepared by electrical-lead as ADR-T1-03 (WP-019); timing checked by ui-engineer (WP-027)

## Context

D-05 chose a colour display with an animated, scripted Navi on T1 (REQ-250: at least 1.9 in; REQ-251: 400 cd/m2, Should). WP-015's panel (DLC-T2.0ASC#1) had no datasheet found and one distributor with 18 in stock (risk R-03). The panel sets the board outline, the enclosure stack, the SPI clock and the backlight load.

## Options considered

| Option | Pros | Cons | Cost and risk |
|---|---|---|---|
| **Orient AFR240320A0-2.0INTM (chosen)** | Datasheet open: 240 x 320, ST7789V, 4-line SPI selectable by IM pins, 45-pin 0.5 mm ZIF FPC, outline 35.8 x 52.1 x 2.65 mm, active area 30.60 x 40.80 mm, VCI 2.4 to 3.6 V, IOVCC 1.65 to 3.3 V, backlight 4 LEDs at 3.2 V and 80 mA typical, 430 cd/m2 minimum, -20 to +70 C | Digi-Key.ca only, 14 in stock; CAD 26.90 qty 1, CAD 6.16 a unit above the DLC | Single distributor; datasheet read through a mirror |
| DLC-T2.0ASC#1 | Cheaper | No datasheet found; pinout and FPC unknown | Unverifiable alternate |
| Waveshare 2 inch module or Adafruit 4311 | In stock; same controller family | Breakout boards, not a product panel | Proto-A only (PR-002 line A4) |
| Monochrome panel | Longer standby | Rejected by D-05 | — |

## Decision

Design the schematic around the Orient panel on SPI1 (4-wire, write only, CS, D/C, RESET, optional TE, backlight PWM). The DLC panel stays an unverified alternate until its datasheet shows a compatible FPC. The SPI clock is at most 15 MHz, the ST7789V write-cycle limit (66 ns), with 10 MHz at bring-up (ADR-0010).

## Consequences

- Full-screen redraw takes about 82 ms at 15 MHz (12 fps), so only the 120 x 120 companion region animates at 20 fps (requirements 1.0.2 REQ-250 reading; ui-architecture.md §6).
- Backlight at rated current is about 256 mW, not the 150 mW in WP-005's budget; the budget is re-run (architecture.md decision X-09). P2 still exceeds 8 h by the architect's cross-check.
- R-03 is reduced, not removed: one distributor under 20 in stock. Buy EVT panels with the first order; keep the DLC search open (sourcing-scout).
- Mechanical: outline 35.8 x 52.1 mm and the 45-pin FPC position are in `docs/mechanical/t1-board-outline.md`.
- Whether the Orient module's serial timing equals the controller's (66 ns) is an ASSUMPTION until Orient confirms (ui-architecture R-UI-2).

## Sources

`docs/hardware/part-selection-t1.md` §6 and §10 (ADR-T1-03), citing the Orient datasheet Rev V1.0 (mirror https://cdn.eicom.ru/media/PDF/8048942.pdf, Sections 1.2, 6.2, 6.3) and the Digi-Key.ca listing, opened 2026-12-02; `docs/ui/ui-architecture.md` §2 and §6, citing the ST7789V datasheet v1.3 (https://dl.espressif.com/dl/schematics/LCD_ST7789.pdf, Section 7.4.3 Table 6 p44). Not re-opened for this ADR.
