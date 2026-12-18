"""Sound beds for the 18 Dec 2026 Text to Handwriting G5 variations (handwriting2 english, handwriting3 hinglish).
usage: python3 audio_bbu4.py <name>   -> bed_<name>.wav"""
import sys
from sfx import *
from bbu_common import Words, end_events, series_events


def _hw(name, tool_word, tool2_first, send_word, cb_word):
    T = Words(name)
    s = T("Same")
    ev = [(0.0, whoosh(0.4, 0.1)), (0.02, hit(0.3)), (0.1, pop2(0.1)), (s - 0.1, pop2(0.16)),
          (s + 0.2, whoosh(0.45, 0.12, 5)), (s + 0.45, sparkle(0.06))]
    ev += series_events(T("Welcome"))
    ev += [(T(tool_word) - 0.1, whoosh(0.45, 0.12, 5)), (T(tool_word), pop2(0.12)),
           (T(tool2_first), pop2(0.14)), (T(tool2_first) + 0.35, hit(0.3)), (T(tool2_first) + 0.7, sparkle(0.05))]
    ev += end_events(T("Text"), T("BoringTools"), T("free"), T("signup"), T(send_word), T(cb_word), T("welcome", 2))
    return ev, round(T.end() + 0.7, 2)


def handwriting2(): return _hw("handwriting2", "Type", "get", "Send", "like")
def handwriting3(): return _hw("handwriting3", "Bas", "neat", "Ye", "jo")


if __name__ == "__main__":
    n = sys.argv[1]
    ev, dur = globals()[n]()
    build(ev, dur, f"bed_{n}.wav")
    print(dur)
