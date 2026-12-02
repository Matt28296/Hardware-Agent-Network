# Hardware Agent Network

A professional hardware-development team built from Claude Code agents: one architect, an independent review board, 14 specialists and 4 workers, organised like a real hardware company. Its first project is **Hardline** (a working codename, not a product name), a handheld that fuses the Flipper Zero, the Flipper One and a Mega Man Battle Network-style PET for an AI companion.

## How it works

```mermaid
flowchart TD
    M([Matthew]) --> CA["chief-architect<br/>Opus · max · main session"]
    CA --> DRB["design-review-board<br/>Opus · xhigh"]
    CA --> PM["program-manager"]
    CA --> E["Electrical<br/>electrical-lead · power-engineer<br/>rf-engineer · pcb-layout-engineer"]
    CA --> S["Software<br/>firmware-engineer · embedded-linux-engineer<br/>edge-ai-engineer · ui-engineer"]
    CA --> MD["Mechanical and design<br/>industrial-designer · mechanical-engineer"]
    CA --> Q["Quality<br/>test-engineer · compliance-engineer<br/>security-engineer"]
    PM & E & S & MD & Q --> W["Haiku workers<br/>datasheet-researcher · sourcing-scout<br/>check-runner · doc-writer"]
```

- **The Opus architect** runs as the main session (set in `.claude/settings.json`). It plans, delegates and integrates, and never does the specialist work itself.
- **Sonnet specialists** do the engineering in their domain and hand back a five-line report.
- **Haiku workers** handle bounded jobs: datasheet extraction, distributor lookups, ERC/DRC and build runs, documentation clean-up. They make no engineering decisions.
- **The Opus design review board** independently reviews every phase gate before Matthew signs off.
- Nesting is capped at two levels and concurrency at eight agents, to keep token use predictable.

## Roster

| Agent | Model · effort | Owns |
|---|---|---|
| chief-architect | Opus · max | Requirements, architecture, plan, delegation, status |
| design-review-board | Opus · xhigh | Independent gate reviews with checklists |
| program-manager | Sonnet · medium | Milestones, risks, budget, purchase requests |
| electrical-lead | Sonnet · high | Block diagram, part selection, schematic, pin maps |
| power-engineer | Sonnet · high | Battery, charging, regulators, power budget |
| rf-engineer | Sonnet · high | Sub-GHz, NFC/RFID, IR, Wi-Fi/Bluetooth, antennas |
| pcb-layout-engineer | Sonnet · high | Stackup, layout, DRC, fab outputs |
| firmware-engineer | Sonnet · high | MCU firmware, drivers, bootloader |
| embedded-linux-engineer | Sonnet · high | SoM/SoC, kernel, OS image, networking |
| edge-ai-engineer | Sonnet · high | The Navi: on-device AI, voice, memory, tools |
| ui-engineer | Sonnet · high | Screen UI and Navi animation |
| industrial-designer | Sonnet · high | Form, controls, look, UX flows |
| mechanical-engineer | Sonnet · high | Enclosure CAD and print files |
| test-engineer | Sonnet · high | Bring-up, test plans, validation |
| compliance-engineer | Sonnet · high | Regulatory, safety, licences, IP |
| security-engineer | Sonnet · high | Hardware tool apps, device threat model |
| datasheet-researcher | Haiku · medium | Datasheet facts with citations |
| sourcing-scout | Haiku · medium | Stock, prices, lifecycle, BOM upkeep |
| check-runner | Haiku · low | ERC, DRC, builds, tests |
| doc-writer | Haiku · medium | Publication-quality docs |

## Quick start

1. Install [Claude Code](https://code.claude.com/docs). Use a recent version: `omitClaudeMd` needs v2.1.271 or later, and older versions ignore fields they don't recognise.
2. Clone the repo and start the lead:

   ```bash
   git clone https://github.com/Matt28296/Hardware-Agent-Network.git
   cd Hardware-Agent-Network
   claude --agent chief-architect
   ```

   `.claude/settings.json` also names chief-architect as the default, so plain `claude` should work too; the flag makes it explicit.
3. Accept the workspace trust prompt. The project's allow rules and environment caps only apply after it.
4. The architect reads `docs/STATUS.md` and replies with a status of five lines or fewer. If it doesn't, you aren't in the architect session.
5. Run the live check in `docs/SMOKE_TEST.md` once, then begin Phase 1 with: `Run the requirements interview from docs/PROJECT_BRIEF.md.`

Talk to a specialist directly with `@agent-rf-engineer ...`, or run a whole session as one with `claude --agent rf-engineer`. To use plain Claude Code as the main session, start without `--agent` and remove the `"agent"` line from `.claude/settings.json`.

## Optional: agent teams

For design reviews and cross-discipline problems (for example antenna placement against enclosure against battery), Claude Code's experimental agent teams let specialists debate directly. Set `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`, then ask the lead to "spawn teammates using the rf-engineer, mechanical-engineer and power-engineer agent types". Teams use significantly more tokens, so keep them to three to five teammates.

## Rules every agent follows

`CLAUDE.md` sets phase gates, one owner per file, datasheet citations for every claim, a five-line hand-off format, and non-negotiable safety, legal and IP rules: lawful, region-locked radio features only; no jamming, deauthentication, rolling-code or card-cloning tools; and an original design with no Capcom or Flipper assets.

## Layout

```
.claude/
  agents/            20 agent definitions, grouped by division
  settings.json      main-session agent, nesting and concurrency caps, permissions
CLAUDE.md            team charter (loaded by every agent except the workers)
docs/
  PROJECT_BRIEF.md   product vision, reference devices, risks, open questions
  SMOKE_TEST.md      one-time live check of the team on your machine
  STATUS.md          where the project stands
  decisions/         architecture decision records
  templates/         work package, ADR and review templates
```

## Licence

To be decided (for example MIT or Apache-2.0 for software and CERN-OHL for hardware).
