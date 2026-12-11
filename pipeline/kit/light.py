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


# ---------- dashed selection box (shared look with the series ident) ----------
GUIDE_COL = (234, 88, 12)
_DASH, _GAP, _LW, _HANDLE = 20, 13, 4, 24


def _dashed(d, a, b, frac, col):
    (ax, ay), (bx, by) = a, b
    n = abs(bx - ax) + abs(by - ay)
    ux, uy = (bx - ax) / n, (by - ay) / n
    lim, s = n * frac, 0.0
    while s < lim:
        e = min(s + _DASH, lim)
        d.line((ax + ux * s, ay + uy * s, ax + ux * e, ay + uy * e), fill=col, width=_LW)
        s += _DASH + _GAP


def guide_box(L, box, frac, alpha, handles=1.0, ext=90):
    """Dashed box whose 4 lines run `ext` px past the corners (design-tool guides), with square corner handles.
    frac 0..1 draws the lines on; handles 0..1 pops the corner squares."""
    if alpha <= 0:
        return
    x0, y0, x1, y1 = box
    d = ImageDraw.Draw(L)
    col = GUIDE_COL + (int(255 * alpha),)
    if frac > 0:
        _dashed(d, (x0 - ext, y0), (x1 + ext, y0), frac, col)
        _dashed(d, (x1, y0 - ext), (x1, y1 + ext), frac, col)
        _dashed(d, (x1 + ext, y1), (x0 - ext, y1), frac, col)
        _dashed(d, (x0, y1 + ext), (x0, y0 - ext), frac, col)
    if handles > 0:
        h = _HANDLE * handles
        for cx, cy in ((x0, y0), (x1, y0), (x1, y1), (x0, y1)):
            d.rectangle((cx - h / 2, cy - h / 2, cx + h / 2, cy + h / 2), fill=(255, 255, 255, int(255 * alpha)),
                        outline=col, width=4)


def hero_number(L, t, val, t0, t1, label=None, cy=860, size=300, fmt="{:,}", label_t=None, out=None,
                col=ACCENT, label_size=78, pad=(70, 30)):
    """Big number centred on screen inside a dashed guide box, counting from 0 to `val` between t0 and t1,
    with an optional one-line label underneath (never more than 2 lines in total).
    The box is sized to the FINAL number so it doesn't jitter while counting."""
    k = 1 - eio(prog(t, *out)) if out else 1
    if k <= 0:
        return
    a = eo(prog(t, t0 - 0.2, t0)) * k          # fully visible from t0 (frame 0 must read)
    if a <= 0:
        return
    final = fmt.format(val)
    fw = text_w(final, "InterDisplay-Black.otf", size)
    # visual box around the digits (cap height ≈ 0.73 em for Inter Display Black)
    ch = size * 0.73
    box = (540 - fw / 2 - pad[0], cy - ch / 2 - pad[1] - 8, 540 + fw / 2 + pad[0], cy + ch / 2 + pad[1] - 8)
    guide_box(L, box, eio(prog(t, t0, t0 + 0.5)), a, eback(prog(t, t0 + 0.4, t0 + 0.65), 1.4))
    v = int(round(val * eio(prog(t, t0, t1))))
    land = eback(prog(t, t1 - 0.05, t1 + 0.25), 2.0) if t >= t1 - 0.05 else 0
    sc = 1 + 0.06 * (1 - land) * (t >= t1 - 0.05)
    stext(L, fmt.format(v), 540, cy - size * 0.115, size, col, "InterDisplay-Black.otf", alpha=a, scale=sc)
    if label:
        lt = label_t if label_t is not None else t1
        p = eo(prog(t, lt, lt + 0.35))
        if p > 0:
            stext(L, label, 540, box[3] + 90 + label_size * 0.75,   # below the guide-line ends
                  label_size, INK, "InterDisplay-Bold.otf",
                  alpha=p * k, blur=(1 - p) * 8)
