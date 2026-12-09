from b2lib import *
DUR = 16.4
def s1(t, L):
    p = eo(prog(t, 0.0, 0.3)); k = 1 - eio(prog(t, 5.3, 5.55))
    sw = eio(prog(t, 4.2, 4.5))
    frac = lerp(1, 0.0, eio(prog(t, 1.7, 4.1))) if sw < 0.5 else lerp(0, 1, eio(prog(t, 4.3, 5.0)))
    ring(L, t, 540, 760, 620, frac, alpha=p*k, col=(255, 140, 66) if sw < 0.5 else (255, 210, 170))
    if sw < 1: lab_text(L, "25:00", 540, 760, 170, ORANGE, "InterDisplay-Black.otf", alpha=p*k*(1-sw), blur=sw*14, scale=lerp(1.2, 1, p))
    if sw > 0: lab_text(L, "05:00", 540, 760, 170, WHITE, "InterDisplay-Black.otf", alpha=k*sw, blur=(1-sw)*14)
    word_line(L, [("minutes.", 0.8)], t, 540, 1150, 84, fname="InterDisplay-Bold.otf", out=(3.3, 3.55))
    word_line(L, [("focus", 1.68), ("for", 2.2), ("just", 2.4), ("that", 2.72), ("long,", 2.88)], t, 540, 1260, 60,
              fname="Inter-Medium.otf", color=GREY, styles={0: ("InterDisplay-Bold.otf", 64, ORANGE)}, out=(3.3, 3.55))
    word_line(L, [("then", 3.44), ("a", 4.08), ("5", 4.24), ("minute", 4.48), ("break.", 4.88)], t, 540, 1180, 66,
              fname="Inter-Medium.otf", color=GREY, styles={2: ("InterDisplay-Bold.otf", 70, WHITE), 4: ("InterDisplay-Bold.otf", 70, WHITE)}, out=(5.3, 5.55))
def s2(t, L):
    word_line(L, [("after", 5.6), ("4", 5.88), ("rounds,", 6.16)], t, 540, 620, 76, fname="InterDisplay-Bold.otf",
              styles={1: ("InterDisplay-Black.otf", 86, ORANGE)})
    for i in range(4):
        q = eback(prog(t, 6.0 + i*0.1, 6.4 + i*0.1), 1.4)
        if q > 0:
            x = 540 + (i - 1.5)*190
            place(L, glass(140, 140, 34, glow_a=90), x, 840, scale=lerp(0.5, 1, min(1, q)), alpha=min(1, q))
            lab_text(L, str(i + 1), x, 836, 64, WHITE, "InterDisplay-Bold.otf", alpha=min(1, q))
    word_line(L, [("take", 6.72), ("a", 6.88), ("long", 7.08), ("one.", 7.28)], t, 540, 1040, 72, fname="InterDisplay-Bold.otf",
              styles={2: ("InterDisplay-Bold.otf", 72, ORANGE)})
    a = eo(prog(t, 7.08, 7.4))
    if a > 0: bar(L, 540 - 330, 1160, eio(prog(t, 7.1, 7.8)), a, bw=660)
def s3(t, L):
    type_pill(L, t, "pomodoro timer", 7.9, (7.95, 8.35), (8.64, 9.6), (9.65, 10.0), kicker=8.11, size=50, width=640)
    a = eo(prog(t, 9.85, 10.4))
    if a > 0: place(L, shot10("38-35-560Z", (16, 150, 524, 720), 560), 540, lerp(1150, 1000, a), alpha=a, blur=(1-a)*14)
    word_line(L, [("tracks", 11.04), ("your", 11.36), ("daily", 11.64), ("streak", 11.84)], t, 540, 1460, 62,
              fname="Inter-Medium.otf", color=GREY, styles={2: ("InterDisplay-Bold.otf", 64, ORANGE), 3: ("InterDisplay-Bold.otf", 64, ORANGE)})
def s5(t, L): light_scene(L, t, 12.92, 13.68)
def s6(t, L): end_card(L, t, 14.35, [("pomodoro", 14.55), ("·", 14.72), ("free", 14.82)], 14.44)
R = Reel([(s1, 0, 5.55), (s2, 5.5, 7.95), (s3, 7.9, 12.65), (s5, 12.6, 14.4), (s6, 14.35, DUR + 1)],
         DUR, (12.6, 13.0), (14.2, 14.6), nopush=(s3,))
if __name__ == "__main__": R.cli("pomodoro")
