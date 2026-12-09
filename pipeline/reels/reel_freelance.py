from reels_lib import *
DUR = 17.4

def s1(t, L):
    cx = 540
    m = eo(prog(t, 0.1, 0.5))
    if m > 0:
        place(L, circle_glass(220), cx, 700, scale=lerp(0.7, 1, eback(m)), alpha=m)
        lab_text(L, "₹", cx, 690, 130, WHITE, "InterDisplay-Bold.otf", alpha=m, scale=lerp(0.5, 1, eback(prog(t, 0.3, 0.7))))
    word_line(L, [("a", 0.14), ("client", 0.32), ("offers", 0.68)], t, cx, 940, 72, out=(3.15, 3.4))
    p = eo(prog(t, 1.08, 1.4))
    if p > 0:
        v = int(25000 * eio(prog(t, 1.08, 2.2)))
        k = 1 - eio(prog(t, 3.15, 3.4))
        lab_text(L, f"₹{v:,}", cx, 1080, 150, ORANGE, "InterDisplay-Bold.otf", alpha=p*k, blur=(1-p)*12 + (1-k)*18)
    word_line(L, [("for", 2.44), ("a", 2.56), ("web", 2.72), ("app.", 2.88)], t, cx, 1230, 72, color=GREY, out=(3.15, 3.4))
    word_line(L, [("do", 3.4), ("you", 3.52), ("take", 3.68), ("it?", 3.84)], t, cx, 1060, 96,
              fname="InterDisplay-Bold.otf", styles={3: ("InterDisplay-Black.otf", 104, ORANGE)}, out=(4.4, 4.62))
    q = eback(prog(t, 4.62, 4.9), 1.6)
    if q > 0:
        sh = 8*(1 - prog(t, 4.62, 5.0))*((int(t*60) % 2)*2 - 1)
        lab_text(L, "don't guess.", cx + sh, 1040, 150, ORANGE, "InterDisplay-Black.otf",
                 scale=lerp(1.4, 1, min(1, q)), alpha=min(1, q*1.5))

def s2(t, L):
    type_pill(L, t, "freelancer pricing", 5.35, (5.45, 5.95), (6.4, 7.9), (8.1, 8.6), kicker=5.87, size=52, width=680)

def s3(t, L):  # income goal -> real hourly rate -> break-even
    word_line(L, [("put", 8.2), ("in", 8.32), ("your", 8.44), ("income", 8.56), ("goal", 8.88)], t, 540, 580, 60,
              fname="Inter-Medium.otf", color=GREY, styles={4: ("Inter-SemiBold.otf", 60, ORANGE)})
    a = eo(prog(t, 8.9, 9.45))
    if a > 0: place(L, shot("37-06-323Z" if False else "36-37-814Z", (16, 300, 520, 760), 600), 380, lerp(1300, 1090, a), alpha=a, blur=(1-a)*16)
    b = eo(prog(t, 9.6, 10.2))
    if b > 0:
        cx, cy = 700, lerp(1160, 930, b)
        place(L, dark_card(540, 560, 36), cx, cy, alpha=b, blur=(1-b)*14)
        lab_text(L, "real hourly rate", cx, cy - 190, 40, SOFT, "Inter-Medium.otf", alpha=b)
        v = int(2887 * eio(prog(t, 10.2, 11.0)))
        lab_text(L, f"₹{v:,}", cx, cy - 60, 140, WHITE, "InterDisplay-Bold.otf", alpha=b)
        lab_text(L, "per hour", cx, cy + 40, 36, GREY, "Inter-Medium.otf", alpha=b)
        p2 = eback(prog(t, 11.36, 11.75), 1.3)
        if p2 > 0:
            place(L, glass(540, 96, 48), cx, cy + 145, alpha=min(1, p2), scale=lerp(0.85, 1, p2))
            lab_text(L, "break-even ₹69,048", cx, cy + 141, 40, WHITE, alpha=min(1, p2), scale=lerp(0.85, 1, p2))

def s4(t, L):  # does ₹25,000 work? reject.
    word_line(L, [("that", 12.56), ("budget", 12.8), ("even", 13.08), ("work?", 13.28)], t, 540, 600, 66,
              fname="InterDisplay-Bold.otf", styles={3: ("InterDisplay-Bold.otf", 66, ORANGE)})
    for i, (lab, val, tt) in enumerate([("offer", "₹25,000", 12.2), ("needed", "₹69,048", 12.45)]):
        p = eo(prog(t, tt, tt + 0.45))
        if p <= 0: continue
        cy = 830 + i*180; cx = lerp(470, 540, p)
        place(L, glass(820, 140, 30, top=(44, 58, 92, 230), bot=(18, 26, 48, 238), border=80, glow_a=70),
              cx, cy, alpha=p, blur=(1-p)*12)
        lab_text(L, lab, cx - 330, cy - 3, 40, GREY, "Inter-Medium.otf", alpha=p, anchor="l")
        lab_text(L, val, cx + 330, cy - 3, 56, WHITE if i else ORANGE, "InterDisplay-Bold.otf", alpha=p, anchor="r") if False else \
            lab_text(L, val, cx + 200, cy - 3, 56, ORANGE if i == 0 else WHITE, "InterDisplay-Bold.otf", alpha=p)
    q = eback(prog(t, 13.4, 13.65), 1.8)
    if q > 0:
        sh = 9*(1 - prog(t, 13.4, 13.75))*((int(t*60) % 2)*2 - 1)
        gpill(L, 540 + sh, 1250, "reject.", 96, q, top=(239, 68, 68, 250), bot=(185, 28, 28, 250))

def s5(t, L): light_scene(L, t, 14.36, 14.8)
def s6(t, L): end_card(L, t, 15.65, [("freelancer", 15.95), ("pricing", 16.1), ("·", 16.25), ("free", 16.35)], 15.72)

R = Reel([(s1, 0, 5.35), (s2, 5.35, 9.0), (s3, 8.15, 12.05), (s4, 12.0, 13.95), (s5, 13.9, 15.6), (s6, 15.55, DUR + 1)],
         DUR, (13.85, 14.3), (15.45, 15.85), nopush=(s2,))
if __name__ == "__main__": R.cli("freelance")
