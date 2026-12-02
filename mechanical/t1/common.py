"""Small build123d helpers shared by the part files."""
import math
from build123d import Pos, Rot, Box, Cylinder, Align, Polygon, extrude, Plane, Part, Location

MIN = (Align.CENTER, Align.CENTER, Align.MIN)

def prism(pts, z0, z1):
    """Extrude a polygon (device-frame x, y) from z0 to z1."""
    return Pos(0, 0, z0) * extrude(Polygon(*pts, align=None), amount=z1 - z0)

def box(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)

def cyl(x, y, z0, z1, r):
    return Pos(x, y, z0) * Cylinder(r, z1 - z0, align=MIN)

def ring(x, y, z0, z1, ro, ri):
    return cyl(x, y, z0, z1, ro) - cyl(x, y, z0 - 1, z1 + 1, ri)

def sector_pts(cx, cy, r0, r1, a0, a1, n=16):
    """Annular sector polygon, angles in degrees."""
    outer = [(cx + r1 * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r1 * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    inner = [(cx + r0 * math.cos(math.radians(a1 - (a1 - a0) * i / n)), cy + r0 * math.sin(math.radians(a1 - (a1 - a0) * i / n))) for i in range(n + 1)]
    return outer + inner

def edge_chamfer_z(solid, z, length, tol=0.02):
    """Chamfer every edge lying in the plane z (outer perimeter of a face)."""
    from build123d import chamfer
    es = [e for e in solid.edges() if abs(e.center().Z - z) < tol and abs(e.bounding_box().min.Z - z) < tol and abs(e.bounding_box().max.Z - z) < tol]
    return chamfer(es, length)

def on_plane_z(solid, z0):
    """Return solid translated so its lowest point is at z0."""
    return Pos(0, 0, z0 - solid.bounding_box().min.Z) * solid
