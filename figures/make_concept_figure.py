#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Erik Schultes
# SPDX-License-Identifier: Apache-2.0
#
# AUTHOR: Erik Schultes (ORCID: 0000-0001-8888-635X)
# SESSION: Making MAC FAIR/White paper - FAIR AI ecosystems
# DATE: 2026-12-23
# REPOSITORY: https://github.com/easchultes/fair-virtuous-cycle-model
# CREATED_AT: P/R005 (standalone script at P/R008)
# DESCRIPTION: Draws the conceptual figure of the white paper (Figure 1): three loops and two ladders. Schematic only,
#   nothing is computed. Links and signs follow docs/virtuous_cycle_traceability_v0_1.json (TR04-TR06, TR11-TR14).
# FAIA: AAC; activity: Co-Creation; system: Anthropic Claude Opus 5.6
# USAGE: python figures/make_concept_figure.py     (a few seconds; Liberation Sans if installed, else DejaVu Sans)
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

OUT = pathlib.Path(__file__).resolve().parent / "wp_fig1_loops_ladders.png"
plt.rcParams.update({"font.family": ["Liberation Sans", "DejaVu Sans"], "savefig.dpi": 400, "savefig.bbox": "tight"})
SLOP, VER, COST, INK = "#8A5A1C", "#2F5D8A", "#555555", "#1A1A1A"
TSLOP, TVER, TGREY = "#F1E8D6", "#DCE6F1", "#EEEEEE"
W, M, H = 7.0, 0.03, 6.35                            # width, margin and height in inches


def panel(fig, y0, h):
    ax = fig.add_axes([0, y0 / H, 1, h / H]); ax.set_xlim(-M, W + M); ax.set_ylim(0, h); ax.axis("off")
    return ax


def box(ax, x, y, w, h, fc, ec, lw=1.0):
    ax.add_patch(FancyBboxPatch((x + .05, y + .05), w - .1, h - .1, boxstyle="round,pad=0.05,rounding_size=0.07",
                                fc=fc, ec=ec, lw=lw, zorder=2))


def arrow(ax, a, b, c, rad=0.0, lw=1.8):
    ax.add_patch(FancyArrowPatch(a, b, connectionstyle=f"arc3,rad={rad}", arrowstyle="-|>", mutation_scale=11,
                                 lw=lw, color=c, shrinkA=0, shrinkB=0, zorder=3))


def text(ax, x, y, s, size=8, c=INK, ha="center", w="normal"):
    ax.text(x, y, s, fontsize=size, color=c, ha=ha, va="center", fontweight=w, zorder=5, linespacing=1.15)


def loops(a):
    text(a, 0, 2.82, "a", 10, w="bold", ha="left")
    text(a, .22, 2.82, "Three self-reinforcing loops act on one quantity", 9, ha="left")
    box(a, 2.5, .3, 2.0, .85, "white", INK, 1.6)
    text(a, 3.5, .93, "Verifiability deficit", 9, w="bold")
    text(a, 3.5, .6, "share of the record that a\nmachine cannot check")
    box(a, 1.05, 1.9, 1.75, .55, TGREY, COST); text(a, 1.925, 2.175, "Cost of stewardship", 9)
    box(a, 4.2, 1.9, 1.75, .55, TGREY, COST); text(a, 5.075, 2.175, "Adoption of\nstewardship", 9)
    box(a, 0.0, .35, 1.4, .75, TSLOP, SLOP); text(a, .7, .725, "Unverifiable\nAI output", 9)
    box(a, 5.6, .35, 1.4, .75, TVER, VER); text(a, 6.3, .725, "Verifiable\nAI output", 9)
    arrow(a, (2.85, 1.17), (2.2, 1.88), COST); text(a, 2.38, 1.5, "raises", 8, COST, ha="right")
    arrow(a, (2.82, 2.175), (4.18, 2.175), COST); text(a, 3.5, 2.29, "lowers", 8, COST)
    arrow(a, (4.8, 1.88), (4.15, 1.17), COST); text(a, 4.62, 1.5, "lowers", 8, COST, ha="left")
    text(a, 3.5, 1.62, "R1", 9, COST, w="bold"); text(a, 3.5, 1.45, "cost loop", 8, COST, w="bold")
    for x0, x1, xm, xl, c, rad, word, loop, name in (
            (2.48, 1.42, 1.95, .7, SLOP, .28, "raises", "R2", "slop loop"),
            (4.52, 5.58, 5.05, 6.3, VER, -.28, "lowers", "R3", "virtuous loop")):
        arrow(a, (x0, .9), (x1, .9), c, rad); text(a, xm, 1.16, word, 8, c)
        arrow(a, (x1, .55), (x0, .55), c, rad); text(a, xm, .28, word, 8, c)
        text(a, xm, .725, loop, 9, c, w="bold"); text(a, xl, .2, name, 8, c, w="bold")


def ladders(b):
    pitch, h0 = .55, .45
    S = ["No rule: reads anything", "Verifiable inputs where possible", "Sources named in outputs",
         "Verifiable inputs only,\nFAIRifying the rest before use"]
    V = ["Nothing about its origin", "Its AI origin, machine-readable", "Its sources, checkable only by hand",
         "Identity, sources, provenance, conditions\nof use, all passing automatic checks",
         "V3 plus a recorded check: verified"]

    def y(i):
        return .05 + i * pitch

    text(b, 0, 3.2, "b", 10, w="bold", ha="left")
    text(b, .22, 3.2, "The rule for AI inputs shapes which loop the output feeds", 9, ha="left")
    text(b, 0, 2.93, "Scenario ladder: rule for AI work", ha="left", w="bold")
    text(b, 3.15, 2.93, "Verifiability ladder: what the output carries", ha="left", w="bold")
    for x, w, names, letter in ((0, 2.45, S, "S"), (3.15, 2.8, V, "V")):
        for i, s in enumerate(names):
            c, t = (VER, TVER) if i >= 3 else (SLOP, TSLOP)
            box(b, x, y(i), w, h0, t, c)
            text(b, x + .2, y(i) + h0 / 2, f"{letter}{i}", 9, c, w="bold")
            text(b, x + .43, y(i) + h0 / 2, s, ha="left")
    for i in range(4):
        arrow(b, (2.47, y(i) + h0 / 2), (3.13, y(i) + h0 / 2), VER if i == 3 else SLOP, lw=2.6 if i == 3 else 1.4)
    arrow(b, (2.47, y(0) + h0 / 2 + .1), (3.13, y(1) + h0 / 2 - .12), SLOP, lw=1.4)
    line = y(3) - (pitch - h0) / 2
    b.plot([0, W], [line, line], ls=(0, (4, 3)), lw=1, color=INK, zorder=1)
    for y0, y1, c, s, d in ((y(3), y(4) + h0, VER, "Verifiable", "lowers the\ndeficit (R3)"),
                            (y(0), y(2) + h0, SLOP, "AI slop", "raises the\ndeficit (R2)")):
        b.plot([6.03, 6.1, 6.1, 6.03], [y0, y0, y1, y1], lw=1.2, color=c)
        text(b, 6.18, (y0 + y1) / 2 + .15, s, 8, c, ha="left", w="bold")
        text(b, 6.18, (y0 + y1) / 2 - .08, d, 8, c, ha="left")


if __name__ == "__main__":
    fig = plt.figure(figsize=(W - .18, H))
    loops(panel(fig, 3.42, 2.93)); ladders(panel(fig, 0, 3.3))
    fig.savefig(OUT); plt.close(fig); print("wrote", OUT.name)
