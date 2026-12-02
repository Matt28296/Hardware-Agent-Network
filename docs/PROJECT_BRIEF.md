# Project brief

> Matthew: "I want this to be a fusion of a Flipper Zero, Flipper One and a Mega Man Battle Network world PET for a Net Navi."

Codename: Hardline (chosen 2026-12-01; trademark screen in `docs/compliance/codename-hardline.md`). Phase: 1 (Requirements). Nothing below is a requirement until Matthew baselines `docs/requirements.md`.

## Reference devices (checked 2026-12-01)

### Flipper Zero: offline hardware multi-tool (Flipper Devices, 2020)

- MCU: STM32WB55RG (Cortex-M4 at 64 MHz for applications, Cortex-M0+ at 32 MHz for the Bluetooth LE radio), 1 MB flash, 256 KB SRAM, FreeRTOS.
- Sub-GHz: TI CC1101 transceiver; 315, 433, 868 and 915 MHz bands, enabled per region.
- NFC: ST25R3916 at 13.56 MHz. RFID: 125 kHz analog front-end. Also infrared TX/RX, iButton (1-Wire), GPIO header, microSD and USB-C.
- UI: 1.4" 128×64 monochrome LCD, 5-way D-pad and a back button.
- Openness: firmware under GPL-3.0; schematics published for educational use.
- Sourcing note: one builder reports that the ST25R3916 evaluation board is NRND and that the ST25R3916B returns a different chip ID, which needed a driver change.

### Flipper One: Linux and networking multi-tool (announced May 2026)

- Rockchip RK3576 (8-core Cortex-A72/A53, Mali-G52 GPU, NPU for local AI) with 8 GB RAM, running mainline Linux (upstreaming done with Collabora).
- A second processor, an RP2350 microcontroller, runs the display, buttons, touchpad, LEDs and power, so the device works while Linux is off.
- Two Gigabit Ethernet ports, Wi-Fi, USB host ports, HDMI/DisplayPort output, and M.2 expansion (5G modem; SDR module planned, 24–1700 MHz).
- Kickstarter from November 17 to December 17, 2026, at US$399, with shipping estimated for July 2027.

### PET from Mega Man Battle Network (Capcom fiction)

A handheld "PErsonal Terminal" that houses a NetNavi: an AI partner its owner talks to, sends ("jacks in") into other devices to act on them, and powers up with battle chips slotted into the PET.

## Concept mapping (proposals for Matthew to accept, change or reject)

| PET or Flipper idea | Possible real feature |
|---|---|
| The Navi lives in the PET | Original AI companion running on the device (Linux side, NPU), with its own personality and memory |
| Jacking in | The Navi operates the device's hardware tools (IR, NFC, Sub-GHz, USB, Ethernet) on command, with a physical-button confirm before anything transmits or writes |
| Battle chips | Physical chips (NFC-tagged cards or cartridges) that load tools, profiles or Navi abilities |
| Navi customisation | App and plugin system |
| Flipper One's two processors | Always-on microcontroller (UI, buttons, power, real-time radios) plus a Linux processor (Navi, networking) |
| Flipper Zero toolset | Sub-GHz, NFC, 125 kHz RFID, IR, iButton, GPIO, BadUSB |

## Early risks

1. Scope: three devices in one. It needs a phased MVP.
2. A bare Linux SoC (DDR routing, PMIC, high-speed layout) is a hard first board. Plan a compute module or SoM on a custom carrier board for rev A.
3. Radio law: transmit features need region locks and power limits. Canada announced a ban on Flipper Zero-type devices in February 2024, then narrowed it to illegitimate use in March 2024; compliance-engineer must confirm the current rules before any transmit feature.
4. Lithium-cell safety in a pocket device.
5. IP: Capcom and Flipper names, logos and art can't ship. The design, the Navi and the codename must be original.
6. Certification cost if the device is ever sold.

## Open questions for Matthew (Phase 1 requirements interview)

Answered on 2026-12-01 (codename still pending): see `docs/requirements-interview.md`.

1. The device's codename.
2. v1 must-haves versus later: which Flipper Zero tools, which Flipper One features, and what the Navi must do.
3. How finished v1 should be: dev-kit or breadboard prototype, soldered modules in a printed case, or a custom PCB in a printed case.
4. Gear on hand: soldering iron, multimeter, bench power supply, oscilloscope, SDR, NanoVNA.
5. Budget for the first prototype (parts, PCBs, tools).
6. The Navi: character and personality, voice or text, offline only or optional cloud.
7. Personal project or eventual product (this changes certification needs).
8. Repo licence (for example MIT or Apache-2.0 for software and CERN-OHL for hardware).

## Sources

- Flipper Zero tech specs: https://docs.flipper.net/zero/development/hardware/tech-specs
- Flipper Zero schematics: https://docs.flipper.net/zero/development/hardware/schematic
- Flipper Zero on Wikipedia: https://en.wikipedia.org/wiki/Flipper_Zero
- ST25R3916 vs ST25R3916B note: https://www.hackster.io/zst123/fcfz-fully-compatible-flipper-zero-e686ba
- Flipper One product page: https://flipper.net/pages/flipper-one
- TechCrunch, 2026-05-21: https://techcrunch.com/2026/05/21/flipper-unveils-a-linux-powered-networking-gadget-built-for-hackers-and-tinkerers/
- CNX Software, 2026-11-18: https://www.cnx-software.com/2026/11/18/flipper-one-a-rockchip-rk3576-powered-portable-arm-linux-computer-and-networking-multi-tool/
- It's FOSS (Kickstarter details): https://itsfoss.com/news/flipper-one-crowdfunding/
- Canada, February 2024 announcement: https://www.bleepingcomputer.com/news/security/canada-wants-to-ban-the-flipper-zero-to-stop-surge-in-car-thefts/
- Canada, March 2024 revision: https://www.malwarebytes.com/de/blog/news/2024/03/canada-revisits-decision-to-ban-flipper-zero
