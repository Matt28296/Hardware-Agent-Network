# Requirements interview (Phase 1)

- Date: 2026-12-01
- Interviewee: Matthew
- Recorded for: chief-architect, to turn into `docs/requirements.md`

The answers are Matthew's own. "Notes for chief-architect" lists open points, not requirements.

## Answers

| Topic | Matthew's answer |
|---|---|
| v1 features | All of: Flipper Zero tools (Sub-GHz, NFC, 125 kHz RFID, IR, iButton, GPIO, BadUSB); Linux + networking; Navi AI companion; battle chips (physical NFC chips that load tools, profiles or Navi abilities). Plus, in his words: "Also flipper 1". |
| Flipper One scope | Everything Flipper One has, including M.2 expansion, dual Gigabit Ethernet and HDMI/DisplayPort out. |
| v1 finish | Custom PCB in a 3D-printed case (dev kits first). |
| Budget and pricing | "I want different models for different price points always". No prototype budget given. |
| Gear on hand | Nothing yet. |
| Navi interaction | Voice and text. |
| Navi AI location | On-device, with cloud as an opt-in. |
| Navi personality | Loyal partner: earnest, protective, always on Matthew's side. |
| Purpose and vision | "Navigating the real life battle network world we are entering". |
| Selling | Not decided yet: keep certification-friendly choices without committing. |
| Repo licence | Decide later. |
| Codename | Hardline, chosen from 10 options on 2026-12-01. |

## Notes for chief-architect

1. Scope versus first build: v1 asks for the full Flipper Zero and Flipper One feature sets plus the Navi and battle chips, on a custom PCB, from a first-time builder with no tools yet. Propose a staged path (Proto-A on dev kits per subsystem, then EVT) that keeps the full v1 as the target.
2. Model line: define the price-point models (which features each tier carries) in the requirements, and design one shared core platform that the tiers build on.
3. No prototype budget was set: give cost ranges per tier and per phase so Matthew can choose.
4. Gear: program-manager prepares a starter tool purchase request for Matthew's approval.
5. Voice needs microphones, a speaker, an audio path and power budget; the cloud opt-in needs connectivity, accounts and privacy design (edge-ai-engineer, power-engineer, compliance-engineer).
6. Selling is undecided: prefer pre-certified radio modules and certification-friendly design so selling stays possible.
