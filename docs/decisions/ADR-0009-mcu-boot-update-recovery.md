# ADR-0009: MCU boot, update and recovery

- Status: Proposed, for the architecture gate. One sub-decision (the remedy for a lost signing key) is listed for Matthew.
- Date: 2026-12-02
- Decider: Matthew at the architecture gate (G2), on chief-architect's recommendation. Prepared by firmware-engineer (WP-020, `docs/firmware/architecture.md` Appendix A.2)
- Reversible: the flash plan and the image format, until the first signed image ships; the key scheme, once keys are generated, only by physical re-provisioning

## Context

REQ-455 and REQ-419(e) say the MCU itself verifies every MCU image and TX limits table, never Linux or a USB host, and that nothing outside the MCU can drive its boot strap or reset lines (REV-002 F38). REQ-500 to 503 ask for USB and offline updates that survive power loss; REQ-501 and REQ-512 ask for a recovery mode and a path that cannot be bricked; REQ-460 and REQ-465 cover keys. Threats FW-1, FW-3, FW-5 and FW-6 and proposal G-4 (anti-rollback, lost-key path) apply.

## Options considered

| Option | Pros | Cons | Cost and risk |
|---|---|---|---|
| **Immutable secure boot stage and recovery image, two internal slots (primary and staging), anti-rollback counters (chosen)** | Updates over USB or microSD without special hardware; power-safe; only the MCU verifies; recovery needs no working application | 864 KB per slot caps image size; a copy step at boot | Uses the 2 MB flash fully |
| Hardware dual-bank swap | Fast atomic switch | Persistent data cannot live in a swapped bank | Data-area redesign |
| MCUboot with its own slots | Mature (Apache-2.0, ASSUMPTION) | Fit with the secure/non-secure split and our recovery unproven | Needs a spike |
| Single slot, recovery only | Simple | Every failed update needs recovery; no update without a card or tether | Poor use |

## Decision

- Flash plan (2 MB; 128 pages of 8 KB per bank, DS13086 §3.4 p.24 as read by REV-003, R3-F21): boot stage 0 and recovery 192 KB, secure, write-protected and hidden after use; data area 128 KB (anti-rollback counters, key records, two copies of the TX table, provenance records, companion record, log ring); primary and staging slots of 864 KB each (secure image budget 192 KB, non-secure 672 KB).
- Ed25519 signatures (RFC 8032) over a signed image header, BLAKE2b-256 content hashes, monotonic security-version counters that factory reset does not erase. Software crypto: Monocypher 4.0.2, vendored unmodified, BSD-2-Clause OR CC0-1.0; its use on target is subject to security-engineer's review and a licence-register row (compliance-engineer).
- Linux and USB hosts only deliver bytes into the staging slot through a data-only channel; the boot stage re-verifies before copying and never trusts an earlier result. Firmware never jumps to the ROM bootloader.
- Development builds are signed too and run only where the owner action "allow development builds" (A9) is set. Release posture: TrustZone on, readout protection above level 0, debug locked, password unlock plus A9 (REQ-457). No one-way option (readout level 2) is ever set on Matthew's units.
- Physical owner paths: SWD and the ROM bootloader (BOOT0 button inside the case) remain; they need physical access and fall outside the region-lock claim (REQ-419(e), REQ-512).
- **For Matthew:** a lost or stolen signing key is handled by physical re-provisioning over SWD, which erases user data (two verification-key slots allow a planned key change by an image signed with the old key). Recommended: accept. A stronger scheme can be asked for.

## Consequences

- REQ-502: a power loss during streaming leaves the primary slot running; during the copy, a progress marker lets the boot stage resume; if both slots are invalid the boot stage enters recovery.
- An update does not start below 30% charge without a charger [A]; the flash write guard refuses writes on low supply (REQ-320).
- Bypass tests (REQ-419): unsigned image and modified TX table sent from root on Linux and from a USB host are refused (negative tests NT-100 and NT-101 style).
- The ROM bootloader supports USB FS DFU on the U585 (DS13086 §3.7 p.31, as read by REV-003, R3-F21). Its behaviour with TrustZone on and the readout-level behaviour are ASSUMPTIONS until AN2606 and RM0456 are read in the Phase 3 spike.

## Sources

`docs/firmware/architecture.md` §5.5, §10 and Appendix A.2 (citing the ST STM32U585 product page and ST's WB security training deck, opened 2026-12-02); `docs/firmware/third-party.md` §1 (Monocypher version, licence and file hashes); `firmware/mcu/third_party/monocypher/LICENCE.md` (opened 2026-12-02: dual BSD-2-Clause and CC0); `docs/security/threat-model.md` §5.2 and §8 (G-4).

## Revisions

- 2026-12-02, revision 2 (WP-018 r2; REV-003 R3-F17, F21): the 8 KB page and USB DFU closed from REV-003's reading of DS13086; TrustZone-on behaviour stays open; reversibility stated.
