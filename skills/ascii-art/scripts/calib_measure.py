#!/usr/bin/env python3
"""Measure ratio and glyph heights from an image of the calibration block.
usage: calib_measure.py image.png [dark]"""
import sys
import numpy as np
from PIL import Image
im = np.array(Image.open(sys.argv[1]).convert('L')).astype(int)
dark = len(sys.argv) > 2 and sys.argv[2] == 'dark'
bgv = np.median(im)
ink = (im > bgv + 60) if dark else (im < bgv - 60)
def segs(mask):
    xs = np.nonzero(mask)[0]
    if len(xs) == 0: return []
    out = []; s = p = xs[0]
    for x in xs[1:]:
        if x != p + 1: out.append((s, p)); s = x
        p = x
    out.append((s, p)); return out
# first row: find the '|' columns = tallest ink runs
rowb = segs(ink.sum(1) > 0)
y0, y1 = rowb[0]
cols = segs(ink[y0:y1+1].sum(0) > 0)
bars = [c for c in cols if (ink[y0:y1+1, c[0]:c[1]+1].sum(1) > 0).sum() > 0.6*(y1-y0+1)]
x_first = (bars[0][0]+bars[0][1])/2; x_last = (bars[-1][0]+bars[-1][1])/2
colp = (x_last - x_first) / 25
# row pitch from bars of row 0 and row 7 (last band)
yl0, yl1 = rowb[-1]
rc0 = (y0+y1)/2; rc7 = (yl0+yl1)/2
rowp = (rc7 - rc0) / 7
print(f'col pitch {colp:.2f}px  row pitch {rowp:.2f}px  ratio {rowp/colp:.3f}')
rc1 = rc0 + rowp
for i, ch in enumerate("_'\"-.,"):
    xa = int(x_first - colp/2 + i*colp); xb = int(xa + colp)
    ya = int(rc1 - rowp/2); yb = int(rc1 + rowp/2)
    ys = np.nonzero(ink[ya:yb, xa:xb])[0]
    if len(ys): print(f'{ch!r}: {((ys.mean()+ya) - rc1)/rowp:+.2f} rows')
