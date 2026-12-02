#!/usr/bin/env python3
"""WP-005 T1 power budget and protection arithmetic (power-engineer).

Run: python3 -I tools/power_budget.py
Every input is tagged DS (datasheet value, cited in docs/hardware/power-budget.md)
or ASSUMPTION. Change an ASSUMPTION here and re-run; the docs quote this output.
"""
import math, itertools

# ---------------- cell (Varta LPP 523450 S PCM W, 56457 201 016) --------------------------------
# REV-003 R3-F01. Controlling datasheet: texim-europe.com getfile.ashx?id=136639 (VKB 56457 201 016 / 201 020):
#   header 1,000 mAh 3.7 Wh; max continuous charge 1,000 mA; cut-off 10 mA or 3.5 h; drawing note "5,4 MAX";
#   PCM OC 2.0-4.5 A, 8-16 ms; NTC 10 k B 3380 (white wire). The Farnell 3770113.pdf table (1,320/1,400 mAh,
#   1,980 mA) is the LPP 503759 8HH table pasted into the wrong sheet (Varta CellPac LITE handbook Rev 2.2, texim id=125639:
#   LPP 523450 S = 1,000 mAh; LPP 503759 8HH = 1,400 mAh). Minimum capacity is blank on the 016 sheet: 950 mAh is the
#   same-cell sibling 56457 201 012 value (Farnell 2026383.pdf), ASSUMPTION for the 016.
CAP_MIN, CAP_TYP = 950.0, 1000.0           # mAh; min is ASSUMPTION (sibling 201 012 sheet), typ DS
CAP_AGED = 0.80                            # ASSUMPTION: sibling sheet 500 cycles >= 800 mAh of 1000; 016 sheet gives no figure
CAP_CUTOFF = 0.95                          # ASSUMPTION: usable fraction to 3.0 V at low rate
V_NOM = 3.7                                # DS
I_CHG_MAX = 1000.0                         # mA, DS (016 sheet id=136639 and sibling 012 sheet): max continuous charge current
PCM_OC_MIN = 2000.0                        # mA, DS overcurrent detect lower bound (all three sheets), 8-16 ms delay
CELL_T_MAX_MM = 5.4                        # DS drawing note "5,4 MAX" (distributor page lists 5.3)
H33_MAX, H5_MAX = 217.0, 268.0             # mA, REQ-072 worst-case limiter trips (TPS2553 R_ILIM 130 k / 105 k)
IR_PK_MA = 150.0                           # mA, IR emitter peak on 3V3 (budget table value; ADR-0015 says 100 mA bursts)
SELF_DISCH_PM = 0.03                       # ASSUMPTION 3 %/month (cell datasheet gives none)
MARGIN = 1.20                              # charter: at least 20 % current margin
# STM32U585 (ADR-0003, REV-003a re-base, REV-003 R3-F10): 19.5 uA/MHz at 160 MHz run (firmware architecture section 2; DS13086 via part-selection 2.2, not re-opened here: tagged A);
# Stop 2 with 8 KB SRAM2 retained, 25 C, 3.0 V, LDO part (ZIT6): 9.05 uA (DS13086 Tables 53 and 55 pp175-176 via part-selection 2.2). The part has no radio, so the BLE rows are gone.
MCU_RUN_MA = 19.5e-3*160
STOP2_UA = 9.05

def hdr(t): print("\n## " + t)

# ---------------- 1. charge-current ceiling set by ILIM resistor (BQ25896) --------------------
hdr("1. Input-current ceiling and charge-current ceiling (BQ25896, K_ILIM 320..390, typ 355 A*ohm, DS 8.5) (R3-F01)")
R_ILIM = 750.0           # E96, 1 %. Sized for the 1,000 mA cell maximum with margin (was 402 ohm for the 1,980 mA reading)
TOL_R = 0.01
iin_min = 320.0/(R_ILIM*(1+TOL_R)); iin_typ = 355.0/R_ILIM; iin_max = 390.0/(R_ILIM*(1-TOL_R))
print(f"R_ILIM={R_ILIM:.0f} ohm 1%: Iin min/typ/max = {iin_min:.3f}/{iin_typ:.3f}/{iin_max:.3f} A")
ETA_CHG = 0.925                            # DS Section 1 (92.5 % at 2 A charge); used for charge time and thermal (loss)
ETA_CHG_CEIL = 0.95                        # ASSUMPTION: optimistic bound used only for the over-current ceiling (higher eta = higher battery current)
VBUS_MAX = 5.25                            # USB 5 V +5 % (ASSUMPTION)
V_SYS_FLOOR = 3.0                          # DS: SYS_MIN range 3.0-3.7 V (REG03), so the buck never runs below 3.0 V; a lower VBAT is carried by the BATFET at the same current
print(f"  input-power ceiling: {VBUS_MAX*iin_max:.2f} W max; battery current ceiling = {VBUS_MAX:.2f} V x Iin_max x eta {ETA_CHG_CEIL} / V(SYS floor)")
for vs in (3.0, 3.3, 3.7, 4.2):
    ib = VBUS_MAX*iin_max*ETA_CHG_CEIL/vs
    print(f"  worst-case battery current, no system load, V={vs:.1f} V: {ib:.3f} A  (cell max {I_CHG_MAX/1000:.2f} A, margin {100*(1-ib/(I_CHG_MAX/1000)):.1f} %)")
ib_ceiling = VBUS_MAX*iin_max*ETA_CHG_CEIL/V_SYS_FLOOR
need_r = lambda frac: 390.0/(I_CHG_MAX/1000*frac*V_SYS_FLOOR/(VBUS_MAX*ETA_CHG_CEIL))/(1-TOL_R)
print(f"  smallest R_ILIM for 100 % of the cell maximum: {need_r(1.0):.0f} ohm; for 90 %: {need_r(0.9):.0f} ohm; chosen {R_ILIM:.0f} ohm gives {100*ib_ceiling/(I_CHG_MAX/1000):.0f} % of the cell maximum")
print("  The old 402 ohm would give", f"{VBUS_MAX*(390.0/(402.0*0.99))*ETA_CHG_CEIL/V_SYS_FLOOR:.2f} A", "at 3.0 V: over the 1,000 mA reading by 59 %, which is why it is replaced.")
print(f"  BQ25896 power-on defaults (DS Table 10): ICHG 2048 mA (REG04), IINLIM 500 mA (REG00), EN_ILIM 1, CHG_TIMER 12 h, ITERM 256 mA, SYS_MIN 3.5 V. ICHG default is above the cell maximum: the ILIM pin ceiling is what keeps it legal, and only while EN_ILIM = 1 (REG00 bit 6).")
print("  Firmware caps (secure world): ICHG <= 960 mA (code 15, 64 mA steps), EN_ILIM never written to 0, read back every watchdog service.")
ib_cc_min = 4.75*iin_min*ETA_CHG/3.9
ib_cc_typ = 5.0*iin_typ*ETA_CHG/3.9
print(f"  CC-phase battery current, no load, 3.9 V: minimum (VBUS 4.75 V, K 320, R +1 %) {ib_cc_min:.2f} A; typical (5.0 V, K 355) {ib_cc_typ:.2f} A")

# ---------------- 2. charge time (REQ-304) ---------------------------------------------------
hdr("2. Charge time, full charge from a 15 W charger (model; ASSUMPTION CC ends at 75 % of capacity)")
def charge_time(cap, icc_a, iterm_a=0.064, cc_frac=0.75):
    t_cc = cap*cc_frac/1000/icc_a
    q_cv = cap*(1-cc_frac)/1000
    tau = q_cv/(icc_a-iterm_a)
    t_cv = tau*math.log(icc_a/iterm_a)
    return t_cc, t_cv
P2_LOAD_A = 0.080      # battery-side P2 average with margin (U585 re-base: 78.5 mA; checked against section 4 and section 14)
for label, cap, icc in (("typ cell 1000 mAh, no load, typical input",   CAP_TYP, ib_cc_typ),
                        ("min cell 950 mAh, no load, minimum input",     CAP_MIN, ib_cc_min),
                        ("typ cell, P2 running, typical input",         CAP_TYP, ib_cc_typ-P2_LOAD_A),
                        ("min cell, P2 running, minimum input",         CAP_MIN, ib_cc_min-P2_LOAD_A),
                        ("aged cell (80 % of typ), no load, minimum input", CAP_TYP*CAP_AGED, ib_cc_min)):
    a,b = charge_time(cap, icc)
    print(f"  {label}: Icc={icc:.2f} A, CC {a:.2f} h + CV {b:.2f} h = {a+b:.2f} h   (REQ-304 target <= 3 h, Should)")
print("  Termination 64 mA is the BQ25896 minimum (REG05 ITERM 64..1024 mA, 64 mA steps, DS); the cell recommends 10 mA or 3.5 h. Stopping at 64 mA is safe (earlier) but leaves a few % of capacity.")
print("  Safety timer: CHG_TIMER options 5/8/12/20 h, default 12 h (DS REG07). The cell recommends 3.5 h: the shortest the charger offers is 5 h. Firmware sets 5 h; hardware default stays 12 h.")

# ---------------- 3. NTC network for the hardware charge-temperature window (F39) -------------
hdr("3. TS network: hardware charge window (BQ25896 VT1 73.25 %, VT5 34.375 % of REGN, DS 8.5)")
def ntc(T, r25=10000.0, B=3380.0):
    Tk = T+273.15
    return r25*math.exp(B*(1/Tk-1/298.15))
# model check with the datasheet's 103AT example (27.28 k at 0 C, 3.02 k at 60 C, 9.2.7.5.1)
for B in (3380,3435,3450):
    print(f"  B={B}: R(0C)={ntc(0,B=B)/1e3:.2f} k (DS 27.28 k), R(60C)={ntc(60,B=B)/1e3:.2f} k (DS 3.02 k)")
VT1, VT5, VT2, VT3 = 0.7325, 0.34375, 0.6825, 0.4475
# topology recovered from DS example: f = (RT2||RNTC)/(RT1 + RT2||RNTC); check
rt1, rt2 = 5240.0, 30310.0
par = lambda a,b: a*b/(a+b)
print(f"  topology check with DS example RT1=5.24k RT2=30.31k: cold f={par(rt2,27280)/(rt1+par(rt2,27280)):.4f} (VT1 {VT1}), hot f={par(rt2,3020)/(rt1+par(rt2,3020)):.4f} (VT5 {VT5})")
E96 = [100,102,105,107,110,113,115,118,121,124,127,130,133,137,140,143,147,150,154,158,162,165,169,174,178,182,187,191,196,200,205,210,215,221,226,232,237,243,249,255,261,267,274,280,287,294,301,309,316,324,332,340,348,357,365,374,383,392,402,412,422,432,442,453,464,475,487,499,511,523,536,549,562,576,590,604,619,634,649,665,681,698,715,732,750,768,787,806,825,845,866,887,909,931,953,976]
def e96(x):
    best=None
    for dec in (1e0,1e1,1e2,1e3,1e4,1e5):
        for v in E96:
            c=v*dec/100.0
            if best is None or abs(math.log(c/x))<abs(math.log(best/x)): best=c
    return best
def trip_temp(R1_, R2_, vt, r25, B):
    def f(T):
        r = ntc(T,r25,B)
        g = r if R2_ is None else par(R2_, r)
        return g/(R1_+g) - vt
    lo, hi = -40.0, 100.0
    for _ in range(100):
        mid=(lo+hi)/2
        if f(lo)*f(mid)<=0: hi=mid
        else: lo=mid
    return (lo+hi)/2
def corners(R1_, rtol):
    cs=[];hs=[]
    for a,c,d,e in itertools.product((-1,1),repeat=4):
        r1_=R1_*(1+a*rtol)
        r25=10000*(1+c*0.01); B=3380*(1+d*0.01)       # ASSUMPTION: NTC R25 +-1 %, B +-1 %
        vt1=VT1+e*0.005; vt5=VT5+e*0.005               # DS min/max +-0.5 points
        cs.append(trip_temp(r1_,None,vt1,r25,B)); hs.append(trip_temp(r1_,None,vt5,r25,B))
    return min(cs),max(cs),min(hs),max(hs)
print("  Note: with RT2 omitted the window is the narrowest the fixed VT1/VT5 ratio (5.23) allows; RT2 can only widen it.")
print("  RT1 only (REGN -> RT1 -> TS, NTC to GND): window vs RT1, worst-case corners (R tol 0.1 %, NTC R25 1 %, B 1 %, VT +-0.5 pt)")
best=None
for R1_ in (8870,9090,9310,9530,9760,10000):
    nc=trip_temp(R1_,None,VT1,10000,3380); nh=trip_temp(R1_,None,VT5,10000,3380)
    c0,c1,h0,h1=corners(R1_,0.001)
    print(f"   RT1={R1_:5d}: nominal cold {nc:5.2f} C hot {nh:5.2f} C | worst cold {c0:5.2f}..{c1:5.2f} C, worst hot {h0:5.2f}..{h1:5.2f} C")
R1 = next(r for r in (8870,9090,9310,9530,9760,10000) if corners(r,0.001)[0] <= 0.9)  # first RT1 whose worst-case cold trip is <= 0.9 C is the highest-RT1 option; see below
R1 = max(r for r in (8870,9090,9310,9530,9760,10000) if corners(r,0.001)[0] >= 0.5)   # protect the cold side: worst-case cold trip >= 0.5 C
nc=trip_temp(R1,None,VT1,10000,3380); nh=trip_temp(R1,None,VT5,10000,3380)
print(f"  chosen RT1={R1:.0f} ohm (0.1 %): nominal cold {nc:.2f} C, hot {nh:.2f} C; JEITA T2 {trip_temp(R1,None,VT2,10000,3380):.1f} C, T3 {trip_temp(R1,None,VT3,10000,3380):.1f} C")
for rtol in (0.01,):
    c0,c1,h0,h1=corners(R1,rtol)
    print(f"  same with 1 % resistor: worst cold {c0:.2f}..{c1:.2f} C, worst hot {h0:.2f}..{h1:.2f} C")
# RSS (statistical) view of the hot overshoot
import statistics
c0,c1,h0,h1=corners(R1,0.001)
print(f"  worst-case hot overshoot vs 45 C: {h1-45:.2f} C ; worst-case cold undershoot vs 0 C: {min(0,c0):.2f} C")

# ---------------- 4. load model --------------------------------------------------------------
V33 = 3.3
# (name, current mA at 3V3 when on, duty in P2, source tag)
P2 = [
 ("MCU STM32U585 run 160 MHz (19.5 uA/MHz x 160)", MCU_RUN_MA, 1.00, "A: firmware arch. 2 / DS13086"),
 ("Display panel + logic (on)",                 5.0,        0.50, "ASSUMPTION"),
 ("Display panel in sleep (off half)",          0.02,       0.50, "ASSUMPTION"),
 ("CC1101 RX 915 MHz 15.7 mA, 25 % duty",       15.7,       0.25, "DS Table 4 / 4.1"),
 ("CC1101 TX +10 dBm 915 MHz 30.7 mA, 1 % duty",30.7,       0.01, "DS Table 4 / 4.1"),
 ("CC1101 IDLE 1.7 mA, 10 % duty",              1.7,        0.10, "DS Table 4 / 4.1"),
 ("ST25R3916 reader field on 100 mA, 10 % duty",100.0,      0.10, "ASSUMPTION (DS ceiling 350 mA rms)"),
 ("IR TX 150 mA, 0.5 % duty",                   150.0,      0.005,"ASSUMPTION"),
 ("IR RX module 0.35 mA, 20 % duty",            0.35,       0.20, "ASSUMPTION"),
 ("microSD active 30 mA, 10 % duty",            30.0,       0.10, "ASSUMPTION"),
 ("microSD idle 0.3 mA, 90 % duty",             0.3,        0.90, "ASSUMPTION"),
 ("RGB/TX LEDs 5 mA, 20 % duty",                5.0,        0.20, "ASSUMPTION"),
 ("Vibration 80 mA, 1 % duty",                  80.0,       0.01, "ASSUMPTION"),
 ("Speaker 40 mA, 2 % duty",                    40.0,       0.02, "ASSUMPTION"),
 ("Header 3V3 accessory 25 mA, 20 % duty",      25.0,       0.20, "ASSUMPTION (P2 definition)"),
]
ETA_33 = 0.88    # ASSUMPTION: TPS63802 efficiency curves are figures only (not read)
ETA_BL = 0.85    # ASSUMPTION backlight boost
BL_FULL_MW, BL_FRAC, BL_DUTY = 256.0, 0.60, 0.50      # Orient panel rated 256 mW (ui-architecture 2, via architect re-base X-09); 60 % setting and 50 % duty are ASSUMPTION
# battery-side quiescent (uA): BQ25896 60 max, TPS63802 11, MAX17048 40 max (active), misc 20 (ASSUMPTION)
I_ADC_RUN_UA = 1000        # ASSUMPTION (R3-F02): charger battery monitor and REGN stay on while the MCU runs, so TS and VBAT can be read every second
Q_P2_UA = 60+11+40+20+I_ADC_RUN_UA
# EM4095 125 kHz front end runs from 5V0 (VDD 4.1..5.5 V, DS p.1): 7 mA chip max + 0.64 x antenna peak current (A: bridge average)
ETA_5V = 0.90           # ASSUMPTION: TPS61023 is 94 % at 1.5 A (DS Sec.1); light-load figure not read
LF_I_MA, LF_DUTY = 7+0.64*150, 0.05      # RSER chosen for ~150 mA antenna peak (limit 250 mA, DS); 5 % duty in P2
LF_CEIL_MA = 7+0.64*250                  # at the 250 mA recommended maximum

def p2_current(duty_scale=1.0):
    i33 = sum(i*d for _,i,d,_ in P2)
    ibat_33 = i33*V33/(ETA_33*V_NOM)
    ibat_bl = BL_FULL_MW*BL_FRAC*BL_DUTY/ETA_BL/V_NOM
    ibat_lf = LF_I_MA*5.0*LF_DUTY/ETA_5V/V_NOM
    return i33, ibat_33, ibat_bl, Q_P2_UA/1000.0+ibat_lf
hdr("4. P2 Tools profile (screen on half the time, tool duty cycle as defined here)")
rows=[]
for n,i,d,s in P2:
    rows.append((n,i,d,i*d,s))
for n,i,d,avg,s in rows: print(f"  {n:<48s} {i:8.2f} mA x {d:5.3f} = {avg:7.3f} mA   [{s}]")
i33, ib33, ibbl, iq = p2_current()
print(f"  sum on 3V3 rail: {i33:.2f} mA avg -> battery {ib33:.2f} mA (eta {ETA_33})")
print(f"  backlight {BL_FULL_MW*BL_FRAC:.0f} mW x {BL_DUTY} duty / eta {ETA_BL} -> battery {ibbl:.2f} mA")
print(f"  EM4095 125 kHz front end on 5V0: {LF_I_MA:.0f} mA at 5 V, {LF_DUTY*100:.0f} % duty, eta {ETA_5V} -> battery {LF_I_MA*5.0*LF_DUTY/ETA_5V/V_NOM:.2f} mA  (field-on battery current {LF_I_MA*5.0/ETA_5V/V_NOM:.0f} mA)")
print(f"  quiescent (BQ25896 60 + TPS63802 11 + MAX17048 40 + misc 20 + charger ADC/REGN while running 1000 uA) -> battery {Q_P2_UA/1000:.3f} mA")
p2_bat = ib33+ibbl+iq
p2_m = p2_bat*MARGIN
print(f"  P2 average battery current {p2_bat:.1f} mA; with 20 % margin {p2_m:.1f} mA")
for lab,cap in ((f"fresh typical ({CAP_TYP:.0f} mAh x {CAP_CUTOFF})",CAP_TYP*CAP_CUTOFF),
                (f"worst: min cap {CAP_MIN:.0f} x {CAP_AGED} aged x {CAP_CUTOFF}",CAP_MIN*CAP_AGED*CAP_CUTOFF)):
    print(f"  P2 run time, {lab}: {cap/p2_m:.1f} h (REQ-305 >= 8 h)")
# sensitivity: backlight and NFC assumptions
for lab,blf,nfc in (("backlight 100 %, NFC 100 mA",1.0,100.0),("backlight 60 %, NFC 200 mA",0.6,200.0),("backlight 100 %, NFC 200 mA",1.0,200.0)):
    i33s = i33 + (nfc-100.0)*0.10
    ib = i33s*V33/(ETA_33*V_NOM) + BL_FULL_MW*blf*BL_DUTY/ETA_BL/V_NOM + iq
    cap = CAP_MIN*CAP_AGED*CAP_CUTOFF
    print(f"  sensitivity {lab}: {ib*MARGIN:.0f} mA (margin incl.) -> worst-case run time {cap/(ib*MARGIN):.1f} h")

hdr("5. Other modes (battery side)")
# idle: display on 100 %, UI at 64 MHz, no RF
idle33 = MCU_RUN_MA + 5.0 + 0.3 + 1.7*0.0 + 0.3
idle_bat = idle33*V33/(ETA_33*V_NOM) + BL_FULL_MW*BL_FRAC/ETA_BL/V_NOM + Q_P2_UA/1000.0
print(f"  idle (screen on 100 %, MCU 160 MHz, no RF, SD idle): {idle_bat:.1f} mA; with margin {idle_bat*MARGIN:.1f} mA")
# sleep / P1 standby (uA)
SB = [("STM32U585ZIT6 Stop 2 + RTC, LDO part (25 C, 3.0 V, 8 KB SRAM2)", STOP2_UA, "DS13086 Tables 53/55 via part-selection 2.2"),
      ("CC1101 SLEEP (max 1 uA)", 1.0, "DS Table 4"),
      ("ST25R3916 power-down (0.6 uA at 5 V)", 1.0, "DS (rounded up)"),
      ("MAX17048 hibernate (max 5 uA)", 5.0, "DS p.2"),
      ("BQ25896 battery-only High-Z, BATFET on (max)", 60.0, "DS 8.5"),
      ("TPS63802 Iq (typ 11 uA, x2 margin)", 22.0, "DS 8.5 x2"),
      ("TPS61023 shutdown (max 0.2 uA)", 0.2, "DS 6.5"),
      ("TPS2553 x5 (BOM line 21: 3V3 header, 5V header, slot, microSD+IR, 5V_LF) + 2 gating switches (line 44) off, max 1 uA each (DS 6.5; line 44 part not chosen: A)", 7.0, "DS 6.5 + A"),
      ("Display module, sleep (logic leakage)", 10.0, "ASSUMPTION"),
      ("microSD switched off, IR RX gated", 1.0, "ASSUMPTION"),
      ("Pull-ups, divider leakage, misc", 10.0, "ASSUMPTION"),
      ("TS thermistor sampling in Stop 2 (R3-F02): see section 13", None, "ASSUMPTION")]
# TS sampling cost (section 13 inputs): one-shot charger ADC conversion every T_TS seconds from an RTC wake
T_TS_S      = 60.0     # s, sampling period in Stop 2 (cell thermal time constant is minutes; nothing in standby can heat the cell quickly)
T_AWAKE_S   = 0.020    # s MCU awake per sample: wake, CONV_START write, later 3 register reads (ASSUMPTION); it sleeps in Stop 2 while converting
T_CONV_S    = 1.0      # s: one-shot conversion "ready after tCONV (maximum 1 second)" (BQ25896 DS 9.2.8); REGN stays on for the whole time
I_MCU_RUN   = MCU_RUN_MA      # mA at 3V3, run 160 MHz (U585)
I_CHG_EXTRA = 1.0      # mA: REGN LDO + ADC + TS bias while the battery monitor runs (ASSUMPTION; datasheet gives no figure: "can increase quiescent current")
ts_ua = ((I_MCU_RUN*3.3/(0.88*3.7))*T_AWAKE_S + I_CHG_EXTRA*T_CONV_S)/T_TS_S*1000.0
SB[-1] = (SB[-1][0], ts_ua, SB[-1][2])
# ---- always-on pull-ups and leakage identified in REV-003a R3a-F01 (nothing here depends on the isolation-switch route) ----
T_CMP_REGN_UA = 6.0/470e3*1e6 + 1.0     # uA while REGN (about 6 V, A) is up: 470 kohm window ladder + 1 uA comparator (A); powered from REGN, section 16
SB += [("Charge-window comparator + ladder from REGN: %.1f uA only while REGN is on (1 s in 60 s); 0 in ship mode (R3a-F15)" % T_CMP_REGN_UA, T_CMP_REGN_UA*T_CONV_S/T_TS_S, "A"),
       ("ESD arrays, about 20 channels x 10 nA (TPD1E05U06 10 nA max at 2.5 V, DS Sec 5.4 p7; TPD4E05U06 per channel A)", 0.2, "DS + A"),
       ("iButton P-FET Q2 off leakage; sense divider has no current with the pad at 0 V", 0.1, "A"),
       ("microSD card-detect pull-up 1 Mohm, card inserted (3.3 V / 1 Mohm); 33 uA if it were 100 kohm", 3.3, "A"),
       ("Chip-slot detect switch pull-up 1 Mohm, chip inserted (rf-plan 7 layer 1)", 3.3, "A"),
       ("Interlock senses (INTLK_SUBG/NFC/LF): pull-up driven by a GPIO only while polled (rule); static 100 kohm would be 33 uA each with a fixture fitted", 0.0, "rule"),
       ("I2C power-bus pull-ups (bus idle), load-switch EN pull-downs (EN low), OW_PU_N and OW_DRV gate resistors (P-FET off, N-FET off)", 0.0, "idle states"),
       ("HDR_BUS_OE pull-up 10 kohm: 0 with OE held HIGH in Stop 2 (rule); 330 uA if firmware leaves OE low", 0.0, "rule")]
sb_ua = sum(x for _,x,_ in SB)
for n,x,s in SB: print(f"  {n:<70s} {x:6.1f} uA [{s}]")
print(f"  P1 standby total BEFORE the isolation switches (3V3 loads taken at battery side, conservative) {sb_ua:.1f} uA; with 20 % margin {sb_ua*MARGIN:.1f} uA; the switches are added per route in section 15")
for lab,cap in (("fresh typ",CAP_TYP*CAP_CUTOFF),("worst",CAP_MIN*CAP_AGED*CAP_CUTOFF)):
    sd_ua = SELF_DISCH_PM*cap/(30*24)*1000          # self-discharge as an equivalent current
    tot = sb_ua*MARGIN + sd_ua
    days = cap/(tot/1000)/24
    print(f"  P1 days, {lab}: cell {cap:.0f} mAh, self-discharge equiv {sd_ua:.0f} uA, total {tot:.0f} uA -> {days:.0f} days (REQ-305 >= 14 d)")
hdr("6. Ship mode / hard off and 6-month retention (REQ-308)")
SHIP = [("BQ25896 battery-only, High-Z, BATFET disabled (max)", 23.0, "DS 8.5"),
        ("MAX17048 hibernate (max); sleep 2 uA max if MCU sleeps it first", 5.0, "DS p.2"),
        ("Cell PCM quiescent", 6.0, "ASSUMPTION (not in Varta extract)"),
        ("RTC backup LDO + STM32 VBAT/LSE (REQ-311 option)", 1.5, "ASSUMPTION"),
        ("Reverse-battery P-FET and divider leakage", 1.0, "ASSUMPTION"),
        ("Charge-window comparator: powered from REGN, which is off with the BATFET disabled (R3a-F15)", 0.0, "design rule"),
        ("Isolation switches: 3V3_MAIN (or the switched 3V3_ISO) is off in ship mode", 0.0, "design rule")]
sh = sum(x for _,x,_ in SHIP)
for n,x,s in SHIP: print(f"  {n:<70s} {x:5.1f} uA [{s}]")
print(f"  ship-mode drain {sh:.1f} uA")
days=183
for sd in (0.03,0.05):
    q_used = sh*days*24/1000.0
    sd_loss = sd*6*CAP_TYP*CAP_CUTOFF
    rem = CAP_MIN*CAP_AGED
    for lab,capfull in (("min cap",CAP_MIN),("typ cap",CAP_TYP)):
        left = 100*(1-(q_used+sd*6*capfull)/capfull)
        print(f"  6 months, self-discharge {sd*100:.0f} %/month, {lab} {capfull:.0f} mAh: ship drain {q_used:.0f} mAh + self-discharge {sd*6*capfull:.0f} mAh -> {left:.0f} % left (REQ-308 >= 50 %)")

hdr("7. Peak load and header limits (REQ-070 to 072, 309)")
def peak(h33, h5, nfc=350.0):
    loads33 = [MCU_RUN_MA, 5.0, 31.0, nfc, IR_PK_MA, 100.0, 10.0, 80.0, 40.0, h33]  # mcu, disp, cc1101 tx, nfc ceiling, IR (R3-F04), sd, led, vib, spk, header
    p = sum(loads33)/1000.0*V33/ETA_33 + (h5+LF_CEIL_MA)/1000.0*5.0/ETA_5V + BL_FULL_MW/1000.0/ETA_BL   # watts at the battery (LF at its ceiling on 5V0)
    return sum(loads33), p
for h33,h5 in ((300,300),(250,250),(200,250),(H33_MAX,H5_MAX),(200,200)):
    i33_pk, p = peak(h33,h5)
    for vb in (3.2, 3.7):
        ibp = p/vb
        print(f"  header limits 3V3 {h33} mA / 5V {h5} mA: 3V3 rail peak {i33_pk:.0f} mA, battery power {p:.2f} W -> {ibp:.2f} A at {vb} V; x1.2 = {ibp*1.2:.2f} A vs PCM OC min {PCM_OC_MIN/1000:.1f} A")
H33, H5 = 200, 250
print(f"  chosen: 3V3 header {H33} mA, 5V header {H5} mA, all-GPIO-pin total <= 100 mA (A; the U585 allows 20 mA per pin and 120 mA in total, DS13086 Table 31 via ADR-0006, which leaves 17 % under the total; the multi-pin fault case is REV-003a R3a-F03, electrical-lead)")
# TPS2553 ILIM resistor, fit I = 25.9 A*kohm / R to the three DS table points
pts=[(20.0,1295.0),(49.9,520.0),(210.0,130.0)]
for r,i in pts: print(f"    TPS2553 DS point R={r} k -> {i} mA; fit 25.9/R = {25900/r:.0f} mA")
for lab,target in (("3V3 header",H33),("5V header",H5)):
    r_need = 25900.0/target
    r_pick = e96(r_need*1000)/1000.0
    ityp = 25900.0/r_pick
    print(f"  {lab}: target {target} mA typ -> R_ILIM {r_need:.1f} k -> E96 {r_pick:.1f} k -> {ityp:.0f} mA typ, <= {ityp*1.087:.0f} mA worst (+8.7 % DS spread)")

hdr("8. Junction temperatures at worst case (flag > 85 C)")
T_AMB = 50.0   # ASSUMPTION: inside the case on a hot day
def tj(p, theta): return T_AMB + p*theta
p_chg = (1-ETA_CHG)*VBUS_MAX*iin_max
for th in (40.0, 60.0, 80.0):
    print(f"  BQ25896 charging at input-limit max: loss {p_chg:.2f} W, theta_JA {th:.0f} C/W (ASSUMPTION, DS value not read) -> Tj {tj(p_chg,th):.0f} C")
# Sustained-load combinations that the firmware rules R1-R3 allow (section 14), at the hardware limiter ceilings (REQ-072 worst trips)
I33_NFC_COMBO = MCU_RUN_MA + 5.0 + 10.0 + 350.0 + H33_MAX            # MCU, display, LEDs, NFC at DS ceiling, header at worst trip; SD, vib, spk refused (R3)
I33_NORF_COMBO = MCU_RUN_MA + 5.0 + 100.0 + 10.0 + 80.0 + 40.0 + H33_MAX + 31.0   # no NFC/IR: SD, vib, spk allowed, CC1101 TX on
I33_ALLON = MCU_RUN_MA + 5.0 + 350.0 + IR_PK_MA + 100.0 + 10.0 + 80.0 + 40.0 + H33_MAX   # what the rules forbid: NFC + IR + SD + vib + spk
for lab,i33c in (("NFC at ceiling + header at worst trip, SD/vib/spk refused (R3)", I33_NFC_COMBO),
                 ("no NFC/IR, SD + vib + spk + header at worst trip + CC1101 TX", I33_NORF_COMBO),
                 ("FORBIDDEN by R1/R3: NFC + IR + SD + vib + spk + header", I33_ALLON)):
    for eta in (0.88, 0.85):
        loss = V33*i33c/1000.0*(1-eta)/eta
        print(f"  TPS63802 {lab}: {i33c:.0f} mA out, eta {eta:.2f}: loss {loss:.2f} W, 81 C/W (DS 8.4) -> Tj {tj(loss,81.0):.0f} C {'FLAG >85' if tj(loss,81.0)>85 else ''}")
for lab,i5 in (("5V header at worst trip alone (R2: LF off while 5V header on)", H5_MAX),
               ("EM4095 at its 250 mA antenna ceiling alone (R2: 5V header off)", LF_CEIL_MA),
               ("FORBIDDEN by R2: header at worst trip + EM4095 ceiling", H5_MAX+LF_CEIL_MA)):
    for eta in (0.90, 0.85):
        loss = i5/1000*5.0*(1-eta)/eta
        print(f"  TPS61023 {lab}: {i5:.0f} mA, eta {eta:.2f}: loss {loss:.2f} W; 142.7 C/W std -> Tj {tj(loss,142.7):.0f} C {'FLAG >85' if tj(loss,142.7)>85 else ''}; 91.4 C/W (EVM) -> Tj {tj(loss,91.4):.0f} C")
print(f"  eFuse TPS259470 at {iin_max:.2f} A (ILIM ceiling), 45 mohm max: {0.045*iin_max**2*1000:.0f} mW; TPS2553 at {H33_MAX:.0f} mA, 135 mohm max: {0.135*(H33_MAX/1000)**2*1000:.0f} mW")

hdr("9. Mode summary used in the budget doc (battery side, 3.7 V)")
tx33 = MCU_RUN_MA + 5.0 + 30.7 + 10.0                       # MCU, display, CC1101 TX +10 dBm, LEDs
tx_w = tx33/1000*V33/ETA_33 + BL_FULL_MW*BL_FRAC/1000/ETA_BL
print(f"  TX peak (Sub-GHz +10 dBm, screen on, no NFC): 3V3 {tx33:.1f} mA -> {tx_w/V_NOM*1000:.0f} mA battery; with margin {tx_w/V_NOM*1000*MARGIN:.0f} mA")
nfc33 = MCU_RUN_MA + 5.0 + 350.0 + 10.0
nfc_w = nfc33/1000*V33/ETA_33 + BL_FULL_MW*BL_FRAC/1000/ETA_BL
print(f"  NFC field-on at DS ceiling 350 mA rms: 3V3 {nfc33:.0f} mA -> {nfc_w/V_NOM*1000:.0f} mA battery; with margin {nfc_w/V_NOM*1000*MARGIN:.0f} mA")
i33_pk,p_pk = peak(H33,H5)
print(f"  worst-case simultaneous (all tools + both headers at limit, backlight full): {p_pk:.2f} W -> {p_pk/3.7*1000:.0f} mA at 3.7 V, {p_pk/3.2*1000:.0f} mA at 3.2 V; x1.2 at 3.2 V = {p_pk/3.2*1200:.0f} mA")
# input-side check for REQ-303 (no charge loss in P2 on a 15 W charger)
pin_max = 4.75*iin_min
print(f"  REQ-303: minimum input power at the ILIM ceiling = 4.75 V x {iin_min:.2f} A = {pin_max:.2f} W; x0.925 = {pin_max*ETA_CHG:.2f} W available vs P2 average {p2_bat*V_NOM/1000:.2f} W and TX peak {tx_w:.2f} W")
print(f"  worst-case simultaneous peak {p_pk:.2f} W exceeds the input ceiling {pin_max*ETA_CHG:.2f} W: the cell supplements (supplement mode); charge pauses only during such peaks")

hdr("10. Peak battery current with the RF arbiter, IR included (REQ-321, R3-F04): worst-case header trips, loaded cut-off voltage")
def corner(h33,h5,rf,eta33=ETA_33,eta5=ETA_5V,etabl=ETA_BL):
    """Watts at the battery. Base: MCU, display, SD write, LEDs, vibration, speaker, 3V3 header, 5V header, backlight 100 %."""
    base = [MCU_RUN_MA, 5.0, 100.0, 10.0, 80.0, 40.0, h33]
    w = sum(base)/1000*V33/eta33 + h5/1000*5.0/eta5 + BL_FULL_MW/1000/etabl
    if rf=="nfc": w += 350.0/1000*V33/eta33
    if rf=="lf":  w += LF_CEIL_MA/1000*5.0/eta5
    if rf=="tx":  w += 31.0/1000*V33/eta33
    if rf=="ir":  w += IR_PK_MA/1000*V33/eta33
    return w
V_LOADED = 3.0     # DS: recommended discharge cut-off. REQ-307 stops at 3.2 V with a 0.2 V sag margin, so the loaded terminal voltage can reach 3.0 V
worst = 0.0
for lab,h33,h5 in (("typical limits 200/250 mA",200,250),("worst-case trips 217/268 mA (REQ-072)",H33_MAX,H5_MAX)):
    for rf in ("nfc","lf","tx","ir","none"):
        w=corner(h33,h5,rf)
        out=f"  [{lab}] RF = {rf:<4s}:"
        for v in (3.2, V_LOADED):
            out += f"  {w/v*1000:5.0f} mA at {v} V, x1.2 = {w/v*1200:5.0f} mA;"
        print(out)
        if h33==H33_MAX: worst=max(worst, w/V_LOADED*1200)
print(f"  ARBITER-VALID WORST CASE (IR in the arbiter group, worst trips, {V_LOADED} V loaded): {worst:.0f} mA with the 20 % margin = {100*worst/PCM_OC_MIN:.1f} % of the PCM's lowest trip ({PCM_OC_MIN:.0f} mA), {100*(1-worst/PCM_OC_MIN):.1f} % headroom")
print("  The same corner with IR OUTSIDE the arbiter (what REV-003 found): IR 150 mA added on top of NFC or the 125 kHz field")
for rf in ("nfc","lf"):
    w=corner(H33_MAX,H5_MAX,rf)+IR_PK_MA/1000*V33/ETA_33
    print(f"     {rf}+IR: {w/3.2*1200:.0f} mA at 3.2 V, {w/V_LOADED*1200:.0f} mA at {V_LOADED} V with margin (PCM min {PCM_OC_MIN:.0f} mA)")
print("  Sensitivity of the arbiter-valid worst case to converter efficiency (loaded 3.0 V, worst trips, NFC):")
for e33,e5,ebl in ((0.88,0.90,0.85),(0.85,0.85,0.85),(0.80,0.80,0.80)):
    w=corner(H33_MAX,H5_MAX,"nfc",e33,e5,ebl)
    print(f"     eta 3V3/5V/backlight {e33}/{e5}/{ebl}: {w/V_LOADED*1200:.0f} mA with margin {'OK' if w/V_LOADED*1200<PCM_OC_MIN else 'OVER'}")
# with rule R3 (SD writes, vibration and speaker refused while the NFC field or IR TX is on) the same corners are smaller
def corner_r3(h33,h5,rf):
    base = [MCU_RUN_MA, 5.0, 10.0, h33]
    w = sum(base)/1000*V33/ETA_33 + h5/1000*5.0/ETA_5V + BL_FULL_MW/1000/ETA_BL
    w += (350.0 if rf=="nfc" else IR_PK_MA)/1000*V33/ETA_33
    return w
for rf in ("nfc","ir"):
    w=corner_r3(H33_MAX,H5_MAX,rf)
    print(f"  with R3 enforced, RF = {rf}: {w/3.2*1200:.0f} mA at 3.2 V, {w/V_LOADED*1200:.0f} mA at {V_LOADED} V with margin = {100*(1-w/V_LOADED*1200/PCM_OC_MIN):.1f} % headroom; at eta 0.80 all three: {corner_r3(H33_MAX,H5_MAX,rf)*0+ ((MCU_RUN_MA+5.0+10.0+H33_MAX+(350.0 if rf=='nfc' else IR_PK_MA))/1000*V33/0.80 + H5_MAX/1000*5.0/0.80 + BL_FULL_MW/1000/0.80)/V_LOADED*1200:.0f} mA")
w_lf = LF_CEIL_MA/1000*5.0/ETA_5V
print(f"  LF field alone at its ceiling ({LF_CEIL_MA:.0f} mA at 5 V): battery {w_lf/3.2*1000:.0f} mA at 3.2 V")
print("  PCM trip has an 8-16 ms delay (DS): a transient shorter than 8 ms does not trip it, but the budget does not rely on that.")
print("  Without the arbiter: every tool can be on at once, see section 7 (over the trip with margin).")

hdr("11. Switching-frequency harmonics against the radio frequencies (rf-plan section 11 request)")
bands=(("315 MHz",315.0),("433.92 MHz",433.92),("868 MHz",868.0),("915 MHz",915.0))
def nearest(fb,fs):
    n=round(fb/fs); return n,(fb-n*fs)*1000.0   # kHz
srcs=(("TPS63802 buck-boost, VIN 3.3 V",1.4),("TPS63802 buck, VIN 4.3 V",1.6),("TPS63802 boost, VIN 2.3 V",2.1),("BQ25896 buck (A: 1.5 MHz)",1.5))
for n,f in srcs:
    print(f"  {n} fsw {f} MHz:")
    for bn,fb in bands:
        k,off=nearest(fb,f); print(f"     {bn}: harmonic {k} at {k*f:.2f} MHz, offset {off:+.0f} kHz")
# fraction of the fsw range 1.3..2.2 MHz where every band keeps >= 300 kHz from a harmonic
ok=0;tot=0
f=1.30
while f<=2.20:
    tot+=1
    if all(abs(nearest(fb,f)[1])>=300 for _,fb in bands): ok+=1
    f+=0.0005
print(f"  fsw swept 1.3..2.2 MHz: {100*ok/tot:.0f} % of values keep all four bands >= 300 kHz from a harmonic; the TPS63802 fsw moves with VIN and load (DS 8.5), so no single fixed value can be chosen")
print("  125 kHz: a PFM burst rate near 125 kHz +/-20 kHz would land in the demodulator band; keep the 3V3 and 5V0 converters in forced PWM (MHz) while the LF field is on.")

hdr("12. TS ADC reading for the discharge limits (REQ-315, R3-F02): BQ25896 reports TS as % of REGN, 21..80 %, 0.47 % per step (DS electrical table)")
ts_f = lambda T,R1_=R1,r25=10000.0,B=3380.0: ntc(T,r25,B)/(R1_+ntc(T,r25,B))
for T in (-10,-6.5,0,25,45,55,58,60,65):
    f=ts_f(T)
    print(f"  {T:6.1f} C: TS = {100*f:5.1f} % of REGN {'(ABOVE the 80 % ADC range: saturated)' if f>0.80 else ''}")
t_sat = trip_temp(R1,None,0.80,10000,3380)
print(f"  The ADC saturates at 80 %: nominal {t_sat:.1f} C. A saturated reading means 'at or below about {t_sat:.1f} C'; the -10 C cold limit cannot be read directly.")
print("  The charger's own comparators (VT1 73.25 % = about 1.7 C) are charge-side only.")
# choose a hot stop threshold in % so that every tolerance corner is at or below 60 C actual
def temp_of_pct(pct, r25, B, R1_):
    return trip_temp(R1_,None,pct,r25,B)
wT=lambda pct: max(temp_of_pct(pct,10000*(1+a_),3380*(1+b_),R1*(1+c_)) for a_ in (-0.01,0.01) for b_ in (-0.01,0.01) for c_ in (-0.001,0.001))
pct=0.2406
while wT(pct)>60.0: pct+=0.0005          # higher percentage = colder, so the stop point moves earlier until every tolerance corner is at or below 60 C
pct_stop=pct+0.0047                       # plus one ADC step (+-1 LSB, 0.47 %)
print(f"  Hot discharge stop threshold: TS <= {100*pct_stop:.1f} % (ADC steps of 0.47 %); worst-case tolerance corner (R25 +-1 %, B +-1 %, RT1 +-0.1 %) trips at {wT(pct_stop):.1f} C, nominal at {temp_of_pct(pct_stop,10000,3380,R1):.1f} C (limit 60 C, DS discharge range -10..+60 C)")
print("  ASSUMPTION: the TS register (REG10) bit layout was in the part of the datasheet extract that was cut off; the 21..80 % / 0.47 % figures are from the electrical table.")

hdr("13. Thermistor sampling cost in Stop 2 (R3-F02)")
print(f"  one conversion every {T_TS_S:.0f} s: MCU awake {T_AWAKE_S*1000:.0f} ms ({I_MCU_RUN*3.3/(0.88*3.7):.2f} mA at the battery) plus the charger's REGN/ADC/TS bias {I_CHG_EXTRA:.1f} mA (ASSUMPTION) for up to {T_CONV_S:.0f} s of conversion (DS max)")
for per in (30.0, 60.0, 120.0, 300.0):
    ua=((I_MCU_RUN*3.3/(0.88*3.7))*T_AWAKE_S + I_CHG_EXTRA*T_CONV_S)/per*1000.0
    print(f"     period {per:4.0f} s: average {ua:5.1f} uA ({'chosen' if per==T_TS_S else 'alternative'})")
print(f"  If the conversion really takes 0.1 s the cost is {((I_MCU_RUN*3.3/(0.88*3.7))*T_AWAKE_S + I_CHG_EXTRA*0.1)/T_TS_S*1000.0:.1f} uA at {T_TS_S:.0f} s (typical conversion time not read)")
sb_no_ts = sb_ua - ts_ua
print(f"  P1 standby without TS sampling {sb_no_ts:.1f} uA, with {sb_ua:.1f} uA (+{ts_ua:.1f} uA, +{100*ts_ua/sb_no_ts:.1f} %); with margin {sb_ua*MARGIN:.1f} uA")
print(f"  While the MCU runs (idle, P2) the charger battery monitor stays on and TS is read about once a second: {I_ADC_RUN_UA/1000:.1f} mA (ASSUMPTION) is included in the idle and P2 quiescent term.")
print("  Coverage of the discharge range: SYS_MIN = 3.0 V keeps the battery monitor active while V(BAT) > 3.0 V (DS); the device stops at 3.2 V and the boot stage refuses to start below 3.3 V without VBUS.")
print("  If SYS_MIN cannot be written or read back: default 3.5 V applies, so the monitor stops at 3.5 V and the device must enter ship mode at 3.7 V (0.2 V above, for sag).")

hdr("14. Sustained-load rules that firmware can enforce (REQ-321, R3-F04): header draw is bounded by the hardware limiters, not by firmware")
print(f"  Hardware ceilings: 3V3 header <= {H33_MAX:.0f} mA, 5V header <= {H5_MAX:.0f} mA (TPS2553 worst trips, REQ-072). Firmware can only switch loads on or off.")
print("  R1: one of {NFC field, 125 kHz field, Sub-GHz TX, IR TX} at a time (the arbiter group now includes IR).")
print("  R2: the 125 kHz field and the 5V header output are never on together (5V0 stays <= 268 mA, under the 300 mA rule).")
print("  R3: while the NFC field or IR TX is on, microSD writes, vibration and the speaker are refused (3V3 stays <= 600 mA).")
print(f"  3V3 rail under R1-R3: NFC combo {I33_NFC_COMBO:.0f} mA, no-RF combo {I33_NORF_COMBO:.0f} mA (limit 600 mA); the combination R1/R3 forbid would be {I33_ALLON:.0f} mA")
print(f"  5V0 rail under R2: header {H5_MAX:.0f} mA or EM4095 {LF_CEIL_MA:.0f} mA, not both (limit 300 mA); the combination R2 forbids would be {H5_MAX+LF_CEIL_MA:.0f} mA")
print(f"  P2 check: battery-side P2 average with margin {p2_m/1000:.3f} A against the {P2_LOAD_A} A used in section 2: {'consistent' if p2_m/1000<=P2_LOAD_A else 'RAISE P2_LOAD_A'}")

# =====================================================================================================
# REV-003a fix round (WP-029 round 2, 2026-12-02): R3a-F01, R3a-F15, R3a-F10
# =====================================================================================================
hdr("15. Isolation switches on the always-on rail (R3a-F01): P1 and P2 by route (U585 base, Orient backlight)")
CONV33 = V33/(ETA_33*V_NOM)               # mA at 3V3 -> mA at the battery
SW_N = 2
CB3Q_ICC = (1000.0, 2000.0)   # uA per part, typ and max: SN74CB3Q3245 Sec 4.5 p5, ICC at VCC = 3.6 V, II/O = 0, switch ON or OFF (DS, opened 2026-12-02)
CB3T_ICC = (40.0, 40.0)       # uA per part: SN74CB3T3245 SCDS136E Sec 5.5 p5, ICC max 40 uA at VCC = 3.6 V, II/O = 0, switch ON or OFF, VI = VCC/GND or 5.5 V; NO typical value is given, so max is used for both
I_OE_UA = V33/10e3*1e6        # OE pull-up 10 kohm (part-selection 8.4, A): current while firmware holds OE low
LS_OFF_UA, LS_ON_UA = 1.0, 100.0   # route 1 load switch (TPS2553 class): off max 1 uA (DS 6.5, as section 5); on-state supply current not read: 100 uA is an ASSUMPTION
ISO_DUTY = 0.20               # route 1: 3V3_ISO and OE low only while the header or slot is used = the P2 header-accessory duty (A); OE low also costs the pull-up in route 0 and 2
CD_UA = 50.0                  # rf-plan M14 / section 7 proposed chip-detect average allowance [A]; not in the base case (layer 1, a mechanical switch, is the 3.3 uA row above)
capt, capw = CAP_TYP*CAP_CUTOFF, CAP_MIN*CAP_AGED*CAP_CUTOFF
def p1_days(extra_ua, cap, cd=0.0):
    sd = SELF_DISCH_PM*cap/(30*24)*1000
    tot = (sb_ua+extra_ua+cd)*MARGIN + sd
    return cap/(tot/1000)/24, tot
ROUTES = [
  ("0  as designed (REV-003a): 2 x CB3Q3245 on 3V3_MAIN, OE high in Stop 2", (SW_N*CB3Q_ICC[0], SW_N*CB3Q_ICC[1])),
  ("0b same, firmware leaves OE low (10 kohm pull-up conducts)",           (SW_N*CB3Q_ICC[0]+I_OE_UA, SW_N*CB3Q_ICC[1]+I_OE_UA)),
  ("1  2 x CB3Q3245 on a switched 3V3_ISO (load switch off in Stop 2)",    (LS_OFF_UA, LS_OFF_UA)),
  ("2  2 x CB3T3245 on 3V3_MAIN, OE high in Stop 2",                       (SW_N*CB3T_ICC[0], SW_N*CB3T_ICC[1])),
  ("2b 2 x CB3T3245 on 3V3_MAIN, OE low with a 100 kohm pull-up (header and DETECT live)", (SW_N*CB3T_ICC[0]+V33/100e3*1e6, SW_N*CB3T_ICC[1]+V33/100e3*1e6)),
  ("-  no isolation switches (O-9b option ii, for reference)",              (0.0, 0.0)),
]
print(f"  base standby before the switches: {sb_ua:.1f} uA (U585 Stop 2 {STOP2_UA} uA; includes TS sampling and the always-on items listed in section 5); x{MARGIN} margin on everything including the switches (same method as REV-003a)")
print(f"  {'route':<92s} {'add uA typ/max':>16s} | P1 days: fresh 950 mAh typ / max | worst 722 mAh typ / max | worst, +50 uA chip-detect typ / max")
for lab,(t,m) in ROUTES:
    f_t,_=p1_days(t,capt); f_m,_=p1_days(m,capt); w_t,_=p1_days(t,capw); w_m,_=p1_days(m,capw); c_t,_=p1_days(t,capw,CD_UA); c_m,_=p1_days(m,capw,CD_UA)
    print(f"  {lab:<92s} {t:7.0f}/{m:<8.0f} | {f_t:6.1f} / {f_m:6.1f} | {w_t:6.1f} / {w_m:6.1f} | {c_t:6.1f} / {c_m:6.1f}")
print("  REQ-305 P1 >= 14 days. 'typ' uses the part's typical ICC where the datasheet gives one (CB3Q: 1 mA); the CB3T and the load switch have no typical value, so typ = max there.")
# ---- P2 ----
def p2_add_ma(route, k):          # battery-side mA, before margin; k = 0 typ, 1 max
    if route=="0":  return (SW_N*CB3Q_ICC[k]/1000 + I_OE_UA/1000*ISO_DUTY)*CONV33
    if route=="1":  return ((SW_N*CB3Q_ICC[k]+I_OE_UA+LS_ON_UA)/1000*ISO_DUTY)*CONV33
    if route=="1f": return ((SW_N*CB3Q_ICC[k]+I_OE_UA+LS_ON_UA)/1000*1.0)*CONV33
    if route=="2":  return (SW_N*CB3T_ICC[1]/1000 + I_OE_UA/1000*ISO_DUTY)*CONV33
    return 0.0
p2_bl_full = p2_bat - ibbl + BL_FULL_MW*1.0*BL_DUTY/ETA_BL/V_NOM
print(f"  P2 base (no switches): {p2_bat:.2f} mA, {p2_m:.2f} mA with margin; worst {capw/p2_m:.2f} h, typical {capt/p2_m:.2f} h; backlight 100 %: {capw/(p2_bl_full*MARGIN):.2f} h")
print(f"  {'route':<66s} {'add mA typ/max':>15s} | P2 worst-cell h typ/max | P2 fresh h typ/max | backlight 100 %, worst-cell h typ/max")
for lab,rt in (("none (option ii)","-"),("0  CB3Q on 3V3_MAIN, always on","0"),("1  CB3Q on 3V3_ISO, on 20 % of the time","1"),("1f CB3Q on 3V3_ISO, on 100 % of the time (sensitivity)","1f"),("2  CB3T on 3V3_MAIN, always on","2")):
    a0,a1=p2_add_ma(rt,0),p2_add_ma(rt,1)
    f=lambda base,a,cap: cap/((base+a)*MARGIN)
    print(f"  {lab:<66s} {a0:6.2f}/{a1:<8.2f} | {f(p2_bat,a0,capw):5.2f} / {f(p2_bat,a1,capw):5.2f}         | {f(p2_bat,a0,capt):5.2f} / {f(p2_bat,a1,capt):5.2f}      | {f(p2_bl_full,a0,capw):5.2f} / {f(p2_bl_full,a1,capw):5.2f}")
print("  REQ-305 P2 >= 8 h. Route 1 on-state = 2 x ICC + OE pull-up (10 kohm, OE low) + load-switch supply current (A 100 uA), at 3V3, times the on-duty.")
print(f"  Route 1 is one more line-44-class gating switch (TPS2553 class, qty 6 on line 21 or one extra line-44 part); route 2 needs the CB3T3245 in a package that fits (no RGY listed in the datasheet's thermal table: SCDS136E Sec 5.4 lists DGS, DBQ, DGV, DW, PW; area check R-27 is electrical-lead's).")
print(f"  CB3T3245 Ioff is 10 uA (SCDS136E Sec 5.5 p5; typ/max column not shown in the extract) against 1 uA for the CB3Q3245: with 5 V on 16 header/slot pins and VCC = 0, up to 16 x 10 uA = {16*10} uA can leak toward the MCU side through the 330 ohm and into the MCU's pin diodes and the unpowered 3V3_MAIN. NOT budgeted (device-off state); the architect and electrical-lead must check it against ADR-0006's off-state test.")

hdr("16. Charge-window comparator supply (R3a-F15, REQ-308)")
I_CMP_BAT = 3.7/470e3*1e6 + 1.0
print(f"  From REGN (chosen): {T_CMP_REGN_UA:.1f} uA while REGN is on. REGN is on only while the charger converts from VBUS or while the battery monitor runs: standby {T_CMP_REGN_UA*T_CONV_S/T_TS_S:.2f} uA average (in section 5), P2/idle {T_CMP_REGN_UA/1000:.3f} mA while the monitor runs, ship mode 0.")
print("  Fail-safe: charging needs REGN, so a comparator without REGN is unneeded; a comparator with REGN down cannot hold charging off, but nothing is charging. Interface rule: CHG_WIN_OK is meaningful only while REGN is up (VBUS good or a conversion running); firmware reads it only then. The comparator output is open-drain so it cannot back-drive the MCU pin (A).")
sh_base = sum(x for _,x,_ in SHIP)
for lab,sh in (("REGN-powered (0 uA in ship mode)", sh_base), (f"BAT-powered alternative (+{I_CMP_BAT:.1f} uA continuous)", sh_base+I_CMP_BAT)):
    q = sh*183*24/1000.0
    out = f"  Ship mode, {lab}: {sh:.1f} uA ->"
    for sd in (0.03,0.05):
        out += f" {100*(1-(q+sd*6*CAP_MIN)/CAP_MIN):.1f} % left at {sd*100:.0f} %/month;"
    print(out+" (REQ-308 >= 50 %, minimum cell 950 mAh)")
print(f"  BAT-powered standby cost: +{I_CMP_BAT:.1f} uA ({100*I_CMP_BAT/sb_ua:.1f} % of the standby total)")

hdr("17. Worst-case charge current with VBUS up to the eFuse OVLO (R3a-F10, REQ-314)")
OVLO_NOM, OVLO_TOL = 6.0, 0.05      # A: OVLO threshold 1.20 V reference (TPS259470A 7.3.3) with an assumed 3 % reference + 2 x 1 % divider tolerance; tolerance not read
OVLO_MAX = OVLO_NOM*(1+OVLO_TOL)
print(f"  Iin_max = {iin_max:.4f} A (R_ILIM 750 ohm -1 %, K 390); eta {ETA_CHG_CEIL} optimistic; battery current = VBUS x Iin_max x eta / V(SYS floor). Cell maximum {I_CHG_MAX/1000:.2f} A.")
print("  Floor 3.5 V is SYS_MIN at power-on defaults (REG03, DS) and after any charger watchdog reset; floor 3.0 V is SYS_MIN as set by firmware (T1), where ICHG <= 960 mA bounds the current.")
print(f"  {'VBUS':>8s} {'at 3.5 V floor':>16s} {'at 3.0 V floor':>16s}")
for vb in (5.25, 5.5, 6.0, OVLO_MAX):
    a,b = vb*iin_max*ETA_CHG_CEIL/3.5, vb*iin_max*ETA_CHG_CEIL/3.0
    print(f"  {vb:6.2f} V {a:9.3f} A {100*a/(I_CHG_MAX/1000):4.0f} % {b:9.3f} A {100*b/(I_CHG_MAX/1000):4.0f} %")
v_lim = I_CHG_MAX/1000*3.0/(iin_max*ETA_CHG_CEIL)
print(f"  Largest VBUS that keeps the 3.0 V-floor case at 100 % of the cell maximum: {v_lim:.2f} V; an OVLO nominal of {v_lim/(1+OVLO_TOL):.2f} V (max {v_lim/(1+OVLO_TOL)*(1+OVLO_TOL):.2f} V) would hold it in hardware; its minimum {v_lim/(1+OVLO_TOL)*(1-OVLO_TOL):.2f} V is still {100*((v_lim/(1+OVLO_TOL)*(1-OVLO_TOL))/5.25-1):.1f} % above a 5.25 V source.")
print(f"  ICHG cap 960 mA is {100*(1-0.96):.1f} % under the 1.0 A maximum: it holds only if the charger's ICHG accuracy is within +4.2 % (accuracy not read: A).")
p_chg_ov = (1-ETA_CHG)*OVLO_MAX*iin_max
for th in (40.0, 60.0, 80.0):
    print(f"  BQ25896 at VBUS {OVLO_MAX:.2f} V: loss {p_chg_ov:.2f} W, theta_JA {th:.0f} C/W (A) -> Tj {tj(p_chg_ov,th):.0f} C")
