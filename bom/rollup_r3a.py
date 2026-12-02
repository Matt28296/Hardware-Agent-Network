"""REV-003a fix round (R3a-F01, R3a-F09): standby, active-time and BOM roll-up. Run: python3 -I bom/rollup_r3a.py
Reads bom/t1-should-cost.csv (CRLF). Every ASSUMPTION is tagged A in the comments."""
import csv, io, os
HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.reader(open(os.path.join(HERE, 't1-should-cost.csv'), newline='', encoding='utf-8')))
H = rows[0]; R = [dict(zip(H, r)) for r in rows[1:]]

# ---------- 1. BOM roll-up as the file stands now ----------
def roll(R):
    one = sum(float(d['line_total_cad_one_off']) for d in R)
    unit = sum(float(d['line_total_cad_per_unit_5_build']) for d in R)
    ver = sum(float(d['line_total_cad_per_unit_5_build']) for d in R if d['status'] == 'VERIFIED')
    two = sum(float(d['line_total_cad_per_unit_5_build']) for d in R if d['sources_verified'] == '2')
    return one, unit, ver, two
one, unit, ver, two = roll(R)
print('## BOM now (%d lines): one-off %.2f, per unit %.2f, verified %.2f (%.1f%%), two-source %.2f (%.1f%%), not verified %.2f'
      % (len(R), one, unit, ver, 100*ver/unit, two, 100*two/unit, unit-ver))

# ---------- 2. P1 and P2: NOT computed here ----------
# P1 standby and P2 active figures are quoted from docs/hardware/power-budget.md section 10
# (tools/power_budget.py section 15, power-engineer; controlling: margin x1.2, base standby 151.1 uA, base P2 65.4 mA,
# worst cell 722 mAh, fresh 950 mAh). An earlier cross-check in this file used a different base (140.2 uA) and was removed.
print('\n## P1 and P2: see docs/hardware/power-budget.md section 10 (controlling); not computed in this file')
V = 3.3
esd_ua = 15*0.010   # TPD4E05U06 leakage, 15 channels, 10 nA max each (datasheet Sec 5.4 p7)
seated_ua = 2*V/2.2 # slot-detect P-FET sense with a chip seated, 2 x 2.2 Mohm at 3.3 V
print('ESD leakage %.2f uA, slot-detect sense with a chip seated %.1f uA (0 with no chip)' % (esd_ua, seated_ua))

# ---------- 3. edge speed through the switch (ASSUMPTION: 8 pF MCU pin and trace) ----------
print('\n## header edge time, 330 ohm series + ron, C = Cio(on) + 0.5 pF ESD + 8 pF (A)')
for name, ron, cio in (('CB3Q typ', 4, 9), ('CB3Q max', 9, 11), ('CB3T typ, VI/O high', 5, 5), ('CB3T worst, VI/O = GND', 8.5, 13)):
    tau = (330+ron)*(cio+0.5+8)*1e-12
    print('%-24s tau %.1f ns, 10-90%% %.1f ns, f3dB %.0f MHz' % (name, tau*1e9, 2.2*tau*1e9, 1/(2*3.14159*tau)/1e6))
print('10 MHz SPI half period 50 ns; 400 kHz I2C allows 300 ns rise')

# ---------- 4. scenarios on the BOM ----------
# Base = the CSV as it stands, minus line 23 (cell) and line 53 (3V3_ISO load switch + slot sense), so nothing is counted twice.
L = {d['line']: d for d in R}
def cu(n): return float(L[n]['line_total_cad_per_unit_5_build'])
def co(n): return float(L[n]['line_total_cad_one_off'])
l53 = ('53' in L)
base_u = unit - cu('23') - (cu('53') if l53 else 0)
base_o = one - co('23') - (co('53') if l53 else 0)
print('\n## BOM base without line 23 and line 53: per unit %.2f, one-off %.2f (CSV has %d lines, line 23 now %.2f / %.2f, line 53 %s)'
      % (base_u, base_o, len(R), cu('23'), co('23'), 'present' if l53 else 'absent'))
FX = 1.4265          # AS-04, Bank of Canada 2026-12-01 (requirements S3), US$ to CAD
us = {1: 30.927, 5: 27.189, 10: 24.254}   # il.farnell.com page, US$ ex VAT
cad = {k: round(v*FX, 2) for k, v in us.items()}
assert (cu('23'), co('23')) == (cad[5], cad[1]), 'CSV line 23 differs from the il.farnell conversion'
print('Varta 56457 201 016 at il.farnell.com: US$ %s x %.4f = CAD %s' % (us, FX, cad))
print('CPC GBP 12.50 (1) / 12.15 (3+) at ASSUMPTION 1.80-1.90 = CAD %.2f-%.2f (1), %.2f-%.2f (3+)' % (12.5*1.8, 12.5*1.9, 12.15*1.8, 12.15*1.9))
CB3Q = {'one': 2*1.87, 'unit': 2*1.349}; CB3T = {'one': 2*3.13, 'unit': 2*2.31}
R1 = (0.40, 0.60)    # line 53: rail switch 0.45/0.30 + P-FET and diode 0.15/0.10 (unit, one-off): see CSV
R2 = (0.10, 0.15)    # route 2: slot-detect P-FET sense only
TYPE = (0.88, 4.38)  # one JLCPCB extended part type, per unit at 5 and per run
def show(name, cell, extra_u, extra_o, swap_u=0.0, swap_o=0.0):
    u = base_u + cell[0] + extra_u + swap_u; o = base_o + cell[1] + extra_o + swap_o
    print('%-62s per unit %.2f, one-off %.2f, vs 264: %+.2f' % (name, u, o, u-264)); return u, o
old = (16.26, 16.26)
new = (cad[5], cad[1])
print('\n## scenarios (all from the same base)')
show('BEFORE REV-003a (cell 16.26, no line 53)', old, 0, 0)
show('Route 1 (recommended), cell via il.farnell (= CSV now)', new, R1[0], R1[1])
show('Route 1 + one more extended type', new, R1[0]+TYPE[0], R1[1]+TYPE[1])
show('Route 2 (CB3T PWR in place of CB3Q) + P-FET sense, il.farnell', new, R2[0], R2[1], CB3T['unit']-CB3Q['unit'], CB3T['one']-CB3Q['one'])
for fx in (1.80, 1.90):
    show('Route 1, cell at CPC GBP 12.15/12.50 x %.2f (A)' % fx, (round(12.15*fx, 2), round(12.5*fx, 2)), R1[0], R1[1])
for fx in (1.80, 1.90):
    show('Route 2, cell at CPC GBP 12.15/12.50 x %.2f (A)' % fx, (round(12.15*fx, 2), round(12.5*fx, 2)), R2[0], R2[1], CB3T['unit']-CB3Q['unit'], CB3T['one']-CB3Q['one'])
show('Option (ii), no isolation switches, il.farnell', new, -CB3Q['unit']-TYPE[0], -CB3Q['one']-TYPE[1])
print('\nswitch parts: CB3Q 2 x = %.2f one-off, %.2f unit; CB3T 2 x = %.2f one-off, %.2f unit' % (CB3Q['one'], CB3Q['unit'], CB3T['one'], CB3T['unit']))
print('area, body only: CB3Q RGY 2 x 4.5 x 3.5 = %.1f mm2; CB3T PW 2 x 6.5 x 6.4 = %.1f; DGV 2 x 5.0 x 6.4 = %.1f; DGS 2 x 5.1 x 4.9 = %.1f' % (2*4.5*3.5, 2*6.5*6.4, 2*5*6.4, 2*5.1*4.9))
print('FT limit Min(VDD+4.0, 6.0) reaches 5.0 V at VDD = 1.0 V; 5.5 V at 1.5 V')
print('pins: used 104 + HDR_ISO_EN = 105 of 113; spare 8')
