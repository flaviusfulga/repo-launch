#!/usr/bin/env python3
"""Render a 1280x640 GitHub social preview: logo mark, name, tagline and a terminal box.

Example:
  social_preview.py --name skillset --tagline "Only the skills you need." \
    --sub "Profiles · Token cost" --line "$ skillset use web" --line "+Saved ~31,412 tokens" \
    --url github.com/me/skillset --footer "Claude Code · Codex" --out preview.png

Line prefixes: "$ " grey command, "+" green, "!" red, anything else white. Needs Pillow.
"""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 640
BG, PANEL, BORDER = "#0d1117", "#161b22", "#30363d"
WHITE, TEXT, MUTED, GREEN, RED = "#f0f6fc", "#c9d1d9", "#8b949e", "#3fb950", "#f85149"

SANS = ["/usr/share/fonts/opentype/inter/Inter-{w}.otf", "/usr/share/fonts/truetype/dejavu/DejaVuSans{dw}.ttf",
        "C:/Windows/Fonts/segoeui{ww}.ttf", "/System/Library/Fonts/Supplemental/Arial{aw}.ttf"]
MONO = ["/usr/share/fonts/truetype/dejavu/DejaVuSansMono{dw}.ttf", "C:/Windows/Fonts/consola{cw}.ttf",
        "/System/Library/Fonts/Menlo.ttc"]


def font(candidates, size, bold=False):
    names = dict(w="Bold" if bold else "Regular", dw="-Bold" if bold else "", ww="b" if bold else "",
                 aw=" Bold" if bold else "", cw="b" if bold else "")
    for c in candidates:
        path = c.format(**names)
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size)


def render(name, tagline, sub, lines, url, footer, color, out):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    big, tag, small = font(SANS, 92, True), font(SANS, 34), font(SANS, 24)
    mono, monob = font(MONO, 22), font(MONO, 22, True)

    cx, cy = 110, 120  # shield with a check mark
    d.polygon([(cx - 38, cy - 44), (cx + 38, cy - 44), (cx + 38, cy + 4), (cx, cy + 48), (cx - 38, cy + 4)], fill=color)
    d.line([(cx - 18, cy), (cx - 4, cy + 14), (cx + 20, cy - 14)], fill=BG, width=9)
    d.text((175, 62), name, font=big, fill=WHITE)
    d.text((80, 190), tagline, font=tag, fill=TEXT)
    d.text((80, 240), sub, font=small, fill=MUTED)

    x0, y0, x1, y1 = 80, 300, 1200, 585
    d.rounded_rectangle((x0, y0, x1, y1), radius=14, fill=PANEL, outline=BORDER, width=2)
    for i, c in enumerate(["#ff5f56", "#ffbd2e", "#27c93f"]):
        d.ellipse((x0 + 20 + i * 26, y0 + 16, x0 + 34 + i * 26, y0 + 30), fill=c)
    y = y0 + 48
    for line in lines[:7]:
        if line.startswith("$ "):
            fill, f = MUTED, mono
        elif line.startswith("+"):
            line, fill, f = line[1:].lstrip(), GREEN, monob
        elif line.startswith("!"):
            line, fill, f = line[1:].lstrip(), RED, monob
        else:
            fill, f = TEXT, mono
        d.text((x0 + 28, y), line, font=f, fill=fill)
        y += 32
    d.text((80, 602), url, font=small, fill=MUTED)
    if footer:
        d.text((W - 80 - d.textlength(footer, font=small), 602), footer, font=small, fill=MUTED)
    img.save(out)
    return out


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--name", required=True)
    p.add_argument("--tagline", required=True)
    p.add_argument("--sub", default="")
    p.add_argument("--line", action="append", default=[])
    p.add_argument("--url", default="")
    p.add_argument("--footer", default="")
    p.add_argument("--color", default="#2ea043")
    p.add_argument("--out", default="social-preview.png")
    a = p.parse_args(argv)
    print(render(a.name, a.tagline, a.sub, a.line, a.url, a.footer, a.color, a.out))


if __name__ == "__main__":
    main()
