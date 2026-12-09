from b2lib import *
DUR = 16.7
def s1(t, L):
    q = eback(prog(t, 0.0, 0.35), 1.5); k = 1 - eio(prog(t, 3.3, 3.55))
    if q > 0: lab_text(L, "1", 540, 720, 330, ORANGE, "InterDisplay-Black.otf", alpha=min(1, q*1.4)*k, scale=lerp(1.4, 1, min(1, q)), blur=(1-k)*18)
    word_line(L, [("minute.", 0.48)], t, 540, 960, 100, fname="InterDisplay-Bold.otf", out=(3.3, 3.55))
    word_line(L, [("that's", 1.12), ("all", 1.52), ("a", 1.76), ("proper", 2.0)], t, 540, 1120, 60, fname="Inter-Medium.otf", color=GREY, out=(3.3, 3.55))
    word_line(L, [("invoice", 2.24), ("takes.", 2.88)], t, 540, 1220, 66, fname="InterDisplay-Bold.otf",
              styles={0: ("InterDisplay-Bold.otf", 66, ORANGE)}, out=(3.3, 3.55))
def s2(t, L):
    for i, (lab, tt) in enumerate([("client", 4.0), ("items", 4.66), ("quantity", 5.5), ("tax", 6.1)]):
        p = vrow(L, t, tt, 560 + i*165, lab, "", h=130)
        c = pop_in(t, tt + 0.35)
        if p and c > 0: place(L, icon("check", 56), lerp(470, 540, p) + 350, 560 + i*165, scale=c)
    p = vrow(L, t, 6.75, 1240, "total", "", h=150)
    if p: lab_text(L, f"${1410*eio(prog(t, 7.0, 7.8)):,.2f}", lerp(470, 540, p) + 360, 1237, 72, ORANGE, "InterDisplay-Bold.otf", alpha=p, anchor="r")
def s3(t, L):
    word_line(L, [("download", 8.52), ("a", 8.76), ("clean", 8.88)], t, 540, 470, 62, fname="Inter-Medium.otf", color=GREY)
    pill_row(L, t, [("PDF", 9.2), ("print", 9.92)], 620, size=54)
    a = eo(prog(t, 8.5, 9.05))
    if a > 0: place(L, shot10("40-19-345Z", (40, 220, 500, 560), 680), 540, lerp(1200, 1040, a), alpha=a, blur=(1-a)*14)
def s4(t, L): type_pill(L, t, "invoice generator", 10.75, (10.8, 11.2), (11.68, 12.9), (12.92, 13.25), kicker=10.92, size=50, width=700)
def s5(t, L): light_scene(L, t, 13.32, 14.0)
def s6(t, L): end_card(L, t, 14.7, [("invoice", 14.9), ("·", 15.05), ("free", 15.15)], 14.76)
R = Reel([(s1, 0, 3.55), (s2, 3.5, 8.5), (s3, 8.45, 10.8), (s4, 10.75, 13.25), (s5, 13.2, 14.75), (s6, 14.7, DUR + 1)],
         DUR, (13.05, 13.45), (14.55, 14.95), nopush=(s4,))
if __name__ == "__main__": R.cli("invoice")
