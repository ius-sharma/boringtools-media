"""freelance2 (15 Dec 2026, 2:00 PM): Hinglish (V4) question hook. Mirror: the freelancer who says yes when the client says
"budget tight hai". Proof: real Freelancer Pricing Calculator Negotiation Mode result (screenshot 09-36-43-541Z):
client budget 25000 -> verdict "Reject", below break-even cost (₹69,048), standard quote ₹133,977. On screen by ~1.6 s (V1)."""
from bbu_common import *

T = Words("freelance2")
DUR = round(T.end() + 0.7, 2)
SHOT = "09-36-43-541Z"
NEG = (18, 364, 508, 668)            # Negotiation Mode card: budget 25000, verdict Reject, break-even warning
VERDICT = (42, 518, 484, 642)        # verdict box only


def shot_in(L, t, t_in, crop, cy, cw, t_out=None):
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


def s_hook(t, L):
    swords(L, [("Client:", -0.34)], t, 540, 380, 72, color=INK2, dur=0.28)
    c = eo(prog(t, 0.0, 0.35))
    if c > 0:
        stext(L, "“budget tight hai”", 540, 500 + (1 - c) * 20, 110, ACCENT, SERIF_I, sh_opacity=0.3, alpha=c, blur=(1 - c) * 12)
    swords(L, [("Aur", T("aur")), ("tumne", T("tumne")), ("haan", T("haan")), ("bol", T("bol")), ("diya?", T("diya"))],
           t, 540, 650, 80, "InterDisplay-Black.otf", styles={2: ("InterDisplay-Black.otf", 80, ACCENT)})
    shot_in(L, t, 1.0, NEG, 1150, 900)


SER = series_scene(T("Welcome"))


def s_tool(t, L):
    swords(L, [("₹25,000", T("Twenty")), ("daalo,", T("daalo"))], t, 540, 400, 96, "InterDisplay-Black.otf",
           styles={0: ("InterDisplay-Black.otf", 96, ACCENT)})
    swords(L, [("calculator", T("calculator")), ("seedha", T("seedha")), ("bolta", T("bolta")), ("hai:", T("bolta") + 0.24)],
           t, 540, 520, 62, color=INK2)
    shot_in(L, t, T("Twenty"), VERDICT, 880, 960)
    c = eo(prog(t, T("reject"), T("reject") + 0.4))
    if c > 0:
        stext(L, "Reject.", 540, 1290 + (1 - c) * 20, 190, ACCENT, SERIF_I, sh_opacity=0.3, alpha=c, blur=(1 - c) * 10,
              scale=lerp(1.12, 1, c))
        stext(L, "Real result: Freelancer Pricing Calculator", 540, 1450, 40, INK2, "Inter-SemiBold.otf", sh_opacity=0.25, alpha=c)


S_END = end_scene(T, "Freelancer Pricing Calculator", T("Freelancer"), T("BoringTools"), T("free"), T("signup"),
                  [("Ye", T("Ye")), ("us", T("us")), ("dost", T("dost")), ("ko", T("ko"))],
                  "bhejo.", T("bhejo"), T("Agar"), T("welcome", 2),
                  if_words=[("Agar", T("Agar")), ("ye", T("ye", 2)), ("tum", T("tum")), ("ho,", T("ho"))], tool_size=56)

TW = T("Welcome")
SCENES = [
    (s_hook, 0, TW - 0.1),
    (SER, TW - 0.05, TW + SERIES_DUR - 0.05),
    (s_tool, TW + SERIES_DUR - 0.1, T("Freelancer") - 0.1),
    (S_END, T("Freelancer") - 0.1, DUR + 1),
]
R = LightReel(SCENES, DUR, nopush=(SER,))

if __name__ == "__main__":
    R.cli("freelance2")
