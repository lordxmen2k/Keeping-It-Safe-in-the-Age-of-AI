#!/usr/bin/env python3
"""
Cover plates for "The Quantum Deadline".

Style: ink and line art. Drawn at random from the fixed fourteen-item
house pool; the first draw was cyberpunk neon, which is the cover idiom
of an existing title in this set and does not suit a book about
measurement, so one redraw was taken. Both draws are recorded in
research/cover_draw.json.

The house is a sheet of warm paper with fine ink linework: a dial for the
five clocks, a ruled timeline, a field of census marks, and a drawing
title block. The typography is set in LaTeX over it, in the same ink.

Output: 300 DPI PNG at 6 x 9 inches.
"""
import math
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

HERE = pathlib.Path(__file__).resolve().parent
FIG = HERE.parent / "figures"
FIG.mkdir(parents=True, exist_ok=True)

PAPER = "#0C1016"
INK = "#8FD6C0"
INK2 = "#4C7D70"
ACCENT = "#E0A458"

W_IN, H_IN = 6.0, 9.0
DPI = 300


def sheet():
    fig = plt.figure(figsize=(W_IN, H_IN), dpi=DPI)
    fig.patch.set_facecolor(PAPER)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W_IN)
    ax.set_ylim(0, H_IN)
    ax.axis("off")
    fig.add_artist(Rectangle((-0.05, -0.05), 1.10, 1.10,
                              transform=fig.transFigure, facecolor=PAPER,
                              edgecolor="none", zorder=-10))
    return fig, ax


def rule(ax, x0, y0, x1, y1, w=0.6, c=INK, ls="-"):
    ax.plot([x0, x1], [y0, y1], color=c, linewidth=w, linestyle=ls, zorder=3)


def label(ax, x, y, text, size=5.4, c=INK, ha="left", va="center",
          family="DejaVu Sans Mono", weight="normal", rot=0):
    ax.text(x, y, text, fontsize=size, color=c, ha=ha, va=va,
            family=family, zorder=5, fontweight=weight, rotation=rot)


def front():
    fig, ax = sheet()

    for i in range(1, 24):
        rule(ax, i * 0.25, 0, i * 0.25, H_IN, 0.25, "#1A222C")
    for j in range(1, 36):
        rule(ax, 0, j * 0.25, W_IN, j * 0.25, 0.25, "#1A222C")

    cx, cy, r = 4.20, 8.20, 1.10
    for k in range(5):
        rr = r - k * 0.17
        ax.add_patch(Circle((cx, cy), rr, facecolor="none", edgecolor=INK,
                            linewidth=0.9 if k == 0 else 0.6, zorder=3))
    for k in range(144):
        a = k * math.pi / 72
        r0 = r + 0.03
        r1 = r + (0.20 if k % 12 == 0 else (0.13 if k % 6 == 0 else 0.07))
        rule(ax, cx + r0 * math.cos(a), cy + r0 * math.sin(a),
             cx + r1 * math.cos(a), cy + r1 * math.sin(a),
             0.7 if k % 12 == 0 else 0.45)
    a = math.radians(118)
    rule(ax, cx, cy, cx + (r - 0.08) * math.cos(a), cy + (r - 0.08) * math.sin(a),
         1.1, ACCENT)
    ax.add_patch(Circle((cx, cy), 0.05, facecolor=INK, edgecolor="none",
                        zorder=5))
    for k, txt in enumerate(("CRYPTOANALYTIC", "DEPLOYMENT", "COST",
                             "STANDARDS", "QUANTUM")):
        aa = math.radians(90 + k * 72)
        label(ax, cx + (r + 0.36) * math.cos(aa),
              cy + (r + 0.36) * math.sin(aa), txt, size=4.8, c=INK2,
              ha="center")

    bx, by, bw, bh = 3.05, 0.42, 2.60, 1.12
    ax.add_patch(Rectangle((bx, by), bw, bh, facecolor="none",
                           edgecolor=INK, linewidth=1.0, zorder=4))
    rule(ax, bx, by + bh * 0.66, bx + bw, by + bh * 0.66, 0.6, INK)
    rule(ax, bx, by + bh * 0.33, bx + bw, by + bh * 0.33, 0.6, INK)
    rule(ax, bx + bw * 0.40, by, bx + bw * 0.40, by + bh, 0.6, INK)
    label(ax, bx + 0.07, by + bh * 0.83, "DRAWING", size=4.4, c=INK2)
    label(ax, bx + 0.07, by + bh * 0.50, "SUBJECT", size=4.4, c=INK2)
    label(ax, bx + 0.07, by + bh * 0.17, "SCALE", size=4.4, c=INK2)
    label(ax, bx + bw * 0.40 + 0.07, by + bh * 0.83, "DEADLINE", size=4.9, c=INK)
    label(ax, bx + bw * 0.40 + 0.07, by + bh * 0.50, "FIVE CLOCKS", size=4.9,
          c=INK)
    label(ax, bx + bw * 0.40 + 0.07, by + bh * 0.17, "NTS", size=4.9, c=INK)

    for x, sx in ((0.18, 1), (W_IN - 0.18, -1)):
        for y, sy in ((0.18, 1), (H_IN - 0.18, -1)):
            rule(ax, x, y, x + sx * 0.22, y, 0.6, INK2)
            rule(ax, x, y, x, y + sy * 0.22, 0.6, INK2)

    fig.savefig(FIG / "cover_front_art.png", dpi=DPI, facecolor=PAPER)
    plt.close(fig)
    print("wrote cover_front_art.png")


# ---- drawing title block ----------------------------------------------
    bx, by, bw, bh = 3.05, 0.40, 2.60, 1.06
    ax.add_patch(Rectangle((bx, by), bw, bh, facecolor="none",
                           edgecolor=INK, linewidth=1.0, zorder=4))
    rule(ax, bx, by + bh * 0.66, bx + bw, by + bh * 0.66, 0.6, INK)
    rule(ax, bx, by + bh * 0.33, bx + bw, by + bh * 0.33, 0.6, INK)
    rule(ax, bx + bw * 0.40, by, bx + bw * 0.40, by + bh, 0.6, INK)
    label(ax, bx + 0.07, by + bh * 0.83, "DRAWING", size=4.4, c=INK2)
    label(ax, bx + 0.07, by + bh * 0.50, "SUBJECT", size=4.4, c=INK2)
    label(ax, bx + 0.07, by + bh * 0.17, "SCALE", size=4.4, c=INK2)
    label(ax, bx + bw * 0.40 + 0.07, by + bh * 0.83, "DEADLINE", size=4.9, c=INK)
    label(ax, bx + bw * 0.40 + 0.07, by + bh * 0.50, "FIVE CLOCKS", size=4.9,
          c=INK)
    label(ax, bx + bw * 0.40 + 0.07, by + bh * 0.17, "NTS", size=4.9, c=INK)

    # crop marks
    for x, sx in ((0.18, 1), (W_IN - 0.18, -1)):
        for y, sy in ((0.18, 1), (H_IN - 0.18, -1)):
            rule(ax, x, y, x + sx * 0.22, y, 0.6, INK2)
            rule(ax, x, y, x, y + sy * 0.22, 0.6, INK2)

    fig.savefig(FIG / "cover_front_art.png", dpi=DPI, facecolor=PAPER)
    plt.close(fig)
    print("wrote cover_front_art.png")


def back():
    fig, ax = sheet()
    for i in range(1, 24):
        rule(ax, i * 0.25, 0, i * 0.25, H_IN, 0.25, "#1A222C")
    for j in range(1, 36):
        rule(ax, 0, j * 0.25, W_IN, j * 0.25, 0.25, "#1A222C")

    # ---- the record ladder, in the lower third ---------------------------
    x0, x1 = 1.15, 5.00
    ybase, ytop = 0.80, 3.30
    rule(ax, x0, ybase, x0, ytop, 1.0, INK)
    rule(ax, x0, ybase, x1, ybase, 1.0, INK)
    marks = [(0.95, "RSA-768   2009"), (1.30, "RSA-250   2020"),
             (1.58, "RSA-260   3 SEP 2026"), (1.80, "RSA-896   19 SEP 2026"),
             (1.95, "RSA-270   12 NOV 2026"), (2.55, "RSA-309   UNFACTORED"),
             (3.10, "RSA-617   UNFACTORED")]
    for y, txt in marks:
        rule(ax, x0, y, x0 + 0.42, y, 0.8, INK)
        label(ax, x0 + 0.52, y, txt, size=5.0, c=INK)
    for k in range(1, 11):
        yy = ybase + k * 0.26
        rule(ax, x0, yy, x0 + (0.18 if k % 2 else 0.28), yy, 0.4, INK2)
    ax.plot([x0 + 0.05, x0 + 0.05], [0.80, 1.88], color=ACCENT, linewidth=1.4,
            zorder=4)
    label(ax, x0 + 0.05, 2.14, "THE RECORD", size=5.0, c=ACCENT, ha="center")
    label(ax, 3.0, 3.48, "THE COST OF AN ATTACK, NOT ITS MATHEMATICS",
          size=5.6, c=INK, ha="center", weight="bold")

    for x, sx in ((0.18, 1), (W_IN - 0.18, -1)):
        for y, sy in ((0.18, 1), (H_IN - 0.18, -1)):
            rule(ax, x, y, x + sx * 0.22, y, 0.6, INK2)
            rule(ax, x, y, x, y + sy * 0.22, 0.6, INK2)

    fig.savefig(FIG / "cover_back_art.png", dpi=DPI, facecolor=PAPER)
    plt.close(fig)
    print("wrote cover_back_art.png")


if __name__ == "__main__":
    front()
    back()
