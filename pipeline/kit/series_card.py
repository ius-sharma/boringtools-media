"""Series ident for "Boring But Useful" (growth rule G4).

Identical on every reel so it is recognisable with sound off. Editor's design (11 Dec 2026):
no full-screen card; two lines BORING BUT (ink) / USEFUL (deep orange) with a 50% soft text shadow, on the light
'paper' background, inside a dashed "selection box" whose lines run past the corners on every side
(design-tool guide lines), with small square corner handles. ~1.2 s on screen.
DO NOT EDIT per reel: every reel must use this file unchanged.

Use as a scene in a Reel:  (series_scene(t0), t0, t0 + SERIES_DUR)
where t0 = start time of the word "Welcome" in "Welcome to Boring But Useful."
"""
from light import *

SERIES_DUR = 1.2
_LINES = [("BORING BUT", 885, INK), ("USEFUL", 1015, ACCENT)]   # never more than 2 lines
_SIZE = 116
_FONT = "InterDisplay-Black.otf"
_BOX = (170, 800, 910, 1100)          # x0, y0, x1, y1 of the dashed selection box
_EXT = 90                             # how far each line runs past the corners
_DASH, _GAP, _LW, _HANDLE = 20, 13, 4, 24
_BOX_COL = (234, 88, 12)


def _dashed(d, a, b, frac, col):
    (ax, ay), (bx, by) = a, b
    n = abs(bx - ax) + abs(by - ay)
    ux, uy = (bx - ax) / n, (by - ay) / n
    lim = n * frac
    s = 0.0
    while s < lim:
        e = min(s + _DASH, lim)
        d.line((ax + ux * s, ay + uy * s, ax + ux * e, ay + uy * e), fill=col, width=_LW)
        s += _DASH + _GAP


def _guides(L, frac, alpha):
    """Four dashed guide lines, each running past the box corners by _EXT, drawn on from one end."""
    x0, y0, x1, y1 = _BOX
    E = _EXT
    d = ImageDraw.Draw(L)
    col = _BOX_COL + (int(255 * alpha),)
    _dashed(d, (x0 - E, y0), (x1 + E, y0), frac, col)   # top, left -> right
    _dashed(d, (x1, y0 - E), (x1, y1 + E), frac, col)   # right, top -> bottom
    _dashed(d, (x1 + E, y1), (x0 - E, y1), frac, col)   # bottom, right -> left
    _dashed(d, (x0, y1 + E), (x0, y0 - E), frac, col)   # left, bottom -> top


def _handles(L, p, alpha):
    if p <= 0:
        return
    x0, y0, x1, y1 = _BOX
    h = _HANDLE * p
    d = ImageDraw.Draw(L)
    for cx, cy in ((x0, y0), (x1, y0), (x1, y1), (x0, y1)):
        d.rectangle((cx - h / 2, cy - h / 2, cx + h / 2, cy + h / 2), fill=(255, 255, 255, int(255 * alpha)),
                    outline=_BOX_COL + (int(255 * alpha),), width=4)


def series_card(L, t, t0):
    """Draw the series ident onto layer L at time t (ident starts at t0)."""
    a = min(eo(prog(t, t0, t0 + 0.12)), 1 - prog(t, t0 + SERIES_DUR - 0.18, t0 + SERIES_DUR))
    if a <= 0:
        return
    _guides(L, eio(prog(t, t0, t0 + 0.45)), a)
    _handles(L, eback(prog(t, t0 + 0.38, t0 + 0.62), 1.4), a)
    for i, (word, y, col) in enumerate(_LINES):
        p = eo(prog(t, t0 + 0.06 + 0.07 * i, t0 + 0.36 + 0.07 * i))
        if p > 0:
            stext(L, word, 540, y, _SIZE, col, _FONT, alpha=a * p, blur=(1 - p) * 10, scale=lerp(0.9, 1, p))


def series_scene(t0):
    def scene(t, L):
        series_card(L, t, t0)
    scene.__name__ = "series_scene"
    return scene


if __name__ == "__main__":
    # python3 series_card.py  -> writes st_series_card.jpg preview
    s = series_scene(0.0)
    ims = []
    for x in (0.15, 0.35, 0.6, 1.0):
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); s(x, L)
        ims.append(composite(background({'paper': 1}, 0), [L]).resize((270, 480)))
    sh = Image.new("RGB", (270 * len(ims), 480))
    for i, im in enumerate(ims): sh.paste(im, (270 * i, 0))
    sh.save("st_series_card.jpg", quality=88)
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); s(1.0, L)
    composite(background({'paper': 1}, 0), [L]).save("st_series_card_full.jpg", quality=90)
