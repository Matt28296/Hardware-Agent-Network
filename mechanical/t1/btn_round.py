"""Round button cap (Back, Confirm): stem through the wall, flange behind it, one plunger post. top_z sets how far it stands proud (Confirm sits below the surface, REQ-252)."""
import params as P
from common import cyl

def build(xb, yb, r, top_z):
    x, y = P.bx(xb), P.by(yb)
    return (cyl(x, y, P.Z_FW_IN, top_z, r) + cyl(x, y, P.Z_FLANGE_BOT, P.Z_FW_IN, r + P.FLANGE)
            + cyl(x, y, P.Z_POST_BOT, P.Z_FLANGE_BOT + 0.1, 1.0))

def back():
    return build(P.BACK['xb'], P.BACK['yb'], P.BACK['r'], P.T + P.CAP_PROUD)

def confirm():
    return build(P.CONF['xb'], P.CONF['yb'], P.CONF['r'], P.T - 0.4)
