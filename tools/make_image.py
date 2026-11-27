#!/usr/bin/env python3
"""Draw the 26 November 2026 world-news front page (1024x1024 PNG).

One clean newspaper-style page: a navy masthead naming the day,
then six numbered stories, each with a bold headline and a one-line
summary. Only the Python standard library and Pillow are used, and
all text is drawn with DejaVu fonts so nothing is ever garbled.

Run:  python3 tools/make_image.py
Writes: entry.png next to the repository root.
"""

import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(HERE)
OUT_PATH = os.path.join(REPO_ROOT, "entry.png")

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
REGULAR = os.path.join(FONT_DIR, "DejaVuSans.ttf")

WIDTH = 1024
HEIGHT = 1024

NAVY = (15, 42, 68)
RED = (192, 57, 43)
GOLD = (232, 184, 75)
INK = (17, 17, 17)
GREY = (68, 68, 68)
LIGHT_GREY = (120, 128, 136)
ROW_ALT = (242, 245, 247)
RULE = (216, 222, 227)
WHITE = (255, 255, 255)

# (accent colour, headline, summary) for each of the six stories.
STORIES = [
    (
        (192, 57, 43),
        "Microsoft outage enters day 2",
        "Hospitals, schools and courts hit in 70+ countries.",
    ),
    (
        (31, 97, 141),
        "Record migrant arrivals in Canary Islands",
        "More than 2,100 people arrive in a single day.",
    ),
    (
        (185, 119, 14),
        "Cairo fuel tanker blast kills 31",
        "Explosion in the Egyptian capital leaves dozens hurt.",
    ),
    (
        (108, 52, 131),
        "Russian missiles hit Kyiv shopping centre",
        "Seven people wounded in strike on the capital.",
    ),
    (
        (17, 120, 100),
        "US proposes tariffs on 14 economies",
        "New duties unveiled; China tariffs capped at 20%.",
    ),
    (
        (126, 81, 9),
        "Macy's parade postponed by storm",
        "First delay in 100 years as storm hits US East Coast.",
    ),
]


def load_font(path, size):
    return ImageFont.truetype(path, size)


def wrap_text(draw, text, font, max_width, max_lines):
    """Split text into at most max_lines lines that fit max_width."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while draw.textlength(last + "...", font=font) > max_width and last:
            last = last[:-1].rstrip()
        lines[-1] = last + "..."
    return lines


def draw_masthead(draw):
    draw.rectangle([0, 0, WIDTH, 150], fill=NAVY)
    title_font = load_font(BOLD, 76)
    date_font = load_font(BOLD, 30)
    title = "WORLD NEWS"
    title_w = draw.textlength(title, font=title_font)
    draw.text(((WIDTH - title_w) / 2, 22), title, font=title_font, fill=WHITE)
    date = "THURSDAY, 26 NOVEMBER 2026"
    date_w = draw.textlength(date, font=date_font)
    draw.text(((WIDTH - date_w) / 2, 104), date, font=date_font, fill=GOLD)
    draw.rectangle([0, 150, WIDTH, 156], fill=RED)


def draw_stories(draw):
    headline_font = load_font(BOLD, 32)
    summary_font = load_font(REGULAR, 23)
    number_font = load_font(BOLD, 26)
    top = 156
    bottom = HEIGHT - 38
    row_h = (bottom - top) // len(STORIES)
    text_x = 116
    text_w = WIDTH - 40 - text_x
    for index, (accent, headline, summary) in enumerate(STORIES):
        y0 = top + index * row_h
        y1 = y0 + row_h
        if index % 2 == 1:
            draw.rectangle([0, y0, WIDTH, y1], fill=ROW_ALT)
        # Number circle on the left.
        cx0, cy0 = 40, y0 + (row_h - 54) // 2
        draw.ellipse([cx0, cy0, cx0 + 54, cy0 + 54], fill=accent)
        number = str(index + 1)
        num_w = draw.textlength(number, font=number_font)
        num_h = number_font.size
        draw.text(
            (cx0 + (54 - num_w) / 2, cy0 + (54 - num_h) / 2 - 2),
            number,
            font=number_font,
            fill=WHITE,
        )
        head_lines = wrap_text(draw, headline, headline_font, text_w, 2)
        sum_lines = wrap_text(draw, summary, summary_font, text_w, 2)
        block_h = len(head_lines) * 38 + 6 + len(sum_lines) * 29
        y = y0 + (row_h - block_h) // 2
        for line in head_lines:
            draw.text((text_x, y), line, font=headline_font, fill=INK)
            y += 38
        y += 6
        for line in sum_lines:
            draw.text((text_x, y), line, font=summary_font, fill=GREY)
            y += 29
        if index < len(STORIES) - 1:
            draw.line([40, y1, WIDTH - 40, y1], fill=RULE, width=1)


def draw_footer(draw):
    footer_font = load_font(REGULAR, 20)
    footer = "Six stories from around the world  •  26 November 2026"
    footer_w = draw.textlength(footer, font=footer_font)
    draw.text(
        ((WIDTH - footer_w) / 2, HEIGHT - 32),
        footer,
        font=footer_font,
        fill=LIGHT_GREY,
    )


def main():
    image = Image.new("RGB", (WIDTH, HEIGHT), WHITE)
    draw = ImageDraw.Draw(image)
    draw_masthead(draw)
    draw_stories(draw)
    draw_footer(draw)
    image.save(OUT_PATH, format="PNG")
    size = os.path.getsize(OUT_PATH)
    print(f"wrote {OUT_PATH} ({size} bytes, {WIDTH}x{HEIGHT})")


if __name__ == "__main__":
    main()
