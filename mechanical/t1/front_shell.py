"""Front shell: cover with lens pocket and lip, display rim, M2 insert bosses, button holes, LED holes, and U-notches at the seam for every port.
Print: front face on the bed, no supports (every opening is a U-notch open at the seam, or a vertical hole)."""
import math
from build123d import Pos, Rot
import params as P
from common import prism, box, cyl, edge_chamfer_z, sector_pts

def notch_cutters(z0=None):
    """Cutters for ports, as {name: solid}. All start at the seam (open end) so nothing bridges."""
    z0 = P.Z_FRONT_BOT - 1.5 if z0 is None else z0
    zs = P.Z_S
    Lh, Wh = P.L_SH / 2, P.W_SH / 2
    c = {}
    x = P.bx(P.USBC['xb']); w = P.USBC['open_w']
    c['usbc'] = box(x - w / 2, x + w / 2, -Lh - 1, -Lh + P.WALL + 0.5, z0, zs + P.USBC['h'] + 0.6)
    x = P.bx(P.SD['xb'])
    c['sd'] = box(x - P.SD['open_w'] / 2, x + P.SD['open_w'] / 2, -Lh - 1, -Lh + P.WALL + 0.5, z0, zs + P.SD['open_h'])
    y = P.by(P.HDR['yb']); w = P.HDR['pins'] * P.HDR['pitch'] + 1.6
    c['hdr'] = box(-Wh - 1, -Wh + P.WALL + 0.5, y - w / 2, y + w / 2, z0, zs + P.HDR['open_h'])
    y = P.by(P.PWR['yb'])
    c['pwr'] = box(-Wh - 1, -Wh + P.WALL + 0.5, y - P.PWR['len'] / 2 - 0.2, y + P.PWR['len'] / 2 + 0.2, z0, zs + P.PWR['h'] + 0.8)
    x = P.bx(P.IR['xb'])
    c['ir'] = box(x - P.IR['len'] / 2, x + P.IR['len'] / 2, Lh - P.WALL - 0.5, Lh + 1, z0, zs + P.IR['h'])
    (xa, ya), (xb_, yb_) = P.OUTER[5], P.OUTER[6]               # top-left chamfer face
    ang = math.degrees(math.atan2(yb_ - ya, xb_ - xa))
    c['act'] = Pos((xa + xb_) / 2, (ya + yb_) / 2, 0) * Rot(Z=ang) * box(-P.ACT_LED['w'] / 2, P.ACT_LED['w'] / 2, -P.WALL - 1.0, P.WALL + 1.0, z0, zs + P.ACT_LED['len'])
    return c

def build():
    body = prism(P.OUTER, P.Z_FRONT_BOT, P.T)
    body = edge_chamfer_z(body, P.T, P.EDGE_CH)
    body -= prism(P.CAVITY, P.Z_FRONT_BOT - 1, P.Z_FW_IN)
    # recess for the tongue (inner half of the wall, first TONGUE['recess'] from the seam face)
    rec = prism(P.offset_poly(P.OUTER, P.TONGUE['d0'] - 0.1), P.Z_FRONT_BOT - 1, P.Z_FRONT_BOT + P.TONGUE['recess'])
    body -= rec
    # lens frame (solid ring around the lens pocket, reaches below the lens by 0.1) and display rim
    lens_pocket = P.offset_poly(P.LENS_PTS, -P.LENS_CLR)
    frame_out = P.offset_poly(lens_pocket, -1.2)
    cx, cy = P.DISP_CX, P.DISP_CY
    frame = prism(frame_out, P.Z_LENS_BOT - 0.1, P.Z_FW_IN + 0.2)
    pock = prism(lens_pocket, P.Z_LENS_BOT - 0.2, P.Z_LENS_POCKET_TOP)
    # lens pocket is positioned on the display centre
    shift = lambda s: Pos(P.LENS_CX, P.LENS_CY, 0) * s     # lens-centred pieces
    dshift = lambda s: Pos(cx, cy, 0) * s                  # display-centred pieces
    body += shift(frame)
    # display retention: end rims (outside the lens pocket, joined to the ceiling) and long-side wedges whose 45 degree shoulder meets the lens frame (no bridge, no floating bar)
    dw, dh = P.DISP_W + 0.4, P.DISP_H + 0.4
    zb = P.Z_DISP_BOT + 0.5; zc = P.Z_FW_IN + 0.2; zl = P.Z_LENS_BOT - 0.2
    xi, xo_ = dw / 2, P.LENS_W / 2 + P.LENS_CLR + 1.2; xp = P.LENS_W / 2 + P.LENS_CLR
    for sgn in (1, -1):
        prof = [(sgn * xi, zb), (sgn * xo_, zb), (sgn * xo_, zc), (sgn * xp, zc), (sgn * xp, zl), (sgn * xi, zl - (xp - xi))]
        prof = prof if sgn > 0 else prof[::-1]            # keep CCW so the extrusion direction is the same
        body += dshift(Pos(0, (dh / 2 + 1.2), 0) * Rot(X=90) * prism(prof, 0, dh + 2.4))
    for ys in (1, -1):
        y0_, y1_ = sorted((ys * dh / 2, ys * (dh / 2 + 1.2)))
        body += dshift(box(-dw / 2 - 1.2, dw / 2 + 1.2, y0_, y1_, zb, zc))
    # M2 insert bosses (hang from the front wall down to the PCB top face)
    for (xb, yb) in P.HOLES_B:
        body += cyl(P.bx(xb), P.by(yb), P.Z_S, P.Z_FW_IN + 0.2, P.BOSS_R_FRONT)
    body -= shift(pock)
    # lens opening in the lip
    body -= shift(prism(P.offset_poly(P.LENS_PTS, P.LENS_OVERLAP), P.Z_LENS_POCKET_TOP - 0.1, P.T + 1))
    for (xb, yb) in P.HOLES_B:
        body -= cyl(P.bx(xb), P.by(yb), P.Z_S - 1, P.Z_S + P.INSERT_L + 0.5, P.INSERT_D / 2)
    # LED holes
    body -= cyl(P.bx(P.STATUS_LED_B[0]), P.by(P.STATUS_LED_B[1]), P.Z_FW_IN - 1, P.T + 1, P.LED_HOLE_D / 2)
    for k in range(P.SPK['n']):                          # sound slots, vertical through the front wall
        x = P.bx(P.SPK['xb0'] + k * P.SPK['pitch']); y = P.by(P.SPK['yb'])
        body -= box(x - P.SPK['w'] / 2, x + P.SPK['w'] / 2, y - P.SPK['l'] / 2, y + P.SPK['l'] / 2, P.Z_FW_IN - 1, P.T + 1)
    # button holes
    d = P.DPAD
    dx, dy = P.bx(d['xb']), P.by(d['yb'])
    for k in range(4):
        a0 = k * 90 + 45 + d['gap'] / 2 / d['R'] * 180 / math.pi * 0.0
        half_gap_deg = math.degrees((d['gap'] / 2) / ((d['R'] + d['r_in']) / 2))
        ca = math.degrees(P.CAP_CLR / ((d['R'] + d['r_in']) / 2))
        pts = sector_pts(dx, dy, d['r_in'] - P.CAP_CLR, d['R'] + P.CAP_CLR, k * 90 - 45 + half_gap_deg - ca, k * 90 + 45 - half_gap_deg + ca, n=24)
        body -= prism(pts, P.Z_FW_IN - 1, P.T + 1)
    body -= cyl(dx, dy, P.Z_FW_IN - 1, P.T + 1, d['ctr_r'] + P.CAP_CLR)
    body -= cyl(P.bx(P.BACK['xb']), P.by(P.BACK['yb']), P.Z_FW_IN - 1, P.T + 1, P.BACK['r'] + P.CAP_CLR)
    cf = P.CONF
    body -= cyl(P.bx(cf['xb']), P.by(cf['yb']), P.Z_FW_IN - 1, P.T + 1, cf['r'] + P.CAP_CLR)
    for k in range(3):                                   # guard pegs, 3 holes at 120 degrees
        a = math.radians(90 + 120 * k)
        rr = (cf['guard_in'] + cf['guard_out']) / 2
        body -= cyl(P.bx(cf['xb']) + rr * math.cos(a), P.by(cf['yb']) + rr * math.sin(a), P.Z_FW_IN - 1, P.T + 1, 0.9)
    # port notches
    for s in notch_cutters().values():
        body -= s
    return body
