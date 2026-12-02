# Linux platform survey and tethered Navi dev kit (WP-007)

- Owner: embedded-linux-engineer
- Requested by: chief-architect
- Date: 2026-12-02
- Phase: 2 (Architecture)
- Status: draft for the architecture gate. Nothing has been bought. All prices are as seen on 2026-12-02 unless another date is given.
- Traces to: REQ-100 to 124, REQ-419, REQ-514; AA-2, AA-3; REV-001 F31; REV-002 F50.

## 1. Answers first

1. **F31 (does the price anchor bring out the T3 I/O)? No, not by itself.** The S5 anchor is the Radxa CM4 (RK3576). Its schematic (P4) wires one Gigabit Ethernet PHY to the connectors and no second MAC, and its USB 3 and PCIe lanes are shared (section 4). T3's second Ethernet port, its USB 3 port count and the M.2 lanes all need extra carrier silicon (a USB 3 hub and a USB or PCIe Ethernet chip) and some trade-offs. The S5 price is for the module only and dates from 2025-09-06. The T3 range in §9.1 may still hold, but only with that silicon added and the module price refreshed (AS-07).
2. **AA-2 (compute module on a carrier) holds for T2. For T3 it holds only with the extra carrier parts above**, or with a different module that exposes both Ethernet MACs (not yet found or opened).
3. **AA-3 (T2 and T3 on one platform family) holds at SoC level.** RK3576 can do the T3 I/O: the Flipper One is an RK3576 with two Gigabit Ethernet ports, three USB 3.1 ports, HDMI, DP and an M.2 Key-B socket (P6). It does not hold at module level if T3 needs a module that exposes more than the CM4 does.
4. **Recommended Navi dev kit for T1 Proto-A: Radxa ROCK 4D, 8 GB (RK3576).** It is the board the open-source RK3576 NPU work is being done on (P9, P10), it has Wi-Fi 6 and Bluetooth 5.4 on board, a 3.5 mm headset jack with microphone input, USB 3 host and OTG ports, and a vendor availability guarantee to September 2034 (P7). Price evidence is thin, see section 7. The CM4 plus CM4 IO board is the second buy, at T2 EVT, because it carries the module forward.
5. **F50 (can Wi-Fi regulatory domain be fixed against root)? Not on stock Linux, and no mechanism is proven yet.** The kernel documentation says users change the domain with `iw` (P11). Two mechanisms are candidates (section 6); Proto-A should run a root bypass test on the dev kit before the ADR names one.
6. **Navi on the NPU today needs the vendor stack on RK3576.** The open Rocket driver covers RK3588; its RK3576 support is an RFC dated 2026-07-17 whose author says "full inference is not correct yet" (P9, P10).

## 2. Method and evidence status

Facts below carry a source ID from section 9 and were opened during this task. Anything else is marked ASSUMPTION. Pages that were refused or waited on a permission were skipped, not retried: the Radxa docs and shop pages, the Raspberry Pi CM5 datasheet and product page, the NXP i.MX 8M Plus page, the kernel.org Rocket and Linux regulatory pages, the Mesa Teflon page, the RKLLM GitHub page and the FOSDEM 2026 slides. Candidates 2 to 6 below are therefore ranked mostly on ASSUMPTION and need a follow-up lookup (section 8) before the architecture ADR relies on them.

## 3. Ranked survey (T2 and T3, NPU-equipped, 4 to 8 GB)

Ranking weights: NPU runtime the Navi can use (REQ-104, 154), T3 I/O (REQ-107, 109, 110, 111), mainline status (REQ-101), documentation and availability, price, power. "V" = opened this task; "A" = ASSUMPTION.

| Rank | Module | SoC and NPU | RAM and storage | T3 I/O fit | Mainline | NPU runtime | Price (dated) | Lifecycle | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **Radxa CM4** (55 x 40 mm, three 100-pin connectors) | RK3576, 4 x A72 + 4 x A53, 6 TOPS INT8 (V, P2) | 1 to 16 GB LPDDR4/4X; eMMC up to 128 GB; optional Wi-Fi 6 and Bluetooth 5.4 SKUs (V, P2) | Partial, see section 4: 1 x GbE; HDMI and DP (4K120 per P2); 2 x USB 3 PHYs, one shared with DP and one with PCIe1; PCIe0 x1 for M.2 (V, P2, P4) | Vendor kernel 6.1 and Debian 12 shipped; no mainline claim (V, P3). SoC mainline in section 5 | Vendor RKNPU and RKLLM work today; open stack incomplete (V, P9, P10) | 4 GB/32 GB US$70 and 8 GB US$115 (P1, 2025-09-06, launch articles); AliExpress 4 GB/32 GB US$70.31, 16 GB/128 GB US$168.94, IO board US$26.23 (P3, 2025-09-05). No live retailer page opened | Availability guaranteed until at least September 2034 (V, P2 section 9) | **T2: best. T3: conditional on carrier silicon.** Same SoC as Flipper One |
| 2 | **Radxa CM5** (A: Raspberry Pi CM4 form factor) | RK3588S, 6 TOPS (A) | up to 32 GB (A) | A: more I/O than RK3576; not opened, so T3 fit unproven | RK3588 is further along: Rocket NPU device-tree patches were applied by the Rockchip maintainer on 2025-08-11 (V, P12); driver version in mainline not confirmed | Open Rocket + Mesa Teflon path exists for RK3588 (V, P12 for DT; rest A) | Not opened | A | **T3 fallback** if CM4 cannot meet T3. Higher power and cost (A) |
| 3 | **NXP i.MX 8M Plus SoM** (Toradex, Variscite, SolidRun class) | i.MX 8M Plus, 2.3 TOPS NPU (A) | up to 8 GB LPDDR4 (A) | A: HDMI only (no DP), 2 x GbE (one TSN), 2 x USB 3, PCIe x1 | A: among the best mainline SoCs; NXP page refused | A: Vivante NPU via etnaviv and Teflon is open; 2.3 TOPS is too small for the Navi's speech and language models | Not opened | A: NXP longevity programme (10 to 15 years) | Best mainline and lifecycle, but NPU and video miss REQ-104, 109, 154 targets. Keep as the "safe but weak" option |
| 4 | **Raspberry Pi CM5** | BCM2712, no NPU (A) | 2 to 16 GB (A) | A: one PCIe x1, no DP, 1 x GbE; the single PCIe lane conflicts with T3's M.2 | A: excellent (Raspberry Pi kernel) | Needs an external accelerator on the same PCIe lane (A) | Not opened (page refused) | A: long production commitment | T2 only, and only if an accelerator module is accepted. Fails REQ-104 on its own |
| 5 | **Qualcomm QCS6490-class SoM** | A: 12 TOPS | A: 8 GB | A: HDMI/DP, 1 to 2 x GbE, USB 3, PCIe | A: partial; firmware blobs | A: vendor SDK, closed | Not opened | A | High NPU headroom, weak openness. Fails the "no blobs" spirit of REQ-101. Follow-up only |
| 6 | **NVIDIA Jetson Orin Nano (SO-DIMM)** | A: GPU, 20 to 67 TOPS | 8 GB (A) | A: HDMI/DP, 1 x GbE, USB 3, PCIe | A: vendor BSP only | A: CUDA, many LLM runtimes | Not opened | A | Useful on the bench for model quality. Not a handheld product candidate: A: 7 to 25 W, no fanless fit (WP-010) |

Also seen, not ranked:

- **Radxa NX4** (RK3576 in a SO-DIMM-style module, P5): one Gigabit Ethernet, two USB 3 paths, PCIe0 x1, HDMI 2.1 and eDP sharing one PHY. No better than the CM4 for T3.
- **MYiR MYC-LR3576** (8 GB/64 GB RK3576 SoM): the Digi-Key page says "This product is no longer available at DigiKey" (V, P13). Its I/O was not opened (ASSUMPTION: it may expose both Ethernet MACs). Open its datasheet, and those of Forlinx and Firefly RK3576 modules, before the T3 module is chosen.

## 4. Check of the price-anchor module against the T3 list (REV-001 F31)

Source: Radxa CM4 product brief (P2) and the CM4 schematic v1.20 (P4). The schematic reading was a net-level extract with scrambled pin numbers; electrical-lead must confirm every pin against the original before layout.

| T3 need (requirement) | CM4 brings out | Gap |
|---|---|---|
| Two Gigabit Ethernet ports (REQ-107) | One. GMAC0 goes to an on-module RTL8211FS and its MDI pairs go to the connector. No second RGMII or second PHY on the connector pages (P4, sheets 7, 15, 21 to 23). RK3576 has a second MAC (the Flipper One uses two RTL8211F PHYs, P6) | **Second port must come from a USB 3 or PCIe Ethernet chip on the carrier.** REQ-108 (900 Mbit/s each way when bridging) is unproven over USB |
| HDMI (REQ-109, 121) | HDMI TX up to 4K120 (P2 section 4) | None on hardware. Mainline HDMI status in section 5 |
| DisplayPort (REQ-109) | DP up to 4K120 and 4-lane eDP up to 4K60 (P2). The DP lanes come from the USB3_OTG0 combo PHY on connector J1 with the AUX pair (P4, sheet 23) | **The same lanes carry USB 3, so DP and USB 3 on that USB-C port share the PHY.** Whether two DP lanes and one USB 3 lane can run together (the usual USB-C DP Alt Mode split) is ASSUMPTION; the RK3576 reference manual was not opened |
| USB 3, at least two host ports at 5 Gbit/s (REQ-111) | USB 3.2 Gen1 OTG/Host and USB 3.2 Gen2 (P2). Schematic: OTG0 (shared with DP) and OTG1 (on combo PHY1, shared with PCIe1 and SATA1) (P4, sheets 9, 23) | Two controllers only. A USB 3 hub is needed to give a USB-A port, the M.2 USB 3 lane and a USB Ethernet chip their share of 5 Gbit/s |
| Three USB 3 ports (REQ-123, Should) | Same two controllers | Needs the hub; not all ports at full speed together |
| PCIe for M.2 Key-B (REQ-110) | PCIe0 x1 Gen2 on combo PHY0, shared with SATA0 (P4, sheet 9). A second PCIe Gen2 x1 on PHY1 (P2) | M.2 PCIe is fine on PCIe0. Using PCIe1 for an Ethernet chip takes PHY1 away from USB3_OTG1. SATA on the M.2 socket would take PHY0 (A) |
| M.2 USB 2.0 and USB 3 lanes (REQ-110) | USB 2.0 pairs on J1 and J3B (P4, sheets 22, 23) | USB 3 lane via OTG1 or the hub |
| Wi-Fi 6, Bluetooth 5.2 or later (REQ-105, 106) | SKU option with Wi-Fi 6 and Bluetooth 5.4 on the module (P2 section 8). Certification of that module not opened | Prefer a separate pre-certified module on the carrier, as the Flipper One does (WXT2AM2101, P6). ASSUMPTION: certification status of Radxa's on-module radio |

**Result.** The CM4 gives T3 the SoC, HDMI, DP, PCIe0 and two USB 3 controllers. T3 still needs: a USB 3 hub, a second Ethernet chip, and a choice for PHY1 (USB 3 or PCIe1). The anchor price therefore covers the module only. Ask sourcing-scout to price the hub and Ethernet chip (ASSUMPTION: a small share of the carrier BOM) and to refresh the module price before the §9.1 T3 range is used. The Flipper One reaches the full list on RK3576 on a custom board, so the SoC is not the limit.

## 5. Mainline and NPU status (RK3576 and RK3588)

| Item | RK3576 | RK3588 | Source |
|---|---|---|---|
| Gigabit Ethernet MAC, GPU (Mali G52) | In Linux 6.12-rc1 (post dated 2024-09-24, now old) | A | P14 |
| HDMI and DisplayPort output | Patch titles seen in search results: "Add basic RK3576 HDMI output support" (2025-01), "Fix HDMI output on RK3576" (2025-06), "analogix_dp: Add support for RK3576" v2 (2026-03). Merge status of each is ASSUMPTION, not opened | A | search results only |
| H.264/H.265 video decode | Merged upstream (headline of a Collabora post; version not opened) | Merged | P15 |
| NPU | **Not in mainline Rocket yet.** RFC series dated 2026-07-17: the NPU probes and runs jobs with Rocket and Mesa Teflon on a ROCK 4D, but only the first operation per power session is correct and "full inference is not correct yet" (P10). A separate reverse-engineering effort on Linux 7.1-rc5 got single-task int8 convolution byte-exact; chained layers fail (P9) | Rocket driver and device-tree support under review and applied from 2025 (P12); Mesa Teflon userspace. Mainline kernel version of the driver not confirmed | P9, P10, P12 |
| Vendor NPU stack on RK3576 | RKNPU and RKLLM run on a mainline kernel with patches on a ROCK 4D: Llama-3.2-1B about 13 tok/s, Qwen2.5-1.5B about 9 tok/s, MobileNet about 169 fps (reported by the article's author, packaged as "Kiln") (P9) | A | P9 |
| Vendor kernel and OS | Debian 12 on Rockchip Linux 6.1 for the CM4 (P3) | A | P3 |

Reading for the requirements:

- **REQ-101 (mainline preferred).** RK3576 base support is mainline; the NPU is not. The Navi needs the vendor RKNPU driver (out of tree) until Rocket supports RK3576. REQ-101 allows a vendor kernel only with a documented update path; that path (pinned vendor BSP plus out-of-tree driver, with the mainline move tracked) must be written before T2 EVT.
- **REQ-154 (at least 5 words per second).** The reported 9 tok/s for Qwen2.5-1.5B is about 6.9 words per second at 1.3 tokens per word (ASSUMPTION: the ratio). That is only a small model; model choice and quality belong to edge-ai-engineer (WP-006).
- **REQ-166 and REQ-411 (licences).** ASSUMPTION: RKLLM's runtime is a proprietary binary (GitHub page refused). edge-ai-engineer enters it in the licence register and confirms the terms before the Navi depends on it.
- **Flipper One as a reference.** It claims mainline Linux with Collabora's help and a Debian-based OS; the CNX author doubts the no-blobs claim for Wi-Fi and cellular (P6).

## 6. Regulatory domain fixed against root (REV-002 F50, REQ-419(c))

What was verified: the kernel's regulatory documentation says a user sets the domain with `iw` ("This will request the kernel to set the regulatory domain to the specified alpha2"), drivers can also hint a country, and the database can be built into the kernel as firmware (P11). On a stock image, root can therefore change the domain. The page does not cover self-managed or firmware-enforced domains, and my fetch of the kernel `reg.c` source failed, so the mechanisms below are ASSUMPTION until tested.

| Option | How it would work | Strength | Cost and risk |
|---|---|---|---|
| **M1: locked release image** (ASSUMPTION) | Read-only, dm-verity-protected rootfs; signed kernel and images (REQ-455, 456); kernel lockdown; regulatory database built into the kernel and the Canada-only rule set compiled in; a small kernel patch that ignores user and country-IE hints so only the configured region applies; the MCU supplies the region at boot over the REQ-505 link | Holds against root on a release image. Needs no new hardware | Not true on development builds: REQ-455 lets Matthew unlock his own builds, and an unlocked build is by definition bypassable. REQ-419(c) must say "release image" and mark development builds |
| **M2: radio co-processor owned by the MCU** (ASSUMPTION) | Wi-Fi and Bluetooth on a small radio processor whose signed firmware enforces the country and accepts region changes only from the MCU; Linux sees a network interface over SPI or SDIO | Strongest: root on Linux has no path to the radio settings | Changes AA-5 and REQ-105 (needs a dual-band Wi-Fi 6 co-processor module with ISED certification, not found or opened). More software to own |
| M3: firmware-managed regdomain in a module (ASSUMPTION) | A module whose own firmware or OTP fixes the country | Not tested; Linux drivers differ and root may still send country commands | Needs a datasheet check per module |

**Recommendation to the architect.** Treat M1 as the Proto-A and T2 baseline, and revise REQ-419(c) under change control to "cannot be changed from Linux userland, root included, on a signed release image" (REV-002 F50 asked for change control, not a quiet waiver). Keep M2 as the stronger T2 or T3 option for the WP-018 ADR. Before the ADR names a mechanism, run experiment E1 (section 8) on the dev kit. The Flipper One's Wi-Fi module is an MT7921AUN USB part (P6); I did not open whether its regulatory domain is host-controlled (ASSUMPTION: it is, under mac80211).

## 7. Tethered Navi dev kit for T1 Proto-A

### 7.1 Requirements for the kit

- Same SoC family as T2 and T3 (AA-3), 8 GB so the T3 memory case is covered, and a path to test the T2 floor of 4 GB (REQ-102, WP-006).
- NPU runtime the Navi will use (REQ-104). On RK3576 that is RKNPU and RKLLM until Rocket catches up.
- USB link to the T1 board with the REQ-505 protocol (REQ-514), either role. The Navi calls T1's tools only through the REQ-081 API, the confirm gate and the REQ-419 limits.
- Microphone in and audio out for push-to-talk tests (REQ-153, 167, 259), network for Wi-Fi tests (REQ-105), storage of at least 32 GB (REQ-103, T2 floor).

### 7.2 Recommendation: Radxa ROCK 4D, 8 GB

Verified specifications (P7, RAD-DOC-0147 rev 1.3):

- RAM: 2, 4, 8 or 16 GB LPDDR5 (section 3.1). Storage: one eMMC (8 to 128 GB) or UFS 2.0 connector (64 GB to 1 TB), and a microSD slot (section 3.2).
- Wi-Fi 6 and Bluetooth 5.4 on board, external antenna connector. One Gigabit Ethernet port, PoE only with a separate HAT.
- USB: one USB 3.0 Type-A host, one USB 3.0 Type-A OTG/host (the only OTG-capable port), two USB 2.0 Type-A hosts (section 6.5).
- 4-ring 3.5 mm jack with analog headphone output and microphone input (section 6.7). One HDMI 2.1 output, a 4-lane MIPI DSI connector, and a PCIe 2.1 x1 FPC connector; no DisplayPort and no M.2 slot (sections 3.2, 6.6, 6.8).
- 40-pin header with up to 5 UARTs and one I2S (section 6.1.1).
- Power: 5 V on USB-C or GPIO pins; at least 25 W recommended under full load (section 4.1). Commercial 0 to 60 degrees C (section 5). Availability guaranteed until at least September 2034 (section 8).
- It is the test board in both open NPU efforts (P9, P10), so it has the best chance of working with mainline experiments.

Why not the CM4 plus IO board first: it needs the IO board (US$26.23, P3) and a module whose live price was not found; its IO board has an M.2 M-key slot, not the Key-B the T3 socket needs, so it does not test the T3 M.2 case either. Buy it at T2 EVT when the module itself is carried onto a carrier.

Not suitable: Newegg's ROCK 4D listing (P16). It is a third-party item sold by GGnix that ships from China, titled "4GB", priced at $239.98 with no currency code, and its feature list describes a different product.

### 7.3 Price evidence (for program-manager to add to PR-002, WP-004)

| Item | Price | Seen | Stock | Source |
|---|---|---|---|---|
| Radxa ROCK 4D, 8 GB (SKU 007196) | EUR 74.50 including VAT (EUR 61.57 without) | 2026-12-02 | Not in stock, 2 to 4 weeks | https://www.tinytronics.nl/en/development-boards/single-board-computers/radxa-rock-4d-rk3576-8gb |
| Radxa ROCK 4D, 6 GB | US$138.95 (about CAD 198 at AS-04's 1.4265) | 2026-12-02 | "Low stock", ships in 1 to 2 business days; Canada quote by request (duties and taxes included), shipping at checkout | https://ameridroid.com/products/radxa-rock-4d-6gb |
| eMMC module, 64 GB (same page) | US$54.95 (about CAD 78) | 2026-12-02 | Not stated | https://ameridroid.com/products/radxa-rock-4d-6gb |

Cautions:

- **The two prices disagree.** The 8 GB board is listed at about half the price of the 6 GB board, and the 8 GB listing is out of stock. The 8 GB price may be stale (ASSUMPTION), and memory prices are volatile (AS-07). The EUR figure is not a quote to Canada.
- **Two sources for the 8 GB board were not found.** The other sources seen were an Indian retailer (INR 14,986 including GST, no per-variant price, stock unclear) and the Newegg listing above; neither is usable. Per the 30-day rule in PR-001, sourcing-scout must refresh and confirm a Canadian-shipping price before Matthew approves anything.
- **Fallback.** If 8 GB cannot be had at a sane price, the 6 GB board at US$138.95 still meets the T2 floor of 4 GB (REQ-102) and still runs the Navi benchmark; the 4 GB floor can be tested with a memory limit (ASSUMPTION). The 8 GB case for T3 headroom would then wait.
- **Budget.** The Proto-A Linux dev-kit line is CAD 250 to 500 for the board, storage, cooling, supply, microphones and speaker (§9.2). The 6 GB board plus a 64 GB eMMC module is about CAD 276 before shipping, duty, cooling, supply and audio parts, which is inside the line but leaves little room; a microSD card instead of eMMC saves about CAD 78 less the card (card price not opened). Program-manager decides against the CAD 2,500 envelope (D-03).

### 7.4 Tether notes for firmware-engineer (WP-020) and power-engineer (WP-005)

- Role choice: the ROCK 4D has host ports on Type-A and a single OTG-capable Type-A port. Simplest tether: T1's USB device port to a ROCK 4D host port with the T1 as a CDC serial device; the Linux side starts the REQ-505 link. A reverse role (ROCK 4D as a gadget) needs the OTG port and a cable; whether the Type-A OTG port is usable in device mode without a jumper is ASSUMPTION.
- Power: the board's USB ports supply up to 2.8 A in total (P7 section 6.5). T1 bring-up must stay on a current-limited supply (REQ-409); the tether cable must not back-feed or charge a T1 cell from the dev kit without power-engineer's approval.
- The dev kit's radio is a general-purpose Wi-Fi module. It is outside the region-lock claim (REQ-419(d)) and is used on the bench only, in Canada (REQ-417, AS-09).

## 8. Follow-up and Proto-A experiments

Follow-up lookups (datasheet-researcher, sourcing-scout; I could not open these pages):

1. Radxa CM4 live price at two retailers that ship to Canada, 8 GB with Wi-Fi; Radxa CM5 brief; Raspberry Pi CM5 datasheet; NXP i.MX 8M Plus data sheet; QCS6490 and Jetson module briefs.
2. RK3576 SoMs that expose both Ethernet MACs (MYiR, Forlinx, Firefly), with a second distributor each.
3. RK3576 reference manual (PHY sharing, DP Alt Mode lane split, 2 GMAC).
4. ISED certification listing for the dev-kit Wi-Fi modules and for the Flipper One's module.

Proto-A experiments on the dev kit (nothing here needs a purchase beyond PR-002):

- **E1, regulatory bypass (F50).** As root on a stock image, change the domain with `iw`, replace the regulatory database and the Wi-Fi firmware; repeat on a locked image (M1). Record every bypass found.
- **E2, tether.** Bring up the REQ-505 link between a T1 dev board and the dev kit in both USB roles; kill and restart either side.
- **E3, bridging.** Throughput through a USB 3 Gigabit Ethernet adapter on a hub, to test REQ-108 and the second-port plan on the CM4.
- **E4, NPU.** RKLLM on the vendor kernel against the mainline-plus-patches setup, with WP-006's models; measure REQ-154.
- **E5, boot time and suspend.** From power to "Navi ready" (REQ-117) on eMMC, UFS and microSD.

## 9. Sources (opened 2026-12-02 unless noted)

| ID | Source | Used for |
|---|---|---|
| P1 | Notebookcheck, 2025-09-06: https://www.notebookcheck.net/Cheap-but-capable-compute-module-with-octa-core-ARM-CPU-goes-on-sale.1107431.0.html | The S5 anchor is the Radxa CM4; US$70 (4 GB/32 GB) and US$115 (8 GB); HDMI, DP, eDP, one PCIe Gen2, dual SATA |
| P2 | Radxa CM4 product brief RAD-DOC-0151: https://dl.radxa.com/cm4/docs/radxa_cm4_product_brief.pdf, sections 2, 3, 4, 8, 9 | SoC, NPU, RAM, eMMC, one GbE PHY, HDMI, DP, USB 3, PCIe, SATA, Wi-Fi SKUs, availability to September 2034. The brief gives two operating-temperature ranges for RK3576 (0 to 60 degrees C in section 4, 0 to 70 in section 8); confirm before use |
| P3 | CNX Software, 2025-09-05: https://www.cnx-software.com/2025/09/05/radxa-cm4-a-raspberry-pi-cm4-replacement-with-rockchip-rk3576-edge-ai-soc-up-to-16gb-ram/ | Debian 12 on Linux 6.1, no mainline claim, AliExpress prices |
| P4 | Radxa CM4 schematic v1.20: https://dl.radxa.com/cm4/docs/hw/radxa_cm4_schematic_v1.20.pdf, sheets 7 to 9, 12, 15, 16, 21 to 23 | Connector signals, one Ethernet MAC, PHY sharing. Net-level reading, pin numbers not verified |
| P5 | Radxa NX4 schematic v1.11: https://dl.radxa.com/nx/nx4/hw/radxa_nx4_schematic_v1.11.pdf, sheets 10, 16, 18, 21 to 23 | NX4 I/O |
| P6 | CNX Software, 2026-11-18: https://www.cnx-software.com/2026/11/18/flipper-one-a-rockchip-rk3576-powered-portable-arm-linux-computer-and-networking-multi-tool/ | Flipper One I/O on RK3576, mainline claim, module choices |
| P7 | Radxa ROCK 4D product brief RAD-DOC-0147 rev 1.3: https://dl.radxa.com/rock4/4d/docs/radxa_rock4d_product_brief.pdf, sections 3 to 8 | Dev kit specification |
| P8 | (unused ID) | |
| P9 | CNX Software, 2026-07-15: https://www.cnx-software.com/2026/07/15/reverse-engineering-brings-rk3576-npu-support-to-open-source-rocket-driver-for-mainline-linux/ | RK3576 NPU not in Rocket mainline; vendor stack numbers |
| P10 | LKML RFC PATCH 0/9, 2026-07-17: https://lkml.iu.edu/2607.2/02907.html | RK3576 NPU RFC status and limits |
| P11 | Linux wireless regulatory documentation (v6.8): https://www.kernel.org/doc/html/v6.8/networking/regulatory.html | Userspace can set the domain with `iw`; built-in regulatory database |
| P12 | LKML, 2025-08-11: https://lkml.indiana.edu/hypermail/linux/kernel/2508.1/02319.html | Rocket NPU device-tree patches for RK3588 boards applied |
| P13 | Digi-Key MYC-LR3576 listing: https://www.digikey.com/en/products/detail/myir-tech-limited/MYC-LR3576-64E8D-220-C/25659369 | "No longer available at DigiKey" |
| P14 | Banana Pi forum, 2024-09-24: https://forum.banana-pi.org/t/overview-of-rk3576-mainline-kernel-support/19073 | GMAC and GPU in 6.12-rc1 (old) |
| P15 | Collabora, 2026-03-02: https://www.collabora.com/news-and-blog/blog/2026/03/02/running-mainline-linux-u-boot-and-mesa-on-rockchip-a-year-in-review/ | RK3576 support arrived; video decoders merged (headline only) |
| P16 | Newegg ROCK 4D listing: https://www.newegg.ca/p/3C6-03P9-002A3 | Rejected as unreliable (section 7.2) |

Tinytronics and Ameridroid pages are cited with their URLs in section 7.3.

## 10. Decisions needed

1. **Matthew or architect:** accept the ROCK 4D (8 GB, 6 GB fallback) as the Navi dev kit for program-manager to add to PR-002. No purchase without Matthew's approval.
2. **Architect (WP-018):** change REQ-419(c) to "signed release image", or choose M2 (radio co-processor) for the Wi-Fi design; name the mechanism in the ADR after E1.
3. **Architect:** accept that AA-2 and AA-3 hold for T2 and conditionally for T3, and that the §9.1 T3 anchor needs the carrier silicon and a refreshed price before use (F31).
4. **Architect:** assign follow-up lookups 1 to 4 in section 8 to the workers before the architecture gate.
