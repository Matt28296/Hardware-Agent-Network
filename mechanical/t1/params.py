"""T1 enclosure parameters (WP-010). All lengths in mm.

Frames
  device frame : x right, y up (top end = antenna end), z from the BACK face (z = 0) to the FRONT face (z = T).
                 x and y are centred on the body.
  board frame  : x_b, y_b measured from the lower-left corner of the PCB seen from the front (component side).
                 x = x_b - BOARD_W/2, y = y_b - BOARD_L/2.
Everything marked ASSUMPTION is not backed by a datasheet opened in WP-010 (see docs/mechanical/t1-enclosure.md).
"""
import math

# ---------------------------------------------------------------- outside size (REQ-351: 110 x 50 x 28, Should)
W_OUT, L_OUT = 50.0, 110.0          # overall, bumper band included
BAND_PROUD = 0.4                    # band stands this far off the shell on every side
W_SH, L_SH = W_OUT - 2 * BAND_PROUD, L_OUT - 2 * BAND_PROUD   # shell outside 49.2 x 109.2
CH = dict(bl=5.0, br=5.0, tr=12.0, tl=5.0)  # outer corner chamfers (concept: "hard line" corners; tr carries the IR window)
WALL = 1.6                          # side and end wall (FDM rule: >= 1.2)
CLR_PCB = 0.5                       # gap PCB edge to inside wall
BOARD_W, BOARD_L = W_SH - 2 * (WALL + CLR_PCB), L_SH - 2 * (WALL + CLR_PCB)   # 45.0 x 105.0

# ---------------------------------------------------------------- Z stack, back to front
T_BACK = 1.6                        # back wall
# battery column
FOAM_T = 1.6                        # foam pad under the cell
CELL_T = 5.3                        # Varta 56457 201 016 thickness: ASSUMPTION (sibling 56457 201 012 is 5.3 max; worst case 7.5, see doc)
SWELL = max(0.6, 0.10 * CELL_T)     # REQ-354: >= 10 % of cell thickness
BAT_PCB_CLR = 0.5                   # swollen cell to nearest component
BAT_COMP_H = 1.2                    # component height limit on the PCB underside over the battery
Z_BAT_TOP_SWOLLEN = T_BACK + FOAM_T + CELL_T + SWELL
Z_PCB_BOT_BAT = Z_BAT_TOP_SWOLLEN + BAT_PCB_CLR + BAT_COMP_H
# chip slot and coil column
CHIP_T, CHIP_PLAY = 2.6, 0.6        # chip thickness ASSUMPTION (concept), vertical play
SLOT_H = CHIP_T + CHIP_PLAY         # 3.2
Z_SLOT_TOP = T_BACK + SLOT_H        # 4.8, underside of the carrier plate
PLATE_T = 1.2
Z_PLATE_TOP = Z_SLOT_TOP + PLATE_T  # 6.0
FLEX_T = 0.2                        # NFC antenna flex (WP-015: 30 x 30): ASSUMPTION thickness
LF_T = 4.0                          # wound 125 kHz coil, rf-plan section 5: "3 to 4 mm thick"
FERR_T = 0.3                        # rf-plan 4.2: 0.3 mm sheet
Z_FERR_TOP = Z_PLATE_TOP + FLEX_T + LF_T + FERR_T
Z_PCB_BOT_COIL = Z_FERR_TOP + 0.3
# board
PCB_T = 1.6
Z_PCB_BOT = max(Z_PCB_BOT_BAT, Z_PCB_BOT_COIL)
Z_PCB_TOP = Z_PCB_BOT + PCB_T
Z_S = Z_PCB_TOP                     # shell split plane = top face of the PCB
SEAM_GAP = 0.6                      # TPU flange of the band is clamped in this gap
Z_BACK_TOP = Z_S - SEAM_GAP / 2
Z_FRONT_BOT = Z_S + SEAM_GAP / 2
TONGUE = dict(d0=0.9, h=1.0, recess=1.2)   # back-shell tongue sits in the inner half of the front wall
# display column (front)
DISP_COMP_H = 5.4                   # component height limit on the PCB top side under the display (clears the 5.08 mm 2 x 9 header, WP-009 left edge)
DISP_W, DISP_H, DISP_T = 35.8, 52.1, 2.65   # Orient AFR240320A0-2.0INTM datasheet p4 1.2 and p6 (tolerances +-0.2, thickness +-0.3)
Z_DISP_BOT = Z_PCB_TOP + DISP_COMP_H
Z_DISP_TOP = Z_DISP_BOT + DISP_T
LENS_GAP = 0.4                      # air plus 0.5 mm foam frame compressed
LENS_T, LENS_W, LENS_H = 1.0, 40.0, 48.4         # shortened at the bottom so the D-pad dish clears it
LENS_CY_B = 58.8
LENS_CH = dict(bl=3.0, br=3.0, tr=8.0, tl=3.0)
LENS_CLR = 0.15                     # each side of the lens in its pocket
LIP = 1.2                           # front wall over the lens (the visible bezel)
LENS_OVERLAP = 1.2
Z_LENS_BOT = Z_DISP_TOP + LENS_GAP
Z_LENS_TOP = Z_LENS_BOT + LENS_T
Z_LENS_POCKET_TOP = Z_LENS_TOP + 0.1
T = Z_LENS_POCKET_TOP + LIP         # front face
FRONT_WALL = 1.6
Z_FW_IN = T - FRONT_WALL            # underside of the front wall away from the lens
EDGE_CH = 0.8                       # chamfer on the outside edge of the front and back faces (also kills elephant foot)

# ---------------------------------------------------------------- board frame placements
# Layout follows design/t1/industrial-design.md (WP-009, section 4.2 and 8) mapped onto the 45 x 105 board: y_b = 107.5 - y_from_top, x_b = x_from_left - 2.5.
def bx(x_b): return x_b - BOARD_W / 2
def by(y_b): return y_b - BOARD_L / 2

DISP_CX_B, DISP_Y0_B = BOARD_W / 2, 30.4        # display lower edge; top edge 82.5 leaves 10 mm to the antenna zone (WP-009: zone measured from the body edge)
ZONE_A = dict(x0=10.0, x1=45.0, y0=92.5, y1=105.0)   # Sub-GHz antenna keep-out: 35 x 15 from the body edge = 12.5 mm of PCB (rf-plan 3.3, WP-009 4.2)
ZONE_B = dict(x0=6.5, x1=40.5, y0=56.7, y1=90.7)     # ferrite 34 x 34, rf-plan 4.2 (behind the upper display)
ZONE_B_CX, ZONE_B_CY = 23.5, 73.7
BAY = dict(x0=BOARD_W / 2 - 18.25, x1=BOARD_W / 2 + 18.25, y0=1.0, y1=55.0)   # 36.5 x 54 (power-architecture 9)
CELL_W, CELL_L = 34.5, 52.0                      # Varta page: width 34.5, depth 52
HOLES_B = [(1.8, 8.0), (1.8, 58.0), (1.8, 95.5), (43.2, 40.0)]   # M2, FIXED
HOLE_D, BOSS_R_BACK, BOSS_R_FRONT = 2.2, 2.5, 2.5
INSERT_D, INSERT_L = 3.0, 4.0                    # M2 heat-set insert, hole in PETG; ASSUMPTION verify on coupon
SCREW_HEAD_D, SCREW_HEAD_H = 4.0, 1.6            # M2 pan head ASSUMPTION (ISO 14583 class)
SCREW_LEN = 14.0

# chip (WP-009: 41 x 28 x 2.6, 28 x 28 head over the coil, 13 x 26 grip tab) and slot on the right wall
CHIP_W, CHIP_D = 28.0, 28.0                      # head
HANDLE_W, HANDLE_L = 26.0, 13.0
SLOT_YC = by(ZONE_B_CY)
SLOT_HALF = CHIP_W / 2 + 0.4                     # 14.4
CHIP_XC = bx(ZONE_B_CX)                          # +1.0 head and coil centre
CHIP_X0 = CHIP_XC - CHIP_D / 2                   # leading edge -13.0 (WP-009: stop at x = 12 from the left edge)
STOP_T = 1.2
FLEX_W = 30.0
LF_OD = 28.5                                     # ASSUMPTION
RING_ID, RING_OD = 29.0, 31.4
FERRITE = 34.0
TAP_GROOVE = dict(side=32.0, w=0.4, depth=0.4)   # back-face tap mark (WP-009 6.2)

# connectors and openings (positions from WP-009 section 8; part dimensions ASSUMPTION)
USBC = dict(xb=22.5, w=8.94, d=7.3, h=3.26, open_w=9.6, overhang=1.2)       # bottom end
SD = dict(xb=11.5, open_w=12.6, open_h=2.3)                                 # bottom end
HDR = dict(yb=40.05, rows=2, pins=9, pitch=2.54, depth=8.5, open_h=7.5)     # left wall, right-angle 2 x 9 socket
PWR = dict(yb=66.9, len=9.2, h=4.8, recess=0.6)                             # left wall, recessed 0.6
IR = dict(xb=26.5, len=14.0, h=4.9)                                         # flat top end, x 22 to 36 from the left edge
ACT_LED = dict(len=5.0, w=1.6)                                              # slit on the top-left chamfer
STATUS_LED_B = (6.5, 99.0)
LED_HOLE_D = 1.8
SPK = dict(xb0=7.2, pitch=2.4, n=5, yb=5.0, w=1.2, l=5.0)                  # five sound slots under the D-pad
IBUTTON = dict(xb=37.5, d=6.0)
# buttons (WP-009 section 5)
DPAD = dict(xb=12.0, yb=18.5, R=9.5, r_in=5.2, gap=2.4, ctr_r=3.5, post_r=7.0)   # WP-009 asks R 11 at y_b 21.5; that collides with the lens frame and display rim
BACK = dict(xb=36.0, yb=24.8, r=3.4)
CONF = dict(xb=36.0, yb=12.5, r=3.2, guard_in=4.5, guard_out=8.3)
SW_H = 2.5                                       # tact switch height ASSUMPTION
SW_PRE = 0.2                                     # cap-to-switch gap at rest
SW_TRAVEL = 0.3
CAP_CLR = 0.2                                    # hole minus cap, per side
FLANGE = 0.6                                     # retention flange overhang
CAP_PROUD = 0.8
FLANGE_T = 1.0

# ---------------------------------------------------------------- 2D helpers
def chamfer_poly(w, h, ch):
    x0, x1, y0, y1 = -w / 2, w / 2, -h / 2, h / 2
    return [(x0 + ch['bl'], y0), (x1 - ch['br'], y0), (x1, y0 + ch['br']), (x1, y1 - ch['tr']),
            (x1 - ch['tr'], y1), (x0 + ch['tl'], y1), (x0, y1 - ch['tl']), (x0, y0 + ch['bl'])]

def offset_poly(pts, d):
    """Offset a convex CCW polygon; d > 0 moves inward."""
    n = len(pts); L = []
    for i in range(n):
        (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % n]
        dx, dy = x2 - x1, y2 - y1; ln = math.hypot(dx, dy)
        L.append((x1 - dy / ln * d, y1 + dx / ln * d, dx, dy))
    out = []
    for i in range(n):
        a, b = L[i - 1], L[i]
        den = a[2] * b[3] - a[3] * b[2]
        t = ((b[0] - a[0]) * b[3] - (b[1] - a[1]) * b[2]) / den
        out.append((a[0] + a[2] * t, a[1] + a[3] * t))
    return out

OUTER = chamfer_poly(W_SH, L_SH, CH)
CAVITY = offset_poly(OUTER, WALL)
PCB_OUTLINE = offset_poly(OUTER, WALL + CLR_PCB)
BAND_OUT = offset_poly(OUTER, -BAND_PROUD)
LENS_PTS = chamfer_poly(LENS_W, LENS_H, LENS_CH)
DISP_CX, DISP_CY = bx(DISP_CX_B), by(DISP_Y0_B + DISP_H / 2)
LENS_CX, LENS_CY = bx(DISP_CX_B), by(LENS_CY_B)

def summary():
    return dict(T=round(T, 2), Z_PCB_BOT=round(Z_PCB_BOT, 2), Z_PCB_TOP=round(Z_PCB_TOP, 2), Z_S=round(Z_S, 2),
                Z_PCB_BOT_BAT=round(Z_PCB_BOT_BAT, 2), Z_PCB_BOT_COIL=round(Z_PCB_BOT_COIL, 2),
                BOARD=(BOARD_W, BOARD_L), Z_FW_IN=round(Z_FW_IN, 2))

if __name__ == '__main__':
    import json; print(json.dumps(summary(), indent=1))

# derived button z values
Z_POST_BOT = Z_PCB_TOP + SW_H + SW_PRE            # lowest point of every plunger post at rest
Z_FLANGE_BOT = Z_FW_IN - FLANGE_T
