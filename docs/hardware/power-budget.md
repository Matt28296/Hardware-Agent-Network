# T1 power budget (WP-005; REV-003 fix round WP-029; REV-003a fix round, 2026-12-02)

- Owner: power-engineer. Date: 2026-12-02. Status: proposal for the architecture gate (REV-003b checks the R3a-F01 fix).
- Architecture, sources and part choices: `docs/hardware/power-architecture.md`. **Every figure below is produced by `python3 -I tools/power_budget.py`** (section numbers in brackets refer to the script output; it exits 0). Change an ASSUMPTION in the script and re-run.
- Datasheet citations (URL plus section) are in section 0 of the architecture file and in section 10 below. Tags: **DS** = datasheet value read from an extract; **A** = ASSUMPTION.
- Method: average battery current = (3V3 loads x 3.3 V / (eta 0.88 x 3.7 V)) + backlight + quiescent; then **x1.2 margin** (charter minimum). Margin is applied to everything, the isolation switches included.
- **Cell (REV-003 R3-F01):** Varta 56457 201 016, **1,000 mAh typical, 950 mAh minimum (A: from the sibling sheet), 1,000 mA maximum charge, PCM over-current trip 2.0 to 4.5 A (8 to 16 ms)**. Usable x0.95 to the 3.0 V cut-off (A); worst case adds x0.80 for 500 cycles (A). Worst-case usable is 722 mAh, fresh typical 950 mAh.
- **Re-base (this round, closes R3-F10 for the budget):** the script now models the **STM32U585ZIT6** (19.5 uA/MHz at 160 MHz run; Stop 2 9.05 uA, LDO part; no radio, so the BLE lines are gone) and the **Orient backlight at its rated 256 mW** (60% setting, 50% duty, A). It reproduces the architect's re-base (P2 9.19 h worst, 12.10 h typical; 7.4 h at full backlight). Still open from FU-01: the companion's animation duty in P2 (ui-architecture, not read) and the BQ25896 efficiency and REG10 items.

## 1. Result against the requirements

| REQ | Target (T1) | Result | Margin | Basis |
|---|---|---|---|---|
| REQ-305 P1 standby | >= 14 days | **Depends on the isolation-switch route (section 10).** Before the switches: 142 days worst case (722 mAh), 179 fresh typical. **As the design stood (2 x SN74CB3Q3245 on 3V3_MAIN): 11.5 days at the typical ICC (1 mA each) and 6.0 days at the maximum (2 mA each): FAILS the Must.** Route 1 (switches on a rail that is off in Stop 2): **141.5 days worst case, 178 fresh.** Route 2 (SN74CB3T3245 on 3V3_MAIN, ICC 40 uA max each): **97.9 days worst case, 125 fresh** | route 1: 10x; route 2: 7x | [5], [15] |
| REQ-305 P2 tools | >= 8 h | **9.19 h worst case, 12.10 h typical** before the switches (78.5 mA with margin). With the switches: as designed 8.65 to 8.91 h; route 1 9.07 to 9.13 h; route 2 9.17 h (worst-case cell) | 1.13x to 1.15x | [4], [15] |
| REQ-304 charge time | <= 3 h (Should) | 2.43 h typical, 2.65 h minimum cell and minimum input, no load; **3.10 h** in the one worst corner (minimum cell, minimum input, P2 running): 6 minutes over a Should | none in that corner | [2] |
| REQ-303 no charge loss in P2 on 15 W | shall | 1.86 W available at the minimum ILIM ceiling against 0.24 W P2 average | 7.7x on average; peaks make the cell supplement | [9] |
| REQ-308 ship mode | >= 50% after 6 months (Should) | 65% left at 3%/month self-discharge (A), 53% at 5%/month. The charge-window comparator and the isolation switches draw 0 in ship mode (powered from REGN and 3V3, both off). **A comparator on BAT would take 5%/month to 49%: fail** (section 11) | 3 to 15 points | [6], [16] |
| REQ-307 low-battery margin | set | Stop at 3.2 V (cut-off 3.0 V + 0.2 V sag margin); PCM UV 2.3 V backstop | n/a | architecture 7 |
| **REQ-314** charge limits at power-on defaults | within the cell maxima | **Holds, with less margin than stated before (section 12).** At power-on defaults SYS_MIN is 3.5 V, so the worst-case charge current is **0.898 A (90% of 1.0 A) at the eFuse OVLO maximum of 6.3 V** (0.855 A at 6.0 V, 0.748 A at 5.25 V). The earlier 0.873 A was the 5.25 V case at the 3.0 V floor. At the 3.0 V floor and 6.3 V the ILIM ceiling alone would be 1.048 A (105%): that state exists only while firmware has written SYS_MIN = 3.0 V, and then ICHG <= 960 mA is the bound (a register, not hardware) | 10% (hardware, defaults) | [1], [17] |
| **REQ-315** discharge over-temperature | whole discharge range | Covered 3.0 to 4.2 V when SYS_MIN is set to 3.0 V; standby sampling every 60 s; the cold limit saturates at about -6.5 C (see [12]) | see section 8 | [12], [13] |
| **REQ-321** peak current with 20% margin | under the PCM's 2,000 mA | **1,924 mA at a loaded 3.0 V** (worst trips, IR in the arbiter group): 3.8% headroom; 1,594 mA (20% headroom) with rule R3. The architect's rule (d) bound (1,687 mA) is unchanged by this round | 3.8% to 20% | [10] |
| REQ-306 gauge +/-5% | shall | **Not proved:** the MAX17048 datasheet gives no numeric SOC accuracy | unknown | DS p. 5, 7 |
| REQ-609 -10 C | should | Cell range is -10 to +60 C (016 sheet). The charger's TS ADC saturates at 80% = about -6.5 C, so firmware cannot tell -10 C from -6.5 C: operation is allowed only down to -6.5 C unless a second NTC divider is added | conflict | [12] |

## 2. Per-mode battery current (T1)

| Mode | Definition | Battery current | With 20% margin |
|---|---|---|---|
| Off (ship mode) | BATFET disabled, gauge hibernating, PCM, RTC backup. Comparator and isolation switches unpowered | 36.5 uA | 43.8 uA |
| Sleep (P1 standby) | MCU Stop 2, radios asleep, display and SD gated off, TS sampled every 60 s. **Before the isolation switches**; route 1 adds 1 uA, route 2 adds 80 uA, the design as it stood added 2,000 to 4,000 uA | 151 uA | 181 uA |
| Idle | Screen on 100% at 60% backlight (256 mW panel), MCU 160 MHz, no RF, SD idle, charger monitor on | 58.8 mA | 70.6 mA |
| Active (P2 average) | Profile of section 4 | 65.4 mA | 78.5 mA |
| TX peak, Sub-GHz | CC1101 +10 dBm 915 MHz, screen on, no NFC | 98 mA | 118 mA |
| NFC field on at the datasheet ceiling | ST25R3916 350 mA rms (DS) | 422 mA | 506 mA |
| 125 kHz field on (EM4095 at 5 V) | 103 mA at 5 V typical, 167 mA at the 250 mA antenna limit (A) | 155 mA typical; 290 mA at the limit (3.2 V) | 186 mA typical |
| Arbiter-valid worst case, **IR in the arbiter group** | One of NFC, 125 kHz, Sub-GHz TX, IR TX, plus both headers at the worst trips (217 / 268 mA), SD write, vibration, speaker, backlight 100%. NFC is the largest | 1,503 mA at 3.2 V; **1,603 mA at 3.0 V** | 1,803 mA at 3.2 V; **1,924 mA at 3.0 V** |
| Same, with rule R3 (SD, vibration, speaker refused while NFC or IR is on) | | 1,328 mA at 3.0 V | 1,594 mA at 3.0 V |
| IR outside the arbiter (the REV-003 case) | IR 150 mA added to NFC or the 125 kHz field | | NFC+IR 2,014 mA at 3.2 V, **2,149 mA at 3.0 V**; 125 kHz+IR 1,870 / 1,995 mA |
| Worst-case simultaneous, no arbiter | All tools on, IR included, headers at 200 / 250 mA, backlight full | 1,690 mA at 3.7 V; 1,954 mA at 3.2 V | **2,345 mA at 3.2 V** (at the worst trips 2.41 A) |

**Loaded cut-off voltage.** REQ-307 stops the device at 3.2 V and keeps a 0.2 V margin for sag, so the cell terminal can reach 3.0 V under a peak load before firmware reacts. All corners are computed at 3.2 V and at 3.0 V; 3.0 V is the design corner.

**Converter-efficiency sensitivity of the 1,924 mA corner** (3.0 V, worst trips, NFC): 2,001 mA (over the trip) if the 3V3, 5V and backlight converters are all 0.85; 2,126 mA if all are 0.80. The TPS63802 and TPS61023 efficiency curves are figures only and not read, so the 3.8% headroom is only as good as eta 0.88 / 0.90 / 0.85. Rule R3 gives 20% headroom (1,763 mA at eta 0.80). This is why R3 (and the architect's rule (d)) are recommended, not optional.

The PCM over-current trip is 2.0 to 4.5 A with an 8 to 16 ms delay (all three Varta sheets). A transient shorter than 8 ms does not trip it, but the budget does not rely on that.

## 3. Standby and ship-mode drain, line by line

Standby P1 (script section 5; 3V3-side loads counted at the battery for conservatism). **Isolation switches are not in this table: section 10 adds them per route.**

| Item | uA | Basis |
|---|---|---|
| STM32U585ZIT6 Stop 2 with RTC, LDO part (25 C, 3.0 V, 8 KB SRAM2) | 9.05 | DS13086 Tables 53 and 55 (via part-selection 2.2) |
| CC1101 SLEEP (max) | 1.0 | DS Table 4 |
| ST25R3916 power-down | 1.0 | DS (0.6 uA at 5 V, rounded up) |
| MAX17048 hibernate (max) | 5.0 | DS p. 2 |
| BQ25896 battery-only, High-Z, BATFET on (max) | 60.0 | DS 8.5 |
| TPS63802 Iq (11 uA typ, doubled) | 22.0 | DS 8.5 |
| TPS61023 shutdown (max) | 0.2 | DS 6.5 |
| **TPS2553 x5 (BOM line 21) + 2 gating switches (line 44), off, 1 uA max each** (was x2) | **7.0** | DS 6.5; line 44 part not chosen: A |
| Display module sleep leakage | 10.0 | A |
| microSD switched off, IR receiver gated | 1.0 | A |
| Generic allowance for items not yet drawn (no schematic exists) | 10.0 | A |
| Thermistor (TS) sampling every 60 s (R3-F02), U585 awake 20 ms | 17.7 | conversion up to 1 s (DS 9.2.8); charger REGN, ADC and TS bias 1 mA (A) |
| **Charge-window comparator and ladder from REGN** (13.8 uA while REGN is on, 1 s in 60 s) | **0.2** | R3a-F15, section 11 |
| **ESD arrays, about 20 channels x 10 nA** | **0.2** | TPD1E05U06 10 nA max at 2.5 V (DS Sec 5.4 p7); TPD4E05U06 per channel A |
| **iButton P-FET Q2 off leakage** (sense divider has no current with the pad at 0 V) | **0.1** | A |
| **microSD card-detect pull-up, 1 Mohm, card inserted** (33 uA if it were 100 kohm) | **3.3** | A |
| **Chip-slot detect switch pull-up, 1 Mohm, chip inserted** (rf-plan 7, layer 1) | **3.3** | A |
| Interlock senses INTLK_SUBG, INTLK_NFC, INTLK_LF | 0 | **Rule:** the pull-up is a GPIO driven only while polled; static 100 kohm pull-ups would draw 33 uA each while a fixture is fitted |
| I2C power-bus pull-ups (bus idle), load-switch EN pull-downs (EN low), OW_PU_N and OW_DRV gate resistors | 0 | idle states |
| HDR_BUS_OE 10 kohm pull-up | 0 | **Rule:** OE is held high in Stop 2; left low it draws 330 uA |
| **Total before the isolation switches** | **151.1** | with margin 181.3 |

The TS sampling cost depends on two unread figures: the charger's current while the battery monitor runs (A: 1 mA) and the typical conversion time (DS gives only "maximum 1 second"). At 0.1 s it is about 4 uA. Alternatives: 30 s costs 36 uA, 120 s 9 uA, 300 s 3.6 uA. 60 s stays: nothing in standby can heat the cell quickly. **Bench-measure it at EVT.**

Standby time adds cell self-discharge (A: 3%/month; the cell sheets give none): 40 uA equivalent on the fresh typical cell, 30 uA on the worst-case cell. Before the switches that gives 221 and 211 uA with margin, so **179 and 142 days**. rf-plan 7 proposes a chip-detect allowance of 50 uA [A] (layer 2, the NFC low-power detection; the current figure is not in any source read). It is not in the base case; with it the worst case is 110.8 days before the switches (section 10 column 4).

Ship mode (script section 6):

| Item | uA | Basis |
|---|---|---|
| BQ25896 battery-only, High-Z, BATFET disabled (max) | 23.0 | DS 8.5 |
| MAX17048 hibernate (max) | 5.0 | DS p.2 |
| Cell PCM quiescent | 6.0 | A (not on the Varta sheets) |
| RTC backup LDO and STM32 VBAT (REQ-311 option) | 1.5 | A |
| Reverse-battery P-FET leakage | 1.0 | A |
| Charge-window comparator, isolation switches | 0 | REGN and 3V3 are off with the BATFET disabled |
| **Total** | **36.5** | |

Six months: 160 mAh of drain plus 171 mAh of self-discharge at 3%/month on the 950 mAh minimum cell leaves 65%; at 5%/month (285 mAh) 53%. Self-discharge dominates and is unknown: **get it from Varta**.

## 4. P2 Tools profile (screen on half the time) and its duty cycle

REQ-305 leaves the P2 duty cycle to WP-005. This is the proposal; change it only by changing the script.

| Load (3V3 rail unless noted) | On current | Duty | Average | Basis |
|---|---|---|---|---|
| STM32U585 run 160 MHz (19.5 uA/MHz x 160) | 3.12 mA | 100% | 3.120 mA | A (firmware architecture section 2; DS13086 not re-opened) |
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
| **3V3 rail average** | | | **31.72 mA** | |

| Roll-up (battery side) | mA |
|---|---|
| 3V3 loads: 31.72 mA x 3.3 V / (0.88 x 3.7 V) | 32.15 |
| Backlight: 256 mW x 60% x 50% duty / 0.85 / 3.7 V (A) | 24.42 |
| EM4095 125 kHz front end on 5V0: 103 mA x 5 V x 5% duty / 0.90 / 3.7 V (A) | 7.73 |
| Quiescent: BQ25896 60 + TPS63802 11 + MAX17048 40 + misc 20 uA + charger battery monitor and REGN while running 1,000 uA (A) | 1.13 |
| **Average (before the isolation switches)** | **65.43** |
| With 20% margin | 78.52 |

Run time: 950 mAh / 78.5 mA = 12.1 h fresh; 722 mAh / 78.5 mA = 9.19 h worst case.

Sensitivity (worst-case cell, margin included, before the switches): backlight 100%: 98 mA, **7.4 h**. NFC field at 200 mA: 91 mA, 8.0 h. **Both: 110 mA, 6.6 h.** The P2 target holds at the stated assumptions and fails if the backlight is at 100% for the whole profile; the fix is a measured backlight and NFC duty at EVT (X-09), not more margin here. The isolation switches take 0.03 to 0.5 h off these figures (section 10): with the full backlight every route is under 8 h, as it already was.

## 5. Per-rail budget

| Rail | Source | Normal load | Worst-case load | Limit | Notes |
|---|---|---|---|---|---|
| VBUS | USB-C 5 V | up to 0.53 A (ILIM ceiling 0.42 to 0.53 A, R_ILIM 750 ohm) | same | eFuse about 1.5 A (to be lowered, architecture 1); **OVLO about 6.0 V (6.3 V max at an assumed +5%)**; survives 23 V (28 V abs max) | Input power at least 1.86 W after charger loss, at most 3.3 W (6.3 V x 0.525 A) before it |
| BAT / SYS | Cell, charger power path | P2 average 65 mA | **1,603 mA at 3.0 V loaded with the arbiter (IR included, worst trips); 1,954 mA at 3.2 V without it** | PCM 2.0 A min; charge max **1.0 A** | SYS minimum set to 3.0 V by firmware (default 3.5 V) |
| 3V3_MAIN | TPS63802 | 32 mA average (P2) | 585 mA under rules R1 to R3 (NFC combination); 955 mA if they were not enforced | 2 A capability (DS) | Junction 71 to 78 C under the rules, 85 to 95 C without: section 7 |
| 3V3_ISO (route 1 only) | load switch off 3V3_MAIN, EN pulled low | 0 in Stop 2 and idle | 4.5 mA on (2 x 2 mA ICC, OE pull-up 0.33 mA, switch 0.1 mA A) | small | Section 10 |
| 5V0 | TPS61023 | 0 (off) | 268 mA (5V header) **or** 167 mA (EM4095 at its ceiling), never both (R2) | 3.7 A switch (DS); 300 mA sustained rule | Header off by default (REQ-072); LF supply has its own switch (architecture 14) |
| 3V3 header | TPS2553 off 3V3_MAIN | 0 | 199 mA typ, 217 mA max | R_ILIM 130 k | Fit I = 25.9 A*kohm / R to the three datasheet points (1295, 520, 130 mA at 20, 49.9, 210 k; the 210 k point is 5% off): **bench-verify** |
| 5V header | TPS2553 off 5V0 | 0 | 247 mA typ, 268 mA max | R_ILIM 105 k | Same |
| GPIO pins | MCU | 20 mA each (REQ-071 as amended: 2 mA logic drive, ADR-0006) | **total <= 100 mA** (A) | The U585 allows 120 mA in total (DS13086 Table 31, quoted in ADR-0006) | Several shorted pins at once against the 120 mA total is REV-003a R3a-F03 (electrical-lead) |
| Chip-slot contacts (REQ-220) | none | 0 | 0 | Unpowered until a reviewed later design (then limited, REQ-309) | |
| USB host, M.2 | not on T1 | | | | T3 modem: not budgeted here |

REQ-070 to 072 and 309: the header power outputs are limiters in series with each rail, enabled only by the MCU, default off, short-circuit tolerant (current limit plus thermal shutdown, DS), and the total is bounded by the worst trips (217 + 268 mA).

## 6. Charge arithmetic (script sections 1 and 2)

- **Cell maximum charge current 1,000 mA** (Varta sheet for 56457 201 016 at texim id=136639 and the sibling 201 012 sheet at Farnell 2026383; the Farnell 3770113 table's 1,980 mA is the 503759 8HH pack's).
- Input ceiling: R_ILIM = **750 ohm** (E96, 1%), K_ILIM 320 / 355 / 390 A*ohm (DS 8.5): 0.422 / 0.473 / 0.525 A. The smallest R_ILIM that holds 100% of the cell maximum at 5.25 V and a 3.0 V floor is 655 ohm; 750 ohm gives 87% there. **With VBUS up to the eFuse OVLO and the real floor see section 12.**
- Minimum CC-phase current (4.75 V, K 320, R +1%, 3.9 V, no load): 0.48 A; typical 0.56 A.
- Charge time model (A: CC phase reaches 75% of capacity, then constant-voltage decay to 64 mA): typical cell no load 1.34 h + 1.09 h = **2.43 h**; minimum cell at the minimum input 2.65 h; with P2 running (80 mA) 2.77 h typical and **3.10 h** worst; aged cell 2.23 h. Bench measurement is the verification (REQ-304 is a Should).
- **Termination and timer limits:** the charger's termination current minimum is 64 mA (the cell recommends 10 mA), and its shortest safety timer is 5 h (the cell recommends 3.5 h); DS REG05 and REG07. Both are safe but longer or earlier than the cell's wording; Varta's view of 5 h should be sought with the capacity confirmation.
- Power-on defaults versus the cell: ICHG 2,048 mA, IINLIM 500 mA, EN_ILIM 1, timer 12 h, ITERM 256 mA, SYS_MIN 3.5 V (DS Tables for REG00 to REG07).

## 7. Thermal (script section 8 and 17; ambient inside the case 50 C, A)

| Part | Condition | Loss | R_theta_JA | Junction | Flag |
|---|---|---|---|---|---|
| BQ25896 | Charging at the ILIM ceiling, 5.25 V x 0.525 A, eta 0.925 | 0.21 W | 40 / 60 / 80 C/W (A: DS value not read) | 58 / 62 / 67 C | None |
| BQ25896 | **VBUS at the OVLO maximum 6.3 V** x 0.525 A | 0.25 W | same | 60 / 65 / 70 C | None |
| TPS63802 | NFC at ceiling + header at worst trip, SD, vibration, speaker refused (R3): 585 mA | 0.26 / 0.34 W (eta 0.88 / 0.85) | 81 C/W (DS 8.4) | 71 / 78 C | None |
| TPS63802 | No NFC or IR: SD, vibration, speaker, header at worst trip, CC1101 TX: 486 mA | 0.22 / 0.28 W | 81 C/W | 68 / 73 C | None |
| TPS63802 | **What R1 and R3 forbid:** NFC + IR + SD + vibration + speaker + header: 955 mA | 0.43 / 0.56 W | 81 C/W | 85 / 95 C | **Flag at eta 0.85** |
| TPS61023 | 5V header at worst trip alone (R2: 125 kHz field off): 268 mA | 0.15 / 0.24 W (eta 0.90 / 0.85) | 142.7 C/W (DS 6.4, standard) / 91.4 (TI EVM) | 71 / 84 C standard; 64 / 72 C EVM | **Close to the line at eta 0.85 on the standard figure** |
| TPS61023 | EM4095 at its 250 mA antenna ceiling alone: 167 mA | 0.09 / 0.15 W | 142.7 C/W | 63 / 71 C | None |
| TPS61023 | **What R2 forbids:** header at worst trip + EM4095 ceiling: 435 mA | 0.24 / 0.38 W | 142.7 C/W | 84 / 105 C | **Flag at eta 0.85** |
| eFuse | at the ILIM ceiling 0.53 A, 45 mohm max | 12 mW | not read | negligible | None |
| TPS2553 | 217 mA, 135 mohm max | 6 mW | not read | negligible | None |
| Cell | Charging at up to 0.90 A (defaults) | not computed | | Charge window 0 to 45 C is the limit | Cut-off in section 5 of the architecture file |

The thermal flags are all in states that rules R1 to R3 forbid; no allowed state is above 85 C at the assumed resistances.

## 8. Discharge temperature coverage (REQ-315, R3-F02; script sections 12 and 13)

| State | What reads the thermistor | Covered range | Gap and fix |
|---|---|---|---|
| Running (idle, P2, TX peak) | Secure world, about once a second, charger battery monitor on | 3.0 to 4.2 V with SYS_MIN = 3.0 V | Without the write the monitor stops at 3.5 V: ship mode at 3.7 V if the write or read-back fails |
| Boot stage | Same write and read-back before the first load switch is enabled | Same | Refuse to boot without VBUS below 3.3 V; ship mode instead |
| Stop 2 standby | RTC wake every 60 s, one-shot conversion | Same | Cost +17.7 uA (section 3) |
| Recovery image (after 3 watchdog resets) | Same check at 1 s, or ship mode | Same | Without it the recovery image must not run on battery alone |
| MCU hung | Independent watchdog resets the MCU in about 2 s (A); every load switch has its enable pulled low | Hardware, firmware-independent | Test: MCU held in reset, all enables low, standby current only |
| Charger watchdog reset | SYS_MIN reverts to 3.5 V (not on the retained list, DS 9.3.1) | Running state loses 3.0 to 3.5 V | Firmware re-writes SYS_MIN after any charger watchdog fault (REG0C) |

Readings (script section 12, nominal RT1 9.53 k, NTC 10 k B 3380):
- Hot stop: TS <= 25.1% of REGN. Every tolerance corner is at or below 60 C there; nominal 58.4 C. ADC step 0.47% (DS), about 0.8 C per step at 60 C. **A:** the TS register layout (REG10) was cut off in the extract.
- Cold: **the TS ADC saturates at 80% of REGN, which is -6.5 C**, so -10 C cannot be told from -6.5 C. REQ-609 (run to -10 C, Should) is not met without a second NTC divider. Decision for the architect (O-12).

**Residual risk:** a hot cell with a running MCU is covered by firmware, with the MCU watchdog and default-off enables as the firmware-independent backstop. A hardware discharge cut-off (about 3 to 5 parts) is still the only independent cover for a stuck MCU that keeps loads on (X-06).

## 9. Sustained-load rules (REQ-321, R3-F04)

Hardware ceilings (limiters, REQ-072 worst trips): 3V3 header 217 mA, 5V header 268 mA. Firmware can only switch loads on or off, so the rules are exclusions:

| Rule | Text | Rail result |
|---|---|---|
| R1 | At most one of NFC field, 125 kHz field, Sub-GHz TX, IR TX at a time (**IR joins the arbiter group**) | Peak battery current 1,924 mA at 3.0 V (section 2) |
| R2 | The 125 kHz field and the 5V header output are never on together | 5V0 at most 268 mA, under 300 mA |
| R3 | While the NFC field or IR TX is on, microSD writes, vibration and the speaker are refused | 3V3 at most 585 mA, under 600 mA |

REQ-321's own test (one emitter and both header outputs at their limits) gives 5V0 = 268 + 167 = 435 mA and 3V3 about 786 mA only if R2 and R3 are not applied. The architect's rule (d) (3V3_MAIN at most 600 mA and 5V0 at most 300 mA, plus the backlight) bounds every allowed combination at 1,687 mA (1,868 mA at 80% efficiency); it is the guarantee and R1 to R3 are the explicit cases.

## 10. Isolation switches on the always-on rail (REV-003a R3a-F01): both routes

**Finding confirmed.** The design powered 2 x SN74CB3Q3245 from 3V3_MAIN. The datasheet gives ICC (VCC = 3.6 V, II/O = 0, switch ON or OFF) **1 mA typical and 2 mA maximum** per part, from a charge pump (SN74CB3Q3245, https://ti.com/lit/gpn/sn74cb3q3245, Sec 4.5 Electrical Characteristics, p. 5; charge pump in Sec 2 Description, p. 1; opened 2026-12-02). That is 2 to 4 mA in Stop 2, 14 to 28 times the whole standby budget. Nothing in the budget counted it.

**Datasheet for route 2.** SN74CB3T3245, 8-bit FET bus switch, 2.5 V and 3.3 V, 5 V-tolerant level shifter, SCDS136E (Revision E, May 2026), https://www.ti.com/lit/gpn/sn74cb3t3245 (opened 2026-12-02 through a summarising fetch; the extract does not number the table, so cited as Sec 5.5 Electrical Characteristics, p. 5): **ICC 40 uA maximum per part** at VCC = 3.6 V, II/O = 0, switch ON or OFF, VI = VCC or GND, and also with VI = 5.5 V; **no typical value is given**. ICC does not depend on the switch state. ΔICC (one control input at VCC - 0.6 V) is 300 uA max: OE must be driven to a full logic level. VCC 2.3 to 3.6 V and VI/O 0 to 5.5 V (Sec 5.3, p. 4). **Ioff is 10 uA** (VCC = 0, VO 0 to 5.5 V, VI = 0; Sec 5.5 p. 5; the extract does not show whether this is typical or maximum), ten times the CB3Q's 1 uA. Packages named in the thermal table (Sec 5.4, p. 5): DGS, DBQ, DGV, DW, PW; **no VQFN (RGY) is listed**, so the 4.5 x 3.5 mm footprint of the CB3Q does not carry over (ASSUMPTION; the ordering table Sec 11 was not read).

### The routes (script section 15; margin x1.2 on everything, self-discharge 30 / 40 uA, base standby 151.1 uA, base P2 65.4 mA)

| Route | Standby add (typ / max) | **P1 worst-cell days (722 mAh) typ / max** | P1 fresh days (950 mAh) typ / max | P1 worst, with +50 uA chip-detect, typ / max | P2 worst-cell h typ / max | P2 with backlight 100% |
|---|---|---|---|---|---|---|
| none (O-9b option ii, reference) | 0 | 142.3 | 179.2 | 110.8 | 9.19 | 7.36 |
| **0. As designed (CB3Q on 3V3_MAIN, OE high in Stop 2)** | 2,000 / 4,000 uA | **11.5 / 6.0 (FAILS 14 d)** | 15.1 / 7.9 | 11.3 / 5.9 | 8.91 / 8.65 | 7.18 / 7.01 |
| 0b. Same, firmware leaves OE low (10 kohm pull-up conducts 330 uA) | 2,330 / 4,330 uA | 10.0 / 5.6 | 13.1 / 7.3 | 9.8 / 5.5 | n/a | n/a |
| **1. CB3Q on a switched 3V3_ISO (load switch off in Stop 2)** | 1 / 1 uA (switch off-state, DS 6.5 max) | **141.5** | 178.2 | 110.4 | 9.13 / 9.07 (switches on 20% of the time) | 7.32 / 7.28 |
| 1f. Same with 3V3_ISO on 100% of the time (sensitivity) | 1 uA standby | 141.5 | 178.2 | 110.4 | 8.86 / 8.60 | 7.15 / 6.98 |
| **2. CB3T3245 on 3V3_MAIN, OE high in Stop 2** | 80 / 80 uA (no typ given) | **97.9** | 124.9 | 81.9 | 9.17 | 7.35 |
| 2b. CB3T3245 on 3V3_MAIN, OE low with a 100 kohm pull-up (header and slot DETECT stay live) | 113 / 113 uA | 86.7 | 111.0 | 73.9 | about 9.17 | about 7.35 |

Reading the table:
- **The design as it stood fails REQ-305's P1 Must** in every row of column 3, confirming REV-003a. The review's 11.6 and 6.0 days reproduce (11.5 and 6.0 here, with the always-on items below and the re-based base).
- **Both fixes pass with a large margin** (route 1: 10x the 14 days, route 2: 7x) and both keep P2 within 0.02 to 0.1 h of the no-switch figure. The P2 full-backlight case (7.4 h) is below 8 h without any switch and stays so; the switches are not what decides it.
- **OE must be held high in Stop 2** in every route (or have a 100 kohm pull-up, route 2b). With a 10 kohm pull-up and OE low in Stop 2, route 2 would cost 410 uA and give about 43 days: still passing, but it burns 3x the base standby.
- Route 1 conditions: the switch supply is **3V3_ISO**, a new gated rail from a line-44-class load switch (TPS2553-class; EN pulled low, T7) fed from 3V3_MAIN. The OE pull-up goes to 3V3_ISO and the MCU drives OE open-drain (so it never drives a pin into an unpowered switch). With 3V3_ISO off the switches are open (Ioff), so isolation holds in ship mode, with a flat cell and at first power-up exactly as before; with the MCU powered, a 5 V pin is allowed by DS13086 Table 30 (VDD + 4.0 V, capped at 6.0 V). **Cost:** one more gating switch (CAD 0.45 qty 1 / 0.30 qty 10 at the line-44 estimate, about CAD 0.3 to 0.5 per unit plus assembly), one more MCU pin (ISO_EN; 104 used, 9 spare becomes 8), and **slot DETECT can no longer wake the device through the switch**: route DETECT around the switch through a divider (like the iButton sense) or use the mechanical slot switch (rf-plan 7), whose 1 Mohm pull-up is in section 3. Firmware must switch 3V3_ISO on before closing OE and off after opening it.
- Route 2 conditions: no new rail and no new pin. Its datasheet limit is 40 uA at 3.6 V, no typical figure, so the 80 uA is a ceiling (the real figure is probably lower: not budgeted as such). **Two items for electrical-lead and the architect:** (a) the **10 uA Ioff** (CB3Q: 1 uA) matters in exactly the state the switch exists for. With 5 V on a header pin and VCC = 0, up to 16 channels x 10 uA = 160 uA can leak through the 330 ohm toward the MCU pins and, through their protection diodes, into the unpowered 3V3_MAIN. Whether that raises 3V3_MAIN to a damaging level depends on the rail's own leakage (not read): ADR-0006's off-state test must measure the MCU-side rail voltage with 5 V on all 16 pins. (b) the package: no RGY (VQFN) is listed, so the board-area figure of part-selection 8.4 (60 mm2) needs redoing (R-27, FU-04); price and stock for the CB3T3245 were not read (BOM line 45's alternate column lists it as "datasheet SCDS136E not read in detail"). The CB3T's level-clamping output (the datasheet's "level shifter" title) is a plus for the MCU pins.
- **Always-on items found in this round** (all in section 3, none depends on the route): TPS2553-class and gating switches off-state (7 uA, was 2 uA, because BOM line 21 now has 5 parts and line 44 has 2); microSD card-detect and slot-switch pull-ups (3.3 uA each at 1 Mohm); ESD-array and P-FET leakage (0.3 uA); the comparator (0.2 uA); and zero-current rules for the interlock senses, the OE pull-up and the iButton pull-up.

### Restating O-9b for Matthew (for the architect)

| | Option (i) as written in ADR-0006 and O-9b | Option (i), route 1 | Option (i), route 2 | Option (ii) (no switches) |
|---|---|---|---|---|
| Cost stated | +CAD 3.58, one pin, 60 mm2 | about CAD 3.58 + 0.3 to 0.5, **two pins**, about 60 mm2 + the load switch (A) | CB3T price not read; no new pin; **area unknown (no RGY package)** | 0 |
| Standby cost | not stated | **+1 uA**; P1 141.5 days worst case | **+80 uA**; P1 97.9 days worst case | 0; P1 142.3 days |
| P2 cost | not stated | -0.06 to -0.12 h | -0.02 h | 0 |
| REQ-305 P1 (14 days) | **fails: 6.0 to 11.5 days** | passes, 10x | passes, 7x | passes, 10x |
| Slot DETECT wake through the switch | yes | **no** (route around the switch) | yes with 2b (+33 uA) | n/a |
| Off-state leakage toward the MCU side | 1 uA per channel | 1 uA per channel | **10 uA per channel (to be measured)** | n/a (REQ-085 not met off) |

## 11. Charge-window comparator supply (REV-003a R3a-F15; script section 16)

- **Decision: power the comparator and its threshold ladder from REGN** (the BQ25896's own 6 V-class LDO, A), not from BAT. The ladder is ratiometric to REGN like the charger's own thresholds, so a REGN tolerance cancels.
- REGN is on only while the charger converts from VBUS or while a battery-monitor conversion runs. Current: 13.8 uA while REGN is on (A: 470 kohm ladder + 1 uA comparator). Standby: 0.23 uA average (1 s in 60 s, in section 3). Idle and P2: 0.014 mA while the monitor runs (inside the 1 mA monitor term, A). **Ship mode: 0.**
- **Why not BAT:** a BAT-powered comparator draws about 8.9 uA continuously (3.7 V across the same ladder + 1 uA), which adds 6% to the standby total and takes ship mode to **49.0% left at 5%/month, below REQ-308's 50%** (61.0% at 3%/month). From REGN, ship mode stays at 53% / 65%.
- **Fail-safe reasoning:** charging needs REGN, so whenever charging can happen the comparator has power. With REGN down (no VBUS, no conversion) nothing is charging, so there is nothing to hold off.
- **Interface rules for electrical-lead and firmware:** CHG_WIN_OK is meaningful only while REGN is up (PG set, or a conversion running); firmware reads it only then, because an open-drain output with no supply reads as OK (A: the part has no clamp diode from the output to V+; check at part selection). The comparator's output to the charger's charge-enable input must also be defined while REGN rises (charging starts only after REGN is up, so the comparator wakes first or with it: check the power-up order on the bench). Part and thresholds come with the real R-T table of the cell NTC (BOM line 47, before EVT schematic freeze).

## 12. Worst-case charge current with VBUS up to the eFuse OVLO (REV-003a R3a-F10; script section 17)

Battery current = VBUS x Iin_max x eta / V(SYS floor), with Iin_max = 0.5253 A (R_ILIM 750 ohm at -1%, K_ILIM 390), eta 0.95 (optimistic, so a ceiling), cell maximum 1.000 A.

| VBUS | Floor 3.5 V (SYS_MIN default) | Floor 3.0 V (SYS_MIN set by firmware) |
|---|---|---|
| 5.25 V (USB +5%) | 0.748 A (75%) | 0.873 A (87%) |
| 5.50 V | 0.784 A (78%) | 0.915 A (91%) |
| 6.00 V (OVLO nominal) | 0.855 A (86%) | 0.998 A (100%) |
| **6.30 V (OVLO nominal +5%, A)** | **0.898 A (90%)** | **1.048 A (105%)** |

- **OVLO basis:** the eFuse's OVLO threshold is set from a 1.20 V reference by a divider (TPS259470A 7.3.3); the reference and divider tolerance were not read. ASSUMPTION: 3% reference + two 1% resistors, taken as +5% at the top: 6.3 V.
- **REQ-314 at power-on defaults (firmware never runs):** SYS_MIN is 3.5 V (REG03 default), so the floor is 3.5 V and **the worst case is 0.898 A, 90% of the cell maximum, with VBUS at 6.3 V: REQ-314 holds**. The same is true after any charger watchdog reset (SYS_MIN, ICHG and the other registers return to defaults together, DS 9.3.1; watchdog never off, invariant I4). Basis: below SYS_MIN the charger converts at SYS_MIN and the BATFET passes that current to the cell, so the 3.5 V divisor applies (ASSUMPTION: NVDC behaviour below SYS_MIN, as in REV-003a's note; datasheet behaviour not re-read).
- **With firmware running** SYS_MIN is 3.0 V (T1, needed for REQ-315), so the ILIM ceiling alone would allow 1.048 A at 6.3 V (and 0.998 A at 6.0 V). The bound is then the ICHG register: invariant I2 caps it at 960 mA (code 15), 4.0% under the 1.0 A maximum. That holds only if the charger's ICHG accuracy is within about +4.2%; the accuracy was not read (A). It is a firmware-set bound, not hardware, and it is not part of the REQ-314 power-on-default claim.
- **Optional hardware closure** (power-engineer's choice if the architect wants it in hardware at the 3.0 V floor): set the OVLO nominal to about 5.7 V. Its maximum is then about 6.0 V (5.73 V x 1.05 = 6.01 V, which holds the 3.0 V-floor case at 100%) and its minimum is 5.44 V, 3.6% above a 5.25 V source, which leaves little room for a charger's ripple and cable resonance (nuisance trips). I do **not** change the OVLO in this round: REQ-314 holds at defaults and the firmware bound covers the running state. Decision listed below.
- Thermal at 6.3 V: BQ25896 0.25 W, junction 60 to 70 C at 40 to 80 C/W (A): no flag.

## 13. Items that are ASSUMPTION and move the answer

| ASSUMPTION | Used in | Effect if wrong |
|---|---|---|
| Cell capacity 1,000 mAh typical, 1,000 mA charge | everything | If the Farnell 3770113 table were right the cell would be 1,400 mAh: run times improve, R_ILIM stays safe. No Varta written confirmation yet |
| Cell minimum capacity 950 mAh and 500-cycle 80% | run times | The 016 sheet leaves both blank |
| STM32U585 run current 19.5 uA/MHz and Stop 2 9.05 uA | P1, P2 | Taken from the firmware architecture and part-selection; DS13086 not re-opened in this round. 1 uA of Stop 2 is about 0.7% of P1 |
| CB3T3245 ICC at its 40 uA maximum, both parts continuously | route 2 | Real value is lower; only improves P1 |
| Load-switch on-state current 100 uA, off 1 uA, 20% on-duty | route 1 | At 100% duty P2 loses another 0.3 h (row 1f) |
| Charger ADC/REGN current 1 mA, conversion up to 1 s | standby (+17.7 uA), P2 | At 0.1 s and 0.3 mA the standby cost is about 1 uA |
| Comparator ladder 470 kohm, REGN about 6 V | section 11 | The BAT-powered case moves in proportion; the REGN case stays under 1 uA in standby |
| Pull-ups 1 Mohm on card-detect and slot switch | standby (6.6 uA) | At 100 kohm: 66 uA, P1 worst-case days fall about 25% |
| OVLO +5% at the top | section 12 | At +3% (6.18 V) 0.88 A at 3.5 V |
| TPS63802 / TPS61023 efficiency 0.88 / 0.90 | peak corner, thermal | At 0.80 the REQ-321 corner is 2,126 mA without R3 and 1,763 mA with it |
| Backlight 256 mW at 100%, 60% setting, 50% duty | P2, idle | P2 7.4 h at backlight 100% |
| EM4095 current 7 mA + 0.64 x antenna peak (150 mA) at 5% duty | P2, peak | Field-on battery current 155 mA; 290 mA at the limit |
| NFC field-on 100 mA, 10% duty | P2 | NFC at 200 mA: 8.0 h |
| Cell self-discharge 3%/month | P1, ship | At 5%/month ship mode is 53%; P1 changes by under 5% |
| PCM quiescent 6 uA | ship mode | Adds up to 8% to a 6-month drain |
| Thermal resistances | thermal | BQ25896 at 80 C/W is 70 C at 6.3 V |
| SYS floor 3.5 V at defaults, 3.0 V with firmware | R_ILIM, section 12 | The datasheet range is 3.0 to 3.7 V; NVDC behaviour below SYS_MIN not re-read |

Not done: dynamic modelling of cell voltage sag, temperature derating of capacity, the Navi or Linux domain (T2 and T3), the modem (T3), charger efficiency below 2 A, the companion's animation duty in P2 (ui-architecture), and chip-detect layer 2 current (no source).
