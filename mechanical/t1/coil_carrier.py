"""Ferrite and coil carrier: plate over the chip slot with an upright that closes the notch in the right wall.
Print: plate underside (the face the chip slides on) on the bed, upright up, no supports.
Stack on the plate top: NFC flex in a 0.2 mm pocket, 125 kHz coil inside a ring; the ferrite sheet is stuck to the PCB underside."""
import params as P
from common import box, cyl, ring

def build():
    xr = P.W_SH / 2 - P.WALL
    xo = P.W_SH / 2 - 0.1                                  # outer face, 0.1 short of the shell face
    x0 = P.CHIP_XC - 17.1                                 # plate covers the 34 mm ferrite zone
    yc = P.SLOT_YC
    half = P.SLOT_HALF + 2.8                               # plate reaches over both rails (rails centred at SLOT_HALF + 0.8)
    plate = box(x0, xr, yc - half, yc + half, P.Z_SLOT_TOP, P.Z_PLATE_TOP)
    # upright fills the wall notch above the chip (0.1 mm clearance each side)
    plate += box(xr - 0.0, xo, yc - P.SLOT_HALF + 0.1, yc + P.SLOT_HALF - 0.1, P.Z_SLOT_TOP, P.Z_BACK_TOP)
    # flex pocket 0.2 deep
    plate -= box(P.CHIP_XC + 0.0 - 15.2 + 0.0, P.CHIP_XC + 15.2, yc - 15.2, yc + 15.2, P.Z_PLATE_TOP - P.FLEX_T, P.Z_PLATE_TOP + 1)
    # four locator posts for the 125 kHz coil, standing on the pocket floor and passing through 2.4 mm holes in the NFC flex (ASSUMPTION, rf-engineer to confirm)
    for sx in (-1, 1):
        for sy in (-1, 1):
            plate += cyl(P.CHIP_XC + sx * 10.96, yc + sy * 10.96, P.Z_PLATE_TOP - P.FLEX_T - 0.1, P.Z_PLATE_TOP - P.FLEX_T + P.LF_T, 1.0)
    # peg holes (match the four pegs on the rails)
    for s in (-1, 1):
        ypeg = yc + s * (P.SLOT_HALF + 1.3)
        for px in (P.CHIP_X0 + 4.0, xr - 4.0):
            plate -= cyl(px, ypeg, P.Z_SLOT_TOP - 1, P.Z_PLATE_TOP + 1, 0.8)
    return plate
