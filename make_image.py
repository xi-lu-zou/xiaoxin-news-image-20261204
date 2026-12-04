#!/usr/bin/env python3
"""Draw a 1024x1024 six-panel collage summing up Friday 4 December 2026.

Every panel is one verified story: a region tag, a headline, a few short
fact lines and a small flat illustration drawn from primitives. The output
is fully deterministic: same input, same bytes, every run.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", ""), "entry.png")

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

NAVY = (16, 35, 63)
RED = (192, 57, 43)
INK = (24, 28, 36)
GREY = (90, 98, 110)
PAPER = (250, 248, 243)
CARD = (255, 255, 255)

# tag, tag colour, headline, fact lines, scene key
STORIES = [
    (
        "MIDDLE EAST",
        (146, 32, 32),
        "SYRIA NAVY CHIEF KILLED AT SAUDI BASE",
        [
            "Killed Thursday night; confirmed Friday.",
            "Houthis claim the strike; Riyadh calls it",
            "a training accident. 4 officers dead, 7 hurt.",
        ],
        "blast_base",
    ),
    (
        "ASIA",
        (24, 96, 64),
        "PAPUA UNREST DEATH TOLL RISES TO 62",
        [
            "Police confirm 62 dead, 69 hurt on Friday.",
            "39 killed in Wamena; over 11,000 displaced.",
            "Worst unrest in the region in years.",
        ],
        "burning_street",
    ),
    (
        "MIDDLE EAST",
        (146, 32, 32),
        "IRAN SAYS 3 TANKERS HIT MINES IN HORMUZ",
        [
            "Iran claims the blasts; no ship names given.",
            "Reuters and AP cannot verify the claim.",
            "A similar claim on Tuesday was called false.",
        ],
        "tanker_mines",
    ),
    (
        "RUSSIA",
        (64, 68, 88),
        "BLAST AT SAROV NUCLEAR CENTRE KILLS 5",
        [
            "Powder charge blast Thursday night;",
            "announced Friday. Non-nuclear area;",
            "radiation normal, the IAEA says.",
        ],
        "atom_dome",
    ),
    (
        "ASIA",
        (24, 96, 64),
        "KIM ENDS FIRST CHINA STATE VISIT",
        [
            "Returns home Friday at dawn after three days.",
            "First state visit by a North Korean leader",
            "in 44 years. No mention of denuclearisation.",
        ],
        "train",
    ),
    (
        "UNITED STATES",
        (16, 35, 63),
        "HUANG ADMITS NVIDIA CHIPS SMUGGLED TO CHINA",
        [
            "Testified Thursday; senators grilled him Friday.",
            "\u201cI do believe computers are being smuggled.\u201d",
            "Senate votes to summon the commerce secretary.",
        ],
        "chip",
    ),
]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to a pixel width; returns a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def burst(d, cx, cy, r, fill):
    """A jagged explosion star centred at (cx, cy)."""
    import math

    pts = []
    for i in range(24):
        ang = math.pi * i / 12
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=fill)


def draw_scene(d, key, x, y, w, h):
    """Flat illustration for one story, drawn inside (x, y, w, h)."""
    if key == "blast_base":
        d.rectangle([x, y, x + w, y + h], fill=(233, 214, 190))
        d.rectangle([x, y + h - 42, x + w, y + h], fill=(196, 164, 120))
        d.rectangle([x + 18, y + h - 78, x + 78, y + h - 42], fill=(120, 92, 70))
        d.rectangle([x + 92, y + h - 66, x + 148, y + h - 42], fill=(96, 74, 56))
        d.rectangle([x + 240, y + h - 70, x + 312, y + h - 42], fill=(120, 92, 70))
        burst(d, x + 210, y + 62, 52, (232, 126, 32))
        burst(d, x + 210, y + 62, 30, (244, 196, 66))
        d.ellipse([x + 262, y + 30, x + 296, y + 64], fill=(244, 208, 90))
    elif key == "burning_street":
        d.rectangle([x, y, x + w, y + h], fill=(52, 58, 74))
        d.rectangle([x + 12, y + 52, x + 96, y + h - 18], fill=(30, 34, 46))
        d.rectangle([x + 108, y + 30, x + 200, y + h - 18], fill=(38, 43, 58))
        d.rectangle([x + 212, y + 64, x + 318, y + h - 18], fill=(30, 34, 46))
        for wx in (28, 58, 124, 160, 232, 268):
            d.rectangle([x + wx, y + 66, x + wx + 16, y + 86], fill=(232, 190, 90))
        d.polygon(
            [(x + 150, y + 108), (x + 132, y + h - 18), (x + 168, y + h - 18)],
            fill=(232, 126, 32),
        )
        d.polygon(
            [(x + 150, y + 96), (x + 138, y + h - 18), (x + 162, y + h - 18)],
            fill=(244, 196, 66),
        )
        d.ellipse([x + 196, y + 34, x + 226, y + 64], fill=(160, 164, 172))
        d.ellipse([x + 214, y + 18, x + 244, y + 48], fill=(176, 180, 188))
    elif key == "tanker_mines":
        d.rectangle([x, y, x + w, y + h], fill=(178, 214, 235))
        d.rectangle([x, y + h - 52, x + w, y + h], fill=(38, 98, 140))
        d.rectangle([x, y + h - 66, x + w, y + h - 52], fill=(64, 130, 170))
        d.rectangle([x + 60, y + h - 96, x + 260, y + h - 52], fill=(28, 34, 44))
        for cx in (88, 128, 168, 208, 244):
            d.rectangle([x + cx, y + h - 122, x + cx + 24, y + h - 96], fill=(196, 64, 48))
        d.rectangle([x + 248, y + h - 128, x + 258, y + h - 96], fill=(28, 34, 44))
        for mx, my, mr in ((52, 96, 16), (296, 78, 13)):
            burst(d, x + mx, y + my, mr, (44, 48, 56))
        d.text((x + 12, y + 10), "STRAIT OF HORMUZ", font=font(BOLD, 15), fill=(24, 60, 88))
    elif key == "atom_dome":
        d.rectangle([x, y, x + w, y + h], fill=(222, 226, 232))
        d.pieslice([x + 96, y + 44, x + 234, y + 168], 180, 360, fill=(96, 104, 122))
        d.rectangle([x + 96, y + 96, x + 234, y + h - 18], fill=(96, 104, 122))
        d.rectangle([x + 158, y + 22, x + 172, y + 52], fill=(64, 68, 88))
        cx, cy = x + 66, y + 58
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(192, 57, 43))
        for ang in (0, 60, 120):
            import math

            a = math.radians(ang)
            ex, ey = abs(34 * math.cos(a)), abs(16 * math.sin(a))
            d.ellipse(
                [cx - ex, cy - ey, cx + ex, cy + ey],
                outline=(64, 68, 88),
                width=2,
            )
        burst(d, x + 262, y + 52, 26, (232, 126, 32))
    elif key == "train":
        d.rectangle([x, y, x + w, y + h], fill=(214, 232, 220))
        d.ellipse([x + 268, y + 18, x + 306, y + 56], fill=(244, 208, 90))
        d.rectangle([x, y + h - 30, x + w, y + h - 22], fill=(96, 92, 84))
        for tx in range(0, w, 34):
            d.line([x + tx, y + h - 30, x + tx, y + h - 14], fill=(64, 60, 54), width=3)
        d.rectangle([x + 30, y + 74, x + 150, y + h - 30], fill=(178, 42, 36))
        d.rectangle([x + 150, y + 82, x + 240, y + h - 30], fill=(196, 64, 48))
        d.rectangle([x + 240, y + 82, x + 300, y + h - 30], fill=(196, 64, 48))
        for wx in (44, 84, 164, 204, 252, 284):
            d.rectangle([x + wx, y + 88, x + wx + 24, y + 112], fill=(220, 232, 240))
        d.polygon([(x + 30, y + 74), (x + 62, y + 74), (x + 62, y + 52), (x + 30, y + 52)], fill=(178, 42, 36))
        d.rectangle([x + 38, y + 58, x + 56, y + 72], fill=(220, 232, 240))
        d.rectangle([x + 12, y + 20, x + 92, y + 44], fill=(196, 42, 36))
        d.text((x + 18, y + 24), "BEIJING", font=font(BOLD, 14), fill=(255, 255, 255))
    elif key == "chip":
        d.rectangle([x, y, x + w, y + h], fill=(36, 44, 62))
        d.rectangle([x + 105, y + 30, x + 225, y + 150], fill=(18, 22, 34))
        for i in range(6):
            px = x + 122 + i * 18
            d.line([px, y + 14, px, y + 30], fill=(212, 175, 88), width=4)
            d.line([px, y + 150, px, y + 166], fill=(212, 175, 88), width=4)
            py = y + 46 + i * 18
            d.line([x + 89, py, x + 105, py], fill=(212, 175, 88), width=4)
            d.line([x + 225, py, x + 241, py], fill=(212, 175, 88), width=4)
        d.rectangle([x + 135, y + 62, x + 195, y + 118], fill=(38, 98, 140))
        d.text((x + 148, y + 76), "AI", font=font(BOLD, 30), fill=(255, 255, 255))


def draw_panel(d, story, x, y, w, h):
    tag, colour, headline, facts, scene = story
    d.rectangle([x, y, x + w, y + h], fill=CARD)
    d.rectangle([x, y, x + w, y + h], outline=(214, 216, 222), width=2)
    d.rectangle([x, y, x + w, y + 30], fill=colour)
    d.text((x + 10, y + 7), tag, font=font(BOLD, 15), fill=(255, 255, 255))
    draw_scene(d, scene, x + 6, y + 36, w - 12, 158)
    hy = y + 206
    for line in wrap(d, headline, font(BOLD, 25), w - 20):
        d.text((x + 10, hy), line, font=font(BOLD, 25), fill=INK)
        hy += 30
    d.line([x + 10, hy + 6, x + w - 10, hy + 6], fill=(214, 216, 222), width=2)
    fy = hy + 16
    for line in facts:
        for sub in wrap(d, line, font(REG, 17), w - 20):
            d.text((x + 10, fy), sub, font=font(REG, 17), fill=(52, 58, 70))
            fy += 23


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 96], fill=NAVY)
    d.text((16, 12), "THE WORLD IN ONE DAY", font=font(BOLD, 44), fill=(255, 255, 255))
    d.text((16, 62), "Friday 4 December 2026", font=font(REG, 23), fill=(196, 206, 220))
    d.rectangle([W - 118, 22, W - 16, 74], fill=RED)
    d.text((W - 106, 34), "DEC 4", font=font(BOLD, 26), fill=(255, 255, 255))
    d.rectangle([0, 96, W, 100], fill=RED)
    cols, rows = 3, 2
    pw, ph = 330, 454
    gx, gy = 8, 108
    for i, story in enumerate(STORIES):
        cx = gx + (i % cols) * (pw + 9)
        cy = gy + (i // cols) * (ph + 8)
        draw_panel(d, story, cx, cy, pw, ph)
    img.save(OUT, format="PNG")


if __name__ == "__main__":
    main()
