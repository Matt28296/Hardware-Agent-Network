# Hardline chip format, version 1.0

- Owner: firmware-engineer. Date: 2026-12-02. Status: **draft for the architecture gate.** The format is open: anyone may read or write it (REQ-204). The reference code is `firmware/mcu/lib/chipfmt/` (spike, tests pass, section 9).
- Requirements covered: REQ-204 (open, versioned), 205 (profile and tool-preset content), 207 (signing, owner keys), 209 (capabilities), 210 (nothing that changes limits, region, keys, cloud, debug), 214 (routines), 215 (data), 216 and 217 (key chips, link chips), 218 (phone label), 219 to 222 (insertion and handling), 051 and 084 (provenance, view-only).
- The format is defined by this file and agrees with the code. Where they differ, that is a bug in one of them; the golden vector in section 10 is checked by the C tests and by an independent Python decoder.
- **ASSUMPTION** marks anything not read from a source opened for this task.
- Public repo rule (REQ-422): the format carries Sub-GHz signals only as an opaque blob (section 6.4). Nothing in the public repo describes how to capture or replay them.

## 1. Design rules

1. A chip holds one **record**: a 16-byte header, a body of typed fields, and for signed chips a 73-byte trailer. A record is at most 1,024 bytes (`CHIPFMT_MAX_RECORD`).
2. **A chip describes; it never commands.** There is no field or opcode that sets a frequency, a power level, a region, a key, cloud mode or debug state. Unknown critical fields reject the record, and the opcode and setting-key ranges that would touch protected state are permanently reserved and always rejected (REQ-210).
3. **Everything is parsed strictly.** The parser accepts only an exact length, rejects every reserved bit, duplicate field, field not allowed for the kind, out-of-range value and non-display-safe text, and writes nothing outside its output structure. Output spans point into the caller's buffer (zero copy).
4. **Whether a step needs a confirm press is derived from the library's operation table, never from the chip** (`needs_gate`). A chip cannot mark a step as safe.
5. **Trust comes from a signature checked against the owner's key list**, not from anything inside the record. Unsigned chips are readable but restricted (section 8).
6. Versioning: the major version changes when old readers could misread; the minor version changes only for additions that old readers can safely skip (section 3.3).

## 2. Header (16 bytes, little-endian)

| Offset | Size | Field | Rule |
|---|---|---|---|
| 0 | 2 | magic | bytes `0x43 0x46` ("CF") |
| 2 | 1 | ver_major | must be 1; other values give `E_VERSION` |
| 3 | 1 | ver_minor | any value; readers of 1.0 accept 1.x and skip ignorable fields |
| 4 | 1 | kind | 1 tool, 2 profile, 3 ability, 4 key, 5 link; others `E_KIND` |
| 5 | 1 | flags | bit 0 SIGNED, bit 1 UID_BOUND; bits 2 to 7 reserved and must be 0 (`E_FLAGS`) |
| 6 | 2 | body_len | length of the field area; header + body (+ trailer if SIGNED) must equal the buffer exactly (`E_LENGTH`) |
| 8 | 8 | chip_id | random 64-bit identifier chosen by the writer; shown to the owner, used in the signature domain and in sealed-secret binding |

UID_BOUND is valid only with SIGNED. When set, the signature covers the physical tag's UID, so a record copied to another tag does not verify (section 7).

## 3. Fields

### 3.1 Field encoding

Each field is `id u8, len u8, value[len]`. Field ids `0x01` to `0x7F` are **critical**: an unknown one rejects the record. Ids `0x80` to `0xFF` are **ignorable**: an unknown one is skipped (it is still covered by the signature). Id `0x00` is invalid. A field must lie wholly inside the body (`E_FIELD`). Duplicates are rejected except for the repeatable fields IR, SIGNAL, REF and SEALED (counts below).

### 3.2 Field table

| Id | Name | Value | Allowed in kinds | Limits |
|---|---|---|---|---|
| 0x01 | NAME | display-safe UTF-8 | all (required for all) | 1 to 24 bytes |
| 0x02 | DESC | display-safe UTF-8 | all | up to 80 bytes |
| 0x03 | CAPS | u32 capability mask (section 3.4) | tool, profile, ability | unknown bits are never satisfied by a device (REQ-209) |
| 0x04 | TOOL | tool id u8, then an optional preset blob | tool | tool id 1 to 9 |
| 0x05 | ROUTINE | one to 16 steps (section 4) | tool | at most 16 (REQ-214) |
| 0x06 | PROFILE | pairs of key u8, value u16 | profile | up to 16 settings, keys 1 to 7 only (section 5) |
| 0x07 | ABILITY | ability id u16, param u16 | ability | section 3.5 |
| 0x08 | IR | IR code (section 6.1) | tool | up to 8 |
| 0x09 | SIGNAL | class u8 + opaque body (section 6.4) | tool | up to 4 |
| 0x0A | CONTACT | display-safe UTF-8, "return to owner" text | all | up to 120 bytes |
| 0x0B | NOTE | display-safe UTF-8 | all | up to 200 bytes |
| 0x0C | WIFI | SSID, security mode (section 6.2) | tool | SSID up to 32 bytes |
| 0x0D | REF | kind u8 (1), size u32, BLAKE2b-256 hash | tool | up to 4; size at most 16 MiB |
| 0x0E | SEALED | sealed secret (section 6.3) | tool | up to 2; 81 bytes fixed + ciphertext up to 96 |
| 0x0F | KEYCHIP | mode mask u8 | key | section 6.5 |
| 0x10 | LINKCHIP | link parameters | link | section 6.6 |

The code also checks, per kind, which fields are required (for example a TOOL record needs NAME and TOOL; a ROUTINE needs TOOL; a profile needs PROFILE). The authoritative masks are in `chipfmt.c` (`kind_allowed`, `kind_required`).

### 3.3 Display-safe text

All text is strict UTF-8 (no overlong forms, no surrogates, no code point above U+10FFFF) and must be display-safe: it rejects ASCII control characters, DEL, C1 controls, bidirectional controls, zero-width characters, and a leading or trailing space. This stops chips from spoofing the confirm prompt or hiding text (REQ-050, REQ-159; threat CH series). Text is only ever shown in labelled, length-limited areas (tool-specs C-2).

### 3.4 Capability bits (REQ-209)

| Bit | Meaning | Bit | Meaning |
|---|---|---|---|
| 0 | IR | 5 | GPIO |
| 1 | Sub-GHz | 6 | BadUSB |
| 2 | NFC | 7 | Linux |
| 3 | 125 kHz | 8 | Navi conversation |
| 4 | iButton | 9 | video |

`chipfmt_tool_caps()` and `chipfmt_required_caps()` compute what a record needs; the device compares them with its own. A chip that needs a capability the unit lacks is shown with the message "needs <capability>, available on <tier>" (`CHIP_NEEDS_CAP`, REQ-209), and nothing runs.

### 3.5 Ability ids (Navi spec D8)

`0x0000` to `0x7FFF` are **cosmetic** abilities (animation, sound, theme): they work in restricted mode. `0x8000` to `0xFFFF` are **skill packs** and need an owner-signed chip. `param` is a pack index. Pack content is not on the chip: a REF field with a BLAKE2b-256 hash names the content on the microSD card (REQ-515), so a chip cannot swap what the pack contains. Ability chips never grant tools (G-11).

## 4. Routines (REQ-214)

A ROUTINE field is a sequence of 1 to 16 steps. Each step is `op u8, nargs u8, args[nargs]` (at most 4 argument bytes).

| Op | Name | Arguments | Gate (derived) | Table 8.4a row |
|---|---|---|---|---|
| 0x01 | OPEN_TOOL | tool id 1 to 9 | no | none |
| 0x02 | WAIT | ms u16, 1 to 30,000 | no | none |
| 0x03 | IR_SEND | index u8 into the IR fields | **yes** | A1 |
| 0x04 | SIGNAL_SEND | index u8 into the SIGNAL fields | **yes** | A2 |
| 0x05 | NFC_EMULATE | index u8 into the REF fields | **yes** | A3 |
| 0x06 | BADUSB_RUN | index u8 into the REF fields | **yes** | A5 |
| 0x07 | UART_CONSOLE | baud u32, 1,200 to 3,000,000 | no | none |
| 0x08 | LOGIC_ARM | channel mask u8 1 to 15, ksps u16 1 to 1,000 | no | none |
| 0x09 | GPIO_POWER | rail u8 (1 = 3.3 V, 2 = 5 V), on u8 (0 or 1) | **yes** (proposed) | not in the table yet |
| 0x0A | JOIN_WIFI | none, uses the WIFI field | **yes** | A6 |

Rules enforced at parse time:

- Opcodes `0x80` to `0xFF` are permanently reserved: the record is rejected with `E_FORBIDDEN`. Unknown lower opcodes give `E_OPCODE`.
- Every index must refer to a field that exists (`E_INDEX`). `JOIN_WIFI` needs a WIFI field, and a secured network needs a SEALED field for its key.
- There are no loops, jumps, branches or computed values. A routine always ends.
- **Running a routine** (device side, `chip_svc`): the runner stops at every gated step, shows that step's prompt (built by the MCU from the step, not from chip text), and needs one press for each. Back stops the routine. The chip's own initiator is `CHIP`; the matrix cell for `CHIP` applies (architecture section 5.3). A routine step that the device's region or table forbids is refused with the normal reason code.
- `GPIO_POWER` is the one step whose gate cell is my proposal (architecture section 14.1, item 5): a chip must not be able to power a header pin without a press.

## 5. Profile chips (REQ-205)

PROFILE pairs are `key u8, value u16`. Only these keys exist, each with a range, and values outside the range reject the record:

| Key | Setting | Range |
|---|---|---|
| 1 | brightness | 0 to 100 |
| 2 | volume | 0 to 100 |
| 3 | theme | 0 to 15 |
| 4 | vibration | 0 to 1 |
| 5 | screen timeout, seconds | 0 to 600 |
| 6 | IR repeat | 1 to 10 |
| 7 | LED brightness | 0 to 100 |

Keys `0xF0` to `0xFF` are permanently reserved and always rejected, as is every other unassigned key. A test sweeps all 256 key values. Nothing in a profile can touch region, limits, keys, cloud mode, PIN, debug or update state (REQ-210). A profile chip applies on insertion, visibly, and is undone by removing it or by a settings reset.

## 6. Data fields (REQ-215)

### 6.1 IR

`proto u8` then, for coded protocols, `repeat u8, addr u32, cmd u32`. Protocol ids: 1 NEC, 2 NEC extended, 3 Samsung32, 4 RC5, 5 RC6, 6 SIRC, 7 Kaseikyo, 8 RCA; `0x7F` RAW. RAW carries `carrier_khz u8, n_raw u8` and up to 100 little-endian u16 durations in units of 10 microseconds, alternating mark and space. Any other protocol id is rejected. IR transmission is Table 8.4a row A1 (Free from the UI, Gate otherwise); IR is outside the TX table (REQ-400(c)).

### 6.2 WIFI

`security u8` (0 to 2: open and two secured modes; the exact mapping is fixed with embedded-linux-engineer), `ssid_len u8` (1 to 32), then the SSID (display-safe). Secured networks need the key in a SEALED field (6.3): a chip never carries a plain-text key. The WIFI field never carries a regulatory domain, channel list or power; those come from the device (REQ-419(c)).

### 6.3 SEALED secrets (proposal for WP-011)

A sealed secret lets a chip carry a Wi-Fi key or script secret that only the owner's unit can open. Layout: `purpose u8` (1 Wi-Fi key, 2 script secret, 3 generic), recipient key id (8), ephemeral X25519 public key (32), XChaCha20 nonce (24), Poly1305 tag (16), ciphertext (up to 96). Construction: ephemeral-static X25519 to the recipient's public key, BLAKE2b to derive the key, XChaCha20-Poly1305 with associated data `"seal-v1:" || chip_id || purpose`. Binding to `chip_id` stops a sealed value being moved to another record. The test suite performs a real round trip for a Wi-Fi key. Open to security-engineer's review: the exact construction and where the unit's recipient private key lives (architecture section 10.2).

### 6.4 SIGNAL (opaque)

`class u8` then an opaque body of up to 255 bytes. The library validates the length only and never interprets the body: the semantics of any Sub-GHz content are held outside the public repo (REQ-422, open item O-7). The `class` byte is the chip's claim and is **never trusted**: the device re-derives the class (fixed, rolling, encrypted, unclassified) itself and applies the view-only rules (REQ-084), and content imported from a chip is "imported" origin and cannot be transmitted at all (REQ-051 as tightened in REV-002 F42).

### 6.5 KEYCHIP

5 bytes: `mode_mask u8` (bit 0 BadUSB, bit 1 GPIO power, bit 2 lab mode; zero and bits 3 to 7 rejected), `window_s u16` (how long the key stays valid after insertion, at most 3,600 seconds), `auth_slot u8` (0 to 4, index of a tag authentication key slot), and a reserved zero byte. A key chip must be signed **and** UID-bound (REQ-216), and it only lets the owner enter an optional extra step; **it never replaces the confirm press**, and it never reaches the lab mode on its own (A8 needs the owner action, architecture section 7.2).

### 6.6 LINKCHIP

10 bytes: `fingerprint[8]` (names the paired peer), `secure_file u8` (must be 3: the protected file number on the tag that holds the pairing material, which is read through the tag's own authentication and never stored in the record), `auth_slot u8` (0 to 4). Must be signed and UID-bound (REQ-217). It carries no secret and cannot pair by itself: pairing still needs the owner action A9 and the on-screen code (architecture section 8.3).

### 6.7 REF

`kind u8` (1 = content on the unit's microSD card), `size u32` (at most 16 MiB), `hash` BLAKE2b-256. A REF names big content by hash, so the chip stays small and the content cannot be swapped. The device refuses content whose hash does not match.

## 7. Signature (REQ-207, 216, 217)

- Algorithm 1: **Ed25519** (RFC 8032), software, Monocypher 4.0.2 (BSD-2-Clause OR CC0-1.0, vendored unmodified, `third-party.md`).
- **Trailer, 73 bytes:** `alg u8 (1), key_id[8], signature[64]`. `key_id` is the first 8 bytes of BLAKE2b-256 of the public key; it tells the device which owner key to try. Unknown key id gives `UNKNOWN_KEY`.
- **Signed input:** the ASCII string `chipfmt-v1` followed by a zero byte, then (only if UID_BOUND) `uid_len u8 || uid`, then the whole header and body exactly as on the chip. The trailer is not signed. The domain tag stops a chipfmt signature being replayed as any other signature type.
- UID binding uses the tag's 4-, 7- or 10-byte UID (NTAG are 7 bytes: the tag datasheets themselves could not be opened here, ASSUMPTION; see tag sizes below). A copy on another tag fails verification. Cloning the whole tag, UID included, is not preventable by software, and the format does not claim it is; the TX and gate rules, not the chip, protect safety.
- **Key and link chips must be signed and UID-bound; tool, profile and ability chips may be unsigned** (restricted use, section 8).
- Verification is a callback result: 1 valid, 0 bad signature, -1 unknown key. `chipfmt_verify` returns a trust level.
- Signing is done on the device's secure side with the chip-signing key; it never leaves the device (architecture section 10.2). `chipfmt_b_finish_signed` re-parses its own output, so the encoder cannot emit an invalid record.

## 8. Trust and what each level can do

| Trust level | Meaning |
|---|---|
| UNSIGNED | no signature |
| UNKNOWN_KEY | signature present, key not in the owner list |
| BAD_SIGNATURE | signature present, does not verify (warning, REQ-171) |
| OWNER | valid signature by a key in the owner's list |

`chipfmt_features(record, trust)` returns a bitmask of what the device may do:

| Feature bit | Granted at |
|---|---|
| DISPLAY (show name and text) | every trust level |
| OPEN_TOOL (if the record has a TOOL field), IMPORT_UNTRUSTED (if it has IR or SIGNAL data), ABILITY_COSMETIC (id below 0x8000) | every trust level the library is asked about (restricted mode) |
| ROUTINE, PROFILE, ABILITY_SKILL, DATA_OWNER (IR, SIGNAL or REF data counted as the owner's), WIFI, UNSEAL | OWNER only |
| KEYCHIP, LINK | OWNER only, and only for key and link chips (these kinds get no other feature) |

**Caller rule (open item).** `chipfmt_features` does not look at BAD_SIGNATURE specially: it grants the restricted set. `chip_svc` must therefore reject a BAD_SIGNATURE chip outright and show the REQ-171 warning, before asking for features. This is a known weak spot in the spike; I recommend moving the check into the library (return DISPLAY only for BAD_SIGNATURE) and adding the test, in the next firmware package.

"Imported untrusted" content cannot be transmitted (REQ-051). OWNER trust does not skip the confirm gate: every gated step still needs its press (REQ-214).

## 9. Chip sizes, NDEF label and tag handling

### 9.1 Where the record lives

The record is one NDEF **external-type** record with type `ch.invalid:r1`. **The domain part is a placeholder** in the reserved `.invalid` TLD until the brand step (O-4, REQ-421); the type string is kept short because it costs bytes on every chip. For phones (REQ-218) a second NDEF record, a well-known **Text** record in language `en`, carries a readable label of the form "NAME (Hardline chip)". It is unsigned and phone-only: the device ignores it for any decision, and the code checks that the label's name matches the record's NAME so that a stale label is detected.

- **Type 2 tags** (NTAG): the NDEF message is wrapped in a TLV (`0x03 len ... 0xFE`) in user memory (`chipfmt_t2_wrap`, `_t2_unwrap`).
- **Type 4 tags** (NTAG 424 DNA class): the NDEF file starts with a 2-byte NLEN, then the message.
- The NDEF reader is strict: chunked records are rejected, at most 4 records, message-begin and message-end flags are required, a duplicate chip record is rejected, trailing bytes are rejected; ID fields are skipped.

### 9.2 Size per tag class

| Class | User bytes | Source |
|---|---|---|
| NTAG213 | 144 | NXP product family page (the datasheet PDF itself was blocked: ASSUMPTION for the exact count) |
| NTAG215 | 504 | same |
| NTAG216 | 888 | same |
| Type 4 NDEF file (NTAG 424 DNA class) | 256 (including NLEN) | NXP product summary: 416 bytes in total as 32 CC + 256 NDEF + 128 proprietary; AES-128, 5 keys, 7-byte UID (datasheet PDF blocked: ASSUMPTION) |

`chipfmt_tag_fits()` and `chipfmt_tag_footprint()` give the exact answer for a given record and class. Measured sizes from the test run (record, NDEF message, tag footprint):

| Chip | Record | NDEF | Fits |
|---|---|---|---|
| Unsigned TV chip, name only label | 98 B | 135 B | NTAG213 |
| Signed TV chip (golden vector, section 10) | 171 B | 227 B (label 33 B text) | NTAG215 and up; Type 2 memory 230 B, does not fit NTAG213 |
| Signed key chip | 107 B | 139 B | NTAG213 is marginal (139 B message plus 3 B of TLV wrapper against 144 B: check `chipfmt_tag_fits`); Type 4 file uses 141 of 256 B |
| Heaviest signed tool chip (16 steps, 2 raw IR of 100 durations, 4 coded IR) | 691 B | 727 B | NTAG216 only |

Practical rule: **signed chips need NTAG215 or larger**; the NTAG213 is for unsigned or very small records. Chip hardware choice (REQ-213 cost and the slot design) is rf-engineer's and sourcing's.

### 9.3 Safe handling of unknown, malformed and hostile chips

- The parser never reads outside the record buffer: every length is checked against the remaining bytes before use. Tests: every prefix of a valid record, every single-bit flip of signed golden records (2,114 flips; none gets trusted), 500,000 deterministic mutation iterations under AddressSanitizer and UndefinedBehaviorSanitizer, plus random noise and NDEF mutation, with an invariant check that no output span escapes the input buffer.
- A record that fails parsing yields a zeroed output and one error code. The user sees at most "Unknown chip" (`CHIP_UNKNOWN`), never partial content.
- A chip with a valid format but a higher major version is "newer than this device understands"; it is not guessed at.
- No chip content is ever executed except the 10 routine opcodes, and each of those goes through the same policy path as a button press (`CHIP` initiator).
- The parse and verify code runs in the secure world on a bounded buffer with a hard 1,024-byte cap. Parsing is linear in the record length, so a chip cannot starve the watchdog (target timing unmeasured).
- Insertion handling that is not format: removal in the middle of a read or write (REQ-221, 222) discards the partial result; writes (REQ-206) are verified by reading back.

## 10. Golden vector

A signed TV tool chip, 171 bytes, hex:

```
43460100010152000102030405060708010e4c6976696e6720726f6f6d2054560212545620616e6420736f756e64626172206f6e030401000000050e040101010301000202f401030101080a01040000000800000000080a030707000002000000000126e88ab5574ac2e8b3a96cc5fcb65c72df960fc0404e0302580cfdcf585fdfac7961db5fb6b16cfc56a09b1f4035a2e28fe3fabac435db266451ce597388beee029fb1635e46e807
```

- Header: `CF`, 1.0, kind 1 (tool), flags 0x01 (signed), body length 0x0052 (82), chip id `0001020304050607 08`.
- Body fields: NAME "Living room TV", DESC "TV and soundbar on", CAPS, TOOL, ROUTINE (OPEN_TOOL, IR_SEND, WAIT, ...), two IR codes.
- Test key A (for tests only, never a real key): public key `2152f8d19b791d24453242e15f2eab6cb7cffa7b6a5ed30097960e069881db12`, key id `26e88ab5574ac2e8`.
- Decoded independently by `firmware/mcu/lib/chipfmt/tools/chipdump.py` (Python, `cryptography` package), which verifies the Ed25519 signature: PASS. The C test compares against the same bytes, so a change to the format breaks the build.
- The RFC 8032 known-answer test for Ed25519 also passes in the suite.

## 11. Versioning rules

- 1.0 is this document. A 1.x writer may add ignorable fields (`0x80` to `0xFF`) and new values in non-critical positions; 1.0 readers skip them, and they are still signed.
- Anything that changes the meaning of an existing field, adds a critical field, a kind, an opcode or a flag bit, needs 2.0 or a feature negotiation (a 1.x reader sees "newer" and shows `CHIP_UNKNOWN` rather than guessing).
- Opcodes `0x80` to `0xFF`, profile keys `0xF0` to `0xFF` and flag bits 2 to 7 are never assigned in any version (they are the "forbidden" ranges that REQ-210 relies on).
- `ch.invalid:r1` becomes the final external type at O-4; the `:r1` suffix is the record-format revision of the wrapper, independent of the version above. Changing the domain means chips written before the change need a re-write or a compatibility alias in the reader (decision for chief-architect at O-4).

## 12. Error and trust mapping to the user and the Navi

| Library result | Event or reason code (architecture 6.4) | What Matthew sees |
|---|---|---|
| `E_MAGIC`, `E_VERSION`, `E_KIND`, `E_TRUNCATED`, `E_LENGTH`, `E_SIZE`, `E_FIELD*`, `E_UTF8`, `E_RANGE`, `E_STEPS`, `E_INDEX`, `E_NDEF` | `CHIP_UNKNOWN` | "Unknown chip" |
| `E_FORBIDDEN`, `E_OPCODE`, `E_FLAGS` | `CHIP_FORBIDDEN` | "This chip tried to change something protected" |
| `E_SIG_REQUIRED`, `E_UID_REQUIRED`, trust UNSIGNED where a signature is needed | `CHIP_UNSIGNED` | "Unsigned chip: restricted use" |
| trust BAD_SIGNATURE | `CHIP_BADSIG` | warning (REQ-171) |
| trust UNKNOWN_KEY | `CHIP_UNKNOWN_KEY` | "Not signed by one of your keys" |
| required capability missing | `CHIP_NEEDS_CAP` with the capability bit and tier | "Needs <capability>, available on <tier>" (REQ-209) |
| `E_ARG`, `E_NOSPACE`, `E_SIGN` | internal | not shown (programming errors) |

## 13. What is not in this format

Over-the-air signals the device may not send (REQ-084), any regulatory or power setting (REQ-210), arbitrary files, scripts that run code, executable plug-ins, and anything that grants or revokes a permission. A future skill-pack format (ability ids from `0x8000`) will be specified with ui-engineer and edge-ai-engineer and signed the same way.

## 14. Verification

Run `firmware/mcu/test-host.sh` from any directory. It builds the library with strict warnings and `-Werror`, builds the vendored Monocypher, runs the tests under AddressSanitizer and UndefinedBehaviorSanitizer, runs them again optimised, and prints `PASS: firmware/mcu host tests`.

Result on 2026-12-02 with gcc 13.3.0 (Ubuntu): `PASS: 4492 checks` in both builds. The sanitizer build runs 500,000 mutation-fuzz iterations; the optimised build 166,666. A clang 18.1.3 build with `-Wconversion -Werror` compiles clean and passes the same 4,492 checks without sanitizers (the clang sanitizer runtime is not installed in this environment, so `CC=clang test-host.sh` fails at link; gcc is the supported configuration). `gcc -fanalyzer` reports nothing. The libFuzzer harness `lib/chipfmt/fuzz/fuzz_parse.c` exists but **was not run**: the compiler runtime is missing here, and `test-host.sh --fuzz` prints a SKIPPED line instead. Target timing (parse, Ed25519 verify on the U585) is unmeasured.
