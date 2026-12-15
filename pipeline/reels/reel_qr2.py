"""qr2 (16 Dec 2026, 2:00 PM): negative-command hook (feeling, V2), english.
Mirror: the shop/person who prints a QR they screenshotted from WhatsApp, and nobody can scan it.
Proof: real QR Code Generator screenshot (09-38-26-905Z): Live QR Studio, export 512px / 1024px HD / 4K Print,
Download PNG (1024px HD), Vector SVG, "100% Client-Side • Never sent to any server". Sharp QR on screen by ~2.3 s (V1).
Voice sped up 1.15x."""
from bbu_common import *
from PIL import ImageFilter

T = Words("qr2")
DUR = round(T.end() + 0.7, 2)
SHOT = "09-38-26-905Z"
QR = (124, 168, 402, 446)            # the QR code preview
EXPORT = (36, 515, 488, 632)         # export resolution: 512px / 1024px HD / 4K Print + Download PNG
SAFE = (36, 752, 488, 786)           # 100% Client-Side • Never sent to any server


def card_layer(crop, cy, cw, extra=0):
    ch = int(cw * (crop[3] - crop[1]) / (crop[2] - crop[0])) + extra
    C = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cover_card(C, SHOT, crop, 540, cy, cw, ch, pad=20)
    return C


_CACHE = {}


def qr_layers():
    if not _CACHE:
        sharp = card_layer(QR, 1150, 620)
        # "screenshot of a screenshot": downscale/upscale + blur, slightly washed out
        s = sharp.resize((W // 9, H // 9), Image.BILINEAR).resize((W, H), Image.BILINEAR).filter(ImageFilter.GaussianBlur(6))
        _CACHE["sharp"], _CACHE["blur"] = sharp, s
    return _CACHE["sharp"], _CACHE["blur"]


def s_hook(t, L):
    swords(L, [("Don't", -0.34), ("print", 0.0)], t, 540, 330, 112, "InterDisplay-Black.otf", dur=0.28)
    swords(L, [("the", T("the") - 0.1), ("QR", T("QR") - 0.1), ("you", T("you") - 0.1)], t, 540, 460, 84)
    swords(L, [("screenshotted", T("screenshotted") - 0.1), ("from", T("from") - 0.1)], t, 540, 570, 66, color=INK2)
    c = eo(prog(t, T("WhatsApp") - 0.1, T("WhatsApp") + 0.35))
    if c > 0:
        stext(L, "WhatsApp.", 540, 690 + (1 - c) * 24, 130, ACCENT, SERIF_I, sh_opacity=0.3, alpha=c, blur=(1 - c) * 12,
              scale=lerp(1.1, 1, c))
    sharp, blur = qr_layers()
    q = eo(prog(t, 0.7, 1.05))
    if q <= 0:
        return
    k = eio(prog(t, T("WhatsApp") + 0.2, T("WhatsApp") + 0.6))     # blurry -> real, crisp QR (the result)
    if k < 1:
        L.alpha_composite(scene_xform(blur, alpha=q * (1 - k)), (0, int((1 - q) * 50)))
        a = (1 - k) * q
        stext(L, "screenshot of a screenshot", 540, 1530, 40, INK2, "Inter-SemiBold.otf", sh_opacity=0.25, alpha=a)
    if k > 0:
        L.alpha_composite(scene_xform(sharp, alpha=k), (0, 0))
        stext(L, "Fresh from QR Code Generator", 540, 1530, 40, INK2, "Inter-SemiBold.otf", sh_opacity=0.25, alpha=k)


SER = series_scene(T("Welcome"))


def s_body(t, L):
    swords(L, [("Blurry", T("Blurry")), ("QR,", T("QR", 2))], t, 540, 340, 92, "InterDisplay-Black.otf")
    swords(L, [("nobody", T("nobody")), ("scans.", T("scans"))], t, 540, 450, 80, styles={1: ("InterDisplay-Black.otf", 80, ACCENT)})
    sharp, blur = qr_layers()
    out = eio(prog(t, T("Make") - 0.15, T("Make") + 0.2))
    q = eo(prog(t, T("Blurry") - 0.1, T("Blurry") + 0.3))
    if q > 0 and out < 1:
        B = scene_xform(blur, alpha=q * (1 - out), scale=0.85)
        L.alpha_composite(B, (0, -80))
        x = eo(prog(t, T("scans"), T("scans") + 0.3))
        if x > 0:
            d = ImageDraw.Draw(L)
            cx, cy, r = 540, 1060, 170 * x
            for s in (1, -1):
                d.line((cx - r, cy - s * r, cx + r, cy + s * r), fill=ACCENT[:3] + (int(255 * x * (1 - out)),), width=26)
    m = eo(prog(t, T("Make") - 0.05, T("Make") + 0.3))
    if m > 0:
        swords(L, [("Make", T("Make")), ("a", T("a")), ("fresh", T("fresh")), ("one", T("one"))], t, 540, 640, 70)
        c = eo(prog(t, T("4K") - 0.1, T("4K") + 0.3))
        if c > 0:
            stext(L, "in 4K.", 540, 770 + (1 - c) * 20, 130, ACCENT, SERIF_I, sh_opacity=0.3, alpha=c, blur=(1 - c) * 10)
        E = card_layer(EXPORT, 1080, 920, 30)
        L.alpha_composite(scene_xform(E, alpha=m, blur=(1 - m) * 10), (0, int((1 - m) * 60)))
        S = card_layer(SAFE, 1330, 860, 30)
        L.alpha_composite(scene_xform(S, alpha=c if c > 0 else 0), (0, 0))


S_END = end_scene(T, "QR Code Generator", T("QR", 3), T("BoringTools"), T("free"), T("signup"),
                  [("Send", T("Send")), ("this", T("this")), ("to", T("to", 2)), ("someone", T("someone"))],
                  "like this.", T("like"), T("If"), T("welcome", 2),
                  if_words=[("If", T("If")), ("it's", T("it's")), ("you,", T("you", 2))])

TW = T("Welcome")
SCENES = [
    (s_hook, 0, TW - 0.1),
    (SER, TW - 0.05, TW + SERIES_DUR - 0.05),
    (s_body, TW + SERIES_DUR - 0.1, T("QR", 3) - 0.1),
    (S_END, T("QR", 3) - 0.1, DUR + 1),
]
R = LightReel(SCENES, DUR, nopush=(SER,))

if __name__ == "__main__":
    R.cli("qr2")
