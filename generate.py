#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Generates the birdokulo brand kit: master SVGs, PNG exports, favicon.ico and the website's head icons.

The mark is the golden eagle's eye (*birdokulo* – bird's eye): a straw-yellow iris with a dark umber rim and a small
black pupil, cut flat at the top by the straight ridge of the brow – the eagle's stare. Drawn as an instrument, not
as a nature print: the iris is a segmented measuring ring, a reticle runs through the pupil with a scale where it
leaves the eye. 16–48 px: the plain eye, iris solid, no reticle. The wordmark is the name in the system's monospace
font; OPEN: convert it to outlines once it is final (kernoid's brand/generate.py does
that with fontTools), so it needs no font where it is shown. The export (brandkit.py) stays as it is.

Needs rsvg-convert (Homebrew: librsvg). Run from anywhere:
    python3 generate.py
Edit this file, not the exports.
"""
import math
import os

from brandkit import export, svg

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "birdokulo"
TAGLINE = "Free, self-hosted geocoding – official address data and OpenStreetMap, in Rust"

GRANITE = "#15171A"      # near-black, a touch warm – backgrounds
PAPER = "#EEEAE2"        # text, the brow and strokes on dark – 15.0 : 1 on granite
INK = "#1B1D20"          # text and the brow on light – 16.9 : 1 on white
STRAW = "#E8C46A"        # the one accent: the iris – 10.7 : 1 on granite
UMBER = "#5C3A1A"        # the rim of the iris – 6.0 : 1 against straw
PUPIL = "#0B0B0C"        # the pupil – 11.7 : 1 on straw
STRAW_DARK = "#8A6410"   # the accent as text or line on light – 5.4 : 1 on white
STEEL = "#6B747C"        # reticle, rules on dark – 3.8 : 1 on granite
STEEL_LIGHT = "#646C74"  # reticle, rules on light – 5.3 : 1 on white
REED = "#8B929A"         # muted text on dark – 5.7 : 1 on granite
GRID = "#1E2125"         # faint grid on dark
MONO = "ui-monospace, 'SF Mono', Menlo, 'DejaVu Sans Mono', Consolas, monospace"

DARK = dict(face=PAPER, iris=STRAW, rim=UMBER, pupil=PUPIL, light=PAPER, steel=STEEL)
LIGHT = dict(face=INK, iris=STRAW, rim=UMBER, pupil=PUPIL, light=PAPER, steel=STEEL_LIGHT)

# --- mark (drawn in a 100×100 box) -----------------------------------------------------------------------------------

MARK_BOX = "0 0 100 100"
CX, CY, R = 52, 56, 36   # the eye
PX = CX - 3              # the pupil sits a little forward: the eagle looks ahead (to the left)
BROW = (8, 44, 96, 22)   # the cut of the brow ridge: straight, falling toward the beak


def clip(uid, gap=0):
    """Everything of the eye below the brow (`gap` units further down, for the one-colour mark)."""
    x0, y0, x1, y1 = BROW
    y0, y1 = y0 + gap, y1 + gap
    return f'<clipPath id="{uid}"><path d="M{x0},{y0} L{x1},{y1} V110 H-10 V{y0} Z"/></clipPath>'


def brow(color, w):
    """The ridge sits on the cut: a band whose lower edge is the cut, running back past the eye."""
    x0, y0, x1, y1 = BROW
    return f'<path d="M{x0},{y0} L{x1},{y1} L{x1},{y1 - w} L{x0 + w},{y0 - w * 0.75:g} Z" fill="{color}"/>'


def arc(r, a0, a1):
    a0, a1 = math.radians(a0), math.radians(a1)
    return (f"M{CX + r * math.cos(a0):.2f},{CY + r * math.sin(a0):.2f} "
            f"A{r},{r} 0 0 1 {CX + r * math.cos(a1):.2f},{CY + r * math.sin(a1):.2f}")


def mark(p=DARK, uid="m"):
    """The instrument: reticle with scale, segmented iris, rim, pupil with its catchlight, brow."""
    ticks = "".join(f'<line x1="{x}" y1="{CY - 3}" x2="{x}" y2="{CY + 3}" stroke="{p["steel"]}" stroke-width="1.5"/>'
                    for x in (2, 6, 10, 94, 98))
    reticle = (f'<line x1="0" y1="{CY}" x2="100" y2="{CY}" stroke="{p["steel"]}" stroke-width="1.5"/>'
               f'<line x1="{PX}" y1="24" x2="{PX}" y2="100" stroke="{p["steel"]}" stroke-width="1.5"/>' + ticks)
    segments = "".join(f'<path d="{arc(R - 10, a + 2, a + 28)}" fill="none" stroke="{p["iris"]}" stroke-width="12"/>'
                       for a in range(0, 360, 30))
    eye = (segments + f'<circle cx="{CX}" cy="{CY}" r="{R - 20}" fill="none" stroke="{p["iris"]}" stroke-width="4"/>'
           f'<circle cx="{CX}" cy="{CY}" r="{R - 1}" fill="none" stroke="{p["rim"]}" stroke-width="5"/>'
           f'<circle cx="{PX}" cy="{CY}" r="11" fill="{p["pupil"]}"/>'
           f'<rect x="{PX - 8}" y="{CY - 8}" width="4.5" height="4.5" fill="{p["light"]}"/>')
    return clip(uid) + reticle + f'<g clip-path="url(#{uid})">{eye}</g>' + brow(p["face"], 9)


def small_mark(p=DARK, uid="s"):
    """16–48 px: the plain eye – solid iris, heavier rim and brow, no reticle."""
    return (clip(uid) + f'<g clip-path="url(#{uid})"><circle cx="{CX}" cy="{CY}" r="{R + 1}" fill="{p["iris"]}" '
            f'stroke="{p["rim"]}" stroke-width="7"/><circle cx="{PX}" cy="{CY}" r="14" fill="{p["pupil"]}"/></g>'
            + brow(p["face"], 12))


def flat_mark(color, uid="f"):
    """One colour: brow and the solid eye, the pupil cut out – so it works stamped, cut or embroidered."""
    return (clip(uid, 4) + f'<mask id="{uid}p"><rect width="100" height="100" fill="#fff"/>'
            f'<circle cx="{PX}" cy="{CY}" r="13" fill="#000"/></mask>'
            f'<g clip-path="url(#{uid})"><circle cx="{CX}" cy="{CY}" r="{R + 2}" fill="{color}" mask="url(#{uid}p)"/></g>'
            + brow(color, 10))


def placed(body, cx, cy, width, box=100):
    k = width / box
    return f'<g transform="translate({cx} {cy}) scale({k:.4f}) translate({-box / 2} {-box / 2})">{body}</g>'


def icon(rounded=True, small=False):
    r = 160 if rounded else 0
    body = small_mark() if small else mark()
    return svg("0 0 1024 1024", f'<rect width="1024" height="1024" rx="{r}" fill="{GRANITE}"/>'
               + placed(body, 512, 512, 820 if small else 780))


# --- wordmark (system monospace, 80 px; about 0.6 em per character) --------------------------------------------------

SIZE = 80
ADVANCE = SIZE * 0.6


def wordmark_body(p=DARK):
    """The name alone. Returns the body and its width."""
    w = len(NAME) * ADVANCE
    body = (f'<text x="0" y="80" font-family="{MONO}" font-size="{SIZE}" font-weight="700" fill="{p["face"]}" '
            f'textLength="{w:.0f}">{NAME}</text>')
    return body, w


def wordmark(p=DARK):
    body, width = wordmark_body(p)
    return svg(f"-8 10 {width + 16:.0f} 90", body)


def lockup(p=DARK):
    body, width = wordmark_body(p)
    return svg(f"-4 0 {width + 150:.0f} 110", placed(mark(p, "l"), 52, 55, 104)
               + f'<g transform="translate(130 0)">{body}</g>')


def social():
    """1280×640: GitHub social preview, link previews – terminal style."""
    body, _ = wordmark_body(DARK)
    grid = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="640" stroke="{GRID}"/>' for x in range(0, 1281, 64)) + \
           "".join(f'<line x1="0" y1="{y}" x2="1280" y2="{y}" stroke="{GRID}"/>' for y in range(0, 641, 64))
    return svg("0 0 1280 640", f'<rect width="1280" height="640" fill="{GRANITE}"/>{grid}'
               + placed(mark(), 250, 320, 340) +
               f'<text x="480" y="200" font-family="{MONO}" font-size="26" fill="{REED}">$ {NAME} --about</text>'
               f'<g transform="translate(476 220) scale(1.3)">{body}</g>'
               + "".join(f'<text x="480" y="{410 + 36 * i}" font-family="{MONO}" font-size="24" fill="{PAPER}">{line}</text>'
                         for i, line in enumerate(TAGLINE.split(" – ")))
               + f'<text x="480" y="512" font-family="{MONO}" font-size="24" fill="{REED}">// free software · a falkOSS project</text>',
               (1280, 640))


def favicon():
    """The small mark, transparent: the brow in paper on dark tabs, in ink on light ones; the eye is the same on both."""
    style = f'<style>.b{{fill:{PAPER}}}@media (prefers-color-scheme: light){{.b{{fill:{INK}}}}}</style>'
    body = small_mark().replace(f'fill="{PAPER}"/>', 'class="b"/>')
    return svg(MARK_BOX, style + body)


def main():
    kit = {
        "icon": icon(),
        "icon-square": icon(rounded=False),
        "icon-small": icon(small=True),
        "mark-on-dark": svg(MARK_BOX, mark(DARK)),
        "mark-on-light": svg(MARK_BOX, mark(LIGHT)),
        "mark-black": svg(MARK_BOX, flat_mark("#000000")),
        "mark-white": svg(MARK_BOX, flat_mark("#FFFFFF")),
        "wordmark-on-dark": wordmark(DARK),
        "wordmark-on-light": wordmark(LIGHT),
        "lockup-on-dark": lockup(DARK),
        "lockup-on-light": lockup(LIGHT),
        "social": social(),
        "favicon": favicon(),
    }
    export(HERE, NAME, kit, GRANITE)


if __name__ == "__main__":
    main()
