"""Non-printed bodies in assembled pose, used for the fit and interference checks and the assembly STEP. Dimensions marked ASSUMPTION in the doc."""
import math
import params as P
from common import prism, box, cyl
from build123d import Pos

def pcb():
    p = prism(P.PCB_OUTLINE, P.Z_PCB_BOT, P.Z_PCB_TOP)
    for (xb, yb) in P.HOLES_B:
        p -= cyl(P.bx(xb), P.by(yb), P.Z_PCB_BOT - 1, P.Z_PCB_TOP + 1, P.HOLE_D / 2)
    return p

def display():
    return box(P.DISP_CX - P.DISP_W / 2, P.DISP_CX + P.DISP_W / 2, P.DISP_CY - P.DISP_H / 2, P.DISP_CY + P.DISP_H / 2, P.Z_DISP_BOT, P.Z_DISP_TOP)

def lens():
    return Pos(P.LENS_CX, P.LENS_CY, 0) * prism(P.LENS_PTS, P.Z_LENS_BOT, P.Z_LENS_TOP)

def battery():
    yc = P.by((P.BAY['y0'] + P.BAY['y1']) / 2)
    z0 = P.T_BACK + P.FOAM_T
    return box(-P.CELL_W / 2, P.CELL_W / 2, yc - P.CELL_L / 2, yc + P.CELL_L / 2, z0, z0 + P.CELL_T)

def foam():
    yc = P.by((P.BAY['y0'] + P.BAY['y1']) / 2)
    return box(-15, 15, yc - 22, yc + 22, P.T_BACK, P.T_BACK + P.FOAM_T)

def chip():
    z0 = P.T_BACK + 0.3
    xc, yc = P.CHIP_XC, P.SLOT_YC
    tag = box(P.CHIP_X0, P.CHIP_X0 + P.CHIP_D, yc - P.CHIP_W / 2, yc + P.CHIP_W / 2, z0, z0 + P.CHIP_T)
    handle = box(P.CHIP_X0 + P.CHIP_D, P.CHIP_X0 + P.CHIP_D + P.HANDLE_L, yc - P.HANDLE_W / 2, yc + P.HANDLE_W / 2, z0, z0 + P.CHIP_T)
    return tag + handle

def ferrite():
    return box(P.CHIP_XC - 17, P.CHIP_XC + 17, P.SLOT_YC - 17, P.SLOT_YC + 17, P.Z_PCB_BOT - P.FERR_T, P.Z_PCB_BOT)

def nfc_flex():
    f = box(P.CHIP_XC - 15, P.CHIP_XC + 15, P.SLOT_YC - 15, P.SLOT_YC + 15, P.Z_PLATE_TOP - P.FLEX_T, P.Z_PLATE_TOP)
    for sx in (-1, 1):
        for sy in (-1, 1):
            f -= cyl(P.CHIP_XC + sx * 10.96, P.SLOT_YC + sy * 10.96, P.Z_PLATE_TOP - 1, P.Z_PLATE_TOP + 1, 1.2)
    return f

def lf_coil():
    return cyl(P.CHIP_XC, P.SLOT_YC, P.Z_PLATE_TOP, P.Z_PLATE_TOP + P.LF_T, P.LF_OD / 2)

def usbc():
    x = P.bx(P.USBC['xb']); y1 = P.by(0) - P.USBC['overhang']
    return box(x - P.USBC['w'] / 2, x + P.USBC['w'] / 2, y1, y1 + P.USBC['d'], P.Z_PCB_TOP, P.Z_PCB_TOP + P.USBC['h'])

def header():
    y = P.by(P.HDR['yb']); w = P.HDR['pins'] * P.HDR['pitch']; x1 = P.bx(0) - 1.0
    return box(x1, x1 + P.HDR['depth'], y - w / 2, y + w / 2, P.Z_PCB_TOP, P.Z_PCB_TOP + 2 * P.HDR['pitch'])

def microsd():
    x = P.bx(P.SD['xb']); y1 = P.by(0) - 1.0
    return box(x - 5.9, x + 5.9, y1, y1 + 15.0, P.Z_PCB_TOP, P.Z_PCB_TOP + 1.9)

def switches():
    d = P.DPAD; out = []
    cs = [(P.bx(d['xb']), P.by(d['yb']))] + [(P.bx(d['xb']) + d['post_r'] * math.cos(math.radians(k * 90)), P.by(d['yb']) + d['post_r'] * math.sin(math.radians(k * 90))) for k in range(4)]
    cs += [(P.bx(P.BACK['xb']), P.by(P.BACK['yb'])), (P.bx(P.CONF['xb']), P.by(P.CONF['yb']))]
    for (x, y) in cs:
        out.append(box(x - 2.0, x + 2.0, y - 1.7, y + 1.7, P.Z_PCB_TOP, P.Z_PCB_TOP + P.SW_H))
    y = P.by(P.PWR['yb'])
    out.append(box(-22.3, -19.3, y - 2.5, y + 2.5, P.Z_PCB_TOP, P.Z_PCB_TOP + 2.5))
    return out

def screws():
    out = []
    for (xb, yb) in P.HOLES_B:
        x, y = P.bx(xb), P.by(yb)
        out.append(cyl(x, y, 0.3, 0.3 + P.SCREW_HEAD_H, P.SCREW_HEAD_D / 2) + cyl(x, y, 0.3 + P.SCREW_HEAD_H, 0.3 + P.SCREW_HEAD_H + P.SCREW_LEN, 1.0))
    return out
