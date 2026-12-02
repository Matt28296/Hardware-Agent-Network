# ADR-0013: T1 power and lithium-protection architecture

- Status: Proposed, for the architecture gate
- Date: 2026-12-02
- Decider: Matthew at the architecture gate (G2), on chief-architect's recommendation (the battery is a core architecture choice). Prepared from power-engineer's WP-005; the hardware charge window and the discharge cut-off are chief-architect's rulings (WP-018)

## Context

The charter's lithium rules and REQ-300 to 321 need protection that works without firmware where it matters, a certified cell, and safe power-on defaults. WP-005 found: no certified cell fits the concept's 34 x 46 x 8 mm bay; the BQ25896 powers up charging at 2,048 mA, above the recommended cell's 1,980 mA; its thermistor comparators are fixed fractions of REGN, so with the cell's NTC the worst-case charge window is 0.70 to 45.68 C against the cell's 0 to 45 C; discharge over-temperature (REQ-315) depends on the MCU; the all-tools-on corner exceeds the cell protection's 2 A minimum trip once the charter's 20% margin is applied.

## Options considered

| Topic | Options | Chosen and why |
|---|---|---|
| Cell | Varta LPP 523450 S PCM W (56457 201 016); its 1,000 mAh sibling (no longer manufactured); Varta 56456 701 099 (no longer manufactured, too long); Renata ICP622540PMT (no NTC, no UN 38.3 shown); Jauch LP523450JU (no NTC or certificate shown) | **Varta 56457 201 016**: 1,320 mAh minimum, 10 k NTC (B 3380), PCM (over-voltage 4.275 V, under-voltage 2.3 V, over-current 2 to 4.5 A), IEC 62133 ed. 2 and UN 38.3 in its datasheet; needs a 54 x 36.5 x 8.5 mm bay |
| Charger | BQ25896 (I2C, power path, ship mode, fixed TS comparators); BQ24074 class (pin-set, TS window fixed near 0 to 50 C, no ship mode) | **BQ25896**, with a 402 ohm ILIM resistor as a hardware input-current ceiling (worst-case charge current 1.59 A against 1.98 A) |
| Charge-temperature cut-off (REQ-301, 317, 601; F39) | (a) a hardware window comparator that disables charging; (b) accept the TS network's 0.7 C hot overshoot; (c) JEITA warm-band reduction in firmware | **(a)**, with the TS network kept as a second layer: (b) knowingly misses a safety Must at the worst-case corner; (c) is not firmware-independent |
| Discharge over-temperature (REQ-315, 316) | (i) MCU reads the charger's TS value over the private I2C bus and enters ship mode; (ii) add a hardware comparator acting on a battery-path switch | **(i)**, which REQ-316 allows: the MCU's independent watchdog resets a hung MCU within about 2 s [A] and every switched rail defaults off on reset; the cell PCM and the charger's thermal regulation are further layers. (ii) is revisited at DVT if fault injection shows a gap; Matthew may ask for it now (about 3 to 5 parts [A]) |
| VBUS input | Charger ACOV only (about 14 V); eFuse with 6 V OVLO | **TPS259470A eFuse**: OVLO about 6.0 V, survives 23 V (28 V absolute), reverse-current blocking (REQ-310, 319) |
| 5 V for header and 125 kHz | Charger OTG boost; separate boost | **TPS61023 boost off SYS, enable default low**; the OTG boost is never enabled (back-feed hazard on a sink-only port) |
| Peak current | Firmware RF arbiter; hardware interlock on radio enables | **Firmware arbiter in the secure world** (ADR-0014, REQ-321); hardware interlock reconsidered when the transmit-enable signals are confirmed |

## Decision

- Cell and bay: Varta 56457 201 016 behind a keyed 3-pin connector (cell, NTC, cell negative; part not chosen, at most 1.2 mm tall under the board) and a reverse-battery P-FET. Bay 36.5 x 54 x 9.1 mm with 1.6 mm foam and a 0.6 mm swelling reserve (REQ-354).
- Charger BQ25896 with ILIM ceiling, TS network (RT1 9.53 k, 0.1%, RT2 omitted) and safety timer; firmware sets ICHG 1,000 mA, VREG 4.20 V, termination 70 mA, timer 6 h and services the charger watchdog, but none of that is relied on for safety.
- **Hardware charge window:** a window comparator on the cell thermistor disables charging (the charger's charge-enable input, or equivalent) outside a window that lies inside 0 to 45 C at worst-case tolerances, with the MCU absent, hung or in reset. Firmware may also disable charging but cannot enable it against the comparator. power-engineer designs it so it does not shift the charger's own TS thresholds, using the real R-T table of the cell's NTC, and adds it to the BOM (about CAD 1 to 2 [A]).
- Gauge MAX17048 on the private I2C bus; 3V3_MAIN from a TPS63802 buck-boost; switched rails as ADR-0012; header outputs through TPS2553 limiters at 200 mA (3.3 V) and 250 mA (5 V) typical, off by default (REQ-072); USB D+ and D- to the MCU only (the charger's BC1.2 detection is not connected).
- Sustained-load rules (REQ-321): 5 V rail at most 300 mA and 3.3 V rail at most 600 mA sustained, to keep the TPS61023 and TPS63802 junctions under 85 C at 50 C inside the case [A].
- Low battery: warn at 3.5 V, save state at 3.3 V, ship mode at 3.2 V or 2% state of charge; the PCM's 2.3 V trip is the hard backstop.

## Consequences

- REQ-305 by WP-005's budget: P1 230 days and P2 14.3 h worst case. With the Orient backlight at rated current (256 mW) and the STM32U585 in place of the WB55, the architect's cross-check gives P2 13.0 h worst case (10.4 h with the backlight at 100%), and 1.74 A with margin at the arbiter-valid corner against the 2 A trip; power-engineer re-runs `tools/power_budget.py` to confirm.
- Open before schematic freeze: the cell drawing (thickness 5.3 mm is an ASSUMPTION; the datasheet title and distributor alias disagree), PCM short-circuit data and self-discharge from Varta; cell lifecycle and stock (2 at CPC; 28-week lead seen); a VBUS ESD part that stands off 20 V and clamps 8 kV contact discharge below the eFuse's 28 V absolute maximum (not found yet); gauge accuracy (REQ-306) has no datasheet figure and is proved on the bench at 0, 25 and 45 C.
- Fault injection (REQ-314 to 318, 320, 409): decade box on the thermistor with the MCU in reset; MCU running and hung; reversed-cell simulator; VBUS at 20 V; never with a real cell.
- compliance-engineer obtains the cell's certificates and test reports before purchase approval (REQ-408).

## Sources

`docs/hardware/power-architecture.md` §1 to §10, §12 to §14 and `docs/hardware/power-budget.md` §1 to §7, which cite the BQ25896 (SLUSC76C), BQ24074, TPS63802, TPS61023, TPS2553, TPS25947-family and MAX17048 datasheets and the Varta and Farnell pages listed in power-architecture §0, opened 2026-12-02; `tools/power_budget.py` (re-run 2026-12-02); architect's cross-check of the backlight and MCU changes (WP-018, a throwaway script repeating the budget's formulas, not committed). Not re-opened for this ADR.
