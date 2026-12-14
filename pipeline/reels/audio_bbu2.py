"""Sound beds for the 15 Dec 2026 "Boring But Useful" reels (growth v2: 15-16 s, result by 3 s).
usage: python3 audio_bbu2.py <name>   -> bed_<name>.wav"""
import sys
from sfx import *
from bbu_common import Words, end_events, series_events


def pops(ts, v=0.1): return [(t, pop2(v)) for t in ts]


def nosignup():
    T = Words("nosignup")
    ev = [(0.0, whoosh(0.4, 0.1)), (0.02, hit(0.3))] + pops([0.1, 0.5, 0.9, 1.3, 1.7], 0.06)
    ev += [(T("free", 2) - 0.1, pop2(0.16)), (T("email") + 0.15, whoosh(0.4, 0.1, 2)), (T("first") + 0.05, hit(0.34)),
           (T("first") + 0.3, sparkle(0.05))]
    ev += series_events(T("Welcome"))
    ev += [(T("signup") - 0.05, pop2(0.14)), (T("up") + 0.3, click(0.24, 3)), (T("Same") - 0.2, whoosh(0.35, 0.08, 4)),
           (T("Same"), pop2(0.16))]
    ev += [(T("BoringTools") - 0.1, whoosh(0.5, 0.14, 5)), (T("BoringTools"), hit(0.3)), (T("open"), pop2(0.12)), (T("work"), pop2(0.12))]
    k = T("free", 3) - 0.35
    ev += end_events(k, k + 0.1, T("free", 3), T("signup", 2), T("Send"), T("like"), T("welcome", 2))
    return ev, round(T.end() + 0.7, 2)


def freelance2():
    T = Words("freelance2")
    ev = [(0.0, whoosh(0.4, 0.1)), (0.02, hit(0.3)), (T("haan"), pop2(0.16)), (1.0, whoosh(0.4, 0.1, 3)), (1.1, pop2(0.12))]
    ev += series_events(T("Welcome"))
    ev += [(T("Twenty") - 0.1, whoosh(0.5, 0.14, 5)), (T("Twenty"), pop2(0.16)), (T("calculator"), pop2(0.1))]
    ev += [(T("reject") - 0.1, whoosh(0.35, 0.1, 6)), (T("reject"), hit(0.38))]
    ev += end_events(T("Freelancer"), T("BoringTools"), T("free"), T("signup"), T("Ye"), T("bhejo"), T("welcome", 2))
    return ev, round(T.end() + 0.7, 2)


def focus():
    T = Words("focus")
    ev = [(0.0, whoosh(0.4, 0.1)), (0.02, hit(0.3)), (0.45, pop2(0.12)), (T("fight") - 0.1, pop2(0.18))]
    ev += series_events(T("Welcome"))
    ev += [(T("Three"), whoosh(0.4, 0.1, 4)), (T("twenty"), pop2(0.12)), (T("Same"), hit(0.32))]
    ev += [(T("Try") - 0.1, whoosh(0.5, 0.14, 5)), (T("twenty", 2), pop2(0.16)), (T("break"), sparkle(0.05))]
    ev += end_events(T("Pomodoro"), T("BoringTools"), T("free"), T("signup"), T("Send"), T("like", 2), T("welcome", 2))
    return ev, round(T.end() + 0.7, 2)


if __name__ == "__main__":
    n = sys.argv[1]
    ev, dur = globals()[n]()
    build(ev, dur, f"bed_{n}.wav")
    print(dur)
