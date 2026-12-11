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
                col=ACCENT, label_size=78, pad=(70, 30), box_t=None, box_dur=0.9, framed=True, start=0):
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
    if framed:
        r = grow_box(L, box, prog(t, bt, bt + box_dur), k)
        if r is None:
            return
    else:
        r = box                                         # unframed: same slot count, no guide box
        if t < bt:
            return
    # slot-style count
    v = start + (val - start) * _ease_count(prog(t, t0, t1))
    up = val >= start
    if up:
        c = int(v); f = v - c; nxt = c + 1
        if c >= val: c, f = val, 0.0
    else:
        c = int(np.ceil(v)); f = c - v; nxt = c - 1
        if c <= val: c, f = val, 0.0
    S = (box[3] - box[1]) * 0.95                        # slide distance = box height
    ty = cy - size * 0.115
    tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for value, dy in ((c, -f * S), (nxt, (1 - f) * S)):
        if (up and value > val) or (not up and value < val) or abs(dy) >= S:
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
            ly = box[3] + (90 if framed else 10) + label_size * 0.75   # below the guide-line ends
            stext(L, label, 540, ly,
                  label_size, INK, "InterDisplay-Bold.otf", alpha=p * k, blur=(1 - p) * 8)


# ---------- emphasis without the box ----------
SERIF_I = "InstrumentSerif-Italic.ttf"   # contrast font for the ONE emphasised word (accent colour, own line)


def marker(L, rect, frac=1.0, alpha=1.0, col=(255, 170, 110), opacity=0.55):
    """Highlighter-pen swipe behind text, drawn left -> right (frac 0..1)."""
    if frac <= 0 or alpha <= 0:
        return
    x0, y0, x1, y1 = rect
    xe = x0 + (x1 - x0) * frac
    m = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(m).rounded_rectangle((x0, y0, xe, y1), 10, fill=col + (int(255 * opacity * alpha),))
    L.alpha_composite(m)


def strike(L, x0, x1, y, frac=1.0, alpha=1.0, width=14, col=ACCENT):
    """Clean typographic strike-through drawn left -> right."""
    if frac <= 0:
        return
    d = ImageDraw.Draw(L)
    d.rounded_rectangle((x0, y - width / 2, x0 + (x1 - x0) * frac, y + width / 2), width // 2,
                        fill=col[:3] + (int(255 * alpha),))


def gbutton(L, cx, cy, text, size=54, alpha=1.0, press=0.0, w=None):
    """Main call-to-action button for video: orange gradient, soft radius (not a pill), no border, glossy top,
    soft coloured shadow. press 0..1 squashes it slightly (click)."""
    if alpha <= 0:
        return
    tw = text_w(text, "InterDisplay-Bold.otf", size)
    bw = int(w or tw + 150); bh = int(size * 2.3); r = int(bh * 0.28)
    B = Image.new("RGBA", (bw + 200, bh + 200), (0, 0, 0, 0))
    sh = Image.new("RGBA", B.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((110, 125, 90 + bw, 115 + bh), r, fill=(234, 88, 12, 110))
    B.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22)))
    g = vgrad(bw, bh, (255, 154, 72, 255), (226, 72, 8, 255))
    g.putalpha(rr_mask(bw, bh, r))
    B.alpha_composite(g, (100, 100))
    gl = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    ImageDraw.Draw(gl).rounded_rectangle((3, 3, bw - 3, bh // 2), r, fill=(255, 255, 255, 46))
    B.alpha_composite(gl, (100, 100))
    d = ImageDraw.Draw(B)
    d.text((100 + bw / 2, 100 + bh / 2 + 4), text, font=font("InterDisplay-Bold.otf", size), fill=(0, 0, 0, 40), anchor="mm")
    d.text((100 + bw / 2, 100 + bh / 2), text, font=font("InterDisplay-Bold.otf", size), fill=(255, 255, 255, 255), anchor="mm")
    place(L, B, cx, cy, alpha=alpha, scale=1 - 0.05 * press)


@functools.lru_cache(4)
def _cursor_img(s):
    c = Image.new("RGBA", (int(80 * s) + 40, int(110 * s) + 40), (0, 0, 0, 0))
    pts = [(0, 0), (0, 78), (20, 60), (34, 92), (48, 86), (34, 55), (60, 55)]
    pts = [(20 + x * s, 20 + y * s) for x, y in pts]
    shd = Image.new("RGBA", c.size, (0, 0, 0, 0))
    ImageDraw.Draw(shd).polygon([(x + 3, y + 5) for x, y in pts], fill=(0, 0, 0, 90))
    c.alpha_composite(shd.filter(ImageFilter.GaussianBlur(4)))
    d = ImageDraw.Draw(c)
    d.polygon(pts, fill=(255, 255, 255, 255))
    d.line(pts + [pts[0]], fill=(15, 23, 42, 255), width=max(3, int(4 * s)), joint="curve")
    return c


def cursor(L, x, y, s=1.3, alpha=1.0, click=0.0):
    """Small arrow cursor with its tip at (x, y). click 0..1 shows a ripple ring at the tip."""
    if alpha <= 0:
        return
    if 0 < click < 1:   # ripple drawn on its own layer, then composited (never punches holes in what's below)
        R = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        r = 20 + 50 * click
        ImageDraw.Draw(R).ellipse((x - r, y - r, x + r, y + r), outline=(234, 88, 12, int(200 * (1 - click))), width=5)
        L.alpha_composite(R)
    im = _cursor_img(s)
    L.alpha_composite(im if alpha >= 1 else scene_xform(im, alpha=alpha), (int(x - 20), int(y - 20)))


# ---------- word-by-word line with shadow (light style) ----------
def swords(L, words, t, cx, cy, size, fname="InterDisplay-Bold.otf", color=INK, gap=0.28, styles=None, out=None, dur=0.34):
    """Words reveal one by one in sync with the voice (blur-in + rise), each with the house shadow.
    words: [(text, start_time)], styles: {index: (fname, size, color)}, out: (t0, t1) blur-out."""
    styles = styles or {}
    specs = []
    for i, (w, ts) in enumerate(words):
        fn, sz, col = styles.get(i, (fname, size, color))
        specs.append((w, ts, fn, sz, col, text_w(w, fn, sz)))
    space = size * gap
    total = sum(s[5] for s in specs) + space * (len(specs) - 1)
    x = cx - total / 2
    ko, kb, ky = 1.0, 0.0, 0.0
    if out:
        po = eio(prog(t, *out)); ko, kb, ky = 1 - po, 16 * po, -26 * po
    for w, ts, fn, sz, col, wl in specs:
        p = eo(prog(t, ts, ts + dur))
        if p > 0 and ko > 0:
            stext(L, w, x + wl / 2, cy + (1 - p) * 24 + ky + (size - sz) * 0.33, sz, col, fn,
                  alpha=p * ko, blur=(1 - p) * 12 + kb, scale=lerp(0.93, 1, p))
        x += wl + space


_CUR = None


def _frame_cur(fi):
    return _CUR.frame(fi)


class LightReel:
    """Reel renderer on the paper background. scenes: [(fn(t, L), start, end)].
    Each scene gets a gentle 2.5% push while on screen and leaves with blur + scale + fade (0.4 s)."""
    def __init__(s, scenes, dur, nopush=()):
        s.scenes, s.dur, s.nopush, s.N = scenes, dur, nopush, int(dur * FPS)

    def frame(s, fi):
        t = fi / FPS
        layers = []
        for fn, a, b in s.scenes:
            if not (a - 0.01 <= t <= b + 0.42):
                continue
            Lr = Image.new("RGBA", (W, H), (0, 0, 0, 0)); fn(t, Lr)
            x = eio(prog(t, b - 0.02, b + 0.4))
            push = 1.0 if fn in s.nopush else 1 + 0.025 * prog(t, a, b)
            if x > 0 or push > 1.001:
                Lr = scene_xform(Lr, scale=push + 0.1 * x, blur=20 * x, alpha=1 - x)
            layers.append(Lr)
        return composite(background({'paper': 1}, fi), layers).tobytes()

    def render(s, out):
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                               "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                               "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        global _CUR
        _CUR = s                      # workers are forked and read it; avoids pickling closures
        with Pool(4) as pool:
            for b in pool.imap(_frame_cur, range(s.N), chunksize=4):
                ff.stdin.write(b)
        ff.stdin.close(); ff.wait()

    def stills(s, ts, out, w=270):
        h = int(w * 16 / 9)
        ims = [Image.frombytes("RGB", (W, H), s.frame(int(float(x) * FPS))).resize((w, h)) for x in ts]
        sh = Image.new("RGB", (w * len(ims), h))
        for i, im in enumerate(ims): sh.paste(im, (w * i, 0))
        sh.save(out, quality=88)

    def cli(s, name):
        if sys.argv[1] == "stills": s.stills(sys.argv[2:], f"st_{name}.jpg")
        else: s.render(sys.argv[2])
