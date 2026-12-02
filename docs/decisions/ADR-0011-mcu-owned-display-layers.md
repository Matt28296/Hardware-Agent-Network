# ADR-0011: MCU-owned display layers and the strip interface

- Status: Proposed, for the architecture gate
- Date: 2026-12-02
- Decider: Matthew at the architecture gate (G2), on chief-architect's recommendation. Prepared by ui-engineer as ADR-UI-02 (WP-027), with firmware-engineer and security-engineer

## Context

REQ-159, 256 and 419 need a confirm prompt and a tool-activity indicator that apps, the companion and Linux cannot cover or fake. Threats GT-2 (misleading prompt) and GT-6 (parameters changed after the prompt) are open in the threat model until the MCU writes the prompt (proposal G-2). ADR-0008 puts the display controller (SPI1) in the secure world.

## Options considered

| Option | Pros | Cons | Cost and risk |
|---|---|---|---|
| 1. Non-secure toolkit draws everything; the MCU overlays a corner marker | Least secure code | A bug or a hostile app can cover or imitate the prompt | Fails G-2 |
| **2. MCU owns a 16-pixel system bar (with the tool-activity marker) and a full-screen modal prompt, and refuses every non-secure strip while a prompt is open (chosen)** | Prompt and marker come from secure state only; small trusted code | The non-secure world must redraw after every prompt | About 12 KB secure flash, 7.5 KB secure RAM |
| 3. MCU owns the whole display; the UI sends draw commands | Strongest | A toolkit's worth of code in the trusted base | Rejected |

## Decision

Option 2. Non-secure code submits 240 x 16 strips through one veneer (`ui_display_submit`); the secure compositor clips them away from the system bar and refuses them while a prompt is open. The prompt is built by the MCU from the frozen action descriptor, in secure fonts and secure strings; text from outside (Navi, app, chip, tag, Linux) appears only in a boxed area labelled with its source. Frame, panel and active-marker colours are MCU-only; a build lint fails if the non-secure theme or a companion pack uses them. The hardware activity LED stays the primary indicator; the screen marker is the second.

## Consequences

- Veneer and events: `ui_display_submit`, brightness, sleep and wake, `EVT_PROMPT_OPEN`, `EVT_PROMPT_CLOSED`, `EVT_REDRAW_ALL`, `EVT_STRAY_CONFIRM` (information only) and button events.
- A full prompt draws in about 79 ms at 15 MHz, inside the 400 ms arming delay of the gate (ADR-0008, firmware architecture §6.1).
- Requirements 1.0.2 amends REQ-159 to say the MCU builds the prompt and freezes its parameters (G-2).
- Recovery, shutdown and boot screens work with the non-secure image absent or hung (REQ-501, 512).
- Host-runnable tests (WP-012): strips refused during a prompt; strips overlapping the bar clipped; prompt rows fit 29 columns with the longest values; marker lit before the first emission.

## Sources

`docs/ui/ui-architecture.md` §4, §8 and §15.2; `docs/firmware/architecture.md` §5.1 and §6; `docs/security/threat-model.md` §5.4 (GT-2, GT-3, GT-6) and §8 (G-2); `design/t1/screen-visual-spec.md` (colours).
