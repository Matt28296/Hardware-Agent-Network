"""Back shell: tray with PCB bosses, battery bay (ribs, end stops, foam seat), chip-slot floor, rails and end stop.
Print: back face on the bed, no supports (counterbores bridge 4.4 mm)."""
from build123d import Pos
import params as P
from common import prism, box, cyl, edge_chamfer_z
import front_shell

def slot_notch_cutter():
    """Right-wall notch for the chip slot, open to the seam (printable without a bridge). Carrier upright fills it above the chip."""
    return box(P.W_SH / 2 - P.WALL - 0.5, P.W_SH / 2 + 1.0, P.SLOT_YC - P.SLOT_HALF, P.SLOT_YC + P.SLOT_HALF, P.T_BACK, P.Z_S + 5)

def build():
    body = prism(P.OUTER, 0, P.Z_BACK_TOP)
    body = edge_chamfer_z(body, 0.0, P.EDGE_CH)
    body -= prism(P.CAVITY, P.T_BACK, P.Z_S + 5)
    # tongue (inner half of the wall) rises into the recess of the front shell; cut away at every port notch
    tongue = prism(P.offset_poly(P.OUTER, P.TONGUE['d0']), P.Z_BACK_TOP - 0.2, P.Z_FRONT_BOT + P.TONGUE['h']) - prism(P.CAVITY, 0, P.Z_S + 5)
    for s_ in front_shell.notch_cutters().values():
        tongue -= s_
    for (xb, yb) in P.HOLES_B:                       # keep clear of the front-shell insert bosses
        tongue -= cyl(P.bx(xb), P.by(yb), P.Z_S, P.Z_S + 5, P.BOSS_R_FRONT + 0.3)
    body += tongue
    # PCB bosses: top face is the PCB seat
    for (xb, yb) in P.HOLES_B:
        x, y = P.bx(xb), P.by(yb)
        body += cyl(x, y, P.T_BACK - 0.1, P.Z_PCB_BOT, P.BOSS_R_BACK)
    # battery bay: side ribs (segments), end stops, lead exit in the top stop
    bx0, bx1 = P.bx(P.BAY['x0']), P.bx(P.BAY['x1'])
    by0, by1 = P.by(P.BAY['y0']), P.by(P.BAY['y1'])
    zr0, zr1 = P.T_BACK - 0.1, P.Z_BAT_TOP_SWOLLEN
    for (ya, yb_) in [(by0 + 6, by0 + 18), (by0 + 36, by1 - 6)]:        # two ribs per side, segments, left side open at the bosses
        body += box(bx0 - 1.2, bx0, ya, yb_, zr0, zr1)
        body += box(bx1, bx1 + 1.2, ya, yb_, zr0, zr1)
    body += box(bx0, bx0 + 12, by0 - 1.2, by0, zr0, zr1)                 # bottom end stop, two blocks
    body += box(bx1 - 12, bx1, by0 - 1.2, by0, zr0, zr1)
    body += box(bx0, bx1 - 12 - 1.0, by1, by1 + 1.2, zr0, zr1)           # top end stop with a 13 mm lead exit at the right
    # chip slot: notch, rails with pegs, end stop
    body -= slot_notch_cutter()
    xr = P.W_SH / 2 - P.WALL                                           # inner face of the right wall
    for s in (-1, 1):
        yc = P.SLOT_YC + s * (P.SLOT_HALF + 1.0)             # rail 2.0 wide from the slot edge
        body += box(P.CHIP_X0 - P.STOP_T - 1.0, xr, yc - 1.0, yc + 1.0, P.T_BACK - 0.1, P.Z_SLOT_TOP)
        for px in (P.CHIP_X0 + 4.0, xr - 4.0):
            body += cyl(px, P.SLOT_YC + s * (P.SLOT_HALF + 1.3), P.Z_SLOT_TOP - 0.1, P.Z_SLOT_TOP + 1.4, 0.6)
    body += box(P.CHIP_X0 - P.STOP_T, P.CHIP_X0 - 0.1, P.SLOT_YC - P.SLOT_HALF, P.SLOT_YC + P.SLOT_HALF, P.T_BACK - 0.1, P.Z_SLOT_TOP)
    # screw holes and counterbores (heads sit in the back face)
    for (xb, yb) in P.HOLES_B:
        x, y = P.bx(xb), P.by(yb)
        body -= cyl(x, y, -1, P.Z_PCB_BOT + 1, 1.2)
        body -= cyl(x, y, -1, P.SCREW_HEAD_H + 0.3, P.SCREW_HEAD_D / 2 + 0.2)
    # tap mark: 0.4 x 0.4 groove square on the back face, centred on the coil (bridges easily on the first layers)
    s, w, dp = P.TAP_GROOVE['side'], P.TAP_GROOVE['w'], P.TAP_GROOVE['depth']
    body -= box(P.CHIP_XC - s / 2, P.CHIP_XC + s / 2, P.SLOT_YC - s / 2, P.SLOT_YC + s / 2, -1, dp) - box(P.CHIP_XC - s / 2 + w, P.CHIP_XC + s / 2 - w, P.SLOT_YC - s / 2 + w, P.SLOT_YC + s / 2 - w, -2, dp + 1)
    # iButton contact opening through the bottom end wall (hexagonal teardrop is not needed at 6 mm)
    from build123d import Rot
    body -= Pos(P.bx(P.IBUTTON['xb']), -P.L_SH / 2 + P.WALL / 2, 6.0) * Rot(X=90) * cyl(0, 0, -P.WALL, P.WALL, P.IBUTTON['d'] / 2)
    return body
