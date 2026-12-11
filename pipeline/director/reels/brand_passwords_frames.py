"""Style frames for brand-passwords (key shots, static)."""
import sys
from light import *

SHOTS = "/home/claude/boringtools-media/pipeline/screenshots/page-2026-12-04T"
OUT = sys.argv[1] if len(sys.argv) > 1 else "."


def new():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def save(L, name, layers_before=()):
    im = composite(background({'paper': 1}, 0), list(layers_before) + [L])
    im.save(f"{OUT}/{name}.jpg", quality=90)
    return im


def soft_shadow(w, h, r, blur=26, opacity=0.18, dy=14):
    m = Image.new("RGBA", (w + 160, h + 160), (0, 0, 0, 0))
    ImageDraw.Draw(m).rounded_rectangle((80, 80 + dy, 80 + w, 80 + h + dy), r, fill=(0, 0, 0, int(255 * opacity)))
    return m.filter(ImageFilter.GaussianBlur(blur))


def card(L, cx, cy, w, h, r=34, fill=(255, 255, 255, 255), outline=(226, 232, 240, 255), alpha=1.0, blur=0):
    c = Image.new("RGBA", (w + 160, h + 160), (0, 0, 0, 0))
    c.alpha_composite(soft_shadow(w, h, r))
    ImageDraw.Draw(c).rounded_rectangle((80, 80, 80 + w, 80 + h), r, fill=fill, outline=outline, width=3)
    place(L, c, cx, cy, alpha=alpha, blur=blur)


def popup(L, cx, cy, kind, alpha=1.0, blur=0, scale=1.0, rot=0):
    """Plain, unbranded popups (villain)."""
    w, h = 700, 430
    P = Image.new("RGBA", (w + 160, h + 160), (0, 0, 0, 0))
    P.alpha_composite(soft_shadow(w, h, 30, opacity=0.22))
    d = ImageDraw.Draw(P)
    d.rounded_rectangle((80, 80, 80 + w, 80 + h), 30, fill=(255, 255, 255, 255), outline=(226, 232, 240, 255), width=3)
    # close x
    d.line((80 + w - 70, 120, 80 + w - 44, 146), fill=(148, 163, 184, 255), width=5)
    d.line((80 + w - 44, 120, 80 + w - 70, 146), fill=(148, 163, 184, 255), width=5)
    f_t = font("InterDisplay-Bold.otf", 50); f_s = font("Inter-Medium.otf", 32); f_b = font("Inter-SemiBold.otf", 34)
    if kind == "signup":
        d.text((130, 125), "Sign up to continue", font=f_t, fill=INK)
        for i, ph in enumerate(("Email", "Password")):
            y = 225 + i * 95
            d.rounded_rectangle((130, y, 80 + w - 50, y + 72), 16, fill=(248, 250, 252, 255), outline=(203, 213, 225, 255), width=3)
            d.text((158, y + 18), ph, font=f_s, fill=(148, 163, 184, 255))
        d.rounded_rectangle((130, 420, 80 + w - 50, 480), 16, fill=(51, 65, 85, 255))
        d.text((80 + w / 2, 450), "Create account", font=f_b, fill=(255, 255, 255, 255), anchor="mm")
    elif kind == "verify":
        d.text((130, 125), "Verify your email", font=f_t, fill=INK)
        d.text((130, 205), "We sent a link to your inbox.", font=f_s, fill=INK2)
        d.text((130, 250), "Click it to continue.", font=f_s, fill=INK2)
        d.rounded_rectangle((130, 420, 80 + w - 50, 480), 16, fill=(51, 65, 85, 255))
        d.text((80 + w / 2, 450), "Resend email", font=f_b, fill=(255, 255, 255, 255), anchor="mm")
    elif kind == "otp":
        d.text((130, 125), "Enter the OTP", font=f_t, fill=INK)
        for i in range(6):
            x = 130 + i * 98
            d.rounded_rectangle((x, 240, x + 80, 340), 16, fill=(248, 250, 252, 255), outline=(203, 213, 225, 255), width=3)
            d.ellipse((x + 28, 278, x + 52, 302), fill=INK)
        d.rounded_rectangle((130, 420, 80 + w - 50, 480), 16, fill=(51, 65, 85, 255))
        d.text((80 + w / 2, 450), "Verify", font=f_b, fill=(255, 255, 255, 255), anchor="mm")
    if rot:
        P = P.rotate(rot, Image.BICUBIC, expand=True)
    place(L, P, cx, cy, alpha=alpha, blur=blur, scale=scale)


def pdf_icon(L, cx, cy, label="PDF", s=1.0, alpha=1.0, rot=0):
    w, h = int(190 * s), int(240 * s)
    P = Image.new("RGBA", (w + 160, h + 160), (0, 0, 0, 0))
    P.alpha_composite(soft_shadow(w, h, 22, opacity=0.2))
    d = ImageDraw.Draw(P)
    d.rounded_rectangle((80, 80, 80 + w, 80 + h), int(22 * s), fill=(255, 255, 255, 255), outline=(226, 232, 240, 255), width=3)
    for i in range(4):
        y = 80 + int(60 * s) + i * int(30 * s)
        d.rounded_rectangle((80 + int(30 * s), y, 80 + w - int(30 * s) - (i == 3) * int(50 * s), y + int(12 * s)), 6, fill=(226, 232, 240, 255))
    d.rounded_rectangle((80 + int(30 * s), 80 + h - int(70 * s), 80 + int(130 * s), 80 + h - int(26 * s)), 10, fill=ACCENT)
    d.text((80 + int(80 * s), 80 + h - int(48 * s)), label, font=font("InterDisplay-Bold.otf", int(30 * s)), fill=(255, 255, 255, 255), anchor="mm")
    if rot:
        P = P.rotate(rot, Image.BICUBIC, expand=True)
    place(L, P, cx, cy, alpha=alpha)


def shot_card(L, file, crop, w, cx, cy, r=28, alpha=1.0, dim=None):
    im = Image.open(SHOTS + file + ".png").convert("RGB").crop(crop)
    im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
    h = int(im.height * w / im.width); im = im.resize((w, h), Image.LANCZOS).convert("RGBA")
    if dim:  # spotlight: dim everything except rect (in output px)
        ov = Image.new("RGBA", im.size, (255, 255, 255, 150))
        ImageDraw.Draw(ov).rectangle(dim, fill=(0, 0, 0, 0))
        im.alpha_composite(ov)
    im.putalpha(rr_mask(w, h, r))
    c = Image.new("RGBA", (w + 160, h + 160), (0, 0, 0, 0))
    c.alpha_composite(soft_shadow(w, h, r, opacity=0.2))
    c.alpha_composite(im, (80, 80))
    ImageDraw.Draw(c).rounded_rectangle((80, 80, 80 + w, 80 + h), r, outline=(226, 232, 240, 255), width=3)
    place(L, c, cx, cy, alpha=alpha)
    return h


def pill(L, cx, cy, text, size=50, filled=True, alpha=1.0):
    tw = text_w(text, "InterDisplay-Bold.otf", size)
    w, h = int(tw + 90), int(size * 1.9)
    P = Image.new("RGBA", (w + 160, h + 160), (0, 0, 0, 0))
    P.alpha_composite(soft_shadow(w, h, h // 2, opacity=0.18, blur=18, dy=8))
    d = ImageDraw.Draw(P)
    if filled:
        d.rounded_rectangle((80, 80, 80 + w, 80 + h), h // 2, fill=ACCENT)
        col = (255, 255, 255, 255)
    else:
        d.rounded_rectangle((80, 80, 80 + w, 80 + h), h // 2, fill=(255, 255, 255, 255), outline=ACCENT, width=4)
        col = ACCENT
    d.text((80 + w / 2, 80 + h / 2), text, font=font("InterDisplay-Bold.otf", size), fill=col, anchor="mm")
    place(L, P, cx, cy, alpha=alpha)


def tag(L, text, y=1480):
    stext(L, text, 540, y, 40, INK2, "Inter-SemiBold.otf", sh_opacity=0.25)


# ---------- shots ----------
def s01():  # 0-4 s hook
    B = new()
    for i, (x, y, k, r) in enumerate([(260, 420, "signup", -6), (820, 520, "verify", 5), (240, 1240, "otp", 4),
                                      (840, 1330, "signup", -4), (540, 300, "otp", 2)]):
        popup(B, x, y, k, alpha=0.32, blur=7, scale=0.7, rot=r)
    L = new()
    hero_number(L, 3.0, 120, 0.15, 1.9, label="passwords per person", label_t=2.0)
    tag(L, "NordPass study, 2026")
    return save(L, "01_hook_120", [B])


def s02():  # 4-7 s re-hook: emphasised word in a contrast font, on its own line
    L = new()
    stext(L, "How many sites did you use", 540, 800, 66, INK, "InterDisplay-Bold.otf")
    stext(L, "once?", 540, 975, 260, ACCENT, SERIF_I, sh_opacity=0.35)
    return save(L, "02_used_once")

def s03():  # 7-9 s series ident
    from series_card import series_scene
    L = new(); series_scene(0.0)(1.2, L)
    return save(L, "03_series_ident")


def s04():  # 9-10 s the mirror
    L = new()
    pdf_icon(L, 360, 860, "PDF", 1.25, rot=-6)
    pdf_icon(L, 720, 860, "PDF", 1.25, rot=6)
    stext(L, "+", 540, 845, 110, ACCENT, "InterDisplay-Black.otf")
    stext(L, "Just merge 2 PDFs.", 540, 1230, 80, INK, "InterDisplay-Bold.otf")
    return save(L, "04_merge_two_pdfs")


def s05():  # 10-13 s popups stack
    L = new()
    popup(L, 540, 700, "signup", rot=-4)
    popup(L, 560, 860, "verify", rot=3)
    popup(L, 530, 1030, "otp", rot=-2)
    stext(L, "sign up → verify → OTP", 540, 1440, 64, INK, "InterDisplay-Bold.otf")
    return save(L, "05_signup_wall")


def s06():  # 13-15 s 121
    B = new()
    for x, y, k, r in [(300, 560, "signup", -6), (780, 1240, "otp", 5)]:
        popup(B, x, y, k, alpha=0.3, blur=7, scale=0.7, rot=r)
    L = new()
    hero_number(L, 3.0, 121, 0.15, 1.9, label="Boom. Password #121.", label_t=2.0)
    return save(L, "06_password_121", [B])


def s07():  # 15-17 s turn: popups shatter
    L = new()
    for x, y, k, r, a, b, sc in [(170, 470, "signup", -18, 0.5, 10, 0.6), (900, 640, "verify", 22, 0.45, 12, 0.55),
                                 (180, 1330, "otp", 14, 0.4, 12, 0.55), (890, 1260, "signup", -20, 0.4, 14, 0.5)]:
        popup(L, x, y, k, alpha=a, blur=b, scale=sc, rot=r)
    stext(L, "Skip all that.", 540, 900, 120, INK, "InterDisplay-Black.otf")
    return save(L, "07_skip_all_that")


def s08():  # 17-20 s open BoringTools, pick PDF Merger: spotlight + lifted badge + cursor (no box)
    L = new()
    stext(L, "Open BoringTools", 540, 400, 76, INK, "InterDisplay-Bold.otf")
    w = 900; k = w / 508
    im = Image.open(SHOTS + "10-38-29-328Z.png").convert("RGB")
    crop = (16, 140, 524, 610)
    top = 1000 - int((crop[3] - crop[1]) * k) / 2
    bx0, by0, bx1, by1 = 157, 150, 368, 173           # badge in screenshot px
    shot_card(L, "10-38-29-328Z", crop, w, 540, 1000, dim=(0, 0, 0, 0))
    b = im.crop((bx0 - 4, by0 - 3, bx1 + 4, by1 + 3)); b = b.resize((b.width * 4, b.height * 4), Image.LANCZOS)
    bw = int((bx1 - bx0 + 8) * k * 1.7); bh = int(b.height * bw / b.width)
    b = b.resize((bw, bh), Image.LANCZOS).convert("RGBA"); b.putalpha(rr_mask(bw, bh, bh // 2))
    c = Image.new("RGBA", (bw + 160, bh + 160), (0, 0, 0, 0))
    c.alpha_composite(soft_shadow(bw, bh, bh // 2, opacity=0.28, dy=16)); c.alpha_composite(b, (80, 80))
    bcx = 90 + ((bx0 + bx1) / 2 - crop[0]) * k; bcy = top + ((by0 + by1) / 2 - crop[1]) * k - 30
    place(L, c, bcx, bcy)
    cursor(L, bcx + bw * 0.47, bcy + bh * 0.25, click=0.45)
    return save(L, "08_open_pdf_merger")

def s09():  # 20-25 s actions: one main gradient button + cursor
    L = new()
    stext(L, "Reorder. Rotate.", 540, 640, 90, INK, "InterDisplay-Black.otf")
    stext(L, "Delete. Export.", 540, 760, 90, ACCENT, "InterDisplay-Black.otf")
    gbutton(L, 540, 1060, "Export PDF", 62, press=0.6)
    cursor(L, 738, 1085, click=0.5)
    return save(L, "09_actions")

def s10():  # 24.6 s Done
    L = new()
    box = (170, 715, 910, 1005)   # wider than the word: breathing room left/right
    guide_box(L, box, 1, 1, 1)
    stext(L, "Done.", 540, 845, 150, INK, "InterDisplay-Black.otf")
    stext(L, "One clean PDF.", 540, 1180, 70, INK2, "InterDisplay-Bold.otf")
    return save(L, "10_done")


def s11():  # 26-28 s never leaves your browser: highlighter swipe on the tool's real line (no box)
    L = new()
    stext(L, "Never leaves", 540, 600, 100, INK, "InterDisplay-Black.otf")
    stext(L, "your browser.", 540, 720, 100, ACCENT, "InterDisplay-Black.otf")
    shot_card(L, "10-38-29-328Z", (186, 279, 420, 305), 820, 540, 1000, r=20)
    marker(L, (250, 968, 930, 1034), 1.0, opacity=0.35)
    tag(L, "From the PDF Merger page", 1200)
    return save(L, "11_never_leaves_browser")

def s12():  # 28-30 s 0 uploads: slot number, no box
    L = new()
    hero_number(L, 3.0, 0, 0.15, 0.2, label="files uploaded", label_t=0.3, framed=False, size=420, cy=820)
    return save(L, "12_zero_uploads")

def fit_card(L, file, crop, cx, cy, cw, ch, pad=22, r=26):
    """Uniform card (cw x ch); the real screenshot crop is fitted inside with equal padding."""
    card(L, cx, cy, cw, ch, r=r)
    im = Image.open(SHOTS + file + ".png").convert("RGB").crop(crop)
    im = im.resize((im.width * 3, im.height * 3), Image.LANCZOS)
    sc = min((cw - 2 * pad) / im.width, (ch - 2 * pad) / im.height)
    im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS).convert("RGBA")
    im.putalpha(rr_mask(im.width, im.height, 12))
    place(L, im, cx, cy)


def cover_card(L, file, crop, cx, cy, cw, ch, r=24, pad=20):
    """Fixed-size card. The real crop is fitted inside (nothing cut) with equal padding, and the card is filled with
    the screenshot's own background colour so the padding is seamless and every card has identical edges."""
    src = Image.open(SHOTS + file + ".png").convert("RGB")
    im = src.crop(crop)
    a = np.asarray(im).reshape(-1, 3)
    edge = np.concatenate([np.asarray(im)[0], np.asarray(im)[-1], np.asarray(im)[:, 0], np.asarray(im)[:, -1]])
    bg = tuple(int(v) for v in np.median(edge, axis=0)) + (255,)
    im = im.resize((im.width * 3, im.height * 3), Image.LANCZOS)
    sc = min((cw - 2 * pad) / im.width, (ch - 2 * pad) / im.height)
    im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
    face = Image.new("RGBA", (cw, ch), bg); face.paste(im, ((cw - im.width) // 2, (ch - im.height) // 2))
    face.putalpha(rr_mask(cw, ch, r))
    c = Image.new("RGBA", (cw + 160, ch + 160), (0, 0, 0, 0))
    c.alpha_composite(soft_shadow(cw, ch, r, opacity=0.2)); c.alpha_composite(face, (80, 80))
    ImageDraw.Draw(c).rounded_rectangle((80, 80, 80 + cw, 80 + ch), r, outline=(226, 232, 240, 255), width=3)
    place(L, c, cx, cy)


def s13():  # 30-33 s same for other tools: equal grid of identical cards, real crops, name below
    L = new()
    stext(L, "Same for these.", 540, 470, 86, INK, "InterDisplay-Black.otf")
    cw, ch, xs = 380, 250, (320, 760)
    cells = [("10-40-25-434Z", (46, 647, 479, 907), "GST", 0, 0),
             ("10-40-19-345Z", (176, 396, 480, 582), "Invoices", 1, 0),
             ("10-38-20-861Z", (16, 372, 524, 720), "Attendance", 0, 1),
             ("10-40-33-966Z", (40, 255, 486, 468), "Photos", 1, 1)]
    for f, c, lab, i, j in cells:
        cy = 760 + j * 420
        cover_card(L, f, c, xs[i], cy, cw, ch)
        stext(L, lab, xs[i], cy + ch / 2 + 55, 46, INK, "InterDisplay-Bold.otf")
    return save(L, "13_same_for_these")

def s14():  # 33-34 s No account: typographic strike-through, signup popup falling away
    L = new()
    popup(L, 820, 1420, "signup", alpha=0.35, blur=10, scale=0.6, rot=-24)
    sw = text_w("Sign up", "InterDisplay-Bold.otf", 120)
    stext(L, "Sign up", 540, 790, 120, (148, 163, 184, 255), "InterDisplay-Bold.otf", sh_opacity=0.2)
    strike(L, 540 - sw / 2 - 20, 540 + sw / 2 + 20, 808, 1.0)
    stext(L, "No account.", 540, 960, 130, INK, "InterDisplay-Black.otf")
    return save(L, "14_no_account")

def plane(L, cx, cy, s=1.0, col=ACCENT):
    d = ImageDraw.Draw(L)
    p = [(cx - 34 * s, cy + 2 * s), (cx + 36 * s, cy - 28 * s), (cx + 8 * s, cy + 32 * s), (cx - 2 * s, cy + 10 * s)]
    d.polygon(p, fill=col)
    d.line([(cx - 2 * s, cy + 10 * s), (cx + 36 * s, cy - 28 * s)], fill=(255, 255, 255, 255), width=max(2, int(3 * s)))


def s15():  # 35-40 s end card: brand block on top, share line as its own block at the bottom
    L = new()
    w1 = text_w("Boring", "InterDisplay-Black.otf", 130); w2 = text_w("Tools", "InterDisplay-Black.otf", 130)
    x0 = 540 - (w1 + w2) / 2
    stext(L, "Boring", x0, 600, 130, INK, "InterDisplay-Black.otf", anchor="l")
    stext(L, "Tools", x0 + w1, 600, 130, ACCENT, "InterDisplay-Black.otf", anchor="l")
    stext(L, "free · no signup", 540, 740, 64, INK2, "InterDisplay-Bold.otf")
    gbutton(L, 540, 930, "boringtoolsai.com", 56)
    cursor(L, 838, 958)
    # share block: separate, with its own icon and type
    plane(L, 540, 1250, 1.3)
    stext(L, "Send this to someone", 540, 1355, 58, INK, "InterDisplay-Bold.otf", sh_opacity=0.35)
    stext(L, "with 120 passwords.", 540, 1440, 76, ACCENT, SERIF_I, sh_opacity=0.3)
    return save(L, "15_end_card")


ALL = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15]
if __name__ == "__main__":
    ims = [f() for f in ALL]
    labels = ["0-4s", "4-7s", "7-9s", "9-10s", "10-13s", "13-15s", "15-17s", "17-20s", "20-25s", "25s",
              "26-28s", "28-30s", "30-33s", "33-34s", "35-40s"]
    tw, th = 270, 480
    sheet = Image.new("RGB", (tw * 5 + 60, (th + 50) * 3 + 20), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    for i, im in enumerate(ims):
        x, y = 10 + (i % 5) * (tw + 12), 10 + (i // 5) * (th + 50)
        sheet.paste(im.resize((tw, th)), (x, y))
        d.rectangle((x, y, x + tw - 1, y + th - 1), outline=(220, 220, 220))
        d.text((x + 4, y + th + 8), f"{i+1:02d}  {labels[i]}", font=font("Inter-SemiBold.otf", 26), fill=(30, 30, 30))
    sheet.save(f"{OUT}/00_contact_sheet.jpg", quality=88)
