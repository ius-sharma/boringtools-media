from b2lib import *
DUR = 21.6
def s1(t, L):
    counter(L, t, 1180, 0.05, 0.7, 540, 760, 230, fmt="₹{:,}", out=(7.2, 7.45))
    word_line(L, [("rupees.", 2.08)], t, 540, 960, 80, fname="InterDisplay-Bold.otf", out=(7.2, 7.45))
    word_line(L, [("that's", 3.12), ("a", 3.4), ("₹1,000", 3.6), ("bill", 4.56)], t, 540, 1120, 64,
              fname="Inter-Medium.otf", color=GREY, styles={2: ("InterDisplay-Bold.otf", 66, WHITE)}, out=(7.2, 7.45))
    word_line(L, [("after", 4.96), ("18%", 5.36), ("GST", 6.16)], t, 540, 1230, 64,
              fname="Inter-Medium.otf", color=GREY, styles={1: ("InterDisplay-Bold.otf", 70, ORANGE), 2: ("InterDisplay-Bold.otf", 66, WHITE)}, out=(7.2, 7.45))
def s2(t, L):
    word_line(L, [("the", 7.28), ("GST", 7.36), ("alone?", 8.04)], t, 540, 560, 76, fname="InterDisplay-Bold.otf",
              styles={1: ("InterDisplay-Bold.otf", 76, ORANGE)})
    vrow(L, t, 7.5, 760, "bill", "₹1,000")
    p = vrow(L, t, 8.4, 950, "GST at 18%", "")
    if p: lab_text(L, f"₹{int(round(180*eio(prog(t, 8.72, 9.5))))}", lerp(470, 540, p) + 360, 947, 72, ORANGE, "InterDisplay-Bold.otf", alpha=p, anchor="r")
    vrow(L, t, 9.3, 1140, "total", "₹1,180")
def s3(t, L):
    word_line(L, [("switch", 10.16), ("to", 10.36), ("including", 10.48), ("GST", 11.04)], t, 540, 470, 62,
              fname="Inter-Medium.otf", color=GREY, styles={3: ("InterDisplay-Bold.otf", 64, WHITE)}, out=(12.0, 12.3))
    word_line(L, [("or", 12.04), ("pick", 12.48)], t, 540, 470, 62, fname="Inter-Medium.otf", color=GREY)
    pill_row(L, t, [("5%", 12.8), ("12%", 13.44), ("18%", 13.6), ("28%", 14.2)], 640, size=50, gap=26)
    a = eo(prog(t, 10.1, 10.65))
    if a > 0: place(L, shot10("40-25-434Z", (36, 140, 504, 560), 660), 540, lerp(1320, 1160, a), alpha=a, blur=(1-a)*14)
def s4(t, L): type_pill(L, t, "gst calculator", 15.55, (15.6, 16.0), (16.32, 17.45), (17.5, 17.85), kicker=15.66, size=50, width=640)
def s5(t, L): light_scene(L, t, 18.08, 18.64)
def s6(t, L): end_card(L, t, 19.55, [("gst", 19.75), ("·", 19.9), ("free", 20.0)], 19.6)
R = Reel([(s1, 0, 7.45), (s2, 7.2, 10.1), (s3, 10.05, 15.6), (s4, 15.55, 17.85), (s5, 17.8, 19.6), (s6, 19.55, DUR + 1)],
         DUR, (17.75, 18.15), (19.4, 19.8), nopush=(s4,))
if __name__ == "__main__": R.cli("gst")
