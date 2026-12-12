"""Sound beds for the 13 Dec 2026 "Boring But Useful" reels: music + SFX on the voice's word times.
usage: python3 audio_bbu.py <name>   -> bed_<name>.wav"""
import sys
from sfx import *
from bbu_common import Words, end_events, series_events


def ticks(t0, t1, n, v=0.05): return [(t0 + i * (t1 - t0) / n, tick(v)) for i in range(n)]
def pops(ts, v=0.1): return [(t, pop2(v)) for t in ts]


def wordcount():
    T = Words("wordcount")
    ev = [(0.0, whoosh(0.4, 0.1)), (0.02, hit(0.3))] + pops([0.15, 0.3], 0.08) + [(T("count") - 0.05, pop2(0.18))]
    ev += series_events(T("Welcome"))
    ev += [(T("Fifteen") - 0.3, whoosh(0.4, 0.12, 4))] + ticks(T("Fifteen"), T("words", 2) + 0.2, 16) + [(T("words", 2) + 0.25, hit(0.36))]
    ev += pops([T("checking"), T("two"), T("lines")], 0.08)
    ev += [(T("Paste") - 0.1, whoosh(0.5, 0.14, 5)), (T("Word"), hit(0.3))]
    ev += pops([T("words", 3), T("characters"), T("characters") + 0.15, T("sentences")], 0.14)
    ev += [(T("instantly"), sparkle(0.06))]
    ev += end_events(T("Word", 2), T("BoringTools"), T("free"), T("signup"), T("Send"), T("who"), T("welcome", 2))
    return ev, round(T.end() + 0.95, 2)


def playlist():
    T = Words("playlist")
    ev = [(0.0, whoosh(0.4, 0.1)), (0.02, hit(0.3))] + pops([0.2, 0.4, 0.6, 0.8], 0.05)
    ev += pops([T("saves"), T("playlist")], 0.1) + [(T("never"), whoosh(0.3, 0.08, 2)), (T("three"), hit(0.3))]
    ev += series_events(T("Welcome"))
    ev += [(T("Paste") - 0.1, whoosh(0.5, 0.14, 5)), (T("playlist", 2), hit(0.3))]
    ev += pops([T("hours") + i * 0.18 for i in range(5)], 0.12)
    ev += [(T("daily") - 0.1, whoosh(0.35, 0.08, 6))] + ticks(T("daily"), T("plan") + 0.4, 7, 0.06)
    ev += end_events(T("playlist", 3), T("BoringTools"), T("free"), T("signup"), T("Send"), T("who", 2), T("welcome", 2))
    return ev, round(T.end() + 0.95, 2)


def cgpa():
    T = Words("cgpa")
    ev = [(0.0, whoosh(0.4, 0.1)), (0.02, hit(0.3))] + pops([T("CGPA")], 0.12)
    ev += [(T("rest") - 0.2, whoosh(0.4, 0.1, 2)), (T("next"), pop2(0.14))]
    ev += series_events(T("Welcome"))
    ev += [(T("Seven") - 0.1, whoosh(0.5, 0.14, 5)), (T("Seven"), pop2(0.16)), (T("eight"), pop2(0.16))]
    ev += [(T("nine") - 0.1, whoosh(0.35, 0.1, 6)), (T("nine"), hit(0.38)), (T("every"), sparkle(0.05))]
    ev += end_events(T("CGPA", 2), T("BoringTools"), T("free"), T("signup"), T("Send"), T("next-sem"), T("welcome", 2))
    return ev, round(T.end() + 0.95, 2)


if __name__ == "__main__":
    n = sys.argv[1]
    ev, dur = globals()[n]()
    build(ev, dur, f"bed_{n}.wav")
    print(dur)
