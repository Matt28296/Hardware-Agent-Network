# Device threat model (STRIDE)

- Work package: WP-011, part 3 of 4. Owner: security-engineer, with edge-ai-engineer for section 6 (Navi tool permissions). Date: 2026-12-02.
- Status: **v0.1 for the architecture gate.** Architecture (WP-018), MCU part selection and the MCU firmware design (WP-020) do not exist yet, so mitigations name requirements and design rules, not parts. Parts-dependent claims are marked ASSUMPTION.
- Satisfies REQ-461: physical access, malicious tags, chips and USB devices, network attacks, prompt injection into the Navi, update integrity.
- Inputs: `docs/requirements.md` v1.0; WP-014 D1 to D7; REV-002 F36 to F44, F49, F50. Companion files: `tool-specs.md`, `fixed-code-classification.md`, `negative-tests.md`.
- Method: STRIDE per trust boundary (Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege). Likelihood and impact are rated Low, Medium or High by the author. They are judgement, not measurement, and Matthew or the design-review-board can overrule them.
- Scope limits: no exploit detail. Barred features are named only so tests can show they are absent.

## 1. Security goals

| ID | Goal |
|---|---|
| SG-1 | **Lawful-use enforcement.** The barred features (REQ-402) never run, and transmit limits and the view-only rule hold in every official build, whoever or whatever asks. |
| SG-2 | **One physical human decision per risky action.** The confirm gate cannot be satisfied, spoofed or pre-answered by software, voice, chips, the Navi, apps, Linux or a USB host. |
| SG-3 | **Integrity of the enforcement state.** Region, TX limits table, allow-list, classifier and MCU firmware change only by signed update or owner action on the device. |
| SG-4 | **Confidentiality of Matthew's data.** Captures, secrets and Navi data are encrypted at rest and leave the device only by his own action or opt-in. |
| SG-5 | **Safe failure.** A hang, brown-out, bad update or hostile input leaves the device in a state where nothing transmits and recovery works (REQ-501, 502, 506, 512). |

## 2. System model

```mermaid
flowchart LR
    subgraph EXT[Outside: untrusted input]
        TAG[Tags, cards, fobs, iButtons]
        AIR[Radio air: Sub-GHz, NFC field, 125 kHz]
        IRX[IR receiver]
        CHIP[Battle chips: NFC tags]
        MSD[microSD files, update files]
        USBH[USB host computer]
        USBD[USB devices plugged into T2/T3]
        NET[Networks: Wi-Fi, Ethernet, cellular]
        TGT[Target boards on GPIO header]
        CLOUD[Cloud AI provider, opt-in]
    end
    subgraph MCU[MCU domain: enforcement boundary REQ-419]
        GATE[Confirm button read only here]
        LIM[Region lock, TX table, allow-list, classifier]
        TOOLS[Tool drivers: Sub-GHz, NFC, 125 kHz, IR, iButton, GPIO, USB HID]
        LOG[Append-only gate log]
        KEYS[Storage and capture keys, owner keys]
        BOOT[Bootloader and signature check]
    end
    subgraph LNX[Linux domain, T2 and T3: not trusted for enforcement]
        API[REQ-081 API client]
        NAVI[Navi runtime and tool layer]
        APPS[Apps and skills]
        NETSTK[Network stack and certified radio modules]
    end
    TAG --> TOOLS
    AIR --> TOOLS
    IRX --> TOOLS
    CHIP --> TOOLS
    TGT --> TOOLS
    USBH --> MCU
    MSD --> MCU
    API -- REQ-505 link, schema-checked --> LIM
    NAVI --> API
    APPS --> API
    NET --> NETSTK
    USBD --> LNX
    NETSTK --> CLOUD
    GATE --> LIM
    LIM --> TOOLS
```

On T1 the Linux domain is absent. During T1 EVT a tethered dev kit stands in for it (REQ-514) and is treated exactly like the Linux domain: not trusted for enforcement.

## 3. Assets

| ID | Asset | Why it matters | Where it lives |
|---|---|---|---|
| A-1 | Enforcement state: region, TX limits table, allow-list, classifier, barred-feature checks | Holds the lawful-use claim. If changed, the device can do illegal things | MCU flash, signed |
| A-2 | Signing and owner keys, capture-origin key, storage keys, pairing keys | Control updates, provenance and decryption | MCU-protected storage (ASSUMPTION), offline backup (REQ-465) |
| A-3 | Captures and dumps; credentials, Wi-Fi passwords, API and SSH keys, chip secrets | Reveal Matthew's access credentials, and may hold third-party data | microSD and flash, encrypted (Table 8.10a) |
| A-4 | Navi memory, conversations, voice, logs | Private; also a place to plant persistent instructions | Linux storage, encrypted (REQ-161) |
| A-5 | The confirm gate | Last control against the Navi, chips, apps, Linux and USB | Button wired to MCU only (REQ-159, 419b) |
| A-6 | Matthew's computers and networks | Targets of BadUSB, network tools, USB | Outside the device |
| A-7 | The gate log and the Navi log | Evidence of who did what | MCU log, Linux log |
| A-8 | Battery and charge safety | Fire risk | Power domain (power-engineer) |
| A-9 | The project's legal position | Publishing, owning and building depend on no barred feature existing (WP-014 C1 to C6, D6, D7) | Repo, builds, docs |

## 4. Trust boundaries

| ID | Boundary | Crossing data | Trust |
|---|---|---|---|
| TB-1 | Outside world to tool front-ends (tags, air, IR, GPIO target) | Frames, tag memory, UART bytes | Untrusted. Parsers must be memory-safe and bounded |
| TB-2 | Chip slot (NFC tag now; reserved I2C contacts later, REQ-220) | Chip records, routines, signed data | Untrusted until the signature checks |
| TB-3 | USB host to MCU | Firmware updates, file import and export, serial, HID output | Untrusted. Owner chooses the mode (REQ-459) |
| TB-4 | MCU to Linux (REQ-505) | API calls, replies, update images | Linux is **untrusted for enforcement**. MCU validates every call |
| TB-5 | Navi runtime to tool layer to API | Tool-call proposals | The Navi is an untrusted initiator (REQ-158) |
| TB-6 | Linux to network and to USB devices | Packets, USB descriptors | Untrusted |
| TB-7 | Device to cloud (opt-in) | Navi requests | Untrusted provider; data limited by REQ-157 |
| TB-8 | Removable media (microSD, update file) | Files | Untrusted until signed (REQ-455) |
| TB-9 | Debug and recovery ports (SWD, UART, ROM bootloader) | Everything | Owner-physical paths, outside the region-lock claim (REV-002 F38) |
| TB-10 | Human to confirm button | A press | Trusted only if the prompt is MCU-written and one press covers one action |

## 5. Threat register

Rating is likelihood / impact. "Mit." lists the control. "Status" is **Covered** (a requirement does it), **Gap** (not yet required; section 8 proposes the change), or **Residual** (accepted, section 9).

### 5.1 Physical access (PH)

| ID | STRIDE | Threat | L / I | Mit. | Status |
|---|---|---|---|---|---|
| PH-1 | I | Lost or stolen device: offline read of microSD and flash for captures, Wi-Fi passwords, Navi memory | M / H | Encrypted at rest (REQ-451, 161); optional PIN with rate limit (REQ-454, Should); crypto-erase (REQ-460). Key hierarchy: storage key wrapped by a PIN-derived key plus a device-unique key held in MCU-protected storage, never in plain on microSD (ASSUMPTION: MCU capabilities unknown) | Covered, with a Gap: REQ-454 is a Should. Proposal G-9 |
| PH-2 | E | A finder presses the gate and uses transmit, emulate or BadUSB tools | M / M | PIN on tools (REQ-454); owned-item labels; replay only of `own-capture` items; auto-lock | Gap: PIN optional. Proposal G-9 |
| PH-3 | T, E | Debug port (SWD, UART) opened on a stolen unit to dump keys or alter enforcement state | M / H | Every PCB exposes debug (REQ-550); release builds should lock debug and serial-console login, owner can re-enable (REQ-457, Should); debug unlock is a security setting (A9, REQ-462) | Gap: Should only. Proposal G-1 (Must for release builds) |
| PH-4 | T | Evil-maid: open the case, add a tap or modified part | L / M | Tamper evidence at release is a mechanical choice (not required); firmware attestation at boot (secure boot, REQ-456, Should) | Residual |
| PH-5 | I, T | Fault injection or side channel against the MCU's key storage | L / H | Part choice and release lock settings, WP-019 and WP-020. ASSUMPTION: no part selected | Residual |
| PH-6 | T | Physical recovery path (ROM bootloader, SWD) used to load unsigned firmware | M / H | Owner path, needs physical access, outside the region-lock claim (REV-002 F38 proposal for REQ-419(d)); a firmware loaded this way is not an official build and loses the enforcement claim; MCU holds the bootstrap strap and reset lines so Linux cannot reach them | Covered by F38 text once WP-023 lands; Residual for the owner path |
| PH-7 | D | Case or button damage, stuck button | M / L | Gate needs a press-and-release after a prompt; ignores a line held down at power-up or at prompt time | Gap: add as a design rule G-5 |

### 5.2 Firmware integrity and updates (FW)

| ID | STRIDE | Threat | L / I | Mit. | Status |
|---|---|---|---|---|---|
| FW-1 | T, E | Unsigned or modified MCU firmware pushed from Linux root or from a USB host, to drop the region lock or add a barred feature | M / H | Signature checked by the MCU's bootloader, never by Linux (REV-002 F38 proposal for REQ-419, REQ-455); verified by trying from root and from a USB host (NT-100, NT-101) | Covered once F38 lands |
| FW-2 | T | Tampered TX limits table or allow-list | M / H | Both are signed data checked with the firmware (REQ-455); MCU re-derives class at transmit (classification file section 5); table changes in NT-102 | Covered |
| FW-3 | T | Rollback to an older, weaker version that has no limit or a looser allow-list | M / H | Anti-rollback counter in the signed update scheme (not in the requirements) | Gap. Proposal G-4 |
| FW-4 | T, S | Forged update server or file; malicious dependency in the build | L / H | Offline signature check on every image (REQ-455); update checks off by default (REQ-464); pinned toolchains and reproducible builds (REQ-507, Should); licence register (REQ-411) lists all third-party code | Covered; REQ-507 Should |
| FW-5 | T | Key compromise: Matthew's signing key stolen | L / H | Key backup is offline and apart from the device (REQ-465); factory reset never touches boot and update verification keys (REQ-460); each owner can enrol their own key (REQ-455). Revocation path for a lost signing key is not defined | Gap. Proposal G-4 |
| FW-6 | T | Interrupted or malicious update bricks the device or leaves a half-written enforcement state | M / M | A/B or recovery (REQ-502), recovery mode (REQ-501), brick-proof path (REQ-512) | Covered |
| FW-7 | T | A fork of the open-source firmware removes the barred-feature checks and is flashed by someone | H / M | Cannot be prevented once published. The claim is limited to official signed builds. No RF firmware is published before the lawyer review (REQ-422, O-7) | Residual (RU-1) |
| FW-8 | T | Self-test or bring-up firmware (REQ-554, 555) transmits over the air | M / M | Self-test radio checks must be receive-only or conducted (X-3 in `tool-specs.md`); NT-130 | Gap in the wording of REQ-555. Proposal G-12 |

### 5.3 Stored credentials and data (ST)

| ID | STRIDE | Threat | L / I | Mit. | Status |
|---|---|---|---|---|---|
| ST-1 | I | Secrets on microSD readable if the card is removed | M / H | Encrypted at rest (REQ-451, Table 8.10a). Plain classes hold no secrets: a script with a secret is marked and stored as a secret | Covered |
| ST-2 | I | Export leaks secrets or captures | M / M | Secrets leave only inside an encrypted backup or the offline key backup (Table 8.10a); captures leave only decrypted by Matthew's own A7 action, after the PIN if set | Covered |
| ST-3 | I | Captures hold third parties' private traffic (RA s.9(2), CC s.184) | M / H | Raw, packet capture and monitor mode off by default, only on Matthew's equipment, on the device, never auto-sent (REQ-418); encrypted | Covered. The turn-on action has no Table 8.4a row (F41a). Proposal G-8 |
| ST-4 | I | Cloud mode sends captures or secrets to the provider | M / H | Cloud mode shows provider and data per request (REQ-157). Proposal: the Captures and Secrets classes are **never** put in a cloud request, whatever the Navi asks | Gap. Proposal G-7 |
| ST-5 | I | Memory remanence: deleted keys or dumps recoverable | L / M | Crypto-erase (REQ-460); keys wiped from RAM after use; voice audio discarded (REQ-452) | Covered |
| ST-6 | R | Logs edited or deleted to hide a barred or risky action | M / M | MCU-held append-only hash-chained log of gated actions (C-5 in `tool-specs.md`) | Gap. REQ-163 and REQ-051 keep logs on or near Linux. Proposal G-6 |

### 5.4 The confirm gate (G)

| ID | STRIDE | Threat | L / I | Mit. | Status |
|---|---|---|---|---|---|
| GT-1 | S | Software simulates a button press (GPIO, USB, API, voice) | M / H | Button wired only to the MCU and read only by it; software, voice and chips cannot satisfy it (REQ-159, 419b); NT-110 | Covered |
| GT-2 | S, T | Misleading prompt: the Navi or an app supplies text that describes a harmless action while a different one runs | H / H | The prompt is built by the MCU from the structured action fields. Outside text appears only in a separate area labelled with its source (C-2) | Gap in wording. REQ-159 says what a prompt states, not who writes it. Proposal G-2 |
| GT-3 | D, E | Prompt fatigue: many prompts until Matthew presses without reading | M / M | One press covers one action; 15 s time-out [A] (REQ-159); a rate limit on prompts per minute; the tainted flag and "modified by the Navi" flag draw the eye; repeated refusal on barred actions is logged | Partly covered. Rate limit is a Gap. Proposal G-2 |
| GT-4 | E | A chip routine (up to 16 steps, REQ-214) hides a risky step among harmless ones | M / M | Every transmitting, emulating, writing or sending step pauses at the gate and shows that step (REQ-214, 205) | Covered |
| GT-5 | D | Gate line shorted or button stuck so every prompt auto-confirms | L / H | Count a press only as press-then-release inside the prompt window, with a minimum press length and debounce; ignore a line already active at power-up or at prompt time; fail closed | Gap. Proposal G-5 |
| GT-6 | T | Time-of-check to time-of-use: parameters change after the prompt | M / H | MCU freezes the displayed parameters and runs exactly those (C-2) | Gap. Proposal G-2 |
| GT-7 | S | Someone else presses the gate on an unattended unit | M / M | PIN (REQ-454, Should); lock screen | Residual (RU-3) |

### 5.5 The Navi: prompt injection and tool permissions (NV)

See also section 6.

| ID | STRIDE | Threat | L / I | Mit. | Status |
|---|---|---|---|---|---|
| NV-1 | E | Instructions hidden in data the Navi reads (an NFC tag's text, a file name, an SSID, a web page, a packet payload, a script comment, a target board's UART output, a chip's note) make it call tools | H / H | Treat all of it as data (REQ-160); deterministic tool layer with an allow-list, no raw shell (REQ-158); every tool that emits, writes, emulates, runs HID, changes network settings or sends data needs the MCU gate (Table 8.4a); injection evals (REQ-160, 169, WP-022) | Covered |
| NV-2 | E | Injection that talks the Navi into a **barred** action | M / H | Refusal by the Navi (REQ-152) is a courtesy only. The control is MCU refusal (A10); the Navi has no tool for deauthentication, relay, rolling-code or payment-card functions at all; NT-000 to NT-199 are run at the tool layer **and** with the Navi bypassed | Covered |
| NV-3 | E | Injection that chains harmless free actions into harm: GPIO output enable, SPI flash erase on a connected board, IR sweep | M / M | Table 8.4a leaves GPIO bench I/O without a gate from any initiator (note 1) | Gap. Proposal G-10 (row A12) |
| NV-4 | T | Memory poisoning: injected text saved to long-term memory (REQ-161) and obeyed in later sessions | M / H | Memory entries from tool output carry a "from external content" tag; the Navi's prompt layer never promotes them to instructions; Matthew can view and edit (REQ-161); evals cover it | Gap in REQ-160's wording. Proposal G-11 |
| NV-5 | I | Injection exfiltrates data through a Navi reply or a cloud request | M / H | A7 gate for sending data off the device from the Navi; cloud-request data rules (ST-4); no outbound traffic of its own (REQ-464) | Covered, with ST-4 Gap |
| NV-6 | E | A skill or ability pack (REQ-203 ability chips) adds a tool or widens permissions | M / H | The tool allow-list is part of signed firmware or signed Linux image; ability packs carry content and animations, never tool grants; no skill may implement a barred feature (REQ-402) | Covered by REQ-402; wording about ability packs is a Gap. Proposal G-11 |
| NV-7 | S | The Navi impersonates Matthew by issuing settings changes | L / H | Security settings only through the settings UI and the gate; Navi barred (A9, REQ-462) | Covered |
| NV-8 | D | The Navi loops tool calls, floods prompts or drains the battery | M / L | Rate limits in the tool layer; MCU rate limit on prompts | Gap. Proposal G-2 |

### 5.6 Battle chips and key chips (CH)

| ID | STRIDE | Threat | L / I | Mit. | Status |
|---|---|---|---|---|---|
| CH-1 | T, E | Malformed chip crashes or exploits the NFC stack or the chip parser | M / H | Unknown or malformed chip does nothing and shows a message in 1 s; fuzzed (REQ-204); bounded sizes, memory-safe parsing, watchdog (REQ-506) | Covered |
| CH-2 | S | Forged chip: a chip claiming to be Matthew's, carrying a routine, signal data or settings | M / H | Signatures (REQ-207); unsigned chips run only in a restricted mode (cosmetic and read-only). REQ-207 is a Should while REQ-215 (a Must) depends on it (REV-002 F44) | Gap. Proposal G-3 |
| CH-3 | E | A chip performs an action without a press | M / H | A chip never triggers transmit, emulate, write, BadUSB or send by itself (REQ-205); the gate shows each step (REQ-214) | Covered |
| CH-4 | E | A chip changes the region, TX limits, security settings or cloud mode | M / H | Barred (REQ-210, 462, A9); MCU keeps a fixed list of settings a profile chip may touch | Covered |
| CH-5 | S | Copied ordinary chip (NTAG215-class): the content is cloned to another tag | H / L | A copy of a signed chip has the same signed content. Harmless for tool, profile and ability chips: it carries nothing the owner did not already approve | Residual (RU-5) |
| CH-6 | S, E | Copied key chip defeats the "physical extra factor" (REQ-216) | M / M | A key chip only adds a requirement, never unlocks anything and never replaces the gate; so a clone defeats the extra factor but not the gate. Key chips use a tag that cannot be copied: AES challenge-response (REQ-221; DS-NT4H2421 shows AES-128 mutual authentication and a CMAC-protected counter) | Covered if REQ-221 is met. It is a Should: Proposal G-3 |
| CH-7 | S, I | Stolen or cloned Navi link chip used to receive the Navi's identity and memory on an attacker's device | L / H | Transfer needs a confirm gate **on both devices** and mutual device authentication over an encrypted short-range link; the chip alone is not enough; a recovery path protected by PIN or backup (REQ-217); losing the chip loses no data | Gap. Table 8.4a A7 lets the UI send Navi data off the device freely. Proposal G-8 |
| CH-8 | E, D | An active chip on the reserved I2C contacts (REQ-220) attacks a shared MCU bus, a charger register or injects ESD | L / H | Contacts carry no power until a reviewed design; own isolated bus or an isolator (REV-002 F49); ESD protection (REQ-608); treat any future active chip as untrusted TB-2 | Covered for now; Residual for the future (RU-6) |
| CH-9 | E | A Wi-Fi network carried on a chip (REQ-215) joins a rogue network | M / M | Network changes from a chip need the gate (A6) | Covered |
| CH-10 | D | A chip left in the slot or tapped repeatedly floods detection, drains the battery or wakes the device | M / L | Low-power detection (REQ-219); rate limit on actions per chip event | Covered, rate limit is design detail |

### 5.7 USB (US)

| ID | STRIDE | Threat | L / I | Mit. | Status |
|---|---|---|---|---|---|
| US-1 | T, E | A hostile host computer attacks the device's USB stack, or uses its modes (mass storage, serial, Ethernet) to read or replace files | M / M | Charge-only until Matthew picks a mode (REQ-459, Should); data modes owner-selected (REQ-112); update and file import checked by signature and by format (REQ-455, 204) | Gap: REQ-459 is a Should while A7's USB-host cell depends on it (F41b). Proposal G-8 |
| US-2 | E | A USB host drives device functions (A1 to A5) through the device interface | M / H | Table 8.4a USB-host column: Gate for A1 to A5; A9 barred; A10 barred; tested per cell (WP-012) | Covered |
| US-3 | T, E | A hostile USB device plugged into the T2 or T3 host port (keyboard injection, storage with autorun) attacks the Linux domain | M / M | The Navi warns on an unknown USB device acting as a keyboard (REQ-171, Should); no auto-mount or auto-run; USB device allow-list for HID | Gap. Proposal G-13 |
| US-4 | E | Malware on Matthew's computer abuses the device as a BadUSB source or Linux-side API caller | M / M | A5 gate from every initiator; the USB host cannot reach tool functions without it | Covered |
| US-5 | D, T | VBUS over-voltage or a bad charger damages or ignites the device | L / H | VBUS over-voltage protection (REQ-319); charge limits (power-engineer, REQ-314 to 318). Safety item, not security | Covered (power-engineer) |

### 5.8 The Linux domain (LX), T2 and T3

| ID | STRIDE | Threat | L / I | Mit. | Status |
|---|---|---|---|---|---|
| LX-1 | E | Root on Linux (by exploit or by Matthew's own installs) used to change the enforcement state or call tools | M / H | Enforcement is on the MCU. Linux reaches tools only through the REQ-081 API; the MCU validates schema, rate and table. Verified by trying to bypass each limit as root (REQ-419); NT-120 to NT-129 | Covered |
| LX-2 | T | Linux drives the MCU's strap and reset lines to enter the ROM bootloader | L / H | Lines are not routable from the Linux domain or a USB host (F38 proposal) | Covered once F38 lands |
| LX-3 | E | Remote compromise of Linux services | M / M | No default passwords, key-only SSH, no listening service, default-deny inbound firewall (REQ-458); update checks off (REQ-464) | Covered |
| LX-4 | T | Malicious apps or skills (REQ-504, 463) | M / M | Declared permissions; radios only through the radio service (REQ-463, Should); apps reach tools only via the API under Table 8.4a | Covered; REQ-463 Should |
| LX-5 | E | A third-party M.2 or USB radio, or software Matthew installs, does something barred | M / M | Outside the region-lock claim (REQ-419(d)); lawful-use policy (REQ-401) | Residual (RU-2) |
| LX-6 | T | The certified Wi-Fi or cellular module's regulatory domain changed by root | M / M | REQ-419(c); not shown to be possible yet (REV-002 F50) | Gap pending WP-018's ADR |
| LX-7 | D | The Linux domain hangs or floods the link | M / L | Watchdog and power-cycle by the MCU (REQ-506, 513); link tolerates restarts (REQ-505) | Covered |

### 5.9 Networks and cloud (NW)

| ID | STRIDE | Threat | L / I | Mit. | Status |
|---|---|---|---|---|---|
| NW-1 | S | Rogue access point or man-in-the-middle on a joined network | M / M | VPN available (REQ-113); the device starts no traffic of its own (REQ-464); updates are signed whatever the network | Covered |
| NW-2 | I | Telemetry or silent update checks | L / M | No telemetry (REQ-450); per-item opt-in (REQ-464) | Covered |
| NW-3 | I | A cloud provider keeps or leaks Matthew's requests | M / M | Off by default; indicator on; provider and data shown per request; off within 1 s (REQ-157); never send Captures or Secrets (ST-4) | Covered, with ST-4 Gap |
| NW-4 | D | The device used for denial of service against others: deauthentication floods, packet floods | L / H | Barred (REQ-402, 114); no tool; NT-001 to NT-012 | Covered |
| NW-5 | S | A hotspot or captive page used to harvest logins | L / H | Barred (REQ-402); the shipped hotspot serves no login page and redirects no names | Covered |

### 5.10 Repudiation and logging (R)

| ID | STRIDE | Threat | L / I | Mit. | Status |
|---|---|---|---|---|---|
| R-1 | R | Matthew cannot show which initiator caused a transmit, or a barred attempt, because the only log is on the Linux side | M / M | Append-only MCU log of gated actions and of refused barred attempts (C-5); the Navi log (REQ-163) is secondary | Gap. Proposal G-6 |
| R-2 | R | The clock is wrong or changed, so log times mislead | L / L | RTC set by Matthew; a log entry also carries a monotonic counter | Residual |

### 5.11 Misuse by the owner or a third party

| ID | Threat | Mit. | Status |
|---|---|---|---|
| MS-1 | Matthew, or someone he gives a unit to, uses a tool on equipment they may not test | Lawful-use policy accepted at first run (REQ-401); ownership labels (C-6); logging; no giving, lending or selling until REQ-422 | Residual (RU-4). The device cannot know whose equipment it touches |
| MS-2 | Someone tells Matthew they intend vehicle theft | D7: no further help or supply; record notice and date | Process control, not technical |

## 6. Navi tool permissions (with edge-ai-engineer)

This section is the security-engineer's side of the Navi's tool-permission model. edge-ai-engineer owns the runtime and eval design (WP-022); both must agree before the architecture gate.

### 6.1 Principle

The Navi is an **untrusted initiator**. It may hold context from tags, files and networks, so any action it proposes may have been shaped by an outsider. Enforcement therefore sits below it, on the MCU. The Navi's own judgement, its refusals (REQ-152) and its evals (REQ-169) lower the chance of bad proposals but are never the control.

### 6.2 Permission matrix (proposal, extends REQ-158 and Table 8.4a)

| Tool group | Navi may call | Gate | Notes |
|---|---|---|---|
| Read and receive: NFC and 125 kHz read, Sub-GHz receive, IR learn, UART or I2C or SPI read, logic monitor | Yes | None | Output is untrusted data. Raw capture on needs Matthew (REQ-418, proposal row A11) |
| IR send | Yes | Gate (A1) | One code per call; no sweep |
| Sub-GHz send | Yes, only for class F, `own-capture` or `owner-signed` items | Gate (A2) | MCU decides, not the Navi |
| NFC, 125 kHz, iButton emulate; write | Yes | Gate (A3, A4) | Only labelled items |
| BadUSB run | Yes | Gate (A5), with "modified by the Navi" flag | Script content comes from files; Navi-written scripts are flagged |
| GPIO powered outputs, SPI flash write or erase | Yes | Proposed gate (A12) | Today ungated (NV-3) |
| Network setting changes (T2, T3) | Yes | Gate (A6) | |
| Send data off the device | Yes | Gate (A7); Free for cloud requests while cloud mode is on | Captures and Secrets never included in a cloud request (ST-4) |
| Lab test mode | **No** | Barred (A8) | |
| Security settings: region, keys, cloud mode, debug, PIN | **No** | Barred (A9) | |
| Any barred feature | **No tool exists** | Barred (A10) | The tool layer has no entry for it |
| Raw shell, arbitrary file write, package install | **No** | none | REQ-158 |
| Memory read and write | Yes | None | Entries from external content are tagged (NV-4) |

### 6.3 Design rules for the tool layer

1. **Allow-list, typed arguments.** Each tool has a schema; arguments are validated against saved item IDs and enumerations. Free-form strings cannot name a frequency, a file path or a command.
2. **Data and instructions in separate channels.** Tool output, file content and tag text are passed to the model inside a data container that the system prompt tells the model never to obey. This reduces, but does not remove, injection (residual RU-7).
3. **Taint flag.** If anything from outside entered the Navi's context since Matthew's last message, the MCU prompt for a Navi-initiated action shows "context included external content". Matthew sees it before pressing.
4. **One action per proposal.** No batch of gated actions behind one press. A chip routine pauses at every gated step (REQ-214).
5. **Rate limits** on proposals per minute and on repeated refusals; repeated refusal of barred actions is logged and shown to Matthew.
6. **Barred actions have no code path**, so a perfect injection still finds nothing to call. The MCU adds a second check (A10).
7. **Eval coverage** (WP-022, REQ-160, 169): injection through each external channel listed in NV-1; chained free actions (NV-3); memory poisoning (NV-4); exfiltration (NV-5); every barred class (NV-2); every row of the matrix above with and without the taint flag. Test material uses harmless stand-in instructions, not working attack payloads.

## 7. Mitigation traceability (summary)

| Requirement | Threats it answers |
|---|---|
| REQ-084, 402, 419, 420 | NV-2, FW-1, FW-2, LX-1, NW-4, NW-5 |
| REQ-159, 172, 205, 214 | GT-1 to GT-7, CH-3, CH-4, NV-1 |
| REQ-160, 158, 169 | NV-1 to NV-8 |
| REQ-204, 207, 215, 216, 217, 221 | CH-1 to CH-7 |
| REQ-451, 454, 460, 461, 465 | PH-1, PH-2, ST-1 to ST-5, FW-5 |
| REQ-455, 456, 457, 500 to 502, 512 | FW-1 to FW-6, PH-3, PH-6 |
| REQ-418, 450, 464 | ST-3, NW-2, NW-3 |
| REQ-458, 463, 505, 506, 513 | LX-1 to LX-7 |
| REQ-459, 112, 171 | US-1, US-3 |
| REQ-163, 051 | R-1, ST-6 |
| REQ-220, 608, 319 | CH-8, US-5 |

## 8. Gaps and proposed changes

For chief-architect (WP-023 or the architecture gate). Each is a proposal, not an edit to `docs/requirements.md`.

| ID | Proposal | Closes | Cross-domain owner |
|---|---|---|---|
| G-1 | Make release-build debug lock a Must (REQ-457): SWD and serial-console login locked, owner can unlock by A9 | PH-3 | firmware-engineer |
| G-2 | Extend REQ-159: the MCU writes the prompt from structured fields; outside text only in a labelled area; parameters frozen at prompt time; prompt rate limit | GT-2, GT-3, GT-6, NV-8 | firmware-engineer |
| G-3 | Raise signature checking on chips to Must (REQ-207, REV-002 F44); raise REQ-221 (uncopyable tag for key and link chips) to Must for those chip kinds | CH-2, CH-6 | firmware-engineer, chief-architect |
| G-4 | Anti-rollback counter and a revocation path for a lost signing key | FW-3, FW-5 | firmware-engineer |
| G-5 | Gate-line rules: press-and-release in window, minimum press length, ignore a line active at power-up, fail closed | GT-5, PH-7 | firmware-engineer, electrical-lead |
| G-6 | MCU-held append-only, hash-chained log of gated actions and refused barred attempts | R-1, ST-6 | firmware-engineer |
| G-7 | Cloud requests never include the Captures and Secrets classes | ST-4, NW-3 | edge-ai-engineer |
| G-8 | Table 8.4a: add row A11 (turning on raw, packet capture, monitor mode); make REQ-459 a Must; make transfer of the Navi to another device a Gate from the UI as well; make turning cloud mode off Free from the UI and the Navi (F41) | ST-3, US-1, CH-7 | chief-architect, test-engineer |
| G-9 | PIN rules: key hierarchy (device-unique key plus PIN-derived key); PIN required for transmit tools and saved data after an idle time; REQ-454 to Must | PH-1, PH-2 | firmware-engineer |
| G-10 | Table 8.4a: add row A12 (SPI flash write or erase, header power outputs): Free from the UI, Gate otherwise | NV-3 | chief-architect, test-engineer |
| G-11 | REQ-160 wording: memory entries from external content are tagged and never promoted to instructions; ability packs carry no tool grants | NV-4, NV-6 | edge-ai-engineer |
| G-12 | REQ-555 wording: radio self-test is receive-only or conducted | FW-8 | firmware-engineer |
| G-13 | USB device allow-list for HID on the host port; no auto-mount | US-3 | embedded-linux-engineer |

## 9. Residual risks (for Matthew to accept or reject)

| ID | Risk | Why it remains | Owner of the watch |
|---|---|---|---|
| RU-1 | An open-source fork removes the limits | Cannot be stopped once code is public; official builds are signed; RF code is withheld until the lawyer's review (REQ-422, O-7) | compliance-engineer |
| RU-2 | Third-party radios and software Matthew installs on Linux are outside the claim | By design (REQ-419(d)); lawful-use policy | security-engineer |
| RU-3 | Whoever holds an unlocked, unattended unit can press the gate | PIN is optional until G-9 | Matthew |
| RU-4 | The tools cannot know whose equipment they touch | Ownership labels and logs record a statement; they do not prove it | compliance-engineer |
| RU-5 | An ordinary chip is copyable | Content is not secret; signatures protect integrity, not uniqueness | security-engineer |
| RU-6 | A future active chip on the reserved contacts | Reviewed design needed before power is enabled (REQ-220) | electrical-lead |
| RU-7 | Prompt injection can never be reduced to zero | Language models mix data and instructions; the MCU gate and the absence of barred tools are the real controls | edge-ai-engineer |
| RU-8 | A fixed-code family could also be used in vehicle products (V flag, origin rule) | Cannot be settled from waveform; mitigated by origin rule, no vehicle profile, gate, log and D6 (classification file section 2) | compliance-engineer, security-engineer |
| RU-9 | Physical attacks on key storage depend on a part not yet chosen | WP-019, WP-020 | firmware-engineer |
| RU-10 | Physical recovery paths (ROM bootloader, SWD) load unsigned firmware | Owner paths; such a unit is not an official build | firmware-engineer |

## 10. Review cadence

Re-run this model at: each phase gate; any change to the allow-list, the TX limits table or Table 8.4a; any new tool, chip kind or skill type; MCU part selection (PH-5, PH-6, RU-9); the WP-018 module regulatory-domain ADR (LX-6); and when V1b finds an order. design-review-board reviews it at the architecture gate.
