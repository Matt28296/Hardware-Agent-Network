# O-6 input: reusing Flipper Zero firmware code, options and costs

- Owner: firmware-engineer. Date: 2026-12-02. Status: **input for Matthew's decision on open item O-6. This is not a licence opinion**; compliance-engineer gives the legal and licence view later. Nothing here copies, vendors or quotes Flipper code, and nothing has been reused (log in `third-party.md`).
- Labels: **ASSUMPTION** marks anything not read from a source opened for this task. Most of what is said about the internals of the Flipper firmware is from memory and must be checked against the repository before a decision rests on it. The repository page and the GPL text on gnu.org could not be opened in this session (blocked); they were not retried.

## 1. What was verified

| Fact | Source |
|---|---|
| The Flipper Zero firmware repository is licensed GPL-3.0 and is written mainly in C | repository statistics page on ossinsight.io (search result, opened 2026-12-02); about 16.8k stars at that time. The primary repository page was blocked |
| The Flipper Zero hardware schematics page says the files are for "educational purposes only" and states no open licence | Flipper hardware documentation page (as read earlier in this task; wording is the page's) |
| Project rule: reusing Flipper Zero firmware brings GPL-3.0 obligations; log every reuse; no Flipper or Capcom names, logos, characters or assets in the product | `CLAUDE.md` safety, legal and IP rules |
| REQ-414: the project's own repository licence is not yet chosen; REQ-422 and O-7: no RF capture or replay code in the public repo; REQ-084 and 402: no rolling-code, keyless-entry or similar features | `docs/requirements.md` v1.0.1 |
| REV-002 F38 and the owner-path note: the owner may reflash their own unit | REV-002 |

## 2. What there might be to reuse (ASSUMPTION, from memory, to be checked)

| Area | What I believe the Flipper firmware has | Usefulness to Hardline |
|---|---|---|
| Kernel layer | FreeRTOS plus a thin wrapper layer for threads, queues, timers and a pub-sub event system | Low. We choose our own split (architecture section 4); a wrapper written for one MCU does not fit a TrustZone split |
| Hardware drivers | ST HAL (BSD-3-Clause, ASSUMPTION) with a driver layer for display, buttons, vibration, sub-GHz chip (CC1101), NFC chip (ST25R3916 via ST's RFAL), 125 kHz, iButton, IR, SD card | Medium for ideas, low for code. Hardline's MCU is a different part (STM32U585, not STM32WB55), so MCU-specific code does not carry over; chip-level drivers for the CC1101 and ST25R3916 could be reused if the radio parts match |
| Protocol libraries | Decoders for many Sub-GHz, NFC, 125 kHz and IR protocols, some of them rolling-code or card-cloning related | **Cannot be used** where they enable what REQ-084, REQ-402 and the charter bar. IR protocol tables (NEC, RC5 and similar) are public standards and trivial to write fresh |
| File formats | Text formats for saved IR, Sub-GHz, NFC, RFID files | Not suitable: Hardline has its own open format with signing and limits (`chip-format-v1.md`) |
| UI toolkit | Canvas and view stack for a 128 x 64 monochrome display | None: Hardline has a 240 x 320 colour display |
| Apps | The tools themselves (Sub-GHz, NFC, and so on), the file browser, the settings | Low: Hardline's tools sit behind a policy and confirm gate that the Flipper design does not have, and its ownership and provenance model differs |
| Bootloader and updater | A bootloader that updates from SD card or USB, with a DFU-style recovery | Idea only: Hardline needs signed images, anti-rollback and a secure/non-secure boot stage (architecture section 10) |

Net finding: the code that carries Hardline's safety claim (policy, TX table, gate, signed update, chip format) has no equivalent in the Flipper firmware, so it would be written fresh in any case. What reuse could save is plumbing: a few chip drivers and protocol tables.

## 3. What GPL-3.0 would require (ASSUMPTION: the licence text was not opened; compliance-engineer to confirm)

If any GPL-3.0 licensed code is copied into the firmware, then as I understand the licence:

1. **The combined firmware is a work based on that code and must be offered under GPL-3.0** as a whole when it is conveyed (given to anyone, including selling or giving out units or images). The whole of the linked MCU image is at risk of being covered; separate programs communicating over a link are normally not, but that boundary needs a legal view.
2. **Complete corresponding source** must be available to every recipient, with the build scripts needed to build it.
3. **Licence and copyright notices** are kept; changes are marked.
4. **Installation information** (section 6 for "User Products"): if the device is a consumer product that the recipient can install modified firmware on, the recipient must be given the means to do so, and the product must not stop modified firmware from running. This directly conflicts with a design where the device only runs signed firmware to protect the legal limits (REQ-419, REQ-455, F38) unless the owner can unlock or replace the signing key on their own unit. The design already keeps an owner path (REQ-455, ROM bootloader or SWD with an owner action), but whether that satisfies the clause for units given to others is a question for compliance-engineer. **For units that only Matthew owns and operates, GPL conveyance rules are not triggered at all** (ASSUMPTION), so this matters at release (Phase 6), not now.
5. **No further restrictions**: a ban on modified firmware as a licence term, or a patent or trademark condition that stops downstream use, is not allowed.
6. **Compatibility.** GPL-3.0 code cannot be combined with code under licences that add restrictions; permissive licences (BSD, MIT, Apache-2.0 with its patent terms, ASSUMPTION) combine into a GPL-3.0 work, but not the other way round: a permissively licensed Hardline would not be possible for a binary that includes GPL-3.0 code.

Interaction with the project's own decisions: it would fix REQ-414 (repository licence) as GPL-3.0 for at least the MCU firmware; REQ-422 and O-7 (what is withheld from the public repo) would be hard to keep, because a GPL-3.0 combined work must publish all of its source; and "closing" a published RF capability would be impossible for that image.

## 4. Options

| | A. Fork or port Flipper firmware | B. Write fresh, reference permissive code only (recommended) | C. Selective copy of small GPL-3.0 pieces, whole firmware under GPL-3.0 |
|---|---|---|---|
| What it means | Start from their tree, strip and rebase on STM32U585 | Own code base per the architecture; use datasheets, ST's and vendors' examples (check their licences), public standards; read Flipper code only as a behaviour reference, not to copy | Copy specific drivers or tables; accept GPL-3.0 for the MCU image |
| Saves | The most plumbing: bring-up months (ASSUMPTION: 2 to 4 person-months of a one-engineer effort for drivers, USB, storage, file formats) | Nothing at start; no obligations | A fraction of option A (ASSUMPTION: 0.5 to 1.5 person-months for chip drivers and protocol tables) |
| Costs | Re-architecture to fit TrustZone and the policy layer would touch most of the code; the safety claim would sit on code that was not designed for it; barred protocol code must be deleted and audited; GPL-3.0 for the MCU image; assets and names must be scrubbed (IP rule) | Fresh drivers: ASSUMPTION 3 to 6 person-months for the MCU layer to bring-up level; chip format and gate already started (spike done) | Mixed provenance; license tracking per file; REQ-414, 422, O-7 effects as in section 3; hardware differs, so little is directly reusable |
| Licence outcome | GPL-3.0 for the MCU firmware | Free to choose (REQ-414): permissive or copyleft | GPL-3.0 for the MCU firmware |
| Fit with REQ-419, 455 | Poor without rework | Designed for it | Moderate |
| Fit with REQ-422 and O-7 | Poor (everything published) | Good (nothing withheld has to be written in the public tree) | Poor |
| Main risk | Hidden barred features and the safety claim sitting on unreviewed code | Slower start; more bring-up bugs of our own | Licence confusion; partial reuse that saves little |

All person-month figures are ASSUMPTION, from experience, not from a source; they are ranges for ordering the options, not estimates for a plan. program-manager should price them if Matthew wants numbers.

## 5. Recommendation

**Option B: write fresh, using permissive, vendor and standards sources.** Reasons: the parts that make Hardline safe do not exist in the Flipper firmware; the MCU differs, so little code transfers; GPL-3.0 would cut across REQ-414, REQ-422/O-7 and the signed-update design; and the plumbing that reuse would save is the cheapest part of the work. The spike already shows the central new pieces can be written and tested quickly.

Revisit only if Matthew **deliberately chooses GPL-3.0 for the whole repository**. In that case option C becomes an option on cost grounds only, subject to compliance-engineer's view of section 6 of the licence, and still excluding every barred feature and every Flipper name and asset.

Rules to follow whichever option is chosen:

- Read the Flipper repository for behaviour only if needed, and note it in `third-party.md` under "consulted, not copied". Do not paste, translate line by line, or keep Flipper source in the tree.
- Check the licence of every other source before use; log it in `third-party.md` before it is merged.
- Never reuse Flipper or Capcom names, logos, characters, icons, animations or sounds (charter IP rule).
- Never import protocol code for rolling-code, keyless-entry, payment-card cloning, jamming or deauthentication functions, whatever the licence.

## 6. Open questions

1. Is GPL-3.0 for the whole repository something Matthew wants (REQ-414)? If yes, option C becomes legitimate; if no, B stays.
2. Does the owner-unlock path (REQ-455, F38) satisfy GPL-3.0 section 6 for units given to others? Only relevant for option A or C: compliance-engineer.
3. Does anything in the planned parts (CC1101, ST25R3916) require vendor libraries with their own licences (ST's RFAL licence terms were not read: ASSUMPTION)? sourcing and compliance-engineer, before Phase 4.
4. Should a clean-room rule be written down (nobody who has read specific Flipper source writes the matching module)? Not needed for B if nothing is copied; it matters only for a dispute.
