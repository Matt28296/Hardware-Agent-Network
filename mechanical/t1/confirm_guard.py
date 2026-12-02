"""Confirm guard: TPU ring standing 1.0 mm proud of the front face around the confirm cap, held by three mushroom pegs through the front wall (no glue).
Print: ring top on the bed, pegs up. Returned in assembled pose."""
import math
import params as P
from common import ring, cyl

def build():
    cf = P.CONF; x0, y0 = P.bx(cf['xb']), P.by(cf['yb'])
    g = ring(x0, y0, P.T, P.T + 1.0, cf['guard_out'], cf['guard_in'])
    rr = (cf['guard_in'] + cf['guard_out']) / 2
    for k in range(3):
        a = math.radians(90 + 120 * k)
        x, y = x0 + rr * math.cos(a), y0 + rr * math.sin(a)
        g += cyl(x, y, P.Z_FW_IN - 0.6, P.T + 0.1, 0.7)
        g += cyl(x, y, P.Z_FW_IN - 0.6, P.Z_FW_IN - 0.1, 1.2)
    return g
