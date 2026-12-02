# ADR-0014: RF transmit enforcement: default-deny TX table, RF arbiter and conducted-path interlock

- Status: Proposed, for the architecture gate
- Date: 2026-12-02
- Decider: Matthew at the architecture gate (G2), on chief-architect's recommendation (touches the charter's radio rules). Built from firmware-engineer (WP-020), rf-engineer (WP-008), power-engineer (WP-005) and security-engineer (WP-011 X-2)

## Context

- REQ-400(a) and 419(a): every MCU-domain radio, reader fields included, transmits only on channels the TX limits table lists, enforced by MCU firmware; REQ-417: no over-the-air use of uncertified radios until a legal basis is recorded; REQ-420: the lab test mode is conducted only. Radiocommunication Act s.4(4)'s jammer definition makes a continuous carrier from an uncertified device risky (requirements §8.9 notes; WP-014).
- rf-plan D-RF7: 13.56 MHz x 32 = 433.92 MHz exactly, so the NFC field and Sub-GHz use must not overlap. WP-005: with all of NFC field, 125 kHz field and Sub-GHz transmit on, plus both header outputs and full backlight, peak battery current with the charter's 20% margin is 2.09 A (2.13 A with the Orient backlight) against the cell protection's 2 A minimum trip; with only one of them on it is 1.70 A (1.74 A).
- firmware-engineer and security-engineer (X-2) note that without hardware, "conducted only" is a procedure, not an enforced state.

## Options considered

| Topic | Options | Chosen and why |
|---|---|---|
| Where limits live | (a) signed data table read only by the secure world, radio driver programmed from the table row; (b) limits compiled into firmware; (c) limits in each radio's registers set at boot | **(a)**: compliance-engineer can publish a new signed table without a firmware build; absent, unsigned, rolled-back or corrupt means zero rows (default deny) |
| One emitter at a time | (a) firmware arbiter in the secure world's radio service; (b) hardware interlock gates on the radio enables; (c) none | **(a)**, written as derived requirement REQ-321: all three emitters sit behind one secure module and one shared SPI bus, so one arbiter sees every request; (b) needs real-time transmit-enable signals that are not yet confirmed (CC1101 GDO list and the ST25R3916B field-on signal unread) and is reconsidered then; (c) fails the power budget and coexistence |
| Conducted-only rows and the lab mode | (a) a hardware interlock that tells the MCU an antenna is disconnected and a test load or port is attached; (b) procedure only | **(a)**: without a sensed interlock, conducted-only rows and the lab mode behave as barred |

## Decision

1. **TX limits table:** a signed, versioned blob (format version, region ID, anti-rollback serial, Ed25519 signature by a firmware verification key) with one row per band or channel per region: band, channels, maximum power, duty cycle, legal basis, over-the-air status (barred, conducted only, permitted) and protocol class, with rows for NFC and 125 kHz reader operation. compliance-engineer authors the rows (WP-014 part 2); firmware-engineer owns the container. No caller supplies a frequency, power register or duty cycle; the driver clamps again at register level; power and duty are counted per band in secure memory. 868 MHz is receive-only in the Canada region. IR and iButton are outside the table (REQ-400(c)) but inside the confirm-gate matrix, indicator and log.
2. **RF arbiter (REQ-321):** the secure radio service allows at most one of NFC field, 125 kHz field and Sub-GHz transmit at a time, and keeps the NFC field and Sub-GHz receive apart by default (rf-plan §10.1). It also holds the sustained-load rules of ADR-0013.
3. **Conducted-path interlock:** each antenna connection (the Sub-GHz switched test connector, the NFC coil flex and the 125 kHz coil) carries a sense path that lets the MCU tell an antenna from a test load or test port. The mechanism (a sense contact on the switched connector, an identity pin on the coil flex that a dummy-load board ties differently, or a DC-detect on the test port) is chosen by rf-engineer and electrical-lead at schematic time. Conducted-only rows, and the lab mode (A8, REQ-420), are usable only while the interlock reads "test load attached"; otherwise they behave as barred.
4. **Lab test mode:** entered only from the settings UI by an owner action (3 s hold [A]) plus the confirm gate (plus a key chip if Matthew enables REQ-216); refused unless the interlock reads closed; 10-minute time-out; logged. No veneer, link message, USB command, chip opcode or app call reaches it, checked by a test that enumerates the exported entry points.

## Consequences

- An uncertified Proto-A or EVT reader cannot read chips over the air until the table says so; that is REQ-417's intended effect (REV-002 F47). Proto-A chip work uses a certified reader (route R2) or the shielded box once compliance-engineer gives a written view.
- New derived Must REQ-321 joins the O-2 list for Matthew.
- Tests: every initiator tries to start two emitters together and with both header outputs at their limits; the second emission is refused and the measured peak stays in budget; interlock open makes conducted-only rows and A8 refuse; a missing or rolled-back table yields zero emissions.

## Sources

`docs/firmware/architecture.md` §5.2, §7.1 and §7.2; `docs/hardware/rf-plan.md` §0 (D-RF2, D-RF7, D-RF8), §10 and §12; `docs/hardware/power-budget.md` §2 and §7 (corner currents, re-run 2026-12-02); `docs/security/tool-specs.md` §10 (X-2, X-5); `docs/compliance/WP-014-legal-status-canada.md` §7 to §9; requirements §8.9 notes.
