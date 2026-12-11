"""Reusable light-style UI pieces for reels (popups, icons, screenshot cards). Plain and unbranded."""
from light import *

SHOTS = os.path.join(ROOT, 'screenshots', 'page-2026-12-04T')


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



def plane(L, cx, cy, s=1.0, col=ACCENT):
    d = ImageDraw.Draw(L)
    p = [(cx - 34 * s, cy + 2 * s), (cx + 36 * s, cy - 28 * s), (cx + 8 * s, cy + 32 * s), (cx - 2 * s, cy + 10 * s)]
    d.polygon(p, fill=col)
    d.line([(cx - 2 * s, cy + 10 * s), (cx + 36 * s, cy - 28 * s)], fill=(255, 255, 255, 255), width=max(2, int(3 * s)))


