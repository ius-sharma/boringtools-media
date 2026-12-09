from reels_lib import *
DUR = 19.0

@functools.lru_cache(2)
def messy_page(w=520, h=380):
    rng = np.random.default_rng(3)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w-1, h-1), 24, fill=(250, 248, 242, 255))
    for k in range(7):
        y = 50 + k*46
        d.line([(20, y + 16), (w - 20, y + 16)], fill=(186, 214, 240, 255), width=2)
    d.line([(64, 0), (64, h)], fill=(240, 150, 150, 255), width=2)
    for k in range(6):
        y0 = 52 + k*46; x = 80; pts = []
        xe = w - 40 - rng.integers(0, 140)
        while x < xe:
            pts.append((x, y0 + rng.normal(0, 7) + 6*np.sin(x*0.25)))
            x += rng.integers(6, 12)
            if rng.random() < 0.08:
                if len(pts) > 1: d.line(pts, fill=(30, 50, 110, 255), width=3, joint="curve")
                pts = []; x += 16
        if len(pts) > 1: d.line(pts, fill=(30, 50, 110, 255), width=3, joint="curve")
    return im

def s1(t, L):
    cx = 540
    a = eo(prog(t, 0.05, 0.5)); out = eio(prog(t, 2.35, 2.65))
    if a > 0:
        place(L, messy_page(), cx + 4*np.sin(t*9), 700, scale=lerp(0.8, 1, a)*(1 - 0.1*out), alpha=a*(1 - out),
              blur=(1-a)*10 + out*14)
        for i in range(2):
            p = eo(prog(t, 1.6 + i*0.12, 1.85 + i*0.12))
            if p > 0:
                im = Image.new("RGBA", (440, 40), (0, 0, 0, 0))
                ImageDraw.Draw(im).line([(0, 20), (int(440*p), 20 + (8 if i else -8)*p)], fill=(234, 88, 12, 255), width=10)
                place(L, im, cx, 640 + i*90, alpha=1 - out)
    word_line(L, [("hate", 0.08), ("your", 0.32), ("handwriting?", 0.48)], t, cx, 1000, 82,
              styles={2: ("InterDisplay-Black.otf", 90, ORANGE)}, out=(2.35, 2.65))
    word_line(L, [("same.", 1.6)], t, cx, 1130, 110, fname="InterDisplay-Black.otf", out=(2.35, 2.65))

def s2(t, L):
    type_pill(L, t, "text to handwriting", 2.55, (2.65, 3.1), (3.76, 4.9), (5.0, 5.5), kicker=3.04, size=54, width=680)

def s3(t, L):  # options
    word_line(L, [("paste", 5.2), ("your", 5.44), ("text", 5.8)], t, 540, 580, 60, fname="Inter-Medium.otf", color=GREY,
              styles={2: ("Inter-SemiBold.otf", 60, ORANGE)})
    p = eo(prog(t, 6.2, 6.65))
    if p > 0:
        x0 = row(L, lerp(470, 540, p), 790, p, "1")
        lab_text(L, "handwriting style", x0, 765, 32, SOFT, "Inter-Medium.otf", alpha=p, anchor="l")
        for i, f in enumerate(["Aa", "Aa", "Aa"]):
            pi = pop_in(t, 6.7 + i*0.08)
            fn = ["Inter-Medium.otf", "InterDisplay-Bold.otf", "Inter-SemiBold.otf"][i]
            if pi > 0: lab_text(L, f, x0 + 50 + i*110, 815, 44, WHITE if i != 1 else ORANGE, fn, scale=pi, alpha=p)
    p = eo(prog(t, 7.4, 7.85))
    if p > 0:
        x0 = row(L, lerp(470, 540, p), 970, p, "2")
        lab_text(L, "ink", x0, 945, 32, SOFT, "Inter-Medium.otf", alpha=p, anchor="l")
        for i, c in enumerate([(37, 99, 235, 255), (15, 23, 42, 255), (220, 38, 38, 255), (22, 163, 74, 255)]):
            pi = pop_in(t, 7.84 + i*0.06)
            if pi > 0: place(L, dot(c, 32), x0 + 30 + i*76, 995, scale=pi*p)
    p = eo(prog(t, 8.2, 8.65))
    if p > 0:
        x0 = row(L, lerp(470, 540, p), 1150, p, "3")
        lab_text(L, "paper", x0, 1125, 32, SOFT, "Inter-Medium.otf", alpha=p, anchor="l")
        for i in range(3):
            pi = pop_in(t, 8.56 + i*0.08)
            if pi <= 0: continue
            im = Image.new("RGBA", (70, 56), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
            d.rounded_rectangle((0, 0, 69, 55), 8, fill=(250, 248, 242, 255))
            for k in range(4):
                if i == 0: d.line([(6, 12 + k*11), (63, 12 + k*11)], fill=(150, 190, 230, 255), width=2)
                if i == 1:
                    d.line([(6 + k*18, 4), (6 + k*18, 52)], fill=(200, 205, 215, 255), width=1)
                    d.line([(4, 8 + k*13), (66, 8 + k*13)], fill=(200, 205, 215, 255), width=1)
            if i == 0: d.line([(14, 2), (14, 54)], fill=(240, 150, 150, 255), width=2)
            place(L, im, x0 + 50 + i*100, 1175, scale=pi*p)

def s4(t, L):  # the real page + formats
    word_line(L, [("a", 10.72), ("real", 10.96), ("notebook.", 11.28)], t, 540, 470, 66, fname="InterDisplay-Bold.otf",
              styles={2: ("InterDisplay-Bold.otf", 66, ORANGE)}, out=(12.0, 12.25))
    word_line(L, [("download", 12.16), ("it", 12.56), ("as", 12.72)], t, 540, 470, 60, fname="Inter-Medium.otf", color=GREY)
    a = eo(prog(t, 9.4, 10.1))
    if a > 0:
        place(L, shot("37-46-439Z", (66, 550, 470, 900), 600, dark=False), 540, lerp(1080, 870, a), alpha=a, blur=(1-a)*14)
    for i, (s, tt) in enumerate([("PNG", 12.96), ("JPG", 13.6), ("PDF", 14.44)]):
        p = eback(prog(t, tt, tt + 0.35), 1.4)
        if p > 0: gpill(L, 330 + i*210, 1330, s, 52, p, pad=80)

def s5(t, L): light_scene(L, t, 15.52, 16.08)
def s6(t, L): end_card(L, t, 16.95, [("text", 17.3), ("to", 17.4), ("handwriting", 17.5), ("·", 17.65), ("free", 17.75)], 17.12)

R = Reel([(s1, 0, 2.6), (s2, 2.55, 5.6), (s3, 5.15, 9.35), (s4, 9.3, 15.15), (s5, 15.1, 17.0), (s6, 16.95, DUR + 1)],
         DUR, (15.05, 15.45), (16.85, 17.25), nopush=(s2,))
if __name__ == "__main__": R.cli("handwriting")
