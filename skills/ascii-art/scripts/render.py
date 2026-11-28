#!/usr/bin/env python3
"""Render ASCII art to a PNG as it looks in a given display profile, so it can be checked by eye.

usage: render.py art.txt out.png PROFILE [size_px] [--circle CX CY RY]
  PROFILE: one of PROFILES below, or FONTFILE:RATIO (e.g. fonts/cour.ttf:1.95)
  --circle draws the ideal circle (centre column, centre row, vertical radius in rows) in red.
Fonts are looked up in $ASCII_FONTS, ./fonts, next to this script, then system font folders.
Courier New / Consolas / Lucida Console are not free: copy them from C:\\Windows\\Fonts (see copy-ascii-fonts.bat)."""
import sys, os, math, glob
from PIL import Image, ImageDraw, ImageFont

# name: (font file, row height / column width, dark background)
PROFILES = {
    'claude-chat':    ('JetBrainsMono-Regular.ttf', 2.95, True),   # Claude app code block (JetBrains Mono as stand-in)
    'notepad-new':    ('cour.ttf', 1.77, False),                   # Windows 11 Notepad, Courier New
    'notepad-8pt300': ('cour.ttf', 1.95, False),                   # classic Notepad, Courier New 8 pt, 300 % scaling
    'xp-courier9':    ('cour.ttf', 2.00, False),                   # Windows XP, Courier New 9 pt (7x14 px)
    'xp-lucida9':     ('lucon.ttf', 1.71, False),                  # Windows XP, Lucida Console 9 pt (7x12 px)
}

def find_font(name):
    if os.path.isfile(name): return name
    here = os.path.dirname(os.path.abspath(__file__))
    dirs = [os.environ.get('ASCII_FONTS', ''), 'fonts', os.path.join(here, 'fonts'), here,
            r'C:\Windows\Fonts', '/usr/share/fonts', '/Library/Fonts', os.path.expanduser('~/.fonts')]
    for d in dirs:
        if not d or not os.path.isdir(d): continue
        hits = glob.glob(os.path.join(d, '**', name), recursive=True) + glob.glob(os.path.join(d, '**', name.upper()), recursive=True)
        if hits: return hits[0]
    sys.exit(f'font not found: {name} - attach it or set ASCII_FONTS')

def render(text, out, profile, size=24, circle=None):
    if profile in PROFILES: ff, ratio, dark = PROFILES[profile]
    else: ff, ratio = profile.rsplit(':', 1); ratio = float(ratio); dark = False
    font = ImageFont.truetype(find_font(ff), size)
    lines = text.rstrip('\n').split('\n')
    adv = font.getlength('M'); pitch = adv * ratio
    asc, desc = font.getmetrics()
    W = int(adv * max(len(l) for l in lines)) + 24; H = int(pitch * len(lines)) + 24
    bg, fg = ((30, 30, 30), (235, 235, 235)) if dark else ((255, 255, 255), (0, 0, 0))
    im = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im)
    pad = (pitch - (asc + desc)) / 2
    for i, l in enumerate(lines):
        for j, ch in enumerate(l):
            d.text((12 + j * adv, 12 + i * pitch + pad), ch, font=font, fill=fg)
    if circle:
        cx, cy, ry = circle
        X = lambda c: 12 + (c + 0.5) * adv; Y = lambda r: 12 + (r + 0.5) * pitch
        d.line([(X(cx + ry * ratio * math.cos(t / 100)), Y(cy + ry * math.sin(t / 100))) for t in range(629)], fill=(255, 0, 0))
    im.save(out)
    return ratio

if __name__ == '__main__':
    a = sys.argv[1:]
    circ = None
    if '--circle' in a:
        i = a.index('--circle'); circ = tuple(float(v) for v in a[i+1:i+4]); a = a[:i] + a[i+4:]
    render(open(a[0], encoding='utf-8').read(), a[1], a[2], int(a[3]) if len(a) > 3 else 24, circ)
