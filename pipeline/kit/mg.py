"""Motion-graphics toolkit in the style of Ayush's reference (maroon glass UI,
word-by-word blur-in text, no hard cuts). PIL + numpy, 1080x1920."""
import math, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

W, H, FPS = 1080, 1920, 30
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FD = os.path.join(ROOT, "fonts") + "/"

@functools.lru_cache(None)
def font(name, size):
    return ImageFont.truetype(FD + name, size)

# ---------- timing ----------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def prog(t, a, b): return clamp((t - a) / (b - a)) if b > a else float(t >= a)
def eo(x): return 1 - (1 - x) ** 3                       # ease out cubic
def eio(x): return 4*x**3 if x < .5 else 1 - (-2*x + 2)**3 / 2
def eback(x, s=1.5):
    x -= 1
    return x*x*((s+1)*x + s) + 1
def lerp(a, b, x): return a + (b - a) * x

# ---------- backgrounds ----------
def radial(c_top, c_bot, c_glow, cx=0.5, cy=0.62, gs=0.55):
    """Vertical gradient (top->bottom) with a soft glow spot, like the reference."""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    v = (y / H)[..., None] ** 1.3
    base = np.array(c_top, np.float32)*(1-v) + np.array(c_bot, np.float32)*v
    d = np.sqrt(((x - cx*W)/W*0.55)**2 + ((y - cy*H)/H)**2) / gs
    g = np.clip(1 - d, 0, 1)[..., None] ** 2
    return base*(1-g*0.6) + np.array(c_glow, np.float32)*g*0.6

BG = {}
def bgs():
    if not BG:
        BG['dark'] = radial((6, 10, 22), (22, 32, 60), (34, 48, 86))
        BG['light'] = radial((250, 214, 192), (255, 240, 230), (255, 246, 238), cy=0.45)
        BG['white'] = radial((236, 239, 244), (251, 252, 253), (255, 255, 255), cy=0.45)
        rng = np.random.default_rng(7)
        BG['grain'] = [rng.normal(0, 3.2, (H, W, 1)).astype(np.float32) for _ in range(4)]
    return BG

def background(weights, fi):
    b = bgs()
    acc = np.zeros((H, W, 3), np.float32)
    for k, w in weights.items():
        if w > 0: acc += b[k] * w
    acc += b['grain'][fi % 4]
    return acc

# ---------- text ----------
@functools.lru_cache(512)
def text_img(s, fname, size, color):
    f = font(fname, size)
    l, t, r, b = f.getbbox(s)
    pad = 40
    im = Image.new("RGBA", (r - l + pad*2, size + pad*2 + 20), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((pad - l, pad), s, font=f, fill=color)
    return im

def text_w(s, fname, size):
    f = font(fname, size); return f.getlength(s)

def place(layer, im, cx, cy, scale=1.0, alpha=1.0, blur=0.0, anchor="c"):
    """Paste RGBA im onto layer centred at (cx,cy) (anchor 'l' = left-centre)."""
    if alpha <= 0.003: return
    if abs(scale - 1) > 1e-3:
        im = im.resize((max(1, int(im.width*scale)), max(1, int(im.height*scale))), Image.BICUBIC)
    if blur > 0.3:
        padb = int(blur*3)
        big = Image.new("RGBA", (im.width + padb*2, im.height + padb*2), (0, 0, 0, 0))
        big.paste(im, (padb, padb)); im = big.filter(ImageFilter.GaussianBlur(blur))
    if alpha < 0.999:
        a = im.getchannel("A").point(lambda v: int(v*alpha)); im = im.copy(); im.putalpha(a)
    x = int(cx - {"c": im.width/2, "l": 0, "r": im.width}[anchor]); y = int(cy - im.height/2)
    layer.alpha_composite(im, (max(x, 0), max(y, 0)), (max(-x, 0), max(-y, 0)))

def word_line(layer, words, t, cx, cy, size, fname="Inter-SemiBold.otf", gap=0.30,
              color=(255, 255, 255, 255), styles=None, out=None, dur=0.32):
    """Words reveal one by one (blur-in + rise). words: list of (text, start_time).
    styles: dict word_index -> (fname, size, color). out: (t0, t1) blur-out."""
    styles = styles or {}
    specs = []
    for i, (w, ts) in enumerate(words):
        fn, sz, col = styles.get(i, (fname, size, color))
        specs.append((w, ts, fn, sz, col, text_w(w, fn, sz)))
    space = size*gap
    total = sum(s[5] for s in specs) + space*(len(specs)-1)
    x = cx - total/2
    ko = 1.0; kb = 0.0; ky = 0.0
    if out:
        po = eio(prog(t, *out)); ko = 1 - po; kb = 18*po; ky = -30*po
    for w, ts, fn, sz, col, wl in specs:
        p = eo(prog(t, ts, ts + dur))
        if p > 0:
            im = text_img(w, fn, sz, col)
            place(layer, im, x + wl/2, cy + (1-p)*26 + ky + (size - sz)*0.35,
                  scale=lerp(0.92, 1, p), alpha=p*ko, blur=(1-p)*14 + kb)
        x += wl + space

# ---------- glass shapes ----------
def vgrad(w, h, top, bot):
    a = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
    t, b = np.array(top, np.float32), np.array(bot, np.float32)
    arr = t*(1-a) + b*a
    return Image.fromarray(np.repeat(arr, w, axis=1).clip(0, 255).astype(np.uint8), "RGBA")

def rr_mask(w, h, r, ss=3):
    m = Image.new("L", (w*ss, h*ss), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w*ss-1, h*ss-1), r*ss, fill=255)
    return m.resize((w, h), Image.LANCZOS)

@functools.lru_cache(64)
def glass(w, h, r, top=(255, 150, 84, 240), bot=(228, 82, 8, 240), border=95,
          glow=(255, 107, 26), glow_a=140, shadow=True, sheen=True):
    """Glossy glass panel with outer glow; returns RGBA with padding 80."""
    pad = 80
    W2, H2 = w + pad*2, h + pad*2
    out = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    m = rr_mask(w, h, r)
    if glow_a:
        g = Image.new("RGBA", (W2, H2), glow + (0,))
        gm = Image.new("L", (W2, H2), 0); gm.paste(m.point(lambda v: v*glow_a//255), (pad, pad+14))
        g.putalpha(gm.filter(ImageFilter.GaussianBlur(34)))
        out.alpha_composite(g)
    if shadow:
        s = Image.new("RGBA", (W2, H2), (2, 4, 12, 0))
        sm = Image.new("L", (W2, H2), 0); sm.paste(m.point(lambda v: v*120//255), (pad, pad+26))
        s.putalpha(sm.filter(ImageFilter.GaussianBlur(26)))
        out.alpha_composite(s)
    body = vgrad(w, h, top, bot)
    body.putalpha(ImageChops.multiply(body.getchannel("A"), m))
    out.alpha_composite(body, (pad, pad))
    if sheen:  # top gloss
        sh = vgrad(w, h, (255, 255, 255, 70), (255, 255, 255, 0))
        hm = Image.new("L", (w, h), 0)
        ImageDraw.Draw(hm).rounded_rectangle((4, 3, w-5, int(h*0.48)), max(r-4, 2), fill=255)
        hm = ImageChops.multiply(hm.filter(ImageFilter.GaussianBlur(3)), m)
        sh.putalpha(ImageChops.multiply(sh.getchannel("A"), hm))
        out.alpha_composite(sh, (pad, pad))
    if border:  # hairline border, brighter on top
        bm = Image.new("L", (w*3, h*3), 0)
        ImageDraw.Draw(bm).rounded_rectangle((1, 1, w*3-2, h*3-2), r*3, outline=255, width=5)
        bm = bm.resize((w, h), Image.LANCZOS)
        fade = np.linspace(1.0, 0.35, h, dtype=np.float32)[:, None]
        bm = Image.fromarray((np.asarray(bm, np.float32)*fade*border/255).astype(np.uint8))
        bl = Image.new("RGBA", (w, h), (255, 244, 236, 0)); bl.putalpha(bm)
        out.alpha_composite(bl, (pad, pad))
    return out

def dark_card(w, h, r=34):
    return glass(w, h, r, top=(36, 48, 76, 240), bot=(13, 19, 36, 245), border=70,
                 glow=(255, 107, 26), glow_a=90)

def circle_glass(d):
    return glass(d, d, d//2, top=(52, 68, 104, 210), bot=(15, 23, 42, 225), border=150,
                 glow=(255, 107, 26), glow_a=120)

# ---------- icons (white glossy) ----------
def glossy_white(mask):
    w, h = mask.size
    g = vgrad(w, h, (255, 255, 255, 255), (255, 214, 188, 255))
    g.putalpha(mask); return g

@functools.lru_cache(8)
def icon(name, s=120):
    ss = 4; S = s*ss
    m = Image.new("L", (S, S), 0); d = ImageDraw.Draw(m)
    if name == "cap":
        d.polygon([(S*.5, S*.18), (S*.96, S*.40), (S*.5, S*.62), (S*.04, S*.40)], fill=255)
        d.polygon([(S*.24, S*.50), (S*.76, S*.50), (S*.76, S*.74), (S*.5, S*.84), (S*.24, S*.74)], fill=255)
        d.line([(S*.86, S*.44), (S*.86, S*.74)], fill=255, width=int(S*.035))
        d.ellipse((S*.82, S*.72, S*.90, S*.80), fill=255)
    elif name == "calc":
        d.rounded_rectangle((S*.2, S*.08, S*.8, S*.92), S*.1, fill=255)
        d.rounded_rectangle((S*.29, S*.17, S*.71, S*.36), S*.04, fill=0)
        for i in range(3):
            for j in range(3):
                x = S*(.33 + i*.17); y = S*(.48 + j*.14)
                d.rounded_rectangle((x-S*.055, y-S*.045, x+S*.055, y+S*.045), S*.02, fill=0)
    elif name == "check":
        d.line([(S*.2, S*.52), (S*.42, S*.74), (S*.82, S*.28)], fill=255, width=int(S*.12), joint="curve")
    m = m.resize((s, s), Image.LANCZOS)
    return glossy_white(m)

def arc_ring(layer, cx, cy, r, frac, width=7, alpha=1.0):
    if frac <= 0: return
    ss = 3; S = (r*2 + 60)*ss
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = S/2; rr = r*ss
    d.arc((c-rr, c-rr, c+rr, c+rr), -90 - 30, -90 - 30 + 360*frac, fill=(255, 232, 214, 255), width=width*ss)
    im = im.resize((S//ss, S//ss), Image.LANCZOS)
    glow = im.filter(ImageFilter.GaussianBlur(10))
    place(layer, glow, cx, cy, alpha=alpha*0.8); place(layer, im, cx, cy, alpha=alpha)

def scene_xform(img, scale=1.0, blur=0.0, alpha=1.0, dy=0):
    """Transform a full-frame RGBA scene layer (for scene transitions / push-ins)."""
    if abs(scale-1) > 1e-3:
        nw, nh = int(W*scale), int(H*scale)
        big = img.resize((nw, nh), Image.BICUBIC)
        if scale > 1:
            x0, y0 = (nw-W)//2, (nh-H)//2 - dy
            img = big.crop((x0, y0, x0+W, y0+H))
        else:
            c = Image.new("RGBA", (W, H), (0, 0, 0, 0)); c.alpha_composite(big, ((W-nw)//2, (H-nh)//2 + dy)); img = c
    if blur > 0.3:
        img = img.filter(ImageFilter.GaussianBlur(blur))
    if alpha < 0.999:
        img = img.copy(); img.putalpha(img.getchannel("A").point(lambda v: int(v*alpha)))
    return img

def composite(bg_arr, layers):
    base = Image.fromarray(bg_arr.clip(0, 255).astype(np.uint8), "RGB").convert("RGBA")
    for L in layers:
        if L is not None: base.alpha_composite(L)
    return base.convert("RGB")
