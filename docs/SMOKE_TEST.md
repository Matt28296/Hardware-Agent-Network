# Smoke test

Run this once after cloning, on a machine where Claude Code is signed in. It checks that the team loads, delegates through all three tiers and follows the hand-off rules. It takes a few minutes and a modest amount of usage: one Opus turn, one Sonnet task and one Haiku lookup.

## Already verified (2026-12-01, Claude Code 2.1.333, without model calls)

- All 20 agent files load; none are skipped.
- `claude --agent <name>` applies that agent's model and tool list.
- `Agent` in a tool list gives that agent the subagent tool.
- Project allow rules load once the workspace is trusted, and the `git push` ask rule applies immediately.

## Steps

1. Start the lead with `claude --agent chief-architect` and accept the trust prompt.
   - Pass: it reads `docs/STATUS.md` and replies with a status of five lines or fewer plus the next decision.
2. Run `/agents`.
   - Pass: all 20 team agents are listed.
3. Paste:

   > Smoke test. Delegate to electrical-lead: have datasheet-researcher extract the TI CC1101's maximum TX output power and supply voltage range into docs/research/cc1101.md, with page citations. Then show me electrical-lead's hand-off block and list which agents ran, on which models.

   - Pass: electrical-lead runs on Sonnet and spawns datasheet-researcher on Haiku; `docs/research/cc1101.md` exists with a page citation for each number; the hand-off block has the five fields from CLAUDE.md; the architect did not do the lookup itself.
4. Ask the architect to record the result in `docs/STATUS.md`. Keep or delete `docs/research/cc1101.md`.

## If something fails

- No status brief at start: confirm the trust prompt was accepted and that you used `--agent chief-architect`.
- An agent is missing from `/agents`: run `claude --debug` and look for the skipped file and the reason.
- A specialist did a worker's job, or a report ran long: tighten that agent's prompt and re-run the step.
