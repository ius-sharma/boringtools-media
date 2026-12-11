"""brand-passwords: 40 s BoringTools brand reel (light house style, female voice "Sloane").
Times come from brand_passwords_words.json (word starts after silence-tightening + 1.12x tempo)."""
import json, os
from light_ui import *
from series_card import series_scene

HERE = os.path.dirname(os.path.abspath(__file__))
WT = json.load(open(os.path.join(HERE, "brand_passwords_words.json")))
def T(i): return WT[i][1]
def TE(i): return WT[i][2]
DUR = round(TE(117) + 0.95, 2)

# ---------- villain popups (background of the hook) ----------
BG_POPS = [(250, 400, "signup", -6, -0.6), (830, 520, "verify", 5, -0.3), (230, 1260, "otp", 4, 1.0),
           (850, 1350, "signup", -4, 1.35), (540, 280, "otp", 2, 1.7), (120, 830, "verify", -8, 3.5),
           (960, 900, "signup", 7, 3.7), (540, 1500, "verify", -3, 3.9)]


def villains(L, t, alpha=0.32, extra=0.0):
    for x, y, k, r, t0 in BG_POPS:
        p = eo(prog(t, t0, t0 + 0.5))
        if p > 0:
            popup(L, x, y + (1 - p) * 60, k, alpha=alpha * p, blur=7 + extra, scale=0.7 * lerp(0.85, 1, p), rot=r)


# ---------- scenes ----------
def s_hook(t, L):
    B = Image.new("RGBA", (W, H), (0, 0, 0, 0)); villains(B, t)
    L.alpha_composite(B)
    F = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    hero_number(F, t, 120, 0.15, T(7) + 0.35, label="passwords per person", label_t=T(8), box_t=-0.4, box_dur=1.3)
    a = eo(prog(t, T(8) + 0.2, T(8) + 0.6))
    if a > 0: tag(F, "NordPass study, 2026") if a >= 1 else stext(F, "NordPass study, 2026", 540, 1480, 40, INK2, "Inter-SemiBold.otf", sh_opacity=0.25, alpha=a)
    z = eio(prog(t, T(9), T(12) + 0.3))            # "A hundred and twenty!" punch-in
    L.alpha_composite(scene_xform(F, scale=1 + 0.12 * z) if z > 0 else F)


def s_honest(t, L):
    swords(L, [("Be", T(13)), ("honest.", T(14))], t, 540, 900, 120, "InterDisplay-Black.otf")


def s_once(t, L):
    swords(L, [("How", T(15)), ("many", T(16)), ("sites", T(20)), ("did", T(21)), ("you", T(21) + 0.06), ("use", T(22))],
           t, 540, 800, 66)
    p = eo(prog(t, T(23), T(23) + 0.45))
    if p > 0:
        stext(L, "once?", 540, 975 + (1 - p) * 40, 260, ACCENT, SERIF_I, sh_opacity=0.35, alpha=p, blur=(1 - p) * 14,
              scale=lerp(1.25, 1, eback(p, 1.6)))


SER = series_scene(T(24))


def s_merge(t, L):
    a = eo(prog(t, T(29), T(29) + 0.5)); m = eio(prog(t, T(33) - 0.1, T(33) + 0.5))
    if a > 0:
        pdf_icon(L, lerp(-200, 360, a), 860, "PDF", 1.25, rot=-6, alpha=a)
        pdf_icon(L, lerp(1280, 720, a), 860, "PDF", 1.25, rot=6, alpha=a)
    p = eback(prog(t, T(34), T(34) + 0.35), 1.6)
    if p > 0: stext(L, "+", 540, 845, 110, ACCENT, "InterDisplay-Black.otf", alpha=min(1, p), scale=p)
    swords(L, [("Just", T(30)), ("merge", T(33)), ("2", T(34)), ("PDFs.", T(35))], t, 540, 1230, 80)


def s_wall(t, L):
    for k, x, y, r, t0 in (("signup", 540, 700, -4, T(41)), ("verify", 560, 860, 3, T(43)), ("otp", 530, 1030, -2, T(46))):
        p = prog(t, t0 - 0.05, t0 + 0.3)
        if p > 0:
            e = eback(p, 1.3)
            popup(L, x, lerp(y - 260, y, e), k, alpha=min(1, p * 2), rot=r, blur=(1 - min(1, p * 1.5)) * 10)
    swords(L, [("sign up", T(41)), ("→", T(43)), ("verify", T(43) + 0.1), ("→", T(46)), ("OTP", T(48))], t, 540, 1440, 64)


def s_121(t, L):
    B = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for x, y, k, r in [(300, 560, "signup", -6), (780, 1240, "otp", 5)]:
        popup(B, x, y, k, alpha=0.3, blur=7, scale=0.7, rot=r)
    L.alpha_composite(B)
    hero_number(L, t, 121, T(51), T(52) + 0.25, label="Boom. Password #121.", label_t=T(49), start=120,
                box_t=T(49) - 0.3, box_dur=1.2)


def s_skip(t, L):
    k = eio(prog(t, T(55) - 0.1, T(55) + 0.7))
    for (x0, y0, kind, r0), (x1, y1, r1) in zip(
            [(540, 700, "signup", -4), (560, 860, "verify", 3), (530, 1030, "otp", -2), (540, 860, "signup", 0)],
            [(150, 380, -28), (960, 560, 30), (170, 1400, 22), (920, 1380, -24)]):
        a = 1 - 0.65 * k
        popup(L, lerp(x0, x1, k), lerp(y0, y1, k), kind, alpha=a, blur=2 + 14 * k, scale=lerp(1, 0.55, k), rot=lerp(r0, r1, k))
    swords(L, [("Skip", T(55)), ("all", T(56)), ("that.", T(57))], t, 540, 900, 120, "InterDisplay-Black.otf")


# PDF Merger page (header with Sign in / Register cropped out)
CROP = (16, 140, 524, 610); CW = 900; K = CW / 508
BADGE = (157, 150, 368, 173)


@functools.lru_cache(1)
def badge_img():
    im = Image.open(SHOTS + "10-38-29-328Z.png").convert("RGB")
    bx0, by0, bx1, by1 = BADGE
    b = im.crop((bx0 - 4, by0 - 3, bx1 + 4, by1 + 3)); b = b.resize((b.width * 4, b.height * 4), Image.LANCZOS)
    bw = int((bx1 - bx0 + 8) * K * 1.7); bh = int(b.height * bw / b.width)
    b = b.resize((bw, bh), Image.LANCZOS).convert("RGBA"); b.putalpha(rr_mask(bw, bh, bh // 2))
    c = Image.new("RGBA", (bw + 160, bh + 160), (0, 0, 0, 0))
    c.alpha_composite(soft_shadow(bw, bh, bh // 2, opacity=0.28, dy=16)); c.alpha_composite(b, (80, 80))
    return c, bw, bh


def s_open(t, L):
    swords(L, [("Open", T(58)), ("BoringTools", T(59))], t, 540, 400, 76)
    a = eo(prog(t, T(58), T(58) + 0.55))
    if a <= 0: return
    cy = 1000 + (1 - a) * 120
    C = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dimp = eio(prog(t, T(60), T(60) + 0.5))
    shot_card(C, "10-38-29-328Z", CROP, CW, 540, cy)
    if dimp > 0:   # spotlight: wash the page out
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        h = int((CROP[3] - CROP[1]) * K)
        ImageDraw.Draw(ov).rounded_rectangle((90, cy - h / 2, 990, cy + h / 2), 28, fill=(255, 255, 255, int(150 * dimp)))
        C.alpha_composite(ov)
    L.alpha_composite(scene_xform(C, alpha=a))
    top = cy - int((CROP[3] - CROP[1]) * K) / 2
    bcx = 90 + ((BADGE[0] + BADGE[2]) / 2 - CROP[0]) * K
    bcy0 = top + ((BADGE[1] + BADGE[3]) / 2 - CROP[1]) * K
    if dimp > 0:
        c, bw, bh = badge_img()
        place(L, c, bcx, bcy0 - 30 * dimp, scale=lerp(1 / 1.7, 1, eback(dimp, 1.2)))
    # cursor travels to the badge and clicks on "Merger"
    mv = eio(prog(t, T(60) - 0.2, T(62)))
    if mv > 0:
        c, bw, bh = badge_img()
        tx, ty = bcx + bw * 0.47, bcy0 - 30 + bh * 0.25
        cursor(L, lerp(900, tx, mv), lerp(1600, ty, mv) - 60 * np.sin(np.pi * mv), click=prog(t, T(62), T(62) + 0.4))
    # files drop in
    for i, dx in enumerate((-90, 90)):
        p = prog(t, T(63) + 0.12 * i, T(63) + 0.12 * i + 0.5)
        if 0 < p < 1:
            pdf_icon(L, 540 + dx, lerp(300, 1180, eio(p)), "PDF", 0.6, alpha=1 - p * p, rot=(-10 + 20 * i) * (1 - p))


def s_actions(t, L):
    swords(L, [("Reorder.", T(67)), ("Rotate.", T(70))], t, 540, 640, 90, "InterDisplay-Black.otf")
    swords(L, [("Delete.", T(74)), ("Export.", T(77))], t, 540, 760, 90, "InterDisplay-Black.otf", color=ACCENT)
    a = eo(prog(t, T(74) - 0.2, T(74) + 0.35))
    press = max(0, 1 - abs(t - (T(77) + 0.05)) / 0.18)
    if a > 0: gbutton(L, 540, 1060 + (1 - a) * 60, "Export PDF", 62, alpha=a, press=press)
    mv = eio(prog(t, T(76) - 0.3, T(77)))
    if mv > 0:
        cursor(L, lerp(960, 738, mv), lerp(1560, 1085, mv) - 50 * np.sin(np.pi * mv), click=prog(t, T(77), T(77) + 0.4))


DONE_BOX = (170, 715, 910, 1005)


def s_done(t, L):
    r = grow_box(L, DONE_BOX, prog(t, T(78) - 0.15, T(78) + 1.05), 1)
    tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    p = eo(prog(t, T(78), T(78) + 0.6))
    stext(tmp, "Done.", 540, 845, 150, INK, "InterDisplay-Black.otf", alpha=max(p, 0.001), blur=(1 - p) * 10)
    clip_to(L, tmp, r)
    swords(L, [("Best", T(79)), ("part?", T(80))], t, 540, 1180, 70, color=INK2)


def s_browser(t, L):
    swords(L, [("Never", T(83)), ("leaves", T(84))], t, 540, 600, 100, "InterDisplay-Black.otf")
    swords(L, [("your", T(85)), ("browser.", T(86))], t, 540, 720, 100, "InterDisplay-Black.otf", color=ACCENT)
    a = eo(prog(t, T(81), T(81) + 0.5))
    if a > 0:
        C = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        shot_card(C, "10-38-29-328Z", (186, 279, 420, 305), 820, 540, 1000 + (1 - a) * 80, r=20)
        L.alpha_composite(scene_xform(C, alpha=a))
    marker(L, (250, 968, 930, 1034), eio(prog(t, T(85), T(86) + 0.4)), opacity=0.35)
    b = eo(prog(t, T(86), T(86) + 0.4))
    if b > 0: stext(L, "From the PDF Merger page", 540, 1200, 40, INK2, "Inter-SemiBold.otf", sh_opacity=0.25, alpha=b)


def s_zero(t, L):
    hero_number(L, t, 0, T(87), T(89) + 0.2, label="files uploaded", label_t=T(89), framed=False, size=420, cy=820,
                start=9, box_t=T(87) - 0.1)


GRID = [("10-40-25-434Z", (46, 647, 479, 907), "GST", 0, 0, 92),
        ("10-40-19-345Z", (176, 396, 480, 582), "Invoices", 1, 0, 93),
        ("10-38-20-861Z", (16, 372, 524, 720), "Attendance", 0, 1, 94),
        ("10-40-33-966Z", (40, 255, 486, 468), "Photos", 1, 1, 96)]


def s_grid(t, L):
    swords(L, [("Same", T(90)), ("for", T(91)), ("these.", T(91) + 0.15)], t, 540, 470, 86, "InterDisplay-Black.otf")
    for f, c, lab, i, j, wi in GRID:
        p = prog(t, T(wi) - 0.1, T(wi) + 0.4)
        if p <= 0: continue
        e = eback(p, 1.3)
        xs, cy = (320, 760)[i], 760 + j * 420
        C = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        cover_card(C, f, c, xs, cy, 380, 250)
        stext(C, lab, xs, cy + 125 + 55, 46, INK, "InterDisplay-Bold.otf")
        C = scene_xform(C, alpha=min(1, p * 2), blur=(1 - min(1, p * 1.6)) * 10)
        L.alpha_composite(C, (0, int((1 - e) * 50)) if e < 1 else (0, 0))


def s_noacct(t, L):
    k = eio(prog(t, T(97), T(97) + 0.8))
    popup(L, lerp(540, 820, k), lerp(900, 1500, k), "signup", alpha=lerp(0.6, 0.3, k), blur=2 + 9 * k, scale=lerp(0.9, 0.6, k), rot=lerp(-3, -24, k))
    a = eo(prog(t, T(97) - 0.2, T(97) + 0.1))
    sw = text_w("Sign up", "InterDisplay-Bold.otf", 120)
    if a > 0: stext(L, "Sign up", 540, 790, 120, (148, 163, 184, 255), "InterDisplay-Bold.otf", sh_opacity=0.2, alpha=a)
    strike(L, 540 - sw / 2 - 20, 540 + sw / 2 + 20, 808, eio(prog(t, T(97), T(97) + 0.35)))
    swords(L, [("No", T(97) + 0.1), ("account.", T(98))], t, 540, 960, 130, "InterDisplay-Black.otf")


def s_end(t, L):
    w1 = text_w("Boring", "InterDisplay-Black.otf", 130); w2 = text_w("Tools", "InterDisplay-Black.otf", 130)
    x0 = 540 - (w1 + w2) / 2
    p = eo(prog(t, T(99), T(99) + 0.45))
    if p > 0:
        stext(L, "Boring", x0, 600 + (1 - p) * 30, 130, INK, "InterDisplay-Black.otf", anchor="l", alpha=p, blur=(1 - p) * 12)
        q = eo(prog(t, T(99) + 0.2, T(99) + 0.65))
        stext(L, "Tools", x0 + w1, 600 + (1 - q) * 30, 130, ACCENT, "InterDisplay-Black.otf", anchor="l", alpha=q, blur=(1 - q) * 12)
    swords(L, [("free", T(100)), ("·", T(101)), ("no signup", T(101) + 0.1)], t, 540, 740, 64, color=INK2)
    b = eo(prog(t, T(102), T(102) + 0.4))
    press = max(0, 1 - abs(t - (T(103) + 0.1)) / 0.18)
    if b > 0: gbutton(L, 540, 930 + (1 - b) * 50, "boringtoolsai.com", 56, alpha=b, press=press)
    mv = eio(prog(t, T(102) + 0.1, T(103) + 0.1))
    if mv > 0: cursor(L, lerp(980, 838, mv), lerp(1500, 958, mv) - 40 * np.sin(np.pi * mv), click=prog(t, T(103) + 0.1, T(103) + 0.5))
    # share block
    pp = eback(prog(t, T(103), T(103) + 0.5), 1.4)
    if pp > 0:
        P = Image.new("RGBA", (W, H), (0, 0, 0, 0)); plane(P, 540, 1250, 1.3)
        L.alpha_composite(scene_xform(P, alpha=min(1, pp), dy=0) if pp < 1 else P, (int((1 - min(pp, 1)) * -120), 0))
    swords(L, [("Send", T(103)), ("this", T(104)), ("to", T(105)), ("someone", T(106))], t, 540, 1355, 58)
    c = eo(prog(t, T(107), T(107) + 0.5))
    if c > 0: stext(L, "with 120 passwords.", 540, 1440 + (1 - c) * 20, 76, ACCENT, SERIF_I, sh_opacity=0.3, alpha=c, blur=(1 - c) * 10)


SCENES = [
    (s_hook, 0, T(13) - 0.1),
    (s_honest, T(13) - 0.1, T(15) - 0.05),
    (s_once, T(15) - 0.05, T(24) - 0.05),
    (SER, T(24) - 0.05, T(24) + 1.95),
    (s_merge, T(29) - 0.1, T(39) - 0.05),
    (s_wall, T(39) - 0.05, T(49) - 0.1),
    (s_121, T(49) - 0.1, T(53) - 0.05),
    (s_skip, T(53) - 0.05, T(58) - 0.05),
    (s_open, T(58) - 0.05, T(67) - 0.1),
    (s_actions, T(67) - 0.1, T(78) - 0.15),
    (s_done, T(78) - 0.15, T(81) + 0.1),
    (s_browser, T(81) + 0.1, T(87) - 0.05),
    (s_zero, T(87) - 0.05, T(90) - 0.05),
    (s_grid, T(90) - 0.05, T(97) - 0.15),
    (s_noacct, T(97) - 0.15, T(99) - 0.05),
    (s_end, T(99) - 0.05, DUR + 1),
]
R = LightReel(SCENES, DUR, nopush=(SER,))
if __name__ == "__main__":
    R.cli("brand_passwords")
