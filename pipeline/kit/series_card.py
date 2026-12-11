"""Series ident for "Boring But Useful" (growth rule G4).

Identical on every reel so it is recognisable with sound off. Editor's design (11 Dec 2026):
no full-screen card; the words BORING BUT USEFUL sit on the reel's own background inside a dashed
"selection box" (like a design-tool bounding box) with small square corner handles. ~1.2 s on screen.
DO NOT EDIT per reel: every reel must use this file unchanged.

Use as a scene in a Reel:  (series_scene(t0), t0, t0 + SERIES_DUR)
where t0 = start time of the word "Welcome" in "Welcome to Boring But Useful."
"""
from reels_lib import *

SERIES_DUR = 1.2
_LINES = [("BORING", 830, WHITE), ("BUT", 960, WHITE), ("USEFUL", 1090, ORANGE)]
_SIZE = 130
_FONT = "InterDisplay-Black.otf"
_BOX = (230, 735, 850, 1185)          # x0, y0, x1, y1 of the dashed selection box
_DASH, _GAP, _LW, _HANDLE = 22, 14, 5, 26
_BOX_COL = (255, 140, 66)


def _dashed_box(L, frac, alpha):
    """Dashed rectangle drawn on clockwise from top-left, frac in 0..1."""
    x0, y0, x1, y1 = _BOX
    segs = [((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))]
    per = sum(abs(b[0] - a[0]) + abs(b[1] - a[1]) for a, b in segs)
    budget = per * frac
    d = ImageDraw.Draw(L)
    col = _BOX_COL + (int(255 * alpha),)
    for (ax, ay), (bx, by) in segs:
        n = abs(bx - ax) + abs(by - ay)
        ux, uy = (bx - ax) / n, (by - ay) / n
        s = 0.0
        while s < n and budget > 0:
            e = min(s + _DASH, n, s + budget)
            d.line((ax + ux * s, ay + uy * s, ax + ux * e, ay + uy * e), fill=col, width=_LW)
            budget -= (min(s + _DASH + _GAP, n) - s)
            s += _DASH + _GAP
        if budget <= 0:
            break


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
    _dashed_box(L, eio(prog(t, t0, t0 + 0.45)), a)
    _handles(L, eback(prog(t, t0 + 0.38, t0 + 0.62), 1.4), a)
    for i, (word, y, col) in enumerate(_LINES):
        p = eo(prog(t, t0 + 0.06 + 0.07 * i, t0 + 0.36 + 0.07 * i))
        if p > 0:
            lab_text(L, word, 540, y, _SIZE, col, _FONT, alpha=a * p, blur=(1 - p) * 10, scale=lerp(0.9, 1, p))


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
        ims.append(composite(background({'dark': 1}, 0), [L]).resize((270, 480)))
    sh = Image.new("RGB", (270 * len(ims), 480))
    for i, im in enumerate(ims): sh.paste(im, (270 * i, 0))
    sh.save("st_series_card.jpg", quality=88)
