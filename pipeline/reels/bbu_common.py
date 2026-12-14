"""Shared pieces for "Boring But Useful" new-voice reels (light house style, growth rules G1-G4).
Word times come from <name>_words.json ([word, start, end] from ElevenLabs)."""
import json, os
from light_ui import *
from series_card import series_scene, SERIES_DUR

HERE = os.path.dirname(os.path.abspath(__file__))


class Words:
    def __init__(s, name):
        s.w = json.load(open(os.path.join(HERE, f"{name}_words.json")))

    def __call__(s, word, n=1):
        """start time of the n-th word starting with `word` (case-insensitive, punctuation ignored)."""
        k = 0
        for w, a, b in s.w:
            if w.lower().strip(".,?!") == word.lower():
                k += 1
                if k == n:
                    return a
        raise KeyError(word)

    def end(s):
        return s.w[-1][2]


def end_scene(T, tool, kick_t, brand_t, free_t, signup_t, send_words, callback, cb_t, if_t, welcome_t, if_words=None, tool_size=64):
    """Two-exit close (G3): tool name, BoringTools wordmark, free · no signup, URL button + click,
    then a separate share block: "Send this to someone" / serif callback / "If this is you, welcome.".
    if_words: optional [(word, t)] replacing "If this is you," (e.g. "If it's you," or Hinglish "Agar ye tum ho,");
    the line and "welcome." are then centred together."""
    def s_end(t, L):
        swords(L, [(tool, kick_t)], t, 540, 400, tool_size, color=INK2)
        w1 = text_w("Boring", "InterDisplay-Black.otf", 130); w2 = text_w("Tools", "InterDisplay-Black.otf", 130)
        x0 = 540 - (w1 + w2) / 2
        p = eo(prog(t, brand_t, brand_t + 0.45))
        if p > 0:
            stext(L, "Boring", x0, 540 + (1 - p) * 30, 130, INK, "InterDisplay-Black.otf", anchor="l", alpha=p, blur=(1 - p) * 12)
            q = eo(prog(t, brand_t + 0.2, brand_t + 0.65))
            stext(L, "Tools", x0 + w1, 540 + (1 - q) * 30, 130, ACCENT, "InterDisplay-Black.otf", anchor="l", alpha=q, blur=(1 - q) * 12)
        swords(L, [("free", free_t), ("·", signup_t - 0.1), ("no signup", signup_t)], t, 540, 680, 64, color=INK2)
        b = eo(prog(t, signup_t + 0.1, signup_t + 0.5))
        press = max(0, 1 - abs(t - (signup_t + 0.75)) / 0.18)
        if b > 0:
            gbutton(L, 540, 860 + (1 - b) * 50, "boringtoolsai.com", 56, alpha=b, press=press)
        mv = eio(prog(t, signup_t + 0.15, signup_t + 0.75))
        if mv > 0:
            cursor(L, lerp(980, 838, mv), lerp(1500, 888, mv) - 40 * np.sin(np.pi * mv), click=prog(t, signup_t + 0.75, signup_t + 1.15))
        # share block (separate, bottom)
        st = send_words[0][1]
        pp = eback(prog(t, st, st + 0.5), 1.4)
        if pp > 0:
            P = Image.new("RGBA", (W, H), (0, 0, 0, 0)); plane(P, 540, 1110, 1.2)
            L.alpha_composite(P, (int((1 - min(pp, 1)) * -120), 0))
        swords(L, send_words, t, 540, 1210, 58)
        c = eo(prog(t, cb_t, cb_t + 0.5))
        if c > 0:
            stext(L, callback, 540, 1300 + (1 - c) * 20, 80, ACCENT, SERIF_I, sh_opacity=0.3, alpha=c, blur=(1 - c) * 10)
        if if_words is None:
            swords(L, [("If", if_t), ("this", if_t + 0.12), ("is", if_t + 0.24), ("you,", if_t + 0.36)], t, 430, 1440, 54, color=INK2)
            wx = 735
        else:
            ws = [text_w(w, "InterDisplay-Bold.otf", 54) for w, _ in if_words]
            lw = sum(ws) + 54 * 0.28 * (len(ws) - 1)
            ww = text_w("welcome.", SERIF_I, 66)
            x0 = 540 - (lw + 24 + ww) / 2
            swords(L, if_words, t, x0 + lw / 2, 1440, 54, color=INK2)
            wx = x0 + lw + 24 + ww / 2
        d = eo(prog(t, welcome_t, welcome_t + 0.45))
        if d > 0:
            stext(L, "welcome.", wx, 1440 + (1 - d) * 16, 66, ACCENT, SERIF_I, sh_opacity=0.3, alpha=d, blur=(1 - d) * 10)
    return s_end


def end_events(kick_t, brand_t, free_t, signup_t, send_t, cb_t, welcome_t):
    from sfx import whoosh, hit, sparkle, pop2, click
    return [(kick_t - 0.1, whoosh(0.5, 0.14, 7)), (kick_t, pop2(0.1)), (brand_t, hit(0.34)), (brand_t + 0.02, sparkle(0.06)),
            (free_t, pop2(0.12)), (signup_t, pop2(0.12)), (signup_t + 0.75, click(0.26, 3)),
            (send_t, whoosh(0.35, 0.08, 8)), (cb_t, pop2(0.14)), (welcome_t, sparkle(0.06))]


def series_events(t0):
    from sfx import whoosh, sparkle
    return [(t0 - 0.15, whoosh(0.6, 0.16, 3)), (t0 + 0.6, sparkle(0.06))]


def mix_cmd(name, dur):
    return f"bash ../kit/mixmux.sh {name} voice_{name}.mp3 {dur} {name}.mp4"
