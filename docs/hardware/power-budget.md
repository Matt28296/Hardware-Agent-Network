# T1 power budget (WP-005)

- Owner: power-engineer. Date: 2026-12-02. Status: proposal for the architecture gate.
- Architecture, sources and part choices: `docs/hardware/power-architecture.md`. **Every figure below is produced by `python3 -I tools/power_budget.py`** (section numbers in brackets refer to the script output). Change an ASSUMPTION in the script and re-run.
- Datasheet citations (URL plus section) are in section 0 of the architecture file. Tags: **DS** = datasheet value read from an extract; **A** = ASSUMPTION.
- Method: average battery current = (3V3 loads x 3.3 V / (eta 0.88 x 3.7 V)) + backlight + quiescent; then **x1.2 margin** (charter minimum). Cell: Varta 56457 201 016, 1320 mAh minimum, 1400 typical (DS). Usable capacity: x0.95 to the 3.0 V cut-off (A); worst case adds x0.80 for 500 cycles of ageing (DS: at least 80%). So worst-case usable is 1003 mAh and fresh typical is 1330 mAh.

## 1. Result against the requirements

| REQ | Target (T1) | Result | Margin | Basis |
|---|---|---|---|---|
| REQ-305 P1 standby | >= 14 days | 230 days worst case, 284 typical; 198 days worst case with BLE advertising (A) | 16x | [5] |
| REQ-305 P2 tools | >= 8 h | 14.3 h worst case, 19.0 h typical (current includes the 20% margin; EM4095 on 5 V included) | 1.8x | [4] |
| REQ-304 charge time | <= 3 h (Should) | 2.0 to 2.4 h (model) | 20% or more | [2] |
| REQ-303 no charge loss in P2 on 15 W | shall | P2 average 0.22 W against at least 3.46 W available at the input ceiling | 16x on average; the all-tools-at-once corner (5.6 W) makes the cell supplement for its duration | [9] |
| REQ-308 ship mode | >= 50% after 6 months (Should) | 70% left at 3%/month self-discharge (A), 58% at 5%/month | 8 to 20 points | [6] |
| REQ-307 low-battery margin | set | Stop at 3.2 V (cut-off 3.0 V + 0.2 V sag margin); PCM UV 2.3 V backstop | n/a | architecture 7 |
| REQ-306 gauge +/-5% | shall | **Not proved:** the MAX17048 datasheet gives no numeric SOC accuracy | unknown | DS p. 5, 7 |
| REQ-609 -10 C | should | At the edge of the cell's range; capacity loss not budgeted | none | architecture 7 |

## 2. Per-mode battery current (T1)

| Mode | Definition | Battery current | With 20% margin |
|---|---|---|---|
| Off (ship mode) | BATFET disabled, gauge hibernating, PCM, RTC backup | 36.5 uA | 43.8 uA |
| Sleep (P1 standby) | MCU Stop 2, radios asleep, display and SD gated off | 116 uA | 140 uA |
| Idle | Screen on 100% at 60% backlight, MCU 64 MHz, no RF, SD idle | 41.4 mA | 49.6 mA |
| Active (P2 average) | Profile of section 4 | 58.4 mA | 70.1 mA |
| TX peak, Sub-GHz | CC1101 +10 dBm 915 MHz, screen on, no NFC | 82 mA | 98 mA |
| NFC field on at the datasheet ceiling | ST25R3916 350 mA rms (DS) | 405 mA | 487 mA |
| 125 kHz field on (EM4095 at 5 V) | 103 mA at 5 V typical, 167 mA at the 250 mA antenna limit (A, section 9 of the architecture file) | 155 mA typical; 290 mA at the limit (3.2 V) | 186 mA typical |
| Arbiter-valid worst case (one of NFC, 125 kHz, Sub-GHz TX, plus both headers, backlight full) | NFC is the largest: 4.53 W | 1417 mA at 3.2 V | 1701 mA at 3.2 V |
| Worst-case simultaneous, no arbiter | All tools on, 3V3 header 200 mA, 5V header 250 mA, backlight full | 1508 mA at 3.7 V; 1743 mA at 3.2 V | **2092 mA at 3.2 V** |

Check against the cell: the PCM over-current threshold is 2 A at the lowest (Varta datasheet section 2, range 2 to 4.5 A). With the RF arbiter (rf-plan D-RF7: one of NFC field, 125 kHz field and Sub-GHz TX at a time) the worst case with margin is 1.70 A, 15% under it. **Without the arbiter, the all-on corner is 1.74 A raw (under 2 A) but 2.09 A with the 20% margin (over it).** The arbiter is therefore a power requirement, not only a coexistence one: firmware-engineer implements it (WP-020) and, if the architect wants it independent of firmware, a hardware interlock on the radio enables (about two gates) is the fix. The header limits (200 mA at 3V3, 250 mA at 5 V) are set by this check; a higher limit needs a cell with a higher PCM threshold.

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
| **Total** | **116.4** | with margin 139.7 |

Standby time adds cell self-discharge (A: 3%/month; the cell datasheet gives none): 55 uA equivalent on the typical cell, 42 uA on the worst-case cell. Totals 195 uA and 181 uA give 284 and 230 days.

Ship mode (script section 6):

| Item | uA | Basis |
|---|---|---|
| BQ25896 battery-only, High-Z, BATFET disabled (max) | 23.0 | DS 8.5 |
| MAX17048 hibernate (max) | 5.0 | DS p. 2 |
| Cell PCM quiescent | 6.0 | A (not in the extract) |
| RTC backup LDO and STM32 VBAT (REQ-311 option) | 1.5 | A |
| Reverse-battery P-FET leakage | 1.0 | A |
| **Total** | **36.5** | |

Six months: 160 mAh of drain plus 238 to 252 mAh of self-discharge at 3%/month leaves 70 to 71%; at 5%/month 396 to 420 mAh leaves 58 to 59%. Putting the gauge to sleep before ship mode (2 uA max) saves 3 uA. Self-discharge dominates and is unknown: **get it from Varta**.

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
| Quiescent: BQ25896 60 + TPS63802 11 + MAX17048 40 + misc 20 uA | 0.13 |
| **Average** | **58.4** |
| With 20% margin | 70.1 |

Run time: 1330 mAh / 70.1 mA = 19.0 h fresh; 1003 mAh / 70.1 mA = 14.3 h worst case.

Sensitivity (worst-case cell, margin included): backlight 100% with the NFC field at 100 mA: 82 mA, 12.3 h. NFC field at 200 mA: 82 mA, 12.2 h. Both: 94 mA, 10.7 h. The largest unknowns (backlight, NFC) cannot push P2 under 8 h: the target holds even if both double.

## 5. Per-rail budget

| Rail | Source | Normal load | Worst-case load | Limit | Notes |
|---|---|---|---|---|---|
| VBUS | USB-C 5 V | up to 0.98 A (ILIM ceiling 0.79 to 0.98 A) | same | eFuse about 1.5 A; OVLO 6.0 V; survives 23 V (28 V abs max) | Input power at least 3.46 W after charger loss |
| BAT / SYS | Cell, charger power path | P2 average 58 mA | 1.74 A at 3.2 V (all-on corner, no arbiter); 1.42 A with the arbiter | PCM 2 A min; charge max 1.98 A | SYS minimum 3.5 V with VBUS present |
| 3V3_MAIN | TPS63802 | 36 mA average (P2) | 823 mA with 200 mA header (all-on) | 2 A capability (DS) | Junction 82 C at the worst case: see section 7 |
| 5V0 | TPS61023 | 0 (off) | 250 mA header + 167 mA EM4095 at its limit = 417 mA | 3.7 A switch (DS); header 250 mA by limiter | Header off by default (REQ-072); LF supply has its own switch (architecture 14) |
| 3V3 header | TPS2553 off 3V3_MAIN | 0 | 199 mA typ, 217 mA max | R_ILIM 130 k | Fit I = 25.9 A*kohm / R to the three datasheet points (1295, 520, 130 mA at 20, 49.9, 210 k; within 6%): **bench-verify** |
| 5V header | TPS2553 off 5V0 | 0 | 247 mA typ, 268 mA max | R_ILIM 105 k | Same |
| GPIO pins | MCU | 20 mA each (REQ-071) | **total <= 100 mA** (A: STM32WB55 Table 21 not opened) | | Conflict with REQ-085, see architecture 12 |
| Chip-slot contacts (REQ-220) | none | 0 | 0 | Unpowered until a reviewed later design (then limited, REQ-309) | |
| USB host, M.2 | not on T1 | | | | T3 modem: not budgeted here |

REQ-070 to 072 and 309: the header power outputs are limiters in series with each rail, enabled only by the MCU, default off, short-circuit tolerant (current limit plus thermal shutdown, DS), and the total is bounded: 200 mA + 250 mA + 100 mA of pins is below the headroom of the simultaneous corner (section 2). REQ-110 (T3 modem): outline only. T3 needs its own 3.3 V rail for the M.2 socket sized for the modem's peak current from the module datasheet (WP-007 supplies it), with a load switch and inrush limit. Not designed here.

## 6. Charge arithmetic (script sections 1 and 2)

- Input ceiling: R_ILIM = 402 ohm, K_ILIM 320 / 355 / 390 A*ohm (DS 8.5), 1% resistor: 0.788 / 0.883 / 0.980 A.
- Worst-case battery charge current with no system load: 1.59 A at 3.0 V, 1.44 A at 3.3 V, 1.29 A at 3.7 V, 1.13 A at 4.2 V (5.25 V input, efficiency 0.925: DS section 1 gives 92.5% at 2 A, A at 1 A). Cell maximum 1.98 A: margin 20% at the worst corner.
- Minimum CC-phase current (4.75 V, K 320, 3.9 V, no load): 0.89 A.
- Charge time model (A: CC phase reaches 75% of capacity, then constant-voltage decay to 70 mA): typical cell no load 1.08 h + 1.02 h = **2.10 h**; minimum cell 1.98 h; with P2 running (0.85 A available) 2.36 h; aged cell 1.98 h. Bench measurement is the verification (REQ-304 is a Should).
- Safety timer: 12 h default (DS Table 13); firmware sets 6 h.

## 7. Thermal (script section 8; ambient inside the case 50 C, A)

| Part | Condition | Loss | R_theta_JA | Junction | Flag |
|---|---|---|---|---|---|
| BQ25896 | Charging at the input ceiling, 5.25 V x 0.98 A, eta 0.925 | 0.39 W | 40 / 60 / 80 C/W (A: DS value not read) | 65 / 73 / 81 C | None, but 81 C at 80 C/W is close; read the datasheet value |
| TPS63802 | 823 mA at 3.3 V, eta 0.88 (A) | 0.37 W | 81 C/W (DS 8.4) | 80 C | **Near the 85 C line.** At eta 0.80 the loss is 0.68 W and the junction 105 C: **flag**. The real board with a thermal pad and copper will be cooler than the 81 C/W JEDEC figure. Efficiency curves (10-5 to 10-9) must be read; the worst case lasts seconds, not minutes |
| TPS61023 | 417 mA at 5 V (header 250 + EM4095 ceiling 167), eta 0.90 / 0.85 | 0.23 / 0.37 W | 142.7 C/W (DS 6.4, standard) / 91.4 (TI EVM) | 83 / 103 C standard; 71 / 84 C EVM | **Flag at eta 0.85 on the standard figure (103 C).** Header alone at 250 mA: 70 / 81 C. Rule below |
| eFuse | 1.0 A, 45 mohm max | 45 mW | not read | negligible | None |
| TPS2553 | 217 mA, 135 mohm max | 6 mW | not read | negligible | None |
| Cell | Charging at 1 A | not computed | | Charge window 0 to 45 C is the limit | Cut-off in section 5 of the architecture file |

Rule that keeps TPS61023 below 85 C: sustained 5V0 load above 300 mA is not allowed (the header and the 125 kHz field together are limited to 300 mA by firmware; the LF field runs seconds, not minutes). Rule that keeps TPS63802 below 85 C: sustained 3V3 load above 600 mA is not allowed (600 mA at eta 0.88 gives 72 C). Firmware sequences NFC field-on, microSD writes and header load so they do not all coincide beyond a few seconds. Write this into WP-020.

## 8. Items that are ASSUMPTION and move the answer

| ASSUMPTION | Used in | Effect if wrong |
|---|---|---|
| Backlight 150 mW at 100%, 60% setting, 50% duty | P2, idle | P2 stays at 10.7 h or more even at 100% backlight and double NFC |
| EM4095 current 7 mA + 0.64 x antenna peak (150 mA) at 5% duty; TPS61023 eta 0.90 | P2, peak | Field-on battery current 155 mA; at the 250 mA limit 290 mA. Full datasheet gives chip current only (5 mA typ, 7 max) |
| NFC field-on 100 mA, 10% duty | P2 | Same |
| TPS63802 eta 0.88 | P2, thermal | Below 0.82 the 3V3 thermal flag trips |
| Cell self-discharge 3%/month | P1, ship | At 5%/month ship mode still 58% |
| Cell capacity derating 0.95 x 0.80 | all run times | Already worst case |
| PCM quiescent 6 uA | ship mode | Adds up to 8% to a 6-month drain |
| Thermal resistances | thermal | Charger at 80 C/W is 81 C |

Not done: dynamic modelling of cell voltage sag, temperature derating of capacity, the Navi or Linux domain (T2 and T3), the modem (T3), and charger efficiency below 2 A. All are noted as open.
