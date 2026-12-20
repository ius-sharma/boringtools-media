"""Sound beds for the 18 Dec 2026 Text to Handwriting G5 variations (handwriting2 english, handwriting3 hinglish) and handwriting4 (19 Dec).
usage: python3 audio_bbu4.py <name>   -> bed_<name>.wav"""
import sys
from sfx import *
from bbu_common import Words, end_events, series_events


def _hw(name, tool_word, tool2_first, send_word, cb_word, text_n=1):
    T = Words(name)
    s = T("Same")
    ev = [(0.0, whoosh(0.4, 0.1)), (0.02, hit(0.3)), (0.1, pop2(0.1)), (s - 0.1, pop2(0.16)),
          (s + 0.2, whoosh(0.45, 0.12, 5)), (s + 0.45, sparkle(0.06))]
    ev += series_events(T("Welcome"))
    ev += [(T(tool_word) - 0.1, whoosh(0.45, 0.12, 5)), (T(tool_word), pop2(0.12)),
           (T(tool2_first), pop2(0.14)), (T(tool2_first) + 0.35, hit(0.3)), (T(tool2_first) + 0.7, sparkle(0.05))]
    ev += end_events(T("Text", text_n), T("BoringTools"), T("free"), T("signup"), T(send_word), T(cb_word), T("welcome", 2))
    return ev, round(T.end() + 0.7, 2)


def handwriting2(): return _hw("handwriting2", "Type", "get", "Send", "like")
def handwriting3(): return _hw("handwriting3", "Bas", "neat", "Ye", "jo")
def handwriting4(): return _hw("handwriting4", "Paste", "get", "Send", "like", text_n=2)   # 19 Dec: "text," precedes "Text to Handwriting"
def handwriting5(): return _hw("handwriting5", "Bas", "neat", "Ye", "jo")    # 20 Dec hinglish G5 variation



def milestone():
    """19 Dec G6 milestone reel."""
    T = Words("milestone")
    th = T("The")
    ev = [(0.0, whoosh(0.4, 0.1)), (0.02, hit(0.3)), (0.1, pop2(0.1)), (th - 0.15, whoosh(0.45, 0.12, 5)), (th, pop2(0.14)),
          (th + 0.3, hit(0.28)), (th + 0.4, sparkle(0.06)), (T("bad") - 0.1, pop2(0.12))]
    ev += series_events(T("Welcome"))
    ev += [(T("what") - 0.2, whoosh(0.45, 0.12, 5)), (T("Comment"), pop2(0.12))]
    ev += [(T("situation") + 0.12 * k, click(0.1, k)) for k in range(7)]
    ev += end_events(T("Text"), T("BoringTools"), T("free"), T("signup"), T("Send"), T("like"), T("welcome", 2))
    return ev, round(T.end() + 0.7, 2)


if __name__ == "__main__":
    n = sys.argv[1]
    ev, dur = globals()[n]()
    build(ev, dur, f"bed_{n}.wav")
    print(dur)
