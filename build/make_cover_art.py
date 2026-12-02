#!/usr/bin/env python3
"""Prepare the cover plates and the legibility scrims.

Both plates are 6 x 9 in at 300 DPI (1800 x 2700 px), saved as JPEG so that
LaTeX embeds them as DCTDecode rather than as raw RGB. The front keeps the
pale sky at the top clear for the title and carries a dark scrim at the foot
for the credits; the back uses a different crop of the same artwork and a
dark scrim across the whole plate.

Run from the repository root:  python3 build/make_cover_art.py
"""
import pathlib

from PIL import Image
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
FIG = HERE.parent / 'figures'
SRC = FIG / 'cover_art.jpg'
DPI = 300
W, H = 6 * DPI, 9 * DPI

FIG.mkdir(parents=True, exist_ok=True)

if not SRC.exists():
    raise SystemExit(f'missing {SRC}')

im = Image.open(SRC).convert('RGB')
w, h = im.size

# The scrim is an alpha ramp as a function of height, in inches measured
# from the foot of the page.
INK = (0x14, 0x11, 0x0E)


def ramp(stops, y):
    """Alpha at height y (inches from the foot) for a list of (y, alpha) stops."""
    if y <= stops[0][0]:
        return stops[0][1]
    if y >= stops[-1][0]:
        return stops[-1][1]
    for (y0, a0), (y1, a1) in zip(stops[:-1], stops[1:]):
        if y0 <= y <= y1:
            return a0 + (a1 - a0) * (y - y0) / (y1 - y0)
    return stops[-1][1]


def scrim(plate, stops):
    """Bake the legibility ramp into the plate."""
    a = np.asarray(plate).astype('float32')
    hh = a.shape[0]
    ys = (1.0 - np.arange(hh) / hh) * 9.0        # inches from the foot
    alphas = np.array([ramp(stops, float(y)) for y in ys], dtype='float32')
    alphas = alphas[:, None, None]
    ink = np.array(INK, dtype='float32')[None, None, :]
    out = a * (1.0 - alphas) + ink * alphas
    return Image.fromarray(out.clip(0, 255).astype('uint8'))


# Front: the sky at the top stays clear, so the ramp only rises from the
# foot to about 2.4 in, where the credits sit.
FRONT_STOPS = [(0.00, 0.92), (0.70, 0.90), (1.60, 0.85), (2.40, 0.64),
               (3.20, 0.26), (4.60, 0.03), (9.00, 0.00)]

# Back: the whole plate carries a scrim, heaviest at the top where the
# title strip and the blurb run.
BACK_STOPS = [(0.00, 0.92), (2.60, 0.90), (5.40, 0.86), (7.40, 0.88),
              (8.10, 0.93), (9.00, 0.95)]

front = scrim(im.resize((W, H), Image.BICUBIC), FRONT_STOPS)
front.save(FIG / 'cover_front_art.jpg', 'JPEG', quality=88, optimize=True,
           progressive=True, subsampling=1)

# Back: a different crop so the back is not a repeat of the front. The
# lower-left region holds the foreground crater and the shadowed rocks.
back = im.crop((int(w * 0.00), int(h * 0.30), int(w * 0.58), int(h * 1.00)))
back = scrim(back.resize((W, H), Image.BICUBIC), BACK_STOPS)
back.save(FIG / 'cover_back_art.jpg', 'JPEG', quality=88, optimize=True,
         progressive=True, subsampling=1)

for p in (FIG / 'cover_front_art.jpg', FIG / 'cover_back_art.jpg'):
    print(f'wrote {p}  ({p.stat().st_size // 1024} KB)')
