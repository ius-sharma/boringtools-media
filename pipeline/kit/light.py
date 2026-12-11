"""Light house style (editor's direction, 11 Dec 2026).

- Background 'paper': white with a subtle gradient that reaches ~10% black at the edges.
- Text: dark ink on top, with a tight drop shadow at 50% opacity (small blur, ~3% of text size).
- Text blocks are never more than 2 lines.
- Accent: deep orange (better contrast on white than the old light orange).
Import with `from light import *` after `from reels_lib import *` / `from b2lib import *`.
"""
from reels_lib import *

INK = (15, 23, 42, 255)          # main text
INK2 = (71, 85, 105, 255)        # secondary text
ACCENT = (234, 88, 12, 255)      # deep orange, accent only
PAPER_EDGE = (229, 229, 230)     # ~10% black


def _register_paper():
    b = bgs()
    if 'paper' not in b:
        b['paper'] = radial((246, 246, 247), PAPER_EDGE, (255, 255, 255), cx=0.5, cy=0.42, gs=0.75)
_register_paper()


@functools.lru_cache(512)
def _shadow_img(s, fname, size, blur, opacity):
    im = text_img(s, fname, size, (0, 0, 0, 255))
    pad = int(blur * 3)
    big = Image.new("RGBA", (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
    big.paste(im, (pad, pad))
    big = big.filter(ImageFilter.GaussianBlur(blur))
    big.putalpha(big.getchannel("A").point(lambda v: int(v * opacity)))
    return big


def stext(L, s, x, y, size=60, color=INK, fname="Inter-SemiBold.otf", alpha=1, anchor="c", blur=0, scale=1,
          sh_opacity=0.5, sh_blur=None, sh_dy=None):
    """Text with a soft drop shadow (50% opacity by default)."""
    if alpha <= 0:
        return
    sb = sh_blur if sh_blur is not None else max(1.5, size * 0.03)   # tight shadow, not a glow
    dy = sh_dy if sh_dy is not None else max(2, size * 0.035)
    sh = _shadow_img(s, fname, size, round(sb, 1), sh_opacity)
    # shadow image is padded on all sides by 3*blur; anchor-correct for l/r
    off = {"c": 0, "l": -int(sb * 3), "r": int(sb * 3)}[anchor]
    place(L, sh, x + off * scale, y + dy, alpha=alpha, anchor=anchor, blur=blur, scale=scale)
    place(L, text_img(s, fname, size, color), x, y, alpha=alpha, anchor=anchor, blur=blur, scale=scale)
