#!/usr/bin/env python3
"""Render the Doppio poster (1600x900) for make.fun bounty
u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401.

Logo: the official Doppio SVG from RULES.txt, rendered UNALTERED with
cairosvg (only #3B2C56 -> #F3EEE9 as instructed for dark backgrounds),
Outfit 700 from Google Fonts. Everything else is drawn with PIL using
only facts from the brief.
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SLUG = "u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401"
DEV = os.path.expanduser(f"~/workspace/makefun/{SLUG}-dev")
os.makedirs(DEV, exist_ok=True)

W, H = 1600, 900

# ---- 1. Logo: exact SVG from RULES.txt, #3B2C56 -> #F3EEE9 (dark bg) ----
LOGO_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 330 100"><defs><clipPath id="y"><circle cx="42" cy="46" r="26"/></clipPath></defs><style>@font-face{font-family:'Outfit';font-weight:700;src:url('file:///tmp/Outfit-Bold.ttf') format('truetype');}</style><circle cx="42" cy="46" r="26" fill="#F3EEE9"/><circle cx="62" cy="58" r="22" fill="#F0664A"/><circle cx="62" cy="58" r="22" fill="#F4A47E" clip-path="url(#y)"/><text x="100" y="68" font-family="Outfit" font-weight="700" font-size="50" fill="#F3EEE9">Dop<tspan fill="#F0664A">p</tspan>io</text></svg>"""
with open("/tmp/logo-dark.svg", "w") as f:
    f.write(LOGO_SVG)

import cairosvg
cairosvg.svg2png(url="/tmp/logo-dark.svg", write_to="/tmp/logo-dark.png",
                 output_width=990, output_height=300)
logo = Image.open("/tmp/logo-dark.png").convert("RGBA")
print("logo rendered:", logo.size)

# ---- 2. Poster composition with PIL ----
CREAM = (243, 238, 233)
CORAL = (240, 102, 74)
PEACH = (244, 164, 126)
MUTED = (207, 196, 220)
FAINT = (160, 145, 178)

F_BOLD = "/tmp/Outfit-Bold.ttf"
F_SEMI = "/tmp/Outfit-600.ttf"
F_MED = "/tmp/Outfit-500.ttf"
F_REG = "/tmp/Outfit-400.ttf"
F_BEN = "/usr/share/fonts/truetype/noto/NotoSansBengali-Regular.ttf"
F_BEN_B = "/usr/share/fonts/truetype/noto/NotoSansBengali-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

# background: vertical gradient + soft glows
img = Image.new("RGB", (W, H), (26, 13, 36))
grad = Image.new("L", (1, H))
for y in range(H):
    t = y / H
    grad.putpixel((0, y), int(255 * (1 - t * 0.55)))
top = Image.new("RGB", (W, H), (38, 21, 58))
bot = Image.new("RGB", (W, H), (19, 9, 30))
img = Image.composite(top, bot, grad.resize((W, H)))

glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([1150, -260, 1850, 340], fill=(240, 102, 74, 60))
gd.ellipse([-220, 620, 420, 1080], fill=(122, 82, 180, 70))
gd.ellipse([700, 700, 1150, 1000], fill=(244, 164, 126, 28))
glow = glow.filter(ImageFilter.GaussianBlur(120))
img = Image.alpha_composite(img.convert("RGBA"), glow)
d = ImageDraw.Draw(img)

# faint decorative ring, bottom-right corner (empty area only)
d.ellipse([1470, 800, 1590, 920], outline=(243, 238, 233, 36), width=2)

# ---- logo (unaltered render), top-left ----
logo_w = 400
logo_h = int(logo_w * logo.size[1] / logo.size[0])
logo_r = logo.resize((logo_w, logo_h), Image.LANCZOS)
img.paste(logo_r, (88, 66), logo_r)

# ---- top-right free pill ----
pill_text = "FREE  ·  2 HOURS / MONTH  ·  NO CARD"
pf = font(F_SEMI, 25)
tw = d.textlength(pill_text, font=pf)
px0, py0 = 1600 - 88 - int(tw) - 56, 78
d.rounded_rectangle([px0, py0, px0 + int(tw) + 56, py0 + 56], radius=28,
                    outline=(240, 102, 74, 255), width=2)
d.text((px0 + 28, py0 + 13), pill_text, font=pf, fill=CORAL)

# ---- headline ----
y = 268
d.text((88, y), "Your meeting talked.", font=font(F_BOLD, 86), fill=CREAM)
y += 108
d.text((88, y), "Doppio", font=font(F_BOLD, 86), fill=CORAL)
w_doppio = d.textlength("Doppio", font=font(F_BOLD, 86))
d.text((88 + w_doppio, y), " took notes.", font=font(F_BOLD, 86), fill=CREAM)

# ---- subhead ----
y = 512
d.text((88, y), "AI note taker for meetings, classes & calls —", font=font(F_REG, 35), fill=MUTED)
y += 48
d.text((88, y), "in 60+ languages.", font=font(F_BOLD, 35), fill=CREAM)

# ---- chips ----
chips = ["No bot joins", "Audio never stored", "60+ languages"]
cx, cy = 88, 622
cf = font(F_MED, 26)
for c in chips:
    cw = int(d.textlength(c, font=cf)) + 44
    d.rounded_rectangle([cx, cy, cx + cw, cy + 52], radius=26,
                        fill=(52, 32, 80), outline=(140, 118, 170), width=1)
    d.ellipse([cx + 16, cy + 21, cx + 26, cy + 31], fill=CORAL)
    d.text((cx + 36, cy + 11), c, font=cf, fill=CREAM)
    cx += cw + 16

# ---- footer, bottom-left ----
fy = 800
d.text((88, fy), "heydoppio.com", font=font(F_BOLD, 28), fill=CORAL)
fw = d.textlength("heydoppio.com", font=font(F_BOLD, 28))
d.text((88 + fw + 18, fy + 2), "Summary + action items right after the meeting  ·  Speaker labels  ·  Ask Doppio with timestamped answers",
       font=font(F_REG, 23), fill=FAINT)
d.text((88, fy + 44), "MCP for Claude, ChatGPT & Gemini — Pro and up",
       font=font(F_REG, 22), fill=FAINT)

# ---- right card: mock live transcript ----
CX, CY, CW, CH = 1010, 190, 502, 610
card = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
cd = ImageDraw.Draw(card)
cd.rounded_rectangle([0, 0, CW - 1, CH - 1], radius=28, fill=(44, 26, 69, 235),
                    outline=(255, 255, 255, 55), width=2)
# header
cd.ellipse([28, 30, 42, 44], fill=CORAL)
cd.text((54, 24), "LIVE TRANSCRIPT", font=font(F_BOLD, 23), fill=CREAM)
cd.text((CW - 28 - cd.textlength("60+ LANGUAGES", font=font(F_SEMI, 20)), 27),
        "60+ LANGUAGES", font=font(F_SEMI, 20), fill=PEACH)
cd.line([28, 66, CW - 28, 66], fill=(255, 255, 255, 45), width=1)

yy = 86
def speaker(name, ts):
    global yy
    cd.text((28, yy), name, font=font(F_BOLD, 22), fill=CORAL)
    nw = cd.textlength(name, font=font(F_BOLD, 22))
    cd.text((28 + nw + 10, yy + 1), "·  " + ts, font=font(F_REG, 21), fill=FAINT)
    yy += 34

def split_runs(word):
    """Split a word into (text, is_bengali) runs so mixed words like
    'meeting-এ' draw Latin chars in Outfit and Bengali chars in Noto."""
    runs, cur, cur_ben = [], "", None
    for ch in word:
        b = "\u0980" <= ch <= "\u09ff"
        if cur_ben is None or b == cur_ben:
            cur += ch; cur_ben = b
        else:
            runs.append((cur, cur_ben)); cur, cur_ben = ch, b
    if cur:
        runs.append((cur, cur_ben))
    return runs

def wrap_mixed(segments, maxw, size_outfit, size_ben):
    """segments: list of (text, fontpath, size). Wrap into lines of (text, font) runs.
    Font is picked per script-run: Bengali-range chars -> Bengali font,
    anything else -> Outfit (Noto Sans Bengali has no Latin glyphs)."""
    lines, cur, curw = [], [], 0
    for text, fp, sz in segments:
        for word in text.split(" "):
            runs = [(t, font(F_BEN if b else F_REG, sz)) for t, b in split_runs(word)]
            ww = sum(cd.textlength(t + (" " if i == len(runs) - 1 else ""), font=f)
                     for i, (t, f) in enumerate(runs))
            if cur and curw + ww > maxw:
                lines.append(cur); cur, curw = [], 0
            cur.append((runs, word)); curw += ww
    if cur:
        lines.append(cur)
    return lines

def para(segments, maxw, size_o=25, size_b=25, leading=32):
    global yy
    for line in wrap_mixed(segments, maxw, size_o, size_b):
        x = 28
        for runs, word in line:
            for i, (t, fnt) in enumerate(runs):
                s = t + (" " if i == len(runs) - 1 else "")
                cd.text((x, yy), s, font=fnt, fill=CREAM)
                x += cd.textlength(s, font=fnt)
        yy += leading
    yy += 4

speaker("AYESHA", "00:12")
para([("আমি meeting-এ join করছি —", F_BEN, 25),
      ("let's start with the budget.", F_REG, 25)], CW - 56)
speaker("RAHIM", "00:31")
para([("Sounds good — I'll share the doc.", F_REG, 25)], CW - 56)

cd.line([28, yy + 2, CW - 28, yy + 2], fill=(255, 255, 255, 45), width=1)
yy += 16
cd.text((28, yy), "SUMMARY", font=font(F_BOLD, 22), fill=PEACH)
yy += 34
for b in ["Budget approved for the Q1 launch.",
          "Pricing doc shared after the call."]:
    cd.text((28, yy), "•  " + b, font=font(F_REG, 24), fill=CREAM)
    yy += 32
yy += 6
cd.text((28, yy), "ACTION ITEMS", font=font(F_BOLD, 22), fill=PEACH)
yy += 34
for a in ["Rahim — share the pricing doc",
          "Ayesha — confirm the launch date"]:
    cd.rounded_rectangle([28, yy + 5, 46, yy + 23], radius=4,
                         outline=(244, 164, 126, 255), width=2)
    cd.text((58, yy), a, font=font(F_REG, 24), fill=CREAM)
    yy += 32
yy += 6
cd.line([28, yy + 2, CW - 28, yy + 2], fill=(255, 255, 255, 45), width=1)
yy += 16
cd.text((28, yy), "ASK DOPPIO  ·  04:12", font=font(F_BOLD, 22), fill=PEACH)
yy += 32
cd.text((28, yy), "Q: What did we decide on pricing?", font=font(F_MED, 24), fill=MUTED)
yy += 30
cd.text((28, yy), "A: Budget approved for Q1 — see 00:31.", font=font(F_REG, 24), fill=CREAM)

img.paste(card, (CX, CY), card)

out = os.path.join(DEV, "poster.png")
img.convert("RGB").save(out, "PNG")
print("saved:", out, img.size)
