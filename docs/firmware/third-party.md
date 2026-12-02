# Third-party code and licence log (firmware)

- Owner: firmware-engineer. Updated 2026-12-02. compliance-engineer's licence register should list every row marked "in the tree".
- Rule: every borrowed file, library or snippet is logged here before it is merged: name, version or tag, source URL, licence, files, how it is used, and who reviewed it.

## 1. In the tree

| Component | Version | Upstream | Licence | Where | Use | Review |
|---|---|---|---|---|---|---|
| Monocypher | 4.0.2 (git tag) | https://github.com/LoupVaillant/Monocypher | **Dual BSD-2-Clause OR CC0-1.0** (SPDX line in each source file). Chosen for this project: BSD-2-Clause, keep the notice | `firmware/mcu/third_party/monocypher/` (`monocypher.c`, `monocypher.h`, `monocypher-ed25519.c`, `monocypher-ed25519.h`, `LICENCE.md`), vendored **unmodified** | Ed25519 (RFC 8032, SHA-512 variant via the optional ed25519 files), BLAKE2b, X25519, XChaCha20-Poly1305 for the chip format library and its tests | Not yet audited by security-engineer (WP-011); use on the target is a proposal, not a decision |

SHA-256 of the files as fetched on 2026-12-02 (they match the tree; also in `firmware/mcu/third_party/monocypher/README.md`):

- `monocypher.c` 02174117935699d418443c75a558a287deb06ef8cf7c1adced61d9047d2f323d
- `monocypher.h` fcaf6ed771358bb4f40fba016f6518ae86ec02b1b877d2cc35ad92d3a26fd7b3
- `monocypher-ed25519.c` 97d581639dfa72be08a6d57deb7d79b736be001cb416819cab196d22559d242b
- `monocypher-ed25519.h` 3a3035181f991a158d0e1c7567258f0bae8ba0f1f23c5512b4a1db1b3c9730ce
- `LICENCE.md` a5781770269d2516e52ba4863f790c10a16da4089a1e81823aee19ff1e9026b0

Dev-only tool dependency (not shipped): the Python `cryptography` package, used by `firmware/mcu/lib/chipfmt/tools/chipdump.py` as an independent decoder. Its licence (Apache-2.0 or BSD-3-Clause, ASSUMPTION) is not verified.

## 2. Candidates, not in the tree (decisions pending)

| Component | Purpose | Licence | Status |
|---|---|---|---|
| Zephyr RTOS | Non-secure world RTOS (architecture section 4) | Apache-2.0 (ASSUMPTION: docs not opened) | Candidate; the Phase 3 spike decides |
| FreeRTOS kernel | Fallback RTOS | MIT (search-result title of the kernel's licence file) | Candidate |
| Eclipse ThreadX | Alternative RTOS | MIT (ASSUMPTION) | Rejected for now |
| STM32 HAL and CMSIS, LL drivers | Peripheral access | BSD-3-Clause for ST HAL, Apache-2.0 for Arm CMSIS (both ASSUMPTION) | Decision at the spike; read the licence file in the package that is used |
| MCUboot | Possible boot layer | Apache-2.0 (ASSUMPTION) | Compared in ADR A.2, not chosen |
| ST25R3916 vendor library (RFAL) and CC1101 driver code | Radio chip drivers | ST's own licence: unread (ASSUMPTION) | Unresolved: check before Phase 4; sourcing and compliance-engineer |

## 3. Flipper Zero firmware reuse log (GPL-3.0)

**Nothing has been copied, vendored, translated or paraphrased from the Flipper Zero firmware.** No Flipper or Capcom names, logos, assets or characters are used. Option analysis: `o6-flipper-reuse-options.md`. If O-6 is ever decided in favour of reuse, each reused file gets a row here with the upstream path, commit, licence header and the GPL-3.0 consequences.

| Date | Upstream file | Commit | Where used | Notes |
|---|---|---|---|---|
| (none) | | | | |

## 4. Consulted, not copied

- Public specifications and datasheets only: RFC 8032 (Ed25519, via the known-answer test in the suite), NFC Forum NDEF and tag type specifications (as summarised by NXP product pages; PDFs not opened), ST product pages and training decks (listed in `architecture.md` Appendix B). No source code was consulted for the chip library.

## 5. Process

1. Before adding any file from outside, record its licence, version and checksum here.
2. Keep vendored files unmodified. A patch goes in a separate file with a note here.
3. Anything GPL-3.0 or similar copyleft is not added without Matthew's decision at O-6.
4. Anything that would implement a barred feature (CLAUDE.md) is not added, whatever its licence.
