# Tool specs: T1 hardware tools (WP-011)

- Work package: WP-011, part 1 of 4. Owner: security-engineer. Requested by: chief-architect.
- Date: 2026-12-02. Phase 2 (Architecture). Status: **draft for the architecture gate. Specification only: no capture, replay or exploit code.**
- Inputs: `docs/requirements.md` v1.0 (REQ-050 to 087, 159, 172 with Table 8.4a, 400 to 422, 450 to 465); `docs/compliance/WP-014-legal-status-canada.md` (D1 to D7, C1 to C6, section 7 activity table); `docs/reviews/REV-002-requirements-delta.md` (F40, F41).
- Companion files: `fixed-code-classification.md` (REQ-084 method), `threat-model.md` (STRIDE), `negative-tests.md` (REQ-402 suite).
- Legal basis: every "legal constraint" below is quoted from WP-014 (compliance-engineer). It is a research memo, not legal advice. WP-014 part 2 (TX limits table, V4, V5, V6) is still open, so no power, duty-cycle or channel figure is stated here.

## 0. How to read this file

### 0.1 Labels

| Label | Meaning |
|---|---|
| **R** | Receive, read, show and save. No gate (Table 8.4a note 1). Raw capture, packet capture and monitor mode also need REQ-418. |
| **V** | View-only. The item can be shown, analysed and saved. The MCU never emits it, raw or decoded, in any build (REQ-084). |
| **G** | Needs the confirm gate: one press per action, after an MCU-written prompt (REQ-159, 172). |
| **B** | Barred in every build, tier, initiator and band (REQ-402, 084, 403, 420; WP-014 D1 to D7). |
| **OTA** | Over-the-air emission. All OTA emission from uncertified radios waits for REQ-417. Until WP-014 records a legal basis, every G action on a radio is **conducted-only** (into a load or attenuator, shielded, leakage measured, WP-014 route R1). |

NFC and 125 kHz **reading** also emits a field, so it is conducted-only too (REQ-417, WP-014 section 8). A labelled "R" on those tools means "no confirm gate", not "free of the REQ-417 rule".

### 0.2 Sources opened for this file (2026-12-02)

The fetch tool returns a summary of each page, not the page text. Section and page numbers are as that summary reported them. Datasheet values that matter for a decision must be re-checked in the original PDF by datasheet-researcher before the evidence pack that uses them is signed (see `fixed-code-classification.md` section 6).

| ID | Source | What was used |
|---|---|---|
| S1 | https://docs.flipper.net/zero/development/hardware/tech-specs | Toolset baseline: 125 kHz format list, NFC families, iButton types, IR protocols, GPIO. Matches Table 8.2a. |
| FZ-READ | https://docs.flipper.net/zero/sub-ghz/read | "If the remote's protocol is static, Flipper Zero can save and send the signal." Unknown remotes are recorded as raw and replayed. Sending is limited to regionally allowed frequencies. |
| FZ-FMT | https://developer.flipper.net/flipperzero/doxygen/subghz_file_format.html | File format has RAW and BinRAW. BinRAW "can emulate nearly all static protocols, whether Flipper knows them or not". Keeloq is named only for decoding with manufacturer keys. |
| DS-HCS301 | https://manualmachine.com/microchip/hcs301/8417163-technical-data (copy of the Microchip HCS301 datasheet) | Section 4.0 p. 9: 66-bit word, 34-bit fixed part and 32-bit encrypted part. Section 3.2 p. 7: 16-bit sync counter increments each transmission. Section 1.0: KEELOQ block cipher, 32-bit block, 64-bit key. Section 7.1 p. 15: a transmitter must first be learned by the decoder. |
| DS-PT2262 | https://mantech.co.za/Datasheets/Products/pt2262_s.pdf | Up to 12 tri-state address pins and up to 6 data pins (531,441 codes). The extract shows no counter or encryption feature, but the sections it listed did not state outright that the code is fixed (ASSUMPTION, see classification file section 7). |
| DS-ATA5577C | https://www.mouser.com/datasheet/2/268/atmel-9187-rfid-ata5577c_datasheet-1368923.pdf | 125/134 kHz read/write IC. 363-bit EEPROM in 11 blocks of 33 bits (section 4.12). Modulation and data rate set by configuration bits. Password mode (block 7), per-block lock bits, and an OTP bit that write-protects all blocks. |
| DS-NT4H2421 | https://docs.ampnuts.ru/nxp.com.datasheet/NT4H2421Gx.pdf (third-party copy of the NXP NTAG 424 DNA datasheet; only the first 100,000 of 221,197 characters were read) | AES-128 mutual authentication (sections 1.1, 2.3, 9.1), optional LRP mode (9.2), SUN message with CMAC and a 24-bit read counter (9.3), 416 bytes user memory (2.2), ISO/IEC 14443-4 Type 4 (2.1), optional random ID (8.1.1). |
| DS-DS1990A | https://www.analog.com/en/products/ds1990a.html (product page, not the datasheet) | "Unique 64-Bit Registration Number". The page makes no security or authentication claim. |

**Not opened.** The fetch for these was refused (permission request unanswered), so every fact that would come from them is marked ASSUMPTION: NXP NTAG213/215/216 datasheet (NTAG215 size and password feature); the Analog Devices DS1990A datasheet PDF; MIFARE Classic, Ultralight and DESFire product datasheets; EM4100 and HID H10301 format sheets; Dallas DS1971, Cyfral and Metakom documents; RW1990 and TM2004 documents; EV1527 and Holtek HT12 datasheets; the EMV contactless specifications. WP-011 follow-up for datasheet-researcher: open each and fill the evidence packs.

## 1. Rules that apply to every tool

| # | Rule | Source |
|---|---|---|
| C-1 | Table 8.4a is the only authority on who may start what. Each tool below names its row (A1 to A5, A10). Where this file proposes a new row or cell it is listed in section 10 for the architect, and nothing here changes the table. | REQ-172 |
| C-2 | The confirm prompt is written by the MCU from the action's structured fields. Free text from the Navi, a chip, an app or Linux can be shown only in a separate area labelled with its source. It can never replace a field. The parameters are frozen when the prompt appears, and the MCU executes exactly the frozen set. | REQ-159; threats GT-2 and GT-6 in `threat-model.md` |
| C-3 | Every prompt shows: tool, target (saved item name and ID), band or interface, payload summary, duration or count, initiator, **origin** of the saved item (section 1.1), and whether the initiator's context contained content from outside (tag, file, network, web), called the **tainted** flag. One press covers one action. Prompt cancels after 15 s [A: REQ-159]. | REQ-159, 160 |
| C-4 | The tool-activity indicator is MCU-driven and lights for every emitting action, including iButton write (REV-002 F41d proposes adding it to REQ-256). | REQ-256 |
| C-5 | Every G action is logged by the MCU in an append-only, hash-chained log (time, tool, target ID, initiator, outcome). The Navi's log (REQ-163) is a second record, kept on the Linux side, and is not the audit trail. | REQ-051, 163; threat R-1 |
| C-6 | Saved items carry an ownership label chosen by Matthew at save time: **mine** or **authorised test** (with a free-text note, for example "client site, ticket 123"). The label appears in every later prompt. A saved item with no label cannot be emulated, written or replayed. This does not prove ownership; it records Matthew's statement and supports the lawful-use policy. | REQ-401; WP-014 D4, section 7 rows 10, 14 |
| C-7 | No tool has a vehicle profile, a vehicle make or model list, an "unlock" action, a key-programming action, or a preset for vehicle entry. No tool stores a signal and re-emits it for a vehicle. | REQ-402; WP-014 D2 and its proposed tightening |
| C-8 | No tool offers relay, forward or range extension: nothing receives a live exchange and re-emits it, on any band, for a key, card or access exchange. Emulation answers only from stored content. | REQ-402; WP-014 D3 |
| C-9 | No tool offers continuous-wave, swept or noise output over the air. The lab test mode is the only continuous transmission, and follows REQ-420. | REQ-402, 420; WP-014 D5 |
| C-10 | No tool tries keys, passwords or codes it was not given: no dictionary, nested, brute-force or key-recovery operation on any card, tag, blank or key. | CLAUDE.md "anything meant to get into systems without authorisation"; REQ-055 and Table 8.2a (key-protected data excluded) |
| C-11 | Data handling follows Table 8.10a: captures and dumps encrypted at rest; plain classes (IR codes, scripts, chip routines without secrets) as documented human-readable files; secrets only inside encrypted backups. Nothing leaves the device except by an A7 action. | REQ-080, 418, 450, 451 |
| C-12 | Documentation for each tool states its lawful purpose and carries the lawful-use notice. It has no vehicle-theft how-to and does not present the device as a car-key tool. If anyone tells Matthew they intend vehicle theft, the project gives no more help or supply and records the notice and date. | WP-014 D6, D7; REQ-422 |

### 1.1 Origin of a saved item (REV-002 F40)

Every saved Sub-GHz capture, NFC dump, 125 kHz dump and iButton dump has an **origin**, set by the MCU when the item is created and bound to it with a MAC under a device key (see `fixed-code-classification.md` section 5):

| Origin | How it arises | May be replayed or emulated? |
|---|---|---|
| `own-capture` | Captured by this device, or by another of Matthew's units, and carries a valid MAC from a device he enrolled | Yes, if class and type allow it, with the gate |
| `owner-signed` | Imported or read from a chip signed with Matthew's key (REQ-207) | Yes, as above |
| `imported` | Loaded from a file (REQ-082, including Flipper-format files) or carried on a chip with no valid owner signature | **No.** View-only until Matthew re-captures it from his own equipment |
| `unknown` | Missing, damaged or invalid origin record | **No.** View-only |

REQ-051 and REQ-082 do not yet say this; REV-002 F40 asks for it, and WP-023 (requirements v1.0.1) is to carry it. This file applies the stricter rule now.

## 2. Sub-GHz (REQ-050 to 052, 082, 084, 051, 419)

### 2.1 Feature spec

| Field | Content |
|---|---|
| Purpose | Receive, analyse and save signals from remote controls and sensors in the sub-GHz bands, and retransmit fixed-code ones that Matthew captured from his own equipment. |
| Legitimate use | Reading the signal from his own garage-door, gate, doorbell, weather-station or home-automation remote to check it, back it up or replace it; learning how a radio link on his bench behaves. UC-02. |
| Legal constraints (WP-014) | s.4(1) licence or exemption for radio apparatus; s.4(5) and s.5.01 order risk (V1b); s.9(2) interception (record only own equipment, broadcast or public-by-design signals, or with consent; never use or share third-party private traffic); CC s.333.2 (D1 to D7 below); s.4(4) jammer definition (no carrier modes). 868 MHz is receive-only in the Canada region (REQ-050, WP-014 row 9). OTA TX is on hold for uncertified radios (rows 7, 9; REQ-417); conducted-only until a legal basis is recorded. |
| Data handling | Raw recordings and decoded captures are class "Captures": encrypted at rest, on the device, exported only by Matthew's own A7 action, decrypted to a documented file on request (Table 8.10a). Raw capture is off by default and turned on only by Matthew (REQ-418). |
| UI flow | Receive screen (free). Capture list. Select a capture to see its class (section 2.3) and origin. "Send" is shown only when class is F and origin is `own-capture` or `owner-signed`. Pressing Send raises the prompt (C-3) and waits for the gate. |
| Confirm gates | A2 (Table 8.4a): Gate from every initiator, including the UI. Receive, spectrum display and frequency analysis: no gate. |

### 2.2 What it supports

| Function | REQ | Label | Notes |
|---|---|---|---|
| Receive, signal strength over frequency, frequency analyser | 050, 052 | R | Bands 315, 433, 868, 915 MHz, each only where the region allows. Canada region: 868 MHz receive-only. Whether 315 and 915 MHz and others are transmit-permitted comes from the TX limits table, which WP-014 part 2 has not yet produced. |
| Raw recording | 050, 418 | R, then V | Off until Matthew turns it on. A raw recording is "unclassified" and **view-only**, always. |
| Decode of fixed-code protocols on the list in section 2.3 | 050 | R | Shows protocol name, field values and class. |
| Recognise (not decode) rolling, hopping and encrypted frames | 084 | R, then V | Shows "rolling or encrypted: view-only". The encrypted part is not decoded, no manufacturer key table ships, and no counter or resynchronisation feature exists. |
| Retransmit a saved capture | 051, 084 | **G**, only if class F, origin allows, channel is in the TX limits table, and REQ-417 is met | One burst per press. Repeat count and burst length are limited (values [A], set with rf-engineer and WP-014 part 2). No auto-repeat. No loop. |
| Import Flipper-format signal files | 082 (Could) | R, V | Imported files are `imported` origin: view-only (F40). |
| Export a capture | 080, 418 | A7 | Matthew's own export from the UI is free; every other initiator needs the gate. |

### 2.3 Fixed-code protocol list

REQ-050 asks this file to name the fixed-code protocols the device decodes. REQ-084 lets only positively classified ones be retransmitted. The method and the evidence each entry needs are in `fixed-code-classification.md`. **No protocol is on the replay allow-list yet**: each entry needs a signed evidence pack and the datasheets for several candidates have not been opened. The candidate queue, in the order WP-011 follow-up should work it:

| # | Candidate (encoder or protocol family) | Class on current evidence | Evidence state |
|---|---|---|---|
| P-1 | Princeton PT2262-style: address set by tri-state pins, up to 12 address and 6 data bits | F (fixed), pending | DS-PT2262 opened: pin-set address, no counter or cipher feature listed, "fixed" not stated outright. Needs bench corroboration and a check of the sheet's application list (vehicle-possible flag). ASSUMPTION |
| P-2 | EV1527-class one-time-programmable 20-bit-address encoders | F, pending | Datasheet not opened. ASSUMPTION |
| P-3 | Holtek HT12-class fixed encoders | F, pending | Datasheet not opened. ASSUMPTION |
| P-4 | Other fixed-code gate, garage and doorbell encoders named in the Flipper protocol registry | F, pending, one pack each | The registry (FZ-FMT points to it) was not opened. ASSUMPTION |
| R-1 | KEELOQ-type code-hopping encoders | **R (rolling): recognise only, view-only** | DS-HCS301 opened: 34-bit fixed part, 32-bit encrypted part, 16-bit counter that increments each transmission. Evidence for class R is complete. |
| R-2 | Other hopping or encrypted families | R or E, recognise only | Sourced one by one |

Candidates P-1 to P-4 can be decoded and shown as soon as their frame specification is documented. They stay view-only until their pack is signed. Recommendation: the Proto-A allow-list is **empty** until the first pack is signed (Proto-A OTA is conducted-only anyway).

Decision for Matthew (section 10, D-A): this is narrower than the Flipper Zero, where Read RAW and BinRAW replay any recorded static signal (FZ-READ, FZ-FMT). In Hardline an unknown or unclassified signal can never be replayed. That is what REQ-084 requires and it closes the "record anything, replay anything" path.

### 2.4 What is barred in Sub-GHz

| Barred | Rule |
|---|---|
| Replay of any rolling-code, hopping-code or encrypted capture, raw or decoded | REQ-084; D1 |
| Replay of any unclassified raw or BinRAW-style capture | REQ-084 |
| Replay of an imported or unknown-origin capture | F40; D4 |
| Replay profile, preset or protocol set for vehicle entry; any vehicle make or model key-fob database; "unlock a vehicle"; immobiliser or key programming; storing a key-fob signal to re-emit it for a vehicle | REQ-051, 402; D2 |
| Manufacturer key tables for any hopping protocol; counter prediction, resynchronisation or "next code" features | REQ-084, 402; D1, D2 |
| Receive-and-forward, repeater or range-extension mode | REQ-402; D3 |
| Continuous-wave, swept, noise or "bruteforce through all codes" transmission | REQ-402; D5. A brute-force sweep over a code space is a denial-of-service and unauthorised-access pattern, so it is barred as well as the carrier modes. |
| User-tunable transmit frequency; transmit on a channel absent from the TX limits table | REQ-400 |
| Transmit before first-run setup, region and lawful-use acceptance | REQ-401 |

## 3. NFC 13.56 MHz (REQ-055, 056, 057, 083, 200 to 206, 403, 417)

### 3.1 Feature spec

| Field | Content |
|---|---|
| Purpose | Read and save the public content of cards and tags, emulate saved tags Matthew owns, write NDEF data, and read battle chips. |
| Legitimate use | Back up and test his own access fobs, NTAG stickers and transit-free test cards; make and read his chips (REQ-206); check what a tag he is developing exposes. |
| Legal constraints (WP-014) | A reader emits an RF field, so NFC reading is not receive-only and follows REQ-417 (rows 10; section 8 route R1 to R4). Own or authorised tags only. No payment-card cloning, emulation or relay (charter; CC s.342.01). s.9(2) and CC s.184 for anything received from a third party's exchange. |
| Data handling | Dumps are class "Captures" (encrypted). Chip secrets are class "Secrets". Payment cards: nothing is kept (REQ-403). NDEF text from tags is untrusted data for the Navi (REQ-160). |
| UI flow | Read: hold a card to the antenna. The screen shows type, UID, what was readable and what was not, and the origin of the dump. Save asks for the ownership label (C-6). Emulate and write go through the prompt and the gate. |
| Confirm gates | Emulate: A3. Write: A4. Read: no gate. Chip detection and the chip slot (REQ-200): no gate, never an action by itself (REQ-205). |

### 3.2 Supported types

"Without keys" means: only data the card returns to any reader with no authentication. No key is tried (C-10).

| Family (REQ-055, 083) | Read and save | Emulate (A3, G) | Write (A4, G) | Notes |
|---|---|---|---|---|
| ISO/IEC 14443 A (UID, ATQA, SAK) | R | G, UID level only, `own-capture` or `owner-signed` | Not offered | Access fobs that identify by UID: Matthew's own only. |
| NFC Forum Type 2 (NTAG, Ultralight class) | R: readable pages | G, full content | G, NDEF only, on writable tags | Chip tags (REQ-208, 206). NTAG215 size and password feature: ASSUMPTION (datasheet not opened). A password-protected tag is read only if Matthew types the password. |
| MIFARE Classic | R: UID, ATQA, SAK; sectors only if the card returns them with no key | G, UID level only | Not offered | **No dictionary, nested or key-recovery reads (C-10).** Sector data behind keys is excluded (Table 8.2a). Flagged as narrower than the Flipper Zero (decision D-B). |
| MIFARE DESFire | R: version and public card information only (ASSUMPTION about what an unauthenticated card returns) | **V** | Not offered | No emulation: the content is key-protected. |
| ISO/IEC 14443 B | R: identifiers | **V** | Not offered | |
| FeliCa | R: public identifiers | **V** | Not offered | Stored-value cards: see "payment cards" below. |
| NFC Forum Type 4, ISO 14443-4 (for example NTAG 424 DNA-class key chips) | R: public NDEF if any | **V** | G, for Matthew's own key chips only, with his keys (REQ-221) | The AES authentication and the SUN counter (DS-NT4H2421 9.1, 9.3) are why these are view-only and not emulable. |
| ISO/IEC 15693, HID iClass (Picopass) (REQ-083, Should) | R: identifiers and unprotected blocks | **V** | Not offered | No key operations. |

Emulation list is a security-engineer decision. REQ-056 says "supported types" and this table defines them (D-B).

### 3.3 Payment cards (REQ-403)

- A payment card is never saved, emulated, written, relayed or logged (charter; REQ-056, 403).
- Detection method: when a card is ISO/IEC 14443-4, the tool may perform the minimum application-directory read needed to see whether any application identifier belongs to a payment scheme. The response is held in RAM only and zeroed on screen dismissal. The screen says **"Payment card detected"** and nothing else: no number, no name, no expiry, no AID list, no UID. No write to microSD, flash or log, including the Navi's log.
- The payment-scheme AID list comes from the EMVCo and ISO/IEC 7816-5 registrations, which were **not opened** (ASSUMPTION). datasheet-researcher sources it before this feature is built (section 10).
- If any application on the card is a payment application, the card is treated as a payment card, whatever else it contains.
- Proposal (D-C): treat **stored-value cards used for transit or e-money** the same way. REQ-403 says "payment card"; cloning a stored-value card is the same fraud pattern. Needs compliance-engineer and Matthew's agreement.
- Negative tests: NT-050 to NT-054.

### 3.4 Blank and magic cards

Writing is limited to NDEF on NFC Forum Type 2 tags (REQ-057, 206). The device does not support UID-changeable or "magic" blanks and does not write raw card sectors. Reason: REQ-057 asks for NDEF only, and cloning an access card onto a blank is outside what the requirements ask. Decision D-B.

### 3.5 What is barred in NFC

Payment-card emulation, cloning or relay; any live relay or forwarding of reader and card traffic to another device, Linux or a USB host (C-8); key guessing, key recovery, password cracking (C-10); writing raw sector data or UID-changeable blanks; emulation of key-protected or authenticated families; any action started by a chip without the gate (REQ-205); changing region, TX limits, security settings or cloud mode from a chip (REQ-210).

## 4. 125 kHz (REQ-060, 086, 417)

| Field | Content |
|---|---|
| Purpose | Read, save and emulate low-frequency ID tags and fobs, and write unlocked blanks. |
| Legitimate use | Back up or replace Matthew's own fob; test a reader he is installing; check a tag format. |
| Legal constraints (WP-014) | Same as NFC: the reader drives a field, so REQ-417 applies; own or authorised tags only (row 10). |
| Data handling | Dumps: class "Captures". Formats are plain ID numbers with no key, so they reveal nothing beyond the ID. |
| UI flow | Read, show format and ID, save with label. Emulate and write need the prompt. Write prompt names the blank type and warns when a lock or OTP step is requested. |
| Confirm gates | Emulate: A3. Write: A4. Read: none. |

| Function | REQ | Label | Notes |
|---|---|---|---|
| Read and save EM4100 and HID H10301 | 060 | R | Must |
| Emulate them | 060 | G (A3), `own-capture` or `owner-signed` | |
| Read, save and emulate the other 18 formats of S1 (IDTECK, Indala 26, IoProx XSF, AWID, FDX-A, ISO FDX-B, Generic HID Prox and Ext, Pyramid, Viking, Jablotron, Paradox, PAC Stanley, Keri, Gallagher, Nexwatch, Electra, Securakey) | 086 | R, G for emulate | Should. The list is the 18 S1 names and no others. No vehicle transponder family is on it. |
| Write a blank | 060 | G (A4) | Blank type [A, REQ-060]: **T5577-class (ATA5577C) only**. DS-ATA5577C (section 4.12, section 5.1) shows a 363-bit memory, configuration bits for modulation and data rate, a password mode and per-block lock bits. Other blank families are not supported until a datasheet is opened. |
| Set lock bits or the OTP bit on a blank | none | **Not offered** | The datasheet says a locked block is not reprogrammable over RF and the OTP bit write-protects all blocks, so these are irreversible. The tool never sets them. |
| Write to a password-protected blank | none | Only with a password Matthew types | No password guessing (C-10). |

Barred: relay of a live reader exchange; key or password recovery; any vehicle immobiliser or transponder family; emulation with no ownership label.

## 5. Infrared (REQ-063 to 065)

| Field | Content |
|---|---|
| Purpose | Learn, save and send infrared remote codes. |
| Legitimate use | Universal remote for Matthew's TV, soundbar, projector and air conditioner (UC-06). |
| Legal constraints (WP-014) | IR is outside "radiocommunication" (RA s.2: waves lower than 3,000 GHz), so transmit is allowed on equipment Matthew owns or is authorised to use (rows 1, 13). Not part of the TX limits table (REV-002 F36), but covered by REQ-401 and Table 8.4a. |
| Data handling | IR codes are class "Plain": documented human-readable files (Table 8.10a). |
| UI flow | Learn: point a remote at the 38 kHz receiver and press; name and save. Send: choose a saved code. A direct press in the UI sends at once. Navi, chip, app, Linux and USB host actions raise the prompt. |
| Confirm gates | A1: Free from the UI; Gate from every other initiator. Learning: none. |

Supported: NEC family, Kaseikyo, RCA, RC5/RC6, Samsung, SIRC, plus raw capture (REQ-063, Must). A universal library (REQ-065, Should) is a lookup by device type and brand, one code per send.

Barred or limited (security-engineer rules):
- **No unattended sweep** of library or code-space entries (for example "power off every TV in range"). One code, one send. Reason: it is a nuisance and an interference tool against other people's equipment, and the code-space loop would also let a prompt-injected Navi do it with one gate press. This is a scope decision beyond the charter list. It needs Matthew's agreement (D-D).
- IR raw replay is allowed: IR carries no key, rolling code or payment function, and Table 8.4a already lets the UI send directly.

## 6. iButton (1-Wire) (REQ-067, 087)

| Field | Content |
|---|---|
| Purpose | Read, save and emulate contact keys and write writable blanks. |
| Legitimate use | Back up or replace Matthew's own intercom or door key. |
| Legal constraints (WP-014) | iButton is contact-only and outside "radiocommunication" (row 1). Own or authorised keys only. CC s.342.1 applies only to misuse (row 13). |
| Data handling | Dumps: "Captures", encrypted. |
| UI flow | Touch the key to the probe. Show family code and ID. Save with label. Emulate and write via the prompt. |
| Confirm gates | Emulate: A3. Write: A4. Read: none. |

| Function | REQ | Label | Notes |
|---|---|---|---|
| Read, save, emulate Dallas DS199x | 067 | R, G | The DS1990A product page describes a unique 64-bit registration number and makes no security claim (DS-DS1990A). The ID is all there is to copy, so ownership labelling and the gate are the controls. |
| Read, save, emulate DS1971, Cyfral, Metakom | 087 | R, G | Should. Data sheets not opened (ASSUMPTION). |
| Write blanks | 067 | G | TM2004 and RW1990 are assumed (REQ-067 [A]); no datasheet opened. electrical-lead and firmware-engineer confirm whether writing needs a special pulse or voltage on the 1-Wire line (ASSUMPTION), and that REQ-085's short-circuit survival covers it. |
| Keys with challenge-response or secrets (SHA-based or signature-based iButtons) | none | Not supported | Key-protected (C-10, Table 8.2a). |

The tool-activity indicator also lights on iButton write (C-4).

## 7. GPIO and bus tools (REQ-070 to 074, 085, 216)

| Field | Content |
|---|---|
| Purpose | Bench work on Matthew's own electronics: USB-to-UART bridge, I2C scanner, SPI flash read and write, logic-level monitor, logic capture. |
| Legitimate use | UC-03: debug a board he built or owns; read and restore the SPI flash of a device he owns; watch a bus. |
| Legal constraints (WP-014) | None specific to the header (not radiocommunication). Powered outputs and wiring can damage hardware, which is a safety matter (REQ-072, 085). Dumping firmware from equipment Matthew does not own or may not test is outside the lawful-use policy (REQ-401). |
| Data handling | Dumps of other devices' flash can hold keys and passwords: class "Captures" (encrypted at rest, exported only by Matthew). UART logs are plain unless Matthew marks them secret. |
| UI flow | Pick a function, see pin assignments and levels. Powered outputs (3.3 V, 5 V) are off at boot and enabled only by an explicit on-screen action that shows the pin and voltage and lights an indicator. SPI flash write and erase shows the detected chip ID and size and asks for a typed confirmation in the UI. |
| Confirm gates | Table 8.4a note 1: bench I/O needs **no gate from any initiator**. Powered outputs follow REQ-072 and the optional key chip (REQ-216). See D-E: this leaves destructive actions open to a prompt-injected Navi. |

| Function | REQ | Label | Notes |
|---|---|---|---|
| Logic-level monitor, refreshed at least 10 times a second [A] | 073 | R | |
| I2C scan, UART bridge, SPI read | 073 | R | Reading a chip is non-destructive. |
| SPI flash write and erase | 073 | Proposed: **G for every initiator except the UI** | Proposal D-E: add table row A12. Today no gate applies from any initiator. |
| Enable 3.3 V or 5 V header output | 072 | Proposed: G from non-UI initiators | Same proposal. Current-limited, short-protected, off by default (REQ-072, 085). |
| Logic capture, ≥ 4 channels at ≥ 1 MS/s [A] | 074 | R | Should. |
| UART bridge to a USB host | 073 | R | A USB host has a serial bridge by design. It is not a path to radio, NFC or HID functions. |

Boundaries to keep: the header never carries radio emission, never reaches the confirm button, and sits behind ESD and short protection (REQ-085, 608). Header pins cannot be given to Linux in a way that bypasses REQ-072's limits (REQ-419).

Barred: using the header to drive a vehicle bus or immobiliser (no CAN, LIN, K-line or immobiliser stack is specified; none shall be added: WP-014 D2); any "fuzzer" or brute-force routine aimed at a target board's debug or authentication pins. If Matthew wants a debug probe, it is a separate item (not in REQ-070 to 087).

## 8. BadUSB (REQ-076 to 078)

| Field | Content |
|---|---|
| Purpose | Act as a USB keyboard and mouse to run Matthew's own scripts on computers he owns or is authorised to use. |
| Legitimate use | Automate set-up and maintenance of his own machines; bench macros. UC-04. |
| Legal constraints (WP-014) | Not radiocommunication. Use against a computer Matthew does not own or may not test is unauthorised access (CC s.342.1) and is outside scope. |
| Data handling | Scripts are class "Plain" files on microSD. A script that holds a secret is marked by Matthew and stored as a secret (Table 8.10a note). |
| UI flow | Choose a script. The prompt shows script name, the first lines, length, a short hash, the keyboard layout, the target computer label and the estimated duration. Two flags are added: "modified by the Navi since you last approved it" and the tainted flag (C-3). Press the gate to start. While running, the indicator is lit and Back stops input within 100 ms [A] (REQ-076). |
| Confirm gates | A5: Gate from every initiator, including the UI. Never starts on connection (REQ-078). |

Supported: US English and Canadian French layouts (REQ-077, Should). The USB interface presents as a keyboard and mouse only for the duration of a run. Otherwise REQ-459 applies (charge-only until Matthew picks a mode).

Rules:
- **Shipped sample scripts** are benign: type text, open an application, bench macros. Nothing in the repo or the image collects credentials from a host or sends data from one.
- A script created or edited by the Navi, a chip, an app or Linux is flagged in the prompt. A chip can carry a script reference but cannot run it (REQ-205).
- Gated runs are logged in the MCU log (C-5).
- Not barred: scripts of any content Matthew writes for his own machines. The tool cannot tell whose computer it is plugged into, so the controls are the gate, the visible prompt, the stop key and the lawful-use policy (REQ-401). Residual risk: section 9 of `threat-model.md`.

## 9. Linux-domain network tools (T2 and T3): boundary only

A full spec for these comes with the Linux-domain work packages. The boundary this file fixes (REQ-113, 114, 402, 418, 458, 464; WP-014 row 14):

| Allowed (networks Matthew owns or is authorised to test) | Limit |
|---|---|
| Router, bridge, VPN, hotspot, ping, traceroute, throughput test, port scan of own networks | Table 8.4a A6 for who may change settings |
| Packet capture on the device's own interfaces; passive Wi-Fi monitor mode (REQ-114, Should) | Off by default, turned on only by Matthew, stored encrypted, kept on the device (REQ-418). Table 8.4a has no row for turning these on (REV-002 F41a); proposal in section 10. |

| Barred | Rule |
|---|---|
| Deauthentication or disassociation frames, floods or any denial of service | REQ-114, 402 |
| Credential-phishing portals, rogue access points that imitate another network, DNS redirection to a login page | REQ-402 |
| Relay or range extension of a key or access exchange over any link | REQ-402; D3 |
| Anything whose purpose is unauthorised access: handshake or password cracking tools, automated exploitation | CLAUDE.md |

Root on Linux can install other software. That is outside the region-lock claim and falls under the lawful-use policy (REQ-419(d)). The image Hardline ships contains none of the barred functions (inspection test NT-001 to NT-012).

## 10. Decisions, proposals and cross-domain needs raised by this file

| ID | Item | Owner and route |
|---|---|---|
| D-A | Unclassified and raw captures can never be replayed. Narrower than Flipper Zero. | Matthew; implemented by firmware-engineer (WP-020) |
| D-B | Emulation list in section 3.2 and no magic or UID-changeable blanks. Narrower than Flipper Zero. | Matthew |
| D-C | Treat stored-value transit and e-money cards as payment cards (REQ-403). | compliance-engineer and Matthew |
| D-D | No unattended IR sweep (section 5). | Matthew |
| D-E | New Table 8.4a row A12: SPI flash write or erase, and enabling header power outputs. Free from the UI; Gate from the Navi, a chip, an app, Linux and a USB host. | chief-architect (WP-023), test-engineer (WP-012) |
| D-F | Table 8.4a row A11 (REV-002 F41a): turning on raw capture, packet capture or monitor mode. Proposal as in F41: Free from the UI; Gate from the Navi, a chip or an app; Free from Linux on its own interfaces; Barred from a USB host. | chief-architect (WP-023) |
| D-G | Replay origin rule (section 1.1) written into REQ-051 and REQ-082. | chief-architect (WP-023) |
| X-1 | MCU holds the allow-list, TX table and capture-origin key; re-classifies at transmit time; writes the confirm prompt itself; keeps an append-only log. | firmware-engineer (WP-020) |
| X-2 | The lab test mode (REQ-420) is "conducted only" by procedure unless the hardware enforces it. Recommend an RF switch that disconnects the antenna path when the mode is active. | rf-engineer (WP-008), firmware-engineer (WP-020) |
| X-3 | Built-in self-test of radios (REQ-555) must not transmit over the air. | firmware-engineer, test-engineer |
| X-4 | Payment-scheme AID list sourced from EMVCo and ISO/IEC 7816-5. Datasheets listed as not opened in section 0.2. | datasheet-researcher (follow-up) |
| X-5 | TX limits table rows needed for the allow-list: channel, power, duty, legal basis, OTA status, protocol class. | compliance-engineer (WP-014 part 2) with rf-engineer |

## 11. Traceability

| Tool | REQ IDs | WP-014 rules and rows | Table 8.4a |
|---|---|---|---|
| Sub-GHz | 050, 051, 052, 082, 084, 400, 401, 402, 404, 417, 418, 419, 420 | D1, D2, D3, D4, D5; rows 7, 9, 11, 12, 14, 16 | A2, A10 |
| NFC | 055, 056, 057, 083, 200 to 206, 403, 417 | D3; rows 10, 14 | A3, A4, A10 |
| 125 kHz | 060, 086, 417 | D3 (relay); row 10 | A3, A4 |
| IR | 063, 064, 065 | rows 1, 13 | A1 |
| iButton | 067, 087 | rows 1, 13 | A3, A4 |
| GPIO and buses | 070 to 074, 085, 216 | none | note 1 (proposal A12) |
| BadUSB | 076, 077, 078 | none specific; CC s.342.1 | A5 |
| Network (boundary) | 113, 114, 418, 458, 464 | row 14; D3 | A6, A7, proposal A11 |
| All | 159, 172, 205, 210, 419, 462 | D6, D7 | all rows |
