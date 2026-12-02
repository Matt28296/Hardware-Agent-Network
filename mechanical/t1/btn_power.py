"""Power button cap on the left wall: body in the seam notch (recessed 0.6 mm), flange inside the wall bearing on the side-push switch (face at x = -22.3).
Print: on its outer face, flange up."""
import params as P
from common import box

def build():
    y = P.by(P.PWR['yb']); L = P.PWR['len']
    xo = -P.W_SH / 2 + P.PWR['recess']; xr = -(P.W_SH / 2 - P.WALL)        # xo outer face (recessed), xr inner face of the wall
    z0 = P.Z_FRONT_BOT + 0.2; z1 = z0 + P.PWR['h']
    body = box(xo, xr, y - L / 2, y + L / 2, z0, z1)
    body += box(xr, xr + 0.6, y - L / 2 - 1.0, y + L / 2 + 1.0, z0, z1 + 0.4)       # flange, x -23.0 to -22.4
    return body
