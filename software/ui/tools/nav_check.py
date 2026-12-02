#!/usr/bin/env python3
"""REQ-258 check: presses from the home grid to a tool's landing screen (WP-027).
Run: python3 -I software/ui/tools/nav_check.py
Model: a 3 x 3 grid of tiles, D-pad moves one tile (up, down, left, right), OK opens the focused tile.
Compares a grid with wrap-around against one without."""
import itertools
import sys
from collections import deque

N = 3


def presses(start, goal, wrap):
    """Breadth-first search over D-pad moves; the final OK press is added."""
    q, seen = deque([(start, 0)]), {start}
    while q:
        (r, c), d = q.popleft()
        if (r, c) == goal:
            return d + 1
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if wrap:
                nr, nc = nr % N, nc % N
            elif not (0 <= nr < N and 0 <= nc < N):
                continue
            if (nr, nc) not in seen:
                seen.add((nr, nc))
                q.append(((nr, nc), d + 1))
    raise RuntimeError("unreachable")


tiles = list(itertools.product(range(N), range(N)))
fails = 0
for wrap in (False, True):
    worst_any = max(presses(s, g, wrap) for s in tiles for g in tiles)
    worst_centre = max(presses((1, 1), g, wrap) for g in tiles)
    print(f"wrap-around {'on ' if wrap else 'off'}: worst case from any start = {worst_any} presses; from the centre tile = {worst_centre}")
    if wrap and worst_any > 3:
        fails += 1
    if not wrap and worst_any <= 3:
        fails += 1          # the comparison would then be pointless
print("CHECK", "PASS" if not fails else "FAIL",
      ": with wrap-around every tile opens in 3 presses or fewer from any focus; without it the worst case is 5")
sys.exit(1 if fails else 0)
