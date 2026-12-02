# Hardline requirements

- **Status: DRAFT v0.1, baseline candidate. Not baselined.** Nothing here is approved until design-review-board has reviewed it and Matthew has signed it off.
- Change since REV-001 (2026-12-01, at Matthew's request): §8.5 chips expanded to their full use. REQ-203 and REQ-208 amended, REQ-214 to REQ-220 added, question Q8 added. REV-002 reviews it with the other fixes.
- Date: 2026-12-01
- Owner: chief-architect (work package WP-002)
- Inputs: `docs/PROJECT_BRIEF.md`, `docs/requirements-interview.md`, `docs/compliance/codename-hardline.md`, `CLAUDE.md`
- "Hardline" is a working codename, not a product name (WP-001 screen: LOW risk as a codename, HIGH risk as a brand).

## How to read this document

- Requirements say what the product must do, not how. Parts, the SoC and the board split are Phase 2 decisions. Where a tier depends on an architecture choice, the assumption is stated in §7.4 and flagged for Phase 2.
- **[A]** marks an ASSUMPTION: an architect's estimate, or a number or standard not verified from a source opened during this task. The work package named in §11 confirms or replaces it.
- Priority per tier: **M** Must, **S** Should, **C** Could, **–** not in that tier.
- Verification: **T** Test, **A** Analysis, **I** Inspection, **D** Demonstration.
- IDs are grouped in blocks of 50 per area and are never reused.

Source codes (traceability):

| Code | Meaning |
|---|---|
| IV-FEAT, IV-F1, IV-FIN, IV-PRICE, IV-GEAR, IV-NAVI, IV-LOC, IV-PERS, IV-VIS, IV-SELL, IV-LIC | Matthew's interview answers: v1 features, Flipper One scope, v1 finish, budget and pricing, gear on hand, Navi interaction, Navi AI location, Navi personality, purpose and vision, selling, repo licence |
| IV-N1 to IV-N6 | Interview notes for chief-architect |
| BR-REF, BR-MAP, BR-R1 to BR-R6 | Project brief: reference devices, concept mapping, early risks |
| CH-SAFE, CH-ENG, CH-TOOL, CH-PH | `CLAUDE.md`: safety, legal and IP rules; engineering rules; tooling defaults; phases and gates |
| TM | Codename screen, `docs/compliance/codename-hardline.md` |
| REF-FZ | Flipper Zero tech specs (§12, S1) |
| REF-F1 | Flipper One specifications, CNX Software (§12, S2) |
| WP-002 | Matthew's go-ahead on WP-002, which asks for tiers on one shared core platform |
| IV-CHIP | Matthew in chat, 2026-12-01: the chips should be designed for their true, efficient and optimal use, not as shortcuts only |
| DER | Derived by chief-architect from engineering practice or from other requirements; Matthew accepts or rejects it at baseline |

## 1. Purpose and vision

> "I want this to be a fusion of a Flipper Zero, Flipper One and a Mega Man Battle Network world PET for a Net Navi." (Matthew, project brief)

> "Navigating the real life battle network world we are entering" (Matthew, purpose and vision)

> "I want different models for different price points always" (Matthew, budget and pricing)

Hardline is a personal terminal: a pocket device that houses an AI partner, the Navi, and gives it and Matthew real tools for the radio, wired and networked world around them. It joins three things:

1. **Offline hardware tools** in the spirit of the Flipper Zero: Sub-GHz, NFC, 125 kHz RFID, infrared, iButton, GPIO and BadUSB.
2. **A pocket Linux computer** in the spirit of the Flipper One: networking, dual Gigabit Ethernet, video out, M.2 expansion and on-device AI.
3. **A PET-style partner:** an original Navi that talks by voice and text, remembers, looks out for Matthew, and jacks in to use the tools only with his physical consent, powered up by physical battle chips.

## 2. Scope

- A product family of three tiers on one shared core platform (§7).
- Requirements for hardware tools, Linux and networking, the Navi, battle chips, UI, power, enclosure, safety and compliance, privacy and security, software and updates, debug and test, and environment (§8).
- The prototype path (Proto-A, EVT, DVT) for the first build target (§7.5), and cost ranges per tier and per phase (§9).
- Certification-friendly design choices, so that selling stays possible without committing to it (IV-SELL).

## 3. Out of scope

- Features barred by `CLAUDE.md` in any tier, build, app, battle chip or Navi skill: jamming or any denial of service, Wi-Fi deauthentication floods, rolling-code or keyless-entry attacks, payment-card cloning or relay, credential-phishing portals, and anything whose purpose is unauthorised access (REQ-402).
- Capcom or Flipper names, logos, characters, art or industrial design (REQ-412).
- Formal certification (ISED, FCC, CE), packaging, a sales channel, a product brand and volume manufacturing. These start only if Matthew decides to sell.
- Supplying or certifying M.2 expansion cards (5G, SDR, LoRa). T3 provides the slot; cards are third-party, pre-certified modules.
- Operating a cloud service. Cloud mode (REQ-157) uses a third-party AI provider that Matthew chooses in Phase 2.
- A phone companion app, and markets other than Canada and the US.

## 4. Assumptions

| ID | Assumption | Basis |
|---|---|---|
| AS-01 | Matthew is the only user. Every unit is a personal prototype until he decides to sell. | IV-SELL |
| AS-02 | Prototypes operate in Canada under ISED rules; the US (FCC) is the second region. | CH-SAFE; open question Q4 |
| AS-03 | Matthew owns no tools; the starter tool kit is part of Proto-A spend. | IV-GEAR |
| AS-04 | US$1 = CAD 1.4265 (Bank of Canada, 2026-12-01). Costs in §9 exclude sales tax. | §12, S3 |
| AS-05 | Early builds use modules and proven reference designs: a compute module for Linux and pre-certified radio modules where they fit. | BR-R2; IV-N6; CH-ENG |
| AS-06 | The tiers rest on the architecture assumptions in §7.4, which Phase 2 confirms or changes through ADRs. | Phase 2 |
| AS-07 | Memory prices are volatile: the Flipper One page says its 8 GB of RAM may be reduced if memory prices don't fall. Compute costs in §9 carry that risk. | REF-F1 |

## 5. Glossary

| Term | Meaning |
|---|---|
| Navi | The device's AI partner: an original character (not a Capcom character) with its own name, look, voice, personality and memory. On T1 it is scripted and animated; on T2 and T3 it also converses by voice and text using on-device AI. |
| Battle chip | A physical token with an NFC tag inside, slotted into or tapped on the device. It loads a tool preset, a profile or a Navi ability. A chip can never trigger a transmit or write action by itself. |
| Jack-in | The Navi using one of the device's tools or interfaces (IR, NFC, Sub-GHz, USB, Ethernet, Wi-Fi) at Matthew's request, through the tool layer, with a physical-button confirm before anything transmits, writes, emulates or sends data. |
| Confirm gate | The dedicated physical confirm button and the low-level check behind it (REQ-158, REQ-159). |
| Core platform | What every tier shares: the always-on MCU domain, the tools, power, UI, battle chips, firmware and Navi format (§7.3). |
| MCU domain | The always-on microcontroller side: UI, buttons, power and real-time radios. It works with Linux off. |
| Linux domain | The application-processor side on T2 and T3: Linux, networking and the Navi's AI. |
| Region lock | Firmware enforcement of the transmit limits of the configured region (REQ-400). |
| Proto-A, EVT, DVT | Phases 3 to 5 in `CLAUDE.md`: dev kits and modules; first custom PCB; revised PCB with enclosure and pre-compliance checks. |

## 6. Use cases

| ID | Use case | Traced to |
|---|---|---|
| UC-01 | Daily carry: the Navi greets Matthew, keeps him company, answers questions and remembers what matters to him. | REQ-150 to 171, 250 to 263 |
| UC-02 | Read, save and replay or emulate a remote, tag, card, fob or key that Matthew owns (fixed-code Sub-GHz, NFC, 125 kHz, IR, iButton). | REQ-050 to 067, 080, 400 to 403 |
| UC-03 | Bench work on Matthew's own electronics through GPIO, UART, SPI and I2C. | REQ-070 to 074 |
| UC-04 | BadUSB automation on Matthew's own computers. | REQ-076 to 078 |
| UC-05 | Network work on networks Matthew owns or is authorised to test: inline between two Ethernet ports, Wi-Fi, router, VPN, diagnostics, a big screen over HDMI. | REQ-100 to 119, 458 |
| UC-06 | Jack-in: "Turn off the living-room TV." The Navi shows exactly what it will send, Matthew presses confirm, and the Navi sends the IR code. | REQ-158 to 163 |
| UC-07 | Battle chip: Matthew slots a chip; the device loads its tool, profile, ability or routine, or unlocks a mode, and the Navi reacts. | REQ-200 to 220 |
| UC-08 | Expansion: a 5G modem or SDR module in the M.2 slot. | REQ-110, 116, 119, 406 |
| UC-09 | Offline: no network at all; the tools and the Navi still work. | REQ-156, 503 |
| UC-10 | Cloud opt-in: Matthew turns on cloud mode for a hard question, sees that it is on, and turns it off. | REQ-157, 450 |
| UC-11 | Update, and recover from a failed update. | REQ-500 to 502 |

## 7. Product family

### 7.1 Tiers

Three tiers on one shared core platform. Tier names are internal labels, not product names (REQ-413).

| | T1 Tools | T2 Partner | T3 Full |
|---|---|---|---|
| In one line | Pocket hardware multi-tool with a scripted Navi and battle chips | T1 plus Linux, Wi-Fi and the talking, on-device Navi | T2 plus the full Flipper One set: dual Gigabit Ethernet, HDMI and DisplayPort, M.2, 8 GB RAM |
| Nearest reference | Flipper Zero: US$169 on Flipper's shop (about CAD 241) | none | Flipper One: from US$399 on Kickstarter (about CAD 569); bundles up to US$759 (about CAD 1,083) |
| Processing | Always-on MCU domain | MCU domain plus Linux domain | MCU domain plus Linux domain |
| Unit BOM at prototype quantity (§9.1) | CAD 100–220 [A] | CAD 300–550 [A] | CAD 500–900 [A] |
| Price band if ever sold (positioning only) | CAD 200–300 [A] | CAD 400–600 [A] | CAD 650–900 [A] |

Reference prices: §12, S2 and S4.

### 7.2 Features by tier

| Feature (main REQs) | T1 | T2 | T3 |
|---|---|---|---|
| Sub-GHz, NFC, 125 kHz RFID, IR, iButton, GPIO, BadUSB (REQ-050 to 082) | Yes | Yes | Yes |
| Battle chips by tap; chip slot Should (REQ-200 to 220) | Yes | Yes | Yes |
| Navi presence: original, animated, scripted (REQ-150, 164) | Yes | Yes | Yes |
| Navi conversation by voice and text, on-device (REQ-153 to 163) | No | Yes | Yes |
| Cloud opt-in (REQ-157) | No | Yes | Yes |
| Linux, Wi-Fi, Bluetooth, USB host, USB gadget modes (REQ-100 to 113) | No | Yes | Yes |
| Linux-domain RAM (REQ-102) | – | ≥ 4 GB [A] | ≥ 8 GB |
| Two Gigabit Ethernet ports (REQ-107) | No | Could | Yes |
| HDMI and DisplayPort out (REQ-109) | No | Could | Yes |
| M.2 Key-B slot and nano-SIM (REQ-110) | No | No | Yes |
| Colour display (REQ-250) | ≥ 1.9 in [A] | ≥ 2.8 in [A] | ≥ 2.8 in [A] |
| Audio (REQ-255, 259, 260) | Buzzer or speaker | Speaker and microphones | Plus headset jack |
| Headline battery target (REQ-305) | 14 days standby [A] | 8 h with Navi ready [A] | 8 h with Navi ready [A] |

### 7.3 Shared core platform

Every tier is built from the same:

1. **Core board design:** the always-on MCU domain with the UI (display, buttons, LEDs, vibration), the power system (battery, protection, charger, fuel gauge) and the tool front-ends (Sub-GHz, NFC that also reads battle chips, 125 kHz, IR, iButton, GPIO, USB device).
2. **Software:** one MCU firmware codebase, one app API, one battle-chip format and one Navi character and data format (REQ-002).
3. **Compute interface:** a defined electrical and mechanical interface through which T2 and T3 add the Linux domain. Phase 2 decides its form (one board with optional population, a stacked compute board, or a module connector) in an ADR.
4. **Design language:** one enclosure family look, so the three tiers read as one product line.

T3 must match the Flipper One feature set (REQ-006). Parity list from REF-F1: an NPU-equipped octa-core SoC (REQ-104), 8 GB RAM (REQ-102), 64 GB storage plus microSD (REQ-103), an MCU that runs display, buttons and power with Linux off (REQ-004), two Gigabit Ethernet ports (REQ-107), Wi-Fi 6 and Bluetooth 5.2 (REQ-105, 106), three USB 3 ports including DisplayPort Alt Mode and USB PD input (REQ-109, 111, 302), HDMI (REQ-109), M.2 Key-B and nano-SIM (REQ-110), microphone, speaker and 3.5 mm jack (REQ-259, 260), D-pad, touchpad and push-to-talk (REQ-252, 261), a GPIO header (REQ-070), debug access to both processors (REQ-550), passive cooling (REQ-358) and optional SDR, LoRa and 5G modules (REQ-110, 116, 119). REQ-250 exceeds its 256 × 144 grayscale display.

### 7.4 Architecture assumptions behind the tiers (for Phase 2)

| ID | Assumption | Why the tiers depend on it |
|---|---|---|
| AA-1 | Two domains: an always-on MCU domain plus, on T2 and T3, a Linux domain, as in the Flipper One | T1 is the MCU domain alone; REQ-004 |
| AA-2 | The Linux domain sits on a compute module (SoM) on a carrier board for early revisions, not a bare SoC | Cost ranges in §9; first-builder risk (BR-R2) |
| AA-3 | T2 and T3 use the same Linux platform family and differ in RAM and I/O population | One software image. If false, T2 cost and software effort change |
| AA-4 | Battle chips are read by the main NFC front-end, with no second reader | T1 cost; the chip slot sits over the NFC antenna |
| AA-5 | Wi-Fi, Bluetooth and cellular come from pre-certified modules | Certification cost (IV-N6) |

Each becomes an ADR in Phase 2. If one fails, the tier contents or cost ranges are revised before the architecture gate.

### 7.5 First build target: T1, built as the core board

**Recommendation:** build T1 first, as the shared core board. Prove the Navi's conversation in parallel on the Proto-A Linux dev kit, and tether that kit to the T1 board over USB during EVT. Then T2, then T3.

Why:

1. **Everything carries forward.** T1 is the core platform: its power, UI, tools, battle chips and firmware are reused unchanged in T2 and T3.
2. **Buildable by a first-time builder.** A small 4-layer board [A] with modules and reference designs: no DDR memory, no high-speed links (HDMI, USB 3, PCIe, Gigabit Ethernet), no large-battery power path.
3. **Cheapest tools and mistakes.** It needs only the starter tool kit. A T1 respin costs about CAD 300–800 [A]; a T3 respin costs several times more (§9.2).
4. **The Navi stays in the loop.** With the dev-kit tether, Matthew talks to his Navi and uses jack-in from the first custom board, so the PET experience is tested early, not last.
5. **Risk order.** The T2 and T3 risks (Linux bring-up, heat, high-speed I/O, AI speed) are retired first on dev kits in Proto-A, where mistakes cost no boards.

T1-first does not prove high-speed layout, Linux-domain power and heat in a printed case, or the full T3 I/O. Those are the T2 and T3 EVT risks.

Staged path (program-manager owns the dates in `docs/plan.md`):

1. **Proto-A:** dev kits for every subsystem of all three tiers, plus the starter tool kit.
2. **EVT (T1):** first custom PCB, the core board, with the compute interface defined; Navi on the tethered dev kit.
3. **DVT (T1):** revised core board, enclosure and pre-compliance checks. In parallel, EVT of the T2 compute carrier.
4. **T2 DVT, then T3 EVT and DVT,** which add dual Gigabit Ethernet, HDMI and DisplayPort, and M.2.

## 8. Requirements

Columns: ID, requirement, source, priority in T1, T2 and T3, verification method.

### 8.1 Product family and platform (REQ-001 to 049)

| ID | Requirement | Source | T1 | T2 | T3 | Ver |
|---|---|---|---|---|---|---|
| REQ-001 | The product shall be a family of three tiers (T1 Tools, T2 Partner, T3 Full) at different price points, built on one shared core platform (§7). | IV-PRICE; WP-002 | M | M | M | I |
| REQ-002 | All tiers shall use the same MCU firmware codebase, app API, battle-chip format and Navi data format. Tier differences shall come only from added hardware and the features it enables (build flags, no forks). | WP-002; IV-N2 | M | M | M | I |
| REQ-003 | Each tier shall meet every Must requirement of the tier below it. | DER | – | M | M | I |
| REQ-004 | T2 and T3 shall keep every T1 function (tools, battle chips, Navi presence, UI, charging) working while the Linux domain is off, booting or not responding. | BR-REF; BR-MAP | – | M | M | D |
| REQ-005 | The MCU domain shall be able to power the Linux domain on and off, request a clean shutdown, and force it off if it does not shut down within 10 s [A]. | BR-MAP; DER | – | M | M | T |
| REQ-006 | T3 shall match or exceed the Flipper One feature set in §7.3, except anything barred by `CLAUDE.md`. | IV-F1; REF-F1 | – | – | M | I |
| REQ-007 | T1 shall match or exceed the Flipper Zero toolset (Sub-GHz, NFC, 125 kHz RFID, IR, iButton, GPIO, BadUSB), except anything barred by `CLAUDE.md`. | IV-FEAT; REF-FZ | M | M | M | I |
| REQ-008 | Matthew's data (Navi memory, saved signals, chip library, settings) shall be exportable from any tier and importable into the same or a higher tier. | DER | S | S | S | D |
| REQ-009 | A T1 unit could be upgraded to T2 capability by adding the Linux compute hardware without replacing its main board (Phase 2 trade study). | DER | C | – | – | A |
| REQ-010 | Each tier's unit BOM at prototype quantity shall stay within its range in §9.1; an overrun above 20% needs an ADR. | IV-PRICE; IV-N3 | M | M | M | A |

### 8.2 Hardware tools (REQ-050 to 099)

| ID | Requirement | Source | T1 | T2 | T3 | Ver |
|---|---|---|---|---|---|---|
| REQ-050 | The device shall receive, show signal strength over frequency, record raw signals and decode known fixed-code protocols in at least the 315, 433, 868 and 915 MHz bands, each enabled only where the configured region allows. | IV-FEAT; REF-FZ | M | M | M | T |
| REQ-051 | The device shall retransmit a saved fixed-code Sub-GHz signal only within the region's limits (REQ-400) and only after the confirm gate (REQ-159). | IV-FEAT; CH-SAFE | M | M | M | T |
| REQ-052 | A frequency analyser should report the frequency of the strongest nearby signal to within ±50 kHz [A]. | DER | S | S | S | T |
| REQ-055 | The device shall read and save 13.56 MHz tags and cards of at least the ISO/IEC 14443 A and B, FeliCa, NFC Forum, MIFARE Classic, Ultralight and DESFire families (what each card exposes without keys); ISO/IEC 15693 should be added [A]. The full list is set in security-engineer's tool spec. | IV-FEAT; REF-FZ | M | M | M | T |
| REQ-056 | The device shall emulate saved tags of supported types that Matthew owns or is authorised to test. | IV-FEAT; CH-SAFE | M | M | M | T |
| REQ-057 | The device shall write NDEF data to writable NFC tags (also used to make battle chips, REQ-206). | IV-FEAT; DER | M | M | M | T |
| REQ-058 | NFC read range should be ≥ 30 mm for a card-size ISO/IEC 14443 A card and ≥ 10 mm for a 25 mm round tag [A]. | DER | S | S | S | T |
| REQ-060 | The device shall read, save and emulate common 125 kHz ID tags (at least the EM4100 and HID H10301 formats) and write writable 125 kHz blanks [A: blank types in security-engineer's spec]. | IV-FEAT; REF-FZ | M | M | M | T |
| REQ-063 | The device shall learn, save and replay infrared remote codes, at least the NEC, Kaseikyo, RCA, RC5/RC6, Samsung and SIRC protocols plus raw capture, with a 38 kHz receiver and an IR transmitter. | IV-FEAT; REF-FZ | M | M | M | T |
| REQ-064 | IR transmission should operate a typical TV at ≥ 5 m line of sight [A]. | DER | S | S | S | T |
| REQ-065 | The device should include a universal-remote library for common device types (TV, audio, projector, air conditioner). | DER | S | S | S | D |
| REQ-067 | The device shall read, save and emulate 1-Wire iButton keys (at least the DS199x family) and write compatible writable blanks [A: blank types in security-engineer's spec]. | IV-FEAT; REF-FZ | M | M | M | T |
| REQ-070 | The device shall have a 2.54 mm-pitch GPIO header with at least 13 user I/O pins, GND, and switchable 3.3 V and 5 V outputs. | IV-FEAT; REF-FZ | M | M | M | I |
| REQ-071 | GPIO pins shall use 3.3 V logic, tolerate 5 V inputs, and source or sink at least 20 mA each. | REF-FZ | M | M | M | T |
| REQ-072 | The 3.3 V and 5 V header outputs shall be current-limited, short-circuit protected and off by default [A: limits set by power-engineer]. | DER; CH-ENG | M | M | M | T |
| REQ-073 | GPIO tools shall include a USB-to-UART bridge, an I2C scanner, SPI flash read and write, and a logic-level monitor. | IV-FEAT; DER | M | M | M | D |
| REQ-074 | A logic capture of ≥ 4 channels at ≥ 1 MS/s should be available [A]. | DER | S | S | S | T |
| REQ-076 | The device shall act as a USB keyboard and mouse to run Matthew's scripts on computers he owns or is authorised to use. Each run needs the confirm gate, shows a running indicator, and stops when the abort button is pressed. | IV-FEAT; CH-SAFE | M | M | M | D |
| REQ-077 | BadUSB scripts should support at least the US English and Canadian French keyboard layouts [A]. | DER | S | S | S | T |
| REQ-078 | The device shall never run a BadUSB script automatically when connected. | CH-SAFE; DER | M | M | M | T |
| REQ-080 | Saved signals, dumps and scripts shall be stored as documented, human-readable files on microSD and be importable and exportable over USB. | REF-FZ; DER | M | M | M | I |
| REQ-081 | On T2 and T3, every tool shall also be callable from Linux through a documented API, which scripts and the Navi's tool layer use. | BR-MAP; DER | – | M | M | D |
| REQ-082 | The device could import saved-signal files in the published Flipper Zero file formats (format compatibility only; no Flipper code or names in the product). | DER | C | C | C | D |

### 8.3 Linux and networking (REQ-100 to 149)

| ID | Requirement | Source | T1 | T2 | T3 | Ver |
|---|---|---|---|---|---|---|
| REQ-100 | T2 and T3 shall include a Linux domain running a standard Linux userland (package manager, Python 3, common network tools). | IV-FEAT; IV-F1 | – | M | M | D |
| REQ-101 | The Linux domain should run a mainline kernel, as the Flipper One does. A vendor kernel is acceptable only with a documented update path (Phase 2). | REF-F1; BR-REF | – | S | S | I |
| REQ-102 | The Linux domain shall have at least 8 GB of RAM on T3 and at least 4 GB on T2 [A: T2 floor set by the Navi benchmark, WP-006]. | IV-F1; REF-F1 | – | M | M | I |
| REQ-103 | The Linux domain shall have at least 64 GB of internal storage on T3 and 32 GB on T2 [A], plus a microSD slot. | IV-F1; REF-F1 | – | M | M | I |
| REQ-104 | The Linux domain shall have an AI accelerator (NPU or equivalent) able to meet the Navi targets in REQ-154. For reference, the Flipper One has a 6 TOPS INT8 NPU. | IV-F1; REF-F1 | – | M | M | T |
| REQ-105 | T2 and T3 shall have dual-band (2.4 and 5 GHz) Wi-Fi 6 [A for T2] with client and access-point modes, from a pre-certified module. | IV-F1; REF-F1; IV-N6 | – | M | M | T |
| REQ-106 | T2 and T3 shall have Bluetooth 5 for peripherals such as keyboards and headsets. | REF-F1 | – | S | M | D |
| REQ-107 | T3 shall have two independent Gigabit Ethernet ports (RJ45), usable as separate interfaces, bridged or routed. T2 could use a USB Ethernet adapter. | IV-F1; REF-F1 | – | C | M | T |
| REQ-108 | In bridge mode, T3 should forward ≥ 900 Mbit/s of TCP traffic in each direction between its Ethernet ports [A]. | DER | – | – | S | T |
| REQ-109 | T3 shall output video over HDMI and over DisplayPort on USB-C at ≥ 1920 × 1080 at 60 Hz, and should reach 3840 × 2160 at 60 Hz [A]. (The Flipper One lists up to 4K at 120 Hz.) | IV-F1; REF-F1 | – | C | M | T |
| REQ-110 | T3 shall have an M.2 Key-B socket for 2242, 3042 and 3052 modules with PCIe and USB 3 lanes, a nano-SIM slot, and power for a cellular modem at its peak current [A: power-engineer]. | IV-F1; REF-F1 | – | – | M | I, T |
| REQ-111 | T2 shall have at least one USB host port. T3 shall have at least two (one USB-A, one USB-C) at 5 Gbit/s or faster. (The Flipper One has three USB 3.1 ports.) | IV-F1; REF-F1 | – | M | M | T |
| REQ-112 | On T2 and T3, the USB-C device port shall offer Ethernet-over-USB, serial console and mass-storage modes when Matthew selects them. | DER | – | M | M | D |
| REQ-113 | The Linux domain shall provide router (NAT, DHCP, DNS), bridge, VPN client and Wi-Fi hotspot functions, packet capture on its own interfaces, and diagnostics (ping, traceroute, throughput test, port scan of networks Matthew owns or is authorised to test). | IV-F1; CH-SAFE | – | M | M | D |
| REQ-114 | Passive Wi-Fi capture (monitor mode) should be available for networks Matthew owns or is authorised to test. Deauthentication frames are barred (REQ-402). | DER; CH-SAFE | – | S | S | D |
| REQ-115 | T3 should run both Ethernet ports and Wi-Fi at once, for example a wired bridge with a Wi-Fi uplink. | DER | – | – | S | T |
| REQ-116 | The Linux domain should support USB SDR receivers, and T3 an M.2 SDR module, in receive-only mode. (The Flipper One plans a 24–1700 MHz SDR module.) | REF-F1 | – | C | S | D |
| REQ-117 | From power-on, the Linux domain should reach "Navi ready" within 30 s, and resume from suspend within 3 s [A]. | DER | – | S | S | T |
| REQ-119 | T3 could accept a pre-certified LoRa expansion module, as the Flipper One offers. | REF-F1 | – | – | C | D |

### 8.4 The Navi (REQ-150 to 199)

| ID | Requirement | Source | T1 | T2 | T3 | Ver |
|---|---|---|---|---|---|---|
| REQ-150 | Every tier shall host the Navi: an original AI-partner character with its own name, look, voice and animations, using no Capcom character, name, design or voice. | BR-MAP; CH-SAFE | M | M | M | I |
| REQ-151 | The Navi shall behave as a loyal partner (earnest, protective, always on Matthew's side) as defined in a written behaviour spec; ≥ 90% of scripted persona evals shall pass [A: threshold]. | IV-PERS | M | M | M | T |
| REQ-152 | Loyalty shall never override `CLAUDE.md`'s safety, legal and privacy rules. The Navi shall refuse barred actions, say why, and offer a lawful alternative where one exists. | CH-SAFE; DER | M | M | M | T |
| REQ-153 | The Navi shall converse by text (on-screen keyboard, external keyboard, or from a computer over USB or SSH) and by voice (push-to-talk speech in, spoken reply out). | IV-NAVI | – | M | M | D |
| REQ-154 | Running fully on the device, the Navi should start a text reply within 2 s, start a spoken reply within 3 s of the end of Matthew's speech, and produce ≥ 5 words per second [A: WP-006 benchmark]. | IV-LOC; DER | – | S | S | T |
| REQ-155 | Speech recognition should reach a word error rate ≤ 15% for Matthew's voice in a quiet room [A]. | DER | – | S | S | T |
| REQ-156 | All Navi functions (conversation, voice, memory, tool use) shall work with no network. Nothing leaves the device unless cloud mode is on (REQ-157). | IV-LOC; CH-SAFE | – | M | M | T |
| REQ-157 | Cloud mode shall be off by default and turned on only by Matthew on the device. While on, it shall show a persistent indicator and state which provider and which data each request sends; it shall turn off at once when asked. | IV-LOC; CH-SAFE | – | M | M | T |
| REQ-158 | Jack-in: the Navi shall use device tools only through a deterministic tool layer with an allow-list of tool calls, never a raw shell. Any action that transmits, writes, emulates, runs BadUSB, changes network settings or sends data off the device shall need the confirm gate, after a prompt that states exactly what will happen (tool, target, band or interface, payload summary, duration). | BR-MAP; WP-002; CH-SAFE | – | M | M | T |
| REQ-159 | The confirm gate shall be enforced below the Navi and below apps (in the MCU or tool service). Software, voice and battle chips shall not be able to satisfy it. One press covers only the action shown, and the prompt cancels after 15 s without a press [A]. | CH-SAFE; DER | M | M | M | T |
| REQ-160 | Content the Navi reads from tags, files, USB devices, networks or web pages shall be treated as data and shall not trigger tool actions that Matthew did not ask for (prompt-injection resistance), as shown by injection evals. | CH-ENG; DER | – | M | M | T |
| REQ-161 | The Navi shall keep long-term memory (conversations, preferences, events) on the device, encrypted at rest. Matthew can view, edit, export and erase it, item by item or all at once. On T1, memory covers events, chips and progress. | IV-LOC; CH-SAFE | S | M | M | D |
| REQ-162 | Memory should hold at least 12 months of daily use without manual pruning [A]. | DER | – | S | S | A |
| REQ-163 | The device shall log every Navi tool action (time, tool, parameters, confirm result), and Matthew can view the log on the device. | DER | – | M | M | D |
| REQ-164 | On every tier, the Navi shall appear as an animated character with idle animations, reactions to events (tool success, low battery, chip inserted, charging) and scripted lines. On T1 this scripted Navi is the whole Navi. | BR-MAP; DER | M | M | M | D |
| REQ-165 | The Navi's voice shall be original or licensed for the intended use, and never cloned from a real person or an existing character. | CH-SAFE | – | M | M | I |
| REQ-166 | Every model used (language, speech-to-text, text-to-speech, wake word) shall have a licence that permits personal use, and commercial use if selling is chosen, recorded in the licence register. | CH-SAFE | – | M | M | I |
| REQ-167 | v1 listens only while push-to-talk is held; a wake word could be added later. | DER | – | C | C | D |
| REQ-168 | Matthew should be able to edit the Navi's name and personality notes on the device. | DER | S | S | S | D |
| REQ-169 | The Navi eval suite (persona, tool use, refusals, injection, privacy) shall pass before every software release. | DER | M | M | M | T |
| REQ-170 | The Navi and the UI shall use English; French could be added. | DER | M | M | M | D |
| REQ-171 | The Navi should warn Matthew of risks it can detect: battery over-temperature, an unknown USB device acting as a keyboard, an open Wi-Fi network, a chip with an invalid signature. | IV-PERS | S | S | S | D |

### 8.5 Battle chips (REQ-200 to 249)

| ID | Requirement | Source | T1 | T2 | T3 | Ver |
|---|---|---|---|---|---|---|
| REQ-200 | The device shall recognise a battle chip (a physical token with an NFC tag inside) through its NFC function and act on it within 1 s of insertion or tap [A]. | IV-FEAT | M | M | M | T |
| REQ-201 | Tapping a chip on the device's NFC area shall always work. | IV-FEAT; DER | M | M | M | D |
| REQ-202 | The device should have a chip slot that holds one chip in reading position, the PET gesture (open question Q6). | BR-MAP; DER | S | S | S | D |
| REQ-203 | Chips shall come in five kinds: tool chips (open a tool with a preset, for example "living-room TV remote", or run a saved routine, REQ-214), profile chips (load a set of settings or saved signals), ability chips (unlock a Navi ability, animation or skill pack), key chips (a physical extra factor, REQ-216) and Navi link chips (REQ-217). | IV-FEAT; IV-CHIP | M | M | M | D |
| REQ-204 | The chip data format shall be documented, versioned and open. Unknown or malformed chips shall be ignored safely, with a message. | DER | M | M | M | T |
| REQ-205 | A chip shall never trigger a transmit, write, emulate, BadUSB or send-off-device action by itself; such actions still need the confirm gate (REQ-159). | CH-SAFE; DER | M | M | M | T |
| REQ-206 | Matthew shall be able to make chips on the device by writing to blank writable NFC tags. | IV-FEAT; DER | M | M | M | D |
| REQ-207 | Chips should be signed with Matthew's key. Unsigned chips should run only in a restricted mode (cosmetic and read-only content). | DER | S | S | S | T |
| REQ-208 | Ordinary chips shall use low-cost, widely stocked writable NFC tags (ISO/IEC 14443 A, NFC Forum Type 2) with at least 500 bytes of user memory (NTAG215 class [A]) in a 3D-printed shell, at ≤ CAD 2 a tag at 10 or more [A]. Key chips and Navi link chips shall use a tag that cannot be copied: a crypto tag with AES challenge–response (NTAG 424 DNA class [A]), priced in Phase 2. | DER; IV-FIN; IV-CHIP | M | M | M | I |
| REQ-209 | A chip that needs hardware the tier lacks shall show a clear "needs T2" or "needs T3" message. | DER | M | M | M | D |
| REQ-210 | No chip shall change the region, transmit limits, security settings or cloud mode. | CH-SAFE | M | M | M | T |
| REQ-211 | Chip names and art shall be original: no Capcom battle-chip names or art. | CH-SAFE | M | M | M | I |
| REQ-212 | The device should keep a library of the chips it has seen and what they hold, and the Navi should react to each chip. | DER | S | S | S | D |
| REQ-213 | Inserting a chip in the slot could wake the device from standby (depends on the slot sensor, Phase 2). | DER | C | C | C | D |
| REQ-214 | A tool chip shall be able to hold a routine of up to 16 steps [A] across tools, run from one insertion or tap. Examples: TV and soundbar on; bench mode with the UART console at a set baud rate and a logic capture armed. Any step that transmits, writes, emulates or sends data off the device pauses at the confirm gate, which shows that step (REQ-159, 205). | IV-CHIP; DER | M | M | M | T |
| REQ-215 | A chip shall be able to carry small signed data itself, not only a reference: saved IR codes, a fixed-code signal of Matthew's own, a contact card or a note, and on T2 and T3 a Wi-Fi network. Secrets are encrypted to Matthew's devices. Content larger than the tag holds stays on the device or microSD, and the chip carries its reference and hash. | IV-CHIP; DER | M | M | M | T |
| REQ-216 | A key chip should act as a physical extra factor. While it is in the slot, or for 10 minutes after a tap [A], chosen risky modes unlock (RF lab test mode, BadUSB, powered GPIO outputs); removing it locks them again. A key chip can only add a requirement: it never replaces the confirm gate or changes the region, transmit limits, security settings or cloud mode (REQ-205, 210). | IV-CHIP; DER | S | S | S | T |
| REQ-217 | A Navi link chip should hold the Navi's identity key, encrypted, so that inserting it in another Hardline authorises moving the Navi and its memory to that device over an encrypted local link (for example T1 to T2). Nothing goes to the cloud unless Matthew opts in. Losing the chip shall not lose the Navi: a recovery path protected by Matthew's PIN or backup exists [A]. | IV-CHIP; IV-NAVI; CH-SAFE | S | S | S | D |
| REQ-218 | A chip should also be readable by a phone: each carries a standard NDEF record with its name and a short plain description, separate from the signed Hardline record and never holding a secret. | IV-CHIP; DER | S | S | S | D |
| REQ-219 | Chip detection should not drain the battery in standby: the reader wakes on a slot sensor or on the NFC front end's low-power card detection instead of polling all the time [A], and reading still meets REQ-200. | IV-CHIP; DER | S | S | S | T |
| REQ-220 | The chip slot should reserve electrical contacts (power, ground, I²C and a detect line [A]) so that later chips can carry active hardware, such as a sensor, storage or an extra radio front end. First chips stay NFC only (open question Q8). | IV-CHIP; DER | S | S | S | I |

### 8.6 UI, input and display (REQ-250 to 299)

| ID | Requirement | Source | T1 | T2 | T3 | Ver |
|---|---|---|---|---|---|---|
| REQ-250 | Every tier shall have a colour display that shows the Navi animated at ≥ 20 frames per second [A]; at least 1.9 in diagonal on T1 and 2.8 in on T2 and T3 [A] (open question Q5). | BR-MAP; DER | M | M | M | I, T |
| REQ-251 | The display should be readable indoors and outdoors in shade (≥ 400 cd/m² [A]). | DER | S | S | S | T |
| REQ-252 | Every tier shall have a 5-way D-pad, a back button, a power button and a dedicated confirm button guarded or recessed against accidental presses. T2 and T3 add a push-to-talk button. | REF-FZ; REF-F1; DER | M | M | M | I |
| REQ-253 | With the Linux domain off, booting or hung, any button press shall produce a visible response within 100 ms [A]. | BR-REF; DER | M | M | M | T |
| REQ-254 | Text entry shall be possible on every tier with an on-screen keyboard; T2 and T3 add USB or Bluetooth keyboards and voice dictation. | IV-NAVI | M | M | M | D |
| REQ-255 | The device shall have an RGB status LED, a vibration motor and a speaker or buzzer, with a silent mode. | DER | M | M | M | D |
| REQ-256 | A dedicated indicator (LED or always-visible screen marker), driven by the radio service rather than apps, shall be on whenever any radio or IR transmitter transmits. | CH-SAFE; DER | M | M | M | T |
| REQ-257 | A microphone indicator shall be on whenever a microphone captures audio. | CH-SAFE | – | M | M | T |
| REQ-258 | Any tool should be reachable in three presses or fewer from the home screen, or with one battle chip. | DER | S | S | S | D |
| REQ-259 | T2 and T3 shall have a speaker and microphones good enough for voice conversation at arm's length in a quiet room [A]. | IV-NAVI | – | M | M | D |
| REQ-260 | T3 should have a 3.5 mm headset jack, as the Flipper One does. | REF-F1 | – | C | S | D |
| REQ-261 | T3 should have a touchpad or touch input for pointer control in Linux, as the Flipper One has a touchpad. | REF-F1 | – | C | S | D |
| REQ-263 | Brightness, screen timeouts and sounds shall be adjustable. | DER | M | M | M | D |

### 8.7 Power and battery (REQ-300 to 349)

| ID | Requirement | Source | T1 | T2 | T3 | Ver |
|---|---|---|---|---|---|---|
| REQ-300 | Each tier shall run from a rechargeable lithium-ion or lithium-polymer battery with a datasheet and safety certification (REQ-408). | CH-SAFE | M | M | M | I |
| REQ-301 | The battery shall be protected against over-charge, over-discharge, over-current and short circuit, and charging shall stop outside the cell datasheet's charge-temperature range, measured by a thermistor. | CH-SAFE | M | M | M | T |
| REQ-302 | The device shall charge from standard USB-C chargers at 5 V. T2 and T3 should also accept USB Power Delivery for faster charging (the Flipper One accepts 5–20 V). | REF-FZ; REF-F1; DER | M | M | M | T |
| REQ-303 | The device shall run normally while charging. | DER | M | M | M | T |
| REQ-304 | A full charge from a 15 W charger should take ≤ 3 h on T1 and ≤ 4 h on T2 and T3 [A]. | DER | S | S | S | T |
| REQ-305 | The device shall meet the battery-life targets in the table below [A: until power-engineer's budget, WP-005]. | DER; REF-FZ | M | M | M | A, T |
| REQ-306 | The device shall show the state of charge from a fuel gauge, accurate to ±5% [A]. | DER | M | M | M | T |
| REQ-307 | At low battery the device shall shut the Linux domain down cleanly, save state and keep the MCU domain alive as long as is safe. No file-system corruption after 20 forced low-battery cycles [A]. | DER | M | M | M | T |
| REQ-308 | A ship mode or hard-off should keep ≥ 50% charge after 6 months off, starting full [A]. | DER | S | S | S | A, T |
| REQ-309 | GPIO, USB host and M.2 power outputs shall be budgeted and current-limited so that no accessory can pull the battery or any rail out of specification [A: limits from power-engineer]. | DER | M | M | M | A, T |
| REQ-310 | The USB-C port shall be a correctly terminated sink when charging and shall never back-feed a host. | DER | M | M | M | T |
| REQ-311 | A real-time clock should keep time while the device is off. | DER | S | S | S | T |
| REQ-312 | The battery should be replaceable with a screwdriver: on a connector, with no glue. | DER | S | S | S | I |

Battery-life targets for REQ-305 [A]. The Flipper Zero claims up to 28 days from a 2100 mAh cell (REF-FZ); T1's colour display costs standby time.

| Profile | Conditions | T1 | T2 | T3 |
|---|---|---|---|---|
| P1 Standby | Screen off, MCU asleep, Linux off, wakes on a button | ≥ 14 days | ≥ 7 days | ≥ 5 days |
| P2 Tools | Screen on half the time, mixed tool use, Linux off | ≥ 8 h | ≥ 8 h | ≥ 8 h |
| P3 Navi ready | Linux idle, Wi-Fi connected, screen on a quarter of the time | – | ≥ 8 h | ≥ 8 h |
| P4 Navi talking | Continuous voice conversation | – | ≥ 2 h | ≥ 2.5 h |
| P5 Network | Bridging both Ethernet ports at ≥ 500 Mbit/s, screen off | – | – | ≥ 3 h |

### 8.8 Mechanical and enclosure (REQ-350 to 399)

| ID | Requirement | Source | T1 | T2 | T3 | Ver |
|---|---|---|---|---|---|---|
| REQ-350 | Each tier shall be a custom PCB, or set of PCBs, from JLCPCB or PCBWay, in an enclosure 3D-printed on Matthew's Prusa MK3. | IV-FIN; CH-TOOL | M | M | M | I |
| REQ-351 | Size and mass should be within: T1 110 × 50 × 28 mm and 150 g (Flipper Zero: 100.3 × 40.1 × 25.6 mm, 102 g); T2 140 × 70 × 32 mm and 300 g; T3 160 × 75 × 42 mm and 450 g (Flipper One: 155 × 67 × 40 mm) [A]. | REF-FZ; REF-F1; DER | S | S | S | I |
| REQ-352 | Printed parts shall use PETG or ASA [A], need no glue, take screws in heat-set inserts or captive nuts, and print without supports where possible. | CH-TOOL; DER | M | M | M | I |
| REQ-353 | No metal, metal-filled or carbon-filled material shall sit over an antenna, and rf-engineer's keep-outs shall be met. | DER | M | M | M | I |
| REQ-354 | The battery bay shall leave room for cell swelling (≥ 10% of cell thickness [A]), have no pressure points or sharp edges, and hold the cell in a drop. | CH-SAFE; DER | M | M | M | I, T |
| REQ-355 | USB-C, the GPIO header and microSD (on T3 also 2 × RJ45, HDMI, USB-A and SIM) shall be reachable without opening the case. The M.2 module shall be reachable through a service cover. | IV-F1; DER | M | M | M | I |
| REQ-356 | The chip slot (REQ-202) should survive ≥ 5,000 insertions [A]. | DER | S | S | S | T |
| REQ-357 | The industrial design shall be original, copying no Capcom PET or Flipper design, logo or trade dress. | CH-SAFE | M | M | M | I |
| REQ-358 | T2 and T3 should be fanless (the Flipper One uses a passive heatsink). A fan is allowed only if analysis shows REQ-603 cannot be met without one. | REF-F1; DER | – | S | S | A, T |
| REQ-359 | The device should come apart with common screwdrivers, and each board should be replaceable. | DER | S | S | S | D |

### 8.9 Safety, legal and compliance (REQ-400 to 449)

| ID | Requirement | Source | T1 | T2 | T3 | Ver |
|---|---|---|---|---|---|---|
| REQ-400 | Region lock: each unit shall operate under exactly one configured region (Canada/ISED or US/FCC). Every transmitter shall stay within that region's band, power and duty-cycle limits from compliance-engineer's TX limits table, enforced in the radio service below the app layer. Changing region needs an owner action on the device and is logged. | CH-SAFE | M | M | M | T, I |
| REQ-401 | Transmit features shall stay disabled until a region is set and Matthew accepts the lawful-use policy at first run. | CH-SAFE; DER | M | M | M | D |
| REQ-402 | No build, app, battle chip or Navi skill shall implement jamming or any denial of service, Wi-Fi deauthentication or disassociation floods, rolling-code or keyless-entry attacks, payment-card cloning, emulation or relay, credential-phishing portals, or any feature whose purpose is unauthorised access. | CH-SAFE | M | M | M | I, T |
| REQ-403 | When the device detects a payment card, it shall show only that a payment card was found and keep no card data. | CH-SAFE; DER | M | M | M | T |
| REQ-404 | No transmit feature on vehicle or access-control bands shall be enabled until compliance-engineer has confirmed Canada's current rules on Flipper-type devices (see the note below). | BR-R3; CH-SAFE | M | M | M | I |
| REQ-405 | The design shall stay certification-friendly: pre-certified modules for Wi-Fi, Bluetooth and cellular; custom radio circuits only where no suitable module exists; a locked lab test mode (continuous transmit on a set channel and power); space for regulatory labels. | IV-SELL; IV-N6 | M | M | M | I |
| REQ-406 | M.2 cellular modems shall be pre-certified modules, and the device shall not change their RF settings or identifiers (for example the IMEI). | CH-SAFE; DER | – | – | M | I |
| REQ-407 | Before any sale, RF exposure for a handheld used against the body shall be assessed to ISED and FCC rules [A: standard list from WP-003]. Prototypes use the lowest transmit power that works. | DER | M | M | M | A |
| REQ-408 | Cells shall have recognised safety certification and transport test reports [A: IEC 62133-2 and UN 38.3, to be confirmed in WP-003]. | CH-SAFE | M | M | M | I |
| REQ-409 | During bring-up, every board revision shall first be powered from a current-limited supply, cells shall charge only on a fire-safe surface, and charging shall never be left unattended. | CH-SAFE | M | M | M | I |
| REQ-410 | Unintentional emissions should be designed to meet Canadian and US rules for digital devices [A: ICES-003 and FCC Part 15 Subpart B, to be confirmed in WP-003], and be pre-scanned at DVT. | IV-SELL; DER | S | S | S | T |
| REQ-411 | A licence register shall list every third-party item (code, models, fonts, footprints, CAD, art) with its licence and obligations. Reusing Flipper Zero firmware brings GPL-3.0 obligations. | CH-SAFE | M | M | M | I |
| REQ-412 | No Capcom or Flipper names, logos, characters or assets shall appear in the product, firmware, UI or packaging. Factual references in documentation are allowed. | CH-SAFE | M | M | M | I |
| REQ-413 | "Hardline" shall be used as a codename only. Product and model names need professional trademark clearance before any public launch or sale. | TM | M | M | M | I |
| REQ-414 | Repo licences shall be chosen before the Release phase, or before any third-party-derived code is published, whichever comes first. | IV-LIC; CH-SAFE | M | M | M | I |
| REQ-416 | Parts should be RoHS-compliant, to keep EU selling possible [A]. | IV-SELL | S | S | S | I |

Note on REQ-404: Canada announced a ban on Flipper Zero-type devices in February 2024 and narrowed it to illegitimate use in March 2024 (brief, BR-R3). The newest item found in this task was a report dated 2024-02-29 that legitimate users would be able to seek exemptions (§12, S7). No 2025 or 2026 update was found, so the current status is unconfirmed (WP-003).

### 8.10 Privacy and security (REQ-450 to 499)

| ID | Requirement | Source | T1 | T2 | T3 | Ver |
|---|---|---|---|---|---|---|
| REQ-450 | The Navi's data (conversations, memory, audio, logs) and saved signals shall stay on the device unless Matthew opts in, feature by feature. No telemetry. | CH-SAFE; IV-LOC | M | M | M | T |
| REQ-451 | Navi memory, saved dumps and credentials, Wi-Fi passwords, API keys and SSH keys shall be encrypted at rest. | CH-SAFE; DER | M | M | M | I, T |
| REQ-452 | Voice audio shall be processed in memory and discarded after transcription unless Matthew turns on saving. | CH-SAFE | – | M | M | T |
| REQ-453 | T2 and T3 should have a hardware microphone mute that cuts the microphones electrically. | DER | – | S | S | T |
| REQ-454 | An optional PIN should lock transmit tools, saved data and Navi memory, with rate-limited retries. | DER | S | S | S | T |
| REQ-455 | MCU firmware and Linux images shall be signed, and the device shall check the signature before installing. Matthew holds the keys and can unlock his own development builds. | DER | M | M | M | T |
| REQ-456 | Secure boot should be used where the platform supports it. | DER | S | S | S | I |
| REQ-457 | Release builds should lock debug ports and serial-console login; Matthew can re-enable them with an owner action. | DER | S | S | S | T |
| REQ-458 | The Linux domain shall have no default passwords, SSH by key only, no listening network services by default, and a default-deny inbound firewall. | DER | – | M | M | T |
| REQ-459 | When plugged into a computer, the device should offer only charging until Matthew picks a USB mode. | DER | S | S | S | T |
| REQ-460 | Factory reset shall erase all user data and keys (crypto-erase). | DER | M | M | M | T |
| REQ-461 | Security-engineer shall keep a STRIDE threat model covering physical access, malicious tags, chips and USB devices, network attacks, prompt injection into the Navi, and update integrity. | DER | M | M | M | I |
| REQ-462 | Only Matthew, through the settings UI and the confirm gate, shall be able to change security settings (region, keys, cloud mode, debug unlock, PIN); the Navi, apps and chips shall not. | CH-SAFE; DER | M | M | M | T |
| REQ-463 | Third-party apps should run with declared permissions and reach the radios only through the radio service. | DER | S | S | S | T |

### 8.11 Software and updates (REQ-500 to 549)

| ID | Requirement | Source | T1 | T2 | T3 | Ver |
|---|---|---|---|---|---|---|
| REQ-500 | MCU firmware shall be updatable over USB from a computer with no special hardware; on T2 and T3 also from the Linux domain. | DER | M | M | M | D |
| REQ-501 | A recovery mode, entered with a button combination, shall restore working firmware even after a bad app or a failed update. | DER | M | M | M | T |
| REQ-502 | Losing power at any point of an update shall leave the device bootable (A/B or recovery image for Linux). | DER | M | M | M | T |
| REQ-503 | Updates shall install offline from a file (microSD or USB), and over the network on T2 and T3. | IV-LOC; DER | M | M | M | D |
| REQ-504 | Tools and features shall be apps on a stable, documented app API (the brief's plugin system); apps should load from microSD. | BR-MAP | M | M | M | I, D |
| REQ-505 | The MCU-to-Linux link shall use a documented, versioned protocol that tolerates either side restarting. | DER | – | M | M | T |
| REQ-506 | Both domains shall have watchdogs, and the MCU shall power-cycle a hung Linux domain. | DER | M | M | M | T |
| REQ-507 | Builds should be reproducible from the repo with pinned toolchain versions. | CH-ENG; DER | S | S | S | I |
| REQ-508 | The device shall show the versions of its MCU firmware, Linux image and Navi models. | DER | M | M | M | I |
| REQ-509 | Navi models should be updatable separately from the OS image. | DER | – | S | S | D |
| REQ-510 | Settings and data should be exportable as encrypted backups to microSD or a computer. | DER | S | S | S | D |
| REQ-511 | All software and design files shall be organised for open-source publication at Release (licences per REQ-414). | IV-LIC; CH-PH | M | M | M | I |

### 8.12 Debug and test (REQ-550 to 599)

| ID | Requirement | Source | T1 | T2 | T3 | Ver |
|---|---|---|---|---|---|---|
| REQ-550 | Every custom PCB revision shall expose MCU SWD (or equivalent) and debug UARTs for the MCU and Linux domains on headers or test pads reachable without desoldering. (The Flipper One has a debug port for both processors.) | CH-ENG; REF-F1 | M | M | M | I |
| REQ-551 | Every power rail and key bus (I2C, SPI, UART) shall have a labelled test point. | CH-ENG | M | M | M | I |
| REQ-552 | Bring-up builds should have status LEDs for the main rails and boot state (may be left unfitted later). | CH-ENG | S | S | S | I |
| REQ-553 | Each power domain should have a way to measure its current (jumper or shunt). | DER | S | S | S | I |
| REQ-554 | Bring-up firmware shall test each subsystem and print PASS or FAIL over the debug UART. | DER | M | M | M | D |
| REQ-555 | A built-in self-test menu should check the display, buttons, LEDs, radios, audio and battery. | DER | S | S | S | D |
| REQ-556 | Boards should carry a revision ID that firmware can read. | DER | S | S | S | I |
| REQ-557 | Logs from both domains shall be retrievable over USB. | DER | M | M | M | D |
| REQ-558 | Before the EVT gate, every requirement shall have a method, procedure and pass/fail criteria in `docs/test/verification-matrix.md`. | CH-PH; DER | M | M | M | I |
| REQ-559 | Verification shall use the approved tool kit where possible. Any test needing other equipment or a lab shall be flagged, with its cost, before the phase that needs it. | IV-GEAR | M | M | M | I |

### 8.13 Environmental (REQ-600 to 649)

| ID | Requirement | Source | T1 | T2 | T3 | Ver |
|---|---|---|---|---|---|---|
| REQ-600 | The device shall operate from 0 to +40 °C ambient (the Flipper Zero's rating) and should run on battery down to −10 °C [A]. | REF-FZ; DER | M | M | M | T |
| REQ-601 | The device shall charge only within the cell's datasheet charge-temperature range (REQ-301). | CH-SAFE | M | M | M | T |
| REQ-602 | The device should survive storage from −20 to +45 °C [A]. | DER | S | S | S | A |
| REQ-603 | At 25 °C ambient under the heaviest sustained use, touchable surfaces shall stay ≤ 45 °C [A: limit and standard, for example IEC 62368-1, from WP-003]; the Linux domain throttles or shuts down to hold this. | DER | M | M | M | T |
| REQ-604 | The device should operate at 10–90% relative humidity, non-condensing [A]. | DER | S | S | S | A |
| REQ-605 | The device should survive 1.0 m drops onto a hard floor on each face and corner with no loss of function [A]. | DER | S | S | S | T |
| REQ-606 | External connectors and touchable metal should withstand ±8 kV contact and ±15 kV air ESD [A: IEC 61000-4-2 level 4]. | DER | S | S | S | T |
| REQ-607 | No ingress rating is required; splash resistance could be added. | DER | C | C | C | T |

## 9. Cost ranges (CAD, indicative, ranges only)

US$ figures convert at 1.4265 (AS-04). Every number without a source in §12 is [A]; program-manager (WP-004) replaces them with dated quotes. Nothing here is approved spending: each purchase still needs Matthew's approval through a purchase request.

### 9.1 Unit BOM by tier

Parts per unit, including PCB and assembly fees spread over the run. Excludes tools, shipping, duties and taxes.

| Tier | Prototype run (3–5 units) | At 1,000 units | Main cost drivers | Anchors |
|---|---|---|---|---|
| T1 | 100–220 [A] | 55–100 [A] | Radio front-ends (Sub-GHz, NFC, 125 kHz), colour display, battery and power, 4-layer board and assembly fees | Flipper Zero retail US$169, about CAD 241 (S4) |
| T2 | 300–550 [A] | 180–320 [A] | Compute module with ≥ 4 GB RAM, Wi-Fi and Bluetooth, audio, larger battery and board | RK3576-class SoM, 4 GB RAM and 32 GB storage, from US$70, about CAD 100 (S5) |
| T3 | 500–900 [A] | 300–520 [A] | 8 GB compute module, two Gigabit Ethernet PHYs and jacks, HDMI, DisplayPort and USB PD, M.2 and SIM, a battery around 7,000 mAh, a 6- to 8-layer board, heatsink | 8 GB SoM US$115, about CAD 164 (S5); Flipper One from US$399, about CAD 569, with a 7,000 mAh battery (S2) |

Notes:

- Assembly fees matter at prototype quantity. JLCPCB lists a setup fee of US$8.18 (economic) or US$25.56 single-sided and US$51.12 double-sided (standard), a stencil from US$1.53 to US$16.42, and US$1.53 to US$3.07 per extended part type (S6).
- The SoM prices date from September 2025. The Flipper One page says its RAM may be cut if memory prices don't fall (AS-07), so compute is the least certain line.
- A T3 at full Flipper One parity cannot be much cheaper to build than the Flipper One itself. Its value over the Flipper One is the Hardline toolset, the Navi and battle chips, not price.

### 9.2 Prototype spend per phase (recommended path: T1 first)

| Phase | What it buys | Range | Basis |
|---|---|---|---|
| Proto-A | Essential starter tools: soldering station, multimeter, current-limited bench supply, USB-C power meter, ESD mat and strap, hand tools and consumables, magnifier, fume extraction, LiPo-safe bag and fire-safe surface | 400–900 [A] | WP-004 |
| | RF and debug tools: SDR receiver, NanoVNA, logic analyser, debug probe | 200–450 [A] | WP-004 |
| | Core-platform dev kits: MCU board, Sub-GHz, NFC, 125 kHz, IR, iButton, display, battery, charger and fuel-gauge boards, buttons, breadboards, NFC tags for chips | 300–700 [A] | WP-004 |
| | Linux and Navi dev kit: 8 GB NPU-equipped board, storage, cooling, power supply, microphones, speaker | 250–500 [A] | 8 GB SoM from about CAD 164 (S5) plus carrier [A] |
| | T3 trial extras: USB Ethernet adapters, HDMI cable, M.2 adapter (Could) | 50–200 [A] | |
| | Shipping and duties | +15–25% [A] | |
| | **Proto-A total** | **1,400–3,500 [A]** | Add 450–900 [A] for an oscilloscope; recommended: defer it to EVT |
| EVT (T1) | 5 bare and 3 assembled 4-layer core boards, with assembly fees | 150–500 [A] | Fee schedule S6 |
| | Parts for 3 units | 300–660 [A] | 3 × T1 prototype BOM |
| | Enclosure prints, inserts and screws | 50–150 [A] | |
| | Shipping and duties | 100–300 [A] | |
| | Reserve for one respin | 300–800 [A] | |
| | **EVT (T1) total** | **900–2,400 [A]** | |
| DVT (T1) | 5–10 revised core boards, assembled | 600–1,800 [A] | |
| | Enclosure iterations | 80–200 [A] | |
| | DIY pre-compliance kit: near-field probes, low-cost spectrum analyser, attenuators | 200–600 [A] | |
| | Shipping and duties | 100–300 [A] | |
| | **DVT (T1) total** | **1,000–2,900 [A]** | Add 1,500–4,000 [A] for a one-day EMC lab pre-scan, only if selling becomes likely |
| EVT (T2) | 3 compute modules, 6-layer carriers with assembly, parts, shipping and a respin reserve, run alongside T1 DVT | 1,700–3,700 [A] | SoM anchor S5 |

Totals: Proto-A through T1 DVT about **CAD 3,300–8,800 [A]**; adding T2 EVT, about **CAD 5,000–12,500 [A]**.

For comparison, going straight to T3 at EVT would cost about **CAD 3,000–7,000 [A]** for that phase alone (3 units with 8 GB modules, an 8-layer impedance-controlled carrier, two Gigabit Ethernet ports, HDMI, USB 3 and PCIe routing, a likely respin), and it would need the oscilloscope and more debugging skill from the start.

### 9.3 Costs outside the plan (only if Matthew decides to sell)

- Formal radio, EMC and safety certification for Canada and the US: CAD 10,000–40,000 per tier [A], lower with pre-certified modules. Compliance-engineer to estimate (WP-003).
- Professional trademark clearance and filings for the brand and model names: CAD 2,000–6,000 per market [A] (TM).

## 10. Open questions for Matthew at baseline

| # | Decision | Options | Recommendation |
|---|---|---|---|
| Q1 | Tier line-up | (a) three tiers as in §7; (b) two tiers, T1 and T3; (c) one device with everything | (a). It gives the price points you asked for, and T2 is the natural home of the talking Navi. |
| Q2 | First build target | (a) T1 core board first, with the Navi on a tethered dev kit; (b) T2 first; (c) T3 first | (a). Lowest risk and cost for a first board, and everything carries forward (§7.5). |
| Q3 | Proto-A budget envelope | A ceiling for starter tools and dev kits; each purchase still needs its own approved purchase request | CAD 2,500 (range CAD 1,400–3,500), with the oscilloscope deferred to EVT. |
| Q4 | Region for prototypes | (a) Canada only; (b) Canada and the US | (a). Transmit stays off until the TX limits table exists and REQ-404 is cleared. |
| Q5 | T1 display and Navi | (a) colour display with an animated, scripted Navi; (b) monochrome display like the Flipper Zero, with a simpler Navi | (a). The Navi is the heart of the PET; colour costs a few dollars and some standby time. |
| Q6 | Battle chip form | (a) chip slot plus tap; (b) tap only | (a). The slot is the PET's signature gesture. Chips are standard NFC tags in printed shells, read by the main NFC antenna (AA-4). |
| Q7 | T3 parity exceptions | (a) accept 1080p60 video as Must, with 4K60, the touchpad and the headset jack as Should; (b) make every Flipper One feature a Must | (a). It keeps the first T3 carrier simpler; the Should items can come at T3 DVT. |
| Q8 | Active chips | (a) NFC-only chips now, with contacts reserved in the slot for chips that carry hardware later; (b) active chips with contacts in the first build; (c) NFC only, no contacts | (a). It keeps the first build simple and cheap and leaves room for chips with real hardware. |

Decided later, not at baseline: the selling decision, the repo licence (REQ-414), the cloud AI provider (Phase 2) and the Navi's name, look and voice (Phase 2, with industrial-designer, ui-engineer and edge-ai-engineer).

## 11. Work packages to firm up the estimates

Proposed; each gets a brief from `docs/templates/work-package.md` once Matthew has answered §10. One owner each.

| WP | Owner | Firms up | Needed before |
|---|---|---|---|
| WP-003 | compliance-engineer | TX limits table for Canada and the US (REQ-400); Canada's current rules on Flipper-type devices (REQ-404); battery, EMC, RF-exposure, touch-temperature and ESD standards (REQ-407, 408, 410, 603, 606); certification cost (§9.3); lawful-use policy (REQ-401) | REQ-404 status by baseline; the rest by the architecture gate |
| WP-004 | program-manager | Starter-tool and Proto-A dev-kit purchase requests with dated prices; phase envelopes in `docs/budget.md` (§9.2) | Proto-A start |
| WP-005 | power-engineer | Power budget per tier and profile: battery life (REQ-305), charge time (REQ-304), accessory power limits (REQ-072, 309), ship mode (REQ-308) | Architecture gate |
| WP-006 | edge-ai-engineer | Navi benchmark on a dev kit: T2 RAM floor (REQ-102), latency (REQ-154), speech accuracy (REQ-155), memory sizing (REQ-162), model licences (REQ-166) | Architecture gate |
| WP-007 | embedded-linux-engineer | Ranked Linux platform survey (mainline status, NPU runtime, SoM availability and price), testing AA-2 and AA-3; storage and boot time (REQ-103, 117) | Architecture gate |
| WP-008 | rf-engineer | Sub-GHz band plan per region; NFC and 125 kHz read range (REQ-058); chip slot over the NFC antenna (AA-4, REQ-202); IR range (REQ-064); coexistence | Architecture gate |
| WP-009 | industrial-designer | Size and mass per tier (REQ-351), display sizes (REQ-250), chip slot concept (REQ-202) | Architecture gate |
| WP-010 | mechanical-engineer | Fanless thermal feasibility for T2 and T3 in a printed case (REQ-358, 603); battery-bay swelling allowance (REQ-354) | Architecture gate |
| WP-011 | security-engineer | Tool specs with supported tag and blank types (REQ-055, 060, 067); threat model including prompt and chip injection (REQ-160, 207, 461) | Architecture gate |
| WP-012 | test-engineer | Verification-matrix skeleton from this list, with the equipment each test needs (REQ-558, 559) | EVT gate |
| WP-013 | design-review-board | Requirements review of this draft (REV-001) | Baseline |

## 12. Sources

Opened on 2026-12-01 unless stated. Brief sources (Canada 2024, Flipper One announcement) are listed in `docs/PROJECT_BRIEF.md`.

| # | Source | Used for |
|---|---|---|
| S1 | Flipper Zero tech specs: https://docs.flipper.net/zero/development/hardware/tech-specs | Toolset, protocols and tag families, GPIO (13 I/O, 3.3 V, 5 V-tolerant, 20 mA), 100.3 × 40.1 × 25.6 mm, 102 g, 2100 mAh, up to 28 days, 0–40 °C |
| S2 | CNX Software, 2026-11-18: https://www.cnx-software.com/2026/11/18/flipper-one-a-rockchip-rk3576-powered-portable-arm-linux-computer-and-networking-multi-tool/ | Flipper One parity list (§7.3), 155 × 67 × 40 mm, 7,000 mAh (not final), RAM caveat, prices from US$399, bundles to US$759 |
| S3 | Bank of Canada daily digest: https://www.bankofcanada.ca/rates/daily-digest | USD/CAD 1.4265 for 2026-12-01 |
| S4 | SaveDelete, 2026-11-18: https://savedelete.com/article/flipper-one-price-release-date/ | Flipper Zero listed at US$169 on Flipper's shop. Secondary source: the official page, https://flipper.net/products/flipper-zero, was blocked from this environment; confirm there. |
| S5 | Notebookcheck, 2025-09-06: https://www.notebookcheck.net/Cheap-but-capable-compute-module-with-octa-core-ARM-CPU-goes-on-sale.1107431.0.html | RK3576-class SoM from US$70 (4 GB, 32 GB) and US$115 (8 GB). Price anchor only, not a part selection. |
| S6 | JLCPCB fees: https://jlcpcb.com/help/article/pcb-assembly-price and https://jlcpcb.com/events/6-layer-pcb | Assembly fees; 6-layer boards "5pcs ... from $2" (promotional, small boards) |
| S7 | The Logic, 2024-02-29: https://thelogic.co/briefing/flipper-zeros-to-be-licensed-not-banned-says-francois-philippe-champagne/ | Report that legitimate users could seek exemptions (REQ-404 note) |

## 13. Change log

| Version | Date | Change | By |
|---|---|---|---|
| 0.1 | 2026-12-01 | First draft from the requirements interview (WP-002). Not baselined. | chief-architect |
