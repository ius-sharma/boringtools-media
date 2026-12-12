"""cgpa (13 Dec 2026, 9:30 PM): contrast-pair hook. Mirror: the student whose CGPA plan is "next sem, for sure".
Proof: real CGPA Target Planner result (screenshot 09-36-21-678Z): current 7.50, target 8.50, required SGPA 9.50 per future sem."""
from bbu_common import *

T = Words("cgpa")
DUR = round(T.end() + 0.95, 2)
SHOT = "09-36-21-678Z"
CUR, TGT, REQ = (16, 324, 258, 412), (270, 324, 510, 412), (16, 432, 510, 528)


def s_hook(t, L):
    swords(L, [("Toppers", -0.34)], t, 540, 470, 140, "InterDisplay-Black.otf")
    swords(L, [("do", 0.15), ("the", 0.25), ("CGPA", 0.35), ("maths.", 0.5)], t, 540, 610, 76,
           styles={2: ("InterDisplay-Black.otf", 76, ACCENT)})
    p = eio(prog(t, T("maths") + 0.3, T("rest")))
    if p > 0:
        d = ImageDraw.Draw(L)
        d.rounded_rectangle((540 - 160 * p, 776, 540 + 160 * p, 784), 4, fill=(203, 213, 225, 255))
    swords(L, [("The", T("rest") - 0.2), ("rest", T("rest")), ("of", T("of")), ("us:", T("us"))], t, 540, 930, 76, color=INK2)
    c = eo(prog(t, T("next") - 0.05, T("next") + 0.45))
    if c > 0:
        stext(L, "“next sem, for sure.”", 540, 1080 + (1 - c) * 24, 104, ACCENT, SERIF_I, sh_opacity=0.3, alpha=c,
              blur=(1 - c) * 12, scale=lerp(1.1, 1, c))


SER = series_scene(T("Welcome"))


def big_card(L, t, t_in, t_out, crop, cy=820, cw=860):
    q = prog(t, t_in - 0.1, t_in + 0.35)
    if q <= 0:
        return
    x = eio(prog(t, t_out - 0.1, t_out + 0.25)) if t_out else 0
    if x >= 1:
        return
    ch = int(cw * (crop[3] - crop[1]) / (crop[2] - crop[0])) + 40
    C = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cover_card(C, SHOT, crop, 540, cy, cw, ch, pad=20)
    C = scene_xform(C, alpha=min(1, q * 2) * (1 - x), blur=(1 - min(1, q * 1.6)) * 10 + 14 * x, scale=1 - 0.08 * x)
    L.alpha_composite(C, (0, int((1 - eback(q, 1.3)) * 60 - 60 * x)))


CUR_C, TGT_C, REQ_C = (16, 324, 258, 412), (270, 324, 510, 412), (16, 432, 300, 528)


def s_maths(t, L):
    swords(L, [("Now:", T("Seven")), ("7.5", T("Seven") + 0.1), ("after", T("after")), ("4", T("four")), ("sems", T("sems"))],
           t, 540, 400, 62, color=INK2, out=(T("want") - 0.2, T("want")))
    swords(L, [("Goal:", T("want")), ("8.5", T("eight"))], t, 540, 400, 62, color=INK2, out=(T("You'd") - 0.2, T("You'd")))
    swords(L, [("You'd", T("You'd")), ("need", T("need"))], t, 540, 400, 62, color=INK2)
    big_card(L, t, T("Seven"), T("want"), CUR_C)
    big_card(L, t, T("want") + 0.1, T("You'd"), TGT_C)
    big_card(L, t, T("You'd") + 0.1, None, REQ_C)
    c = eo(prog(t, T("every"), T("every") + 0.45))
    if c > 0:
        stext(L, "every sem.", 540, 1250 + (1 - c) * 20, 130, ACCENT, SERIF_I, sh_opacity=0.3, alpha=c, blur=(1 - c) * 10)
    b = eo(prog(t, T("nine") + 0.3, T("nine") + 0.7))
    if b > 0:
        stext(L, "Real result from the CGPA Target Planner", 540, 1440, 40, INK2, "Inter-SemiBold.otf", sh_opacity=0.25, alpha=b)


S_END = end_scene(T, "CGPA Target Planner", T("CGPA", 2), T("BoringTools"), T("free"), T("signup"),
                  [("Send", T("Send")), ("this", T("this")), ("to", T("to", 2)), ("your", T("your"))],
                  "next-sem friend.", T("next-sem"), T("If"), T("welcome", 2))

TW = T("Welcome")
SCENES = [
    (s_hook, 0, TW - 0.1),
    (SER, TW - 0.05, TW + SERIES_DUR - 0.05),
    (s_maths, TW + SERIES_DUR - 0.1, T("CGPA", 2) - 0.1),
    (S_END, T("CGPA", 2) - 0.1, DUR + 1),
]
R = LightReel(SCENES, DUR, nopush=(SER,))

if __name__ == "__main__":
    R.cli("cgpa")
