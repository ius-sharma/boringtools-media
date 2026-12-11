"""Sound bed for brand-passwords: music + SFX locked to the voice's word times."""
import json, os, sys
from sfx import *

HERE = os.path.dirname(os.path.abspath(__file__))
WT = json.load(open(os.path.join(HERE, "brand_passwords_words.json")))
def T(i): return WT[i][1]
DUR = round(WT[117][2] + 0.95, 2)

def ticks(t0, t1, n, v=0.05): return [(t0 + i * (t1 - t0) / n, tick(v)) for i in range(n)]
def pops(ts, v=0.11): return [(t, pop2(v)) for t in ts]

EV = []
# hook: count 0 -> 120, popups creep in, punch-in
EV += [(0.0, whoosh(0.5, 0.12)), (0.05, hit(0.35))] + ticks(0.15, T(7) + 0.3, 24) + [(T(7) + 0.35, hit(0.4)), (T(7) + 0.36, pop2(0.22))]
EV += pops([0.3, 0.65, 1.0, 1.35, 1.7, 3.5, 3.7, 3.9], 0.05) + [(T(8), pop2(0.12))]
EV += [(T(9) - 0.1, whoosh(0.4, 0.14, 2)), (T(12), hit(0.35))]
EV += pops([T(13), T(14)], 0.12) + pops([T(15), T(16), T(20), T(22)], 0.07) + [(T(23), hit(0.3)), (T(23), pop2(0.2))]
# series ident
EV += [(T(24) - 0.15, whoosh(0.6, 0.16, 3)), (T(24) + 0.6, sparkle(0.06))]
# mirror + villain stack
EV += [(T(29) - 0.05, whoosh(0.5, 0.14, 4)), (T(34), pop2(0.2))] + pops([T(30), T(33), T(35)], 0.07)
EV += [(T(41), hit(0.22)), (T(41), pop2(0.16)), (T(43), hit(0.22)), (T(43), pop2(0.16)), (T(46), hit(0.22)), (T(46), pop2(0.16))]
EV += ticks(T(48), T(48) + 0.5, 6, 0.06)
# 121
EV += [(T(49) - 0.1, whoosh(0.4, 0.12, 5)), (T(49), hit(0.4))] + ticks(T(51), T(52) + 0.25, 3) + [(T(52) + 0.25, pop2(0.22))]
# turn
EV += [(T(55) - 0.7, riser(0.7, 0.09)), (T(55) - 0.05, whoosh(0.6, 0.24, 6)), (T(55), hit(0.45))] + pops([T(56), T(57)], 0.08)
# PDF Merger
EV += [(T(58) - 0.1, whoosh(0.5, 0.14, 7)), (T(60), pop2(0.16)), (T(62), click(0.25, 1)), (T(62) + 0.02, pop2(0.1))]
EV += pops([T(63) + 0.35, T(63) + 0.47], 0.12)
# actions + button click
EV += pops([T(67), T(70), T(74), T(77)], 0.12) + [(T(74) - 0.2, whoosh(0.35, 0.08, 8)), (T(77) + 0.05, click(0.28, 2))]
# done
EV += [(T(78) - 0.15, whoosh(0.4, 0.12, 9)), (T(78), hit(0.38)), (T(78) + 0.05, sparkle(0.05)), (T(79), pop2(0.1))]
# browser
EV += [(T(81), whoosh(0.5, 0.14, 1))] + pops([T(83), T(85)], 0.1) + [(T(85), whoosh(0.3, 0.06, 2))]
# zero
EV += [(T(87) - 0.1, whoosh(0.4, 0.12, 3))] + ticks(T(87), T(89) + 0.2, 9) + [(T(89) + 0.2, hit(0.35)), (T(89) + 0.22, pop2(0.2))]
# grid
EV += [(T(90) - 0.1, whoosh(0.5, 0.14, 4))] + pops([T(92), T(93), T(94), T(96)], 0.14)
# no account
EV += [(T(97), whoosh(0.3, 0.12, 5)), (T(98), pop2(0.2)), (T(97) + 0.3, whoosh(0.6, 0.08, 6))]
# end card
EV += [(T(99) - 0.15, whoosh(0.6, 0.2, 7)), (T(99), hit(0.36)), (T(99) + 0.02, sparkle(0.07))] + pops([T(100), T(102)], 0.12)
EV += [(T(103) + 0.1, click(0.26, 3)), (T(103), whoosh(0.35, 0.08, 8)), (T(107), pop2(0.14))]

if __name__ == "__main__":
    build(EV, DUR, sys.argv[1] if len(sys.argv) > 1 else "bed_brand_passwords.wav")
    print(DUR)
