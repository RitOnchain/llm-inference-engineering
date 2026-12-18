#!/usr/bin/env python3
"""Redraw the banner (light and dark) and the social preview.

The title is drawn as tokens being generated, the way a model writes an answer.

    pip install cairocffi
    python scripts/banner.py
"""
import math
import pathlib
import sys

import cairocffi as cairo

ROOT = pathlib.Path(__file__).resolve().parent.parent
CLAY = (0.851, 0.467, 0.341)
THEMES = {  # background, chip fill, chip edge, ink, grey
    "light": ((0.961, 0.953, 0.925), (1, 1, 1), (0.80, 0.79, 0.76), (0.122, 0.118, 0.114), (0.47, 0.46, 0.44)),
    "dark": ((0.098, 0.098, 0.094), (0.15, 0.148, 0.143), (0.26, 0.255, 0.245), (0.961, 0.953, 0.925), (0.62, 0.61, 0.58)),
}


def text(c, s, x, y, size, col, bold=True, family="Inter", align="l"):
    c.select_font_face(family, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
    w = c.text_extents(s)[4]; c.move_to(x - (w / 2 if align == "c" else 0), y); c.set_source_rgb(*col); c.show_text(s)
    return w


def rrect(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()


def draw(path, theme, W=1600, H=600, transparent=True, trim=(0, 0)):
    bg, fill, edge, ink, grey = THEMES[theme]; k = W / 1600
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32 if transparent else cairo.FORMAT_RGB24, W, H - trim[0] - trim[1]); c = cairo.Context(s); c.translate(0, -trim[0])
    if not transparent:                                                 # README banners float on the page; the social preview keeps a background
        c.set_source_rgb(*bg); c.paint()
    top = (H - 600 * k) / 2
    words = ["LLM", "Inference", "Engineering"]; size, pad, gap, ch, cur = 84 * k, 30 * k, 22 * k, 136 * k, 26 * k
    c.select_font_face("Inter Display", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    ws = [c.text_extents(w)[4] + 2 * pad for w in words]
    x = W / 2 - (sum(ws) + gap * len(ws) + cur) / 2; y = top + 190 * k
    for i, (wd, bw) in enumerate(zip(words, ws)):
        c.set_source_rgb(*(CLAY if i == 0 else fill)); rrect(c, x, y, bw, ch, 22 * k); c.fill_preserve()
        c.set_source_rgb(*(CLAY if i == 0 else edge)); c.set_line_width(3 * k); c.stroke()
        text(c, wd, x + pad, y + 100 * k, size, (1, 1, 1) if i == 0 else ink, True, "Inter Display"); x += bw + gap
    c.set_source_rgb(*CLAY); c.rectangle(x, y + 22 * k, cur, ch - 44 * k); c.fill()      # the cursor
    parts = [("0", ink), ("  →  ", CLAY), ("Frontier scale", ink), ("  ·  the entire playbook", grey)]
    c.select_font_face("Inter Display", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(52 * k)
    x = W / 2 - sum(c.text_extents(t)[4] for t, _ in parts) / 2
    for t, col in parts:
        x += text(c, t, x, top + 450 * k, 52 * k, col, True, "Inter Display")
    s.write_to_png(str(path))


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "assets"
    out.mkdir(exist_ok=True)
    draw(out / "llm-banner-light.png", "light", trim=(94, 70))
    draw(out / "llm-banner-dark.png", "dark", trim=(94, 70))
    draw(out / "social-preview.png", "dark", 1280, 640, transparent=False)
    print("wrote the banners and the social preview")
