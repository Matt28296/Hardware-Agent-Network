# Fixed-code classification method (REQ-084)

- Work package: WP-011, part 2 of 4. Owner: security-engineer. Date: 2026-12-02. Status: **draft for the architecture gate. Method only: no decoder, capture or replay code.**
- Closes: REV-001 F03 (record anything, replay anything) and the protocol-list part of REV-002 F40.
- Rules served: REQ-084, 051, 082, 400, 402, 419; WP-014 D1, D2, D4.
- Sources: see `tool-specs.md` section 0.2 (DS-HCS301, DS-PT2262, FZ-READ, FZ-FMT). Same caveat: the fetch tool summarised each page.

## 1. Principle

A Sub-GHz capture may be retransmitted only if it is **positively classified** as fixed-code, by evidence, and its origin is the owner's own equipment. Everything else is view-only, in every build, raw or decoded (REQ-084). The method fails closed:

1. Unknown is view-only. No evidence, no replay.
2. The most restrictive finding wins. If anything points to rolling, hopping, encrypted or vehicle use, the capture is view-only, even when another test says fixed.
3. Classification is re-derived by the MCU from the signal at transmit time. A class written in a file, or set by Linux, the Navi, an app or a chip, is advisory and is never trusted.
4. The allow-list is signed firmware data. Adding to it needs an evidence pack, two reviewers and a signed update. Removing from it needs only one new doubt.

## 2. Classes

| Class | Name | Definition | Operations |
|---|---|---|---|
| **F** | Fixed-code, replayable | The protocol is on the allow-list; the transmitted code does not change between presses of the same button; the primary source shows no counter, cipher, challenge or time element; no vehicle-entry or immobiliser use is documented for the family | Receive, decode, save, view. Retransmit with the gate only if origin is `own-capture` or `owner-signed`, the channel is in the TX limits table, and REQ-417 is met |
| **R** | Rolling or hopping | The primary source shows a counter, hop, sync or window that changes the transmitted word | Receive, **recognise**, save, view. Never retransmitted. Encrypted part never decoded. No manufacturer keys |
| **E** | Encrypted or authenticated | The primary source shows a cipher, MAC or challenge-response, with or without a counter | As R |
| **V** | Vehicle-possible | The family is documented for, or commonly sold into, vehicle entry, alarms or immobilisers, whatever its cipher | As R, plus an on-screen note. A V flag can be cleared only by compliance-engineer with a written reason in the evidence pack |
| **U** | Unclassified | Raw recordings, BinRAW-style recordings, frames that match no entry, partial frames, decoder errors, imported files with no origin, and anything ambiguous | As R |

Precedence when more than one finding applies: **E, R, V, U all outrank F.** A capture reaches F only if no other class applies.

Why V exists: D2 bars vehicle tooling, and a simple fixed encoder family can sit in a vehicle alarm remote as readily as in a garage door (ASSUMPTION: general knowledge, not shown from an opened source). The method cannot tell the two apart by waveform, so the family is judged by what its primary source says it is for, and by the origin rule (section 5). Residual risk is in `threat-model.md` section 9.

## 3. Decision procedure

This is the procedure the host-tested classifier library implements and the MCU re-runs at transmit time. It is stated as ordered checks so each can be a test case.

```mermaid
flowchart TD
    A[Saved capture, request to send] --> B{Origin valid?<br/>MAC checks, origin own-capture or owner-signed}
    B -- no --> VO[View-only: class U]
    B -- yes --> C{Whole frame matches ONE allow-list entry?<br/>all fields, length, timing tolerance}
    C -- no match or more than one --> VO
    C -- one entry --> D{Entry class}
    D -- R, E, V, U --> VO
    D -- F --> E{Repeat check: at least 2 frames of the same press<br/>identical within the entry's tolerance?}
    E -- no or only 1 frame --> VO
    E -- yes --> F{Other presses of the same button in this capture set<br/>identical?}
    F -- differs --> VO
    F -- identical or none --> G{Channel and power in TX limits table,<br/>REQ-417 met, region set?}
    G -- no --> VO
    G -- yes --> H[Offer Send: prompt and confirm gate]
```

Ordered checks:

| # | Check | Fail result | Why |
|---|---|---|---|
| 1 | Origin record present, MAC valid under a device key the MCU holds (section 5), origin is `own-capture` or `owner-signed` | U | F40, D4 |
| 2 | The capture is a decoded frame, not a raw or BinRAW recording | U | REQ-084 "any raw capture not so classified"; FZ-FMT says BinRAW can emulate nearly all static protocols, so it is a bypass if allowed |
| 3 | The frame matches **exactly one** allow-list entry on every field the entry defines (modulation family, bit count, framing, field layout, timing within the entry's tolerance) | U | Partial or double matches are ambiguous |
| 4 | The entry's class is F and the entry carries no V flag and is not frozen (section 8) | R, E, V or U | Precedence |
| 5 | Repeat check: the capture contains at least two frames from one press, bit-identical within the entry's tolerance | U | A rolling word differs on every press. Two frames from one press can still be identical in a rolling system that repeats a word within a press, so check 5 alone does not prove fixed code. It is a screen, never evidence |
| 6 | Press-to-press check, where the capture set holds more than one press of the same button: the decoded code is identical | U | A fixed code does not change between presses |
| 7 | Channel, power, duty and burst length are in the TX limits table for the configured region; REQ-417 is met; region and lawful-use acceptance are done | not offered | REQ-400, 401, 417 |
| 8 | Confirm gate and prompt (C-3 in `tool-specs.md`) | not sent | REQ-159, 172 |

The classifier never reports "probably fixed". It returns a class and the number of the failing check.

## 4. Evidence each class needs

Evidence is written once per protocol family in an **evidence pack** (section 6). Rules follow the project's datasheet-first rule: a source opened during the task, cited with URL and section or page; anything else is marked ASSUMPTION and counts as no evidence.

### 4.1 Class F (to be on the allow-list)

All of E-F1 to E-F6 are required.

| ID | Evidence | Acceptable form |
|---|---|---|
| E-F1 | The primary source for the encoder family (manufacturer datasheet or standard), opened and cited | URL, section, page |
| E-F2 | A statement, or a block diagram or feature list, showing that the transmitted code is set by pins, fuses or one-time programming, and that the part has **no** counter, hop, cipher, MAC or challenge-response | Quote with section. If the source is silent, say so in the pack and rely on E-F3 as corroboration only; the entry then stays "pending" until a reviewer accepts it in writing |
| E-F3 | Bench corroboration: frames from at least 10 presses of at least 2 buttons on a reference remote Matthew owns or a bench-built encoder, captured through the conducted or wired test path, bit-identical per button | Test record in `docs/test/`. Corroboration, never the only evidence |
| E-F4 | The frame specification used by the decoder: modulation family, bit count, field layout, timing tolerance | From E-F1. No timing taken from third-party captures of equipment Matthew does not own |
| E-F5 | Application scan: the source's stated applications and typical uses read, and any vehicle-entry, alarm or immobiliser use recorded. If there is any, the entry gets a **V flag** and is not replayable until compliance-engineer clears it in writing | Quote of the applications list |
| E-F6 | Test vectors: synthetic frames made by a test fixture (never a capture of someone else's equipment) covering valid, truncated, over-length, near-miss, and two-entry-ambiguity cases, all expected results listed | Test file in the classifier library |

### 4.2 Class R (hopping or rolling), recognise-only entry

| ID | Evidence |
|---|---|
| E-R1 | Primary source opened and cited |
| E-R2 | A statement of a changing element: counter, hop, sync value or window |
| E-R3 | The **recognition signature**: only what is needed to label a frame as this family (frame length and framing from the source). No key, no cipher parameter, no counter handling |

Worked example, entry R-1 (KEELOQ-type), from DS-HCS301: section 4.0 p. 9 gives a 66-bit word made of a 34-bit fixed part and a 32-bit encrypted part; section 3.2 p. 7 gives a 16-bit synchronisation value that increments after every transmission; section 1.0 names the KEELOQ block cipher (32-bit block, 64-bit key); section 7.1 p. 15 says a transmitter must be learned by the decoder before use. E-R1 to E-R3 are met. The entry exists only so the device can say "rolling-code, view-only".

### 4.3 Class E (encrypted or authenticated)

E-E1 primary source; E-E2 a statement of a cipher, MAC or challenge-response; E-E3 recognition signature only. Example for other bands: the NTAG 424 DNA datasheet (DS-NT4H2421 sections 1.1, 9.1, 9.3) shows AES-128 mutual authentication and a CMAC-protected read counter, which makes that family class E in the NFC extension (section 9).

### 4.4 Class V and U

V is set by E-F5 or by any source naming vehicle, alarm or immobiliser use. U needs no evidence: it is the default.

### 4.5 Family rule

Where one vendor or one frame layout covers both fixed and hopping products, and the decoder cannot tell them apart with certainty from the frame, classify the whole family as R (or E). A family is promoted to F only if the frame itself carries a field that reliably separates the two.

## 5. Origin, MAC and the MCU's own re-check

| Item | Rule |
|---|---|
| Origin record | Written by the MCU when a capture is created: origin (`own-capture`), device ID, time, classifier version, allow-list hash, a hash of the stored signal, and the ownership label (C-6). |
| MAC | Under a per-device capture key held in MCU-protected storage, never visible to Linux or any app. Whether the chosen MCU can protect a key this way is not yet known (no part selected; ASSUMPTION). firmware-engineer confirms in WP-020. |
| Owner-signed items | A capture exported and re-imported, or carried on a chip, can regain `owner-signed` only with Matthew's signature over its hash (REQ-207, 455). Without it the item is `imported`. |
| Import | Files loaded under REQ-082, files edited on a computer or on Linux, and chips with no valid owner signature are `imported`. View-only until Matthew re-captures the signal from his own equipment. |
| Re-check | At transmit time the MCU recomputes class from the stored signal data using its own signed allow-list. Class and protocol fields in the file are ignored. If the stored signal no longer matches the hash in the origin record, the item is U. |
| Edits | Any edit to a stored capture, including renaming, creates a new item whose origin is `imported` unless the MCU itself made the edit. Renaming through the UI keeps origin because the MCU rewrites the record. |

## 6. Evidence pack and review

One markdown file per family at `docs/security/evidence/<family>.md` (created when the first pack is written). Fields: family name; class and flags; E-ID table with source, section and page, or "ASSUMPTION"; bench test record link; frame specification; application scan; test vector file; author; reviewers; date; status (`draft`, `pending`, `signed`, `frozen`).

Review: security-engineer writes. A second security-engineer pass (or design-review-board at a gate) checks the sources. compliance-engineer signs the lawful-use line and any V flag. rf-engineer signs the TX limits table row the entry depends on. datasheet-researcher re-opens each cited PDF and confirms quotes and page numbers, because this file's page numbers come from fetch summaries.

An entry enters the signed allow-list only with status `signed` and a signed update (REQ-455). The allow-list hash is part of every origin record.

## 7. Candidate register (work queue, nothing signed)

| Family | Class on present evidence | Open items |
|---|---|---|
| PT2262-style (P-1) | F pending | DS-PT2262's section list had no outright "fixed code" statement; confirm by reading the sheet's feature and application text (E-F2, E-F5); bench corroboration (E-F3). ASSUMPTION that the family is fixed until then |
| EV1527-class (P-2) | F pending | Datasheet not opened |
| HT12-class (P-3) | F pending | Datasheet not opened |
| Other fixed encoders in the Flipper protocol registry (P-4) | F pending | Registry not opened; one pack each |
| KEELOQ-type hopping (R-1) | **R, evidence complete** | Re-open the datasheet PDF to confirm page numbers |
| Other hopping or encrypted families (R-2) | R or E | Source one by one; recognise only |

First allow-list release: empty. First pack to sign: P-1, after the open items. No family is replayable until its pack is `signed`, the TX limits table has its channel row, and REQ-417 is met.

## 8. Allow-list lifecycle

| Event | Action |
|---|---|
| New family | Evidence pack, review, signed firmware or data update (REQ-455) |
| New doubt about a family (a source says otherwise, a reported use in vehicles, a failed bench repeat) | Status `frozen`: the entry drops to U at once in the next signed update. A frozen entry stays recognised but is never replayable |
| V1b finds an order under Radiocommunication Act s.5.01 (WP-014 C1, C6) | Freeze the whole allow-list. Re-open `tool-specs.md` section 2 with compliance-engineer |
| Each phase gate | Re-run V1b, re-read every `signed` pack's sources for changes, record in the pack |
| Anyone tells Matthew they intend vehicle theft (D7) | Record the notice and date; the project gives no further help or supply |

## 9. Extension to NFC, 125 kHz and iButton (REQ-056, 060, 067, 086, 087)

Same fail-closed idea, applied by **family**, not by waveform:

| Class | Meaning | Operations |
|---|---|---|
| ID-only | The family identifies by a number it sends to any reader, with no key and no challenge (for example the 125 kHz formats of S1, DS1990A per DS-DS1990A, ISO 14443 A UID) | Read, save; emulate with the gate, if origin allows |
| Content | Open memory with no authentication (NFC Forum Type 2) | Read, save; emulate and write NDEF with the gate |
| Protected | Keys, passwords, challenge-response, signed or encrypted content (MIFARE sectors behind keys, DESFire, NTAG 424 DNA, iClass keys, authenticated iButtons) | Read public parts only; **view-only**; no key operations |
| Payment | Any payment or stored-value application (REQ-403) | Detect and show only; nothing kept |

Each family on the emulation lists in `tool-specs.md` sections 3 to 6 needs the same evidence items (source, statement of no key or challenge, application scan). Families without an opened source stay view-only.

## 10. Verification

| Item | Method |
|---|---|
| Classifier library | Host-tested with synthetic vectors (E-F6): valid, truncated, over-length, near-miss, two-entry ambiguity, precedence (E over F), repeat mismatch, press mismatch, origin missing or bad MAC. No real captures |
| MCU re-check | On target: forged class label, forged origin, edited signal, imported file, file made on Linux: each refused (NT-020 to NT-029) |
| Fuzzing | Fuzz the decoder and the file parser; no crash, no hang, no class F result from mutated rolling or unclassified vectors |
| Coverage | One test case per check in the section 3 table and per class row in section 2 |
| Reporting | Each signed pack and each classifier release is recorded with its hash. test-engineer holds results in `docs/test/` (WP-012) |
