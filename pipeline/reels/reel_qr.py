from reels_lib import *
DUR = 19.7
QR = os.path.join(ROOT, "screenshots", "page-2026-12-04T09-38-26-905Z.png")

@functools.lru_cache(4)
def qr_img(kind, s):
    im = Image.open(QR).convert("RGB").crop((142, 182, 388, 428))
    if kind == "old":
        g = im.convert("L").point(lambda v: 0 if v < 200 else 255)
        g = g.resize((33, 33), Image.BILINEAR).point(lambda v: 0 if v < 170 else 255).resize((s, s), Image.NEAREST)
        out = Image.new("RGBA", (s + 60, s + 60), (255, 255, 255, 255)); out.paste(g.convert("RGBA"), (30, 30))
        return out
    im = im.resize((s, s), Image.LANCZOS).convert("RGBA")
    out = Image.new("RGBA", (s + 40, s + 40), (0, 0, 0, 0))
    ImageDraw.Draw(out).rounded_rectangle((0, 0, s + 39, s + 39), 28, fill=(255, 251, 235, 255))
    out.alpha_composite(im, (20, 20)); return out

def s1(t, L):
    cx = 540
    a = eo(prog(t, 0.1, 0.55)); out = eio(prog(t, 2.9, 3.2))
    if a > 0:
        q = qr_img("old", 300)
        wob = 3*np.sin(t*7)
        place(L, q, cx + wob, 720, scale=lerp(0.8, 1, a)*(1 - 0.15*out), alpha=a*(1-out)*0.92,
              blur=(1-a)*10 + out*14)
    word_line(L, [("your", 0.08), ("qr", 0.4), ("code", 0.72), ("still", 0.96)], t, cx, 990, 78, out=(2.9, 3.2))
    word_line(L, [("looks", 1.28), ("like", 1.52), ("it's", 1.64), ("from", 1.84), ("2010?", 2.0)], t, cx, 1100, 78,
              styles={4: ("InterDisplay-Black.otf", 88, ORANGE)}, out=(2.9, 3.2))
    arc_ring(L, cx, 740, 120, eio(prog(t, 3.36, 4.9)) * 0.999, alpha=1 - eio(prog(t, 4.75, 5.0)))
    p = eo(prog(t, 3.36, 3.7))
    if p > 0:
        n = int(10 * prog(t, 3.6, 4.8))
        lab_text(L, f"{n}s", cx, 728, 92, WHITE, "InterDisplay-Bold.otf", alpha=p*(1 - eio(prog(t, 4.75, 5.0))))
    word_line(L, [("fix", 3.36), ("it", 3.6), ("in", 3.88)], t, cx, 990, 84, fname="InterDisplay-Bold.otf", out=(4.75, 5.0))
    word_line(L, [("ten", 4.08), ("seconds.", 4.24)], t, cx, 1100, 110, fname="InterDisplay-Black.otf", color=ORANGE,
              out=(4.75, 5.0))

def s2(t, L):
    type_pill(L, t, "qr code generator", 4.95, (5.05, 5.5), (6.16, 7.28), (7.45, 7.95), kicker=5.44, size=54, width=660)

def s3(t, L):  # paste link / brand color / dot style
    word_line(L, [("paste", 7.44), ("your", 7.76), ("link", 8.0)], t, 540, 580, 60, fname="Inter-Medium.otf", color=GREY,
              styles={2: ("Inter-SemiBold.otf", 60, ORANGE)})
    p = eo(prog(t, 7.6, 8.05))
    if p > 0:
        x0 = row(L, lerp(470, 540, p), 790, p, "1")
        s = "boringtoolsai.com"[:int(17*prog(t, 8.0, 8.6))]
        lab_text(L, s, x0, 787, 44, WHITE, "Inter-Medium.otf", alpha=p, anchor="l")
    p = eo(prog(t, 8.5, 8.95))
    if p > 0:
        x0 = row(L, lerp(470, 540, p), 970, p, "2")
        lab_text(L, "brand color", x0, 945, 32, SOFT, "Inter-Medium.otf", alpha=p, anchor="l")
        cols = [(255, 107, 26, 255), (15, 23, 42, 255), (16, 185, 129, 255), (124, 58, 237, 255), (220, 38, 38, 255)]
        for i, c in enumerate(cols):
            pi = pop_in(t, 8.8 + i*0.06)
            if pi > 0: place(L, dot(c, 34), x0 + 30 + i*80, 995, scale=pi*p)
        sel = eo(prog(t, 9.12, 9.4))
        if sel > 0:
            rg = Image.new("RGBA", (70, 70), (0, 0, 0, 0)); ImageDraw.Draw(rg).ellipse((3, 3, 66, 66), outline=(255, 255, 255, 255), width=4)
            place(L, rg, x0 + 30, 995, scale=lerp(1.6, 1, sel), alpha=sel)
    p = eo(prog(t, 9.5, 9.95))
    if p > 0:
        x0 = row(L, lerp(470, 540, p), 1150, p, "3")
        lab_text(L, "dot style", x0, 1125, 32, SOFT, "Inter-Medium.otf", alpha=p, anchor="l")
        for i in range(3):
            pi = pop_in(t, 10.0 + i*0.08)
            if pi <= 0: continue
            im = Image.new("RGBA", (60, 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            for a in range(3):
                for b in range(3):
                    x, y = 6 + a*18, 6 + b*18
                    if i == 0: d.rectangle((x, y, x + 14, y + 14), fill=(255, 255, 255, 230))
                    elif i == 1: d.ellipse((x, y, x + 14, y + 14), fill=(255, 140, 66, 255))
                    else: d.rounded_rectangle((x, y, x + 14, y + 14), 5, fill=(255, 255, 255, 230))
            place(L, im, x0 + 40 + i*100, 1175, scale=pi*p)
        sel = eo(prog(t, 10.3, 10.6))
        if sel > 0:
            rg = Image.new("RGBA", (84, 84), (0, 0, 0, 0)); ImageDraw.Draw(rg).rounded_rectangle((3, 3, 80, 80), 16, outline=(255, 255, 255, 255), width=4)
            place(L, rg, x0 + 140, 1175, scale=lerp(1.5, 1, sel), alpha=sel)

def s4(t, L):  # the real result + formats
    word_line(L, [("download", 11.24), ("it", 11.52), ("in", 11.68)], t, 540, 470, 60, fname="Inter-Medium.otf", color=GREY)
    a = eo(prog(t, 10.95, 11.6))
    if a > 0:
        place(L, glass(560, 560, 40, top=(36, 48, 76, 240), bot=(13, 19, 36, 245), border=70, glow_a=110),
              540, lerp(1060, 880, a), alpha=a, blur=(1-a)*14)
        place(L, qr_img("new", 420), 540, lerp(1060, 880, a), alpha=a, scale=lerp(0.85, 1, a))
    for i, (s, tt) in enumerate([("HD", 12.0), ("PNG", 12.48), ("SVG", 13.36)]):
        p = eback(prog(t, tt, tt + 0.35), 1.4)
        if p > 0: gpill(L, 330 + i*210, 1300, s, 52, p, pad=80)

def s5(t, L):
    word_line(L, [("no", 14.29), ("watermark.", 14.4)], t, 540, 860, 110, fname="InterDisplay-Black.otf", color=RED)
    gpill(L, 540, 1040, "never expires", 64, eback(prog(t, 15.44, 15.85), 1.3), top=(255, 140, 66, 255), bot=(226, 76, 6, 255))
    ripple(L, t, 15.9, 720, 1080)

def s6(t, L): end_card(L, t, 16.85, [("qr", 17.0), ("code", 17.1), ("·", 17.2), ("it's", 16.96), ("free", 17.28)][:2] +
                       [("·", 17.2), ("free", 17.28)], 17.92)

R = Reel([(s1, 0, 4.95), (s2, 4.95, 7.95), (s3, 7.4, 10.95), (s4, 10.9, 14.2), (s5, 14.15, 16.85), (s6, 16.8, DUR + 1)],
         DUR, (14.1, 14.5), (16.7, 17.1), nopush=(s2,))
if __name__ == "__main__": R.cli("qr")
