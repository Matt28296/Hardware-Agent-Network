#!/usr/bin/env python3
"""WP-005 T1 power budget and protection arithmetic (power-engineer).

Run: python3 -I tools/power_budget.py
Every input is tagged DS (datasheet value, cited in docs/hardware/power-budget.md)
or ASSUMPTION. Change an ASSUMPTION here and re-run; the docs quote this output.
"""
import math, itertools

# ---------------- cell (Varta LPP 523450 S PCM W, 56457 201 016; farnell 2026384) -------------
CAP_MIN, CAP_TYP = 1320.0, 1400.0          # mAh, DS
CAP_AGED = 0.80                            # DS: >=80 % after 500 cycles
CAP_CUTOFF = 0.95                          # ASSUMPTION: usable fraction to 3.0 V at low rate
V_NOM = 3.7                                # DS
I_CHG_MAX = 1980.0                         # mA, DS max continuous charge
PCM_OC_MIN = 2000.0                        # mA, DS overcurrent detect lower bound
SELF_DISCH_PM = 0.03                       # ASSUMPTION 3 %/month (cell datasheet gives none)
MARGIN = 1.20                              # charter: at least 20 % current margin

def hdr(t): print("\n## " + t)

# ---------------- 1. charge-current ceiling set by ILIM resistor (BQ25896) --------------------
hdr("1. Input-current ceiling and charge-current ceiling (BQ25896, K_ILIM 320..390, typ 355 A*ohm, DS 8.5)")
R_ILIM = 402.0
for tol in (0.01,):
    iin_min = 320.0/(R_ILIM*(1+tol)); iin_typ = 355.0/R_ILIM; iin_max = 390.0/(R_ILIM*(1-tol))
print(f"R_ILIM={R_ILIM:.0f} ohm: Iin min/typ/max = {iin_min:.3f}/{iin_typ:.3f}/{iin_max:.3f} A")
ETA_CHG = 0.925                            # DS Section 1 (92.5 % at 2 A charge); ASSUMPTION it holds at 1 A
VBUS_MAX = 5.25                            # USB 5 V +5 % (ASSUMPTION)
for vbat in (3.0, 3.3, 3.7, 4.2):
    ib = VBUS_MAX*iin_max*ETA_CHG/vbat
    print(f"  worst-case battery current if system load = 0, Vbat={vbat:.1f} V: {ib:.2f} A  (cell max {I_CHG_MAX/1000:.2f} A, margin {100*(1-ib/(I_CHG_MAX/1000)):.0f} %)")
print("  BQ25896 ICHG power-on default (REG04) = 2048 mA > cell max 1980 mA (DS Table 10): the ILIM ceiling is what keeps it legal.")
for k,kk in (("min",320.0),("max",390.0)):
    pass
# minimum charge current in CC phase (low K, low VBUS, high Vbat, system load 0)
ib_cc_min = 4.75*(320.0/(R_ILIM*1.01))*ETA_CHG/3.9
print(f"  minimum CC-phase battery current (VBUS 4.75 V, K 320, Vbat 3.9 V, no load): {ib_cc_min:.2f} A")

# ---------------- 2. charge time (REQ-304) ---------------------------------------------------
hdr("2. Charge time, full charge from 15 W charger (model; ASSUMPTION CC ends at 75 % of capacity)")
def charge_time(cap, icc_a, iterm_a=0.07, cc_frac=0.75):
    t_cc = cap*cc_frac/1000/icc_a
    q_cv = cap*(1-cc_frac)/1000
    tau = q_cv/(icc_a-iterm_a)
    t_cv = tau*math.log(icc_a/iterm_a)
    return t_cc, t_cv
for label, cap, icc in (("typ cell, no load, Icc=0.97 A", CAP_TYP, 0.97),
                        ("min cell, no load, Icc=0.97 A", CAP_MIN, 0.97),
                        ("typ cell, P2 running (-0.12 A), Icc=0.85 A", CAP_TYP, 0.85),
                        ("aged cell (80 %) worst, Icc=0.80 A", CAP_TYP*CAP_AGED, 0.80)):
    a,b = charge_time(cap, icc)
    print(f"  {label}: CC {a:.2f} h + CV {b:.2f} h = {a+b:.2f} h   (REQ-304 target <= 3 h)")
print("  Safety timer default 12 h (DS Table 13); firmware should set 6 h.")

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
 ("MCU STM32WB55 run 64 MHz (107 uA/MHz x 64)", 107e-3*64, 1.00, "DS Table 8 (derived)"),
 ("MCU BLE RX 4.5 mA, 5 % duty",                4.5,        0.05, "DS features list"),
 ("MCU BLE TX 0 dBm 5.2 mA, 1 % duty",          5.2,        0.01, "DS features list"),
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
BL_FULL_MW, BL_FRAC, BL_DUTY = 150.0, 0.60, 0.50      # ASSUMPTION
# battery-side quiescent (uA): BQ25896 60 max, TPS63802 11, MAX17048 40 max (active), misc 20 (ASSUMPTION)
Q_P2_UA = 60+11+40+20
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
print(f"  quiescent (BQ25896 60 + TPS63802 11 + MAX17048 40 + misc 20 uA) -> battery {Q_P2_UA/1000:.3f} mA")
p2_bat = ib33+ibbl+iq
p2_m = p2_bat*MARGIN
print(f"  P2 average battery current {p2_bat:.1f} mA; with 20 % margin {p2_m:.1f} mA")
for lab,cap in (("fresh typical (1400 mAh x 0.95)",CAP_TYP*CAP_CUTOFF),
                ("worst: min cap 1320 x 0.80 aged x 0.95",CAP_MIN*CAP_AGED*CAP_CUTOFF)):
    print(f"  P2 run time, {lab}: {cap/p2_m:.1f} h (REQ-305 >= 8 h)")
# sensitivity: backlight and NFC assumptions
for lab,blf,nfc in (("backlight 100 %, NFC 100 mA",1.0,100.0),("backlight 60 %, NFC 200 mA",0.6,200.0),("backlight 100 %, NFC 200 mA",1.0,200.0)):
    i33s = i33 + (nfc-100.0)*0.10
    ib = i33s*V33/(ETA_33*V_NOM) + BL_FULL_MW*blf*BL_DUTY/ETA_BL/V_NOM + iq
    cap = CAP_MIN*CAP_AGED*CAP_CUTOFF
    print(f"  sensitivity {lab}: {ib*MARGIN:.0f} mA (margin incl.) -> worst-case run time {cap/(ib*MARGIN):.1f} h")

hdr("5. Other modes (battery side)")
# idle: display on 100 %, UI at 64 MHz, no RF
idle33 = 107e-3*64 + 5.0 + 0.3 + 1.7*0.0 + 0.3
idle_bat = idle33*V33/(ETA_33*V_NOM) + BL_FULL_MW*BL_FRAC/ETA_BL/V_NOM + Q_P2_UA/1000.0
print(f"  idle (screen on 100 %, MCU 64 MHz, no RF, SD idle): {idle_bat:.1f} mA; with margin {idle_bat*MARGIN:.1f} mA")
# sleep / P1 standby (uA)
SB = [("STM32WB55 Stop2 + RTC (1.85/2.1 uA at 1.8 V; x2 for 3.3 V ASSUMPTION)", 4.2, "DS Table 8 + ASSUMPTION"),
      ("CC1101 SLEEP (max 1 uA)", 1.0, "DS Table 4"),
      ("ST25R3916 power-down (0.6 uA at 5 V)", 1.0, "DS (rounded up)"),
      ("MAX17048 hibernate (max 5 uA)", 5.0, "DS p.2"),
      ("BQ25896 battery-only High-Z, BATFET on (max)", 60.0, "DS 8.5"),
      ("TPS63802 Iq (typ 11 uA, x2 margin)", 22.0, "DS 8.5 x2"),
      ("TPS61023 shutdown (max 0.2 uA)", 0.2, "DS 6.5"),
      ("TPS2553 x2 off (max 1 uA each)", 2.0, "DS 6.5"),
      ("Display module, sleep (logic leakage)", 10.0, "ASSUMPTION"),
      ("microSD switched off, IR RX gated", 1.0, "ASSUMPTION"),
      ("Pull-ups, divider leakage, misc", 10.0, "ASSUMPTION")]
sb_ua = sum(x for _,x,_ in SB)
for n,x,s in SB: print(f"  {n:<70s} {x:6.1f} uA [{s}]")
print(f"  P1 standby total (3V3 loads taken at battery side, conservative) {sb_ua:.1f} uA; with 20 % margin {sb_ua*MARGIN:.1f} uA")
for lab,cap in (("fresh typ",CAP_TYP*CAP_CUTOFF),("worst",CAP_MIN*CAP_AGED*CAP_CUTOFF)):
    sd_ua = SELF_DISCH_PM*cap/(30*24)*1000          # self-discharge as an equivalent current
    tot = sb_ua*MARGIN + sd_ua
    days = cap/(tot/1000)/24
    print(f"  P1 days, {lab}: cell {cap:.0f} mAh, self-discharge equiv {sd_ua:.0f} uA, total {tot:.0f} uA -> {days:.0f} days (REQ-305 >= 14 d)")
# BLE advertising variant
for lab,cap in (("worst",CAP_MIN*CAP_AGED*CAP_CUTOFF),):
    tot = (sb_ua+25.0)*MARGIN + SELF_DISCH_PM*cap/(30*24)*1000
    print(f"  P1 with BLE advertising (+25 uA avg, ASSUMPTION): {cap/(tot/1000)/24:.0f} days ({lab})")

hdr("6. Ship mode / hard off and 6-month retention (REQ-308)")
SHIP = [("BQ25896 battery-only, High-Z, BATFET disabled (max)", 23.0, "DS 8.5"),
        ("MAX17048 hibernate (max); sleep 2 uA max if MCU sleeps it first", 5.0, "DS p.2"),
        ("Cell PCM quiescent", 6.0, "ASSUMPTION (not in Varta extract)"),
        ("RTC backup LDO + STM32 VBAT/LSE (REQ-311 option)", 1.5, "ASSUMPTION"),
        ("Reverse-battery P-FET and divider leakage", 1.0, "ASSUMPTION")]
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
    loads33 = [107e-3*64, 5.0, 31.0, nfc, 100.0, 10.0, 80.0, 40.0, h33]  # mcu, disp, cc1101 tx, nfc ceiling, sd, led, vib, spk, header
    p = sum(loads33)/1000.0*V33/ETA_33 + (h5+LF_CEIL_MA)/1000.0*5.0/ETA_5V + BL_FULL_MW/1000.0/ETA_BL   # watts at the battery (LF at its ceiling on 5V0)
    return sum(loads33), p
for h33,h5 in ((300,300),(250,250),(200,250),(200,200)):
    i33_pk, p = peak(h33,h5)
    for vb in (3.2, 3.7):
        ibp = p/vb
        print(f"  header limits 3V3 {h33} mA / 5V {h5} mA: 3V3 rail peak {i33_pk:.0f} mA, battery power {p:.2f} W -> {ibp:.2f} A at {vb} V; x1.2 = {ibp*1.2:.2f} A vs PCM OC min {PCM_OC_MIN/1000:.1f} A")
H33, H5 = 200, 250
print(f"  chosen: 3V3 header {H33} mA, 5V header {H5} mA, all-GPIO-pin total <= 100 mA (ASSUMPTION; STM32WB55 Table 21 not opened)")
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
# TPS63802 at 3V3 peak (datasheet RthetaJA 81 C/W)
i33_pk,_ = peak(H33,H5)
p_out = V33*i33_pk/1000.0
for eta in (0.88, 0.80):
    loss = p_out*(1-eta)/eta
    print(f"  TPS63802 at {i33_pk:.0f} mA out, eta {eta:.2f}: loss {loss:.2f} W, theta_JA 81 C/W (DS 8.4) -> Tj {tj(loss,81.0):.0f} C")
L5 = H5 + LF_CEIL_MA          # header at its limit plus EM4095 at its ceiling, both on 5V0
for eta in (0.90, 0.85):
    p5 = L5/1000*5.0
    loss = p5*(1-eta)/eta
    print(f"  TPS61023 at {L5:.0f} mA, 5 V (header {H5} + LF ceiling {LF_CEIL_MA:.0f}), eta {eta:.2f}: loss {loss:.2f} W; theta_JA 142.7 C/W std -> Tj {tj(loss,142.7):.0f} C; 91.4 C/W (TI EVM) -> Tj {tj(loss,91.4):.0f} C")
for eta in (0.90, 0.85):
    p5 = (H5+0.0)/1000*5.0; loss=p5*(1-eta)/eta
    print(f"  TPS61023 header alone {H5} mA, eta {eta:.2f}: loss {loss:.2f} W -> Tj {tj(loss,142.7):.0f} C (142.7 C/W)")
for eta in (0.90,):
    p5 = (LF_I_MA)/1000*5.0; loss=p5*(1-eta)/eta
    print(f"  TPS61023 LF field typical {LF_I_MA:.0f} mA: loss {loss:.2f} W -> Tj {tj(loss,142.7):.0f} C (142.7 C/W)")
print(f"  eFuse TPS259470 at 1.0 A, 45 mohm max: {0.045*1.0**2*1000:.0f} mW; TPS2553 at {H33} mA, 135 mohm max: {0.135*(H33/1000*1.087)**2*1000:.0f} mW")

hdr("9. Mode summary used in the budget doc (battery side, 3.7 V)")
tx33 = 107e-3*64 + 5.0 + 30.7 + 10.0                       # MCU, display, CC1101 TX +10 dBm, LEDs
tx_w = tx33/1000*V33/ETA_33 + BL_FULL_MW*BL_FRAC/1000/ETA_BL
print(f"  TX peak (Sub-GHz +10 dBm, screen on, no NFC): 3V3 {tx33:.1f} mA -> {tx_w/V_NOM*1000:.0f} mA battery; with margin {tx_w/V_NOM*1000*MARGIN:.0f} mA")
nfc33 = 107e-3*64 + 5.0 + 350.0 + 10.0
nfc_w = nfc33/1000*V33/ETA_33 + BL_FULL_MW*BL_FRAC/1000/ETA_BL
print(f"  NFC field-on at DS ceiling 350 mA rms: 3V3 {nfc33:.0f} mA -> {nfc_w/V_NOM*1000:.0f} mA battery; with margin {nfc_w/V_NOM*1000*MARGIN:.0f} mA")
i33_pk,p_pk = peak(H33,H5)
print(f"  worst-case simultaneous (all tools + both headers at limit, backlight full): {p_pk:.2f} W -> {p_pk/3.7*1000:.0f} mA at 3.7 V, {p_pk/3.2*1000:.0f} mA at 3.2 V; x1.2 at 3.2 V = {p_pk/3.2*1200:.0f} mA")
# input-side check for REQ-303 (no charge loss in P2 on a 15 W charger)
pin_max = 4.75*iin_min
print(f"  REQ-303: minimum input power at the ILIM ceiling = 4.75 V x {iin_min:.2f} A = {pin_max:.2f} W; x0.925 = {pin_max*ETA_CHG:.2f} W available vs P2 average {p2_bat*V_NOM/1000:.2f} W and TX peak {tx_w:.2f} W")
print(f"  worst-case simultaneous peak {p_pk:.2f} W exceeds the input ceiling {pin_max*ETA_CHG:.2f} W: the cell supplements (supplement mode); charge pauses only during such peaks")

hdr("10. Corner with the RF arbiter (rf-plan D-RF7: one of NFC field, 125 kHz field, Sub-GHz TX at a time)")
def corner(h33,h5,rf):
    base = [107e-3*64, 5.0, 100.0, 10.0, 80.0, 40.0, h33]
    w = sum(base)/1000*V33/ETA_33 + h5/1000*5.0/ETA_5V + BL_FULL_MW/1000/ETA_BL
    if rf=="nfc": w += 350.0/1000*V33/ETA_33
    if rf=="lf":  w += LF_CEIL_MA/1000*5.0/ETA_5V
    if rf=="tx":  w += 31.0/1000*V33/ETA_33
    return w
for rf in ("nfc","lf","tx"):
    w=corner(H33,H5,rf)
    print(f"  arbiter-valid corner, RF = {rf}: {w:.2f} W -> {w/3.2*1000:.0f} mA at 3.2 V, x1.2 = {w/3.2*1200:.0f} mA (PCM OC min 2000 mA)")
print(f"  LF field alone at its ceiling ({LF_CEIL_MA:.0f} mA at 5 V): battery {LF_CEIL_MA*5.0/ETA_5V/3.2:.0f} mA at 3.2 V")
print("  Without the arbiter every tool can be on at once: see section 7 (raw value is under 2 A, with margin it is not).")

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
