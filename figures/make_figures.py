#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Erik Schultes
# SPDX-License-Identifier: Apache-2.0
#
# AUTHOR: Erik Schultes (ORCID: 0000-0001-8888-635X)
# SESSION: Making MAC FAIR/Article - NSD
# REPOSITORY: https://github.com/easchultes/fair-virtuous-cycle-model
# CREATED_AT: P/R138
# DESCRIPTION: Regenerates every figure in figures/ (nine) from model/virtuous_cycle_model.py, with plain matplotlib.
# FAIA: AI-assisted (Claude Opus 5.5, Anthropic), under the author's direction.
# REQUIREMENTS (tested): python 3.13, numpy==2.5.3, scipy==1.18.1, matplotlib==3.11.2
# USAGE: python figures/make_figures.py [--only 1 2 ...]     (about three minutes for all eight)
#
# Parameters are dimensionless and uncalibrated; the figures show structure, not forecasts.
import argparse
import importlib.util
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import BoundaryNorm, ListedColormap
from matplotlib.patches import Patch
from matplotlib.ticker import FuncFormatter
from scipy.integrate import solve_ivp

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("vcm", HERE.parent / "model" / "virtuous_cycle_model.py")
vcm = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(vcm)

plt.rcParams.update({"font.size": 8, "axes.titlesize": 9, "axes.labelsize": 9, "xtick.labelsize": 7, "ytick.labelsize": 7,
                     "legend.fontsize": 8, "legend.frameon": False, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.titlelocation": "left", "savefig.dpi": 400, "savefig.bbox": "tight"})
COLS = ["#E3D5B8", "#8FAACB", "#2F5D8A"]          # slop only, bistable / barrier, verifiable only / tips
CMAP = ListedColormap(COLS); NORM = BoundaryNorm([-0.5, 0.5, 1.5, 2.5], 3)
LOGFMT = FuncFormatter(lambda v, _: f"{v:g}")


def letter(ax, s, dx=-0.18):
    ax.text(dx, 1.04, s, transform=ax.transAxes, fontsize=10, fontweight="bold", va="bottom")


def regime(p, Ng=801):
    return vcm.regime(p, Ng)


def regime_map(xs, ys, make):
    return np.array([[regime(make(x, y)) for x in xs] for y in ys])


def lowest_stable(p):
    return min(f for f, s in vcm.fixed_points(p, 401) if s)


def save(fig, name):
    fig.savefig(HERE / name); plt.close(fig); print("wrote", name)


def fig1():
    """Core: regime maps over (A, m) and (A, alpha at m = 4)."""
    As = np.linspace(0, 1, 81)
    Rm = regime_map(As, np.logspace(-1, 1, 61), lambda A, m: vcm.P_(A=A, m=m))
    Ra = regime_map(As, np.logspace(-1, 1.3, 61), lambda A, al: vcm.P_(A=A, m=4.0, alpha=al))
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.9))
    for ax, R, yv, yl, t in ((axs[0], Rm, np.logspace(-1, 1, 61), "AI output scale m (× human output)", "Large AI output: slop state survives A = 1"),
                             (axs[1], Ra, np.logspace(-1, 1.3, 61), "AI capability α", "AI capability lowers the A needed")):
        ax.pcolormesh(As, yv, R, cmap=CMAP, norm=NORM, shading="nearest", rasterized=True)
        ax.set_yscale("log"); ax.yaxis.set_major_formatter(LOGFMT); ax.set_xlabel("Agreement A"); ax.set_ylabel(yl); ax.set_title(t)
    fig.legend(handles=[Patch(facecolor=c, edgecolor="#555555", lw=0.5, label=l) for c, l in zip(COLS, ["slop only", "bistable", "verifiable only"])],
               loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.04))
    letter(axs[0], "a", -0.24); letter(axs[1], "b", -0.2); fig.tight_layout(rect=(0, 0.06, 1, 1)); save(fig, "vc_fig1_phase_core.png")


def fig2():
    """Core: bifurcation of equilibria in A at m = 1 and m = 4."""
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.8), sharey=True)
    for ax, m in zip(axs, (1.0, 4.0)):
        rows = [(A, f, s) for A in np.linspace(0, 1, 201) for f, s in vcm.fixed_points(vcm.P_(m=m, A=A), 1201)]
        lo = np.array([(A, f) for A, f, s in rows if s and f < 0.5]); hi = np.array([(A, f) for A, f, s in rows if s and f >= 0.5])
        un = np.array([(A, f) for A, f, s in rows if not s])
        ax.plot(lo[:, 0], lo[:, 1], color="#8C6D2C", lw=1.8, label="stable, slop")
        ax.plot(hi[:, 0], hi[:, 1], color="#2F5D8A", lw=1.8, label="stable, verifiable")
        ax.plot(un[:, 0], un[:, 1], color="#555555", lw=1.2, ls="--", label="threshold f*")
        ax.axhline(0.02, color="#777777", lw=0.8, ls=":")
        ax.set_xlabel("Agreement A"); ax.set_xlim(0, 1); ax.set_ylim(-0.03, 1.03); ax.set_title(f"m = {m:g}")
    axs[0].set_ylabel("Equilibrium verifiable share f"); axs[0].legend(loc="upper left")
    letter(axs[0], "a"); letter(axs[1], "b", -0.08); fig.tight_layout(); save(fig, "vc_fig2_bifurcation.png")


def fig3():
    """Core: time courses at m = 4 from f = 0.02 (solid) and 0.6 (dashed)."""
    fig, ax = plt.subplots(figsize=(3.5, 2.7)); tt = np.linspace(0, 30, 400)
    shade = {0.2: "#B39B6A", 0.6: "#6D8FB8", 0.9: "#1F3F66"}
    for A in (0.2, 0.6, 0.9):
        for f0, ls in ((0.02, "-"), (0.6, "--")):
            p = vcm.P_(m=4.0, A=A); Y, N, _ = vcm.flows(f0, p)
            s = solve_ivp(lambda t, z: list(vcm.rhs(np.array(z), p)), (0, 30), [f0, 1 + Y + N], rtol=1e-8, atol=1e-10, dense_output=True)
            ax.plot(tt, s.sol(tt)[0], color=shade[A], ls=ls, lw=1.5, label=f"A = {A}" if ls == "-" else None)
    ax.set_xlim(0, 30); ax.set_ylim(-0.03, 1.05); ax.set_xlabel("Time (turnover times)"); ax.set_ylabel("Verifiable share f")
    ax.set_title("The start decides the end state"); ax.legend(loc="center right", title="solid: from 0.02\ndashed: from 0.6", title_fontsize=7)
    fig.tight_layout(); save(fig, "vc_fig3_timecourses.png")


def fig4():
    """E7 (output volume = alpha), without and with E1."""
    Af = np.linspace(0, 1, 201); alf = np.logspace(-1, 1.3, 60)
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.9), sharey=True)
    for ax, lam, t in zip(axs, (0.0, 1.0), ("E7: large AI output reopens slop", "E7 with E1: agreement contains it")):
        R = regime_map(Af, alf, lambda A, al: vcm.P_(e7=True, lam=lam, alpha=al, A=A))
        ax.pcolormesh(Af, alf, R, cmap=CMAP, norm=NORM, shading="nearest", rasterized=True)
        ax.set_yscale("log"); ax.yaxis.set_major_formatter(LOGFMT); ax.set_xlabel("Agreement A"); ax.set_title(t)
    axs[0].set_ylabel("AI capability α (= AI output scale m)")
    fig.legend(handles=[Patch(facecolor=c, edgecolor="#555555", lw=0.5, label=l) for c, l in zip(COLS, ["slop only", "bistable", "verifiable only"])],
               loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.04))
    letter(axs[0], "a", -0.22); letter(axs[1], "b", -0.08); fig.tight_layout(rect=(0, 0.06, 1, 1)); save(fig, "vc_fig4_E1_E7.png")


def fig5():
    """E3 policies at alpha = 4: regime over (A, share P under the policy)."""
    Pv = np.linspace(0, 1, 61); Av = np.linspace(0, 1, 61)
    titles = {"S1": "S1: FDO where possible", "S3x": "S3x: strict, no conversion", "S3": "S3: strict with conversion"}
    fig, axs = plt.subplots(1, 3, figsize=(7.2, 2.9), sharey=True)
    for ax, k, L in zip(axs, ("S1", "S3x", "S3"), "abc"):
        R = regime_map(Av, Pv, lambda A, P: vcm.P_(e7=True, lam=1.0, alpha=4.0, A=A, P=P, **vcm.POLICIES[k]))
        ax.pcolormesh(Av, Pv, R, cmap=CMAP, norm=NORM, shading="nearest", rasterized=True)
        ax.set_xlabel("Agreement A"); ax.set_title(titles[k]); letter(ax, L, -0.28 if L == "a" else -0.12)
    axs[0].set_ylabel("Share P of AI work\nunder the policy")
    fig.legend(handles=[Patch(facecolor=c, edgecolor="#555555", lw=0.5, label=l) for c, l in zip(COLS, ["slop only", "bistable", "verifiable only"])],
               loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.01))
    fig.tight_layout(rect=(0, 0.08, 1, 1)); save(fig, "vc_fig5_E3_policies.png")


def fig6():
    """E8: outcome from f = 0.02 over (alpha, K0/v) for three auditability shares, A = 0.2."""
    alg = np.logspace(-1, 1.3, 36); Kg = np.logspace(-1, 1.3, 36)

    def cls(p):
        st = [f for f, s in vcm.fixed_points(p, 401) if s]
        return 2 if min(st) > 0.5 else (1 if max(st) > 0.5 else 0)
    fig, axs = plt.subplots(1, 3, figsize=(7.2, 2.9), sharey=True)
    for ax, Pm, L in zip(axs, (0.2, 0.3, 0.5), "abc"):
        M = np.array([[cls(vcm.P_(e7=True, lam=1.0, e8=True, A=0.2, alpha=al, K0=K0, Pmax=Pm, **vcm.POLICIES["S3"])) for al in alg] for K0 in Kg])
        ax.pcolormesh(alg, Kg, M, cmap=CMAP, norm=NORM, shading="nearest", rasterized=True)
        ax.plot(alg, 1 + alg, ls="--", color="#222222", lw=0.9)
        ax.set_xscale("log"); ax.set_yscale("log"); ax.xaxis.set_major_formatter(LOGFMT); ax.yaxis.set_major_formatter(LOGFMT)
        ax.set_xlabel("AI capability α"); ax.set_title(f"Auditability required: {int(Pm * 100)}%"); letter(ax, L, -0.3 if L == "a" else -0.12)
    axs[0].set_ylabel("Unassisted conversion cost\nrelative to value, K₀/v"); axs[0].text(0.12, 1.35, "K(0) = v", fontsize=7)
    fig.legend(handles=[Patch(facecolor=c, edgecolor="#555555", lw=0.5, label=l) for c, l in
                        zip(COLS, ["slop only", "adoption barrier (high state exists, start stays low)", "tips from today"])],
               loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.01))
    fig.tight_layout(rect=(0, 0.08, 1, 1)); save(fig, "vc_fig6_E8_adoption.png")


def fig7():
    """E6: regulated community, spread to the world, time-limited push."""
    xs = np.linspace(0, 1, 21); ys = np.linspace(0, 0.6, 31)
    A_p = np.array([vcm.run_two(x, 0.0, False) for x in xs]); A_s = np.array([vcm.run_two(x, 0.0, True) for x in xs])
    B_p = [vcm.run_two(0.7, y, False)[1] for y in ys]; B_s = [vcm.run_two(0.7, y, True)[1] for y in ys]
    pe = vcm.P_(e7=True, lam=1.0, alpha=4.0, A=0.2, e8=True, K0=10.0, Pmax=0.3, **vcm.POLICIES["S3"])
    pp = dict(pe); pp["e8"] = False; pp["P"] = 0.3; tt = np.linspace(0, 30, 601)
    fig, axs = plt.subplots(1, 3, figsize=(7.2, 2.6))
    ax = axs[0]
    for col, i in (("#2F5D8A", 0), ("#8C6D2C", 1)):
        ax.plot(xs, A_p[:, i], color=col, lw=1.6); ax.plot(xs, A_s[:, i], color=col, lw=1.6, ls="--")
    ax.text(0.03, 0.80, "R", color="#2F5D8A"); ax.text(0.03, 0.17, "W", color="#7A5E22")
    ax.text(0.40, 0.40, "solid: private\ndashed: shared", fontsize=7, color="#444444")
    ax.set_xlabel("R inputs drawn from W, x"); ax.set_ylabel("Final verifiable share"); ax.set_ylim(-0.03, 1.03); ax.set_title("R holds on its own")
    ax = axs[1]; ax.plot(ys, B_p, color="#8C6D2C", lw=1.6); ax.plot(ys, B_s, color="#8C6D2C", lw=1.6, ls="--")
    ax.set_xlabel("W use drawn from R, y"); ax.set_ylim(-0.03, 1.03); ax.set_title("W tips only if it reads R")
    ax = axs[2]; shade = {0: "#B39B6A", 1.0: "#8FAACB", 1.5: "#4F78A8", 3.0: "#1F3F66"}
    for Tp, c in shade.items():
        s = solve_ivp(lambda t, z: list(vcm.rhs(np.array(z), pp if t < Tp else pe)), (0, 30), [0.02, 1.0],
                      rtol=1e-7, atol=1e-9, max_step=0.25, dense_output=True)
        ax.plot(tt, s.sol(tt)[0], color=c, lw=1.5, label=f"{Tp:g}")
    ax.legend(title="push length", title_fontsize=7, loc="center right"); ax.set_xlabel("Time (turnover times)"); ax.set_ylim(-0.03, 1.03)
    ax.set_title("A short push crosses the barrier")
    for a_, L in zip(axs, "abc"):
        letter(a_, L, -0.25 if L == "a" else -0.15)
    fig.tight_layout(); save(fig, "vc_fig7_E6_communities.png")


def fig8():
    """Sensitivity and ablation of the combined model (least agreement A* that tips)."""
    near, easy = vcm.REFERENCES["near boundary"], vcm.REFERENCES["easier"]
    a0 = vcm.a_star(near)
    params = [("Pmax", 0.1, 0.9, "share needing auditability"), ("alpha", 2 / 10**0.5, 2 * 10**0.5, "AI capability α"),
              ("K50", 2 / 10**0.5, 2 * 10**0.5, "adoption cost scale K₅₀"), ("kappa", 3 / 10**0.5, 3 * 10**0.5, "cost rise with deficit κ"),
              ("K0", 3 / 10**0.5, 3 * 10**0.5, "conversion cost K₀"), ("nu", 0.5 / 10**0.5, 0.5 * 10**0.5, "shared conversion ν"),
              ("theta", 0.25, 0.75, "response midpoint θ"), ("s", 0.1 / 10**0.5, 0.1 * 10**0.5, "retrospective rate s"),
              ("w", 0.1 / 10**0.5, 0.1 * 10**0.5, "user spread w"), ("mu", 0.05 / 10**0.5, 0.05 * 10**0.5, "withdrawal rate μ"),
              ("lam", 0.5, 1.0, "agreement on slop λ"), ("nH", 2.0, 8.0, "response steepness n")]
    abl = [("full combined", {}), ("without E1", dict(lam=0.0)), ("without E7", dict(e7=False, m=1.0)),
           ("E8 off (share fixed)", dict(e8=False, P=0.3)), ("without E3/E8", dict(e8=False, P=0.0)), ("without R1 closure", dict(kappa=0.0)),
           ("without retrospection", dict(s=0.0)), ("without withdrawal", dict(mu=0.0)), ("linear responses", dict(fam="L")),
           ("saturating responses", dict(fam="M"))]
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.6), gridspec_kw=dict(width_ratios=[1.05, 1]))
    ax = axs[0]; yk = np.arange(len(params))[::-1]
    for y, (k, lo, hi, _) in zip(yk, params):
        alo, ahi = vcm.a_star(near, **{k: lo}), vcm.a_star(near, **{k: hi})
        ax.plot([alo, ahi], [y, y], color="#BBBBBB", lw=1.5, zorder=1)
        ax.scatter([alo], [y], marker="<", color="#8C6D2C", s=22, zorder=2); ax.scatter([ahi], [y], marker=">", color="#2F5D8A", s=22, zorder=2)
    ax.axvline(a0, color="#555555", lw=0.8, ls=":"); ax.set_yticks(yk); ax.set_yticklabels([p[3] for p in params]); ax.set_xlim(-0.02, 0.65)
    ax.set_xlabel("Least agreement that tips, A*"); ax.set_title("Sensitivity (α = 2, K(0)/v = 1)")
    ax.scatter([], [], marker="<", color="#8C6D2C", s=22, label="parameter lowered"); ax.scatter([], [], marker=">", color="#2F5D8A", s=22, label="parameter raised")
    ax.legend(loc="upper center", bbox_to_anchor=(0.45, -0.17), ncol=2)
    ax = axs[1]; yb = np.arange(len(abl))[::-1]
    ax.barh(yb + 0.18, [vcm.a_star(near, **v) or 0 for _, v in abl], height=0.34, color="#2F5D8A", label="α = 2, K(0)/v = 1")
    ax.barh(yb - 0.18, [vcm.a_star(easy, **v) or 0 for _, v in abl], height=0.34, color="#B9C8DD", edgecolor="#2F5D8A", lw=0.5, label="α = 4, K(0)/v = 0.4")
    ax.set_yticks(yb); ax.set_yticklabels([a for a, _ in abl]); ax.set_xlim(0, 0.5); ax.set_xlabel("Least agreement that tips, A*")
    ax.set_title("Ablation"); ax.legend(loc="upper center", bbox_to_anchor=(0.45, -0.17), ncol=2)
    letter(axs[0], "a", -0.62); letter(axs[1], "b", -0.55); fig.tight_layout(); save(fig, "vc_fig8_sensitivity_ablation.png")


def fig9():
    """E2: balancing loops; core (m = 4) equilibria against agreement, without and with each loop."""
    As = np.linspace(0, 1, 101)
    cases = [("B1: regulation", "B1", (0.25, 0.5)), ("B2: stewardship market", "B2", (0.1, 0.3)), ("B3: capacity limit", "B3", (1.0, 3.0))]
    cols = ("#999999", "#6D8FB8", "#1F3F66")
    fig, axs = plt.subplots(1, 3, figsize=(7.2, 2.9), sharey=True)
    for ax, (title, key, vals), L in zip(axs, cases, "abc"):
        for v, col in zip((0.0,) + vals, cols):
            pts = [(A, f, s) for A in As for f, s in vcm.fixed_points(vcm.P_(m=4.0, A=A, **{key: v}), 801)]
            st = np.array([(A, f) for A, f, s in pts if s]); un = [(A, f) for A, f, s in pts if not s]
            ax.scatter(st[:, 0], st[:, 1], s=2, color=col)
            if un:
                un = np.array(un); ax.scatter(un[:, 0], un[:, 1], s=0.6, color=col, alpha=0.5)
        ax.set_xlabel("Agreement A"); ax.set_title(f"{title} ({vals[0]:g}, {vals[1]:g})"); ax.set_ylim(-0.03, 1.03)
        letter(ax, L, -0.25 if L == "a" else -0.12)
    axs[0].set_ylabel("Equilibrium verifiable share f")
    fig.legend(handles=[plt.Line2D([], [], ls="", marker="o", color=c, label=l) for c, l in
                        zip(cols, ["no balancing loop", "weaker loop", "stronger loop"])] +
               [plt.Line2D([], [], ls="", marker=".", color="#555555", alpha=0.5, label="faint: thresholds")],
               loc="lower center", ncol=4, bbox_to_anchor=(0.5, -0.02))
    fig.tight_layout(rect=(0, 0.08, 1, 1)); save(fig, "vc_fig9_E2_balancing.png")


FIGS = {1: fig1, 2: fig2, 3: fig3, 4: fig4, 5: fig5, 6: fig6, 7: fig7, 8: fig8, 9: fig9}

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--only", nargs="*", type=int, default=list(FIGS))
    for i in ap.parse_args().only:
        FIGS[i]()
