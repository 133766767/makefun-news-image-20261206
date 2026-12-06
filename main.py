#!/usr/bin/env python3
"""make.fun bounty entry: "Sum up 6 December's world news in one image".

Writes one 1024x1024 PNG summarising world news of Sunday 6 December 2026.
Zero network, zero randomness, zero timestamps: two runs produce identical bytes.
Fonts are loaded from ./fonts/ first (bundled Liberation fonts, SIL OFL),
falling back to system font paths.

Usage:  python3 main.py            # writes /output/entry.png if /output exists,
                                   # otherwise ./output/entry.png
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT_ENV = os.environ.get("OUTPUT_PATH")

# ---------------------------------------------------------------- fonts
def load_font(name, size):
    candidates = [
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", name),
        os.path.join("/usr/share/fonts/truetype/liberation", name),
        os.path.join("/usr/share/fonts/truetype/dejavu", name),
    ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    raise FileNotFoundError(f"font not found: {name}")


SERIF_B = "LiberationSerif-Bold.ttf"
SERIF_I = "LiberationSerif-Italic.ttf"
SERIF_R = "LiberationSerif-Regular.ttf"
SANS_B = "LiberationSans-Bold.ttf"
SANS_R = "LiberationSans-Regular.ttf"

# ---------------------------------------------------------------- palette
PAPER = (248, 244, 234)      # warm newsprint
INK = (24, 24, 22)
RED = (178, 34, 34)
NAVY = (26, 42, 74)
GREY = (110, 108, 100)
RULE = (24, 24, 22)
TAG_COLORS = {
    "MIDDLE EAST": (178, 34, 34),
    "ASIA": (176, 96, 0),
    "EUROPE": (26, 42, 74),
    "UNITED STATES": (34, 90, 60),
    "WORLD": (90, 40, 90),
    "TECH & SOCIETY": (0, 110, 120),
}

# ---------------------------------------------------------------- content
# Every item verified against reporting dated 6 December 2026.
LEAD = {
    "tag": "LEAD · MIDDLE EAST",
    "headline": "Israel says it killed Hamas's military chief in Gaza strike",
    "summary": (
        "Israel's military said it killed Nafez Sabih, head of Hamas's armed wing, "
        "in an overnight airstrike on Gaza City — the fifth commander to lead the "
        "group's military wing since the war began in October 2023."
    ),
    "source": "REUTERS",
}

STORIES = [
    {
        "tag": "PAKISTAN",
        "color": "MIDDLE EAST",
        "headline": "Eight hostages killed as mine siege ends",
        "summary": "Militants attacked the Reko Diq copper and gold camp in Balochistan; "
                   "three foreign workers were among the dead.",
        "source": "XINHUA",
    },
    {
        "tag": "UKRAINE",
        "color": "EUROPE",
        "headline": "Twelve killed as Russian missiles hit Kyiv and Kaniv dam",
        "summary": "Overnight strikes targeted the capital and a hydroelectric dam "
                   "across the Dnipro River.",
        "source": "REUTERS",
    },
    {
        "tag": "CHINA",
        "color": "ASIA",
        "headline": "Tunnel fire kills 26, most of them bus passengers",
        "summary": "A truck caught fire in the Jikeng Tunnel in Fujian; a bus "
                   "was trapped behind the burning vehicle.",
        "source": "CCTV",
    },
    {
        "tag": "UNITED STATES",
        "color": "UNITED STATES",
        "headline": "U.S. shed 6,000 jobs in November",
        "summary": "Employers cut jobs unexpectedly, far short of the roughly 90,000 "
                   "gain economists had expected.",
        "source": "ASSOCIATED PRESS",
    },
    {
        "tag": "UNITED STATES",
        "color": "UNITED STATES",
        "headline": "First U.S. military firing-squad execution since 1961",
        "summary": "Former Army psychiatrist Nidal Hasan was executed in Texas for "
                   "the 2009 Fort Hood shooting.",
        "source": "THE NEW YORK TIMES",
    },
    {
        "tag": "AUSTRALIA",
        "color": "TECH & SOCIETY",
        "headline": "Under-16 social media ban hits 1.5 million accounts",
        "summary": "Australia's world-first age ban took effect, disabling accounts "
                   "held by under-16s.",
        "source": "AGENCE FRANCE-PRESSE",
    },
]

BRIEF = [
    "Schumer to retire in 2028, ending a near 50-year run in Congress",
    "Gambia: Barrow leads the presidential vote count at about 49%",
    "ESA's Gaia releases a map of two billion stars",
]

FOOTER = ("Sources: Reuters · Associated Press · Xinhua · CCTV · The New York Times · "
          "Agence France-Presse  —  All stories reported Sunday, 6 December 2026")


# ---------------------------------------------------------------- helpers
def wrap(draw, text, font, max_w):
    """Greedy word wrap; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_centered(draw, y, text, font, fill, width=W):
    w = draw.textlength(text, font=font)
    draw.text(((width - w) / 2, y), text, font=font, fill=fill)
    return y + font.size + 4


def rule(draw, y, weight=2, color=RULE, x0=36, x1=988):
    draw.line([(x0, y), (x1, y)], fill=color, width=weight)


# ---------------------------------------------------------------- render
def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    f_kicker = load_font(SANS_B, 16)
    f_title = load_font(SERIF_B, 60)
    f_date = load_font(SERIF_I, 21)
    f_tag = load_font(SANS_B, 15)
    f_lead_h = load_font(SERIF_B, 40)
    f_lead_s = load_font(SANS_R, 19)
    f_src = load_font(SANS_B, 12)
    f_grid_tag = load_font(SANS_B, 13)
    f_grid_h = load_font(SANS_B, 21)
    f_grid_s = load_font(SANS_R, 16)
    f_brief = load_font(SANS_B, 15)
    f_footer = load_font(SANS_R, 12)

    # ---- masthead
    d.text((36, 34), "THE WORLD", font=f_kicker, fill=INK)
    right = "SUNDAY"
    d.text((988 - d.textlength(right, font=f_kicker), 34), right,
           font=f_kicker, fill=RED)
    draw_centered(d, 58, "The World in One Day", f_title, INK)
    draw_centered(d, 126, "Sunday, 6 December 2026  —  The day's world news, in one image",
                  f_date, GREY)
    rule(d, 158, 3)
    rule(d, 163, 1)

    # ---- lead story (positions computed from actual text height)
    y = 180
    tag = LEAD["tag"]
    tw = d.textlength(tag, font=f_tag) + 16
    d.rectangle([36, y, 36 + tw, y + 24], fill=RED)
    d.text((44, y + 4), tag, font=f_tag, fill=(255, 255, 255))
    y += 30
    for line in wrap(d, LEAD["headline"], f_lead_h, 952):
        d.text((36, y), line, font=f_lead_h, fill=INK)
        y += 44
    y += 2
    for line in wrap(d, LEAD["summary"], f_lead_s, 952):
        d.text((36, y), line, font=f_lead_s, fill=(58, 56, 50))
        y += 24
    y += 6
    d.text((36, y), "SOURCE: " + LEAD["source"], font=f_src, fill=GREY)
    rule_y = y + 20
    rule(d, rule_y, 2)

    # ---- story grid: 2 columns x 3 rows
    col_w, row_h = 466, 150
    gx, gy = 36, rule_y + 18
    for i, s in enumerate(STORIES):
        cx = gx + (i % 2) * (col_w + 20)
        cy = gy + (i // 2) * (row_h + 14)
        color = TAG_COLORS[s["color"]]
        d.text((cx, cy), s["tag"], font=f_grid_tag, fill=color)
        hy = cy + 20
        for line in wrap(d, s["headline"], f_grid_h, col_w):
            d.text((cx, hy), line, font=f_grid_h, fill=INK)
            hy += 26
        sy = hy + 4
        for line in wrap(d, s["summary"], f_grid_s, col_w):
            d.text((cx, sy), line, font=f_grid_s, fill=(58, 56, 50))
            sy += 21
        d.text((cx, cy + row_h - 14), "SOURCE: " + s["source"],
               font=f_src, fill=GREY)
        if i % 2 == 0:
            d.line([(cx + col_w + 10, cy + 4), (cx + col_w + 10, cy + row_h - 8)],
                   fill=(200, 194, 180), width=1)

    # ---- in brief band
    by = 880
    d.rectangle([36, by, 988, by + 66], fill=NAVY)
    d.text((52, by + 8), "IN BRIEF", font=f_tag, fill=(255, 210, 90))
    brief_lines = wrap(d, "  •  ".join(BRIEF), f_brief, 920)
    byy = by + 30
    for line in brief_lines:
        d.text((52, byy), line, font=f_brief, fill=(255, 255, 255))
        byy += 19

    # ---- footer
    rule(d, 962, 1, color=(200, 194, 180))
    fw = d.textlength(FOOTER, font=f_footer)
    d.text(((W - fw) / 2, 972), FOOTER, font=f_footer, fill=GREY)

    return img


def main():
    if OUT_ENV:
        out = OUT_ENV
    elif os.path.isdir("/output"):
        out = "/output/entry.png"
    else:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "output", "entry.png")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    img = render()
    img.save(out, format="PNG", optimize=True)
    print(f"wrote {out} ({img.size[0]}x{img.size[1]}, "
          f"{os.path.getsize(out)} bytes)")


if __name__ == "__main__":
    main()
