"""milestone (19 Dec 2026, 7:30 PM): G6 milestone reel, english, new hook family "milestone-question".
Real result only: "Hate your handwriting? Same." (10 Dec) is the most-watched reel of the last 30 days (not all-time: Nov pomodoro 448), so the screen says "(this month)", 121 views (Buffer, 19 Dec),
and its variation handwriting2 got 116 views in under a day. No invented numbers or comments: the comment box is an empty mock
("Add a comment...") that types "your situation". Result (real Text to Handwriting preview + 121 views) on screen by ~1.7 s (V1).
Voice sped up 1.12x."""
from hw_common import *

NAME = "milestone"
T = Words(NAME)
DUR = round(T.end() + 0.7, 2)
TW = T("Welcome")
K0 = T("Text")
t_the = T("The")


def comment_box(L, t, t0, alpha):
    w, h = 820, 130
    P = Image.new("RGBA", (w + 160, h + 160), (0, 0, 0, 0))
    P.alpha_composite(soft_shadow(w, h, h // 2, opacity=0.18, blur=18, dy=8))
    d = ImageDraw.Draw(P)
    d.rounded_rectangle((80, 80, 80 + w, 80 + h), h // 2, fill=(255, 255, 255, 255), outline=(226, 232, 240, 255), width=3)
    s = "your situation"
    n = int(len(s) * prog(t, t0, t0 + 0.9))
    if n == 0:
        d.text((80 + 60, 80 + h / 2), "Add a comment...", font=font("Inter-SemiBold.otf", 44), fill=(148, 163, 184, 255), anchor="lm")
    else:
        d.text((80 + 60, 80 + h / 2), s[:n], font=font("InterDisplay-Bold.otf", 50), fill=INK, anchor="lm")
        if int(t * 3) % 2 == 0 or n < len(s):
            x = 80 + 60 + text_w(s[:n], "InterDisplay-Bold.otf", 50) + 6
            d.line([(x, 80 + h / 2 - 30), (x, 80 + h / 2 + 30)], fill=ACCENT, width=4)
    d.text((80 + w - 60, 80 + h / 2), "Post", font=font("InterDisplay-Bold.otf", 46),
           fill=ACCENT if n == len(s) else (253, 186, 140, 255), anchor="rm")
    place(L, P, 540, 1100, alpha=alpha)


def s_hook(t, L):
    swords(L, [("Our", -0.34), ("most-watched", T("most-watched") - 0.1), ("reel?", T("reel") - 0.1)], t, 540, 300, 74,
           "InterDisplay-Black.otf", dur=0.28)
    m = eo(prog(t, T("reel") - 0.05, T("reel") + 0.3))     # "most-watched" is true for the last 30 days only (Nov pomodoro 448 was higher)
    if m > 0:
        stext(L, "(this month)", 540, 362, 40, INK2, "Inter-SemiBold.otf", sh_opacity=0.25, alpha=m)
    c = eo(prog(t, T("bad") - 0.15, T("bad") + 0.3))
    if c > 0:
        stext(L, "Bad handwriting.", 540, 445 + (1 - c) * 20, 116, ACCENT, SERIF_I, sh_opacity=0.3, alpha=c, blur=(1 - c) * 10)
    a = eback(prog(t, t_the - 0.15, t_the + 0.35), 1.3)       # real tool result + real view count
    if a > 0:
        L.alpha_composite(scene_xform(layer("pv", 1010, 720), scale=lerp(0.9, 1, min(a, 1.05)), alpha=min(1, a * 1.5)))
    b = eo(prog(t, t_the + 0.25, t_the + 0.6))
    if b > 0:
        pill(L, 540, 1420 + (1 - b) * 30, "121 views · top this month", size=52, alpha=b)
        stext(L, '"Hate your handwriting? Same."', 540, 1545, 40, INK2, "Inter-SemiBold.otf", sh_opacity=0.25, alpha=b)


def s_ask(t, L):
    swords(L, [("What", T("what") - 0.05), ("should", T("should") - 0.05), ("we", T("we") - 0.05),
               ("cover", T("cover") - 0.05), ("next?", T("next") - 0.05)], t, 540, 330, 66, "InterDisplay-Black.otf")
    tc = T("Comment")
    swords(L, [("Comment", tc), ("your", T("your")), ("situation.", T("situation"))], t, 540, 430, 66, "InterDisplay-Black.otf",
           styles={2: ("InterDisplay-Black.otf", 66, ACCENT)})
    a = eo(prog(t, T("what") - 0.2, T("what") + 0.3))
    if a > 0:
        comment_box(L, t, T("situation"), a)
        stext(L, "the comments decide the next reel", 540, 1260, 40, INK2, "Inter-SemiBold.otf", sh_opacity=0.25, alpha=a)


SER = series_scene(TW)
S_END = end_scene(T, "Text to Handwriting", K0, T("BoringTools"), T("free"), T("signup"),
                  [("Send", T("Send")), ("this", T("this")), ("to", T("to", 3)), ("someone", T("someone"))],
                  "like this.", T("like"), T("If"), T("welcome", 2),
                  if_words=[("If", T("If")), ("it's", T("it's")), ("you,", T("you"))], tool_size=60)
scenes = [
    (s_hook, 0, TW - 0.1),
    (SER, TW - 0.05, TW + SERIES_DUR - 0.05),
    (s_ask, TW + SERIES_DUR - 0.1, K0 - 0.1),
    (S_END, K0 - 0.1, DUR + 1),
]
R = LightReel(scenes, DUR, nopush=(SER,))

if __name__ == "__main__":
    R.cli(NAME)
