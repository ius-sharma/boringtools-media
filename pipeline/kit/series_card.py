"""Series ident for "Boring But Useful" (growth rule G4).

Identical on every reel so it is recognisable with sound off. Editor's design (11 Dec 2026):
no full-screen card; two lines BORING BUT (ink) / USEFUL (deep orange) with a 50% soft text shadow, on the light
'paper' background, inside a dashed "selection box" whose lines run past the corners on every side
(design-tool guide lines), with small square corner handles. Box opens over 1.2 s; ~2 s on screen.
DO NOT EDIT per reel: every reel must use this file unchanged.

Use as a scene in a Reel:  (series_scene(t0), t0, t0 + SERIES_DUR)
where t0 = start time of the word "Welcome" in "Welcome to Boring But Useful."
"""
from light import *

SERIES_DUR = 2.0                      # editor: give the box time to open (box 1.2 s)
BOX_DUR = 1.2
_LINES = [("BORING BUT", 885, INK), ("USEFUL", 1015, ACCENT)]   # never more than 2 lines
_SIZE = 116
_FONT = "InterDisplay-Black.otf"
_BOX = (170, 800, 910, 1100)          # x0, y0, x1, y1 of the dashed selection box
_EXT = 90                             # how far each line runs past the corners (see light.guide_box)


def series_card(L, t, t0):
    """Draw the series ident onto layer L at time t (ident starts at t0).
    One vertex at the centre splits into the 4 corners; the words are revealed inside the box as it grows."""
    a = 1 - prog(t, t0 + SERIES_DUR - 0.18, t0 + SERIES_DUR)
    if a <= 0 or t < t0:
        return
    r = grow_box(L, _BOX, prog(t, t0, t0 + BOX_DUR), a, _EXT)
    tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for i, (word, y, col) in enumerate(_LINES):
        p = eo(prog(t, t0 + 0.15 + 0.12 * i, t0 + 1.05 + 0.12 * i))
        stext(tmp, word, 540, y, _SIZE, col, _FONT, alpha=a * max(p, 0.001), blur=(1 - p) * 8)
    clip_to(L, tmp, r)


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
