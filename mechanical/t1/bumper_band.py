"""Bumper band (TPU): 0.4 mm belt 5 mm tall around the seam plus a 0.6 mm flange clamped in the seam gap. Cut away at every port.
Print: flat on the bed, one perimeter at 0.45 mm line width."""
import params as P
from common import prism
import front_shell

def build():
    zb0, zb1 = P.Z_S - 2.5, P.Z_S + 2.5
    belt = prism(P.BAND_OUT, zb0, zb1) - prism(P.OUTER, zb0 - 1, zb1 + 1)
    flange = prism(P.OUTER, P.Z_BACK_TOP, P.Z_FRONT_BOT) - prism(P.offset_poly(P.OUTER, 0.8), P.Z_BACK_TOP - 1, P.Z_FRONT_BOT + 1)
    band = belt + flange
    # same openings as the shell, deeper cutters so the belt is also opened
    for s in front_shell.notch_cutters(z0=P.Z_BACK_TOP - 0.1).values():   # strap below the seam stays continuous
        band -= s
    return band
