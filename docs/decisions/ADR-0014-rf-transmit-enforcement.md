# ADR-0014: RF transmit enforcement: default-deny TX table, emitter arbiter and load rules, conducted-path interlock

- Status: Proposed, for the architecture gate (revision 2 after REV-003; delta review pending)
- Date: 2026-12-02 (revision 2 the same day)
- Decider: Matthew at the architecture gate (G2), on chief-architect's recommendation (touches the charter's radio rules). Built from firmware-engineer (WP-020 and firmware architecture revision 2), rf-engineer (WP-008 and rf-plan §12.4 to §12.6), power-engineer (WP-005 and WP-029) and security-engineer (WP-011 X-2)
- Reversible: yes for the table, arbiter and rules (firmware and signed data); the interlock sense lines are fixed at EVT schematic freeze

## Context

- REQ-400(a) and 419(a): every MCU-domain radio, reader fields included, transmits only on channels the TX limits table lists, enforced by MCU firmware. REQ-417: no over-the-air use of uncertified radios until a legal basis is recorded. REQ-420: the lab test mode is conducted only. Radiocommunication Act s.4(4)'s jammer definition makes a continuous carrier from an uncertified device risky (requirements §8.9 notes; WP-014).
- rf-plan D-RF7: 13.56 MHz x 32 = 433.92 MHz exactly, so the NFC field and Sub-GHz use must not overlap.
- Power (power-budget §2, §9; REV-003 R3-F04):
  - With no arbiter, every emitter, both header outputs and full backlight give 2,303 mA with the charter's 20% margin at 3.2 V (2,360 mA at the outputs' worst trips), against the cell protection's 2.0 A minimum trip.
  - The first arbiter left out the IR emitter: IR on top of the NFC field is 2,104 mA at the loaded 3.0 V.
  - REQ-321's first wording limited sustained rail currents, which firmware cannot enforce: it can switch a header output but cannot cap what an accessory draws.
- firmware-engineer and security-engineer (X-2) note that without hardware, "conducted only" is a procedure, not an enforced state. REV-003 R3-F13 adds that a tag read with the real coil inside a shielded enclosure had no state at all, if compliance-engineer rules such reads acceptable.

## Options considered

| Topic | Options | Chosen and why |
|---|---|---|
| Where limits live | (a) signed data table read only by the secure world, radio driver programmed from the table row; (b) limits compiled into firmware; (c) limits in each radio's registers set at boot | **(a)**: compliance-engineer can publish a new signed table without a firmware build; absent, unsigned, rolled-back or corrupt means zero rows (default deny) |
| One emitter at a time | (a) firmware arbiter in the secure world's radio service; (b) hardware interlock gates on the radio enables; (c) none | **(a)**, derived requirement REQ-321: every emitter sits behind one secure module and one shared SPI bus, so one arbiter sees every request. (b) needs real-time transmit-enable signals that are not yet confirmed (CC1101 GDO list and the ST25R3916B field-on signal unread) and is reconsidered then. (c) fails the power budget and coexistence |
| Arbiter scope (R3-F04) | (a) the three RF emitters; (b) the RF emitters and the IR emitter | **(b)**: IR at 150 mA on top of a reader field breaks the 2.0 A trip with margin; IR stays outside the TX table (REQ-400(c)) |
| Load rules (R3-F04) | (a) sustained rail-current limits; (b) exclusions plus worst-case rail sums computed from switch states | **(b)**: firmware knows every switch state and uses each limiter's worst-case trip, so the rule is enforceable; (a) is not |
| Conducted-only rows and the lab mode | (a) a hardware interlock that tells the MCU an antenna is disconnected and a test load or port is attached; (b) procedure only | **(a)**: without a sensed interlock, conducted-only rows and the lab mode behave as barred |
| Tag reads inside a shielded enclosure (R3-F13) | (a) no state: tag reads wait for an over-the-air basis; (b) a third, fixture-tied interlock state, shipped dormant | **(b)**: costs one sense input and no behaviour until compliance-engineer's ruling B marks a row; it lets EVT verify the tag path (REQ-200 to 202, 206, 214, 215) with the real coil if the ruling allows |

## Decision

1. **TX limits table:**
   - A signed, versioned blob: format version, region ID, anti-rollback serial, Ed25519 signature by a firmware verification key.
   - One row per band or channel per region: band, channels, maximum power, duty cycle, legal basis, protocol class and an over-the-air status (`ota`), with rows for NFC and 125 kHz reader operation. `ota` takes four values: `barred`, `conducted-only`, `shielded-ok` (NFC and 125 kHz reader rows only) and `permitted`.
   - compliance-engineer authors the rows (WP-014 part 2); firmware-engineer owns the container.
   - No caller supplies a frequency, power register or duty cycle. The driver clamps again at register level, and power and duty are counted per band in secure memory.
   - 868 MHz is receive-only in the Canada region.
   - IR and iButton are outside the table (REQ-400(c)) but inside the confirm-gate matrix, the indicator and the log.
2. **Emitter arbiter and load rules (REQ-321, requirements 1.0.3):**
   - The secure world allows at most one of the NFC field, the 125 kHz field, Sub-GHz TX and IR TX at a time. By default it also keeps the NFC field apart from Sub-GHz receive (rf-plan §10.1; coexistence cells are data, `arb_conflict`).
   - Acquire is one non-blocking call inside `policy_execute()` and returns busy. There is no queue: a second request takes a new prompt.
   - The holder releases on completion, Back, error, time limit, power-state change and reset. Per-start time limits [A]: NFC field 60 s, 125 kHz field 30 s, IR 10 s; Sub-GHz TX follows the row's duty limit.
   - `load_budget` refuses any switch-on that would break REQ-321 (b) to (d), computing worst-case rail sums from switch states, never from measurement:
     - the 125 kHz field and the 5 V header output are never on together;
     - microSD writes, vibration and the speaker are refused while the NFC field or IR TX is on (firmware may shed them while any emitter is held);
     - 5V0 at most 300 mA and 3V3_MAIN at most 600 mA [A], with header outputs at their worst trips (217 and 268 mA) and header signal pins driven high at 10 mA each [A].
   - A time-limited allowance for the 5 V header with the 125 kHz field (firmware §7.4 rule 2) stays off. It needs power-engineer's thermal basis and a change to REQ-321.
3. **Conducted-path interlock, three states** (names from firmware architecture §7.3; rf-plan §12.5's OPEN, LOAD and BOX map to them):
   - `IL_ANTENNA`: antenna or coil fitted, open air. This is the default, and every unknown, inconsistent or faulty reading counts as it.
   - `IL_TESTLOAD`: the antenna path replaced by a dummy load or test port.
   - `IL_SHIELD`: real coil fitted, device inside the closed shielded enclosure.
   - Each antenna connection (the Sub-GHz switched test connector, the NFC coil flex and the 125 kHz coil) carries a sense path; three sense inputs are in the pin budget.
   - The `IL_SHIELD` sense must be fixture-tied. It is present only while the enclosure lid is closed, identifies the enclosure whose leakage record exists (REQ-417), and cannot be produced by a bare jumper, magnet or loop.
   - Two candidate mechanisms exist: a coded resistor through the enclosure's filtered feedthrough in series with a lid switch (rf-plan §12.5), and a fixture identity record signed with the owner key (firmware §7.3). rf-engineer and electrical-lead choose at schematic time, and security-engineer reviews (FU-09).
   - Allowed combinations:

     | Row `ota` | `IL_ANTENNA` | `IL_TESTLOAD` | `IL_SHIELD` |
     |---|---|---|---|
     | `barred` | refuse | refuse | refuse |
     | `conducted-only` | refuse | allow | refuse |
     | `shielded-ok` | refuse | allow | allow |
     | `permitted` | allow | allow | allow |

   - Sub-GHz rows are never `shielded-ok`: Sub-GHz transmit stays conducted (`IL_TESTLOAD`) even inside the enclosure.
4. **Lab test mode (A8, REQ-420):**
   - Entered only from the settings UI by an owner action (3 s hold [A]) plus the confirm gate, plus a key chip if Matthew enables REQ-216.
   - Refused unless the interlock reads `IL_TESTLOAD`; `IL_SHIELD` does not open it.
   - 10-minute time-out; logged.
   - No veneer, link message, USB command, chip opcode or app call reaches it, checked by a test that enumerates the exported entry points.
5. **Shielded-enclosure test (Table 8.4a A14, requirements 1.0.3):**
   - Armed only from the settings UI by an owner action plus the gate.
   - Ends at fixture removal, after 10 minutes [A] (the architect's choice between rf-plan's 10 and firmware's 30), on any fault and on a power-state change.
   - While a field is on, the sense is polled every 10 ms [A], and the field is switched off within 50 ms [A] of the state leaving `IL_SHIELD`.
   - A banner and the activity indicator stay on, and every start and stop is logged with the interlock state.
   - With no `shielded-ok` row, arming grants nothing: the support ships dormant until compliance-engineer's ruling B (WP-014 part 2) and a signed table.

## Consequences

- An uncertified Proto-A or EVT reader cannot read chips over the air until the table says so; that is REQ-417's intended effect (REV-002 F47). Proto-A chip work uses a certified reader inside its grant (route R2; its FCC ID and IC number are still to be confirmed), or the enclosure once ruling B exists.
- Pins and parts:
  - The `IL_SHIELD` fixture sense adds one MCU input to the pin budget (8 spare before it after REV-003a; electrical-lead, FU-02).
  - rf-plan §10.1 still shows IR allowed with the NFC and 125 kHz fields; rf-engineer aligns it with decision 2 (FU-03).
- Tests:
  - Every initiator tries every pair of the four emitters (16 pairs), and each combination that REQ-321 (b) and (c) forbid, with both header outputs at their limits; the second request is refused and the measured peak stays in budget.
  - The 4 x 3 table above, one case per cell, plus sense chatter, dropout mid-field, forged or replayed fixture identities and a `shielded-ok` Sub-GHz row (rejected as corrupt).
  - Pulling the fixture during a read turns the field off within 50 ms on the scope.
  - A missing or rolled-back table yields zero emissions.
- REQ-321 stays on the O-2 list for Matthew; Table 8.4a gains row A14.

## Sources

- `docs/firmware/architecture.md` revision 2: §5.2, §7.1 to §7.4, §14.1 items 19 to 21.
- `docs/hardware/rf-plan.md` §0 (D-RF2, D-RF7, D-RF8), §10, §12.4 and §12.5.
- `docs/hardware/power-budget.md` §2, §7 and §9, and `docs/hardware/power-architecture.md` §4b (corners re-run 2026-12-02); the architect's re-base in ADR-0013.
- `docs/security/tool-specs.md` §10 (X-2, X-5); `docs/compliance/WP-014-legal-status-canada.md` §7 to §9 and §13; requirements §8.9 notes and REQ-321 (1.0.3).

## Revisions

- 2026-12-02, revision 2 (WP-018 r2; REV-003 R3-F04, F13):
  - The arbiter includes IR, and the load rules follow REQ-321 1.0.3.
  - The interlock gains `IL_SHIELD` and the `shielded-ok` row status, and decision 5 is added.
  - The corner figures are replaced. The first version quoted 2.09 A and 2.13 A without the arbiter, and 1.70 A and 1.74 A with it, at 3.2 V, typical header limits and no IR.
