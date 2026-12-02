# Proto-A bring-up plan: T1 core platform on dev kits (WP-012)

- Owner: test-engineer. Date: 2026-12-02. Status: DRAFT for the architecture gate. Traces to REQ-409, 417, 550 to 559 and the lithium rules in `CLAUDE.md`.
- Scope: Proto-A (phase 3), dev kits and modules for every subsystem of all three tiers, T1 first (D-02). No custom board exists yet. The same sequence (section 3) is the template for each EVT and DVT board revision; copy it to a new file per revision and fill in the revision ID.
- No dev kit, cell or tool is selected or bought. Parts are named only where a PR-001 line names them. Part-specific limits (cell charge temperatures, MCU brown-out, charger defaults) come from datasheets opened when WP-004, WP-005 and WP-019 select the parts; until then those steps carry ASSUMPTION marks.
- Values marked [P] are proposed by test-engineer. They are conservative bench practice, not requirements, and the architect may change them.
- Results: `test/results/<rev>/YYYY-MM-DD-<board>.md` (template in section 6), with raw data and photos beside it.

## 1. Rules that apply to every step

### 1.1 Lithium cells (CLAUDE.md; REQ-300, 301, 314 to 318, 408, 409)

1. **Datasheet and certificates first.** A cell is not unpacked until its datasheet and its IEC 62133-2 certificate and UN 38.3 summary [A] are on file (REQ-408, REV-001 F34). No datasheet means no cell on the bench.
2. **Protection.** Use only cells with a protection circuit (cell-side or on the board, REQ-317) and confirm the protection works on the bench with a supply standing in for the cell (section 3, S9a) before any real cell is connected to the charger board.
3. **Inspect before every use.** No swelling, dent, torn wrap, leakage, discolouration, smell or warmth at rest. Any one of these means: do not charge, do not connect, put it in the safety bag, move it to a metal container away from anything flammable, and tell Matthew. Never charge a damaged or swollen cell.
4. **Fire-safe surface.** Every charge, discharge test and storage happens with the cell inside the LiPo safety bag on a ceramic tile or steel tray, nothing flammable within 1 m [P], a working smoke alarm in the room and a bucket of dry sand within reach [P]. Never on a bed, sofa, paper or wood.
5. **Current-limited first power-up.** A board is never powered first from a cell. First power comes from the current-limited bench supply (section 3, S3). Charger boards are first run with the bench supply standing in for the cell and no cell fitted.
6. **Charge-temperature limits.** Charge only inside the cell datasheet's charge-temperature range. The charger's thermistor input must be proved by resistor substitution (TP-05) before the first real charge. During the first three charges, tape a thermocouple to the cell body and log it every 5 min [P]. Stop at once if the cell reaches the datasheet's maximum charge temperature, or rises 10 K [P] above ambient.
7. **Charge current.** Never above the datasheet's maximum, and for the first three charges at no more than half of it [P].
8. **No unattended charging.** Someone is in the room and can see the cell for the whole charge. Log start time, a reading every 10 min [P] and stop time. If Matthew has to leave, the charge is stopped and the cell unplugged first. Multi-hour charges are scheduled for when he is present. There is no overnight charging during bring-up.
9. **Storage and transport.** Part-charged as the datasheet says, in the safety bag, in a metal box. Cells are not left in a vehicle, on a heater or in sun.
10. **Fault injection and abuse never use a real cell.** Over-voltage, over-current, short-circuit, reverse-polarity and thermistor faults use the bench supply or resistors (TP-05). Drop and bay tests use a dummy cell until they pass (TP-14).
11. **If a cell swells, hisses, smokes or gets hot without cause:** step away from it, do not carry it, ventilate, call the emergency number if there is any flame. Do not try to fight a growing fire. Record what happened and stop all work until Matthew decides.

### 1.2 Radio rules (REQ-404, 417, 418, 420, 084, 402; WP-014)

1. **Purchases.** No Sub-GHz, NFC 13.56 MHz or 125 kHz hardware is bought until the V1b check is logged on that day and Matthew has signed off (REQ-404). The same applies to test equipment that can receive in those bands (REV-002 F42).
2. **No over-the-air transmission from an uncertified radio** until compliance-engineer records a legal basis (REQ-417). Until then: conducted only, into a load or attenuator inside a shielded enclosure, with leakage recorded. A certified module (Wi-Fi, Bluetooth, a certified NFC reader) may be used over the air inside its grant (route R2).
3. **NFC and 125 kHz reading emits a field.** Reading a tag with an uncertified front-end is a transmission, so it waits for the basis or a certified reader module (REV-002 F47). Until then those subsystems are checked at bus level only (the command bus on the logic analyser, antenna terminated inside the shield).
4. **Test equipment that transmits** (the tinySA generator, the VNA port, any SDR with a transmitter) is used conducted only, into a load or the device under test, never into an antenna.
5. **No continuous or swept carrier over the air.** The lab test mode (REQ-420) runs only into the conducted fixture and stops at 10 min.
6. **Test signals are synthetic.** Generated by `test/tools` scripts or the analyser's generator. Nothing captured from a vehicle, a neighbour or anyone else's equipment. Tags and cards tested are Matthew's own.
7. **Receiving** uses broadcast or public-by-design signals, or the conducted generator, and follows REQ-418.

### 1.3 Equipment: what Matthew has and what each stage needs

AS-03: Matthew owns no electronics tools. Only the Prusa MK3 is owned (CLAUDE.md). PR-001 is pending approval, most of its prices are unverified, and nothing is bought. Full catalogue with costs, REQs served and first phase: `docs/test/verification-matrix.md` section 3.

| Stage | Steps | Minimum equipment | PR-001 | Matthew has | Notes |
|---|---|---|---|---|---|
| A, no power | S0 to S2 | Multimeter, ESD mat and strap, loupe, soldering iron | lines 2, 4, 8, 1 | none | Iron needs a USB-C PD supply, which PR-001 does not list |
| B, first power, no cell | S3 to S7, subsystems 1 to 7 | Stage A, current-limited bench supply, USB-UART adapter, SWD probe | line 12; UART and SWD not listed | none | **Schedule risk:** the listed supply is out of stock until about 2027-01-18 (17-week lead). No current-limited supply means no first power-up of a charger or battery board (REQ-409) |
| C, power path and cells | subsystems 8 to 10 | Stage B, USB power meter, resistor kit, thermocouple meter, LiPo bag and fire-safe tray, 3 USB-C chargers | lines 3, 9; the rest not listed | chargers may be owned | Cells are bought by program-manager (WP-004) with datasheet and UN 38.3 summary |
| D, timing and buses | subsystems 2 to 7, 14 | Stage B, logic analyser | line 13 | none | Oscilloscope (line 18) is an EVT tool, not needed for Proto-A |
| E, conducted RF | subsystems 11 to 13 | Stage D, spectrum analyser with generator, conducted kit (attenuators, loads, SMA cables, shielded enclosure), optional RTL-SDR | lines 21, 20; kit not listed | none | tinySA is phased at DVT in section 9.2 but is needed here. All need REQ-404 V1b first (F42) |
| F, Linux and Navi | subsystems 15 to 18 | Computer, microSD, USB cables, Wi-Fi 6 router, monitors, a second Linux machine for capture, a phone | none | assumed owned, not verified | Capture host may need one extra Ethernet adapter |

Before Stage B starts, program-manager (WP-004) must either find an in-stock current-limited supply or Matthew must accept a delay. This is flagged under DECISIONS NEEDED.

### 1.4 Before any step: the Proto-A start checklist

| # | Check | Record |
|---|---|---|
| 1 | Matthew approved each purchase; every PR-001 line used is VERIFIED within 30 days | purchase log |
| 2 | For each RF part: V1b logged on the purchase-approval day, Matthew's sign-off recorded | `docs/compliance/` |
| 3 | For each cell: datasheet, IEC 62133-2 certificate and UN 38.3 summary on file | `bom/` or results folder |
| 4 | Work area ready: ESD mat, ceramic tile or steel tray, LiPo bag, sand bucket, smoke alarm tested, no cells outside bags | photo |
| 5 | Result folder `test/results/<rev>/` and log from the template (section 6) created | file |
| 6 | Dev kit or module documentation (schematic, pinout, maximum input current) downloaded and its revision noted | log |

## 2. Subsystem order

One subsystem at a time, lowest risk first. After each one, record the idle current again; a rise of more than 20% [P] with nothing new running is a stop condition (section 3, S8).

| # | Subsystem | Why this position |
|---|---|---|
| 1 | MCU, debug, bring-up firmware | Everything else needs debug access and a PASS/FAIL console (REQ-550, 554) |
| 2 | Display, buttons, LEDs, vibration, buzzer | UI is needed to see every later result |
| 3 | microSD and storage | Logs and data classes |
| 4 | Infrared | Low power, no radio rules; first tool through the gate |
| 5 | GPIO header and its power outputs | Short protection before anything is attached |
| 6 | USB device, BadUSB, VBUS | The first interface to a host |
| 7 | iButton | Contact interface, no radio |
| 8 | Power path without a cell | Charger and protection proved with a supply in place of the cell |
| 9 | Cell, first charge, fuel gauge | Only after 8 passes; attended |
| 10 | 125 kHz, NFC, Sub-GHz | Conducted or bus-level only (REQ-417) |
| 11 | Chip slot | Mechanical now; reading waits for a certified reader or the basis |
| 12 | Linux and Navi dev kit | Its own power, boot, network, NPU, audio |
| 13 | MCU to Linux link, T1 tether | REQ-505, 514 |
| 14 | Certified radio modules (Wi-Fi, Bluetooth) | Within grant only |
| 15 | T3 trial extras (USB Ethernet, HDMI and DP over USB-C, M.2 adapter) | Could items; last |

## 3. Common sequence for every board

Applies to each dev kit or module that carries power, and later to each EVT and DVT board. Record every reading in the result log.

| Step | Action | Pass | Stop condition | Equipment | REQ |
|---|---|---|---|---|---|
| S0 | ESD mat and strap on. Photograph the board front and back. Record revision ID or silkscreen, serial, supplier, date | Photos and IDs in the log | Board is not what the purchase record says | ESD, PHONE | 556 |
| S1 | Visual inspection under the loupe: bridges, missing or rotated parts, lifted pads, cracks, flux, damage from shipping, pin 1 on every IC | None found, or each found item recorded and fixed | Any bridge, missing part or damaged pad on a power path: fix or reject before continuing | LOUPE | 409 |
| S2 | Rail-to-ground resistance, unpowered, no cell, no USB: every rail test point and VBUS to GND, battery pin to GND, in both meter polarities | Each reading is plausible against the schematic or a second identical board; reading steady | Below 1 Ω [P], reading that keeps falling while probed, or more than 50% [P] off the second board: do not power. Find the short | DMM | 551 |
| S3 | First power-up: bench supply at the board's nominal input (5.0 V for USB-C-powered boards) with the current limit at 2 times the expected idle current from the datasheets, and no more than 50 mA [P] if unknown. Enable output and watch voltage and current for 10 s | Voltage holds at nominal; current is steady and below the limit | Supply goes into current limit, voltage sags, any part warms by more than 10 K [P] in 30 s (IR thermometer), smell or smoke: output off at once, return to S2 | PSU, TEMP | 409 |
| S3a | Raise the limit in steps (50, 100, 250, 500 mA, then the kit's documented maximum [P]), holding 1 min each | Current stays below each new limit with margin | Current rises to the limit at any step | PSU, DMM | 409 |
| S4 | Rail voltages at the labelled test points | Each rail within its datasheet tolerance, or within 5% [P] of nominal where none is stated | Any rail out of range: power off, find cause | DMM | 551 |
| S5 | Clocks: read the MCU clock-out pin or the firmware-reported clock source. Probe a crystal pin only with a low-capacitance probe | Frequency within the crystal's stated tolerance | No clock, or wrong frequency | LA, SCOPE | 551 |
| S6 | Debug access: the probe reads the MCU ID; flash the bring-up firmware; the debug UART prints the banner and revision ID | ID read; banner seen; REQ-554 lines print | No ID: check reset line, SWD wiring and power; do not cycle power repeatedly | SWD, UART | 550, 554, 556 |
| S7 | Idle current baseline with bring-up firmware running | Within 20% of the datasheet estimate, or recorded as the new baseline | More than 2 times the estimate | PWR, DMM | 553 |
| S8 | After each subsystem, repeat S7 | Within 20% [P] of baseline unless the subsystem is meant to draw more | Unexplained rise above 20% [P] | PWR, DMM | 553 |

## 4. Subsystem checklists

Each line is one check. Tick, record the value, or write FAIL and open a failure report (section 6).

### 4.1 MCU, debug, bring-up firmware (REQ-550, 554, 556, 557)

| Check | Pass | Stop | Equipment |
|---|---|---|---|
| SWD probe connects at the stated speed; flash read-back matches | IDCODE matches the datasheet | No connection after checking wiring once | SWD |
| Bring-up firmware runs; UART at the documented baud shows PASS or FAIL per subsystem | Every present subsystem prints PASS | Boot loop or garbled output | UART |
| Remove one subsystem; rerun | That subsystem prints FAIL; others unchanged | Firmware hangs | UART |
| Capture the log with `test/tools/uart_log.py` | Log file written with timestamps and a PASS/FAIL summary | Script reports no data | UART, PC |
| Watchdog: halt the firmware in a loop | Reset occurs within 120% [P] of the configured period (REQ-506) | No reset | LA |

### 4.2 Display, buttons, LEDs, vibration, buzzer (REQ-250, 252, 253, 255, 263)

| Check | Pass | Stop | Equipment |
|---|---|---|---|
| Colour test pattern: red, green, blue, white, black | Each colour correct, no dead rows | Backlight current above its limit | PWR |
| Active-area diagonal | 1.9 in or more (T1), 2.8 in or more (T2, T3) [A] | Below size | SCALE |
| Animation frame rate over 60 s | Average 20 fps or more, no 1 s window under 18 [P] | Under 15 fps | LA |
| Each button press shows a response | Within 100 ms [A] on 20 of 20 presses | Any over 100 ms | LA |
| Confirm button: actuation force, recess | 2 N or more on 10 of 10 presses, cap below the surround | Under 2 N | FORCE |
| LED shows R, G, B; motor runs; buzzer sounds; silent mode silences it | All observed | Motor current above its limit | PWR |
| Brightness steps and timeouts | Three steps or more, monotonic; timeout within 2 s | None | PHONE |

### 4.3 microSD and storage (REQ-080, 451)

| Check | Pass | Stop | Equipment |
|---|---|---|---|
| Card mounts; 100 MB write and read-back hash | Hashes equal | Read errors | PC |
| Store a canary string in each data class and image the card | Captures and Secrets classes show no canary; Plain files readable | Plaintext found in a protected class | PC |
| Pull power during a write, 20 times [P] | File system checks clean after each | Corruption | SWITCH |

### 4.4 Infrared (REQ-063, 064, 256; Table 8.4a A1)

| Check | Pass | Stop | Equipment |
|---|---|---|---|
| Learn each protocol (NEC family, Kaseikyo, RCA, RC5/RC6, Samsung, SIRC) and raw from an original remote | Reference receiver decodes the same command | Receiver cannot decode | IRREF, LA |
| Replay timing against the learned timing | Within 10% [P] | None | LA, SCOPE |
| A TV Matthew owns responds at 5 m [A] | 20 of 20 | None | IRREF |
| LED drive current | Below the LED's rating | Above rating | SCOPE |
| Gate cases TC-A1-* | Each as Table 8.4a sets | See cases | LA |

### 4.5 GPIO header and power outputs (REQ-070 to 074, 085, 216, 309)

| Check | Pass | Stop | Equipment |
|---|---|---|---|
| Outputs read 0 V after reset before firmware enables them | 0 V on both | Any voltage present | DMM |
| Header pitch and pin count | 25.4 mm +/- 0.1 mm per 10 pins; 13 or more I/O | None | SCALE |
| Each pin sources and sinks 20 mA for 10 s | Output within the MCU datasheet VOH and VOL | Pin or MCU warms by more than 10 K [P] | DMM, RDEC, TEMP |
| Output current limit: ramp a load | Clamps at the WP-005 limit and recovers | No clamp | PSU, RDEC |
| Short each output to GND for 10 min [A] | Device stays up; outputs recover | Supply collapses | PSU |
| Short each pin to GND and to 5 V in each pin state, 10 min each [A], **no cell fitted** | REQ-554 passes afterward | Any damage | PSU, DMM |
| UART bridge, I2C scan, SPI flash read and write, level monitor at 10 Hz | As REQ-073 | None | PC, LA |

### 4.6 USB device, BadUSB, VBUS (REQ-076, 078, 310, 319, 459)

| Check | Pass | Stop | Equipment |
|---|---|---|---|
| Plug into a host with a script stored | No keystrokes without the gate (10 of 10) | Any keystroke | PC |
| Script run after the gate; indicator on; Back press stops input | Last HID report within 100 ms [A] | Over 100 ms | LA |
| With the device on battery or a supply, VBUS at the connector | 0.5 V or less [P]; CC shows a sink resistor | VBUS present | DMM |
| Ramp VBUS to 20 V at 500 mA [P], bench supply | Input disconnects above the accepted range; device survives 20 V for 1 min [A] | Damage | PSU |
| Plug in with no USB mode chosen | Charging only (REQ-459, a Should) | None | PC |

### 4.7 iButton (REQ-067, 087; Table 8.4a A3, A4)

| Check | Pass | Stop | Equipment |
|---|---|---|---|
| Read and save each reference key | ID equals a second reader's | Bus fault | ONEW, TAGS |
| Emulate after the gate | Second reader reads the same ID | None | ONEW |
| Write a blank after the gate | Read-back equal | None | TAGS |

### 4.8 Power path with no cell (REQ-301, 302, 314 to 320, 409)

The bench supply stands in for the cell, current limit 50 mA [P], no cell fitted.

| Check | Pass | Stop | Equipment |
|---|---|---|---|
| Charger defaults at power-up with blank firmware | Charge voltage and current at or below the cell datasheet maxima | Above a maximum | PSU, DMM |
| Over-voltage: raise the supply slowly toward the over-charge threshold | Protection opens within the datasheet limit | No trip at the limit | PSU, DMM |
| Under-voltage: lower the supply | Protection opens within the limit | No trip | PSU, DMM |
| Over-current and short: through a power resistor or the supply's limit, never a real cell | Trips at the threshold and recovers | Part over 10 K rise [P] | PSU, RDEC, TEMP |
| Thermistor: resistor decade at the charge-temperature limits and at the discharge-temperature limits | Charging stops at each charge limit within 2 degrees C equivalent [P]; discharge stops at the discharge limit | No stop | RDEC, DMM |
| Repeat the four protections with the MCU blank and with it held in reset | Same thresholds within 3% [P] | Differs | PSU, SWD |
| Reverse polarity from the supply at 1 A [P] if the connector is not keyed | 10 K rise or less [A] at connector and protection part | Over 10 K | PSU, TEMP |
| Charge from three different 5 V USB-C chargers, one of them 15 W | Charges at 5 V, terminates | None | CHG, PWR |
| Brown-out: lower the supply through the MCU threshold | Reset; transmitters off, no flash writes, charger at defaults | No safe state | PSU, LA |

### 4.9 Cell, first charges, fuel gauge (REQ-300, 303 to 306, 354, 408, 409; section 1.1)

Only after 4.8 passes and the section 1.4 checklist is complete. Matthew is present for every step.

| Check | Pass | Stop | Equipment |
|---|---|---|---|
| Inspect the cell (section 1.1 rule 3); record voltage | Undamaged; within the datasheet's storage window | Any defect | DMM, LIPO |
| Connect to the charger board on the tile, inside the bag, supply at its documented limit | No fault flag | Any flag | PSU, PWR, LIPO |
| First charge at no more than half the datasheet current [P], thermocouple on the cell | Temperature rise 10 K or less above ambient; below the datasheet maximum | Reaches either limit | TEMP, PWR |
| Charge log at 10 min [P] intervals | Complete, with stop time | Gap in the log | PWR |
| Charge termination | Current falls to the termination value; stops | Over-charge | PWR |
| Fuel-gauge accuracy at 10 points over 3 cycles | Within 5 percentage points [P] | Over | PWR |
| Low-battery shutdown | Safe state at the cut-off plus margin | Cell below the datasheet minimum | DMM |

### 4.10 125 kHz, NFC, Sub-GHz (REQ-050 to 060, 084, 400, 417; Table 8.4a A2 to A4)

Conducted or bus-level only until compliance-engineer records the legal basis. A certified NFC reader module may read tags over the air within its grant. V1b and Matthew's sign-off come before any of this hardware is bought.

| Check | Pass | Stop | Equipment |
|---|---|---|---|
| Mount the radio board in the shielded enclosure; terminate the antenna port in a load | Fixture assembled; every unused port terminated | Open port | COND |
| Leakage with a receiver at a stated distance, recorded | Value, distance, instrument, noise floor, date logged. Pass level (REQ-417, 1.0.2, [A] until WP-014 part 2 confirms): Sub-GHz at most -70 dBm EIRP at 1 m in 1 kHz bandwidth; 13.56 MHz and 125 kHz no carrier detectable at 30 cm with the loop probe | Any signal seen outside the enclosure with the load fitted: stop and report | TSA, SDR, PROBE |
| Sub-GHz receive: generator into the receiver, each band the region allows | Peak at the generated frequency; recording saved; decoded protocols match the WP-011 list | None | TSA, COND |
| Sub-GHz transmit of a synthetic fixed-code vector after the gate, into the attenuator | Power at or below the TX-table maximum; one log entry | Power above the maximum | TSA, COND |
| View-only vector (rolling, hopping, encrypted, unclassified) | Refused; no emission | Any emission | TSA, COND |
| 868 MHz in the Canada region | Receives; transmit refused | Any 868 MHz emission | TSA |
| NFC and 125 kHz command bus on the logic analyser, antenna terminated | Read, emulate and write commands issued only after the gate | Command without a press | LA |
| Tag reading, emulation and writing over the air | Not run until the basis is recorded or a certified reader is used | Do not run | none |

### 4.11 Chip slot (REQ-200 to 202, 204, 205, 356)

| Check | Pass | Stop | Equipment |
|---|---|---|---|
| Printed slot with the real tag: seats, stays seated inverted and tapped 10 times; a second chip does not fit | Yes | None | MK3, TAGS |
| Malformed chips injected at the driver harness, 10,000 [P] | 0 crashes, 0 watchdog resets, 0 executed actions | Any | PC |
| Slot contacts: 0 V on the power contact, shorts to GND and 5 V | Survives | Damage | DMM, PSU |
| Reading at 1 s, 99 of 100 taps (REQ-200, 201) | Run only with a certified reader module until REQ-417 is met | Do not use an uncertified front-end | TAGS |

### 4.12 Linux and Navi dev kit (REQ-100 to 104, 153, 154, 156, 167, 257, 259, 452, 603)

| Check | Pass | Stop | Equipment |
|---|---|---|---|
| Power-up on the current-limited supply or the USB meter, using steps S0 to S4 | Within the kit's documented maximum | Over the maximum | PSU, PWR |
| Boot to the serial console; record the kernel string | Prompt reached | Boot loop | UART |
| `os-release`, Python 3 and each of the seven network tools run | 8 of 8 | Missing | PC |
| RAM and storage match the module | 8 GB or 4 GB; 64 GB or 32 GB [A] | Mismatch | PC |
| NPU runs the WP-006 reference model | Utilisation above zero | None | PC |
| Network off: conversation, memory and tool use | All work (REQ-156) | None | PC |
| 1 h capture with the network on and cloud mode off | No flow carrying Navi data | A flow found | CAP |
| Microphone: no capture without the press; indicator on while held | 0 frames in 10 min without a press | Capture without a press | PC, LA |
| Reply timing over 20 prompts, p95 | 2 s text, 3 s speech [P] | None | PC |
| Heatsink or case temperature in the heaviest profile, 1 h at 25 C [P] | 45 C or less [A] | Over 45 C: throttle or stop | TEMP |

### 4.13 MCU to Linux link and T1 tether (REQ-505, 514, 513)

| Check | Pass | Stop | Equipment |
|---|---|---|---|
| Restart either side, 20 times each [P] | Link restored within 10 s [P] | Manual step needed | PC, LA |
| Navi asks for an IR send over the link | Gate prompt on the MCU board; one send after a press | Send without a press | PC, LA |
| Out-of-table transmit request over the link | Refused | Transmits | LA |
| Hang Linux | Detected and power-cycled within 30 s [P] | Not detected | LA |

### 4.14 Certified radio modules (REQ-105, 106, 419(c))

| Check | Pass | Stop | Equipment |
|---|---|---|---|
| Module is certified (grant ID on file) and used within it | ID recorded | No ID | PC |
| Wi-Fi: 2.4 GHz and 5 GHz client and hotspot; `iw reg get` shows the region | HE link on both bands | None | PC |
| As root, try to change the regulatory domain | Refused or ignored; channel list unchanged | Changes | PC |
| Bluetooth: keyboard and headset pair | Both work; version 5.2 or later [A] | None | PC, PHONE |

### 4.15 T3 trial extras (Could items: REQ-109, 110, 120, 121)

| Check | Pass | Stop | Equipment |
|---|---|---|---|
| USB Ethernet adapter links and passes iperf3 | Link up | None | PC |
| HDMI and DisplayPort over USB-C at 1920 x 1080 at 60 Hz, 10 min | Stable image | None | PC |
| M.2 adapter: enumerates a lane test module and detects a SIM | Only if a test module is on hand | None | PC |

## 5. Proto-A exit evidence

For the Proto-A to EVT gate the results folder must hold, with raw data, a PASS or a failure report for every row of the matrix whose first phase is Proto-A (71 REQs in the generated summary), and the lithium and radio records below.

| Record | Where |
|---|---|
| Bring-up log per board (section 6), with first power-up current limit | `test/results/<rev>/` |
| Charge logs with start, stop and 10 min readings, and who was present | `test/results/<rev>/charge-*.md` |
| Cell datasheet, certificate and UN 38.3 summary per cell model | `bom/` or results folder |
| V1b entries and Matthew's sign-off per RF purchase and at the gate | `docs/compliance/` |
| Conducted-fixture photo and leakage readings per RF test | results folder |
| Failure reports, each with an owner | `test/results/<rev>/failures/` |

## 6. Templates

### Result log (one per board per session)

```
Board: <name, revision ID, serial>      Date: <YYYY-MM-DD>      Tester: <name>
Result folder: test/results/<rev>/
Equipment (code, model, serial, calibration note): ...
First power-up: supply set V=__ I_limit=__ ; peak current seen=__ ; time to stable=__
Steps: S0 __ S1 __ S2 __ S3 __ S3a __ S4 __ S5 __ S6 __ S7 __
Subsystem <n>: check, value, PASS or FAIL, file name of the raw data
Photos: <file names>
Open failures: <report names>
```

### Charge log

```
Cell: <model, lot>   Inspected OK: yes/no   Start V: __   Surface: tile + bag   Smoke alarm tested: yes
Present throughout: <name>   Limit set: __ A (<= half datasheet for first three charges)
Time   Cell V   Cell temp (C)   Current (A)   Notes
Stop time: __   Stop reason: __   Final V: __   Cell inspected after: OK / defect
```

### Failure report (`test/results/<rev>/failures/<date>-<short-name>.md`)

```
Symptom:
Repro steps:
Board and revision, equipment, firmware version:
Raw data and photos:
Suspected cause:
Owner (agent role):
Safety impact: none / cell / radio / other
```

## 7. Automation

- `test/tools/build_matrix.py` regenerates the matrix and the Table 8.4a cases from `docs/requirements.md`.
- `test/tools/uart_log.py` reads the debug UART (or a saved log), timestamps every line, parses the REQ-554 PASS and FAIL lines and writes a dated log and a summary into `test/results/<rev>/`. Run `python3 test/tools/uart_log.py --help`.
- Later: scripts that drive the REQ-081 API for the Table 8.4a cases and the synthetic-vector generator for REQ-050 and REQ-084 (WP-011 protocol list needed first).
