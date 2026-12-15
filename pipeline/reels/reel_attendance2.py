"""attendance2 (16 Dec 2026, 9:00 AM): rare-breed hook (feeling, V2), english.
Mirror: the student who bunks all sem and still lands on exactly 75%.
Proof: real Attendance Calculator screenshot (10-38-20-861Z): 176 total classes, 132 needed (75%), 44 can miss (lectures),
Full Days Safe to Skip 11, "Equivalent to 44 lectures". Result card on screen by ~1 s (V1). Voice sped up 1.18x."""
from bbu_common import *

T = Words("attendance2")
DUR = round(T.end() + 0.7, 2)
SHOT = "10-38-20-861Z"
TILES = (16, 384, 510, 578)          # 44 working days / 176 total classes / 132 needed (75%) / 44 can miss
LEAVE = (16, 592, 510, 772)          # Leave Allowance Breakdown: 11 full days, equivalent to 44 lectures, 75%


def shot_in(L, t, t_in, crop, cy, cw, t_out=None, extra=40):
    q = prog(t, t_in - 0.1, t_in + 0.35)
    if q <= 0:
        return
    x = eio(prog(t, t_out - 0.1, t_out + 0.25)) if t_out else 0
    if x >= 1:
        return
    ch = int(cw * (crop[3] - crop[1]) / (crop[2] - crop[0])) + extra
    C = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cover_card(C, SHOT, crop, 540, cy, cw, ch, pad=20)
    C = scene_xform(C, alpha=min(1, q * 2) * (1 - x), blur=(1 - min(1, q * 1.6)) * 10 + 14 * x, scale=1 - 0.08 * x)
    L.alpha_composite(C, (0, int((1 - eback(q, 1.3)) * 60 - 60 * x)))


def s_hook(t, L):
    swords(L, [("There's", -0.34), ("a", -0.2), ("rare", 0.0), ("breed", T("breed") - 0.1)], t, 540, 340, 96,
           "InterDisplay-Black.otf", dur=0.28, styles={2: ("InterDisplay-Black.otf", 96, ACCENT)})
    swords(L, [("who", T("who") - 0.1), ("bunks", T("bunks") - 0.1), ("all", T("all") - 0.1), ("sem", T("sem") - 0.1)],
           t, 540, 460, 80)
    swords(L, [("and", T("and") - 0.1), ("lands", T("lands") - 0.1), ("on", T("on") - 0.1), ("exactly", T("exactly") - 0.1)],
           t, 540, 570, 62, color=INK2)
    c = eo(prog(t, T("seventy") - 0.1, T("seventy") + 0.35))
    if c > 0:
        stext(L, "75%.", 540, 720 + (1 - c) * 24, 170, ACCENT, SERIF_I, sh_opacity=0.3, alpha=c, blur=(1 - c) * 12,
              scale=lerp(1.1, 1, c))
    shot_in(L, t, 0.9, TILES, 1200, 900)


SER = series_scene(T("Welcome"))


def s_body(t, L):
    c = eo(prog(t, T("Forty") - 0.1, T("Forty") + 0.35))
    if c > 0:
        stext(L, "44", 540, 420 + (1 - c) * 24, 230, ACCENT, "InterDisplay-Black.otf", sh_opacity=0.3, alpha=c,
              blur=(1 - c) * 12, scale=lerp(1.12, 1, c))
    swords(L, [("more", T("more")), ("lectures", T("lectures")), ("they", T("they")), ("can", T("can")), ("skip.", T("skip"))],
           t, 540, 600, 66)
    shot_in(L, t, T("Forty") + 0.1, LEAVE, 1000, 900)
    b = eo(prog(t, T("skip"), T("skip") + 0.4))
    if b > 0:
        stext(L, "Real result: Attendance Calculator, 176 classes", 540, 1400, 40, INK2, "Inter-SemiBold.otf",
              sh_opacity=0.25, alpha=b)


S_END = end_scene(T, "Attendance Calculator", T("Attendance"), T("BoringTools"), T("free"), T("signup"),
                  [("Send", T("Send")), ("this", T("this")), ("to", T("to", 2)), ("someone", T("someone"))],
                  "like this.", T("like"), T("If"), T("welcome", 2),
                  if_words=[("If", T("If")), ("it's", T("it's")), ("you,", T("you"))])

TW = T("Welcome")
SCENES = [
    (s_hook, 0, TW - 0.1),
    (SER, TW - 0.05, TW + SERIES_DUR - 0.05),
    (s_body, TW + SERIES_DUR - 0.1, T("Attendance") - 0.1),
    (S_END, T("Attendance") - 0.1, DUR + 1),
]
R = LightReel(SCENES, DUR, nopush=(SER,))

if __name__ == "__main__":
    R.cli("attendance2")
