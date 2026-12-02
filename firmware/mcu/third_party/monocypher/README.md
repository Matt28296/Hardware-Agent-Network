# Monocypher (vendored, unmodified)

- Upstream: https://github.com/LoupVaillant/Monocypher, tag 4.0.2, files `src/monocypher.c`, `src/monocypher.h`, `src/optional/monocypher-ed25519.c`, `src/optional/monocypher-ed25519.h`, `LICENCE.md`.
- Fetched 2026-12-02 over HTTPS from raw.githubusercontent.com into an isolated directory, header read before use, then copied here without edits.
- Licence: dual BSD-2-Clause OR CC0-1.0 (SPDX line in each source file). Chosen for this project: BSD-2-Clause (keep the notice in the source files).
- SHA-256 of the files as fetched:
  - `monocypher.c` 02174117935699d418443c75a558a287deb06ef8cf7c1adced61d9047d2f323d
  - `monocypher.h` fcaf6ed771358bb4f40fba016f6518ae86ec02b1b877d2cc35ad92d3a26fd7b3
  - `monocypher-ed25519.c` 97d581639dfa72be08a6d57deb7d79b736be001cb416819cab196d22559d242b
  - `monocypher-ed25519.h` 3a3035181f991a158d0e1c7567258f0bae8ba0f1f23c5512b4a1db1b3c9730ce
  - `LICENCE.md` a5781770269d2516e52ba4863f790c10a16da4089a1e81823aee19ff1e9026b0
- Used for: standard Ed25519 (RFC 8032, SHA-512) via the optional `monocypher-ed25519` files, BLAKE2b, X25519 and XChaCha20-Poly1305 in the chip format spike tests. Not yet audited by security-engineer (WP-011): using it on the target is a proposal, not a decision.
- Logged in `docs/firmware/third-party.md`.
