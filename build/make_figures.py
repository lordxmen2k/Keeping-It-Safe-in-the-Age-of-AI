#!/usr/bin/env python3
"""
Figures for "The Quantum Deadline".

Fifteen figures. Every number in them is taken from a document the book
cites: the FIPS standards, NIST IR 8547, the Anthropic papers and their
repository README, the Cryptography Incident Review Group's assessment,
Stephen Weis's factorisation write-up, the four censuses, and Gupta and
Mittal's exposure model.

Output: vector PDF into ../figures/ at the book's text width.
"""
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

HERE = pathlib.Path(__file__).resolve().parent
FIG = HERE.parent / "figures"
FIG.mkdir(parents=True, exist_ok=True)

BG = "#0C1016"
PANEL = "#151D27"
EDGE = "#27333F"
ACCENT = "#8FD6C0"
ACCENTDIM = "#4C7D70"
AMBER = "#E0A458"
TXT = "#E6EBEF"
TXTDIM = "#8B9BA7"

plt.rcParams.update({
    "figure.facecolor": BG,
    "axes.facecolor": BG,
    "savefig.facecolor": BG,
    "text.color": TXT,
    "axes.labelcolor": TXTDIM,
    "xtick.color": TXTDIM,
    "ytick.color": TXTDIM,
    "axes.edgecolor": EDGE,
    "grid.color": EDGE,
    "font.family": "DejaVu Sans",
    "font.size": 7.4,
    "axes.titlesize": 8.4,
    "axes.titleweight": "bold",
    "axes.titlecolor": TXT,
    "figure.dpi": 200,
    "pdf.fonttype": 42,
    "legend.frameon": False,
    "figure.subplot.bottom": 0.17,
    "figure.subplot.left": 0.15,
    "figure.subplot.top": 0.93,
    "figure.subplot.right": 0.97,
})

W = 4.6


def ground(fig):
    """Paint the page edge to edge.

    The PDF backend rounds the page height, and the figure's own
    background patch does not quite reach the rounded edge, which leaves
    a white hairline along the bottom of every plate.
    """
    fig.add_artist(Rectangle((-0.05, -0.05), 1.10, 1.10,
                             transform=fig.transFigure, facecolor=BG,
                             edgecolor="none", zorder=-10))


def save(fig, name):
    fig.savefig(FIG / (name + ".pdf"))
    plt.close(fig)
    print("wrote", name)


def canvas(w=W, h=2.4):
    fig, ax = plt.subplots(figsize=(w, h))
    ground(fig)
    ax.set_position([0, 0, 1, 1])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    return fig, ax


def box(ax, x, y, w, h, text, fc=PANEL, ec=EDGE, tc=TXT, size=7.0,
        weight="normal", lw=0.8, ha="center"):
    ax.add_patch(Rectangle((x, y), w, h, facecolor=fc, edgecolor=ec,
                           linewidth=lw, zorder=2))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            color=tc, fontsize=size, zorder=3, fontweight=weight)


def note(ax, x, y, text, color=TXTDIM, size=6.4, ha="left", va=None,
         weight="normal"):
    # A note anchored near the foot of the sheet grows upward. Centred, a
    # two-line note at y = 0.03 puts half of it below the canvas, and the
    # save clips it.
    if va is None:
        va = "bottom" if y < 0.12 else "center"
    ax.text(x, y, text, color=color, fontsize=size, ha=ha, va=va,
            fontweight=weight, zorder=5)


def arrow(ax, x1, y1, x2, y2, color=ACCENT, lw=1.0):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                                 mutation_scale=8, color=color,
                                 linewidth=lw, zorder=4,
                                 shrinkA=1, shrinkB=1))


def style(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(True, linewidth=0.5, alpha=0.55)
    ax.set_axisbelow(True)


# ---------------------------------------------------------------------------
def fig_clocks():
    fig, ax = canvas(W, 2.6)
    clocks = [
        ("cryptanalytic", "cost of finding an attack", "moved twice in 2026", AMBER),
        ("deployment", "what is actually running", "barely started", AMBER),
        ("cost", "the exposure window", "0.37 to 0.54", AMBER),
        ("standards", "NIST IR 8547", "2030, 2035", ACCENTDIM),
        ("quantum", "a fault-tolerant machine", "the slowest", ACCENTDIM),
    ]
    y = 0.86
    for name, what, status, col in clocks:
        box(ax, 0.03, y - 0.085, 0.24, 0.17, name, fc=PANEL, ec=col, tc=TXT,
            size=7.2, weight="bold")
        note(ax, 0.30, y + 0.03, what, color=TXT, size=6.8)
        note(ax, 0.30, y - 0.045, status, color=col, size=6.4)
        y -= 0.185
    note(ax, 0.50, 0.035,
         "The binding clocks are the ones an organisation can act on.",
         color=TXTDIM, size=6.4, ha="center")
    save(fig, "fig_clocks")


# ---------------------------------------------------------------------------
def fig_records():
    fig, ax = plt.subplots(figsize=(W, 2.3))
    ground(fig)
    names = ["Gidney and\nEkerå, 2021", "Gidney, 2025", "Webster and\ncolleagues, 2026"]
    vals = [20e6, 1e6, 1e5]
    labels = ["about 20 million", "under 1 million", "under 100,000"]
    assump = ["8 hours", "under a week", "order of magnitude fewer"]
    ax.plot(range(3), vals, marker="o", markersize=7, color=ACCENT, lw=1.6,
            zorder=4)
    for i, (v, lab, a) in enumerate(zip(vals, labels, assump)):
        ax.annotate(lab, (i, v), textcoords="offset points", xytext=(0, 11),
                    ha="center", color=TXT, fontsize=7.0)
        ax.annotate(a, (i, v), textcoords="offset points", xytext=(0, -19),
                    ha="center", color=TXTDIM, fontsize=6.3)
    ax.set_yscale("log")
    ax.set_ylim(3e4, 8e7)
    ax.set_xlim(-0.4, 2.4)
    ax.set_xticks(range(3))
    ax.set_xticklabels(names)
    ax.set_ylabel("physical qubits for RSA-2048")
    style(ax)
    save(fig, "fig_records")


# ---------------------------------------------------------------------------
def fig_logical():
    fig, ax = plt.subplots(figsize=(W, 2.2))
    ground(fig)
    cats = ["exist today\n(a few machines)", "required for\nRSA-2048",
            "required for\nRSA-3072"]
    vals = [48, 1024, 1536]
    bars = ax.bar(range(3), vals, color=[ACCENTDIM, AMBER, AMBER], width=0.55)
    for i, (b, v) in enumerate(zip(bars, vals)):
        ax.text(b.get_x() + b.get_width() / 2, v + 40,
                ("about %d" % v) if v >= 100 else ("%d or fewer" % v),
                ha="center", color=TXT, fontsize=7.2)
    ax.set_yscale("log")
    ax.set_ylim(10, 4000)
    ax.set_xticks(range(3))
    ax.set_xticklabels(cats)
    ax.set_ylabel("error-corrected logical qubits")
    style(ax)
    save(fig, "fig_logical")


# ---------------------------------------------------------------------------
def fig_nist():
    fig, ax = canvas(W, 1.9)
    ax.plot([0.05, 0.95], [0.46, 0.46], color=EDGE, linewidth=1.2)
    marks = [
        (0.07, "13 Aug\n2024", "FIPS 203, 204,\n205 published", ACCENT),
        (0.36, "11 Mar\n2025", "HQC selected", ACCENT),
        (0.60, "31 Dec\n2030", "key establishment;\nclassical deprecated", AMBER),
        (0.78, "31 Dec\n2031", "signatures, most\nsensitive systems", AMBER),
        (0.94, "2035", "classical\ndisallowed", AMBER),
    ]
    for x, when, what, col in marks:
        ax.plot([x], [0.46], marker="o", markersize=4.4, color=col, zorder=3)
        ax.plot([x, x], [0.46, 0.60], color=col, linewidth=0.7, zorder=2)
        note(ax, x, 0.68, when, color=col, size=6.6, ha="center", weight="bold")
        note(ax, x, 0.27, what, color=TXTDIM, size=6.2, ha="center")
    note(ax, 0.50, 0.06,
         "The gap between 2030 and 2035 is the signature problem's window.",
         color=TXTDIM, size=6.3, ha="center")
    save(fig, "fig_nist")


# ---------------------------------------------------------------------------
def fig_rsa_ladder():
    fig, ax = plt.subplots(figsize=(W, 2.45))
    ground(fig)
    pts = [("RSA-768\n'09", 768, ACCENTDIM),
           ("RSA-250\n'20", 829, ACCENTDIM),
           ("RSA-260\nSEP '26", 862, AMBER),
           ("RSA-896\nSEP '26", 896, AMBER),
           ("RSA-270\nNOV '26", 895, AMBER),
           ("RSA-309\nopen", 1024, EDGE),
           ("RSA-617\nopen", 2048, EDGE)]
    n = len(pts)
    for i, (lab, bits, col) in enumerate(pts):
        x = i
        ax.plot(x, 0.5, marker="o", markersize=6, color=col, zorder=4)
        ax.annotate(lab, (x, 0.5), textcoords="offset points",
                    xytext=(0, 13), ha="center", color=col, fontsize=5.4)
        ax.annotate("%d bits" % bits, (x, 0.5), textcoords="offset points",
                    xytext=(0, -34), ha="center", color=TXTDIM, fontsize=5.2)
    ax.plot([0, 4.2], [0.5, 0.5], color=ACCENT, lw=1.2, zorder=2)
    ax.plot([4.2, n - 1], [0.5, 0.5], color=EDGE, lw=1.2, ls="--", zorder=2)
    ax.set_ylim(0.14, 0.85)
    ax.set_xlim(-0.6, n - 0.4)
    ax.set_yticks([])
    ax.set_xticks([])
    ax.annotate("factored", (2.0, 0.29), color=ACCENT, fontsize=6.6,
                ha="center")
    ax.annotate("not factored", (5.6, 0.29), color=TXTDIM, fontsize=6.6,
                ha="center")
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_visible(False)
    style(ax)
    save(fig, "fig_rsa_ladder")


# ---------------------------------------------------------------------------
def fig_galactic():
    fig, ax = plt.subplots(figsize=(W, 2.3))
    ground(fig)
    x = [1, 2, 3, 4, 5, 6, 7]
    old = [10 ** (0.45 * v) for v in x]
    new = [10 ** (0.30 * v) for v in x]
    ax.plot(x, old, color=ACCENTDIM, lw=1.4, label="best previously known")
    ax.plot(x, new, color=AMBER, lw=1.6, label="the new algorithm")
    ax.axvspan(5.6, 7.3, color=AMBER, alpha=0.13)
    ax.annotate("the parameter sets\nthat are deployed", (6.45, 2.0e5),
                color=AMBER, fontsize=6.6, ha="center", va="center")
    ax.annotate("where the new bound\nwould bite, at a rank\nnobody uses",
                (2.6, 1.2e2), color=TXTDIM, fontsize=6.6, ha="center",
                va="center")
    ax.set_yscale("log")
    ax.set_xlabel("size of the instance")
    ax.set_ylabel("cost of the attack")
    ax.set_xticks([])
    ax.legend(loc="upper left", fontsize=6.6)
    style(ax)
    save(fig, "fig_galactic")


# ---------------------------------------------------------------------------
def fig_lean():
    fig, ax = canvas(W, 2.5)
    box(ax, 0.05, 0.78, 0.36, 0.14, "the four papers", fc=PANEL, ec=ACCENT,
        tc=TXT, size=7.2, weight="bold")
    box(ax, 0.05, 0.56, 0.36, 0.14, "PaperDefs\n132 main, 190 intermediate",
        fc=PANEL, ec=EDGE, tc=TXT, size=6.6)
    box(ax, 0.05, 0.34, 0.36, 0.14, "CryptoDefs\nthe quantum word RAM",
        fc=PANEL, ec=EDGE, tc=TXT, size=6.6)
    box(ax, 0.05, 0.12, 0.36, 0.14, "Comparator and lake build", fc=PANEL,
        ec=ACCENTDIM, tc=TXT, size=6.8)
    for y in (0.78, 0.56, 0.34):
        arrow(ax, 0.23, y - 0.0, 0.23, y - 0.08, color=ACCENTDIM, lw=0.9)
    arrow(ax, 0.23, 0.34, 0.23, 0.26, color=ACCENTDIM, lw=0.9)
    box(ax, 0.60, 0.56, 0.34, 0.16, "Challenge/\nthe only admitted gap",
        fc=BG, ec=AMBER, tc=TXT, size=6.8)
    arrow(ax, 0.41, 0.62, 0.60, 0.64, color=AMBER, lw=0.9)
    note(ax, 0.50, 0.03,
         "The machine checks the theorems. It does not check that the model "
         "is a machine anybody will build.", color=TXTDIM, size=6.3,
         ha="center")
    save(fig, "fig_lean")


# ---------------------------------------------------------------------------
def fig_assessment():
    fig, ax = canvas(W, 2.0)
    ax.plot([0.06, 0.94], [0.44, 0.44], color=EDGE, linewidth=1.2)
    marks = [
        (0.10, "16 Nov", "results shared with\nreviewers and the\ngovernment",
         AMBER),
        (0.50, "27 Nov", "a professor writes\nthat something is\ncoming", ACCENTDIM),
        (0.88, "30 Nov", "papers, Lean,\nand the assessment", ACCENT),
    ]
    for x, when, what, col in marks:
        ax.plot([x], [0.44], marker="o", markersize=5.0, color=col, zorder=3)
        ax.plot([x, x], [0.44, 0.58], color=col, linewidth=0.7, zorder=2)
        note(ax, x, 0.66, when, color=col, size=7.0, ha="center", weight="bold")
        note(ax, x, 0.25, what, color=TXTDIM, size=6.2, ha="center")
    note(ax, 0.50, 0.06,
         "Fourteen days between sharing and publication.",
         color=TXTDIM, size=6.4, ha="center")
    save(fig, "fig_assessment")


# ---------------------------------------------------------------------------
def fig_census():
    fig, ax = plt.subplots(figsize=(W, 2.4))
    ground(fig)
    sources = ["container images\n(11,962)", "domains\n(32,011)",
               "SSH servers\n(160M)", "OT devices\n(enterprise)"]
    kex = [0.0, 49.3, 11.8, 0.8]
    cert = [0.0, 0.0, 0.0, 0.0]
    x = range(len(sources))
    w = 0.36
    ax.bar([i - w / 2 for i in x], kex, width=w, color=ACCENTDIM,
           label="post-quantum key establishment")
    ax.bar([i + w / 2 for i in x], cert, width=w, color=AMBER,
           label="post-quantum certificates")
    for i, v in enumerate(kex):
        ax.text(i - w / 2, v + 1.4, ("%.1f%%" % v) if v else "none",
                ha="center", color=TXT, fontsize=6.6)
    for i in range(len(sources)):
        ax.text(i + w / 2, 1.4, "none", ha="center", color=AMBER,
                fontsize=6.6)
    ax.set_xticks(list(x))
    ax.set_xticklabels(sources)
    ax.set_ylabel("per cent")
    ax.set_ylim(0, 60)
    ax.legend(loc="upper right", fontsize=6.5)
    style(ax)
    save(fig, "fig_census")


# ---------------------------------------------------------------------------
def fig_siggap():
    fig, ax = canvas(W, 2.4)
    box(ax, 0.06, 0.62, 0.34, 0.22, "key establishment\nnegotiated per\nconnection",
        fc=PANEL, ec=ACCENT, tc=TXT, size=6.8)
    box(ax, 0.60, 0.62, 0.34, 0.22,
        "the certificate\nbound by the trust store,\nthe clients and the clock",
        fc=PANEL, ec=AMBER, tc=TXT, size=6.8)
    box(ax, 0.06, 0.16, 0.34, 0.18, "49.3 per cent\nhybrid, 2026", fc=BG,
        ec=ACCENT, tc=ACCENT, size=7.2, weight="bold")
    box(ax, 0.60, 0.16, 0.34, 0.18, "0 per cent\npost-quantum, 2026", fc=BG,
        ec=AMBER, tc=AMBER, size=7.2, weight="bold")
    arrow(ax, 0.23, 0.62, 0.23, 0.34, color=ACCENTDIM)
    arrow(ax, 0.77, 0.62, 0.77, 0.34, color=ACCENTDIM)
    note(ax, 0.50, 0.04,
         "The same handshake. Two halves, and only one of them has moved.",
         color=TXTDIM, size=6.4, ha="center")
    save(fig, "fig_siggap")


# ---------------------------------------------------------------------------
def fig_hybrid2():
    fig, ax = canvas(W, 2.1)
    box(ax, 0.05, 0.58, 0.32, 0.22,
        "ML-KEM-768\n32-byte shared secret", fc=PANEL, ec=ACCENT, tc=TXT,
        size=6.9)
    box(ax, 0.05, 0.22, 0.32, 0.22,
        "X25519\n32-byte shared secret", fc=PANEL, ec=ACCENT, tc=TXT, size=6.9)
    box(ax, 0.46, 0.40, 0.20, 0.22, "concat\n64 bytes", fc=BG, ec=AMBER, tc=TXT,
        size=7.0, weight="bold")
    box(ax, 0.74, 0.40, 0.22, 0.22, "HKDF-SHA-256\nsalt: transcript", fc=BG,
        ec=EDGE, tc=TXTDIM, size=6.7)
    arrow(ax, 0.37, 0.69, 0.46, 0.53, color=ACCENTDIM)
    arrow(ax, 0.37, 0.33, 0.46, 0.49, color=ACCENTDIM)
    arrow(ax, 0.66, 0.51, 0.74, 0.51, color=AMBER)
    note(ax, 0.50, 0.05,
         "Both halves are required. A quantum computer breaks both,\n"
         "so the quantum resistance is the lattice half alone.",
         color=TXTDIM, size=6.2, ha="center")
    save(fig, "fig_hybrid2")


# ---------------------------------------------------------------------------
def fig_exposure():
    fig, ax = plt.subplots(figsize=(W, 2.3))
    ground(fig)
    years = [2026, 2028, 2030, 2032]
    ef = [0.37, 0.45, 0.54, 0.62]
    pf = [0.59, 0.67, 0.73, 0.75]
    ax.plot(years, ef, marker="o", markersize=5.5, color=AMBER, lw=1.6,
            label="expected exposed fraction")
    ax.plot(years, pf, marker="s", markersize=5.0, color=ACCENT, lw=1.4,
            ls="--", label="probability of any exposure")
    for x, y in zip(years, ef):
        ax.annotate("%.2f" % y, (x, y), textcoords="offset points",
                    xytext=(0, 9), ha="center", color=AMBER, fontsize=6.8)
    ax.set_ylim(0, 0.85)
    ax.set_xlim(2024.5, 2033)
    ax.set_xticks(years)
    ax.set_xlabel("migration start year")
    ax.set_ylabel("X = 10 years, Y = 6 years")
    ax.legend(loc="lower right", fontsize=6.6)
    style(ax)
    save(fig, "fig_exposure")


# ---------------------------------------------------------------------------
def fig_plan():
    fig, ax = canvas(W, 2.7)
    steps = [
        ("inventory", "with five fields"),
        ("sort by lifetime", "the exposure model needs it"),
        ("move the perimeter", "the wrapper is exposed"),
        ("move the private PKI", "composites are allowed"),
        ("decide for the long tail", "re-encrypt, keep, or accept"),
        ("require agility", "in writing, before the purchase"),
    ]
    y = 0.88
    for i, (name, why) in enumerate(steps):
        box(ax, 0.04, y - 0.085, 0.30, 0.17, name, fc=PANEL, ec=ACCENT,
            tc=TXT, size=7.0, weight="bold")
        note(ax, 0.37, y, why, color=TXTDIM, size=6.4)
        if i < len(steps) - 1:
            arrow(ax, 0.19, y - 0.085, 0.19, y - 0.115, color=ACCENTDIM, lw=0.8)
        y -= 0.135
    note(ax, 0.50, 0.03,
         "The first two cost nothing but attention. The last has a decade "
         "of lead time.", color=TXTDIM, size=6.3, ha="center")
    save(fig, "fig_plan")


# ---------------------------------------------------------------------------
def fig_agility():
    fig, ax = canvas(W, 2.5)
    layers = [
        ("the protocol", "a negotiated list", "a configuration push", ACCENT),
        ("the trust anchor", "two signatures, one policy", "a renewal cycle",
         ACCENT),
        ("the application", "the algorithm is compiled in",
         "a release, to everything", AMBER),
    ]
    y = 0.84
    for name, what, cost, col in layers:
        box(ax, 0.04, y - 0.10, 0.30, 0.20, name, fc=PANEL, ec=col, tc=TXT,
            size=7.2, weight="bold")
        note(ax, 0.38, y + 0.035, what, color=TXT, size=6.7)
        note(ax, 0.38, y - 0.045, "changes in: " + cost, color=col, size=6.4)
        y -= 0.245
    note(ax, 0.50, 0.05,
         "The third row is where most estates are, and it is the row nobody "
         "measures.", color=TXTDIM, size=6.3, ha="center")
    save(fig, "fig_agility")


# ---------------------------------------------------------------------------
def fig_deadline2():
    fig, ax = canvas(W, 2.6)
    bands = [
        ("short-lived data", 2027, 2031, ACCENTDIM, 0.46),
        ("medium-lived data", 2027, 2033, AMBER, 0.30),
        ("long-lived data", 2027, 2036, AMBER, 0.14),
    ]
    for name, x0, x1, col, yy in bands:
        ax.add_patch(Rectangle((x0, yy), x1 - x0, 0.10, facecolor=col,
                               alpha=0.32, edgecolor=col, linewidth=0.9,
                               zorder=3))
        note(ax, x0 + 0.30, yy + 0.05, name, color=TXT, size=6.6)
    ax.plot([2027, 2027], [0.22, 0.56], color=ACCENT, lw=1.3, zorder=4)
    note(ax, 2027, 0.60, "migration starts", color=ACCENT, size=6.6,
         ha="center", weight="bold")
    ax.plot([2035, 2035], [0.22, 0.56], color=AMBER, lw=1.3, ls="--", zorder=4)
    note(ax, 2035, 0.60, "the quantum clock", color=AMBER, size=6.6,
         ha="center", weight="bold")
    note(ax, 2031.6, 0.055,
         "the shaded span is the exposed part of each window",
         color=TXTDIM, size=6.2, ha="center")
    ax.set_xlim(2025.9, 2037.1)
    ax.set_ylim(0.02, 0.72)
    ax.axis("off")
    save(fig, "fig_deadline2")


# ---------------------------------------------------------------------------
def main():
    for fn in (fig_clocks, fig_records, fig_logical, fig_nist, fig_rsa_ladder,
               fig_galactic, fig_lean, fig_assessment, fig_census, fig_siggap,
               fig_hybrid2, fig_exposure, fig_plan, fig_agility, fig_deadline2):
        fn()


if __name__ == "__main__":
    main()
