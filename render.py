#!/usr/bin/env python3
"""Render a one-page newspaper infographic: world news of 3 December 2026.

Draws six verified stories onto a 1024x1024 PNG with Pillow only.
Run:  python3 render.py   -> writes entry.png next to this script.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

W, H = 1024, 1024
PAPER = (250, 246, 238)
NAVY = (18, 35, 63)
GOLD = (201, 162, 39)
GREY = (110, 110, 108)
DARK_GREY = (74, 74, 72)
WHITE = (255, 255, 255)
CARD_BORDER = (214, 208, 196)

SERIF_BOLD = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    lines, current = [], ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


STORIES = [
    {
        "kicker": "ASIA · CHINA",
        "color": (192, 57, 43),
        "title": "Kim in Beijing as Xi pledges \u2018steadfast support\u2019",
        "summary": "North Korea\u2019s Kim Jong Un makes his first state visit to China in 15 years, and Xi Jinping says the two countries will tighten ties.",
    },
    {
        "kicker": "UNITED STATES",
        "color": (14, 124, 123),
        "title": "Senate passes bill to force out Epstein files",
        "summary": "The US Senate votes to let states and victims sue for the release of the Epstein files, sending the bill to President Trump.",
    },
    {
        "kicker": "MIGRATION",
        "color": (183, 121, 31),
        "title": "224 migrants dead as boat capsizes off Mauritania",
        "summary": "At least 224 people die after a migrant boat sinks off the Mauritanian coast, one of the year\u2019s deadliest crossings.",
    },
    {
        "kicker": "INDIA",
        "color": (91, 75, 138),
        "title": "India votes to expand parliament to 850 seats",
        "summary": "The Lok Sabha passes delimitation and women\u2019s reservation bills, expanding the house to 850 seats with a 33% quota for women.",
    },
    {
        "kicker": "BUSINESS",
        "color": (46, 125, 50),
        "title": "Warren Buffett dies at 96",
        "summary": "The Berkshire Hathaway chairman and legendary investor dies at 96, as tributes pour in from world leaders and markets.",
    },
    {
        "kicker": "MIDDLE EAST",
        "color": (44, 95, 138),
        "title": "Trump authorizes military aid to Syria",
        "summary": "The US president approves military aid to Syria as Washington recalibrates its role in the region.",
    },
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # --- Masthead -------------------------------------------------------
    draw.rectangle([0, 0, W, 148], fill=NAVY)
    draw.text((24, 40), "WORLD NEWS", font=font(SERIF_BOLD, 62), fill=WHITE)
    draw.text((W - 24, 30), "THURSDAY", font=font(SANS_BOLD, 22),
              fill=GOLD, anchor="ra")
    draw.text((W - 24, 58), "3 DECEMBER 2026", font=font(SANS_BOLD, 30),
              fill=WHITE, anchor="ra")
    draw.rectangle([0, 142, W, 148], fill=GOLD)

    # --- Subtitle line --------------------------------------------------
    draw.text((24, 168), "The day in six stories", font=font(SERIF, 25),
              fill=NAVY)
    cities = "Beijing \u00b7 Washington \u00b7 Nouakchott \u00b7 New Delhi \u00b7 Omaha \u00b7 Damascus"
    draw.text((W - 24, 174), cities, font=font(SANS, 17), fill=GREY,
              anchor="ra")

    # --- Story grid: 2 cols x 3 rows -----------------------------------
    card_w, card_h, gap = 476, 250, 12
    origin_x, origin_y = 24, 208
    pad = 20
    inner_w = card_w - 2 * pad
    kicker_f = font(SANS_BOLD, 15)
    title_f = font(SANS_BOLD, 26)
    summary_f = font(SANS, 19)

    for i, story in enumerate(STORIES):
        col, row = i % 2, i // 2
        x0 = origin_x + col * (card_w + gap)
        y0 = origin_y + row * (card_h + gap)
        x1, y1 = x0 + card_w, y0 + card_h

        draw.rectangle([x0, y0, x1, y1], fill=WHITE, outline=CARD_BORDER,
                       width=1)
        draw.rectangle([x0, y0, x1, y0 + 8], fill=story["color"])

        y = y0 + 8 + 16
        draw.text((x0 + pad, y), story["kicker"], font=kicker_f,
                  fill=story["color"])
        y += 26

        title_lines = wrap(draw, story["title"], title_f, inner_w)
        assert len(title_lines) <= 3, f"title too long: {story['title']}"
        for line in title_lines:
            draw.text((x0 + pad, y), line, font=title_f, fill=NAVY)
            y += 32
        y += 6

        summary_lines = wrap(draw, story["summary"], summary_f, inner_w)
        assert len(summary_lines) <= 4, f"summary too long: {story['title']}"
        for line in summary_lines:
            draw.text((x0 + pad, y), line, font=summary_f, fill=DARK_GREY)
            y += 24

        assert y <= y1 - 10, f"text overflows card: {story['title']}"
        print(f"card {i + 1}: title {len(title_lines)} lines, "
              f"summary {len(summary_lines)} lines, bottom y={y} (card ends {y1})")

    # --- Footer ---------------------------------------------------------
    draw.text((24, 992),
              "Compiled 3 December 2026 from wire reports (AP \u00b7 Reuters \u00b7 AFP).",
              font=font(SANS, 16), fill=GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, format="PNG", optimize=True)
    print(f"wrote {out} {img.size} {os.path.getsize(out)} bytes")


if __name__ == "__main__":
    main()
