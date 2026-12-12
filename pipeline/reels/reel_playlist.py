"""playlist (13 Dec 2026, 6:00 PM): rare-breed hook. Mirror: the student who saves every playlist and never gets past video 3.
Tool: Playlist IQ (boringtoolsai.com/youtube-playlist-analyzer). No screenshot in the repo, so only real facts from the page
are shown: total hours at 1x / 1.25x / 1.5x / 1.75x / 2x, and a daily study schedule. No invented hours."""
from bbu_common import *

T = Words("playlist")
DUR = round(T.end() + 0.95, 2)


def video_row(L, cx, cy, played, a=1.0, blur=0):
    """Generic, unbranded playlist row: thumbnail with play icon, two grey title bars, progress bar."""
    w, h = 780, 150
    P = Image.new("RGBA", (w + 160, h + 160), (0, 0, 0, 0))
    P.alpha_composite(soft_shadow(w, h, 22, opacity=0.16, blur=18, dy=8))
    d = ImageDraw.Draw(P)
    d.rounded_rectangle((80, 80, 80 + w, 80 + h), 22, fill=(255, 255, 255, 255), outline=(226, 232, 240, 255), width=3)
    d.rounded_rectangle((100, 98, 300, 212), 14, fill=(203, 213, 225, 255))
    d.polygon([(185, 132), (185, 178), (222, 155)], fill=(255, 255, 255, 255))
    d.rounded_rectangle((100, 204, 300, 212), 4, fill=(226, 232, 240, 255))
    if played > 0:
        d.rounded_rectangle((100, 204, 100 + 200 * played, 212), 4, fill=ACCENT)
    d.rounded_rectangle((330, 120, 80 + w - 60, 142), 10, fill=(203, 213, 225, 255))
    d.rounded_rectangle((330, 165, 80 + w - 220, 183), 9, fill=(226, 232, 240, 255))
    place(L, P, cx, cy, alpha=a, blur=blur)


def s_hook(t, L):
    stat = [1.0, 1.0, 0.35 * eio(prog(t, T("never"), T("three") + 0.3)), 0]
    for i in range(4):
        p = eo(prog(t, -0.4 + i * 0.12, 0.0 + i * 0.12))
        if p > 0:
            fade = 1 - 0.55 * prog(t, T("never"), T("three")) * (i >= 3)
            video_row(L, 540, 860 + i * 180 + (1 - p) * 50, stat[i], a=p * fade)
    # big "3" marker on the third row when "video three" is said
    q = eback(prog(t, T("three") - 0.1, T("three") + 0.3), 1.6)
    if q > 0:
        stext(L, "3", 120, 860 + 2 * 180, 90, ACCENT, "InterDisplay-Black.otf", alpha=min(1, q), scale=q)
    swords(L, [("A", -0.36), ("rare", -0.32), ("breed:", -0.28)], t, 540, 300, 66, color=INK2)
    swords(L, [("saves", 0.2), ("every", 0.35), ("playlist,", 0.5)],
           t, 540, 440, 92, "InterDisplay-Black.otf")
    swords(L, [("never", T("never") - 0.1), ("past", T("past") - 0.1), ("video", T("video") - 0.1), ("3.", T("three") - 0.1)],
           t, 540, 570, 92, "InterDisplay-Black.otf", styles={3: ("InterDisplay-Black.otf", 92, ACCENT)})


SER = series_scene(T("Welcome"))
SPEEDS = ["1x", "1.25x", "1.5x", "1.75x", "2x"]


def s_tool(t, L):
    swords(L, [("Paste", T("Paste")), ("it", T("it")), ("into", T("into"))], t, 540, 380, 64, color=INK2)
    tp = T("playlist", 2)
    p = eo(prog(t, tp - 0.05, tp + 0.4))
    if p > 0:
        w1 = text_w("Playlist ", "InterDisplay-Black.otf", 130); w2 = text_w("IQ", "InterDisplay-Black.otf", 130)
        x0 = 540 - (w1 + w2) / 2
        stext(L, "Playlist", x0, 520 + (1 - p) * 30, 130, INK, "InterDisplay-Black.otf", anchor="l", alpha=p, blur=(1 - p) * 12)
        q = eo(prog(t, T("IQ") - 0.05, T("IQ") + 0.4))
        stext(L, "IQ", x0 + w1, 520 + (1 - q) * 30, 130, ACCENT, "InterDisplay-Black.otf", anchor="l", alpha=q, blur=(1 - q) * 12)
    # total hours at every speed: the 5 real speed options
    swords(L, [("Total", T("adds")), ("hours", T("hours")), ("at", T("at")), ("every", T("every", 2)), ("speed", T("speed"))],
           t, 540, 720, 66)
    xs = [150, 345, 540, 735, 930]
    for i, sp in enumerate(SPEEDS):
        q = prog(t, T("hours") + i * 0.18 - 0.05, T("hours") + i * 0.18 + 0.3)
        if q > 0:
            C = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            pill(C, xs[i], 850, sp, size=44, filled=(sp == "2x"))
            L.alpha_composite(scene_xform(C, alpha=min(1, q * 2), blur=(1 - min(1, q * 1.6)) * 8), (0, int((1 - eback(q, 1.4)) * 40)))
    # daily plan: 7 day chips ticking
    a = eo(prog(t, T("daily") - 0.2, T("daily") + 0.3))
    if a > 0:
        stext(L, "Daily study plan", 540, 1060 + (1 - a) * 20, 76, ACCENT, SERIF_I, sh_opacity=0.3, alpha=a, blur=(1 - a) * 10)
    for i, dname in enumerate(["M", "T", "W", "T", "F", "S", "S"]):
        q = prog(t, T("daily") + i * 0.1, T("daily") + i * 0.1 + 0.3)
        if q <= 0:
            continue
        cx = 540 + (i - 3) * 118
        C = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        card(C, cx, 1230, 96, 120, r=20)
        stext(C, dname, cx, 1200, 40, INK2, "InterDisplay-Bold.otf", sh_opacity=0.15)
        k = prog(t, T("plan") + i * 0.06, T("plan") + i * 0.06 + 0.2)
        if k > 0:
            d = ImageDraw.Draw(C)
            d.line([(cx - 18, 1255), (cx - 4, 1269), (cx + 20, 1241)], fill=ACCENT, width=8, joint="curve")
        L.alpha_composite(scene_xform(C, alpha=min(1, q * 2)), (0, int((1 - eback(q, 1.4)) * 30)))


S_END = end_scene(T, "Playlist IQ", T("playlist", 3), T("BoringTools"), T("free"), T("signup"),
                  [("Send", T("Send")), ("this", T("this")), ("to", T("to", 2)), ("someone", T("someone"))],
                  "who is like this.", T("who", 2), T("If"), T("welcome", 2))

TW = T("Welcome")
SCENES = [
    (s_hook, 0, TW - 0.1),
    (SER, TW - 0.05, TW + SERIES_DUR - 0.05),
    (s_tool, TW + SERIES_DUR - 0.1, T("playlist", 3) - 0.1),
    (S_END, T("playlist", 3) - 0.1, DUR + 1),
]
R = LightReel(SCENES, DUR, nopush=(SER,))

if __name__ == "__main__":
    R.cli("playlist")
