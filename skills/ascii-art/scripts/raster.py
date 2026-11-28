#!/usr/bin/env python3
"""Rasterise polylines (x = column, y = row, cell centres at integers) to ASCII.
Steep parts: one char per row crossing; shallow parts: one char per column crossing, picked by height."""
import math
# Set K (row/col ratio) and OFF (ink height of ' - . _ in rows from row centre) for your display profile.
K = 1.95
OFF = {'H': -0.20, 'M': 0.0, 'L': 0.18, 'B': 0.46}   # notepad-8pt300
def smooth_dense(pts, step=0.05):
    P = []
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        n = max(1, int(math.hypot(xb-xa, (yb-ya)*K)/step))
        P += [(xa+(xb-xa)*i/n, ya+(yb-ya)*i/n) for i in range(n)]
    P.append(pts[-1]); return P
def raster(pts, g=None, steep=1.5, win=12, closed=False):
    g = {} if g is None else g
    if closed: pts = list(pts) + [pts[0]]
    P = smooth_dense(pts)
    n = len(P)
    def tang(i):
        a, b = P[max(0, i-win)], P[min(n-1, i+win)]
        return b[0]-a[0], b[1]-a[1]
    for i in range(1, n):
        (xa, ya), (xb, yb) = P[i-1], P[i]
        dx, dy = tang(i)
        cpr = abs(dx/dy) if abs(dy) > 1e-9 else 99
        rising = (dx > 0) == (dy < 0)
        if cpr < steep:
            for r in range(math.ceil(min(ya, yb)), math.floor(max(ya, yb))+1):
                if ya == yb: continue
                t = (r-ya)/(yb-ya)
                if not (0 <= t < 1): continue
                x = xa+(xb-xa)*t; c = math.floor(x+0.5)
                ch = '|' if cpr < 0.45 else ('/' if rising else '\\')
                g.setdefault((r, c), ch)
        else:
            for c in range(math.ceil(min(xa, xb)), math.floor(max(xa, xb))+1):
                if xa == xb: continue
                t = (c-xa)/(xb-xa)
                if not (0 <= t < 1): continue
                y = ya+(yb-ya)*t
                d, r, k = min((abs(y-(rr+o)), rr, kk) for rr in (math.floor(y)-1, math.floor(y), math.floor(y)+1) for kk, o in OFF.items())
                ch = {'H': ("'" if rising else '`') if cpr < 8 else '"', 'M': '-', 'L': (',' if rising and cpr < 3 else '.'), 'B': '_'}[k]
                g.setdefault((r, c), ch)
    return g
def text(g, r0, r1, c0, c1):
    return '\n'.join(''.join(g.get((r, c), ' ') for c in range(c0, c1)).rstrip() for r in range(r0, r1))
