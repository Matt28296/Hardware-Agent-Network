# ADR-0019: T1 unit BOM over REQ-010's trigger

- Status: Proposed, for the architecture gate. **Decided with O-13** (requirements §10.2); nothing is bought before Matthew decides
- Date: 2026-12-02
- Decider: Matthew (O-13), on chief-architect's recommendation
- Reversible: yes, until the EVT purchase request; the range, the cell's source and the BOM can all change before then

## Context

- REQ-010 (Must): a tier's unit BOM at prototype quantity shall not exceed the upper bound of its §9.1 range by more than 20% without an ADR. For T1 the range tops out at CAD 220, so the trigger is CAD 264.
- After REV-003a the T1 BOM is **CAD 267.58 a unit** for a 5-unit build and CAD 568.35 one-off (`bom/t1-should-cost.md`, 53 lines): CAD 3.58 over the trigger on point values.
- The overrun comes from the cell's first real price (REV-003a R3a-F09). BOM line 23 moved from a CAD 16.26 placeholder to CAD 38.79, read from the Farnell export page (US$ 27.189 at 5+, converted at 1.4265, Bank of Canada 2026-12-01). The 3V3_ISO load switch added CAD 0.40 (R3a-F01).
- The figure uses Farnell's 5+ tier for the cell (5 cells for 5 units) and the qty-10 price for line 53 (bought with line 44). Under the BOM file's own counting rule (the qty-1 price below 10 pieces) it is **CAD 273.11**, CAD 9.11 over the trigger. Either way it is over; electrical-lead sets one pricing basis before O-13 is decided (WP-025; REV-003b R3b-F04).
- CPC lists the same cell at GBP 12.15 at 3+ with 2 in stock. At 1.80 to 1.90 CAD per GBP [A: no rate page could be opened] that gives a BOM of CAD 250.66 to 251.88, under the trigger. Whether CPC ships to Canada is not verified.
- Varta sells only in multiples of 120 with a minimum of 600, to OEMs (R-04). Small quantities come from distributors.
- 47.3% of the value is verified (target 80%, WP-025). The estimate and assumption lines (CAD 141.05) could move the figure to CAD 225 to 338.

## Options considered

| Option | Pros | Cons | Cost and risk |
|---|---|---|---|
| **(a) Keep the range and the trigger; record the overrun here; decide again at 80% verified (recommended)** | No requirement moves on a figure that is still 53% estimate; the cell route is checked first | The EVT purchase request may still have to carry an overrun | sourcing-scout checks the CPC route to Canada and asks for a Varta or Novapart quote (WP-025) |
| (b) Raise the T1 range now (for example to CAD 200 to 260 [A], trigger CAD 312) | Removes the trip | Moves a target on unverified numbers; widens the gap to the Flipper Zero reference price (about CAD 241) | A requirements change at G2 |
| (c) Cut cost now (cell from CPC, fewer extended part types, a cheaper display) | Keeps CAD 264 | Each cut needs evidence the team does not have yet; the cell is certified and its fit is designed | Engineering time before the numbers settle |
| (d) Drop a feature | Real savings | Every T1 feature traces to a Must | Not recommended |

## Decision

Proposed: **option (a).**
- The overrun is recorded here, which is what REQ-010 asks for. It is not accepted as the T1 target.
- Before the EVT purchase request, WP-025 verifies at least 80% of the value, and sourcing-scout confirms the cheapest lawful route for the cell, in CAD, from a page it opens.
- If the verified figure is still above CAD 264 then, this ADR is revised with the verified figure, and Matthew chooses (b), (c) or (d).

## Consequences

- O-13 and R-32 carry the figure; the 5-unit EVT build is about CAD 1,338 against §9.2's CAD 800 to 1,100 line.
- No purchase changes: every order still needs Matthew's approval (PR-002 and the EVT purchase request).

## Sources

- `bom/t1-should-cost.md` and `.csv` (lines 23 and 53), `bom/rollup_r3a.py` (scenarios); electrical-lead's REV-003a round, which opened the Farnell export page and the CPC page.
- `docs/reviews/REV-003a-architecture-delta.md` R3a-F09; requirements REQ-010, §9.1, §9.2 and §10.2 O-13.
- None of these sources was re-opened for this ADR.
