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


def grow_box(L, box, p, alpha, ext=90):
    """Animated guide box: one vertex appears at the box centre, splits into 4 vertices that travel out to the
    4 corners (p 0..1), dragging the dashed edges with them; the guide lines then run past the corners.
    Returns the current rectangle (use it to reveal content with `clip_to`)."""
    if alpha <= 0 or p <= 0:
        return None
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    g = eback(clamp(p / 0.8), 1.15)                    # corners travel out with a tiny overshoot
    r = (lerp(cx, x0, g), lerp(cy, y0, g), lerp(cx, x1, g), lerp(cy, y1, g))
    e = ext * eo(prog(p, 0.6, 1.0))                     # guides extend after the box has opened
    d = ImageDraw.Draw(L)
    col = GUIDE_COL + (int(255 * alpha),)
    rx0, ry0, rx1, ry1 = r
    if rx1 - rx0 > 2:
        _dashed(d, (rx0 - e, ry0), (rx1 + e, ry0), 1, col)
        _dashed(d, (rx1 + e, ry1), (rx0 - e, ry1), 1, col)
    if ry1 - ry0 > 2:
        _dashed(d, (rx1, ry0 - e), (rx1, ry1 + e), 1, col)
        _dashed(d, (rx0, ry1 + e), (rx0, ry0 - e), 1, col)
    h = _HANDLE * eback(clamp(p / 0.25), 1.6)            # the vertex pops in first, then splits
    for vx, vy in ((rx0, ry0), (rx1, ry0), (rx1, ry1), (rx0, ry1)):
        d.rectangle((vx - h / 2, vy - h / 2, vx + h / 2, vy + h / 2), fill=(255, 255, 255, int(255 * alpha)),
                    outline=col, width=4)
    return r


def clip_to(L, tmp, rect, grow=0):
    """Composite layer `tmp` onto L, keeping only what is inside `rect` (expanded by `grow` px)."""
    if rect is None:
        return
    m = Image.new("L", (W, H), 0)
    x0, y0, x1, y1 = rect
    ImageDraw.Draw(m).rectangle((x0 - grow, y0 - grow, x1 + grow, y1 + grow), fill=255)
    tmp.putalpha(ImageChops.multiply(tmp.getchannel("A"), m))
    L.alpha_composite(tmp)


def _ease_count(x):
    return 1 - (1 - x) ** 4        # fast start, the last few values slide in one by one


def hero_number(L, t, val, t0, t1, label=None, cy=860, size=300, fmt="{:,}", label_t=None, out=None,
                col=ACCENT, label_size=78, pad=(70, 30), box_t=None, box_dur=0.9):
    """Big number centred on screen inside the animated dashed guide box.
    - Box: one vertex at the centre splits into 4 corners (from box_t, default t0-0.3, box_dur 0.9 s: give it time, never < 0.7 s); the number is
      revealed inside the box as it grows.
    - Count 0 -> val between t0 and t1, slot style: each new value slides up from the bottom of the box, blurred,
      and sharpens as it reaches the centre; the old value slides out through the top, blurring.
    - Optional one-line label underneath (2 lines max in total).
    The box is sized to the FINAL number so it never jitters."""
    k = 1 - eio(prog(t, *out)) if out else 1
    if k <= 0:
        return
    bt = t0 - 0.3 if box_t is None else box_t
    final = fmt.format(val)
    fw = text_w(final, "InterDisplay-Black.otf", size)
    ch = size * 0.73                                   # cap height of Inter Display Black
    box = (540 - fw / 2 - pad[0], cy - ch / 2 - pad[1] - 8, 540 + fw / 2 + pad[0], cy + ch / 2 + pad[1] - 8)
    r = grow_box(L, box, prog(t, bt, bt + box_dur), k)
    if r is None:
        return
    # slot-style count
    v = val * _ease_count(prog(t, t0, t1))
    c = int(v); f = v - c
    if c >= val:
        c, f = val, 0.0
    S = (box[3] - box[1]) * 0.95                        # slide distance = box height
    ty = cy - size * 0.115
    tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for value, dy in ((c, -f * S), (c + 1, (1 - f) * S)):
        if value > val or abs(dy) >= S:
            continue
        q = abs(dy) / S                                 # 0 at the centre, 1 at the box edge
        stext(tmp, fmt.format(value), 540, ty + dy, size, col, "InterDisplay-Black.otf",
              alpha=(1 - q) ** 1.3, blur=q * 16)
    clip_to(L, tmp, (box[0] + 6, box[1] + 6, box[2] - 6, box[3] - 6) if r == box else
            (max(r[0], box[0] + 6), max(r[1], box[1] + 6), min(r[2], box[2] - 6), min(r[3], box[3] - 6)))
    if label:
        lt = label_t if label_t is not None else t1
        p = eo(prog(t, lt, lt + 0.35))
        if p > 0:
            stext(L, label, 540, box[3] + 90 + label_size * 0.75,   # below the guide-line ends
                  label_size, INK, "InterDisplay-Bold.otf", alpha=p * k, blur=(1 - p) * 8)
