from reels_lib import *
DUR = 19.4

def s1(t, L):  # 44 lectures you can still skip, stay at 75%
    cx = 540
    p = eo(prog(t, 0.0, 0.25))
    if p > 0:
        v = int(round(44 * eio(prog(t, 0.05, 0.85))))
        k = 1 - eio(prog(t, 6.1, 6.35))
        lab_text(L, f"{v}", cx, 760, 300, ORANGE, "InterDisplay-Black.otf", alpha=p*k, blur=(1-p)*12 + (1-k)*18,
                 scale=lerp(1.25, 1, p))
    word_line(L, [("lectures.", 1.12)], t, cx, 1000, 96, fname="InterDisplay-Bold.otf", out=(6.1, 6.35))
    word_line(L, [("you", 2.76), ("can", 2.88), ("still", 3.12), ("skip", 3.52)], t, cx, 1150, 66,
              fname="Inter-Medium.otf", color=GREY, styles={3: ("InterDisplay-Bold.otf", 66, ORANGE)}, out=(6.1, 6.35))
    word_line(L, [("and", 4.16), ("stay", 4.48), ("at", 4.72), ("75%", 4.88)], t, cx, 1260, 66,
              fname="Inter-Medium.otf", color=GREY, styles={3: ("InterDisplay-Bold.otf", 72, WHITE)}, out=(6.1, 6.35))

def s2(t, L):  # 176 classes, need 132, can miss 44
    word_line(L, [("this", 8.08), ("sem", 8.32)], t, 540, 520, 60, fname="Inter-Medium.otf", color=GREY)
    for i, (lab, val, tt, t0, t1, col) in enumerate([("total classes", 176, 6.52, 7.0, 7.6, WHITE),
                                                     ("needed for 75%", 132, 9.12, 9.44, 10.4, WHITE),
                                                     ("can miss", 44, 10.6, 10.6, 10.9, ORANGE)]):
        p = eo(prog(t, tt, tt + 0.45))
        if p <= 0: continue
        cy = 700 + i*190; cx = lerp(470, 540, p)
        place(L, glass(840, 150, 32, top=(44, 58, 92, 230), bot=(18, 26, 48, 238), border=80, glow_a=70),
              cx, cy, alpha=p, blur=(1-p)*12)
        lab_text(L, lab, cx - 360, cy - 3, 42, GREY, "Inter-Medium.otf", alpha=p, anchor="l")
        v = int(round(val * eio(prog(t, t0, t1))))
        lab_text(L, f"{v}", cx + 360, cy - 3, 76, col, "InterDisplay-Bold.otf", alpha=p, anchor="r")
    a = eo(prog(t, 9.6, 10.2))
    if a > 0:
        place(L, shot_att(), 540, lerp(1520, 1380, a), alpha=a*0.95, blur=(1-a)*14)

def shot_att():
    import reels_lib
    old = reels_lib.SH
    reels_lib.SH = os.path.join(ROOT, "screenshots", "page-2026-12-04T10-")
    try: return shot("38-20-861Z", (16, 380, 524, 580), 560)
    finally: reels_lib.SH = old

def s3(t, L):  # 11 full days off
    word_line(L, [("that's", 11.04)], t, 540, 640, 60, fname="Inter-Medium.otf", color=GREY)
    q = eback(prog(t, 11.28, 11.6), 1.5)
    if q > 0:
        lab_text(L, "11", 540, 860, 280, ORANGE, "InterDisplay-Black.otf", scale=lerp(1.4, 1, min(1, q)), alpha=min(1, q*1.4))
    word_line(L, [("full", 12.08), ("days", 12.4), ("off.", 12.72)], t, 540, 1090, 96, fname="InterDisplay-Bold.otf")

def s4(t, L):
    type_pill(L, t, "attendance calculator", 13.4, (13.48, 13.95), (14.96, 15.9), (15.95, 16.3), kicker=14.08, size=48, width=740)

def s5(t, L): light_scene(L, t, 16.36, 17.04)
def s6(t, L): end_card(L, t, 17.7, [("attendance", 17.85), ("·", 18.0), ("free", 18.1)], 17.8)

R = Reel([(s1, 0, 6.35), (s2, 6.3, 11.05), (s3, 11.0, 13.4), (s4, 13.35, 16.3), (s5, 16.25, 17.75), (s6, 17.7, DUR + 1)],
         DUR, (16.1, 16.5), (17.55, 17.95), nopush=(s4,))
if __name__ == "__main__": R.cli("attendance")
