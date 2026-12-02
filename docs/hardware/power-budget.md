# T1 power budget (WP-005; REV-003 fix round WP-029)

- Owner: power-engineer. Date: 2026-12-02. Status: proposal for the architecture gate (delta review of REV-003 pending).
- Architecture, sources and part choices: `docs/hardware/power-architecture.md`. **Every figure below is produced by `python3 -I tools/power_budget.py`** (section numbers in brackets refer to the script output). Change an ASSUMPTION in the script and re-run.
- Datasheet citations (URL plus section) are in section 0 of the architecture file. Tags: **DS** = datasheet value read from an extract; **A** = ASSUMPTION.
- Method: average battery current = (3V3 loads x 3.3 V / (eta 0.88 x 3.7 V)) + backlight + quiescent; then **x1.2 margin** (charter minimum).
- **Cell (REV-003 R3-F01):** Varta 56457 201 016, **1,000 mAh typical, 950 mAh minimum (A: from the sibling sheet, the 016 sheet leaves it blank), 1,000 mA maximum charge, PCM over-current trip 2.0 to 4.5 A (8 to 16 ms)**. Usable capacity x0.95 to the 3.0 V cut-off (A); worst case adds x0.80 for 500 cycles (A: sibling sheet, 800 mAh of 1,000). So worst-case usable is 722 mAh and fresh typical is 950 mAh. The earlier 1,320/1,400 mAh and 1,980 mA figures were a different pack's table and are withdrawn (architecture section 9).
- **The budget still models the STM32WB55 and the old backlight figures.** The U585 re-base is REV-003 R3-F10 (not in this round). The architect's cross-check (13.0 h and 10.4 h) was on 1,320 mAh and no longer stands: re-run it on the figures below.

## 1. Result against the requirements

| REQ | Target (T1) | Result | Margin | Basis |
|---|---|---|---|---|
| REQ-305 P1 standby | >= 14 days | 156 days worst case, 196 typical; 135 days worst case with BLE advertising (A); includes thermistor sampling (+19 uA) | 11x | [5], [13] |
| REQ-305 P2 tools | >= 8 h | **10.1 h worst case, 13.3 h typical** (71.3 mA with the 20% margin, which now includes 1 mA for the charger's battery monitor, A) | 1.26x | [4] |
| REQ-304 charge time | <= 3 h (Should) | 2.4 h typical, 2.65 h minimum cell and minimum input, no load; **3.07 h** in the one worst corner (minimum cell, minimum input, P2 running): 4 minutes over a Should | none in that corner | [2] |
| REQ-303 no charge loss in P2 on 15 W | shall | 1.86 W available at the minimum ILIM ceiling against 0.22 W P2 average | 8x on average; peaks make the cell supplement | [9] |
| REQ-308 ship mode | >= 50% after 6 months (Should) | 65% left at 3%/month self-discharge (A), 53% at 5%/month | 3 to 15 points | [6] |
| REQ-307 low-battery margin | set | Stop at 3.2 V (cut-off 3.0 V + 0.2 V sag margin); PCM UV 2.3 V backstop | n/a | architecture 7 |
| **REQ-314** charge limits at power-on defaults | within the cell maxima | Worst-case charge current with ICHG at its 2,048 mA default: **0.873 A, 87% of the 1.0 A maximum** (R_ILIM 750 ohm), 13% margin | 13% | [1] |
| **REQ-315** discharge over-temperature | whole discharge range | Covered 3.0 to 4.2 V when SYS_MIN is set to 3.0 V; standby sampling every 60 s; the cold limit saturates at about -6.5 C (see [12]) | see section 8 | [12], [13] |
| **REQ-321** peak current with 20% margin | under the PCM's 2,000 mA | **1,879 mA at a loaded 3.0 V** (worst trips, IR in the arbiter group): 6% headroom; 1,549 mA (22% headroom) with rule R3 | 6% to 22% | [10] |
| REQ-306 gauge +/-5% | shall | **Not proved:** the MAX17048 datasheet gives no numeric SOC accuracy | unknown | DS p. 5, 7 |
| REQ-609 -10 C | should | Cell range is -10 to +60 C (016 sheet). The charger's TS ADC saturates at 80% = about -6.5 C, so firmware cannot tell -10 C from -6.5 C: operation is allowed only down to -6.5 C unless a second NTC divider is added | conflict | [12] |

## 2. Per-mode battery current (T1)

| Mode | Definition | Battery current | With 20% margin |
|---|---|---|---|
| Off (ship mode) | BATFET disabled, gauge hibernating, PCM, RTC backup | 36.5 uA | 43.8 uA |
| Sleep (P1 standby) | MCU Stop 2, radios asleep, display and SD gated off, **TS sampled every 60 s** | 135 uA | 162 uA |
| Idle | Screen on 100% at 60% backlight, MCU 64 MHz, no RF, SD idle, charger monitor on | 42.4 mA | 50.8 mA |
| Active (P2 average) | Profile of section 4 | 59.4 mA | 71.3 mA |
| TX peak, Sub-GHz | CC1101 +10 dBm 915 MHz, screen on, no NFC | 82 mA | 98 mA |
| NFC field on at the datasheet ceiling | ST25R3916 350 mA rms (DS) | 405 mA | 487 mA |
| 125 kHz field on (EM4095 at 5 V) | 103 mA at 5 V typical, 167 mA at the 250 mA antenna limit (A) | 155 mA typical; 290 mA at the limit (3.2 V) | 186 mA typical |
| Arbiter-valid worst case, **IR in the arbiter group** | One of NFC, 125 kHz, Sub-GHz TX, IR TX, plus both headers at the worst trips (217 / 268 mA), SD write, vibration, speaker, backlight 100%. NFC is the largest | 1,468 mA at 3.2 V; **1,566 mA at 3.0 V** | 1,762 mA at 3.2 V; **1,879 mA at 3.0 V** |
| Same, with rule R3 (SD, vibration, speaker refused while NFC or IR is on) | | 1,291 mA at 3.0 V | 1,549 mA at 3.0 V |
| IR outside the arbiter (the REV-003 case) | IR 150 mA added to NFC or the 125 kHz field | | NFC+IR 1,973 mA at 3.2 V, **2,104 mA at 3.0 V**; 125 kHz+IR 1,829 / 1,951 mA |
| Worst-case simultaneous, no arbiter | All tools on, IR included, headers at 200 / 250 mA, backlight full | 1,660 mA at 3.7 V; 1,919 mA at 3.2 V | **2,303 mA at 3.2 V** (at the worst trips 2,360 mA) |

**Loaded cut-off voltage.** REQ-307 stops the device at 3.2 V and keeps a 0.2 V margin for sag, so the cell terminal can reach 3.0 V (the cell's recommended discharge cut-off) under a peak load before firmware reacts. Power is conserved, so a lower voltage means more current: all corners are computed at 3.2 V and at 3.0 V, and the 3.0 V figure is the design corner.

**Converter-efficiency sensitivity of the 1,879 mA corner** (3.0 V, worst trips, NFC): 1,957 mA if the 3V3, 5V and backlight converters are all 0.85; **2,080 mA (over the trip) if all are 0.80**. The TPS63802 and TPS61023 efficiency curves were figures only and are not read, so the 6% headroom is only as good as eta 0.88 / 0.90 / 0.85. Rule R3 raises the headroom to 22% (1,717 mA at eta 0.80). This is why R3 is recommended, not optional (DECISIONS NEEDED).

The PCM over-current trip is 2.0 to 4.5 A with an 8 to 16 ms delay (all three Varta sheets). A transient shorter than 8 ms does not trip it, but the budget does not rely on that. The header limits (217 / 268 mA worst trips) are set by this check; a higher limit needs a cell with a higher PCM threshold.

## 3. Standby and ship-mode drain, line by line

Standby P1 (script section 5; 3V3-side loads counted at the battery for conservatism):

| Item | uA | Basis |
|---|---|---|
| STM32WB55 Stop 2 with RTC (2.1 uA at 1.8 V, doubled for 3.3 V) | 4.2 | DS Table 8 plus A |
| CC1101 SLEEP (max) | 1.0 | DS Table 4 |
| ST25R3916 power-down | 1.0 | DS (0.6 uA at 5 V, rounded up) |
| MAX17048 hibernate (max) | 5.0 | DS p. 2 |
| BQ25896 battery-only, High-Z, BATFET on (max) | 60.0 | DS 8.5 |
| TPS63802 Iq (11 uA typ, doubled) | 22.0 | DS 8.5 |
| TPS61023 shutdown, 2 x TPS2553 off | 2.2 | DS 6.5 |
| Display module sleep leakage | 10.0 | A |
| microSD switched off, IR receiver gated | 1.0 | A |
| Pull-ups, dividers, misc | 10.0 | A |
| **Thermistor (TS) sampling every 60 s, REV-003 R3-F02** | **19.0** | conversion up to 1 s (DS 9.2.8); charger REGN, ADC and TS bias 1 mA (A); MCU awake 20 ms (A) |
| **Total** | **135.4** | with margin 162.5 |

The TS sampling cost depends on two unread figures: the charger's current while the battery monitor runs (A: 1 mA) and the typical conversion time (DS gives only "maximum 1 second"). If the conversion takes 0.1 s the cost is 4 uA. Alternatives: 30 s costs 38 uA, 120 s costs 9.5 uA, 300 s costs 3.8 uA. 60 s is chosen because nothing in standby can heat the cell quickly (116 uA load), so only an external heat source matters and the cell's thermal time constant is minutes. **Bench-measure it at EVT.**

Standby time adds cell self-discharge (A: 3%/month; the cell sheets give none): 40 uA equivalent on the fresh typical cell, 30 uA on the worst-case cell. Totals 202 uA and 193 uA (margin included) give 196 and 156 days.

Ship mode (script section 6):

| Item | uA | Basis |
|---|---|---|
| BQ25896 battery-only, High-Z, BATFET disabled (max) | 23.0 | DS 8.5 |
| MAX17048 hibernate (max) | 5.0 | DS p.2 |
| Cell PCM quiescent | 6.0 | A (not on the Varta sheets) |
| RTC backup LDO and STM32 VBAT (REQ-311 option) | 1.5 | A |
| Reverse-battery P-FET leakage | 1.0 | A |
| **Total** | **36.5** | |

Six months: 160 mAh of drain plus 171 mAh of self-discharge at 3%/month on the 950 mAh minimum cell leaves 65%; at 5%/month 285 mAh leaves 53%. Self-discharge dominates and is unknown: **get it from Varta**.

## 4. P2 Tools profile (screen on half the time) and its duty cycle

REQ-305 leaves the P2 duty cycle to WP-005. This is the proposal; change it only by changing the script.

| Load (3V3 rail unless noted) | On current | Duty | Average | Basis |
|---|---|---|---|---|
| STM32WB55 run 64 MHz (107 uA/MHz x 64) | 6.85 mA | 100% | 6.848 mA | DS Table 8 (derived) |
| BLE RX (4.5 mA), 5% | 4.5 mA | 5% | 0.225 mA | DS features |
| BLE TX 0 dBm (5.2 mA), 1% | 5.2 mA | 1% | 0.052 mA | DS features |
| Display panel and logic | 5.0 mA | 50% | 2.500 mA | A |
| Display panel asleep | 0.02 mA | 50% | 0.010 mA | A |
| CC1101 RX 915 MHz (15.7 mA) | 15.7 mA | 25% | 3.925 mA | DS Table 4 |
| CC1101 TX +10 dBm 915 MHz | 30.7 mA | 1% | 0.307 mA | DS Table 4 |
| CC1101 IDLE | 1.7 mA | 10% | 0.170 mA | DS Table 4 |
| ST25R3916 reader field on | 100 mA | 10% | 10.000 mA | A (DS ceiling 350 mA rms) |
| (125 kHz front end: on 5V0, see the roll-up below) | | | | |
| IR LED TX | 150 mA | 0.5% | 0.750 mA | A |
| IR receiver module | 0.35 mA | 20% | 0.070 mA | A |
| microSD active | 30 mA | 10% | 3.000 mA | A |
| microSD idle | 0.3 mA | 90% | 0.270 mA | A |
| RGB and TX LEDs | 5 mA | 20% | 1.000 mA | A |
| Vibration motor | 80 mA | 1% | 0.800 mA | A |
| Speaker | 40 mA | 2% | 0.800 mA | A |
| Header 3V3 accessory | 25 mA | 20% | 5.000 mA | A |
| **3V3 rail average** | | | **35.73 mA** | |

| Roll-up (battery side) | mA |
|---|---|
| 3V3 loads: 35.73 mA x 3.3 V / (0.88 x 3.7 V) | 36.21 |
| Backlight: 150 mW x 60% x 50% duty / 0.85 / 3.7 V (A) | 14.31 |
| EM4095 125 kHz front end on 5V0: (7 mA + 0.64 x 150 mA antenna peak) = 103 mA x 5 V x 5% duty / 0.90 / 3.7 V (A) | 7.73 |
| Quiescent: BQ25896 60 + TPS63802 11 + MAX17048 40 + misc 20 uA + **charger battery monitor and REGN while running 1,000 uA (A, R3-F02)** | 1.13 |
| **Average** | **59.4** |
| With 20% margin | 71.3 |

Run time: 950 mAh / 71.3 mA = 13.3 h fresh; 722 mAh / 71.3 mA = 10.1 h worst case.

Sensitivity (worst-case cell, margin included): backlight 100% with the NFC field at 100 mA: 83 mA, 8.7 h. NFC field at 200 mA: 83 mA, 8.7 h. **Both: 95 mA, 7.6 h, which is under the 8 h target** (the earlier claim that the target holds even if both double came from the 1,320 mAh cell and is withdrawn). The P2 target holds at the stated assumptions and fails by 0.4 h if both the backlight and the NFC duty are twice as large; the fix is a measured backlight and NFC duty at EVT, not more margin here.

## 5. Per-rail budget

| Rail | Source | Normal load | Worst-case load | Limit | Notes |
|---|---|---|---|---|---|
| VBUS | USB-C 5 V | up to 0.53 A (ILIM ceiling 0.42 to 0.53 A, R_ILIM 750 ohm) | same | eFuse about 1.5 A (to be lowered, see architecture 1); OVLO 6.0 V; survives 23 V (28 V abs max) | Input power at least 1.86 W after charger loss, at most 2.76 W before it |
| BAT / SYS | Cell, charger power path | P2 average 59 mA | **1,566 mA at 3.0 V loaded with the arbiter (IR included, worst trips); 1,919 mA at 3.2 V without it** | PCM 2.0 A min; charge max **1.0 A** | SYS minimum set to 3.0 V by firmware (default 3.5 V) |
| 3V3_MAIN | TPS63802 | 36 mA average (P2) | 589 mA under rules R1 to R3 (NFC combination); 959 mA if they were not enforced | 2 A capability (DS) | Junction 71 to 78 C under the rules, 85 to 95 C without: see section 7 |
| 5V0 | TPS61023 | 0 (off) | 268 mA (5V header) **or** 167 mA (EM4095 at its ceiling), never both (R2) | 3.7 A switch (DS); 300 mA sustained rule | Header off by default (REQ-072); LF supply has its own switch (architecture 14) |
| 3V3 header | TPS2553 off 3V3_MAIN | 0 | 199 mA typ, 217 mA max | R_ILIM 130 k | Fit I = 25.9 A*kohm / R to the three datasheet points (1295, 520, 130 mA at 20, 49.9, 210 k; within 6%): **bench-verify** |
| 5V header | TPS2553 off 5V0 | 0 | 247 mA typ, 268 mA max | R_ILIM 105 k | Same |
| GPIO pins | MCU | 20 mA each (REQ-071) | **total <= 100 mA** (A: STM32WB55 Table 21 not opened) | | Conflict with REQ-085, see architecture 12 |
| Chip-slot contacts (REQ-220) | none | 0 | 0 | Unpowered until a reviewed later design (then limited, REQ-309) | |
| USB host, M.2 | not on T1 | | | | T3 modem: not budgeted here |

REQ-070 to 072 and 309: the header power outputs are limiters in series with each rail, enabled only by the MCU, default off, short-circuit tolerant (current limit plus thermal shutdown, DS), and the total is bounded by the worst trips (217 + 268 mA).

## 6. Charge arithmetic (script sections 1 and 2)

- **Cell maximum charge current 1,000 mA** (Varta sheet for 56457 201 016 at texim id=136639 and the sibling 201 012 sheet at Farnell 2026383; the Farnell 3770113 table's 1,980 mA is the 503759 8HH pack's).
- Input ceiling: R_ILIM = **750 ohm** (E96, 1%), K_ILIM 320 / 355 / 390 A*ohm (DS 8.5): 0.422 / 0.473 / 0.525 A. The smallest R_ILIM that holds 100% of the cell maximum is 655 ohm, and 90% needs 728 ohm; 750 ohm gives 87%.
- Worst-case battery charge current with no system load: **0.873 A at 3.0 V** (5.25 V input, K 390, R +/-1%, eta 0.95 as an optimistic bound, system floor 3.0 V because SYS_MIN cannot be set lower, DS REG03), 0.794 A at 3.3 V, 0.708 A at 3.7 V, 0.624 A at 4.2 V. The old 402 ohm would give 1.63 A at 3.0 V against the 1.0 A reading.
- Why 3.0 V is the floor: the charger converts at SYS (at least SYS_MIN, 3.0 to 3.7 V) and the BATFET passes the same current into a lower VBAT. Below 3.0 V the charger precharges at 128 mA default (IPRECHG 64 to 1,024 mA, DS REG05) up to the 2.8 to 3.1 V rising threshold (DS REG06).
- Minimum CC-phase current (4.75 V, K 320, R +1%, 3.9 V, no load): 0.48 A; typical 0.56 A.
- Charge time model (A: CC phase reaches 75% of capacity, then constant-voltage decay to 64 mA): typical cell no load 1.34 h + 1.09 h = **2.43 h**; minimum cell at the minimum input 2.65 h; with P2 running 2.74 h typical and 3.07 h worst; aged cell 2.23 h. Bench measurement is the verification (REQ-304 is a Should).
- **Termination and timer limits:** the charger's termination current minimum is 64 mA (the cell recommends 10 mA), and its shortest safety timer is 5 h (the cell recommends 3.5 h); DS REG05 and REG07. Both stop charging earlier or add a backstop and are safe, but the 5 h timer is longer than the cell's recommendation and the 12 h power-on default is longer still. The charge window and the PCM carry the safety case; Varta's view of 5 h should be sought with the capacity confirmation.
- Power-on defaults versus the cell: ICHG 2,048 mA, IINLIM 500 mA, EN_ILIM 1, timer 12 h, ITERM 256 mA, SYS_MIN 3.5 V (DS Tables for REG00 to REG07).

## 7. Thermal (script section 8; ambient inside the case 50 C, A)

| Part | Condition | Loss | R_theta_JA | Junction | Flag |
|---|---|---|---|---|---|
| BQ25896 | Charging at the new input ceiling, 5.25 V x 0.525 A, eta 0.925 | 0.21 W | 40 / 60 / 80 C/W (A: DS value not read) | 58 / 62 / 67 C | None (was 65 / 73 / 81 C at the 402 ohm ceiling) |
| TPS63802 | NFC at ceiling + header at worst trip, SD, vibration, speaker refused (R3): 589 mA | 0.26 / 0.34 W (eta 0.88 / 0.85) | 81 C/W (DS 8.4) | 71 / 78 C | None |
| TPS63802 | No NFC or IR: SD, vibration, speaker, header at worst trip, CC1101 TX: 490 mA | 0.22 / 0.29 W | 81 C/W | 68 / 73 C | None |
| TPS63802 | **What R1 and R3 forbid:** NFC + IR + SD + vibration + speaker + header: 959 mA | 0.43 / 0.56 W | 81 C/W | 85 / 95 C | **Flag at eta 0.85** |
| TPS61023 | 5V header at worst trip alone (R2: 125 kHz field off): 268 mA | 0.15 / 0.24 W (eta 0.90 / 0.85) | 142.7 C/W (DS 6.4, standard) / 91.4 (TI EVM) | 71 / 84 C standard; 64 / 72 C EVM | **Close to the line at eta 0.85 on the standard figure** |
| TPS61023 | EM4095 at its 250 mA antenna ceiling alone: 167 mA | 0.09 / 0.15 W | 142.7 C/W | 63 / 71 C | None |
| TPS61023 | **What R2 forbids:** header at worst trip + EM4095 ceiling: 435 mA | 0.24 / 0.38 W | 142.7 C/W | 84 / 105 C | **Flag at eta 0.85** |
| eFuse | at the ILIM ceiling 0.53 A, 45 mohm max | 12 mW | not read | negligible | None |
| TPS2553 | 217 mA, 135 mohm max | 6 mW | not read | negligible | None |
| Cell | Charging at up to 0.87 A | not computed | | Charge window 0 to 45 C is the limit | Cut-off in section 5 of the architecture file |

**Sustained-load rules (REV-003 R3-F04, section 9 below).** The old rules ("5V0 at most 300 mA, 3V3 at most 600 mA") could not be enforced: firmware can switch a header output on or off but cannot cap what an accessory draws. The header current is bounded by the limiters (217 / 268 mA worst trips), so the rules are now exclusions that firmware can enforce.

## 8. Discharge temperature coverage (REQ-315, R3-F02; script sections 12 and 13)

| State | What reads the thermistor | Covered range | Gap and fix |
|---|---|---|---|
| Running (idle, P2, TX peak) | Secure world, about once a second, charger battery monitor on | 3.0 to 4.2 V with SYS_MIN = 3.0 V | Without the write the monitor stops at 3.5 V (DS: "only active when V(BAT) > SYS_MIN"): ship mode at 3.7 V if the write or read-back fails |
| Boot stage | Same write and read-back before the first load switch is enabled | Same | Refuse to boot without VBUS below 3.3 V; ship mode instead |
| Stop 2 standby | RTC wake every 60 s, one-shot conversion | Same | Cost +19 uA (section 3) |
| Recovery image (after 3 watchdog resets) | Same check at 1 s, or ship mode | Same | Without it the recovery image must not run on battery alone |
| MCU hung | Independent watchdog resets the MCU in about 2 s (A); every load switch has its enable pulled low, so a reset removes the loads | Hardware, firmware-independent | Test: MCU held in reset, all enables low, standby current only |
| Charger watchdog reset | SYS_MIN reverts to 3.5 V (not on the retained list, DS 9.3.1) | Running state loses 3.0 to 3.5 V | Firmware re-writes SYS_MIN after any charger watchdog fault (REG0C) |

Readings (script section 12, nominal RT1 9.53 k, NTC 10 k B 3380):
- Hot stop: TS <= 25.1% of REGN. Every tolerance corner (R25 +/-1%, B +/-1%, RT1 +/-0.1%) is at or below 60 C there; nominal 58.4 C. ADC step 0.47% (DS), about 0.8 C per step at 60 C. **A:** the TS register layout (REG10) was in the part of the datasheet extract that was cut off; the 21 to 80% range and the 0.47% step are from the electrical table.
- Cold: **the TS ADC saturates at 80% of REGN, which is -6.5 C.** A saturated reading cannot be told from -10 C. REQ-315's -10 C limit is therefore only enforceable as "stop at the saturation point" (-6.5 C), and REQ-609 (run to -10 C, Should) is then not met without a second NTC divider, which the architecture rejected earlier because it loads the TS network. Decision for the architect.

**Residual risk after these changes:** a hot cell with a running MCU is covered by firmware, with the MCU watchdog and the default-off enables as the firmware-independent backstop. A hardware discharge cut-off (a comparator on the NTC acting on the BATFET, about 3 to 5 parts) is still the only independent cover for a stuck MCU that keeps loads on. X-06 can stand at EVT only if the fault-injection cases of architecture section 4 pass.

## 9. Sustained-load rules (REQ-321, R3-F04)

Hardware ceilings (limiters, REQ-072 worst trips): 3V3 header 217 mA, 5V header 268 mA. What firmware can do is switch loads on or off, so the rules are exclusions:

| Rule | Text | Rail result |
|---|---|---|
| R1 | At most one of NFC field, 125 kHz field, Sub-GHz TX, IR TX at a time (**IR joins the arbiter group**) | Peak battery current 1,879 mA at 3.0 V (section 2) |
| R2 | The 125 kHz field and the 5V header output are never on together | 5V0 at most 268 mA, under 300 mA |
| R3 | While the NFC field or IR TX is on, microSD writes, vibration and the speaker are refused | 3V3 at most 589 mA, under 600 mA |

REQ-321's own test (one emitter and both header outputs at their limits) gives 5V0 = 268 + 167 = 435 mA and 3V3 about 790 mA only if R2 and R3 are not applied. With them the second emitter is refused and the measured peak stays in the budget. The REQ-321 text must be changed under change control (DECISIONS NEEDED): replace the two rail limits with R1 to R3.

## 10. Items that are ASSUMPTION and move the answer

| ASSUMPTION | Used in | Effect if wrong |
|---|---|---|
| Cell capacity 1,000 mAh typical, 1,000 mA charge (Texim sheet, handbook, sibling sheet, 20 g and 5.4 mm; the Farnell 3770113 table disagrees) | everything | If the Farnell table were right the cell would be 1,400 mAh: only the run times change (better), and R_ILIM stays safe. No Varta written confirmation yet |
| Cell minimum capacity 950 mAh and 500-cycle 80% | run times | The 016 sheet leaves both blank |
| Charger ADC/REGN current 1 mA, conversion up to 1 s | standby (+19 uA), P2 (+1.2 mA with margin) | At 0.1 s and 0.3 mA the standby cost is about 1 uA |
| TPS63802 / TPS61023 efficiency 0.88 / 0.90 | peak corner, thermal | At 0.80 the REQ-321 corner is 2,080 mA without R3 and 1,717 mA with it |
| Backlight 150 mW at 100%, 60% setting, 50% duty | P2, idle | P2 7.6 h if backlight 100% and NFC 200 mA |
| EM4095 current 7 mA + 0.64 x antenna peak (150 mA) at 5% duty | P2, peak | Field-on battery current 155 mA; 290 mA at the limit |
| NFC field-on 100 mA, 10% duty | P2 | Same |
| Cell self-discharge 3%/month | P1, ship | At 5%/month ship mode is 53% |
| PCM quiescent 6 uA | ship mode | Adds up to 8% to a 6-month drain |
| Thermal resistances | thermal | BQ25896 at 80 C/W is 67 C now |
| SYS floor 3.0 V in the charge-current ceiling | R_ILIM | The datasheet range is 3.0 to 3.7 V; the precharge threshold is 2.8 to 3.1 V |

Not done: dynamic modelling of cell voltage sag, temperature derating of capacity, the Navi or Linux domain (T2 and T3), the modem (T3), charger efficiency below 2 A (eta 0.95 is an optimistic bound used only for the ceiling), the U585 re-base (R3-F10).
