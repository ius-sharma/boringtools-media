from b2lib import *
DUR = 18.4
def s1(t, L):
    q = eback(prog(t, 0.0, 0.35), 1.5); k = 1 - eio(prog(t, 6.2, 6.45))
    if q > 0: lab_text(L, "0", 540, 650, 330, ORANGE, "InterDisplay-Black.otf", alpha=min(1, q*1.4)*k, scale=lerp(1.4, 1, min(1, q)), blur=(1-k)*18)
    word_line(L, [("uploads.", 0.72)], t, 540, 890, 100, fname="InterDisplay-Bold.otf", out=(6.2, 6.45))
    a = 1 - eio(prog(t, 6.2, 6.45))
    if a > 0:
        Lp = Image.new("RGBA", L.size, (0, 0, 0, 0))
        pill_row(Lp, t, [("merge", 1.68), ("delete", 2.88), ("rotate", 3.84)], 1060, size=50, gap=26, dark=True)
        place(L, Lp, 540, 960, alpha=a)
    word_line(L, [("all", 4.8), ("inside", 5.24), ("your", 5.52), ("browser.", 5.84)], t, 540, 1210, 62, fname="Inter-Medium.otf", color=GREY,
              styles={3: ("InterDisplay-Bold.otf", 66, WHITE)}, out=(6.2, 6.45))
def s2(t, L):
    word_line(L, [("your", 6.48), ("files", 6.88)], t, 540, 720, 90, fname="InterDisplay-Bold.otf", out=(8.85, 9.1))
    word_line(L, [("never", 7.2), ("leave", 7.52)], t, 540, 850, 110, fname="InterDisplay-Black.otf",
              styles={0: ("InterDisplay-Black.otf", 110, ORANGE)}, out=(8.85, 9.1))
    word_line(L, [("your", 7.76), ("laptop.", 8.13)], t, 540, 980, 90, fname="InterDisplay-Bold.otf", out=(8.85, 9.1))
def s3(t, L):
    word_line(L, [("drag", 8.93), ("to", 9.08), ("reorder,", 9.2)], t, 540, 470, 62, fname="Inter-Medium.otf", color=GREY)
    word_line(L, [("export", 10.16), ("one", 10.48), ("clean", 10.88), ("PDF", 11.36)], t, 540, 570, 66, fname="InterDisplay-Bold.otf",
              styles={3: ("InterDisplay-Bold.otf", 66, ORANGE)})
    a = eo(prog(t, 8.95, 9.5))
    if a > 0: place(L, shot10("38-29-328Z", (36, 150, 504, 580), 640), 540, lerp(1260, 1100, a), alpha=a, blur=(1-a)*14)
def s4(t, L): type_pill(L, t, "pdf merger", 12.4, (12.45, 12.85), (13.44, 14.45), (14.5, 14.85), kicker=12.6, size=52, width=560)
def s5(t, L): light_scene(L, t, 15.0, 15.68)
def s6(t, L): end_card(L, t, 16.45, [("pdf", 16.65), ("merger", 16.8), ("·", 16.95), ("free", 17.05)], 16.48)
R = Reel([(s1, 0, 6.45), (s2, 6.4, 9.1), (s3, 8.9, 12.45), (s4, 12.4, 14.85), (s5, 14.8, 16.5), (s6, 16.45, DUR + 1)],
         DUR, (14.7, 15.1), (16.3, 16.7), nopush=(s4,))
if __name__ == "__main__": R.cli("pdf")
