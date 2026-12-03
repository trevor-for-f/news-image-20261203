"""Render the 3 December 2026 world-news infographic (1024x1024 PNG).

Six stories, each verified against wire reports published on 3 December 2026:
Kim Jong Un's state visit to Beijing, the US Senate's Epstein-files bill,
the migrant boat disaster off Mauritania, India's parliament expansion,
Warren Buffett's death at 96, and US military aid to Syria.
Run: python3 render.py  ->  writes entry.png beside this file.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 246, 238)
NAVY = (18, 35, 63)
GOLD = (201, 162, 39)
INK = (32, 32, 32)
MUTED = (110, 104, 92)
CARD = (255, 255, 255)
BORDER = (221, 213, 195)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SERIF_I = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit in max_w px."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


STORIES = [
    ("ASIA \u00b7 CHINA", (192, 57, 43),
     "Kim in Beijing as Xi pledges \u2018steadfast support\u2019",
     "North Korea\u2019s Kim Jong Un makes his first state visit to China in 15 years, "
     "and Xi Jinping says the two countries will tighten ties."),
    ("UNITED STATES", (14, 124, 123),
     "Senate passes bill to force out Epstein files",
     "The US Senate votes to let states and victims sue for the release of the "
     "Epstein files, sending the bill to President Trump."),
    ("MIGRATION", (183, 121, 31),
     "224 migrants dead as boat capsizes off Mauritania",
     "At least 224 people die after a migrant boat sinks off the Mauritanian coast, "
     "one of the year\u2019s deadliest crossings."),
    ("INDIA", (91, 75, 138),
     "India votes to expand parliament to 850 seats",
     "The Lok Sabha passes delimitation and women\u2019s reservation bills, expanding "
     "the house to 850 seats with a 33% quota for women."),
    ("BUSINESS", (46, 125, 50),
     "Warren Buffett dies at 96",
     "The Berkshire Hathaway chairman and legendary investor dies at 96, as tributes "
     "pour in from world leaders and markets."),
    ("MIDDLE EAST", (44, 95, 138),
     "Trump authorizes military aid to Syria",
     "The US president approves military aid to Syria as Washington recalibrates "
     "its role in the region."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.text((32, 34), "WORLD NEWS", font=font(SERIF_B, 62), fill=(255, 255, 255))
    d.text((992, 40), "THURSDAY", font=font(SANS_B, 22), fill=GOLD, anchor="ra")
    d.text((992, 72), "3 DECEMBER 2026", font=font(SANS_B, 30), fill=(255, 255, 255), anchor="ra")
    d.rectangle([0, 148, W, 154], fill=GOLD)

    # ---- subhead ----
    d.text((32, 168), "The day in six stories",
           font=font(SERIF_I, 25), fill=NAVY)
    d.text((992, 174), "Beijing \u00b7 Washington \u00b7 Nouakchott \u00b7 New Delhi \u00b7 Omaha \u00b7 Damascus",
           font=font(SANS, 17), fill=MUTED, anchor="ra")

    # ---- story grid: 2 cols x 3 rows ----
    gx, gy = 24, 208
    cw, ch, gap = 476, 250, 12
    f_kick = font(SANS_B, 15)
    f_head = font(SANS_B, 26)
    f_sum = font(SANS, 19)
    for i, (kicker, accent, headline, summary) in enumerate(STORIES):
        x = gx + (i % 2) * (cw + gap)
        y = gy + (i // 2) * (ch + gap)
        d.rectangle([x, y, x + cw, y + ch], fill=CARD, outline=BORDER, width=1)
        d.rectangle([x, y, x + cw, y + 8], fill=accent)
        tx = x + 20
        tw = cw - 40
        d.text((tx, y + 22), kicker, font=f_kick, fill=accent)
        lines = wrap(d, headline, f_head, tw)
        ly = y + 48
        for line in lines:
            d.text((tx, ly), line, font=f_head, fill=NAVY)
            ly += 33
        slines = wrap(d, summary, f_sum, tw)
        ly += 6
        for line in slines:
            d.text((tx, ly), line, font=f_sum, fill=INK)
            ly += 25
        assert ly <= y + ch - 12, f"story {i + 1} overflows card ({ly} > {y + ch - 12})"
        print(f"story {i + 1}: headline {len(lines)} lines, summary {len(slines)} lines")

    # ---- footer ----
    d.text((24, 992), "Compiled 3 December 2026 from wire reports (AP \u00b7 Reuters \u00b7 AFP).",
           font=font(SANS, 16), fill=MUTED)

    img.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
