"""Shared pieces for BoringTools voiced reels (navy/orange)."""
import sys, subprocess, functools
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from mg import *

WHITE = (255, 255, 255, 255); ORANGE = (255, 140, 66, 255); NAVY = (15, 23, 42, 255)
RED = (234, 88, 12, 255); SOFT = (255, 186, 140, 255); GREY = (203, 213, 225, 255); SLATE = (51, 65, 85, 255)
SH = os.path.join(ROOT, "screenshots", "page-2026-12-04T09-")

def tint(im):
    a = np.asarray(im.convert("RGB"), np.float32) / 255
    inv = 1 - a.mean(axis=2, keepdims=True)
    rgb = np.concatenate([0.06 + inv*0.86, 0.09 + inv*0.84, 0.17 + inv*0.76], axis=2)
    sat = a.max(axis=2, keepdims=True) - a.min(axis=2, keepdims=True)
    k = np.clip(sat*2.2, 0, 1)
    return Image.fromarray(((rgb*(1-k) + a*k)*255).clip(0, 255).astype(np.uint8))

@functools.lru_cache(16)
def shot(name, crop, w, dark=True, r=22):
    im = Image.open(SH + name + ".png").convert("RGB").crop(crop)
    im = im.resize((im.width*2, im.height*2), Image.LANCZOS)
    h = int(im.height * w / im.width); im = im.resize((w, h), Image.LANCZOS)
    tile = (tint(im) if dark else im).convert("RGBA")
    tile.putalpha(rr_mask(w, h, r))
    card = dark_card(w + 40, h + 40, 30).copy()
    card.alpha_composite(tile, (100, 100))
    return card

def lab_text(L, s, x, y, size=40, color=WHITE, fname="Inter-SemiBold.otf", alpha=1, anchor="c", blur=0, scale=1):
    if alpha > 0: place(L, text_img(s, fname, size, color), x, y, alpha=alpha, anchor=anchor, blur=blur, scale=scale)

def pop_in(t, t0, d=0.35, s=1.3): return eback(prog(t, t0, t0 + d), s)

def gpill(L, cx, cy, text, size, p, top=(255, 150, 84, 240), bot=(228, 82, 8, 240), color=WHITE, pad=90, h=None):
    if p <= 0: return
    h = h or int(size*1.9)
    pw = int(text_w(text, "InterDisplay-Bold.otf", size) + pad)
    sc = lerp(0.6, 1, p); a = min(1, p)
    place(L, glass(pw, h, h//2, top=top, bot=bot, glow_a=80), cx, cy, scale=sc, alpha=a)
    place(L, text_img(text, "InterDisplay-Bold.otf", size, color), cx, cy - 4, scale=sc, alpha=a)

def type_pill(L, t, text, show, grow, typing, up, kicker=None, size=56, width=660):
    """Glass search pill that types the tool name, then rises to header. Returns nothing."""
    a = prog(t, show, show + 0.15)
    if a <= 0: return
    g = eback(prog(t, *grow), 1.2); u = eio(prog(t, *up))
    cx, cy = 540, lerp(900, 360, u); sc = lerp(1, 0.86, u)
    if kicker is not None:
        k = eo(prog(t, kicker, kicker + 0.35)) * (1 - eio(prog(t, up[0] - 0.1, up[0] + 0.2)))
        if k > 0: lab_text(L, "boringtools", cx, cy - 115, 40, GREY, "Inter-Medium.otf", alpha=k, blur=(1-k)*10)
    w = int(max(lerp(130, width, g), 130))
    place(L, glass(w, 130, 65), cx, cy, scale=sc, alpha=a)
    n = int(len(text) * prog(t, *typing)); s = text[:n]
    x0 = cx - (width/2 - 100)*sc
    tw = text_w(s, "Inter-Medium.otf", size) if s else 0
    if s: place(L, text_img(s, "Inter-Medium.otf", size, WHITE), x0 + tw*sc/2, cy - 3*sc, scale=sc, alpha=a)
    if t > grow[1] and ((int(t*2.4) % 2 == 0) or typing[0] - 0.05 < t < typing[1] + 0.05):
        place(L, Image.new("RGBA", (6, 62), (255, 255, 255, 235)), x0 + tw*sc + 10*sc, cy - 2*sc, scale=sc, alpha=a)

def row(L, cx, cy, p, label, w=820, h=140):
    place(L, glass(w, h, 30, top=(44, 58, 92, 230), bot=(18, 26, 48, 238), border=80, glow_a=70),
          cx, cy, alpha=p, blur=(1-p)*12)
    tx = cx - w/2 + 70
    place(L, glass(96, 96, 22), tx, cy, alpha=p)
    lab_text(L, label, tx, cy - 3, 40, WHITE, "InterDisplay-Bold.otf", alpha=p)
    return tx + 80

def bar(L, x0, cy, f, p, bw=520):
    trk = Image.new("RGBA", (bw, 16), (0, 0, 0, 0)); d = ImageDraw.Draw(trk)
    d.rounded_rectangle((0, 0, bw-1, 15), 8, fill=(255, 255, 255, 50))
    if f > 0: d.rounded_rectangle((0, 0, max(16, int(bw*f)), 15), 8, fill=(255, 245, 246, 255))
    place(L, trk, x0, cy, alpha=p, anchor="l")

def dot(color, d=40):
    im = Image.new("RGBA", (d*3, d*3), (0, 0, 0, 0))
    ImageDraw.Draw(im).ellipse((d, d, 2*d, 2*d), fill=color)
    g = im.filter(ImageFilter.GaussianBlur(d*0.35)); g.alpha_composite(im); return g

def ripple(L, t, t0, x, y, color=(255, 255, 255)):
    r = prog(t, t0, t0 + 0.5)
    if 0 < r < 1:
        d = int(lerp(30, 150, eo(r)))
        ring = Image.new("RGBA", (d + 10, d + 10), (0, 0, 0, 0))
        ImageDraw.Draw(ring).ellipse((5, 5, d + 4, d + 4), outline=color + (int(220*(1-r)),), width=5)
        place(L, ring, x, y)

def light_scene(L, t, free_t, signup_t, extra=None):
    word_line(L, [("free.", free_t)], t, 540, 860, 140, fname="InterDisplay-Black.otf", color=RED)
    gpill(L, 540, 1035, "no signup", 70, eback(prog(t, signup_t, signup_t + 0.4), 1.3),
          top=(255, 140, 66, 255), bot=(226, 76, 6, 255))
    ripple(L, t, signup_t + 0.45, 700, 1075)
    if extra: extra(L, t)

def end_card(L, t, t0, sub_words, link_t):
    p = eo(prog(t, t0, t0 + 0.45))
    if p > 0:
        place(L, text_img("BoringTools", "InterDisplay-Black.otf", 132, NAVY), 540, 900, alpha=p,
              blur=(1-p)*16, scale=lerp(0.94, 1, p))
    word_line(L, sub_words, t, 540, 1040, 56, fname="Inter-Medium.otf", color=SLATE)
    q = eback(prog(t, link_t, link_t + 0.35), 1.4)
    if q > 0:
        lab_text(L, "link in bio", 520, 1150, 46, SLATE, alpha=min(1, q))
        place(L, dot((255, 107, 26, 255), 36), 662, 1152, scale=q)

@functools.lru_cache(8)
def sphere(d, base, rim=(255, 107, 26), bands=None):
    """Stylised planet: lit gradient sphere with orange rim light, optional bands."""
    S = d*2
    y, x = np.mgrid[0:S, 0:S].astype(np.float32)
    nx, ny = (x - S/2)/(S/2), (y - S/2)/(S/2); rr = np.sqrt(nx**2 + ny**2)
    inside = rr <= 1
    nz = np.sqrt(np.clip(1 - rr**2, 0, 1))
    light = np.clip(-0.45*nx - 0.55*ny + 0.7*nz, 0, 1)
    col = np.array(base, np.float32)[None, None, :] * (0.25 + 0.95*light[..., None])
    if bands:
        b = np.sin(ny*bands*np.pi)*0.5 + 0.5
        col = col*(0.8 + 0.25*b[..., None])
    rim_k = np.clip((rr - 0.78)/0.22, 0, 1)**2 * np.clip(nx*0.6 + ny*0.8 + 0.3, 0, 1)
    col = col*(1 - rim_k[..., None]) + np.array(rim, np.float32)*rim_k[..., None]
    a = np.clip((1 - rr)*S*0.5, 0, 1) * 255
    im = Image.fromarray(np.dstack([col.clip(0, 255), a]).astype(np.uint8), "RGBA").resize((d, d), Image.LANCZOS)
    glow = Image.new("RGBA", (d + 160, d + 160), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((80, 80, 80 + d, 80 + d), fill=rim + (90,))
    glow = glow.filter(ImageFilter.GaussianBlur(40)); glow.alpha_composite(im, (80, 80))
    return glow

class Reel:
    def __init__(s, scenes, dur, light, white, nopush=()):
        s.scenes, s.dur, s.light, s.white, s.nopush = scenes, dur, light, white, nopush
        s.N = int(dur*FPS)
    def frame(s, fi):
        t = fi / FPS
        lt = eio(prog(t, *s.light)); wt = eio(prog(t, *s.white))
        bgw = {'dark': 1 - lt, 'light': lt*(1 - wt), 'white': wt}
        layers = []
        for fn, a, b in s.scenes:
            if not (a - 0.01 <= t <= b + 0.45): continue
            L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); fn(t, L)
            x = eio(prog(t, b - 0.05, b + 0.4))
            push = 1.0 if fn in s.nopush else 1 + 0.025*prog(t, a, b)
            if x > 0 or push > 1.001:
                L = scene_xform(L, scale=push + 0.12*x, blur=22*x, alpha=1 - x)
            layers.append(L)
        return composite(background(bgw, fi), layers).tobytes()
    def render(s, out):
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                               "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                               "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        with Pool(4) as pool:
            for b in pool.imap(s.frame, range(s.N), chunksize=4): ff.stdin.write(b)
        ff.stdin.close(); ff.wait()
    def stills(s, ts, out):
        ims = [Image.frombytes("RGB", (W, H), s.frame(int(float(x)*FPS))).resize((270, 480)) for x in ts]
        sh = Image.new("RGB", (270*len(ims), 480))
        for i, im in enumerate(ims): sh.paste(im, (270*i, 0))
        sh.save(out, quality=88)
    def cli(s, name):
        if sys.argv[1] == "stills": s.stills(sys.argv[2:], f"st_{name}.jpg")
        else: s.render(sys.argv[2])
