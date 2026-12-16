"""Sound beds for the 16 Dec 2026 (attendance2, qr2, capsule) "Boring But Useful" reels (growth v2: ~16 s, result by 3 s).
usage: python3 audio_bbu3.py <name>   -> bed_<name>.wav"""
import sys
from sfx import *
from bbu_common import Words, end_events, series_events


def pops(ts, v=0.1): return [(t, pop2(v)) for t in ts]


def attendance2():
    T = Words("attendance2")
    ev = [(0.0, whoosh(0.4, 0.1)), (0.02, hit(0.3)), (T("rare"), pop2(0.14)), (0.8, whoosh(0.4, 0.1, 3)), (0.9, pop2(0.12))]
    ev += [(T("seventy") - 0.1, pop2(0.18)), (T("seventy"), sparkle(0.05))]
    ev += series_events(T("Welcome"))
    ev += [(T("Forty") - 0.1, whoosh(0.5, 0.14, 5)), (T("Forty"), hit(0.34)), (T("skip"), pop2(0.12))]
    ev += end_events(T("Attendance"), T("BoringTools"), T("free"), T("signup"), T("Send"), T("like"), T("welcome", 2))
    return ev, round(T.end() + 0.7, 2)


def qr2():
    T = Words("qr2")
    ev = [(0.0, whoosh(0.4, 0.1)), (0.02, hit(0.3)), (0.7, whoosh(0.4, 0.1, 3)), (0.8, pop2(0.1)),
          (T("WhatsApp") - 0.1, pop2(0.16)), (T("WhatsApp") + 0.25, sparkle(0.06))]
    ev += series_events(T("Welcome"))
    ev += [(T("Blurry"), pop2(0.12)), (T("scans"), hit(0.34)), (T("Make") - 0.1, whoosh(0.45, 0.12, 5)), (T("4K"), pop2(0.16)),
           (T("4K") + 0.05, sparkle(0.05))]
    ev += end_events(T("QR", 3), T("BoringTools"), T("free"), T("signup"), T("Send"), T("like"), T("welcome", 2))
    return ev, round(T.end() + 0.7, 2)


def capsule():
    T = Words("capsule")
    ev = [(0.0, whoosh(0.4, 0.1)), (0.02, hit(0.3)), (T("new") - 0.1, pop2(0.14)), (1.2, whoosh(0.4, 0.1, 3)), (1.3, pop2(0.12)),
          (T("same") - 0.1, pop2(0.16)), (T("same") + 0.1, whoosh(0.3, 0.08, 6))]
    ev += series_events(T("Welcome"))
    ev += [(T("Lock") - 0.1, whoosh(0.45, 0.12, 5)), (T("Lock"), pop2(0.12)), (T("ten"), pop2(0.16)),
           (T("years") + 0.25, click(0.26, 3)), (T("years") + 0.3, hit(0.3)), (T("years") + 0.35, sparkle(0.05))]
    ev += end_events(T("Time"), T("BoringTools"), T("free"), T("signup"), T("Send"), T("like"), T("welcome", 2))
    return ev, round(T.end() + 0.7, 2)


if __name__ == "__main__":
    n = sys.argv[1]
    ev, dur = globals()[n]()
    build(ev, dur, f"bed_{n}.wav")
    print(dur)
