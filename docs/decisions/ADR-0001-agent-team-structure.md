# ADR-0001: Agent team structure

- Status: Accepted
- Date: 2026-12-01
- Decider: Matthew

## Context

The project needs a professional hardware team in Claude Code that covers requirements through release, with independent review, predictable token use and clear ownership of every file. The owner's preferred pattern for agent systems is an Opus architect, Sonnet orchestrators and Haiku workers.

## Options considered

| Option | Pros | Cons |
|---|---|---|
| Opus architect, Sonnet specialists who engineer, Haiku workers for bounded jobs | Engineering decisions stay with strong models; cheap workers for lookups and checks | Sonnet does more of the work than a pure orchestrator |
| Haiku swarms doing the engineering under Sonnet orchestrators | Lowest cost per task | Schematic, power and RF mistakes cost board respins or create safety issues |
| Flat team with no architect | Simple | No single owner of trade-offs; agents conflict |
| Claude Code agent teams as the default | Specialists debate directly | Experimental, much higher token use |

## Decision

- chief-architect (Opus, max effort) runs as the main session through `.claude/settings.json`. It plans, delegates and integrates, and does no specialist work.
- 14 Sonnet specialists (high effort; program-manager at medium) own the engineering disciplines and one area of the repo each.
- 4 Haiku workers do bounded, checkable jobs (datasheet lookups, distributor lookups, ERC/DRC and build runs, documentation). They run without CLAUDE.md to save tokens.
- design-review-board (Opus, xhigh effort) reviews independently at every gate and never authors designs.
- Subagent nesting is capped at 2 levels and concurrency at 8. Decision-making agents keep project-scoped memory in `.claude/agent-memory/`, committed with the repo.
- Agent teams stay optional, for design reviews and cross-discipline debates.

## Consequences

- Matthew talks to one lead. Specialists hand back five-line reports; detail lives in files.
- Adding a discipline means adding one agent file and one row in CLAUDE.md.
- If Claude Code changes subagent behaviour, re-check this ADR against https://code.claude.com/docs/en/sub-agents.

## Sources

- Subagent reference: https://code.claude.com/docs/en/sub-agents
- Agent teams: https://code.claude.com/docs/en/agent-teams
- Model and effort configuration: https://code.claude.com/docs/en/model-config
