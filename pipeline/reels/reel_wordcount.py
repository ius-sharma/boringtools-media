"""wordcount (13 Dec 2026, 12:30 PM): negative command hook. Mirror: the student who opens a blank doc just to count words.
No screenshot of Word Counter in the repo: only the tool's real labels (Words / Characters / No Spaces / Sentences) and its
real privacy line are shown, no invented values."""
from bbu_common import *

T = Words("wordcount")
DUR = round(T.end() + 0.95, 2)


def blank_doc(L, cx, cy, a=1.0, typed=0.0, blur=0):
    """Generic, unbranded blank document page with a blinking caret."""
    w, h = 620, 760
    P = Image.new("RGBA", (w + 160, h + 160), (0, 0, 0, 0))
    P.alpha_composite(soft_shadow(w, h, 26, opacity=0.2))
    d = ImageDraw.Draw(P)
    d.rounded_rectangle((80, 80, 80 + w, 80 + h), 26, fill=(255, 255, 255, 255), outline=(226, 232, 240, 255), width=3)
    d.text((130, 125), "Untitled document", font=font("Inter-SemiBold.otf", 34), fill=(148, 163, 184, 255))
    d.line((130, 185, 80 + w - 50, 185), fill=(226, 232, 240, 255), width=3)
    n = int(typed * 9)
    for i in range(n):
        y = 230 + i * 46
        d.rounded_rectangle((130, y, 80 + w - 50 - (i % 3) * 60, y + 18), 8, fill=(226, 232, 240, 255))
    cyy = 230 + n * 46
    d.rectangle((130, cyy - 8, 134, cyy + 30), fill=INK)
    place(L, P, cx, cy, alpha=a, blur=blur)


def wc_popup(L, cx, cy, a=1.0, s=1.0):
    """Generic 'Word count' dialog (unbranded), no numbers."""
    w, h = 520, 250
    P = Image.new("RGBA", (w + 160, h + 160), (0, 0, 0, 0))
    P.alpha_composite(soft_shadow(w, h, 24, opacity=0.25))
    d = ImageDraw.Draw(P)
    d.rounded_rectangle((80, 80, 80 + w, 80 + h), 24, fill=(255, 255, 255, 255), outline=(203, 213, 225, 255), width=3)
    d.text((120, 115), "Word count", font=font("InterDisplay-Bold.otf", 44), fill=INK)
    for i in range(2):
        y = 200 + i * 56
        d.rounded_rectangle((120, y, 330, y + 20), 8, fill=(226, 232, 240, 255))
        d.rounded_rectangle((470, y, 80 + w - 40, y + 20), 8, fill=(203, 213, 225, 255))
    place(L, P, cx, cy, alpha=a, scale=s)


def s_hook(t, L):
    a = eo(prog(t, -0.3, 0.3))
    ty = eio(prog(t, 0.6, 2.2))
    blank_doc(L, 540, 1130, a=a, typed=ty)
    p = prog(t, T("count") - 0.1, T("count") + 0.3)
    if p > 0:
        wc_popup(L, 610, 1250, a=min(1, p * 2), s=lerp(0.8, 1, eback(p, 1.6)))
    # hook text, readable by frame ~0.3 s
    swords(L, [("Don't", -0.34), ("open", -0.3), ("a", -0.26), ("blank", 0.15), ("doc", 0.3)],
           t, 540, 400, 92, "InterDisplay-Black.otf", dur=0.28)
    swords(L, [("just", T("just") - 0.1), ("to", T("to") - 0.1), ("count", T("count") - 0.1), ("words.", T("your") - 0.1)],
           t, 540, 520, 76, styles={2: ("InterDisplay-Black.otf", 76, ACCENT)})


SER = series_scene(T("Welcome"))


def s_mirror(t, L):
    hero_number(L, t, 1500, T("Fifteen"), T("words", 2) + 0.25, label="words, due at midnight", label_t=T("due"),
                box_t=T("Fifteen") - 0.3, box_dur=1.2, cy=760, size=260)
    c = T("checking")
    swords(L, [("checking", c), ("the", T("the")), ("count", T("count", 2))], t, 540, 1150, 66, color=INK2)
    swords(L, [("every", T("every")), ("two", T("two")), ("lines.", T("lines"))], t, 540, 1240, 66, color=INK2,
           styles={1: ("InterDisplay-Black.otf", 66, ACCENT), 2: ("InterDisplay-Black.otf", 66, ACCENT)})


LABELS = [("Words", ("words", 3)), ("Characters", ("characters", 1)), ("No Spaces", ("characters", 1)), ("Sentences", ("sentences", 1))]


def s_tool(t, L):
    swords(L, [("Paste", T("Paste")), ("it", T("it")), ("into", T("into"))], t, 540, 380, 64, color=INK2)
    p = eo(prog(t, T("Word") - 0.05, T("Word") + 0.4))
    if p > 0:
        w1 = text_w("Word ", "InterDisplay-Black.otf", 130); w2 = text_w("Counter", "InterDisplay-Black.otf", 130)
        x0 = 540 - (w1 + w2) / 2
        stext(L, "Word", x0, 520 + (1 - p) * 30, 130, INK, "InterDisplay-Black.otf", anchor="l", alpha=p, blur=(1 - p) * 12)
        q = eo(prog(t, T("Counter") - 0.05, T("Counter") + 0.4))
        stext(L, "Counter", x0 + w1, 520 + (1 - q) * 30, 130, ACCENT, "InterDisplay-Black.otf", anchor="l", alpha=q, blur=(1 - q) * 12)
    # the tool's 4 real stat labels as cards (no values shown)
    for i, (lab, wd) in enumerate(LABELS):
        t0 = T(*wd) + (0.15 if lab == "No Spaces" else 0)
        q = prog(t, t0 - 0.08, t0 + 0.35)
        if q <= 0:
            continue
        e = eback(q, 1.4)
        cx, cy = (320, 760)[i % 2], 760 + (i // 2) * 230
        C = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        card(C, cx, cy, 400, 190, r=30)
        stext(C, lab, cx, cy - 4, 54, INK, "InterDisplay-Bold.otf", sh_opacity=0.2)
        ImageDraw.Draw(C).rounded_rectangle((cx - 60, cy + 46, cx + 60, cy + 54), 4, fill=ACCENT)
        L.alpha_composite(scene_xform(C, alpha=min(1, q * 2), blur=(1 - min(1, q * 1.6)) * 8), (0, int((1 - e) * 40)))
    b = eo(prog(t, T("instantly"), T("instantly") + 0.4))
    if b > 0:
        stext(L, "Instantly.", 540, 1260 + (1 - b) * 20, 110, ACCENT, SERIF_I, sh_opacity=0.3, alpha=b, blur=(1 - b) * 10)
        stext(L, "Runs in browser. Data stays on your device.", 540, 1400, 40, INK2, "Inter-SemiBold.otf", sh_opacity=0.25, alpha=b)


S_END = end_scene(T, "Word Counter", T("Word", 2), T("BoringTools"), T("free"), T("signup"),
                  [("Send", T("Send")), ("this", T("this")), ("to", T("to", 3)), ("someone", T("someone"))],
                  "who is like this.", T("who"), T("If"), T("welcome", 2))

TW = T("Welcome")
SCENES = [
    (s_hook, 0, TW - 0.1),
    (SER, TW - 0.05, TW + SERIES_DUR - 0.05),
    (s_mirror, TW + SERIES_DUR - 0.1, T("Paste") - 0.1),
    (s_tool, T("Paste") - 0.1, T("Word", 2) - 0.1),
    (S_END, T("Word", 2) - 0.1, DUR + 1),
]
R = LightReel(SCENES, DUR, nopush=(SER,))

if __name__ == "__main__":
    R.cli("wordcount")
