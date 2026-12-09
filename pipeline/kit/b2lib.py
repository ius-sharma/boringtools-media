from reels_lib import *
import reels_lib

def shot10(name, crop, w):
    old = reels_lib.SH; reels_lib.SH = os.path.join(ROOT, "screenshots", "page-2026-12-04T10-")
    try: return shot(name, crop, w)
    finally: reels_lib.SH = old

def counter(L, t, val, t0, t1, cx, cy, size, col=ORANGE, fmt="{:,}", show=(0.0, 0.25), out=None, fname="InterDisplay-Black.otf"):
    p = eo(prog(t, *show))
    if p <= 0: return
    k = 1 - eio(prog(t, *out)) if out else 1
    if k <= 0: return
    v = val * eio(prog(t, t0, t1))
    s = fmt.format(int(round(v))) if "{:," in fmt or "{}" in fmt else fmt.format(v)
    lab_text(L, s, cx, cy, size, col, fname, alpha=p*k, blur=(1-p)*12 + (1-k)*18, scale=lerp(1.2, 1, p))

def vrow(L, t, tt, cy, lab, val, col=WHITE, w=840, h=140, vsize=64):
    p = eo(prog(t, tt, tt + 0.45))
    if p <= 0: return 0
    cx = lerp(470, 540, p)
    place(L, glass(w, h, 32, top=(44, 58, 92, 230), bot=(18, 26, 48, 238), border=80, glow_a=70), cx, cy, alpha=p, blur=(1-p)*12)
    lab_text(L, lab, cx - w/2 + 60, cy - 3, 42, GREY, "Inter-Medium.otf", alpha=p, anchor="l")
    if val: lab_text(L, val, cx + w/2 - 60, cy - 3, vsize, col, "InterDisplay-Bold.otf", alpha=p, anchor="r")
    return p

def pill_row(L, t, items, cy, size=52, gap=34, dark=False):
    """items: list of (text, t0). Pills laid out centred in one row, each pops at its time."""
    ws = [text_w(s, "InterDisplay-Bold.otf", size) + 90 for s, _ in items]
    total = sum(ws) + gap*(len(ws) - 1); x = 540 - total/2
    for (s, t0), w in zip(items, ws):
        p = eback(prog(t, t0, t0 + 0.4), 1.3)
        if dark: gpill(L, x + w/2, cy, s, size, p, top=(44, 58, 92, 235), bot=(18, 26, 48, 240))
        else: gpill(L, x + w/2, cy, s, size, p)
        x += w + gap

def ring(L, t, cx, cy, d, frac, alpha=1, width=22, col=(255, 140, 66)):
    if alpha <= 0: return
    S = d + 80; im = Image.new("RGBA", (S*2, S*2), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    bb = (80, 80, 80 + d*2, 80 + d*2)
    dr.ellipse(bb, outline=(255, 255, 255, 40), width=width*2)
    if frac > 0.002: dr.arc(bb, -90, -90 + 360*frac, fill=col + (255,), width=width*2)
    im = im.resize((S, S), Image.LANCZOS)
    g = im.filter(ImageFilter.GaussianBlur(14)); g.alpha_composite(im)
    place(L, g, cx, cy, alpha=alpha)
