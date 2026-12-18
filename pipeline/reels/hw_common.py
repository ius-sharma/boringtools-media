"""Shared build for the 18 Dec 2026 Text to Handwriting G5 variations (handwriting2 english, handwriting3 hinglish).
G5: "Hate your handwriting? Same." (10 Dec) reached 121 views = 5.76x the 18 Dec median (21). Same angle, same hook family (question + "Same.").
Proof: real Text to Handwriting screenshots only: text editor (09-37-21-304Z), live handwritten preview (09-37-46-439Z),
download row PNG / JPG / PDF (09-37-30-524Z). The messy page in the hook is a generic drawing (the viewer's own notes).
Real result (handwritten preview) on screen by ~2.0 s (V1)."""
import functools
from bbu_common import *

EDITOR = ("09-37-21-304Z", (40, 640, 486, 950))     # typed Newton's-laws text in the editor
PREVIEW = ("09-37-46-439Z", (44, 545, 484, 860))     # live handwritten page preview
DL = ("09-37-30-524Z", (36, 560, 490, 640))          # Download PNG / JPG / PDF


@functools.lru_cache(2)
def messy_page(w=720, h=520):
    rng = np.random.default_rng(3)
    im = Image.new("RGBA", (w + 160, h + 160), (0, 0, 0, 0))
    im.alpha_composite(soft_shadow(w, h, 26, opacity=0.18))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((80, 80, 80 + w, 80 + h), 26, fill=(253, 252, 247, 255), outline=(226, 232, 240, 255), width=3)
    for k in range(8):
        y = 80 + 60 + k * 56
        d.line([(100, y + 20), (60 + w, y + 20)], fill=(186, 214, 240, 255), width=2)
    d.line([(170, 82), (170, 78 + h)], fill=(240, 150, 150, 255), width=3)
    for k in range(7):
        y0 = 80 + 62 + k * 56; x = 190; pts = []
        xe = 80 + w - 40 - rng.integers(0, 190)
        while x < xe:
            pts.append((x, y0 + rng.normal(0, 9) + 8 * np.sin(x * 0.23)))
            x += rng.integers(7, 14)
            if rng.random() < 0.08:
                if len(pts) > 1: d.line(pts, fill=(30, 50, 110, 255), width=4, joint="curve")
                pts = []; x += 20
        if len(pts) > 1: d.line(pts, fill=(30, 50, 110, 255), width=4, joint="curve")
    return im


_C = {}


def layer(key, cy, cw):
    if (key, cy, cw) not in _C:
        f, crop = {"ed": EDITOR, "pv": PREVIEW, "dl": DL}[key]
        ch = int(cw * (crop[3] - crop[1]) / (crop[2] - crop[0]))
        C = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        cover_card(C, f, crop, 540, cy, cw, ch, pad=16)
        _C[(key, cy, cw)] = C
    return _C[(key, cy, cw)]


def build(name, hook1, hook2, tool1, tool2, close, hinglish=False):
    """hook1/hook2/tool1/tool2: [(word, t)] lines. close: dict for end_scene."""
    T = Words(name)
    DUR = round(T.end() + 0.7, 2)
    t_same = T("Same")
    t_swap = t_same + 0.25

    def s_hook(t, L):
        swords(L, hook1, t, 540, 300, 84, "InterDisplay-Black.otf", dur=0.28)
        swords(L, hook2, t, 540, 410, 84, "InterDisplay-Black.otf", dur=0.28)
        c = eo(prog(t, t_same - 0.1, t_same + 0.3))
        if c > 0:
            stext(L, "Same.", 540, 545 + (1 - c) * 20, 130, ACCENT, SERIF_I, sh_opacity=0.3, alpha=c, blur=(1 - c) * 10)
        a = eo(prog(t, 0.1, 0.5))
        k = eio(prog(t, t_swap, t_swap + 0.45))      # messy notes -> real handwritten page (the result)
        if a > 0 and k < 1:
            place(L, messy_page(), 540 + 5 * np.sin(t * 9) * (1 - k), 1060 + (1 - a) * 40, scale=lerp(0.9, 1, a) * (1 - 0.06 * k),
                  alpha=a * (1 - k), blur=(1 - a) * 10 + k * 14)
            stext(L, "your notes" if not hinglish else "tumhare notes", 540, 1420, 44, INK2, "Inter-SemiBold.otf",
                  sh_opacity=0.25, alpha=a * (1 - k))
        if k > 0:
            L.alpha_composite(scene_xform(layer("pv", 1060, 760), scale=lerp(1.06, 1, k), alpha=k))
            stext(L, "Text to Handwriting", 540, 1440, 48, ACCENT, "InterDisplay-Bold.otf", sh_opacity=0.25, alpha=k)

    def s_tool(t, L):
        swords(L, tool1, t, 540, 300, 80, "InterDisplay-Black.otf")
        swords(L, tool2, t, 540, 400, 62, "InterDisplay-Black.otf",
               styles={len(tool2) - 2: ("InterDisplay-Black.otf", 62, ACCENT), len(tool2) - 1: ("InterDisplay-Black.otf", 62, ACCENT)}
               if not hinglish else {1: ("InterDisplay-Black.otf", 62, ACCENT), 2: ("InterDisplay-Black.otf", 62, ACCENT)})
        t0 = tool1[0][1]
        q = eback(prog(t, t0 - 0.1, t0 + 0.35), 1.3)
        if q > 0:
            L.alpha_composite(scene_xform(layer("ed", 700, 580), scale=lerp(0.92, 1, min(q, 1.05)), alpha=min(1, q * 1.5)))
        tn = tool2[0][1]
        p = eback(prog(t, tn - 0.05, tn + 0.4), 1.3)
        if p > 0:
            stext(L, "↓", 540, 945, 70, ACCENT, "InterDisplay-Black.otf", alpha=min(1, p))
            L.alpha_composite(scene_xform(layer("pv", 1180, 580), scale=lerp(0.9, 1, min(p, 1.05)), alpha=min(1, p * 1.5)))
        d = eo(prog(t, tn + 0.6, tn + 1.0))
        if d > 0:
            L.alpha_composite(scene_xform(layer("dl", 1470, 540), alpha=d, dy=int((1 - d) * 30)))

    SER = series_scene(T("Welcome"))
    S_END = end_scene(T, "Text to Handwriting", close["kick"], T("BoringTools"), T("free"), T("signup"),
                      close["send"], close["cb"], close["cb_t"], close["if_t"], T("welcome", 2),
                      if_words=close["if_words"], tool_size=60)
    TW = T("Welcome")
    k0 = close["kick"]
    scenes = [
        (s_hook, 0, TW - 0.1),
        (SER, TW - 0.05, TW + SERIES_DUR - 0.05),
        (s_tool, TW + SERIES_DUR - 0.1, k0 - 0.1),
        (S_END, k0 - 0.1, DUR + 1),
    ]
    return T, DUR, LightReel(scenes, DUR, nopush=(SER,))
