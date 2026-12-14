"""focus (15 Dec 2026, 7:30 PM): V3 remake of "Focus shouldn't feel like a struggle" (14 Nov, 448 views), new light style.
Mirror: the student who plans 3 hours and studies 20 minutes. Hook family: remake-feeling-statement.
Proof: real Pomodoro Timer screenshot (10-38-35-560Z): Focus Time 25:00, "Next: 5 min break". On screen by ~1 s (V1)."""
from bbu_common import *

T = Words("focus")
DUR = round(T.end() + 0.7, 2)
SHOT = "10-38-35-560Z"
TIMER = (50, 340, 476, 634)          # Focus Time 25:00 / Next: 5 min break
FULL = (16, 150, 524, 720)           # title + timer + buttons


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
    swords(L, [("Focus", -0.34), ("shouldn't", 0.0)], t, 540, 400, 112, "InterDisplay-Black.otf", dur=0.28)
    swords(L, [("feel", T("feel") - 0.1), ("like", T("like") - 0.1), ("a", T("a") - 0.1)], t, 540, 530, 80)
    c = eo(prog(t, T("fight") - 0.1, T("fight") + 0.35))
    if c > 0:
        stext(L, "fight.", 540, 680 + (1 - c) * 24, 150, ACCENT, SERIF_I, sh_opacity=0.3, alpha=c, blur=(1 - c) * 12,
              scale=lerp(1.1, 1, c))
    shot_in(L, t, 0.45, TIMER, 1150, 820)


SER = series_scene(T("Welcome"))


def bar(L, t, t0, y, frac, col, label, label_t):
    p = eio(prog(t, t0, t0 + 0.5))
    if p <= 0:
        return
    d = ImageDraw.Draw(L)
    x0, x1 = 140, 940
    d.rounded_rectangle((x0, y, x1, y + 64), 32, fill=(241, 245, 249, 255))
    w = max(64, (x1 - x0) * frac * p)
    d.rounded_rectangle((x0, y, x0 + w, y + 64), 32, fill=col)
    a = eo(prog(t, label_t, label_t + 0.35))
    if a > 0:
        stext(L, label, 540, y - 70 + (1 - a) * 16, 62, INK, "InterDisplay-Bold.otf", alpha=a, blur=(1 - a) * 8)


def s_mirror(t, L):
    bar(L, t, T("Three"), 600, 1.0, (100, 116, 139, 255), "3 hours planned", T("Three"))
    bar(L, t, T("twenty"), 900, 20 / 180, ACCENT, "20 minutes studied", T("twenty"))
    c = eo(prog(t, T("Same"), T("Same") + 0.4))
    if c > 0:
        stext(L, "Same.", 540, 1220 + (1 - c) * 20, 170, ACCENT, SERIF_I, sh_opacity=0.3, alpha=c, blur=(1 - c) * 10,
              scale=lerp(1.1, 1, c))


def s_tool(t, L):
    swords(L, [("Try", T("Try")), ("25", T("twenty", 2)), ("minutes,", T("minutes", 2))], t, 540, 380, 84,
           styles={1: ("InterDisplay-Black.otf", 84, ACCENT)})
    swords(L, [("then", T("then")), ("a", T("a", 2)), ("break.", T("break"))], t, 540, 490, 70, color=INK2)
    shot_in(L, t, T("Try") - 0.05, FULL, 1030, 760)
    b = eo(prog(t, T("break"), T("break") + 0.4))
    if b > 0:
        stext(L, "Real Pomodoro Timer on BoringTools", 540, 1500, 40, INK2, "Inter-SemiBold.otf", sh_opacity=0.25, alpha=b)


S_END = end_scene(T, "Pomodoro Timer", T("Pomodoro"), T("BoringTools"), T("free"), T("signup"),
                  [("Send", T("Send")), ("this", T("this")), ("to", T("to", 2)), ("someone", T("someone"))],
                  "like this.", T("like", 2), T("If"), T("welcome", 2),
                  if_words=[("If", T("If")), ("it's", T("it's")), ("you,", T("you"))])

TW = T("Welcome")
SCENES = [
    (s_hook, 0, TW - 0.1),
    (SER, TW - 0.05, TW + SERIES_DUR - 0.05),
    (s_mirror, TW + SERIES_DUR - 0.1, T("Try") - 0.1),
    (s_tool, T("Try") - 0.1, T("Pomodoro") - 0.1),
    (S_END, T("Pomodoro") - 0.1, DUR + 1),
]
R = LightReel(SCENES, DUR, nopush=(SER,))

if __name__ == "__main__":
    R.cli("focus")
