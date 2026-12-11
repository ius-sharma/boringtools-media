"""Series card for "Boring But Useful" (growth rule G4).

Identical on every reel so it is recognisable with sound off: full-frame navy panel,
orange stacked "BORING / BUT / USEFUL" wordmark, same size and position, ~1.2 s on screen.
DO NOT EDIT: every reel must use this file unchanged.

Use as a scene in a Reel:  (series_scene(t0), t0, t0 + SERIES_DUR)
where t0 = start time of the word "Welcome" in "Welcome to Boring But Useful."
"""
from reels_lib import *

SERIES_DUR = 1.2
NAVY_RGB = (15, 23, 42)
_LINES = [("BORING", 760), ("BUT", 920), ("USEFUL", 1080)]
_SIZE = 170
_FONT = "InterDisplay-Black.otf"


def series_card(L, t, t0):
    """Draw the series card onto layer L at time t (card starts at t0)."""
    a_in = eo(prog(t, t0, t0 + 0.15))
    a_out = 1 - prog(t, t0 + SERIES_DUR - 0.15, t0 + SERIES_DUR)
    a = min(a_in, a_out)
    if a <= 0:
        return
    panel = Image.new("RGBA", (W, H), NAVY_RGB + (int(255 * a),))
    L.alpha_composite(panel)
    for i, (word, y) in enumerate(_LINES):
        p = eback(prog(t, t0 + 0.04 * i, t0 + 0.04 * i + 0.3), 1.2)
        lab_text(L, word, 540, y, _SIZE, ORANGE, _FONT, alpha=a * min(1, max(0, p)), scale=lerp(0.85, 1, min(1, p)))
    lab_text(L, "a BoringTools series", 540, 1230, 46, GREY, "Inter-SemiBold.otf", alpha=a)


def series_scene(t0):
    def scene(t, L):
        series_card(L, t, t0)
    scene.__name__ = "series_scene"
    return scene


if __name__ == "__main__":
    # python3 series_card.py  -> writes st_series_card.jpg preview
    s = series_scene(0.0)
    ims = []
    for x in (0.1, 0.4, 0.8, 1.1):
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); s(x, L)
        ims.append(composite(background({'dark': 1}, 0), [L]).resize((270, 480)))
    sh = Image.new("RGB", (270 * len(ims), 480))
    for i, im in enumerate(ims): sh.paste(im, (270 * i, 0))
    sh.save("st_series_card.jpg", quality=88)
