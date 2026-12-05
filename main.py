#!/usr/bin/env python3
"""Front Page: Saturday 5 December 2026.

A deterministic, standard-library-only program that draws one 1024x1024
PNG front page summing up the world's news of Saturday 5 December 2026
and writes it to $MAKEFUN_OUTPUT_DIR/entry.png (default /output).

No network, no clock, no randomness, no arguments: the same input always
produces the same bytes. The program self-checks its output against the
EXPECTED_SHA256 constant below and prints an OK line on success.
"""

import hashlib
import os
import struct
import zlib

WIDTH = 1024
HEIGHT = 1024

EXPECTED_SHA256 = "1598a9b949a63bce957d83fcdf814166518ff0a67d6a8b9f17354d2793be16c8"

# ---------------------------------------------------------------- palette
PAPER = (247, 243, 234)
INK = (26, 26, 26)
NAVY = (20, 38, 77)
NAVY_DARK = (12, 24, 52)
GOLD = (201, 162, 39)
RED = (163, 22, 33)
WHITE = (255, 255, 255)
PANEL = (255, 255, 255)
PANEL_LINE = (26, 26, 26)
GREY = (90, 88, 82)
LIGHT_BLUE = (174, 205, 226)
LIGHT_RED = (232, 178, 178)
LIGHT_GOLD = (240, 220, 150)
LIGHT_GREEN = (178, 214, 178)
SKY = (135, 190, 220)

# ------------------------------------------------------------- bitmap font
# 5x7 glyphs, '#' = ink, '.' = empty. Uppercase, lowercase, digits, marks.
FONT = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "a": ("00000", "00000", "01110", "00001", "01111", "10001", "01111"),
    "b": ("10000", "10000", "10110", "11001", "10001", "10001", "11110"),
    "c": ("00000", "00000", "01110", "10000", "10000", "10001", "01110"),
    "d": ("00001", "00001", "01101", "10011", "10001", "10001", "01111"),
    "e": ("00000", "00000", "01110", "10001", "11111", "10000", "01110"),
    "f": ("00110", "01001", "01000", "11110", "01000", "01000", "01000"),
    "g": ("00000", "01111", "10001", "10001", "01111", "00001", "01110"),
    "h": ("10000", "10000", "10110", "11001", "10001", "10001", "10001"),
    "i": ("00100", "00000", "01100", "00100", "00100", "00100", "01110"),
    "j": ("00010", "00000", "00110", "00010", "00010", "00010", "10010"),
    "k": ("10000", "10000", "10010", "10100", "11000", "10100", "10010"),
    "l": ("01100", "00100", "00100", "00100", "00100", "00100", "01110"),
    "m": ("00000", "00000", "11010", "10101", "10101", "10101", "10101"),
    "n": ("00000", "00000", "10110", "11001", "10001", "10001", "10001"),
    "o": ("00000", "00000", "01110", "10001", "10001", "10001", "01110"),
    "p": ("00000", "00000", "11110", "10001", "11110", "10000", "10000"),
    "q": ("00000", "00000", "01101", "10011", "01111", "00001", "00001"),
    "r": ("00000", "00000", "10110", "11001", "10000", "10000", "10000"),
    "s": ("00000", "00000", "01111", "10000", "01110", "00001", "11110"),
    "t": ("01000", "01000", "11110", "01000", "01000", "01001", "00110"),
    "u": ("00000", "00000", "10001", "10001", "10001", "10011", "01101"),
    "v": ("00000", "00000", "10001", "10001", "10001", "01010", "00100"),
    "w": ("00000", "00000", "10001", "10101", "10101", "10101", "01010"),
    "x": ("00000", "00000", "10001", "01010", "00100", "01010", "10001"),
    "y": ("00000", "00000", "10001", "10001", "01111", "00001", "01110"),
    "z": ("00000", "00000", "11111", "00010", "00100", "01000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    ":": ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    ";": ("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    "?": ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    '"': ("01010", "01010", "00000", "00000", "00000", "00000", "00000"),
    "-": ("00000", "00000", "00000", "11111", "00000", "00000", "00000"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    "%": ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    "+": ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    "=": ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    "*": ("00000", "10101", "01110", "10101", "00000", "00000", "00000"),
    "#": ("01010", "01010", "11111", "01010", "11111", "01010", "01010"),
    "$": ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
    "@": ("01110", "10001", "10111", "10101", "10110", "10000", "01110"),
    "[": ("01110", "01000", "01000", "01000", "01000", "01000", "01110"),
    "]": ("01110", "00010", "00010", "00010", "00010", "00010", "01110"),
    "_": ("00000", "00000", "00000", "00000", "00000", "00000", "11111"),
    ">": ("10000", "01000", "00100", "00010", "00100", "01000", "10000"),
    "<": ("00001", "00010", "00100", "01000", "00100", "00010", "00001"),
}

CHAR_W = 6  # 5 glyph columns + 1 spacing column, in font units
CHAR_H = 7


class Canvas:
    """An RGB pixel buffer with small drawing helpers."""

    def __init__(self, width, height, bg):
        self.w = width
        self.h = height
        self.px = bytearray(bg * (width * height))

    def set(self, x, y, color):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i], self.px[i + 1], self.px[i + 2] = color

    def rect(self, x, y, w, h, color):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.set(xx, yy, color)

    def hline(self, x, y, w, color, thick=1):
        self.rect(x, y, w, thick, color)

    def vline(self, x, y, h, color, thick=1):
        self.rect(x, y, thick, h, color)

    def line(self, x0, y0, x1, y1, color, thick=1):
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            self.rect(x0 - thick // 2, y0 - thick // 2, thick, thick, color)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def circle(self, cx, cy, r, color):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                if (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r:
                    self.set(xx, yy, color)

    def ring(self, cx, cy, r, color, thick=2):
        for yy in range(cy - r - thick, cy + r + thick + 1):
            for xx in range(cx - r - thick, cx + r + thick + 1):
                d = ((xx - cx) ** 2 + (yy - cy) ** 2) ** 0.5
                if r - thick < d <= r:
                    self.set(xx, yy, color)

    def triangle(self, x0, y0, x1, y1, x2, y2, color):
        # Filled triangle by scanline interpolation.
        pts = sorted([(x0, y0), (x1, y1), (x2, y2)], key=lambda p: p[1])
        (ax, ay), (bx, by), (cx, cy) = pts
        for y in range(ay, cy + 1):
            if y < by:
                t1 = (y - ay) / (by - ay) if by != ay else 0.0
                xa = ax + (bx - ax) * t1
            else:
                t1 = (y - by) / (cy - by) if cy != by else 0.0
                xa = bx + (cx - bx) * t1
            t2 = (y - ay) / (cy - ay) if cy != ay else 0.0
            xb = ax + (cx - ax) * t2
            lo, hi = (int(xa), int(xb)) if xa <= xb else (int(xb), int(xa))
            for x in range(lo, hi + 1):
                self.set(x, y, color)


def text_width(text, scale):
    return len(text) * CHAR_W * scale - scale


def draw_text(cv, x, y, text, scale, color):
    for ci, ch in enumerate(text):
        glyph = FONT.get(ch, FONT["?"])
        ox = x + ci * CHAR_W * scale
        for row in range(CHAR_H):
            for col in range(5):
                if glyph[row][col] == "1":
                    cv.rect(ox + col * scale, y + row * scale, scale, scale, color)
    return x + text_width(text, scale)


def draw_text_centered(cv, cx, y, text, scale, color):
    draw_text(cv, cx - text_width(text, scale) // 2, y, text, scale, color)


def wrap_text(text, max_chars):
    lines = []
    for para in text.split("\n"):
        words = para.split(" ")
        cur = ""
        for w in words:
            if not cur:
                cur = w
            elif len(cur) + 1 + len(w) <= max_chars:
                cur += " " + w
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def draw_para(cv, x, y, text, scale, color, max_chars, leading=None):
    if leading is None:
        leading = CHAR_H * scale + 4
    lines = wrap_text(text, max_chars)
    for i, line in enumerate(lines):
        draw_text(cv, x, y + i * leading, line, scale, color)
    return y + len(lines) * leading


# ------------------------------------------------------------ PNG encoding
def png_chunk(kind, data):
    chunk = struct.pack(">I", len(data)) + kind + data
    chunk += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    return chunk


def encode_png(cv):
    raw = bytearray()
    stride = cv.w * 3
    for y in range(cv.h):
        raw.append(0)  # filter: none
        raw += cv.px[y * stride:(y + 1) * stride]
    ihdr = struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0)
    out = b"\x89PNG\r\n\x1a\n"
    out += png_chunk(b"IHDR", ihdr)
    out += png_chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    out += png_chunk(b"IEND", b"")
    return out


# ------------------------------------------------------------------- layout
MARGIN = 24
CONTENT_W = WIDTH - 2 * MARGIN  # 976


def panel(cv, x, y, w, h):
    cv.rect(x, y, w, h, PANEL)
    cv.rect(x, y, w, 3, INK)
    cv.rect(x, y + h - 2, w, 2, INK)
    cv.rect(x, y, 2, h, INK)
    cv.rect(x + w - 2, y, 2, h, INK)


def kicker(cv, x, y, text, color=RED):
    draw_text(cv, x, y, text, 2, color)
    return y + 18


def draw_ballot_drum(cv, x, y, s):
    """A voting drum with a marble dropping in: the Gambia's ballot box."""
    # Drum body
    cv.rect(x, y + 30 * s, 70 * s, 62 * s, LIGHT_BLUE)
    cv.rect(x, y + 30 * s, 70 * s, 62 * s, NAVY)  # outline pass below
    cv.rect(x + 3 * s, y + 33 * s, 64 * s, 56 * s, LIGHT_BLUE)
    # Drum rim / lid
    cv.rect(x - 4 * s, y + 24 * s, 78 * s, 10 * s, NAVY)
    cv.rect(x - 4 * s, y + 24 * s, 78 * s, 3 * s, GOLD)
    # Slot on the lid
    cv.rect(x + 22 * s, y + 27 * s, 26 * s, 4 * s, PAPER)
    # Candidate colours painted on the drum
    cv.rect(x + 8 * s, y + 44 * s, 14 * s, 34 * s, RED)
    cv.rect(x + 28 * s, y + 44 * s, 14 * s, 34 * s, LIGHT_GREEN)
    cv.rect(x + 48 * s, y + 44 * s, 14 * s, 34 * s, GOLD)
    # Marble falling into the slot, with a bell ring
    cv.circle(x + 35 * s, y + 12 * s, 7 * s, RED)
    cv.circle(x + 35 * s, y + 10 * s, 2 * s, WHITE)
    cv.ring(x + 35 * s, y + 12 * s, 12 * s, GOLD, 2 * s)
    cv.ring(x + 35 * s, y + 12 * s, 17 * s, GOLD, 1 * s)
    # Base
    cv.rect(x - 6 * s, y + 92 * s, 82 * s, 6 * s, NAVY)


def draw_plane(cv, x, y, s):
    """A small propeller plane over a skyline, leaflets falling."""
    # Sky
    cv.rect(x, y, 150 * s, 90 * s, SKY)
    # Buildings
    cv.rect(x + 6 * s, y + 58 * s, 22 * s, 32 * s, NAVY)
    cv.rect(x + 34 * s, y + 48 * s, 20 * s, 42 * s, NAVY_DARK)
    cv.rect(x + 60 * s, y + 62 * s, 26 * s, 28 * s, NAVY)
    cv.rect(x + 92 * s, y + 52 * s, 20 * s, 38 * s, NAVY_DARK)
    cv.rect(x + 118 * s, y + 64 * s, 26 * s, 26 * s, NAVY)
    # Windows
    for bx in (10, 38, 64, 96, 122):
        for by in (62, 72):
            cv.rect(x + bx * s, y + by * s, 4 * s, 4 * s, GOLD)
    # Plane fuselage and wings
    cv.rect(x + 46 * s, y + 16 * s, 62 * s, 10 * s, WHITE)
    cv.rect(x + 46 * s, y + 16 * s, 62 * s, 3 * s, RED)
    cv.triangle(x + 108 * s, y + 16 * s, x + 126 * s, y + 21 * s,
                x + 108 * s, y + 26 * s, WHITE)
    cv.rect(x + 66 * s, y + 8 * s, 8 * s, 22 * s, WHITE)
    cv.rect(x + 88 * s, y + 26 * s, 6 * s, 12 * s, WHITE)
    cv.vline(x + 44 * s, y + 8 * s, 26 * s, INK, 3 * s)
    # Leaflets fluttering down
    for lx, ly in ((58, 34), (72, 44), (88, 38), (102, 50), (118, 42)):
        cv.rect(x + lx * s, y + ly * s, 8 * s, 11 * s, WHITE)
        cv.rect(x + lx * s, y + ly * s, 8 * s, 2 * s, RED)


def draw_scales(cv, x, y, s):
    """Scales of justice: the court that cleared the execution."""
    # Post and beam
    cv.rect(x + 58 * s, y + 6 * s, 6 * s, 66 * s, NAVY)
    cv.rect(x + 14 * s, y + 10 * s, 94 * s, 5 * s, NAVY)
    cv.rect(x + 46 * s, y + 72 * s, 30 * s, 6 * s, NAVY)
    cv.rect(x + 38 * s, y + 78 * s, 46 * s, 6 * s, NAVY)
    cv.circle(x + 61 * s, y + 8 * s, 5 * s, GOLD)
    # Left pan
    cv.line(x + 24 * s, y + 15 * s, x + 12 * s, y + 40 * s, NAVY, 2 * s)
    cv.line(x + 24 * s, y + 15 * s, x + 36 * s, y + 40 * s, NAVY, 2 * s)
    cv.line(x + 24 * s, y + 15 * s, x + 24 * s, y + 40 * s, NAVY, 2 * s)
    cv.triangle(x + 6 * s, y + 40 * s, x + 42 * s, y + 40 * s,
                x + 24 * s, y + 56 * s, GOLD)
    # Right pan
    cv.line(x + 98 * s, y + 15 * s, x + 86 * s, y + 40 * s, NAVY, 2 * s)
    cv.line(x + 98 * s, y + 15 * s, x + 110 * s, y + 40 * s, NAVY, 2 * s)
    cv.line(x + 98 * s, y + 15 * s, x + 98 * s, y + 40 * s, NAVY, 2 * s)
    cv.triangle(x + 80 * s, y + 40 * s, x + 116 * s, y + 40 * s,
                x + 98 * s, y + 56 * s, GOLD)


def draw_warning(cv, x, y, s):
    """A warning triangle with an exclamation: unrest in Papua."""
    cv.triangle(x + 61 * s, y + 4 * s, x + 6 * s, y + 84 * s,
                x + 116 * s, y + 84 * s, RED)
    cv.triangle(x + 61 * s, y + 18 * s, x + 20 * s, y + 76 * s,
                x + 102 * s, y + 76 * s, GOLD)
    cv.rect(x + 57 * s, y + 32 * s, 8 * s, 26 * s, INK)
    cv.rect(x + 57 * s, y + 64 * s, 8 * s, 8 * s, INK)


def draw_music_note(cv, x, y, s):
    """A quaver: Billie Holiday, the jazz singer pardoned at last."""
    cv.rect(x + 10 * s, y, 150 * s, 90 * s, LIGHT_GOLD)
    # Staff lines
    for ly in (18, 30, 42, 54, 66):
        cv.hline(x + 14 * s, y + ly * s, 122 * s, INK, 1 * s)
    # Note head + stem + flag
    cv.circle(x + 52 * s, y + 62 * s, 12 * s, NAVY)
    cv.circle(x + 52 * s, y + 62 * s, 5 * s, LIGHT_GOLD)
    cv.rect(x + 62 * s, y + 14 * s, 5 * s, 50 * s, NAVY)
    cv.triangle(x + 67 * s, y + 14 * s, x + 96 * s, y + 26 * s,
                x + 67 * s, y + 34 * s, NAVY)
    # Second smaller note
    cv.circle(x + 108 * s, y + 56 * s, 9 * s, RED)
    cv.rect(x + 115 * s, y + 22 * s, 4 * s, 36 * s, RED)
    cv.triangle(x + 119 * s, y + 22 * s, x + 138 * s, y + 30 * s,
                x + 119 * s, y + 38 * s, RED)


def build():
    cv = Canvas(WIDTH, HEIGHT, PAPER)

    # ---------------------------------------------------------------- masthead
    cv.rect(0, 0, WIDTH, 150, NAVY)
    cv.rect(0, 0, WIDTH, 6, GOLD)
    cv.rect(0, 144, WIDTH, 6, GOLD)
    draw_text_centered(cv, WIDTH // 2, 26, "THE WORLD TODAY", 5, WHITE)
    draw_text_centered(cv, WIDTH // 2, 92, "SATURDAY 5 DECEMBER 2026", 2, GOLD)
    draw_text_centered(cv, WIDTH // 2, 120, "ONE DAY - ONE PAGE - THE WORLD'S NEWS", 1, WHITE)

    # ------------------------------------------------------------- lead story
    lx, ly, lw, lh = MARGIN, 166, CONTENT_W, 286
    panel(cv, lx, ly, lw, lh)
    tx = lx + 20
    ty = ly + 16
    ty = kicker(cv, tx, ty, "LEAD STORY - THE GAMBIA VOTES TODAY")
    draw_text(cv, tx, ty, "GAMBIA VOTES", 4, INK)
    ty += 40
    draw_text(cv, tx, ty, "FOR ITS FUTURE", 4, INK)
    ty += 48
    body = (
        "Gambians vote today in a presidential election. "
        "President Adama Barrow seeks a third term against six "
        "rivals, including Ousainou Darboe and Talib Bensouda. "
        "About 1.15 million people are registered to vote at "
        "1,773 polling stations. Voters drop a marble into a "
        "drum for their candidate - a bell rings as each vote lands."
    )
    draw_para(cv, tx, ty, body, 2, INK, 46)
    draw_ballot_drum(cv, lx + lw - 200, ly + 40, 2)

    # ------------------------------------------------------------ second row
    row_y = 468
    row_h = 204
    col_w = (CONTENT_W - 16) // 2  # 480

    # Cuba
    ax, ay = MARGIN, row_y
    panel(cv, ax, ay, col_w, row_h)
    ty = kicker(cv, ax + 16, ay + 14, "HAVANA - CUBA")
    draw_text(cv, ax + 16, ty, "LEAFLETS RAIN", 3, INK)
    ty += 30
    draw_text(cv, ax + 16, ty, "OVER HAVANA", 3, INK)
    ty += 46
    draw_para(cv, ax + 16, ty,
              "A small plane dropped leaflets over the capital "
              "demanding free elections. Diaz-Canel called it "
              "a flagrant violation of Cuban airspace.",
              2, INK, 34)
    draw_plane(cv, ax + col_w - 176, ay + 14, 1)

    # Fort Hood
    bx = MARGIN + col_w + 16
    panel(cv, bx, ay, col_w, row_h)
    ty = kicker(cv, bx + 16, ay + 14, "WASHINGTON - USA")
    draw_text(cv, bx + 16, ty, "COURT CLEARS", 3, INK)
    ty += 30
    draw_text(cv, bx + 16, ty, "FIRING SQUAD", 3, INK)
    ty += 46
    draw_para(cv, bx + 16, ty,
              "The Supreme Court refused to halt the execution "
              "of Nidal Hasan, set for 1pm today at Fort Hood - "
              "the military's first execution since 1961.",
              2, INK, 34)
    draw_scales(cv, bx + col_w - 150, ay + 14, 1)

    # ------------------------------------------------------------- third row
    row2_y = 688
    # Papua
    panel(cv, ax, row2_y, col_w, row_h)
    ty = kicker(cv, ax + 16, row2_y + 14, "INDONESIA - PAPUA")
    draw_text(cv, ax + 16, ty, "62 KILLED IN", 3, INK)
    ty += 30
    draw_text(cv, ax + 16, ty, "PAPUA UNREST", 3, INK)
    ty += 46
    draw_para(cv, ax + 16, ty,
              "Police say at least 62 people, most of them "
              "civilians, were killed in riots in Indonesia's "
              "Papua region. Dozens more were hurt.",
              2, INK, 34)
    draw_warning(cv, ax + col_w - 150, row2_y + 14, 1)

    # Billie Holiday
    panel(cv, bx, row2_y, col_w, row_h)
    ty = kicker(cv, bx + 16, row2_y + 14, "WASHINGTON - USA")
    draw_text(cv, bx + 16, ty, "HOLIDAY PARDONED", 3, INK)
    ty += 30
    draw_text(cv, bx + 16, ty, "79 YEARS ON", 3, INK)
    ty += 46
    draw_para(cv, bx + 16, ty,
              "President Trump posthumously pardoned jazz "
              "singer Billie Holiday for a 1947 drugs "
              "conviction - one of more than 60 pardons.",
              2, INK, 34)
    draw_music_note(cv, bx + col_w - 176, row2_y + 14, 1)

    # -------------------------------------------------------------- in brief
    by = 908
    panel(cv, MARGIN, by, CONTENT_W, 92)
    draw_text(cv, MARGIN + 16, by + 12, "IN BRIEF", 2, RED)
    briefs = [
        "HONG KONG: Three men get life in prison for the 2023 murder of Abby Choi.",
        "MARKETS: Bitcoin hits a two-year low as AI encryption fears spread.",
        "SPORT: Abu Dhabi Grand Prix practice opens the Formula 1 season finale.",
    ]
    yy = by + 36
    for b in briefs:
        draw_text(cv, MARGIN + 16, yy, b, 1, INK)
        yy += 16
    draw_text(cv, MARGIN + 16, 1006,
              "Sources: Reuters, AP, BBC, Al Jazeera, The Point - 5 Dec 2026",
              1, GREY)

    return encode_png(cv)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    data = build()
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(data)
    digest = hashlib.sha256(data).hexdigest()
    if digest == EXPECTED_SHA256:
        print("OK entry.png sha256=%s size=%d bytes" % (digest, len(data)))
    else:
        print("MISMATCH entry.png sha256=%s size=%d bytes "
              "(expected %s)" % (digest, len(data), EXPECTED_SHA256))
        raise SystemExit(1)


if __name__ == "__main__":
    main()
