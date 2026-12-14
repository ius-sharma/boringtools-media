"""nosignup (15 Dec 2026, 9:00 AM): V3 remake of "Most online tools ask for a signup, show you ads..." (15 Nov, 319 views).
Mirror: the person who closes the tab the second a signup box pops up. Hook family: remake-contrarian-flip.
Proof: a real BoringTools tool page (CGPA Target Planner result, screenshot 09-36-21-678Z) incl. its real line
"Everything runs locally inside your browser". Popups are plain and unbranded (light_ui.popup). Tool on screen by ~2.6 s (V1)."""
from bbu_common import *

T = Words("nosignup")
DUR = round(T.end() + 0.7, 2)
SHOT = "09-36-21-678Z"
PROOF = (16, 185, 510, 528)          # privacy box + current / target / required cards

POPS = [(260, 1000, "signup", -6, 0.1), (820, 1120, "verify", 5, 0.5), (300, 1350, "otp", 4, 0.9),
        (800, 1420, "signup", -4, 1.3), (540, 1180, "signup", 2, 1.7)]


def villains(L, t, gone_t):
    g = eio(prog(t, gone_t, gone_t + 0.35))
    for x, y, k, r, t0 in POPS:
        p = eo(prog(t, t0, t0 + 0.4))
        if p > 0 and g < 1:
            popup(L, x, y + (1 - p) * 60 + 200 * g, k, alpha=0.9 * p * (1 - g), blur=g * 12,
                  scale=0.72 * lerp(0.85, 1, p), rot=r)


def proof_card(L, t, t_in, cy, cw=860):
    q = prog(t, t_in - 0.1, t_in + 0.35)
    if q <= 0:
        return
    ch = int(cw * (PROOF[3] - PROOF[1]) / (PROOF[2] - PROOF[0])) + 40
    C = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cover_card(C, SHOT, PROOF, 540, cy, cw, ch, pad=20)
    C = scene_xform(C, alpha=min(1, q * 2), blur=(1 - min(1, q * 1.6)) * 10)
    L.alpha_composite(C, (0, int((1 - eback(q, 1.3)) * 60)))


def s_hook(t, L):
    villains(L, t, T("email") + 0.15)
    swords(L, [("Most", -0.34), ("free", -0.3), ("tools", 0.1)], t, 540, 400, 100, "InterDisplay-Black.otf", dur=0.28)
    swords(L, [("aren't", T("aren't") - 0.1), ("free.", T("free", 2) - 0.1)], t, 540, 530, 100, "InterDisplay-Black.otf",
           styles={1: ("InterDisplay-Black.otf", 100, ACCENT)})
    swords(L, [("They", T("They")), ("want", T("want")), ("your", T("your")), ("email", T("email")), ("first.", T("first"))],
           t, 540, 660, 62, color=INK2)
    proof_card(L, t, T("first") + 0.05, 1150)
    a = eo(prog(t, T("first") + 0.3, T("first") + 0.6))
    if a > 0:
        pill(L, 540, 775, "No signup. It just opens.", 46, alpha=a)


SER = series_scene(T("Welcome"))


def s_mirror(t, L):
    swords(L, [("Close", T("Close")), ("the", T("the")), ("tab", T("tab"))], t, 540, 400, 96, "InterDisplay-Black.otf")
    swords(L, [("when", T("when")), ("a", T("a")), ("signup", T("signup")), ("box", T("box")), ("pops", T("pops")),
               ("up?", T("up"))], t, 540, 520, 62, color=INK2)
    p = eo(prog(t, T("signup") - 0.05, T("signup") + 0.35))
    g = eio(prog(t, T("Same") - 0.25, T("Same") + 0.1))
    if p > 0 and g < 1:
        popup(L, 540, 900 + (1 - p) * 60, "signup", alpha=p * (1 - g), scale=lerp(0.85, 1, p) * (1 - 0.3 * g), blur=g * 14)
    mv = eio(prog(t, T("pops"), T("up") + 0.3))
    if mv > 0 and g < 1:
        cursor(L, lerp(980, 875, mv), lerp(1400, 760, mv), alpha=1 - g, click=prog(t, T("up") + 0.3, T("up") + 0.6))
    c = eo(prog(t, T("Same"), T("Same") + 0.4))
    if c > 0:
        stext(L, "Same.", 540, 980 + (1 - c) * 20, 190, ACCENT, SERIF_I, sh_opacity=0.3, alpha=c, blur=(1 - c) * 10,
              scale=lerp(1.1, 1, c))


def s_tool(t, L):
    p = eo(prog(t, T("BoringTools") - 0.05, T("BoringTools") + 0.4))
    if p > 0:
        w1 = text_w("Boring", "InterDisplay-Black.otf", 130); w2 = text_w("Tools", "InterDisplay-Black.otf", 130)
        x0 = 540 - (w1 + w2) / 2
        stext(L, "Boring", x0, 400 + (1 - p) * 30, 130, INK, "InterDisplay-Black.otf", anchor="l", alpha=p, blur=(1 - p) * 12)
        q = eo(prog(t, T("BoringTools") + 0.15, T("BoringTools") + 0.55))
        stext(L, "Tools", x0 + w1, 400 + (1 - q) * 30, 130, ACCENT, "InterDisplay-Black.otf", anchor="l", alpha=q, blur=(1 - q) * 12)
    swords(L, [("tools", T("tools", 2)), ("just", T("just")), ("open", T("open")), ("and", T("and")), ("work.", T("work"))],
           t, 540, 540, 70, color=INK2, styles={2: ("InterDisplay-Black.otf", 70, ACCENT), 4: ("InterDisplay-Black.otf", 70, ACCENT)})
    proof_card(L, t, T("tools", 2), 1000)
    b = eo(prog(t, T("open"), T("open") + 0.4))
    if b > 0:
        stext(L, "Real BoringTools page: CGPA Target Planner", 540, 1440, 40, INK2, "Inter-SemiBold.otf", sh_opacity=0.25, alpha=b)


KICK = T("free", 3) - 0.35
S_END = end_scene(T, "Every tool on", KICK, KICK + 0.1, T("free", 3), T("signup", 2),
                  [("Send", T("Send")), ("this", T("this")), ("to", T("to", 2)), ("someone", T("someone"))],
                  "like this.", T("like"), T("If"), T("welcome", 2),
                  if_words=[("If", T("If")), ("it's", T("it's")), ("you,", T("you"))])

TW = T("Welcome")
SCENES = [
    (s_hook, 0, TW - 0.1),
    (SER, TW - 0.05, TW + SERIES_DUR - 0.05),
    (s_mirror, TW + SERIES_DUR - 0.1, T("BoringTools") - 0.1),
    (s_tool, T("BoringTools") - 0.1, KICK - 0.05),
    (S_END, KICK - 0.05, DUR + 1),
]
R = LightReel(SCENES, DUR, nopush=(SER,))

if __name__ == "__main__":
    R.cli("nosignup")
