# ADR-0018: MCU firmware is written fresh; no Flipper Zero code is reused (O-6)

- Status: Proposed, for the architecture gate. **Matthew decides O-6**; the default until then (no Flipper code copied) is the same as the recommendation.
- Date: 2026-12-02
- Decider: Matthew, on chief-architect's recommendation. Inputs from firmware-engineer (`docs/firmware/o6-flipper-reuse-options.md`) and compliance-engineer (`docs/compliance/licence-register.md` §5)
- Reversible: yes before any Flipper code is copied; after GPL-3.0 code is merged and published, its obligations stay with that code

## Context

REQ-411 asks for the GPL-3.0 reuse decision (O-6) to be recorded in a Phase 2 ADR. The Flipper Zero firmware is GPL-3.0 (its LICENSE file, read by compliance-engineer). compliance-engineer's reading (not legal advice): running and modifying it privately carries no conditions (GPL-3.0 §2); publishing the source is conveying, so the whole derived MCU firmware would be offered under GPL-3.0 (§5(c)); giving or lending a unit requires the corresponding source and, for a consumer product, the installation information to run modified firmware (§6), which sits in tension with firmware-enforced region locks, and with REQ-422 and O-7, which keep RF firmware out of public view until a lawyer's review. firmware-engineer found that the code that carries Hardline's safety claim (policy, TX table, gate, signed update, chip format) has no Flipper equivalent, and that the T1 MCU differs (ADR-0003).

## Options considered

| Option | Saves | Costs | Licence outcome |
|---|---|---|---|
| A. Fork or port the Flipper firmware | The most plumbing (ASSUMPTION: 2 to 4 person-months of drivers, USB, storage, formats) | Re-architecture around TrustZone and the policy layer; barred-protocol code to find, delete and audit; names and assets to strip; tension with REQ-422, O-7 and the signed-update design | GPL-3.0 for the MCU firmware |
| **B. Write fresh from datasheets, public standards and compatibly licensed vendor code (recommended)** | Nothing at the start; no copyleft duties | ASSUMPTION: 3 to 6 person-months for the MCU layer to bring-up level; the chip format and its tests already exist (4,492 host checks pass) | Free to choose (REQ-414) |
| C. Copy small GPL-3.0 pieces (drivers, tables) | ASSUMPTION: 0.5 to 1.5 person-months | Mixed provenance and per-file tracking; same publication effects as A | GPL-3.0 for the MCU firmware |

Person-month figures are firmware-engineer's ranges for ordering the options, not plan estimates.

## Decision

Proposed: option B. Rules whichever option Matthew picks:

- Flipper source may be read for behaviour only, logged in `docs/firmware/third-party.md` under "consulted, not copied"; nothing is pasted, translated line by line or kept in the tree.
- Every other third-party source has its licence read and logged before it is merged (vendor HAL, CMSIS, RFAL, RTOS, LVGL).
- No protocol code for rolling-code, keyless-entry, payment-card cloning, jamming or deauthentication is imported, whatever its licence (REQ-084, 402).
- No Flipper or Capcom names, logos, characters, icons, animations or sounds (REQ-412).

Revisit only if Matthew chooses GPL-3.0 for the whole repository (REQ-414); option C then becomes a cost question, still subject to compliance-engineer's view of GPL-3.0 §6.

## Consequences

- The repository licence (REQ-414) stays open; it is chosen before Release or before any third-party-derived code is published.
- Monocypher 4.0.2 (BSD-2-Clause OR CC0-1.0) is the only third-party code in the tree; compliance-engineer has added it to the licence register as row L-11 (project elects BSD-2-Clause and keeps the notice; REV-003 R3-F14 closed).
- Risk R-25 closes if Matthew accepts B.

## Sources

`docs/firmware/o6-flipper-reuse-options.md` §1 to §5; `docs/compliance/licence-register.md` §5 (GPL-3.0 text read at https://raw.githubusercontent.com/flipperdevices/flipperzero-firmware/dev/LICENSE, 2026-12-02); `docs/firmware/third-party.md` §1 to §5; `firmware/mcu/test-host.sh` (re-run by chief-architect on a scratch copy, 2026-12-02: 4,492 checks pass under sanitizers and optimised).

## Revisions

- 2026-12-02, revision 2 (WP-018 r2; REV-003 R3-F14, F17): licence-register row L-11 recorded; reversibility stated.
