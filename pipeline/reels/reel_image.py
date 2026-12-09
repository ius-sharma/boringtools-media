from b2lib import *
DUR = 18.1
def s1(t, L):
    q = eback(prog(t, 0.0, 0.35), 1.5); k = 1 - eio(prog(t, 4.4, 4.65))
    if q > 0: lab_text(L, "12 MB", 540, 700, 220, ORANGE, "InterDisplay-Black.otf", alpha=min(1, q*1.4)*k, scale=lerp(1.4, 1, min(1, q)), blur=(1-k)*18)
    word_line(L, [("photo,", 1.12)], t, 540, 900, 84, fname="InterDisplay-Bold.otf", out=(4.4, 4.65))
    word_line(L, [("and", 1.92), ("the", 2.08), ("form", 2.28), ("says", 2.48)], t, 540, 1060, 62, fname="Inter-Medium.otf", color=GREY, out=(4.4, 4.65))
    p = eback(prog(t, 2.88, 3.3), 1.3)
    gpill(L, 540, 1200, "2 MB max", 66, p*(1 - eio(prog(t, 4.4, 4.65))), top=(234, 88, 12, 255), bot=(180, 40, 10, 255))
def s2(t, L):
    word_line(L, [("drop", 4.72), ("it", 4.96), ("into", 5.04)], t, 540, 640, 60, fname="Inter-Medium.otf", color=GREY, out=(6.9, 7.2))
    type_pill(L, t, "image compressor", 5.0, (5.05, 5.45), (6.1, 7.25), (7.3, 7.65), kicker=5.4, size=50, width=680)
def s3(t, L):
    word_line(L, [("max", 7.8), ("size", 8.0), ("+", 8.32), ("quality", 8.68)], t, 540, 560, 62, fname="Inter-Medium.otf", color=GREY,
              styles={1: ("InterDisplay-Bold.otf", 64, WHITE), 3: ("InterDisplay-Bold.otf", 64, WHITE)})
    a = eo(prog(t, 7.6, 8.15))
    if a > 0: place(L, shot10("40-33-966Z", (36, 130, 504, 480), 680), 540, lerp(1060, 910, a), alpha=a, blur=(1-a)*14)
    word_line(L, [("download", 9.4), ("a", 9.64), ("lighter", 9.8), ("one", 10.08)], t, 540, 1260, 62, fname="Inter-Medium.otf", color=GREY,
              styles={2: ("InterDisplay-Bold.otf", 66, ORANGE)}, out=(10.55, 10.8))
    word_line(L, [("keeps", 10.76), ("the", 11.04), ("aspect", 11.12), ("ratio", 11.52)], t, 540, 1260, 62, fname="Inter-Medium.otf", color=GREY,
              styles={2: ("InterDisplay-Bold.otf", 64, WHITE), 3: ("InterDisplay-Bold.otf", 64, WHITE)})
def s4(t, L):
    pill_row(L, t, [("JPEG", 12.32), ("WebP", 12.96)], 820, size=70, gap=40)
    word_line(L, [("save", 13.52), ("the", 13.8), ("most.", 13.92)], t, 540, 1020, 84, fname="InterDisplay-Bold.otf",
              styles={2: ("InterDisplay-Bold.otf", 84, ORANGE)})
def s5(t, L): light_scene(L, t, 14.96, 15.52)
def s6(t, L): end_card(L, t, 16.1, [("image", 16.3), ("compressor", 16.45), ("·", 16.62), ("free", 16.72)], 16.16)
R = Reel([(s1, 0, 4.65), (s2, 4.6, 7.65), (s3, 7.6, 12.3), (s4, 12.25, 14.7), (s5, 14.65, 16.15), (s6, 16.1, DUR + 1)],
         DUR, (14.6, 15.0), (15.95, 16.35), nopush=(s2,))
if __name__ == "__main__": R.cli("image")
