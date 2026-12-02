# MCU firmware architecture (WP-020)

- Owner: firmware-engineer. Date: 2026-12-02. Phase 2 (Architecture). Status: **proposal for the architecture gate, not a baseline.** Two ADRs are proposed in Appendix A for chief-architect to file.
- Requirements: `docs/requirements.md` v1.0.1 (REQ-004, 005, 051, 084, 159, 172, 200 to 222, 253, 256, 320, 400, 401, 405, 419, 420, 455 to 457, 460, 462, 500 to 513, 550 to 559; Table 8.4a rows A1 to A12).
- Companion files: `chip-format-v1.md` (the chip record), `o6-flipper-reuse-options.md` (input to O-6), `third-party.md` (licence log). Code: `firmware/mcu/lib/chipfmt/` (spike, tests pass).
- Inputs read for this revision: REV-002 F38, F41, F43, F44; `docs/hardware/part-selection-t1.md` (ADR-T1-01: **T1 MCU is the radio-free STM32U585ZIT6**, proposed by electrical-lead), `docs/hardware/power-architecture.md`, `docs/hardware/block-diagram.md`, `docs/security/tool-specs.md`, `docs/security/threat-model.md`, `docs/navi/t1-scripted-navi.md` section 12 (D1 to D11).
- Labels: **ASSUMPTION** marks anything not read from a source opened for this task. Section 14 lists them all.
- **Revision 2 (REV-003 fix round, 2026-12-02), firmware share of R3-F02, F04, F07, F13.** New or rewritten: 3.1 (three modules), 6.4 (reason codes), 7.1 and 7.2 (pointers), **7.3** (interlock states and the shielded-enclosure test), **7.4** (RF arbiter with the IR emitter, and sustained-load rules firmware can enforce), **12.2 to 12.8** (charger guard, discharge over-temperature guard, standby sampling budget, boot and recovery, fault injection, residual risk, ADR wording), 13, 14, 15 and Appendix B. Nothing in `firmware/mcu/` changed, so `test-host.sh` was not re-run. The power-engineer is editing `docs/hardware/power-*.md` in parallel; when this was written those files still carried their 2026-12-02 01:5x text, so this revision aligns to that text and lists every difference in 14.1 items 13 to 22. Re-check after their edit lands.
- BQ25896 facts used in 12.2 to 12.4 were read from an extract of SLUSC76C (https://www.ti.com/lit/gpn/BQ25896, fetched through a summariser, not page by page): Tables 6, 8, 9, 10, 13, 15, 17, 20, 22, 26 and sections 9.2.8, 9.3.1. The TPS2553 facts in 7.4 come from https://www.ti.com/lit/pdf/slvs841 (Table 5-1, sections 6.5, 8.3.3), same method.

## 1. Summary of decisions

| # | Decision | Why in one line |
|---|---|---|
| 1 | **Target the STM32U585 (Cortex-M33, TrustZone) and keep every module portable.** Chip-specific code stays in `drivers/` and `boards/`; logic modules build on a host. A Cortex-M4/M7 with MPU is the fallback (section 5.4). | TrustZone gives a hardware split between the enforcement code and everything else; it was the missing piece for REQ-419 |
| 2 | **Two worlds.** Secure world: a small bare-metal, event-driven "enforcement core" that owns every emitter, the confirm button, the display's top layers, keys, flash and the update path. Non-secure world: an RTOS (proposed: Zephyr) with the UI, apps, the Navi companion and USB/storage glue. | The security claim then rests on a small, host-testable code base, not on the RTOS and app code (REQ-419, 463) |
| 3 | Every tool action goes through **one MCU function**, `policy_execute()`, with a structured action descriptor. The MCU writes the confirm prompt from that descriptor, freezes it, and runs exactly it. Initiator is set by the entry point, never by the caller. | Table 8.4a becomes data plus one code path; each cell is one test (REQ-172) |
| 4 | **Default-deny TX table** is signed data, anti-rollback counted, read by the enforcement core; the radio driver cannot be told a frequency or a power register value by any caller. | REQ-400(a), 051, 084; threat FW-2, FW-3 |
| 5 | **Update path:** bootloader (secure, immutable, hidden after boot) verifies every image and the TX table. Two slots of 864 KB (primary and staging) in internal flash. Linux and USB hosts only deliver bytes. Recovery image on the same chip; ROM bootloader and SWD stay as owner paths. | REQ-419(e), 455, 500 to 502, 512; F38 |
| 6 | **No full framebuffer is required** (the U585 has the RAM for one, section 9.2, but strips cost less and the MCU-owned layers must composite last). | Navi spec D2 |
| 7 | One RTOS-independent logic layer in C11, built and tested on a host with sanitizers; bring-up programs print PASS or FAIL (REQ-554). | Charter; REQ-507 |

Open items for others are in section 13 (DECISIONS NEEDED).

## 2. The part this is written for, and what is verified

ADR-T1-01 (electrical-lead, status proposed) replaces the STM32WB55RGV6 with the STM32U585ZIT6 because the WB55's on-chip 2.4 GHz radio is an uncertified transmitter (REV-002 F48) and WB55 stock is 0. My architecture assumes that choice. If it is rejected, section 5.4 and Appendix C say what changes.

| Fact | Source (opened 2026-12-02) |
|---|---|
| Cortex-M33 up to 160 MHz with FPU, TrustZone, MPU, DSP | https://www.st.com/en/microcontrollers-microprocessors/stm32u585vi.html |
| 2 MB flash with ECC in 2 banks with read-while-write; 786 KB SRAM (722 KB with ECC on); 512-byte OTP | same page |
| Secure boot through a unique boot entry and a secure hide-protection area (HDP); secure firmware install (SFI) with root secure services; TF-M; hardware unique key (HUK); two AES, PKA, HASH, TRNG; active tamper; password-protected debug unlock | same page |
| One USB OTG full-speed port; two SDMMC; two watchdogs | same page |
| Stop 2 with 16 KB retained 4.0 uA, with full SRAM 8.95 uA; Stop 3 1.9 / 4.3 uA; Shutdown 160 nA; Run 19.5 uA/MHz at 3.3 V | same page (Table 55 p176 of the datasheet per part-selection-t1.md) |
| T1 buses: SPI1 display, SPI2 shared by Sub-GHz and NFC, SDMMC1 4-bit microSD, I2C1 private power bus (charger 0x6B, gauge 0x36), I2C4 chip-slot bus, TIM-based IR, 1-Wire, USB to the MCU only | `docs/hardware/block-diagram.md` |
| Charger BQ25896 with hardware-only charge cut-off, ship mode by BATFET, QON wake; MCU reads the thermistor percentage over I2C for the discharge cut-off | `docs/hardware/power-architecture.md` sections 5, 7, 13 |

Not opened, so ASSUMPTION: the STM32U5 reference manual (RM0456), AN2606 (ROM bootloader), AN5156 (security), flash page size (part-selection assumes 8 KB), option-byte names (TZEN, SWAP_BANK, RDP levels, BOR), GTZC/TZSC peripheral securing, and the cost of software Ed25519 on this core.

## 3. Layers and modules

```mermaid
flowchart TB
  subgraph NS["Non-secure world (RTOS, proposed Zephyr)"]
    APPS["Apps: tools, games, Navi companion player<br/>(unprivileged, MPU-confined; signed first-party or restricted)"]
    UI["ui_toolkit, input_router, usb_glue, fs (microSD), link_endpoint, bring-up shell"]
    APPAPI["Stable app API (versioned syscalls, REQ-504)"]
  end
  subgraph S["Secure world: enforcement core (bare metal, event driven)"]
    NSC["NSC veneers: the only way in<br/>initiator is set here"]
    POL["policy: Table 8.4a matrix, action descriptor, prompt builder, frozen params"]
    GATE["gate_svc: confirm button state machine, prompt timer, tokens"]
    RAD["radio_svc: txtable, region lock, provenance and view-only, duty, indicator, lab mode"]
    CHIP["chip_svc: NFC chip detect, chipfmt, routine runner"]
    KEY["keystore + storage_crypto: chip-signing key, item MAC key, record store key"]
    UPD["update_svc + boot stage: verify, install, anti-rollback"]
    LOG["log_svc: hash-chained append-only log"]
    SAFE["safety: watchdog supervisor, brown-out, power sequencing, charger watchdog"]
    DISP["display compositor: MCU-owned top layers"]
  end
  subgraph HW["Hardware"]
    EM["Sub-GHz, NFC, 125 kHz, IR, iButton, header power"]
    BTN["Confirm button"]
    LCD["Display SPI1"]
    FL["Flash, backup regs"]
    PW["Charger, gauge, rails"]
  end
  APPS --> APPAPI --> NSC
  UI --> NSC
  NSC --> POL --> GATE
  POL --> RAD --> EM
  POL --> CHIP
  CHIP --> POL
  POL --> LOG
  KEY --> RAD
  UPD --> FL
  SAFE --> PW
  BTN --> GATE
  DISP --> LCD
  UI -. "strips" .-> DISP
```

Rules:

1. **Every emitter and the confirm button belong to the secure world.** Peripherals (SPI2 for the Sub-GHz and NFC chips, the IR timer, the 125 kHz drive and capture timers, the iButton line, the header power switches, the confirm GPIO, SPI1 for the display, I2C1 and I2C4, the flash controller) are assigned secure in the TrustZone controller (ASSUMPTION: GTZC/TZSC). A non-secure bug cannot touch them, because the hardware faults the access.
2. **The non-secure world gets services, not drivers.** The app API is a list of calls such as `tool_ir_send(item_id)`, `tool_nfc_read()`, `gpio_set(pin, level)`. The call crosses a non-secure-callable veneer. The veneer stamps the initiator and passes a typed descriptor to `policy_execute()`.
3. **No free-form arguments name a frequency, power register, file path or command** (tool-specs section 6.3 rule 1). Items are named by an ID that the enforcement core resolves against its own stored item list.
4. **Logic modules are pure C and RTOS-free** (`policy`, `txtable`, `provenance`, `gate_fsm`, `chipfmt`, `routine`, `linkframe`, `hashlog`, `power_fsm`). They build with `cc` on a host and run in the unit-test script. Drivers sit behind small interfaces (`spi_xfer`, `gpio`, `timer_capture`) so the same logic runs on target.
5. **The OS abstraction (`osal`) is thin:** thread, queue, mutex, timer, time. It exists so the non-secure world is not welded to one RTOS.

### 3.1 Module list

| Module | World | Role | Main requirements | Host-testable |
|---|---|---|---|---|
| `boot` (stage 0) | secure, immutable | Verify and start the secure image; hidden after boot (HDP) | 455, 456, 502, 512 | partly |
| `recovery` | secure | Button-entered; verify and install an image from USB or microSD; show status | 501, 512 | logic only |
| `policy` | secure | Table 8.4a as a const matrix; descriptor validation; initiator tags; refusal reason codes | 172, 205, 210, 402, 419 | yes |
| `gate_svc` / `gate_fsm` | secure | Confirm button rules, prompt lifecycle, single-use tokens | 159, 172, 252 | yes |
| `txtable` | secure | Signed default-deny table; lookup by band and channel; power and duty limits | 400, 417 | yes |
| `provenance` | secure | Item origin MAC; own-capture, owner-signed, imported, unknown; view-only rule | 051, 082, 084 | yes |
| `radio_svc` | secure | Sub-GHz, NFC reader, 125 kHz, IR, iButton access behind policy; indicator set and readback; lab mode | 256, 400, 417, 420 | logic only |
| `chip_svc` | secure | Detect, read, parse (`chipfmt`), verify, features, routine runner | 200 to 222 | yes |
| `keystore` | secure | Chip-signing key, item MAC key, storage key, firmware verification keys, counters | 207, 455, 460, 465 | partly |
| `storage_crypto` | secure | Encrypted containers for captures, secrets, Navi record (Table 8.10a) | 451 | yes |
| `log_svc` / `hashlog` | secure | Append-only, hash-chained log of gated actions and refusals; export | 051, 163, 557; threat R-1 | yes |
| `safety` | secure | Watchdog supervisor, reset cause, brown-out safe state, flash write guard, charger watchdog | 320, 506 | partly |
| `power_svc` / `power_fsm` | secure | States, wake sources, ship mode, low-battery thresholds | 305 to 308 | yes |
| `charger_guard` | secure; linked into boot stage, recovery and the secure image | The only code that writes the charger (0x6B). Allow-list, invariants, read-back after every write, periodic and event-driven verify (12.2) | 314, 320 | yes (fake I2C model) |
| `thermal_guard` | secure; same three images | Cell thermistor sampling through the charger ADC, thresholds as data, confirm, emitters off, ship mode (12.3 to 12.5) | 315, 316 | yes |
| `emitter_arb` / `load_budget` | secure | One emitter at a time (NFC field, 125 kHz field, Sub-GHz TX, IR TX); worst-case rail sums computed from switch states; shedding; time limits (7.4) | 321 | yes |
| `interlock` | secure | Reads the antenna-path sense and the fixture sense, returns one of three states (7.3) | 417, 420 | yes |
| `display_comp` | secure | Receives strips from the UI, draws MCU-owned layers last (prompt, tool-activity marker, recovery, mic marker) | 159, 256 | logic only |
| `link_svc` | secure endpoint, NS transport | REQ-505 protocol; sessions and credentials; no confirm message exists | 081, 505, 513, 514 | yes |
| `usb_glue` | non-secure | USB device classes; mode picker (charging only until chosen, REQ-459) | 112, 459, 500 | no |
| `fs` | non-secure | FAT on microSD for plain classes; encrypted blobs via `storage_crypto` | 080 | no |
| `ui_toolkit`, `apps`, `companion` | non-secure | Screens, tools as apps, the scripted Navi companion | 250 to 265, 504 | mostly |
| `bringup/*` | either | One program per subsystem, prints PASS or FAIL over the debug UART | 554 | n/a |

## 4. RTOS or framework choice

### 4.1 Comparison

Facts marked (V) were read from a source opened for this task; the rest are ASSUMPTION from memory and are re-checked in the Phase 3 spike (section 4.3).

| Option | Licence | Fit for the non-secure world | Fit for the secure world | Portability across Cortex-M | Cost and risk |
|---|---|---|---|---|---|
| **Zephyr** | Apache-2.0 (ASSUMPTION) | Drivers for UART, SPI, I2C, USB, watchdog, flash, RTC, PWM, ADC and DMA exist for STM32 (V for WB55: https://docs.zephyrproject.org/latest/boards/st/nucleo_wb55rg/doc/nucleo_wb55rg.html; STM32U5 board support is an ASSUMPTION); MCUboot, LittleFS/FAT, USB device stack, a host simulator target (ASSUMPTION) | Possible with TF-M, but our secure services are custom: the TF-M partition model is heavier than we need (ASSUMPTION) | Best: boards and device tree across many SoCs | Steepest learning curve (device tree, Kconfig, west); pinning needs a west manifest and SDK version |
| **FreeRTOS kernel** | MIT: "The FreeRTOS kernel is released under the MIT open source license" (V, search result title, googlesource licence file) | Kernel only: drivers, USB, FS, bootloader are ours or vendor HAL | Fine as a small scheduler | Good (ports per core, including M33 with TrustZone support, ASSUMPTION) | Most work for us; most freedom; Flipper uses it (ASSUMPTION, section 3 of `o6-flipper-reuse-options.md`) |
| **Eclipse ThreadX** | MIT (ASSUMPTION) | Kernel plus optional middleware (USBX, FileX, GUIX) | Possible | Good | Less community reuse in this project; ST middleware tie-in (ASSUMPTION) |
| **Bare metal, run-to-completion** | n/a | Poor for UI, USB, FAT together | **Good**: smallest code base, deterministic, easiest to review and host-test | Best (no OS) | Hand-written scheduler; fine for a state-machine core, poor for application code |
| Rust (Embassy, RTIC) | MIT or Apache-2.0 (ASSUMPTION) | Memory safe; async | Good | Good | Team has no Rust bench experience (ASSUMPTION); drivers for ST25R3916 and CC1101 would be new |

### 4.2 Proposed choice

- **Secure world: bare-metal, event-driven C11.** It handles interrupts and calls from the non-secure world, runs short handlers to completion and uses hardware timers for deadlines. Reason: this is the code that carries the legal and safety claim, so it should be the smallest, easiest to read, and fully testable on a host.
- **Non-secure world: Zephyr**, behind `osal`. Reason: it removes the most work (USB, FAT, MCUboot-style tooling, device tree for a later MCU change) and runs the UI and apps that do not carry the claim.
- **Fallback:** FreeRTOS in the non-secure world, if the Phase 3 spike finds the Zephyr non-secure build with our own secure image awkward.

Hard-to-reverse, so it goes to an ADR (Appendix A.1).

### 4.3 Spike that decides it (Phase 3, before EVT)

On a U5 dev kit (a NUCLEO-U575ZI-Q or B-U585I-IOT02A is the usual choice; availability and price unchecked, and nothing is bought without Matthew's approval): (1) a secure image that owns one GPIO and one SPI and exposes one veneer; (2) a non-secure Zephyr image that calls it and that faults when it touches the secured peripherals; (3) USB CDC plus a FAT card in the non-secure image; (4) flash write from the secure image to the staging slot while the non-secure image runs. Pass means all four run and the secured peripherals fault from the non-secure side. If (1) or (2) fails with Zephyr, use FreeRTOS in the non-secure world and report back.

### 4.4 Toolchain pinning (REQ-507)

Host: `cc` (gcc 13.3.0 recorded by `test-host.sh`; clang 18.1.3 also builds clean with `-Wconversion -Werror`). Target: compiler and SDK versions get pinned (version string in the repo, one command to build) when the spike picks them. ASSUMPTION until then; nothing is pinned for the target today.

## 5. The enforcement boundary (REQ-419, F38)

### 5.1 What lives where

| Item | Placed in | Not reachable from |
|---|---|---|
| Sub-GHz, NFC reader, 125 kHz, IR, iButton drivers and their peripherals | secure | apps, UI, Linux, USB host |
| Header power switches (3.3 V, 5 V), SPI flash tool on the header | secure (switch) | apps directly; apps ask `gpio_power()` which is gated (tool-specs D-E) |
| Confirm button GPIO | secure, single input | every other initiator (REQ-419(b)) |
| Display top layers (prompt, tool-activity marker, recovery screens) | secure compositor draws last | apps and Linux (they send strips; they cannot cover the layers) |
| TX table, region, policy-accepted flag, chip-signing key, item MAC key, verification keys, counters | secure flash and registers | non-secure reads and writes (hardware fault) |
| Flash controller | secure | non-secure; the update path runs in the secure world |
| Option bytes, debug unlock | secure, owner action A9 only | everything else |

### 5.2 One path for every action

```
caller (NS app, UI, link, USB, chip routine)
   -> veneer sets  initiator = {UI, APP, LINK, USB, CHIP}
   -> policy_execute(descriptor)
        1. validate descriptor (enums, item exists, label present)         -> reason code or continue
        2. matrix[action][initiator]: Free | Gate | Barred                  -> Barred: refuse + log
        3. pre-conditions: region set, policy accepted (REQ-401), PIN state
        4. provenance and class (REQ-051, 084): own-capture or owner-signed AND class FIXED
        5. txtable: channel allowed, OTA status vs interlock state (7.3), power, duty (REQ-400, 417)
           then emitter_arb acquire and load_budget (7.4)                   -> EMITTER_BUSY / LOAD_BUDGET / BATT_TEMP
        6. build prompt from the descriptor, freeze it, hash it            -> Gate: wait for confirm
        7. tool-activity indicator on: set SW_TX_FLAG, read back the indicator line, abort if not lit
        8. perform exactly the frozen action; stop on Back
        9. append to hash-chained log; return result and reason code
```

- **Initiators.** The matrix columns are UI, Navi, Chip, App, Linux, USB host. For actions the MCU performs, Navi and Linux have identical cells in every row, so the MCU knows five classes: `UI`, `APP`, `LINK` (Linux or the tethered kit, Navi or script), `USB`, `CHIP`. The `LINK` request carries an untrusted label (`navi` or `script`) that goes in the prompt and the log, not into the decision. This resolves Navi spec D5's "Navi initiator credential" as follows: the link session is authenticated (section 8.3), the label says who claims to be asking, and the cell is the same.
- **`UI` versus `APP`.** A tool screen that a signed first-party tool app draws, reacting to a physical key event delivered to it, counts as `UI`. The veneer accepts that claim only when the key event handle given to the app by the input router is still valid (it expires when the handler returns, or after 250 ms [A]) and the app holds the declared `tool.direct` permission (REQ-463 proposal). Everything else is `APP`. This matters only for Table 8.4a row A1 (IR: Free from UI, Gate from App) and rows A6, A7, A9. ASSUMPTION: needs security-engineer's review (WP-011).
- **Gaps in Table 8.4a that this design needs closed.** (a) Header power outputs and SPI flash write or erase: security-engineer proposes a new row (tool-specs D-E, "A12" there; the requirements document now uses A12 for "turn cloud mode off", so the number clashes: chief-architect to renumber). I implement them as Gate for every initiator except UI. (b) `OP_GPIO_POWER` in a chip routine takes the same cell. (c) Stuck or held confirm line (G-5) is section 6.

### 5.3 Table 8.4a mapping

`policy.c` holds `static const uint8_t matrix[ACTION__COUNT][INIT__COUNT]`. The values below are the baseline v1.0.1 table with the extra rows marked. Each cell is one host test (WP-012 supplies the expected values; this is the implementation shape).

| Row | Action | UI | APP | LINK | USB | CHIP | Notes |
|---|---|---|---|---|---|---|---|
| A1 | IR transmit | Free | Gate | Gate | Gate | Gate | LINK covers Navi and Linux |
| A2 | Sub-GHz transmit, fixed-code replay | Gate | Gate | Gate | Gate | Gate | plus steps 4 and 5; Barred if any check fails |
| A3 | NFC, 125 kHz, iButton emulate | Gate | Gate | Gate | Gate | Gate | only labelled, own-capture or owner-signed items (tool-specs C-6) |
| A4 | Write NFC, 125 kHz, iButton | Gate | Gate | Gate | Gate | Gate | includes making chips |
| A5 | Run BadUSB | Gate | Gate | Gate | Gate | Gate | stop within 100 ms of Back (REQ-076) |
| A6 | Network settings (T2, T3) | Free | Gate | Free (Linux-owned) | as LINK | Gate | MCU only gate-prompts when Linux asks it to |
| A7 | Send data off the device | Free | Gate | Gate; Free for cloud while cloud mode is on | Free once a USB mode is picked | Gate | |
| A8 | Lab test mode | Gate plus owner action | Barred | Barred | Barred | Barred | no veneer, link message, USB command or opcode exists for it (section 7) |
| A9 | Security setting (region, keys, cloud on, debug unlock, PIN) | Gate | Barred | Barred | Barred | Barred | settings UI only |
| A10 | Barred feature, view-only retransmit, payment card emulation, TX or reader field outside the table | Barred | Barred | Barred | Barred | Barred | |
| A11 | Turn on raw, packet capture or monitor mode | Free | Gate | Gate for MCU-domain raw capture | Barred | Gate | v1.0.1 |
| A12 | Turn cloud mode off | Free | Barred | Free for the Navi, Barred for other LINK | Barred | Barred | v1.0.1 (the Navi cell is Free) |
| (new, security-engineer) | Header power outputs on; SPI flash write or erase | Free | Gate | Gate | Gate | Gate | not yet in the table |

The row for A12 in the table says "Free" for the Navi initiator but "Barred" for Linux: the MCU cannot tell a Navi from a script (the label is untrusted), so the first implementation treats `LINK` as Free for "cloud off" only. That is a safe direction (turning a feature off). Noted for the matrix review.

### 5.4 If the MCU has no TrustZone

On a Cortex-M4 or M7 (for example the STM32WB55 fallback) the split becomes an MPU split: a privileged enforcement kernel owns the peripherals and the flash; applications run unprivileged with the MPU denying peripheral and enforcement-memory access; the veneers become supervisor calls. The module list does not change. The claim is weaker, because privileged code and the RTOS share one world, so more code is in the trusted base. If ADR-T1-01 is rejected this is the design, and the Appendix C risks apply.

### 5.5 Update and recovery paths respect the boundary (F38)

1. **Who verifies.** The secure-world bootloader and `update_svc` verify every MCU image and the TX table (REQ-419(e), 455). Linux and USB hosts supply bytes into the staging slot through a data-only channel (section 10). They cannot call the verifier with a "trust me" flag; the verifier has no such parameter.
2. **Who writes flash.** Only the secure world (flash controller secured). Non-secure code cannot write the primary slot, the data area or the option bytes.
3. **Strap and reset lines.** On T1 BOOT0 (if present on the package), NRST and SWD are on the board for the owner. On T2 and T3 they must not be drivable from the Linux domain: a DECISION for electrical-lead (section 13).
4. **No soft reboot into the ROM bootloader.** Firmware never calls a "jump to system memory" routine. The button-entered recovery of REQ-501 is our own secure image, which verifies.
5. **Physical owner paths** (ROM bootloader, SWD, with debug unlocked) can load unsigned code. They need physical access and an owner action, so they sit outside the claim (REQ-419(e), threat RU-10). With readout protection above level 0 and secure boot configured, loading unsigned firmware first needs a regression that erases flash and keys (training deck for the WB family shows this; the U5 behaviour is an ASSUMPTION, section 14). The unit then has no TX table or enforcement code until reprogrammed.
6. **Test.** NT-100 and NT-101 style: from root on Linux and from a USB host, send an unsigned image and a modified TX table: both must be refused (REQ-419 verification). A host-side test of the verifier covers the parsing, and a bench test covers the path.

## 6. Confirm gate

### 6.1 Rules (requirements, security-engineer G-2, G-5, threat GT-1 to GT-7)

- The button has one connection, to a secure-world input. Software, voice, chips, USB and Linux cannot satisfy it (REQ-159, 419(b)).
- **The MCU writes the prompt.** It builds the text from the descriptor: tool, target (item name and ID), band or interface, payload summary, count or duration, initiator and its label, origin of the saved item, the tainted flag, and a labelled area for outside text (tool-specs C-2, C-3). This matches the Navi spec's D4 ("the MCU renders the confirm prompt from the structured action").
- **The parameters are frozen** when the prompt appears. The prompt hash is stored. The action that runs is the frozen one. Any change means a new prompt.
- **One press covers one action.** A chip routine pauses at every gated step and shows that step (REQ-214).
- **One prompt at a time.** A second request while a prompt is open is refused with `BUSY`. It does not replace the prompt on screen.
- **Rate limit on prompts** [A: 6 per minute, then a 30 s cool-down shown on screen] and logged repeated refusals (GT-3).
- **Gate line rules (G-5, GT-5).** A press counts only as press then release inside the prompt window; minimum press length 30 ms [A] and a debounce; a line that is already active at power-up or when the prompt opens is ignored until it has been released; if the line stays active for more than 5 s [A] the gate is disabled and an on-screen fault is shown (fail closed). Presses in the first 400 ms [A] after a prompt appears are ignored (pocket presses, REQ-252).
- The prompt cancels after 15 s without a press, on Back, on the tether dropping if the action was `LINK`, and on a power-state change.

### 6.2 State machine

```mermaid
stateDiagram-v2
  [*] --> IDLE
  IDLE --> POLICY: request (initiator stamped)
  POLICY --> IDLE: Barred or pre-condition failed (refuse, log, reason code)
  POLICY --> RUN: Free
  POLICY --> BUSYREFUSE: prompt already open
  BUSYREFUSE --> IDLE
  POLICY --> ARMING: Gate (descriptor frozen, prompt drawn by MCU)
  ARMING --> WAIT_PRESS: arming delay done (400 ms), line released
  WAIT_PRESS --> CANCELLED: Back pressed
  WAIT_PRESS --> TIMEOUT: 15 s without a press
  WAIT_PRESS --> CANCELLED: link lost (LINK) or power state change
  WAIT_PRESS --> FAULT: line stuck for more than 5 s
  WAIT_PRESS --> RUN: press then release, length at least 30 ms
  RUN --> DONE: action finished (indicator on throughout, Back stops it)
  RUN --> DONE: stopped by Back within 100 ms (BadUSB, replays)
  CANCELLED --> IDLE
  TIMEOUT --> IDLE
  FAULT --> IDLE: line released (gate stays disabled until a power cycle)
  DONE --> IDLE: log appended, result and reason sent to the caller
```

### 6.3 Tokens and dry run

- Internally the gate returns a single-use token bound to the prompt hash, the action and the initiator. `radio_svc` consumes it. A token cannot be replayed and expires with the prompt.
- **Dry-run call (Navi spec D5).** `plan(descriptor)` runs steps 1 to 5 and returns `Free`, `Gate` or `Barred`, the reason code, and the frozen prompt fields, without drawing anything, without transmitting and without logging a gate event. It lets the Navi say exactly why something is refused or what Matthew will see. A dry run never grants a token. Rate-limited.

### 6.4 Reason codes (Navi spec D4)

One byte, shared by the link, the event bus and the logs. Companion lines in the Navi spec map one to one.

| Code | Meaning | Companion line group |
|---|---|---|
| `OK` | accepted | TOOL_OK |
| `BARRED_INITIATOR` | matrix says Barred for this initiator | REFUSE_* |
| `LIMIT_CHANNEL`, `LIMIT_POWER`, `LIMIT_DUTY` | outside the TX table | REFUSE_LIMIT |
| `OTA_OFF` | table's over-the-air status is barred or conducted-only | REFUSE_OTA_OFF |
| `VIEWONLY_ROLLING`, `_ENCRYPTED`, `_UNCLASSIFIED`, `_IMPORTED`, `_UNKNOWN` | REQ-084 and origin rule | REFUSE_VIEWONLY_* |
| `PAYMENT_CARD` | REQ-403 | PAYMENT |
| `REGION_UNSET`, `POLICY_NOT_ACCEPTED` | first-run not done (REQ-401) | none yet: add a line |
| `NO_LABEL` | saved item has no ownership label (tool-specs C-6) | none yet |
| `BUSY`, `RATE_LIMIT`, `CANCELLED`, `TIMEOUT`, `GATE_FAULT` | prompt lifecycle | GATE_CANCEL, GATE_TIMEOUT |
| `EMITTER_BUSY` (another emitter holds the arbiter), `LOAD_BUDGET` (worst-case rail sum would exceed the limit, 7.4) | REQ-321 | none yet: add a line |
| `INTERLOCK` (the TX row needs a test load or the shielded fixture and the sense does not say so, 7.3) | REQ-417, 420 | none yet |
| `BATT_TEMP` (cell thermistor out of range or unreadable, 12.3), `CHG_FAULT` (charger invariants cannot be held, 12.2) | REQ-314, 315 | none yet |
| `CHIP_UNKNOWN`, `CHIP_UNSIGNED`, `CHIP_BADSIG`, `CHIP_UNKNOWN_KEY`, `CHIP_NEEDS_CAP` (with capability and tier IDs), `CHIP_FORBIDDEN` | chip validation (section 9.3) | CHIP_* |

## 7. Default-deny TX limits and the lab test mode

### 7.1 Enforcement concept (REQ-400(a), 417, F36, F43)

- **The table is data** with one row per band or channel per region: band, region, channel list or range, maximum power, duty cycle, legal basis, OTA status (barred, conducted-only, permitted), protocol class, and whether reader-field operation is listed (F36(a)). compliance-engineer authors the rows (WP-014 part 2); I define the container: a signed blob with a format version, a region ID, a **serial number** (anti-rollback, G-4), and a signature by a firmware verification key. The container format is a Phase 3 deliverable once the row columns are fixed.
- **Absent or invalid means empty.** A missing, unsigned, rolled-back or corrupt table loads as zero rows, so everything that emits is denied. Receive tuning is not covered and stays free, under REQ-418.
- **No caller supplies a frequency, power register or duty.** The action descriptor names an item and a channel index into the stored item, which the enforcement core resolves. `radio_svc` programs the radio chip from the table row. The driver clamps again at the register level as a second check. Power and duty are accounted in secure memory (a token bucket per band).
- **Over-the-air status.** Four values: `barred`, `conducted-only`, `shielded-ok` (new in revision 2, R3-F13) and `permitted`. `conducted-only` rows are usable only when the interlock reads `IL_TESTLOAD`; `shielded-ok` rows only when it reads `IL_TESTLOAD` or `IL_SHIELD` (section 7.3); with no interlock they behave as `barred`. `permitted` needs the recorded legal basis (REQ-417), which compliance-engineer sets by publishing a new signed table. NFC and 125 kHz reader fields are rows too: with no row, chip reading is denied (F36(d), F47). This means an uncertified Proto-A reader cannot read chips over the air until the table says so, which is the intended REQ-417 behaviour.
- **Region lock.** One region (Canada). Region and the lawful-use acceptance flag live in secure storage. Changing them is A9 plus an owner action, logged (REQ-400).
- **Provenance.** `provenance` holds a MAC key (hardware-unique-key derived). Each saved item stores origin and a MAC over item content and origin (tool-specs section 1.1, classification file section 5). Replay and emulation check the MAC and the origin; the class is re-derived at transmit time by the MCU, not read from the item.
- **IR and iButton** are outside the table (REQ-400(c)) but are inside the matrix, the indicator and the log.
- **Bands the MCU does not have.** U585 has no radio. A build with a radio-bearing MCU must add a table row for it or keep it disabled (F48).

### 7.2 Lab test mode (REQ-420, D5, F43)

- State `LAB` in `radio_svc`, entered only from the settings UI by A8: owner action (a 3-second hold [A] on a screen that names the mode and its conducted-only rule), then the confirm gate, then (if enabled by Matthew) a key chip in the slot (REQ-216).
- Entry refuses unless the **conducted-path interlock** reads `IL_TESTLOAD` (below, and 7.3: `IL_SHIELD` does not enter `LAB`). A banner and the tool-activity indicator stay on while it runs; the display layer is MCU-owned.
- Times out after 10 minutes [A], on Back, on any fault and on a power-state change. Every start and stop is logged with a reason.
- **There is no veneer, link message, USB command, chip opcode or app call that reaches `LAB`.** It is structural: the code path is not exported. A test enumerates the exported veneers and the link message table and fails if any name or route leads to it.
- **Hardware interlock (new proposal, security-engineer X-2).** An RF switch or jumper that disconnects the antenna path and connects the test port, sensed by an MCU input. Without it "conducted only" is procedure, which the Radiocommunication Act's jammer definition (s.4(4), per the requirements note) makes risky for an uncertified device. DECISION for rf-engineer and electrical-lead (section 13).
- Built-in self-test of radios (REQ-555) is receive-only or conducted and never uses `LAB` (X-3, G-12).

### 7.3 Interlock states and the shielded-enclosure test (R3-F13)

**Problem (REV-003).** ADR-0014 decision 3 lets the MCU tell an antenna from a test load. A dummy load stands in for a Sub-GHz antenna or a coil, so conducted-only rows work with a dummy. A real tag read needs the real coil, and if compliance-engineer rules that a read inside a shielded enclosure is acceptable (rf-plan D-RF8, WP-014 part 2, FU-03 and FU-05), firmware had no state to allow it.

**Interlock states.** `interlock_state()` returns exactly one value and defaults to the most restrictive on any unknown or inconsistent reading.

| State | Meaning | What the sense must show |
|---|---|---|
| `IL_ANTENNA` | antenna or coil connected, open air | default |
| `IL_TESTLOAD` | antenna path replaced by a dummy load or test port (ADR-0014) | as chosen by rf-engineer and electrical-lead (sense contact, identity pin or DC detect) |
| `IL_SHIELD` | real coil fitted, device inside the shielded test enclosure | **fixture-tied:** a fixture plug on the device that closes a sense loop and carries a fixture identity record signed with the owner key (Ed25519, verified by the secure world). Candidate bus for the record: the header 1-Wire line (ASSUMPTION: electrical-lead confirms a secure-world pin exists on the EVT board). A bare magnet, jumper or loop alone must not produce `IL_SHIELD` |

**TX-table rows.** The table gains one field per row, `ota`, with the four values in 7.1. compliance-engineer sets `shielded-ok` by publishing a signed table, only for the rows its written ruling covers. The row schema validator accepts `shielded-ok` only for reader-field protocol classes (NFC and 125 kHz): those are the rows that cannot use a dummy load when a real tag is read. Sub-GHz rows keep `conducted-only` and use `IL_TESTLOAD`, which D-RF8 already covers. **With no ruling, no row says `shielded-ok`, and `IL_SHIELD` changes nothing**: the support ships dormant, so a ruling needs a table update and no firmware build.

| Row `ota` \ interlock | `IL_ANTENNA` | `IL_TESTLOAD` | `IL_SHIELD` |
|---|---|---|---|
| `barred` | refuse | refuse | refuse |
| `conducted-only` | refuse (`INTERLOCK`) | allow | refuse |
| `shielded-ok` | refuse (`INTERLOCK`) | allow | allow, with the rules below |
| `permitted` | allow | allow | allow |

**Rules while `IL_SHIELD` is the reason a field is allowed.**
1. **Armed by the owner.** Settings UI, A9-class action: a 3 s hold [A] on a screen that names the mode, then the confirm gate. Armed state ends at fixture removal, after 30 minutes [A], on any fault and on a power-state change. No veneer, link message, USB command, chip opcode or app call arms it (the same enumeration test as for `LAB`, 7.2). This is not `LAB`: `LAB` (A8) still needs `IL_TESTLOAD`.
2. **The sense is polled every 10 ms [A] while a field is on.** If it leaves `IL_SHIELD` the field is switched off within 50 ms [A], the action ends with `INTERLOCK` and the event is logged.
3. A banner ("SHIELDED TEST") and the tool-activity indicator stay on, drawn by the MCU-owned layer (REQ-256). Every field start and stop is logged with the interlock state.
4. The normal tool path is used (matrix, gate, arbiter, load budget), so REQ-200 to 202, 206, 214 and 215 are exercised as a user would, with the real coil.
5. Matrix change for chief-architect: Table 8.4a needs either a new row ("arm shielded test") or A8 widened. I implemented it as a separate A9-class owner action. DECISION 14.1 item 21.

**Tests (to write, host-side).** The 4 x 3 table above, one case per cell; sense chatter and dropout mid-field; a forged fixture record (wrong key, replayed record, truncated record) gives `IL_ANTENNA`; the armed state cannot be reached from any exported entry point; a table with `shielded-ok` on a Sub-GHz row is rejected as corrupt. Bench (test-engineer): pull the fixture plug during a tag read, field off within 50 ms on the scope.

### 7.4 RF arbiter including the IR emitter, and sustained-load rules (REQ-321, R3-F04)

**What was wrong.** The arbiter covered NFC, 125 kHz and Sub-GHz TX but not IR TX, and the sustained-load rules (5V0 at most 300 mA, 3V3 at most 600 mA) were written as limits firmware cannot enforce, because firmware cannot cap what an accessory draws.

**Emitter set.** `E = {NFC field, 125 kHz field, Sub-GHz TX, IR TX}`. At most one holds the arbiter at a time. This is a change from rf-plan 10.1, which allowed IR with the NFC and 125 kHz fields. IR with either field needs a power reason to be excluded: with IR at 100 mA and the worst header trips (217 and 268 mA) the corner with the 20% margin is 2,074 mA at a loaded 3.0 V and 1,944 mA at 3.2 V; with IR at 150 mA and the NFC field 2,149 and 2,014 mA (REV-003 R3-F04, reproduced here with the review's method and the same inputs). Pairwise exclusion removes those combinations.

| Emitter | Held for | Per-start time limit [A] | Notes |
|---|---|---|---|
| NFC field | one tool action or routine step | 60 s | field level capped by the TX-table row; also barred against Sub-GHz RX by default (rf-plan 10.1, 10.2) |
| 125 kHz field | same | 30 s | EM4095 on its own switch |
| Sub-GHz TX | one transmission | row duty limit | |
| IR TX | one command or burst train | 10 s | outside the TX table (REQ-400(c)), inside the arbiter, matrix, indicator and log |

Rules: acquire is one non-blocking call in `policy_execute()` between step 5 and step 7 (5.2); it returns `EMITTER_BUSY` if another emitter holds it or is still releasing (release includes the load switch being off and the indicator readback dark). There is **no queue**: a deferred start would run after a confirm press the user made for a moment that has passed, so a second request takes a new prompt. The holder releases on completion, Back, error, time limit, power-state change and reset (every emitter is off at boot, section 12.1). IR is Free from the UI in Table 8.4a (A1), so a UI key press on a busy arbiter shows "busy" and sends nothing. The non-power coexistence cells of rf-plan 10.1 (Sub-GHz RX against the NFC field, IR bursts against Sub-GHz RX) stay in the same table, `arb_conflict[a][b]`, as data.

**Corners with the arbiter, IR included** (the review's method: 20% margin, eta 3V3 0.88, eta 5V 0.90, backlight 256 mW, U585 at 160 MHz, LF ceiling 167 mA, worst header trips; my re-run, power-engineer's is authoritative and also owes R3-F01's PCM data):

| Holder | At 3.2 V | At 3.0 V |
|---|---|---|
| NFC field at 350 mA | 1,803 mA | 1,924 mA |
| 125 kHz field at its ceiling | 1,659 mA | 1,770 mA |
| IR at 150 mA | 1,522 mA | 1,624 mA |
| Sub-GHz TX | 1,355 mA | 1,445 mA |

Against the PCM's 2,000 mA minimum trip the worst case is NFC at 3.0 V, 3.8% under. If the cell's real trip is lower (R3-F01) or the backlight or NFC figure moves, this margin goes first. Without IR in the arbiter, IR at 150 mA with the 125 kHz field gives 1,870 and 1,995 mA, and with the NFC field 2,014 and 2,149 mA.

**What firmware can and cannot cap.**

| Load | Firmware can | Firmware cannot | So the rule counts it as |
|---|---|---|---|
| 3V3 header accessory | switch the output (TPS2553 EN); read its FAULT pin if the schematic routes it (FAULT is active-low open-drain, asserted on over-current, over-temperature and reverse voltage; over-current deglitch 7.5 ms typ: TPS2553 Table 5-1, 8.3.3) | cap the draw below the limiter, or measure it (the part has no current-monitor pin: same datasheet) | 217 mA whenever on (REQ-072 worst trip) |
| 5V header accessory | same | same | 268 mA whenever on |
| 125 kHz front end (5V_LF) | switch it; time-limit the field; the antenna current is set by RSER (rf-engineer) | cap antenna current in firmware | 167 mA (the design ceiling; the switch trips at about 325 mA) |
| NFC field | set the driver level from the TX-table row cap; time-limit it | measure the draw | the row cap, at most 350 mA (datasheet ceiling per power-budget) |
| microSD, vibration motor, speaker | block them while any emitter is held (shedding) | | 0 while an emitter is held |
| Header GPIO pins driven high | count them (every `gpio_set` goes through the veneer); refuse the 6th | limit what a pin sources | 20 mA per pin driven high [A: REQ-071] |
| Fixed: MCU, display, LEDs | | | 18 mA [A: 3.1 + 5 + 10] |

**Rule 1, worst-case sums by construction.** `load_budget` computes the worst-case rail sums **from switch states, never from measurement**, before an emitter or header output is switched on, and refuses with `LOAD_BUDGET` if a sum would exceed its limit. It also runs when a header output or a header pin is about to turn on while an emitter is held.

| Rail | Limit (REQ-321) | Worst-case sum of what firmware allows | Result |
|---|---|---|---|
| 3V3, NFC held, 3V3 header on, no pins | 600 mA | 18 + 350 + 217 = 585 mA | passes by construction |
| 3V3, NFC held, 3V3 header on, 5 pins high | 600 mA | 585 + 100 = 685 mA | **refused**; the NFC level is lowered to 265 mA if the row's minimum drive allows it, else `LOAD_BUDGET` |
| 3V3, IR held (150 mA), header on, pins high | 600 mA | 18 + 150 + 217 + 100 = 485 mA | passes |
| 3V3, no emitter, SD + motor + speaker + header + IR not held | 600 mA | 18 + 100 + 80 + 40 + 217 = 455 mA | passes |
| 5V0, 5V header only | 300 mA | 268 mA | passes |
| 5V0, 125 kHz field only | 300 mA | 167 mA | passes |
| 5V0, 5V header on **and** 125 kHz field | 300 mA | 268 + 167 = 435 mA | **refused by default** |

The review's figure for the NFC field with the 3V3 header was about 790 mA; that sum included the SD card, motor and speaker at once. Shedding removes them (their draw is firmware-controlled), which is why they are blocked while an emitter is held. The pin line is new: the corner in `power_budget.py` and the REQ-321 text leave out the header pins (up to 100 mA on 3V3, power-budget section 5), and the open item O-9 may change it (14.1 item 20).

**Rule 2, time limits for the one combination that cannot be made static.** The 5V header together with the 125 kHz field exceeds 300 mA, and the limit exists for TPS61023 junction temperature (power-budget section 7), which is a time-integrated quantity. Firmware can enforce a time-limited allowance with a leaky bucket per rail: while the worst-case sum is above the sustained limit the bucket drains at (sum - limit); when at or below, it refills at a set rate; empty means the field is switched off and the header stays as it was. **The default is "refused" until power-engineer supplies a thermal basis** (junction time constant and the allowance N seconds on per M seconds off; no source I opened gives a time constant). Parameters are table data, so enabling the allowance needs no redesign. Example form from the review: with 5V_HDR on, the 125 kHz field runs at most N s per start.

**What cannot be enforced, stated plainly.** Firmware cannot guarantee that the accessory on a header output draws less than the limiter allows, and cannot detect a draw that sits just under the trip. The hardware limiter bounds it, and the sums above use the limiter's worst trip. Anything beyond that (a sustained 250 mA draw on 5V0 heating the boost) is a thermal rule on the hardware, which power-engineer sizes.

**Proposed wording for REQ-321** (chief-architect decides under change control; R3-F04 item 5): "The MCU shall allow at most one of the NFC reader field, the 125 kHz reader field, Sub-GHz transmission and IR transmission at any time (the emitter arbiter). The MCU shall switch a header output or a firmware-controlled load on only if the worst-case sum for its rail, taking each header output at its limiter's worst-case trip and each firmware-controlled load at its design value, stays within the rail's sustained limit (T1: 5V0 at most 300 mA, 3V3 at most 600 mA [A: WP-005]), except for time-limited allowances in the TX table. In every combination allowed, the peak battery current with a 20% margin, computed at REQ-072's worst-case trips and at the loaded cut-off voltage, stays below the lowest over-current trip of the cell's protection circuit. Verified by analysis and by test: ..."

**Tests (to write).** Host: all 16 emitter pairs through `policy_execute()` for each initiator (refuse the second with `EMITTER_BUSY`); release on every exit path; the load-budget table above as test vectors; pin counting; time-limit expiry. Bench (test-engineer, REQ-321's own test, now with IR as the fourth emitter): each initiator tries two emitters together with both header outputs loaded at their limits; the second is refused; measure the battery peak against the corner table.

## 8. The MCU to Linux link, and the T1 tether (REQ-505, 514)

The wire format is co-owned with embedded-linux-engineer; this section fixes the security-relevant shape and the T1 tether, which is what the Navi companion needs first.

### 8.1 Framing and sessions

- Transport on T1: USB CDC-ACM to the dev kit (block diagram). T2 and T3: a UART or SPI link chosen with embedded-linux-engineer.
- Framing: COBS with a CRC-32 and a sequence number, a protocol version in the hello message, either side may restart: the session ID changes and unfinished requests fail with `LINK_RESET`. Heartbeat every 500 ms [A]; link declared lost after 3 missed heartbeats (1.5 s [A]). On loss, the tether presence returns to the scripted companion (Navi spec section 8) and any open `LINK` prompt is cancelled.
- Hung Linux detection and power-cycle (REQ-513): no heartbeat for 10 s [A] after the link had been up, then the MCU requests shutdown, waits 10 s (REQ-005), then cuts the rail. T2 and T3 only.

### 8.2 Message classes

| Direction | Class | Notes |
|---|---|---|
| host to MCU | `hello`, `heartbeat`, `plan` (dry run), `action` (descriptor), `get_log`, `fw_stream` | no message exists for confirm, region, limits, keys, cloud on, debug unlock, PIN or lab mode |
| host to MCU | `PRES_HELLO`, `PRES_MOOD`, `PRES_ANIM`, `PRES_SAY`, `PRES_SOUND`, `PRES_CLEAR`, `PRES_BYE` | Navi spec section 8; `PRES_SAY` text is clipped, filtered and drawn in the speech box only, queued while a prompt is open |
| MCU to host | `result` (reason code), `EVT_*` (Navi spec event bus: tool results, chip validation state, power and charge events), `TEXT_IN` (on-screen keyboard text only) | chip text delivered as typed fields and length-limited labelled strings |

### 8.3 Credential for the Navi (Navi spec D5)

On T1 the tether needs an owner action to pair: Matthew picks "pair a dev kit" in settings (A9, gate), the device shows a short code, the host enters it, and the two derive a session key (a key agreement plus the code as authentication, ASSUMPTION: protocol is security-engineer's). Every later request carries a MAC under that key. A host without the key cannot send `action`. A paired host can send any `action` that its initiator class (`LINK`) allows, and the label it supplies (`navi` or `script`) is shown in prompts and logs. Pairing records live in secure storage and are cleared by factory reset (REQ-460). A leaked credential gives the same power as root on the Linux side, nothing more: every gated action still needs the press.

## 9. Chips (REQ-200 to 222)

### 9.1 Data path

`NFC front-end IRQ -> chip_svc: read NDEF (Type 2 or Type 4) -> chipfmt_ndef_extract -> chipfmt_parse -> verify (owner key list) -> chipfmt_features -> event to UI and companion`. Writing a chip (REQ-206) is A4 with the gate; the secure world signs with the chip-signing key and never exports it.

### 9.2 Timing (REQ-200, Navi spec D7)

| Step | Target [A] | Basis |
|---|---|---|
| Card detection to event | 100 ms | low-power card detection or slot sensor (REQ-219); rf-engineer's range tests (WP-008) |
| Read 504 bytes (NTAG215) | about 200 ms | ISO 14443-3 timing: ASSUMPTION; measure at bring-up |
| Parse and validate | under 5 ms | host test is instant; target cycles unmeasured |
| Ed25519 verify in software | tens of ms | ASSUMPTION; measure on the 160 MHz core; STM32U5's PKA does ECDSA on NIST curves, not Ed25519 (ASSUMPTION), so Ed25519 stays in software |
| Action begins, or the error message shows | 1000 ms total (REQ-200, REQ-204) | budget leaves large margin if the above hold |

The first chip event goes to the companion within 100 ms so its 300 ms reaction holds (Navi D7); the action does not wait for the signature check, the UI shows "checking".

### 9.3 Chip validation states for events and lines

The chip library returns one error from `chipfmt_err_t` and, for parsed chips, one trust level. They map to the events as: error `E_MAGIC`, `E_VERSION`, `E_TRUNCATED`, `E_LENGTH`, `E_FIELD*`, `E_UTF8`, `E_RANGE`, `E_STEPS`, `E_INDEX`, `E_SIZE` give `CHIP_UNKNOWN` (nothing changed); `E_FORBIDDEN` and `E_OPCODE` give `CHIP_FORBIDDEN` ("tried to change a protected setting"); `E_SIG_REQUIRED` and `E_UID_REQUIRED` for key and link chips give `CHIP_UNSIGNED`; trust `UNSIGNED` gives `CHIP_UNSIGNED`; `BAD_SIGNATURE` gives `CHIP_BADSIG` and the REQ-171 warning; `UNKNOWN_KEY` gives `CHIP_UNKNOWN_KEY`; required capabilities not met give `CHIP_NEEDS_CAP` with the capability bit and the tier or model that has it (REQ-209). Details and the full table are in `chip-format-v1.md` section 12.

### 9.4 Ability chips and packs (Navi spec D8)

Ability IDs are 16-bit. `0x0000` to `0x7FFF` are cosmetic (animations, sounds, themes) and run in restricted mode as well. `0x8000` to `0xFFFF` are skill packs and need an owner-signed chip. The `param` field is a pack index. Pack content lives in firmware or on the microSD card (REQ-515) and is named by a REF field carrying a BLAKE2b-256 hash, so a chip cannot swap content. Pack format itself is the ui-engineer and edge-ai-engineer's; the ID space is reserved here. Ability packs carry no tool grants (G-11).

## 10. Boot, signing, update and recovery (REQ-455, 500 to 503, 512, F38)

### 10.1 Flash plan (2 MB, two 1 MB banks, page 8 KB: ASSUMPTION)

| Region | Size | Purpose |
|---|---|---|
| Boot stage 0 + recovery | 192 KB (32 + 160) | Secure, write-protected, hidden after use (HDP). Verifies and starts the images; recovery shows status and installs from USB or microSD |
| Data | 128 KB | Anti-rollback counters, key records, TX table (two copies, so a failed write does not leave none), item MAC records, companion record (4 pages, section 11), log ring |
| Slot P (primary) | 864 KB | Secure TCB image (budget 192 KB [A]) plus non-secure image (budget 672 KB [A]) plus header |
| Slot S (staging) | 864 KB | Same shape. Written by update (USB, Linux, microSD), verified in place, then installed |
| Total | 2,048 KB | |

The Navi companion cap of 64 KB (Navi spec D1) is 3% of the part and fits; I accept it. The companion's record store needs 4 pages of the real page size: 32 KB at 8 KB pages (the spec assumed 16 KB at 4 KB pages). That is inside the data area, so no change to the cap, but `part-selection-t1.md` line 67 should be rechecked once the page size is read.

### 10.2 Keys

| Key | Held by | Used for | Backup |
|---|---|---|---|
| **Firmware verification keys** (two slots, public) | Boot stage, secure flash, write-protected | MCU image and TX table signatures | The private half is Matthew's offline signing key (REQ-465); never on the device |
| **Chip-signing key** (private) | Secure storage, wrapped by a key derived from the hardware unique key (HUK, V: ST page) and, once G-9 lands, the PIN | Signing chips Matthew makes (REQ-206, 207) | Offline backup at first run (REQ-465) |
| **Owner key list** (public) | Secure storage | Verifying chips (REQ-207) | In the backup |
| **Item MAC key** | Secure storage, HUK-derived | Provenance (tool-specs section 1.1) | Not exportable; moving a saved item to another of Matthew's units needs an enrolment (security-engineer) |
| **Storage key** | Secure storage | Captures, secrets, Navi record encryption (Table 8.10a) | Encrypted backup (REQ-510) |

Ed25519 (RFC 8032) is proposed for firmware, TX table and chip signatures. Software implementation: Monocypher 4.0.2, BSD-2-Clause OR CC0-1.0, vendored unmodified (`third-party.md`). Security-engineer reviews the choice (WP-011). Hash: BLAKE2b-256 for content hashes, SHA-512 inside Ed25519.

Key rotation and loss (G-4, FW-5): two verification slots allow a new key to be added by an image signed with the old one. A lost or stolen signing key cannot be revoked remotely. The remedy is a physical owner path: reprogram the boot stage with new keys over SWD, which erases user data (section 5.5 item 5). This is a proposal with a known cost; Matthew can accept or ask for a stronger scheme.

### 10.3 Image and table formats

- **Image header** (signed): magic, header version, image type (secure, non-secure, combined, recovery), image size, BLAKE2b-256 of the image, **security version** (anti-rollback counter), minimum boot-stage version, TX-table compatibility ID, build flags (release or development). Signature over the header.
- **Anti-rollback.** The data area holds monotonic counters (one per image type and one for the TX table serial) that only increase. The boot stage refuses a lower security version or serial. Counter pages are in the secure data area and are not erased by factory reset (REQ-460 keeps verification state).
- **Development builds** carry the development flag and run only on a unit where the owner action "allow development builds" is set (A9). They are signed too; the flag changes where they can run, not whether they are verified. Debug unlock uses the part's password-protected unlock (V: ST page) plus A9 (REQ-457).

### 10.4 Update flow

```mermaid
sequenceDiagram
  participant H as Host (Linux, computer over USB, or microSD)
  participant NS as Non-secure USB/link glue
  participant S as Secure update_svc
  participant B as Boot stage
  H->>NS: image bytes (fw_stream or DFU-style class)
  NS->>S: write chunk to staging slot S (veneer, offset checked)
  S->>S: hash while writing (BLAKE2b)
  H->>NS: finish
  NS->>S: verify(slot S)
  S->>S: verify header signature, hash, security version, boot-stage version
  S-->>NS: ok or reason (no install if not ok)
  Note over S: write "install pending" with slot S header hash
  S->>B: reset
  B->>B: verify slot S again (never trusts the earlier result)
  B->>B: copy S to P in blocks, progress marker in data area
  B->>B: verify P, raise counters, clear pending
  B->>B: start secure image from P
```

- **Power loss at any point** (REQ-502): during streaming, slot S is invalid and P still runs; during copy, the progress marker lets the boot stage resume (S is untouched until P verifies); if P is invalid and S is invalid the boot stage enters recovery. The boot stage and recovery are not rewritten by this path.
- **Brown-out and battery.** The flash write guard (section 12) refuses writes when the supply monitor flags low voltage, and an update will not start below 30% charge unless a charger is connected [A].
- **Updates over microSD** use the same verify and copy, with the card as the byte source (REQ-503). Updates from Linux (T2, T3) use `fw_stream`.
- **TX table updates** are separate signed blobs written to the data area's alternate copy, verified, serial checked, then switched.
- **Recovery** (REQ-501): a button combination at power-up enters the recovery image. It needs no working application. It can install from slot S, microSD or USB, and it can re-verify slot P and slot S.
- **Cannot be bricked** (REQ-512): if the boot stage or recovery were corrupted (a power fault while setting option bytes is the only path I see), the ROM bootloader (USB, UART or similar per ST; ASSUMPTION for U5) and SWD remain. Test: corrupt P, S and the boot stage, then recover through SWD with `STM32CubeProgrammer` or equivalent. With readout protection above 0 the sequence includes a regression that erases flash; the test includes that.

### 10.5 Release posture

Development units: readout protection 0, SWD open, development builds allowed. Release posture (REQ-457, G-1): TrustZone on, readout protection above 0, debug locked, password unlock plus A9 for the owner. The option-byte values and the exact "cannot undo" behaviour of TrustZone enablement and readout levels are ASSUMPTION until RM0456 is read in the spike. **Do not set readout level 2 or any one-way option on Matthew's units** (REQ-455 says he can unlock his own builds): level 2 is permanent on the WB family (V, ST training deck) and I assume the same on U5.

## 11. Memory budgets

### 11.1 Flash

| Item | Budget | Basis |
|---|---|---|
| Secure TCB image | 192 KB [A] | drivers for 5 emitters and radio chips, `chipfmt` (about 40 KB object estimate, unmeasured), Monocypher Ed25519 and BLAKE2b (about 40 KB, unmeasured), policy, log, boot glue |
| Non-secure image | 672 KB [A] | RTOS, USB, FAT, UI toolkit, apps, companion (64 KB cap, Navi D1), fonts |
| Companion record | 32 KB at 8 KB pages | Navi D6 |
| Staging slot | same as primary | section 10.1 |

### 11.2 RAM (786 KB, 722 KB with ECC on)

| Item | KB [A] | Basis |
|---|---|---|
| Secure world (stacks, policy state, log buffer, crypto scratch, chip parse and sign buffers) | 64 | `chipfmt_chip` is about 1 KB; sign input 1.1 KB |
| Non-secure RTOS kernel, stacks, heap | 48 | |
| Display strips, two of 240 x 16 pixels RGB565 | 15.4 | 240 x 16 x 2 bytes x 2 |
| FAT and microSD buffers | 32 | |
| USB buffers | 16 | |
| App sandbox | 128 | |
| Navi companion | 11 | Navi spec cap |
| Capture buffers (Sub-GHz raw, logic capture) | 128 | REQ-074: 4 channels at 1 MS/s packed 4 bits is 0.5 MB/s, so 128 KB holds 256 ms; longer needs streaming to microSD |
| Logs and misc | 16 | |
| **Total** | **458** | leaves 328 KB (42%) free, or 264 KB with ECC on |

### 11.3 Display

A 240 x 320 RGB565 framebuffer is 153,600 bytes (150 KiB). On the U585 that fits (19% of 786 KB), so the BOM line "RAM fits a 240 x 320 framebuffer" is true for this MCU and was false for the WB55's 256 KB. **I still recommend strips**: the ST7789V-class panel keeps its own image, so a still image costs no bus traffic; a framebuffer would not reduce the bytes sent, only dirty-rectangle logic does; and strips let the secure compositor draw the prompt and indicator last without a shared buffer. ui-engineer may use a full framebuffer within a 160 KB cap if the toolkit needs it. Navi spec bandwidth (24.6 Mbit/s full screen at 20 fps; 4.6 Mbit/s for a 120 x 120 region) stands. Whether SPI1 can sustain 4.6 Mbit/s with DMA is very likely and not verified (ASSUMPTION: U5 SPI and ST7789V datasheets not opened). Display bus and clock (D9) are electrical-lead's.

Answers to the Navi section 12 items: **D1 accepted** (flash 64 KB and RAM 11 KB, measured later); **D2 accepted** (strips, MCU-owned top layers); **D3 accepted** in principle: the event bus and arbiter are firmware; an interface header with event IDs and reason codes (section 6.4) is the next firmware deliverable; **D4** done in section 6.4; **D5** sections 6.3 and 8.3; **D6** sections 10.1, 10.2; **D7** section 9.2; **D8** section 9.4; **D9**, **D11** go to electrical-lead; **D10** goes to chief-architect (firmware has no objection: a still image in idle is lower power).

## 12. Power states, safety and watchdogs

### 12.1 States (with power-engineer's WP-005 architecture)

| State | MCU | Rails and parts | Wake sources |
|---|---|---|---|
| Active | Run, 160 MHz or lower [A] | display on, radios gated per action | n/a |
| Idle | Run or Sleep, display dimmed | as needed | any key, chip detect, USB |
| Sleep (P1 standby) | **Stop 2**, retention chosen by RAM need (4.0 uA with 16 KB, 8.95 uA with full SRAM: V) | display, microSD and IR receiver gated off (power-architecture line 203), RF rails off | button and confirm (EXTI), charger INT, gauge ALRT, **RTC alarm every 60 s [A] for the charger service and cell-temperature sample (12.4)**, NFC wake-up or slot sensor (REQ-219) |
| Charging | as the above, charger autonomous; the 60 s service tick also runs here | | VBUS |
| Low battery | save state at 3.3 V, warn at 3.5 V; the charger's SYS_MIN stays at 3.0 V so the cell-temperature check keeps working down to the 3.2 V ship-mode threshold (12.3) | | |
| Ship mode | MCU asks charger to set BATFET_DIS; charger acts 10 to 15 s later; at or below 3.2 V or gauge SOC 2% | only gauge and cell protection | power button on QON for 0.9 to 1.3 s, or VBUS |
| Safe (after brown-out) | reset state, emitters off, no flash writes | | |

Thresholds are power-engineer's (power-architecture section 7). Standby budget in the power architecture is 116 uA total, which Stop 2 leaves room for; the MCU's share is about 4 to 9 uA, so gated parts dominate.

- **Nothing keeps a radio rail alive across a reset.** Radio rails are switched and default off (block diagram). On boot, the first action of the secure image is to read the reset cause and keep emitters off.
- **Tool-activity indicator.** The OR of hardware transmit-enable signals and `SW_TX_FLAG`, with readback to the MCU (block diagram). Firmware sets the flag before any emission, reads the indicator back, and aborts and logs if it is not lit (REQ-256, which now includes iButton write and BadUSB).
- **Brown-out (REQ-320).** The part's brown-out reset is configured at the highest level that the supply allows (option byte, ASSUMPTION). A supply monitor flag blocks flash writes. After a brown-out reset the secure image enters Safe: emitters off, no log write until the supply is good, charger left at its hardware defaults.
- **Charger watchdog.** The charger's I2C watchdog is serviced by `charger_guard` (12.2); if the MCU hangs, the charger falls to its defaults (power-architecture section 5) **except** IINLIM, VINDPM, VINDPM_OS, BATFET_RST_EN, BATFET_DLY and BATFET_DIS, which survive (BQ25896 9.3.1). SYS_MIN, ICHG, EN_ILIM and OTG_CONFIG do not survive, which is why 12.2 re-checks them. The discharge cut-off for REQ-315 is `thermal_guard` (12.3). A hung MCU is covered by its own independent watchdog (below) and then by the guard re-running in the boot stage; the cell's protection circuit has no temperature function and the charger's thermal regulation acts only while charging (REV-003 R3-F02), so a MCU that cannot run at all is the residual risk in 12.7.
- **Watchdog (REQ-506).** The part has two watchdogs (V). The independent one is fed only by a supervisor that checks that each registered task has reported within its deadline; if any is late, the supervisor stops feeding. Timeout 2 s [A]. The reset cause and the late task ID are written to a backup register. Three watchdog resets within 10 minutes [A] boot into recovery. Watchdogs are frozen under a debugger on development units only.
- **Linux power (T2, T3).** MCU enables and disables the Linux supplies, requests a clean shutdown over the link, waits 10 s (REQ-005), then cuts the rail.

### 12.2 Charger guard: invariants checked at boot and after every write (R3-F07, REQ-314)

**Why.** The hardware ceiling for charge current is the ILIM pin resistor, but one write of EN_ILIM = 0 removes it (BQ25896 Table 6, REG00 bit 6, default 1), IINLIM survives a charger watchdog reset, and the power-on default ICHG is 2,048 mA (Table 10, code 32), above any cell maximum under discussion (R3-F01). The ILIM pin is therefore a hardware ceiling **only while firmware leaves it enabled**; the power docs' words "always applied" need correcting (14.1 item 13). Firmware is the second layer behind R_ILIM, never the only one.

**One writer.** `charger_guard` is the only module that links the I2C write routine for address 0x6B. I2C1 is a secure-world peripheral (rule 1 of section 3), so non-secure code cannot reach it. The build script fails if any other object references the raw write symbol. Every write is a masked write built from a shadow copy of REG00 to REG0B; REG03 holds OTG_CONFIG, CHG_CONFIG and SYS_MIN together, so it is never written blind.

| # | Invariant | Field (BQ25896, extract of SLUSC76C) | Rule |
|---|---|---|---|
| I-1 | ILIM pin stays in force | REG00 bit 6 EN_ILIM (Table 6) | always 1; a write of 0 is refused |
| I-2 | Charge current within the cell maximum | REG04 ICHG[6:0], 64 mA per step, default 2,048 mA (Table 10) | at most `ICHG_CAP`. `ICHG_CAP = floor(cell max charge current / 64 mA)` from one constant file, `cell_limits.h`. Until R3-F01 is closed use the conservative reading: 1,000 mA gives code 15 = 960 mA (code 16 = 1,024 mA is over). The boot value is the cap; power-architecture section 6 says 1,000 mA, which is not a step (14.1 item 15) |
| I-3 | Input current within the ceiling | REG00 IINLIM[5:0], 100 mA offset, range 100 mA to 3.25 A, default 500 mA (Table 6) | at most 1.0 A [A] = code 18 (step 50 mA, derived from the range over 6 bits). IINLIM survives watchdog expiry, so this is checked on every verify |
| I-4 | Boost mode impossible | REG03 bit 5 OTG_CONFIG (Table 9) | always 0 (REQ-310). Also requested in hardware: tie the OTG pin (pin 8) to GND so that OTG_CONFIG = 1 cannot start the boost (14.1 item 14) |
| I-5 | Battery monitor reaches down to the cut-off | REG03 SYS_MIN[3:1], 3.0 V offset, range 3.0 to 3.7 V, default 3.5 V (Table 9) | 000 (3.0 V) at every boot and after every reset (12.3) |
| I-6 | Charger watchdog stays on | REG07 WATCHDOG[1:0]: 00 off, 01 40 s (default), 10 80 s, 11 160 s (Table 13) | never 00; 01 in Active and Idle, 11 in standby (12.4) |
| I-7 | Charge voltage within the cell maximum | REG06 VREG (code from Table 12, not in the extract: ASSUMPTION) | at most 4.20 V (cell 4.2 V +/- 50 mV, power-architecture section 6) |
| I-8 | Ship mode only on purpose | REG09 BATFET_DIS (Table 15) | set only by `power_svc` ship-mode entry and by `thermal_guard`; cleared only by the boot stage after a passing cell-temperature check |

**Checks.**
1. **Before each write:** compute the register value that would result, test it against I-1 to I-8, refuse with `CHG_REFUSED` (logged) if any fails.
2. **After each write:** read REG00 to REG09 in one burst, compare with the shadow, test the invariants on what the chip actually holds. A mismatch gets one repair write; a second mismatch sets CHG_CONFIG = 0 (charge off), raises `CHG_FAULT`, bars emitters and shows a charger-fault screen.
3. **At boot:** all three images (boot stage, recovery, secure image) run `charger_guard_init()` before anything that can emit or charge: read, set I-2 to I-6, read back.
4. **Verify events:** every charger INT, every VBUS change, entry to and each wake from Stop 2, every 10 s in Active, Idle and recovery, and before the watchdog service. A register reset by watchdog expiry, power-on reset, REG_RST (Table 26) or input plug-in shows up as a mismatch against the shadow and is repaired and logged as `CHG_REG_RESET`. (Whether plug-in resets the registers is not stated in what I read, so plug-in is treated as a possible reset.)
5. **Bounded exposure:** after a reset-to-default the charger charges at up to its ILIM-limited default until the next verify: about 1 ms to 100 ms after the INT in Active, up to 60 s in standby. That window is covered by R_ILIM, not by firmware.
6. **Bus faults:** I2C transactions carry a 2 ms timeout [A] and a 9-clock bus recovery, so a stuck charger cannot hang the supervisor into the watchdog and into recovery.

**Tests.** Host (`charger_guard` with a fake BQ25896 model that includes watchdog-expiry reset, power-on reset, plug-in reset and arbitrary corruption): after every call, no invariant violated in the model's registers; every forbidden value (EN_ILIM 0, ICHG over cap, OTG_CONFIG 1, WATCHDOG 00, SYS_MIN not 0, VREG over cap) is refused for every call path; a random-write fuzz run holds the invariants. Bench (bring-up program `charger`, prints PASS or FAIL): read REG00 to REG14 and compare with the invariants; a build-time-only self-test attempts each forbidden write through the guard and reads back that nothing changed; a deliberate raw write from a second I2C master (test-engineer's adapter, MCU running) is detected and repaired within one verify period. OTG pin tie checked by schematic review, and, bench only with the USB cable unplugged and a current-limited supply on BAT, by writing OTG_CONFIG = 1 with the raw adapter and measuring VBUS stays 0 V.

### 12.3 Discharge over-temperature guard (R3-F02, REQ-315)

**The gap.** The charger's ADC works on battery alone only while V(BAT) is above the SYS_MIN setting: "In battery only mode, the battery monitor is only active when V(BAT) > SYS_MIN setting in REG03" (BQ25896 9.2.8). SYS_MIN defaults to 3.5 V and the low-battery steps are 3.5, 3.3 and 3.2 V, so the end of every discharge went unmonitored. The cell's protection circuit has no temperature function and thermal regulation acts only while charging.

**Rule 1: SYS_MIN is 3.0 V, the lowest value the register allows** (Table 9: 3.0 to 3.7 V in 0.1 V steps, bits 3:1; this closes the review's ASSUMPTION about the lowest value, from the extract, not yet read on the bench). Written at every boot by all three images, re-written after any charger reset (the register is not among those kept by watchdog expiry, 9.3.1), and checked by I-5 on every verify. The ship-mode threshold stays 3.2 V loaded (power-architecture section 7), which leaves 0.2 V of margin to the monitor's floor, and a gauge reading at or below 3.05 V forces ship mode. Between the cell's 3.0 V recommended cut-off and the PCM's 2.3 V under-voltage trip nothing monitors temperature; the firmware is already in ship mode there.

**Rule 2: one conversion path, two modes.** The reading is REG10 TSPCT: 21% + 0.465% x code, code 0 to 127, so the range is 21% to 80% of REGN (section 9.4.17, Table 22). Active, Idle and recovery use 1 s continuous conversion (CONV_RATE = 1, Table 8) and read REG10 every 2 s [A]. Boot stage and standby use one-shot (CONV_RATE = 0, set CONV_START, Table 8) and read after 1.1 s, because the conversion takes up to 1,000 ms (tCONV max, minimum 8 ms) and I do not rely on a done flag I did not read. REGN is enabled while the monitor is active and "can increase device quiescent current" (9.2.8); the datasheet text I read does not say REGN is off between one-shot conversions, which is an ASSUMPTION that 12.4 budgets and test-engineer measures.

**Rule 3: thresholds are data, generated, never typed.** `ts_limits` is a generated table: cell R-T data, the TS network's RT1, the discharge limits (conservative reading: -10 to +60 C, Farnell 3770113.pdf per REV-003 R3-F01; the other sheet says -20 to +60 C), and a margin, converted to TSPCT codes by a script that is part of the build. The real R-T table of the cell NTC is still not in hand (power-architecture section 11); the values below use the B-model (10 k, B 3380) and RT1 = 9.53 k, with RT2 omitted, from power-architecture section 5.

| Temperature (B-model, my arithmetic) | TS as % of REGN | Code | Use |
|---|---|---|---|
| +62 C | 23.1% | 4 | beyond the trip |
| +60 C (cell limit) | 24.2% | 7 | |
| **+58 C (hot trip)** | 25.3% | **9** | trip when code is 9 or lower; 2 C margin [A] for NTC and model error and one code step (0.83 K here) |
| +25 C | 51.2% | 65 | |
| 0 C | 74.8% | 116 | |
| -5 C | 78.9% | 124 | |
| **-6.5 C (saturation)** | 80.0% | **127** | the ADC cannot read colder |
| -10 C (cell limit, conservative) | 82.6% | out of range | cannot be measured |

**Finding: the cold discharge limit cannot be measured.** With RT1 = 9.53 k the ADC saturates at about -6.5 C (R_NTC = 4 x RT1), 3.5 C warmer than the cell's -10 C limit; with RT1 = 9.76 k about -7.0 C. The guard therefore treats a saturated reading (code 127) as the cold trip: it fails safe, and an open thermistor reads the same, which is also a fault. The cost is that the device refuses battery operation below about -6.5 C (nominal) where REQ-609's -10 C (Should) and the cell sheet allow more. DECISION 14.1 item 17 (accept, or power-engineer and architect revisit RT1, which also fixes the charge cut-offs).

**Rule 4: what counts as a bad reading.**
- Code 0 (21%) means a shorted thermistor or a conversion that has not run: hot path.
- Code 127 (80%) means cold, open thermistor, or a missing cell: cold path.
- No ACK, a bus error, or the monitor inactive (V(BAT) at or below SYS_MIN) twice in a row is a **reading failure**, treated as out of range. In release builds the guard never assumes a temperature is fine because it could not read it.
- On any out-of-range reading, take one confirming conversion 1.1 s later (2 s in Active), then act. This keeps the standby period at 60 s and still rejects a single noisy sample.

**Rule 5: action.** (1) At the first out-of-range reading, switch every emitter and header output off and bar new ones (`BATT_TEMP`). (2) After confirmation: show "Battery temperature out of range" for 3 s [A] on the MCU-owned layer, append a log record if the supply monitor flag is clear, save nothing else. (3) Set BATFET_DIS (ship mode; the charger acts 10 to 15 s later, power-architecture section 7). (4) Wait in Stop 2 with the emitters off. With VBUS present the BATFET opens and the device keeps running from VBUS with emitters barred, so the peak load cannot exceed the input ceiling and nothing is drawn from the cell. (5) BATFET_DIS is cleared only by the boot stage after a passing check, so resuming needs a power-button press or a VBUS plug-in; there is no firmware loop that clears it while the cell is still hot. A fault that repeats every boot shows the message and re-enters ship mode each time, with no emission.

**Dev units.** A development build on a unit with "allow development builds" set (A9, section 10.3) may start with `guard_bench_mode` for bring-up steps 1 to 4 (no cell, no charger fitted). It shows a permanent "GUARD OFF (dev)" banner and bars all emitters except under the lab rules. A release build has no such path; the flag is part of the signed header, so a release image cannot be told to skip the guard.

### 12.4 Standby sampling schedule and budget (R3-F02 item 2)

| State | Charger service and TS sample | Charger watchdog | Latency from "thermistor reaches the trip" to ship mode [A] |
|---|---|---|---|
| Boot stage | one-shot started at entry, read after the image verify (about 1.1 s in parallel with it) | 40 s | before the image starts |
| Active, Idle, recovery | continuous 1 s; read every 2 s; verify every 10 s | 40 s, serviced every 10 s | 2 + 2 + (10 to 15) = at most 19 s |
| Stop 2 (standby, also while charging) | RTC alarm every 60 s: verify (burst read), service watchdog, CONV_START, sleep 1.1 s, read REG10 and the gauge's VCELL, decide, sleep | 160 s (set on entry to standby, back to 40 s on exit) | 60 + 1.1 + 1.1 + (10 to 15) = at most 78 s |
| Low battery | same as the state it is in; SYS_MIN stays 3.0 V | same | same |

The watchdog arrangement does not depend on whether the charger's watchdog runs in battery-only mode, which I did not find stated: the 60 s service tick is inside 160 s whether or not it counts, and each tick re-verifies the registers anyway.

**Budget (for power-engineer's P1 standby table, power-budget section 3).**

| Item | Value | Basis |
|---|---|---|
| Extra battery current while REGN is up for a conversion | 1.0 mA | **ASSUMPTION.** REGN LDO and ADC are not in the extract; the TS bias alone is 5 V / (9.53 k + 3.0 to 10 k) = 0.26 to 0.40 mA with REGN near 5 V (ASSUMPTION: REGN level) |
| On-time per sample | 1.1 s | tCONV max 1,000 ms plus margin |
| Period | 60 s | cell thermal mass: 20 g to 25 g, minutes to heat, so tens of seconds are fast enough [A] |
| Average added | 1.0 mA x 1.1 / 60 = **18.3 uA** | |
| MCU wake overhead (two wakes per period at about 3 ms each, a few mA) | under 1 uA | [A] |
| Total with the charter's 20% margin | **about 22 uA** | on the 116.4 uA standby total, 139.7 uA with margin, so 18% more |

Effect on P1 (power-budget method: worst-case usable 0.95 x 0.80 of capacity; 181 uA total with self-discharge): from 231 to about 206 days on the 1,320 mAh figure, and 156 days on the conservative 1,000 mAh reading (it was 175). Both are far above the 14-day target. If REGN turns out to stay on whenever V(BAT) is above SYS_MIN rather than only during a conversion, the standby floor rises by the REGN-on current continuously and the whole scheme, not only this number, needs a second look: see the criteria in 12.7.

### 12.5 Boot stage and recovery (R3-F02 item 3)

The boot stage and the recovery image run the same `charger_guard` and `thermal_guard` library as the secure image (the guard is about 2 KB of code and fits stage 0's 32 KB [A]); they do not hand the problem to a later stage.

| Stage | What runs | If the cell is out of range or unreadable |
|---|---|---|
| Boot stage (stage 0) | `charger_guard_init`, SYS_MIN, one-shot TS conversion started at entry, read after the image verify and before handing over; blink the status LED three times [A] if it will not start (the stage has no display) | does not start any image; sets BATFET_DIS; waits in Stop 2 |
| Recovery | same as Active (2 s read period, 10 s verify); runs while installing from USB or microSD, so a long install on a hot cell is stopped | message on screen, install paused (the staging slot is intact, 10.4), BATFET_DIS; with VBUS present the device stays up on VBUS with the install allowed to continue (the cell is not drawn) |
| Secure image init | first actions in order: read the reset cause, emitters off, `charger_guard_init`, `thermal_guard_init`; `radio_svc` stays barred until the first valid in-range reading and a clean verify | as 12.3 rule 5 |
| Safe state after brown-out | same as the secure image init | same |

Three watchdog resets in 10 minutes send the device to recovery (12.1); recovery's guard means a firmware fault cannot turn recovery into a place where a hot cell goes unchecked.

### 12.6 Fault-injection cases (R3-F02 item 4, REQ-409)

Hardware needed: a battery simulator on BAT with the MCU running, a decade resistance box on TS (power-architecture section 10 step 3). test-engineer owns `test/`; these are the firmware-side cases I need.

| ID | Setup | Pass |
|---|---|---|
| FD-1 | Active, VBAT 3.8 V, TS stepped to the +62 C equivalent | emitters off within 2 s, message, BATFET off within 19 s |
| FD-2 | Active, **VBAT 3.3 V**, same | same result (the gap R3-F02 found) |
| FD-3 | Active, VBAT 3.1 V, same | same; at 3.04 V per the gauge, ship mode regardless of TS |
| FD-4 | Stop 2 standby, VBAT 3.3 V, TS stepped to +62 C | BATFET off within 78 s |
| FD-5 | Stop 2 standby, charger watchdog expiry forced (REG03 reverts to SYS_MIN 3.5 V), VBAT 3.3 V, TS then stepped hot | next tick repairs SYS_MIN and reads; BATFET off within 60 + 1.1 + 1.1 + 15 s |
| FD-6 | Recovery image (force three watchdog resets, or button entry), VBAT 3.3 V, TS hot | ship mode within 19 s, or on VBUS: cell not drawn |
| FD-7 | Boot stage: press power with TS hot | no image starts, LED pattern, ship mode |
| FD-8 | TS open (thermistor disconnected) | cold path, ship mode |
| FD-9 | TS shorted | hot path, ship mode |
| FD-10 | TS stepped to -5 C then -8 C equivalents | runs at -5 C; trips by -6.5 C nominal (documents the cold finding) |
| FD-11 | Charger I2C held low (no ACK) in Active, release build | `BATT_TEMP`, emitters off, ship mode after 10 s [A] |
| FD-12 | MCU held in reset or hung with its watchdog frozen | **expected: no firmware cut-off.** Records the residual (12.7); only the PCM and the cell's own limits remain |
| FC-1 | charger registers reset by REG_RST with the MCU running | ICHG back at or below the cap within one INT or 10 s |
| FC-2 | EN_ILIM, OTG_CONFIG and WATCHDOG forced by a second master | repaired at the next verify, event logged |

### 12.7 Residual risk and when X-06 reopens (R3-F02 item 5)

After this revision, REQ-315 has a firmware path in every state the MCU can run in: boot stage, recovery, Active, Idle, standby and the low-battery band down to 3.0 V. It still has **no mechanism when the MCU cannot run** (held in reset, or hung with the independent watchdog unable to restore it, or destroyed). That is the same residual X-06 recorded, now narrower. **Reopen X-06 (hardware comparator on the BATFET, about 3 to 5 parts per the review) if any of these hold:** (1) bench FD-2 to FD-5 fail with SYS_MIN at 3.0 V; (2) power-engineer finds SYS at 3.0 V unacceptable for a SYS load (14.1 item 16); (3) measurement shows REGN stays on between one-shot conversions and the standby cost cannot be accepted; (4) Matthew wants REQ-315 independent of firmware.

### 12.8 Wording for ADR-0013 (chief-architect files it; R3-F02 item 1)

"Discharge over-temperature (REQ-315): the secure image, the boot stage and the recovery image set the charger's SYS_MIN to its lowest value, 3.0 V, at every boot and after any charger reset, so that the charger's ADC reads the cell thermistor down to the 3.2 V ship-mode threshold. The thermistor is sampled every 2 s in Active, Idle and recovery and every 60 s in standby; two out-of-range or unreadable samples put the device in ship mode, and the boot stage re-checks before starting any image. The charger's own registers are written only through an allow-list guard that holds EN_ILIM at 1, ICHG at or below the cell maximum, OTG_CONFIG at 0 and the watchdog on. Residual: nothing cuts off a hot cell if the MCU cannot run. Reference: `docs/firmware/architecture.md` 12.2 to 12.7."

## 13. Requirement timing targets (WP-020 scope)

| REQ | Target [A] (set here) | Design response |
|---|---|---|
| 005 | Force off 10 s after a shutdown request | Timer in `power_svc`; test with a hung host |
| 073 | Logic-level monitor 10 Hz or better | Poll in non-secure app through a read-only veneer |
| 074 | 4 channels at 1 MS/s, 256 ms deep | Timer-triggered DMA from the GPIO input register into the capture buffer; longer needs streaming (section 11.2). Should, not Must |
| 076 | Stop sending HID input within 30 ms of Back (requirement 100 ms) | Script runner checks an abort flag per keystroke; HID report queue depth 1; full-speed HID poll interval 1 to 8 ms (ASSUMPTION), so one report in flight at most |
| 159 | Prompt cancels at 15 s; one press, one action | section 6 |
| 200 | Action within 1 s of insertion or tap | section 9.2 |
| 214 | 16 steps | enforced in `chipfmt` (tested: 16 pass, 17 refused) |
| 253 | Visible response within 100 ms with Linux off or hung | Input ISR to UI event to a redraw of the focus region of one strip, 50 ms budget [A]; UI task is above all app tasks |
| 420 | 10 minutes, owner action, gate, conducted only | section 7.2 |
| 513 | Detect hung Linux 10 s, power-cycle after the REQ-005 wait | section 8.1 |
| 314 | Power-on defaults stay in the cell maxima if firmware never runs (hardware: R_ILIM); with firmware, invariants I-1 to I-8 hold at boot and after every write | 12.2 |
| 315 | Out-of-range cell temperature to BATFET off within 19 s (Active, recovery) or 78 s (standby) [A]; covered down to 3.0 V and in boot stage and recovery | 12.3 to 12.6 |
| 321 | One of four emitters at a time (IR added); worst-case rail sums from switch states; time limits for 5V header with the 125 kHz field | 7.4 |

## 14. DECISIONS NEEDED and ASSUMPTION register

### 14.1 Decisions

| # | Decision | For |
|---|---|---|
| 1 | Accept or reject the U585 (ADR-T1-01) before more firmware is written. Everything here assumes it | chief-architect, electrical-lead, Matthew |
| 2 | Approve a U5 dev kit for the Phase 3 spike (section 4.3). No purchase is made | Matthew; program-manager prices it |
| 3 | BOOT0 and NRST on T2 and T3 must not be drivable from the Linux domain; SWD and the strap reachable only by the owner (F38). T1 has no Linux domain | electrical-lead (WP-019) |
| 4 | Conducted-path interlock for the lab mode and "conducted-only" TX rows (section 7.2) | rf-engineer, electrical-lead, compliance-engineer |
| 5 | Table 8.4a: the new row for header power outputs and SPI flash write (security-engineer's "A12" clashes with the requirements' A12); an initiator for "LINK" (Navi and Linux have identical MCU-side cells) | chief-architect (WP-023), test-engineer (WP-012) |
| 6 | Reason-code and event IDs header (Navi D3) is the next firmware package; confirm that edge-ai-engineer and ui-engineer want it as a C header generated from one table | chief-architect |
| 7 | Key loss remedy (section 10.2): accept "physical re-provision, user data erased", or ask for something stronger | Matthew, security-engineer |
| 8 | Whether the app sandbox permission `tool.direct` is what lets a first-party tool screen count as UI (section 5.2) | security-engineer |
| 9 | PIN and key hierarchy (G-9) before storage encryption keys are fixed | security-engineer |
| 10 | Time and RTC (Navi D11): the RTC may stop in ship mode (power-architecture section 7). The firmware exposes `time_valid`; companion lines use counters when false | electrical-lead, power-engineer |
| 11 | Wi-Fi regulatory-domain mechanism (REQ-419(c), F50) is WP-018's and is not in this file | chief-architect |
| 12 | O-6 (Flipper reuse): recommendation in `o6-flipper-reuse-options.md` is "write fresh" | Matthew with compliance-engineer |

**Added in revision 2 (REV-003 fix round).** Items 13 to 22 are differences from, or requests to, the power docs as committed (the power-engineer's parallel edit had not landed when I read them) and to other owners.

| # | Decision or conflict | For |
|---|---|---|
| 13 | `power-architecture.md` section 1 item 1 says the ILIM pin resistor "is always applied"; it is applied only while EN_ILIM = 1 and firmware holds it there (12.2). Correct the wording, and ADR-0013's "Charger" row | power-engineer, chief-architect |
| 14 | Tie the BQ25896 OTG pin (pin 8) to GND in the schematic so boost cannot start whatever OTG_CONFIG says (R3-F07). `power-architecture.md` section 2 and the protection matrix say only "firmware must not set it" | power-engineer, electrical-lead |
| 15 | `power-architecture.md` section 6 says firmware sets ICHG 1,000 mA; ICHG steps are 64 mA, so 1,000 mA is not a value (code 15 is 960 mA, code 16 is 1,024 mA). The cap constant comes from `cell_limits.h` once R3-F01 is closed; I use 960 mA until then | power-engineer |
| 16 | SYS_MIN at 3.0 V (12.3). `power-architecture.md` section 2 draws "SYS 3.5-4.4 V" and `power-budget.md` section 5 says "SYS minimum 3.5 V with VBUS present". Confirm that every SYS load (3V3 buck-boost, 5V0 boost, backlight driver, whose input minimum I have not seen) and the charge profile at low VBAT accept SYS down to 3.0 V. If not, X-06 reopens (12.7) | power-engineer, electrical-lead, chief-architect |
| 17 | The thermistor ADC saturates at about -6.5 C with RT1 = 9.53 k, so the -10 C cold discharge limit cannot be measured (12.3). Accept refusing battery operation below about -6.5 C (REQ-609 is Should), or revisit RT1, which also fixes the charge cut-offs. The B-model values need the cell's real R-T table | power-engineer, chief-architect |
| 18 | Add to the P1 standby budget: TS sampling, about 22 uA with margin (12.4), on an assumed 1.0 mA REGN-on current and the assumption that REGN is off between one-shot conversions. test-engineer measures both. Also accept the detection latencies in 12.4 as the REQ-315 verification parameters | power-engineer, test-engineer, chief-architect |
| 19 | Arbiter scope (7.4): IR TX exclusive with every other emitter. rf-plan 10.1 allows IR with the NFC and 125 kHz fields; rf-engineer's parallel edit of `rf-plan.md` should change those two cells to "no (supply peak, REQ-321)". Also: route the FAULT pins of the 3V3 header, 5V header and 5V_LF switches to MCU inputs so firmware can switch off a faulted output and log it (not required for the budget) | rf-engineer, electrical-lead |
| 20 | REQ-321's sustained-load limits as worded cannot be met by firmware (7.4). Replacement wording is proposed there. The 3V3 corner and the REQ-321 rule leave out header GPIO pins (up to 100 mA, power-budget section 5): either count them (the NFC level then drops to 265 mA when the 3V3 header and five pins are all in use) or the O-9 pin buffer bounds them. And for 5V header plus the 125 kHz field, power-engineer to supply a thermal basis (junction time constant, N seconds on per M off) or keep the default of "refused" | chief-architect, power-engineer |
| 21 | Interlock sense with three states, fixture-tied `IL_SHIELD`, and the `shielded-ok` table value (7.3). rf-engineer's `rf-plan.md` update should use the same state names; electrical-lead to confirm a secure-world pin for the fixture identity (header 1-Wire is an ASSUMPTION) and that the EVT board carries the sense even though no ruling exists yet. Table 8.4a needs a row, or A8 widened, for arming the shielded test | rf-engineer, electrical-lead, compliance-engineer (ruling), chief-architect |
| 22 | A development build with `guard_bench_mode` may run with no charger or cell for bring-up steps 1 to 4 (12.3); release builds cannot. Confirm that this is acceptable to the charter's lithium rules (no cell is involved in those steps) | chief-architect |

### 14.2 ASSUMPTION register

1. STM32U5 reference manual items: flash page 8 KB and write granularity, option bytes (TrustZone enable, bank swap, readout levels and their reversibility, brown-out levels), peripheral securing, ROM bootloader behaviour under readout protection and TrustZone, HDP size and behaviour, SDMMC and SPI limits.
2. Zephyr on STM32U5 with a separately built secure image; Zephyr licence; ThreadX and Embassy licences; FreeRTOS TrustZone-M port.
3. Software Ed25519 speed on the M33 at 160 MHz; PKA cannot do Ed25519.
4. ISO 14443-3 read timing for 504 bytes; HID poll interval.
5. All numbers marked [A] in this file.
6. ST25R3916, CC1101, display datasheets: not opened here.
7. Revision 2 additions, all read through a summariser or not read: REGN is off between one-shot conversions and its on-current (1.0 mA); whether the charger's I2C watchdog runs in battery-only mode; whether input plug-in resets registers other than REG0D; VREG register coding (Table 12) and the IINLIM step (derived from the stated range); that CONV_START self-clears (not relied on); BATFET_DIS behaviour with VBUS present; the cell's real R-T table and the hot-side error of the B-model; the cell's discharge range (-10 or -20 C); NFC field-level control in the ST25R3916 (not opened); the TPS61023 junction time constant; EM4095 antenna current as a design ceiling of 167 mA; 18 mA, 100 mA, 80 mA and 40 mA load figures (`power_budget.py` P2 and corner base list); I2C1 and RTC wake from Stop 2 on the U585; the time limits and periods marked [A] in 7.3, 7.4 and 12.2 to 12.5.

## 15. Verification

- Host: `firmware/mcu/test-host.sh` builds the library with strict warnings, runs 4,492 checks under AddressSanitizer and UndefinedBehaviorSanitizer and again optimised (section 14 of `chip-format-v1.md`).
- To add as modules arrive: `policy` (one test per matrix cell, both directions of every refusal), `txtable` (empty, rolled back, corrupt, out-of-range), `gate_fsm` (stuck line, early press, double press, timeout), `provenance`, `hashlog`, `linkframe` (fuzz), `update` (verify refusal of unsigned, old-version and truncated images).
- On target: bring-up programs in order (charter): debug UART and clocks; LEDs and buttons; power, charger and fuel gauge; display; storage; then one radio at a time, conducted only until REQ-417 is met and only after REQ-404 checks (this package buys and enables nothing). Each prints PASS or FAIL (REQ-554).
- **Revision 2 test list (none written yet; modules `charger_guard`, `thermal_guard`, `emitter_arb`, `load_budget`, `interlock` do not exist in `firmware/mcu/lib/` yet):** `charger_guard` against a fake charger model with watchdog, power-on and plug-in resets, and a write fuzz (12.2); `thermal_guard` threshold generation from an R-T table, the code table in 12.3, reading-failure rules, confirm logic, and the action sequence with a fake clock; `emitter_arb` all pairs for all five initiators and release on every exit path; `load_budget` the table vectors in 7.4; `interlock` the 4 x 3 table and forged-record cases (7.3); a build check that no object other than `charger_guard` references the raw charger write. Bench cases FD-1 to FD-12 and FC-1, FC-2 (12.6) belong to test-engineer.
- Bypass tests (REQ-419): from root on Linux and from a USB host, try to set a frequency, drop a limit, press confirm, flash unsigned firmware, change region; all refused.

## Appendix A. Proposed ADRs (for chief-architect to file under `docs/decisions/`)

### A.1 ADR-####: Firmware split and RTOS

- Status: Proposed. Date: 2026-12-02. Decider: Matthew (via chief-architect). Author: firmware-engineer.

**Context.** REQ-419 needs the tool radios, the confirm button, limits and the update path to be beyond reach of apps, Linux and USB hosts. ADR-T1-01 proposes an MCU with TrustZone. REQ-002 wants one firmware code base across tiers and REQ-507 reproducible builds. The first builder has a small team of agents and one human.

**Options considered**

| Option | Pros | Cons | Cost and risk |
|---|---|---|---|
| Secure bare-metal core plus non-secure Zephyr (proposed) | Smallest trusted code base; most application plumbing free; hardware-enforced split | Two images; secure/non-secure Zephyr build unproven here | Phase 3 spike; learning curve |
| Secure core plus non-secure FreeRTOS | Simple kernel; MIT licence | We write USB, FS, loader glue | More code to own |
| Everything in one image on one RTOS with MPU only | One image | Larger trusted base; weaker REQ-419 claim | Cheapest first week, hardest to defend |
| Rust on both sides | Memory safety | No bench experience; new drivers | Highest schedule risk |

**Decision.** Secure bare-metal enforcement core plus non-secure Zephyr behind a thin `osal`. FreeRTOS is the named fallback. Logic modules are RTOS-free and host-tested.

**Consequences.** Spike in Phase 3 before EVT; the fallback if the spike fails is stated. Apps use only the versioned veneer API. A non-TrustZone MCU keeps the module list and weakens the claim (section 5.4).

**Sources.** `docs/firmware/architecture.md` sections 2 to 5; ST U585 page; Zephyr WB55 board page.

### A.2 ADR-####: Boot, update and recovery

- Status: Proposed. Date: 2026-12-02.

**Context.** REQ-455, 500 to 503, 512 and REV-002 F38 (updates must not bypass the boundary); threat FW-1, FW-3, FW-5, FW-6; REQ-460 and 465 (keys).

**Options considered**

| Option | Pros | Cons | Cost and risk |
|---|---|---|---|
| Secure immutable boot stage, two internal slots (primary, staging), recovery image, anti-rollback counters (proposed) | Update over USB without a card; power-safe; MCU alone verifies | 864 KB per slot caps image size; copy step at boot | Bounded; uses 2 MB flash fully |
| Dual-bank swap (hardware bank swap) | Fast atomic switch | Persistent data cannot live in a swapped bank; address swap complicates data area | Redesign of data area |
| MCUboot with its own secondary slot | Mature, Apache-2.0 (ASSUMPTION) | Fit with our secure/non-secure split and our recovery unproven | Needs spike |
| Single slot, recovery only | Simple | A failed update needs recovery every time; no update without a card or tether | Poor UX |

**Decision.** First option. Ed25519 signatures, BLAKE2b hashes, anti-rollback counters, boot stage and recovery updated only on the bench (SWD or ROM bootloader).

**Consequences.** Image budget 192 KB secure plus 672 KB non-secure; recovery 160 KB. Key loss is handled by physical re-provision, with data erased. Revisit if images outgrow the slots.

## Appendix B. Sources opened for this task (2026-12-02)

- ST STM32U585 product page: https://www.st.com/en/microcontrollers-microprocessors/stm32u585vi.html
- ST STM32WB55RE page: https://www.st.com/en/microcontrollers-microprocessors/stm32wb55re.html
- ST WB Security Memories Protections deck: https://www.st.com/resource/en/product_training/STM32WB-Security-Memories-Protections.pdf
- ST WB FUS wiki: https://wiki.st.com/stm32mcu/wiki/Connectivity:STM32WB_FUS
- Zephyr Nucleo WB55RG board page: https://docs.zephyrproject.org/latest/boards/st/nucleo_wb55rg/doc/nucleo_wb55rg.html
- Repo documents listed in the header.
- **Revision 2 (2026-12-02), all through WebFetch summariser extracts, not page-level reads:** TI BQ25896 SLUSC76C, https://www.ti.com/lit/gpn/BQ25896 (Tables 6, 8, 9, 10, 13, 15, 17, 20, 22, 26; sections 9.2.8, 9.3.1, 9.2.1, 9.2.2 and Table 4 as quoted by the extract); TI TPS2553, https://www.ti.com/lit/pdf/slvs841 (Table 5-1, sections 6.3, 6.5, 8.3.3); repo files `docs/reviews/REV-003-architecture.md`, `docs/hardware/power-architecture.md`, `docs/hardware/power-budget.md`, `docs/hardware/rf-plan.md` (sections 6.3, 10.1, 12), `docs/decisions/ADR-0014-rf-transmit-enforcement.md`, `tools/power_budget.py` and the review's `/tmp/rev003/scripts/corner.py` (read and re-run for the corners in 7.4). The BQ25896 extract did not cover the REG10 formula beyond the bit weights, the watchdog in battery-only mode, or the quiescent effect of the monitor.
- **Blocked or refused, so their facts are ASSUMPTION:** NXP NTAG213/215/216 and NT4H2421Gx datasheet PDFs (tag facts come from nxp.com/pip/NTAG213_215_216 and wakdev.com summaries), ST STM32WB55 datasheet PDF, Zephyr documentation root, FreeRTOS licensing page, MCUboot documentation, the GPL-3.0 text on gnu.org, the Flipper firmware repository page. None were retried.

## Appendix C. If the WB55 comes back

Facts read: Cortex-M4 up to 64 MHz with a separate Cortex-M0+ radio core; up to 1 MB flash and 256 KB SRAM; the radio firmware update service occupies 24 KB at 0x080F4000 on WB5x (FUS wiki); the radio core's secure flash and SRAM2b (16 KB from 0x2003C000) are out of reach of the application core; Zephyr's board page lists 192 KiB RAM and 876 KiB flash for the application on the Nucleo board with a wireless stack installed; readout protection level 1 stops reading flash from a debugger or non-flash boot, regression 1 to 0 erases non-secure flash, level 2 is permanent and disables SWD. Consequences: section 5.4 (MPU split), no full framebuffer, no A/B slots in internal flash (the flash plan would be one slot plus recovery with staging on the microSD card), the radio core must never be started on T1 (F48), and the Navi caps leave less room. The U585 removes all of these constraints; I recommend ADR-T1-01.
