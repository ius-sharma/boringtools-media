from reels_lib import *
DUR = 18.8
EARTH = (70, 120, 200); MOON = (170, 176, 190); JUP = (226, 150, 90)

def s1(t, L):  # earth -> moon -> jupiter, weight counter
    cx, cy = 540, 700
    e = eo(prog(t, 0.05, 0.5)); m = eio(prog(t, 2.35, 2.75)); j = eio(prog(t, 5.05, 5.5))
    if e > 0 and m < 1:
        place(L, sphere(300, EARTH), cx, cy, scale=lerp(0.6, 1, e)*lerp(1, 0.6, m), alpha=e*(1 - m), blur=m*12)
    if m > 0 and j < 1:
        place(L, sphere(240, MOON, rim=(255, 186, 140)), cx, cy, scale=lerp(1.4, 1, m)*lerp(1, 0.5, j), alpha=m*(1 - j), blur=j*12)
    if j > 0:
        place(L, sphere(400, JUP, bands=7), cx, cy, scale=lerp(1.5, 1, j), alpha=j, blur=(1 - j)*10)
    # labels
    word_line(L, [("weigh", 0.16), ("70", 0.56), ("kg", 1.04), ("on", 1.52), ("earth?", 1.68)], t, cx, 1020, 74,
              styles={1: ("InterDisplay-Bold.otf", 74, ORANGE), 2: ("InterDisplay-Bold.otf", 74, ORANGE)}, out=(2.2, 2.4))
    word_line(L, [("on", 2.4), ("the", 2.52), ("moon", 2.64)], t, cx, 1020, 74, color=GREY, out=(4.85, 5.05))
    word_line(L, [("on", 5.04), ("jupiter?", 5.2)], t, cx, 1020, 80, fname="InterDisplay-Bold.otf", out=(8.3, 8.5))
    p = eo(prog(t, 2.8, 3.2))
    if p > 0:
        if t < 5.8: v = lerp(70, 11.6, eio(prog(t, 3.52, 4.7)))
        else: v = lerp(11.6, 176.9, eio(prog(t, 6.0, 8.2)))
        col = ORANGE if t > 5.9 else WHITE
        k = 1 - eio(prog(t, 8.3, 8.5))
        lab_text(L, f"{v:.1f} kg", cx, 1170, 150, col, "InterDisplay-Bold.otf", alpha=p*k, blur=(1-p)*10 + (1-k)*16)

def s2(t, L):  # mass same, gravity changes
    word_line(L, [("your", 8.5), ("mass", 8.64), ("stays", 8.96), ("the", 9.28), ("same", 9.52)], t, 540, 600, 62,
              fname="Inter-Medium.otf", color=GREY)
    p = eo(prog(t, 8.8, 9.25))
    if p > 0:
        x0 = row(L, lerp(470, 540, p), 790, p, "m")
        lab_text(L, "mass", x0, 765, 32, SOFT, "Inter-Medium.otf", alpha=p, anchor="l")
        lab_text(L, "70 kg everywhere", x0, 812, 44, WHITE, "InterDisplay-Bold.otf", alpha=p, anchor="l")
        c = pop_in(t, 9.5)
        if c > 0: place(L, icon("check", 60), x0 + 560, 790, scale=c)
    word_line(L, [("gravity", 10.4), ("changes.", 10.88)], t, 540, 960, 66, fname="InterDisplay-Bold.otf",
              styles={0: ("InterDisplay-Bold.otf", 66, ORANGE)})
    for i, (lab, g, tt) in enumerate([("moon", 1.62, 10.5), ("earth", 9.81, 10.65), ("jupiter", 24.79, 10.8)]):
        p = eo(prog(t, tt, tt + 0.45))
        if p <= 0: continue
        cy = 1110 + i*150; cx = lerp(470, 540, p)
        place(L, glass(820, 120, 28, top=(44, 58, 92, 230), bot=(18, 26, 48, 238), border=80, glow_a=70),
              cx, cy, alpha=p, blur=(1-p)*12)
        lab_text(L, lab, cx - 360, cy - 3, 40, WHITE, "InterDisplay-Bold.otf", alpha=p, anchor="l")
        f = eio(prog(t, tt + 0.2, tt + 0.9)) * g / 25
        bar(L, cx - 170, cy + 2, f, p, bw=330)
        lab_text(L, f"{f*25:.1f} m/s²", cx + 420, cy - 3, 34, SOFT, "Inter-Medium.otf", alpha=p, anchor="r")

def s3(t, L):  # the tool
    type_pill(L, t, "weight on other planets", 11.75, (11.85, 12.3), (13.68, 14.72), (14.75, 15.2), kicker=13.01, size=48, width=720)
    a = eo(prog(t, 14.65, 15.2))
    if a > 0:
        place(L, shot("36-59-736Z", (16, 150, 520, 560), 560), 540, lerp(1250, 1000, a), alpha=a, blur=(1-a)*16)
    word_line(L, [("try", 11.88), ("your", 12.08), ("own", 12.24), ("weight", 12.4)], t, 540, 1150, 70,
              fname="InterDisplay-Bold.otf", styles={3: ("InterDisplay-Bold.otf", 70, ORANGE)}, out=(14.45, 14.7))

def s5(t, L): light_scene(L, t, 15.56, 16.16)
def s6(t, L): end_card(L, t, 16.85, [("other", 17.1), ("planets", 17.25), ("·", 17.4), ("free", 17.5)], 16.92)

R = Reel([(s1, 0, 8.5), (s2, 8.4, 11.75), (s3, 11.7, 15.25), (s5, 15.2, 16.9), (s6, 16.85, DUR + 1)],
         DUR, (15.15, 15.55), (16.7, 17.1), nopush=(s3,))
if __name__ == "__main__": R.cli("planets2")
