"""D-pad: four petal caps (N, E, S, W) and a centre cap. Each petal has a flange behind the wall and one plunger post over a tact switch.
Print: top face on the bed (flange then rises with 45 degree sides), posts up. Returned in assembled pose."""
import math
import params as P
from common import prism, cyl, sector_pts

def petal(k):
    d = P.DPAD; dx, dy = P.bx(d['xb']), P.by(d['yb'])
    half = math.degrees((d['gap'] / 2) / ((d['R'] + d['r_in']) / 2))
    a0, a1 = k * 90 - 45 + half, k * 90 + 45 - half
    top = P.T + P.CAP_PROUD
    cap = prism(sector_pts(dx, dy, d['r_in'], d['R'], a0, a1), P.Z_FW_IN, top)
    fl = half_ext = math.degrees(P.FLANGE / ((d['R'] + d['r_in']) / 2))
    flange = prism(sector_pts(dx, dy, d['r_in'] - P.FLANGE, d['R'] + P.FLANGE, a0 - fl, a1 + fl), P.Z_FLANGE_BOT, P.Z_FW_IN)
    ang = math.radians(k * 90)
    post = cyl(dx + d['post_r'] * math.cos(ang), dy + d['post_r'] * math.sin(ang), P.Z_POST_BOT, P.Z_FLANGE_BOT + 0.1, 1.0)
    return cap + flange + post

def centre():
    d = P.DPAD; dx, dy = P.bx(d['xb']), P.by(d['yb'])
    return (cyl(dx, dy, P.Z_FW_IN, P.T + P.CAP_PROUD, d['ctr_r']) + cyl(dx, dy, P.Z_FLANGE_BOT, P.Z_FW_IN, d['ctr_r'] + P.FLANGE)
            + cyl(dx, dy, P.Z_POST_BOT, P.Z_FLANGE_BOT + 0.1, 1.0))
