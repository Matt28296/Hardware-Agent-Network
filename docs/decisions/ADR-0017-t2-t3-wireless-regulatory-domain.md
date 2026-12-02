# ADR-0017: T2/T3 wireless modules and the regulatory domain (AA-5; REQ-419(c); REV-002 F50)

- Status: Proposed, for the architecture gate. The mechanism is fixed by a decision rule at the T2 architecture step; if only the fallback qualifies, REQ-419(c) is revised under change control (Matthew, O-10).
- Date: 2026-12-02
- Decider: Matthew (touches the charter's radio rule), on chief-architect's recommendation. Built from embedded-linux-engineer's WP-007 §6

## Context

- REQ-105 and 106 give T2 and T3 dual-band Wi-Fi 6 and Bluetooth 5.2 or later; REQ-405 and AA-5 say they come from pre-certified modules. REQ-419(c): the module's regulatory domain is fixed to the configured region and cannot be changed from Linux userland, root included; (d): third-party radios and software Matthew installs are outside the region-lock claim. REV-002 F50: unproven; if no module allows it, (c) is revised under change control, not waived.
- WP-007: the Linux wireless documentation says a user sets the domain with `iw`; on a stock image root can change it. No mechanism has been tested. T1 has no Wi-Fi, Bluetooth or cellular, so T1 is unaffected.

## Options considered

| Option | How | Strength | Cost and risk |
|---|---|---|---|
| M1. Locked release image | Read-only verified root file system, signed kernel and images (REQ-455, 456), kernel lockdown, regulatory database built into the kernel with only the configured region's rules, user and country hints ignored, region supplied by the MCU at boot | Holds against root on a signed release image | Fails on a development image Matthew unlocks (REQ-455), so (c) would need revising to "on a signed release image" |
| M2. MCU-owned radio co-processor | A pre-certified module whose own signed firmware fixes the region, accepting region changes only from the MCU; Linux sees a network interface | Holds against root on any image | No dual-band Wi-Fi 6 co-processor module with ISED certification found or opened; throughput and T3's tri-band 2 x 2 Should (REQ-122) may not be met (ASSUMPTION); more firmware to own |
| M3. Module that fixes the region in its own firmware or one-time-programmable memory | Standard Linux driver; the module ignores out-of-region requests | Holds if root cannot replace or reconfigure the module firmware | Unproven per module; Linux loads many Wi-Fi firmware files from disk at boot, which root can replace |
| Waive (c) | — | — | Not allowed (F50) |

## Decision

1. **AA-5 holds:** Wi-Fi, Bluetooth and cellular come only from pre-certified modules used within their grant. The T2 and T3 carriers carry a separate pre-certified Wi-Fi and Bluetooth module (not the SoM's on-module radio, whose certification was not shown), as the Flipper One does.
2. **Decision rule for the mechanism:** (a) Proto-A experiment E1 on the Navi dev kit: as root, change the domain, replace the regulatory database and replace the Wi-Fi firmware files, on a stock image and on an M1-hardened image; (b) a module survey (embedded-linux-engineer with rf-engineer and compliance-engineer) for at least two pre-certified candidates that meet REQ-105 and 106 and list an ISED certification number; (c) a module that passes E1 **on a development image** (M3, or M2 with the MCU owning its region) is chosen and REQ-419(c) stands as written, M3 preferred if both pass because it keeps the standard driver; (d) if none passes, M1 is used and REQ-419(c) is revised under change control to apply to signed release images, with development images Matthew unlocks outside the claim: Matthew's decision O-10.
3. **Where (c) ends and (d) begins:** (c) covers the radios built into the product: the carrier's Wi-Fi and Bluetooth module, and any built-in cellular module (under M1, only while a signed release image runs). (d) covers everything Matthew adds or changes: M.2 cards (modem, SDR, LoRa), USB radios, the Navi dev kit's own Wi-Fi, software he installs and, under M1, any development image he unlocks. The device never changes a modem's RF settings or identifiers (REQ-406). Hotspot channel choice inside the fixed domain is allowed (REQ-400(b)).
4. The configured region is an MCU-held security setting (A9) supplied to the Linux side over the REQ-505 link.

## Consequences

- REV-002 F50 is carried, not closed, at this gate: its closing evidence is E1 plus the module survey, due at the T2 architecture step (before the T2 EVT schematic).
- Requirements 1.0.2 points REQ-419(c) and (d) at this ADR and adds open decision O-10.
- If M2 is chosen, the MCU's signed update path (ADR-0009) also carries the co-processor's firmware.
- security-engineer re-runs threat LX-6 when the mechanism is named.

## Sources

`docs/linux/platform-survey.md` §4 (Wi-Fi row), §6 and §8 (E1), citing the Linux wireless regulatory documentation v6.8 (https://www.kernel.org/doc/html/v6.8/networking/regulatory.html) and CNX Software on the Flipper One's Wi-Fi module (P6), opened 2026-12-02; REV-002 F50; requirements REQ-105, 106, 400, 405, 406, 419.
