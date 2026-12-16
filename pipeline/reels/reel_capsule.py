"""capsule (16 Dec 2026, 7:30 PM): contrast-pair hook (feeling, V2), english.
Mirror: the person who says "new me" every December and is the same me every January.
No screenshot of Digital Time Capsule in the repo. Only real facts from the live page (www.boringtoolsai.com/digital-time-capsule,
fetched 16 Dec 2026): tool name, "Lock Capsule" button, unlock presets "1 month to 10 years", "Runs in browser. Data stays on your device."
The capsule card is a generic, unbranded mock with those real labels only; no invented values. Tool card on screen by ~1.6 s (V1).
Voice sped up 1.15x."""
from bbu_common import *

T = Words("capsule")
DUR = round(T.end() + 0.7, 2)


def lock_icon(d, cx, cy, s=1.0, col=ACCENT, closed=1.0):
    w, h = 64 * s, 52 * s
    sh = (1 - closed) * 18 * s
    d.arc((cx - 22 * s, cy - h / 2 - 40 * s - sh, cx + 22 * s, cy - h / 2 + 8 * s - sh), 180, 360, fill=col, width=int(9 * s))
    d.line((cx - 22 * s + 4 * s, cy - h / 2 - 16 * s - sh, cx - 22 * s + 4 * s, cy - h / 2 - sh + 4), fill=col, width=int(9 * s))
    d.line((cx + 22 * s - 4 * s, cy - h / 2 - 16 * s - sh, cx + 22 * s - 4 * s, cy - h / 2 - sh + 4), fill=col, width=int(9 * s))
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), int(10 * s), fill=col)


def capsule_card(L, cx, cy, a=1.0, typed=1.0, years=None, press=0.0, locked=0.0, scale=1.0, blur=0):
    """Generic note card: title 'Digital Time Capsule', placeholder lines, unlock chip, real 'Lock Capsule' button."""
    w, h = 760, 620
    P = Image.new("RGBA", (w + 160, h + 160), (0, 0, 0, 0))
    P.alpha_composite(soft_shadow(w, h, 30, opacity=0.2))
    d = ImageDraw.Draw(P)
    d.rounded_rectangle((80, 80, 80 + w, 80 + h), 30, fill=(255, 255, 255, 255), outline=(226, 232, 240, 255), width=3)
    lock_icon(d, 150, 150, 0.7, closed=locked)
    d.text((200, 150), "Digital Time Capsule", font=font("InterDisplay-Bold.otf", 46), fill=INK, anchor="lm")
    d.line((120, 215, 80 + w - 40, 215), fill=(226, 232, 240, 255), width=3)
    n = typed * 4
    for i in range(4):
        f = max(0.0, min(1.0, n - i))
        if f <= 0:
            break
        y = 255 + i * 52
        full = 80 + w - 60 - (i % 3) * 90
        d.rounded_rectangle((120, y, 120 + (full - 120) * f, y + 20), 9, fill=(226, 232, 240, 255))
    # unlock chip
    d.text((120, 500), "Unlock in", font=font("Inter-SemiBold.otf", 36), fill=INK2, anchor="lm")
    if years:
        tw = text_w(years, "InterDisplay-Bold.otf", 40)
        d.rounded_rectangle((300, 470, 300 + tw + 50, 530), 30, fill=(255, 237, 213, 255), outline=ACCENT, width=3)
        d.text((325, 500), years, font=font("InterDisplay-Bold.otf", 40), fill=ACCENT, anchor="lm")
    # button
    bs = 1 - 0.05 * press
    bx0, bx1, by0, by1 = 120, 80 + w - 40, 570, 660
    mx, my = (bx0 + bx1) / 2, (by0 + by1) / 2
    hw, hh = (bx1 - bx0) / 2 * bs, (by1 - by0) / 2 * bs
    d.rounded_rectangle((mx - hw, my - hh, mx + hw, my + hh), 45, fill=ACCENT)
    d.text((mx, my), "Lock Capsule", font=font("InterDisplay-Bold.otf", 46), fill=(255, 255, 255, 255), anchor="mm")
    place(L, P, cx, cy, alpha=a, scale=scale, blur=blur)


def s_hook(t, L):
    # line 1 (readable from frame 0)
    swords(L, [("Every", -0.34), ("December:", -0.3)], t, 540, 330, 92, "InterDisplay-Black.otf", dur=0.28)
    c = eo(prog(t, T("new") - 0.1, T("new") + 0.3))
    if c > 0:
        stext(L, "new me.", 540, 450 + (1 - c) * 20, 120, ACCENT, SERIF_I, sh_opacity=0.3, alpha=c, blur=(1 - c) * 10)
    swords(L, [("Every", T("Every", 2) - 0.1), ("January:", T("Every", 2) + 0.25)], t, 540, 590, 92, "InterDisplay-Black.otf", dur=0.28)
    s = eo(prog(t, T("same") - 0.1, T("same") + 0.3))
    if s > 0:
        stext(L, "same me.", 540, 710 + (1 - s) * 20, 120, INK2, SERIF_I, sh_opacity=0.3, alpha=s, blur=(1 - s) * 10)
        strike(L, 380, 700, 452, frac=eo(prog(t, T("same"), T("same") + 0.4)), alpha=s)
    # the fix, on screen by ~1.6 s
    q = prog(t, 1.2, 1.7)
    if q > 0:
        capsule_card(L, 540, 1170, a=min(1, q * 2), typed=eio(prog(t, 1.5, 3.4)), years=("10 years" if t > 2.6 else None),
                     scale=lerp(0.9, 0.86, 1) * lerp(0.92, 1, eback(q, 1.3)))


SER = series_scene(T("Welcome"))


def s_tool(t, L):
    swords(L, [("Lock", T("Lock")), ("a", T("a")), ("note", T("note"))], t, 540, 330, 84, "InterDisplay-Black.otf")
    swords(L, [("to", T("to", 2)), ("future", T("future")), ("you.", T("you"))], t, 540, 440, 84, "InterDisplay-Black.otf",
           styles={1: ("InterDisplay-Black.otf", 84, ACCENT), 2: ("InterDisplay-Black.otf", 84, ACCENT)})
    q = prog(t, T("Lock") - 0.15, T("Lock") + 0.3)
    if q > 0:
        yrs = "1 month" if t < T("ten") else "10 years"
        press = max(0, 1 - abs(t - (T("years") + 0.25)) / 0.15)
        lk = eo(prog(t, T("years") + 0.25, T("years") + 0.55))
        capsule_card(L, 540, 980, a=min(1, q * 2), typed=eio(prog(t, T("Lock"), T("future") + 0.3)), years=yrs,
                     press=press, locked=lk, scale=lerp(0.92, 1, eback(q, 1.3)))
        mv = eio(prog(t, T("up"), T("years") + 0.2))
        if mv > 0:
            cursor(L, lerp(960, 600, mv), lerp(1500, 1250, mv), click=prog(t, T("years") + 0.25, T("years") + 0.6))
    u = eo(prog(t, T("ten") - 0.05, T("ten") + 0.35))
    if u > 0:
        stext(L, "up to 10 years", 540, 1430 + (1 - u) * 16, 64, ACCENT, "InterDisplay-Bold.otf", sh_opacity=0.25, alpha=u)
        stext(L, "Runs in browser. Data stays on your device.", 540, 1510, 38, INK2, "Inter-SemiBold.otf", sh_opacity=0.25, alpha=u)


S_END = end_scene(T, "Digital Time Capsule", T("Time"), T("BoringTools"), T("free"), T("signup"),
                  [("Send", T("Send")), ("this", T("this")), ("to", T("to", 4)), ("someone", T("someone"))],
                  "like this.", T("like"), T("If"), T("welcome", 2),
                  if_words=[("If", T("If")), ("it's", T("it's")), ("you,", T("you", 2))], tool_size=60)

TW = T("Welcome")
SCENES = [
    (s_hook, 0, TW - 0.1),
    (SER, TW - 0.05, TW + SERIES_DUR - 0.05),
    (s_tool, TW + SERIES_DUR - 0.1, T("Time") - 0.1),
    (S_END, T("Time") - 0.1, DUR + 1),
]
R = LightReel(SCENES, DUR, nopush=(SER,))

if __name__ == "__main__":
    R.cli("capsule")
