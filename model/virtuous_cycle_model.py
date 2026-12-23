#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Erik Schultes
# SPDX-License-Identifier: Apache-2.0
# AUTHOR: Erik Schultes (ORCID: 0000-0001-8888-635X)
# SESSION: Making MAC FAIR/Article - NSD
# DATE: 2026-12-21
# REPOSITORY: https://github.com/easchultes/fair-virtuous-cycle-model
# CREATED_AT: P/R127
# DESCRIPTION: Model of the virtuous and vicious cycles in Figure 1 of the Scientific Data commentary
#   (submitted 14 Nov 2026): pre-registered core plus declared extensions E1, E7, E3, E8, E6, E2 and E5, as recorded in
#   Virtuous_cycle_extension_register_v0_1.md. Reproduces the numbers quoted there.
# UPDATED: 2026-12-23, session Making MAC FAIR/White paper - FAIR AI ecosystems, P/R013 (E5 added, Claude Opus 5.6)
# VERSION: 0.7 (adds E5; 0.6 E2; 0.5 sensitivity and ablation; 0.4 E6; 0.3 E8; 0.2 core, E1, E7, E3)
# LICENCE: Apache License 2.0
# FAIA: AI-assisted (Claude Opus 5.5, Anthropic): translation, code and analysis drafted by the AI under the
#   author's direction; equations and results to be checked by the author.
# REQUIREMENTS (tested): python 3.13, numpy==2.5.3, scipy==1.18.1
# USAGE: python virtuous_cycle_model.py [--section core|e1|e7|e3|e8|e6|sensitivity|e2|e5|all]
#
# Parameters are dimensionless and uncalibrated. Results describe structure, not forecasts.
#
# Extensions (tags: P submitted, I internal analysis, R revision draft, L later, A assumption)
#   E1 (R): agreement reduces non-FAIR AI output: n = M (1 - lam A) r(1 - f)
#   E7 (I): AI output volume set by AI capability: M = alpha (else M = m)
#   E3 (L): a share P of AI work follows an admission policy:
#           fb = 1: fall back to unfiltered work where verifiable inputs are missing (S1, S2)
#           q  = 1: convert missing inputs (S3); nu records per unit of work enter the shared record
#           q = fb = 0: work without verifiable inputs is not done (S3x)
#           omega: probability that policy output passes the npFDO checks (S2: 0.5, assumption)
#           pout: world-level output filter refusing non-FAIR AI output
#   E8 (L): adoption of S3 is endogenous and quasi-static: among the share Pmax of AI work that
#           requires auditability, P = Pmax / (1 + exp(-(v - K)/w)), with value v = 1 and conversion
#           cost K = K0 (1 - f) / (1 + beta alpha)
#   E2 (I): balancing loops from the CLD analysis (11 Nov), quasi-static and saturating:
#           B1 regulation: a fraction rho(D) = B1 D^4/(D^4 + Dr^4) of non-FAIR AI output is made verifiable
#              (provenance requirements triggered by visible slop; marking alone would leave output in S);
#           B2 market for stewardship: extra S -> F conversion B2 D/(D + Dm) (1 - f);
#           B3 capacity limit: stewardship cost K -> K (1 + B3 f)
#   E6 (L): two coupled communities: R (regulated, all AI work under S3 from the start) and W (world,
#           unfiltered); R draws a share x of its inputs from W, W a share y of its use from R;
#           converted outside documents become FDOs in W's record (shared) or private copies in R;
#           sigma is R's share of total production. Also: a time-limited push (adoption held at Pmax,
#           conversion free) in a single world with E8 adoption
#   E5 (L): unverifiable stock split into marked AI output M and unmarked content U; ell effective marking,
#           phi share of ordinary AI work that ignores marked content, rho extra removal of marked content
#           (declared in docs/Declaration_E5_filtering_marked_content_v0_1.md before it was run)
import argparse
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

DEF = dict(kappa=3.0, alpha=1.0, A=0.2, K50=2.0, s=0.1, m=1.0, mu=0.05, theta=0.5, nH=4.0, fam="H",
           lam=0.0, e7=False, P=0.0, q=0, fb=0, omega=1.0, nu=0.5, pout=0.0,
           e8=False, K0=1.0, beta=1.0, w=0.1, Pmax=0.3,
           B1=0.0, Dr=0.5, B2=0.0, Dm=0.5, B3=0.0)
POLICIES = {"S1": dict(fb=1, q=0, omega=1.0), "S2": dict(fb=1, q=0, omega=0.5),
            "S3": dict(fb=0, q=1, omega=1.0), "S3x": dict(fb=0, q=0, omega=1.0)}


def P_(**kw):
    d = dict(DEF); d.update(kw); return d


def cost(f, p):
    return (1.0 + p["kappa"] * (1 - f)) / (1.0 + p["alpha"] * p["A"]) * (1 + p["B3"] * f)


def psi(K, p):
    x = K / p["K50"]
    if p["fam"] == "L":
        return np.clip(1 - x / 2, 0, 1)
    if p["fam"] == "M":
        return 1 / (1 + x)
    return 1 / (1 + x ** p["nH"])


def adopt(f, p):
    return 0.5 * (1 + p["A"]) * psi(cost(f, p), p)


def resp(z, p):
    th = p["theta"]
    if p["fam"] == "L":
        return z
    if p["fam"] == "M":
        return z * (1 + th) / (z + th)
    n = p["nH"]
    return z ** n * (1 + th ** n) / (z ** n + th ** n)


def conversion_cost(f, p):
    """E8: conversion cost per unit of strict AI work, relative to its value v = 1."""
    return p["K0"] * (1 - f) / (1 + p["beta"] * p["alpha"])


def adoption(f, p):
    """E8: share of AI work under strict use with conversion (S3)."""
    return p["Pmax"] / (1 + np.exp(-(1.0 - conversion_cost(f, p)) / p["w"]))


def flows(f, p):
    """Verifiable (Y) and unverifiable (N) AI output entering the record, and conversion transfer T (S -> F)."""
    M = p["alpha"] if p["e7"] else p["m"]
    A = p["A"]
    y1 = A * resp(f, p)                              # per unit of unfiltered AI work (core)
    n1 = (1 - p["lam"] * A) * resp(1 - f, p)         # core; E1 when lam > 0
    P, q, fb, w = p["P"], p["q"], p["fb"], p["omega"]
    if p["e8"]:
        P = adoption(f, p)
    Y = M * ((1 - P) * y1 + P * (f * w + (1 - f) * (q * w + (1 - q) * fb * y1)))
    N = M * ((1 - P) * n1 + P * (f * (1 - w) + (1 - f) * (q * (1 - w) + (1 - q) * fb * n1)))
    N *= (1 - p["pout"])
    T = p["nu"] * M * P * q * (1 - f)
    if p["B1"]:
        D = 1 - f; rho = p["B1"] * D**4 / (D**4 + p["Dr"]**4)
        Y, N = Y + rho * N, (1 - rho) * N
    return Y, N, T


def rhs(x, p):
    f, u = x
    a = adopt(f, p); Y, N, T = flows(f, p)
    market = p["B2"] * (1 - f) / (1 - f + p["Dm"]) * (1 - f)
    return np.array([((a - f) + Y * (1 - f) - N * f + T) / u + p["s"] * a * (1 - f) - p["mu"] * f * (1 - f) + market,
                     1 + Y + N - u - p["mu"] * f * u])


def G(f, p):
    Y, N, T = flows(f, p)
    return rhs([f, (1 + Y + N) / (1 + p["mu"] * f)], p)[0]


def fixed_points(p, Ng=801):
    fs = np.linspace(0, 1, Ng); g = np.array([G(f, p) for f in fs]); roots = []
    for i in range(Ng - 1):
        if g[i] == 0:
            roots.append(fs[i])
        elif g[i] * g[i + 1] < 0:
            roots.append(brentq(G, fs[i], fs[i + 1], args=(p,)))
    if g[-1] == 0:
        roots.append(1.0)
    out = []
    for f in roots:
        Y, N, T = flows(f, p); x = np.array([f, (1 + Y + N) / (1 + p["mu"] * f)]); J = np.zeros((2, 2))
        for j in range(2):
            e = np.zeros(2); e[j] = 1e-6
            J[:, j] = (rhs(x + e, p) - rhs(x - e, p)) / 2e-6
        out.append((f, bool(np.all(np.linalg.eigvals(J).real < 0))))
    return out


def regime(p, Ng=801):
    st = [f for f, s in fixed_points(p, Ng) if s]
    return 1 if len(st) >= 2 else (2 if st[0] > 0.5 else 0)   # 0 slop only, 1 bistable, 2 verifiable only


def fmt(fp):
    return ", ".join(f"{f:.3f}{'' if s else ' (threshold)'}" for f, s in fp)


def windows(base, As):
    R = np.array([regime(P_(A=A, **base)) for A in As]); b = As[R == 1]; h = As[R == 2]
    return ([round(b.min(), 2), round(b.max(), 2)] if len(b) else None), (round(h.min(), 2) if len(h) else None)


def section_core():
    print("CORE (sigmoidal family): equilibria")
    for m in (1.0, 4.0):
        for A in (0.0, 0.3, 0.6, 0.9, 1.0):
            print(f"  m = {m:g}, A = {A:.1f}: {fmt(fixed_points(P_(m=m, A=A), 1201))}")


def section_e1():
    print("E1: bistable range of A and start of verifiable-only, by lam and m")
    As = np.linspace(0, 1, 101)
    for lam in (0.0, 0.5, 1.0):
        for m in (1.0, 4.0):
            print(f"  lam = {lam}, m = {m:g}: bistable {windows(dict(lam=lam, m=m), As)[0]}, verifiable-only from {windows(dict(lam=lam, m=m), As)[1]}")
        print(f"    m = 4, A = 0.6: {fmt(fixed_points(P_(lam=lam, m=4.0, A=0.6), 1201))}")


def section_e7():
    print("E7 (M = alpha): least A for a verifiable-only outcome, by alpha")
    Af = np.linspace(0, 1, 201)
    for lam in (0.0, 1.0):
        row = {}
        for al in (0.5, 1.0, 2.0, 5.0, 10.0, 20.0):
            R = np.array([regime(P_(e7=True, lam=lam, alpha=al, A=A)) for A in Af])
            row[al] = round(Af[R == 2].min(), 3) if (R == 2).any() else None
        print(f"  lam = {lam}: {row}")


def from_today(p):
    return min(f for f, s in fixed_points(p, 401) if s)


def crit_share(base, key="P"):
    for x in np.linspace(0, 1, 101):
        if from_today(P_(**{**base, key: x})) > 0.5:
            return round(x, 2)
    return None


def section_e3():
    print("E3 (base E1 lam = 1 + E7): critical share P that tips the system from f = 0.02")
    for al in (1.0, 4.0):
        for A in (0.0, 0.2, 0.4):
            base = dict(e7=True, lam=1.0, alpha=al, A=A)
            print(f"  alpha = {al:g}, A = {A}:", {k: crit_share({**base, **v}) for k, v in POLICIES.items()},
                  "| output filter alone:", crit_share(base, key="pout"))
    for al in (4.0, 1.0):
        print(f"  S3, alpha = {al:g}, A = 0.2, by nu:",
              {nu: crit_share(dict(e7=True, lam=1.0, alpha=al, A=0.2, nu=nu, **POLICIES['S3'])) for nu in (0.0, 0.1, 0.25, 0.5, 1.0)})


def section_e8():
    print("E8 (base E1 lam = 1 + E7 + S3, A = 0.2): adoption of strict use set by value against conversion cost")
    b = dict(e7=True, lam=1.0, e8=True, A=0.2, **POLICIES["S3"])
    for al, K0 in ((1, 0.5), (1, 2), (4, 2), (4, 6), (1, 10)):
        q = P_(**b, alpha=al, K0=K0)
        print(f"  alpha = {al}, K0/v = {K0}: K(0)/v = {conversion_cost(0, q):.2f}, equilibria: {fmt(fixed_points(q, 401))}")
    for w in (0.02, 0.1, 0.3):
        lim = []
        for al in (4.0, 8.0):
            ks = [K0 for K0 in np.linspace(1, 30, 146) if from_today(P_(**b, alpha=al, K0=K0, w=w)) > 0.5]
            lim.append(round(max(ks) / (1 + al), 2) if ks else None)
        print(f"  spread w = {w}: largest K(0)/v that tips from f = 0.02 at alpha = 4, 8: {lim}")


def rhs_two(t, z, pR, pW, x, y, shared, sigma):
    """E6: four-variable system (f_R, u_R, f_W, u_W)."""
    fR, uR, fW, uW = z
    fR = min(max(fR, 0), 1); fW = min(max(fW, 0), 1)
    feR = (1 - x) * fR + x * fW; feW = (1 - y) * fW + y * fR
    aR = adopt(feR, pR); YR, NR, TR = flows(feR, pR)
    aW = adopt(feW, pW); YW, NW, TW = flows(feW, pW)
    priv = 0.0 if shared else 1.0
    IR = priv * x * TR
    dfR = ((aR - fR) + YR * (1 - fR) - NR * fR + (1 - x) * TR + IR * (1 - fR)) / uR + pR["s"] * aR * (1 - fR) - pR["mu"] * fR * (1 - fR)
    duR = 1 + YR + NR + IR - uR - pR["mu"] * fR * uR
    TWext = (1 - priv) * x * TR * sigma / (1 - sigma)
    dfW = ((aW - fW) + YW * (1 - fW) - NW * fW + TW + TWext) / uW + pW["s"] * aW * (1 - fW) - pW["mu"] * fW * (1 - fW)
    duW = 1 + YW + NW - uW - pW["mu"] * fW * uW
    return [dfR, duR, dfW, duW]


def run_two(x, y, shared, sigma=0.1, alpha=4.0, A=0.2, T=80):
    base = dict(e7=True, lam=1.0, alpha=alpha, A=A)
    pR = P_(**base, P=1.0, **POLICIES["S3"]); pW = P_(**base)
    s = solve_ivp(rhs_two, (0, T), [0.02, 1.0, 0.02, 1.0], args=(pR, pW, x, y, shared, sigma), rtol=1e-7, atol=1e-9)
    return s.y[0, -1], s.y[2, -1]


def min_push(K0v, strength=1.0, alpha=4.0, A=0.2, Pmax=0.3):
    pe = P_(e7=True, lam=1.0, alpha=alpha, A=A, e8=True, K0=K0v * (1 + alpha), Pmax=Pmax, **POLICIES["S3"])
    pp = dict(pe); pp["e8"] = False; pp["P"] = strength * Pmax

    def end(Tp):
        s = solve_ivp(lambda t, z: list(rhs(np.array(z), pp if t < Tp else pe)), (0, 150), [0.02, 1.0],
                      rtol=1e-7, atol=1e-9, max_step=0.25)
        return s.y[0, -1]
    if end(0) > 0.5:
        return 0.0
    for Tp in np.arange(0.25, 40.01, 0.25):
        if end(Tp) > 0.5:
            return round(Tp, 2)
    return None


def section_e6():
    print("E6 (alpha = 4, A = 0.2; R = 10% of production): final shares from f = 0.02 in both communities")
    for x in (0.0, 0.5, 0.9, 1.0):
        a = run_two(x, 0.0, False); b = run_two(x, 0.0, True)
        print(f"  y = 0, x = {x}: private fR = {a[0]:.3f}, fW = {a[1]:.3f} | shared fR = {b[0]:.3f}, fW = {b[1]:.3f}")
    for sigma in (0.05, 0.1, 0.2, 0.3):
        crit = {}
        for shared in (True, False):
            crit["shared" if shared else "private"] = next((round(y, 2) for y in np.linspace(0, 1, 101) if run_two(0.7, y, shared, sigma=sigma)[1] > 0.5), None)
        print(f"  sigma = {sigma}: critical y (x = 0.7) {crit}")
    print("  time-limited push (single world, E8, Pmax 0.3): minimal duration in turnover times")
    for K0v in (1.6, 2.0, 3.0, 4.0, 6.0):
        print(f"    K(0)/v = {K0v}: full strength {min_push(K0v)}, half strength {min_push(K0v, 0.5)}")


COMBINED = dict(e7=True, lam=1.0, e8=True, Pmax=0.3, w=0.1, nu=0.5, **POLICIES["S3"])
REFERENCES = {"near boundary": dict(alpha=2.0, K0=3.0), "easier": dict(alpha=4.0, K0=2.0)}


def a_star(ref, **kw):
    """Least agreement (0.01 grid) for which the combined model tips from f = 0.02; None if it never does."""
    for A in np.linspace(0, 1, 101):
        if from_today(P_(**{**COMBINED, **ref, **kw, "A": A})) > 0.5:
            return round(float(A), 2)
    return None


def section_sensitivity():
    print("SENSITIVITY AND ABLATION of the combined model (core + E1 + E7 + E3/S3 + E8): least agreement A* that tips")
    ref = REFERENCES["near boundary"]
    print(f"  reference {ref}: A* = {a_star(ref)}")
    for k, lo, hi in (("kappa", 3 / 10**0.5, 3 * 10**0.5), ("K50", 2 / 10**0.5, 2 * 10**0.5), ("s", 0.1 / 10**0.5, 0.1 * 10**0.5),
                      ("mu", 0.05 / 10**0.5, 0.05 * 10**0.5), ("alpha", 2 / 10**0.5, 2 * 10**0.5), ("K0", 3 / 10**0.5, 3 * 10**0.5),
                      ("w", 0.1 / 10**0.5, 0.1 * 10**0.5), ("nu", 0.5 / 10**0.5, 0.5 * 10**0.5), ("theta", 0.25, 0.75),
                      ("nH", 2.0, 8.0), ("Pmax", 0.1, 0.9), ("lam", 0.5, 1.0)):
        print(f"    {k:6s}: {lo:.3g} -> {a_star(ref, **{k: lo})} | {hi:.3g} -> {a_star(ref, **{k: hi})}")
    ablations = {"full combined": {}, "without E1": dict(lam=0.0), "without E7": dict(e7=False, m=1.0),
                 "E8 off (share fixed at Pmax)": dict(e8=False, P=0.3), "without E3 and E8": dict(e8=False, P=0.0),
                 "without R1 closure": dict(kappa=0.0), "without retrospective stewardship": dict(s=0.0),
                 "without withdrawal": dict(mu=0.0), "linear responses": dict(fam="L"), "saturating responses": dict(fam="M")}
    for name, ref in REFERENCES.items():
        print(f"  ablation at the {name} reference {ref}:", {k: a_star(ref, **v) for k, v in ablations.items()})


E2_CASES = {"none": {}, "B1 0.25": dict(B1=0.25), "B1 0.5": dict(B1=0.5), "B2 0.1": dict(B2=0.1), "B2 0.3": dict(B2=0.3),
            "B3 1": dict(B3=1.0), "B3 3": dict(B3=3.0)}


def section_e2():
    print("E2: balancing loops. Core (m = 4) equilibria at A = 0.2, 0.6, 1.0; combined A*; E8 barrier (alpha 4, K(0)/v 2)")
    near = REFERENCES["near boundary"]
    pb = dict(e7=True, lam=1.0, e8=True, A=0.2, alpha=4.0, K0=10.0, Pmax=0.3, **POLICIES["S3"])
    for k, kw in E2_CASES.items():
        core = " | ".join(f"A={A}: {fmt(fixed_points(P_(m=4.0, A=A, **kw), 1201))}" for A in (0.2, 0.6, 1.0))
        print(f"  {k:8s} core: {core}")
        print(f"  {'':8s} combined A* = {a_star(near, **kw)}, without strict use {a_star(near, e8=False, P=0.0, **kw)}; "
              f"E8 barrier: {fmt(fixed_points(P_(**pb, **kw), 1201))}")


def end_state_e5(p, start=(0.02, 0.98, 0.0), T=2000.0, dt=0.1):
    """E5: (f, g, u) after a long run with marked (M) and unmarked (U) unverifiable stocks; parameters may be arrays.

    ell: effective marking of unverifiable AI output; phi: share of ordinary AI work that ignores marked content
    (its responses use the visible share g = F/(F + U)); rho: extra removal rate of marked content.
    Declared before it was run: docs/Declaration_E5_filtering_marked_content_v0_1.md.
    """
    q = {**dict(ell=0.0, phi=0.0, rho=0.0), **p}
    shape = np.broadcast(*[np.asarray(v) for k, v in q.items() if k != "fam"]).shape
    x = np.stack([np.full(shape, v, float) for v in start])
    ell, phi, rho, A, mu, s = (q[k] for k in ("ell", "phi", "rho", "A", "mu", "s"))
    M_ai = q["alpha"] if q["e7"] else q["m"]

    def d(x):
        F, U, M = x; S = np.maximum(U + M, 1e-12); f = F / (F + S); g = F / np.maximum(F + U, 1e-12)
        P = adoption(f, q) if q["e8"] else q["P"]
        y1 = A * ((1 - phi) * resp(f, q) + phi * resp(g, q))
        n1 = (1 - q["lam"] * A) * ((1 - phi) * resp(1 - f, q) + phi * resp(1 - g, q))
        Y = M_ai * ((1 - P) * y1 + P)                     # strict use with conversion (S3)
        N = M_ai * (1 - P) * n1
        a = adopt(f, q); out = q["nu"] * M_ai * P * (1 - f) + s * a * S
        return np.stack([a + Y + out - (1 + mu) * F, (1 - a) + (1 - ell) * N - out * U / S - U,
                         ell * N - out * M / S - (1 + rho) * M])

    for i in range(int(T / dt)):
        k1 = d(x)
        if i % 100 == 0 and np.abs(k1).max() < 1e-9:      # at rest everywhere; near a threshold the run goes on to T
            break
        k2 = d(x + dt / 2 * k1); k3 = d(x + dt / 2 * k2); k4 = d(x + dt * k3)
        x = np.maximum(x + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4), 0)
    F, U, M = x
    return F / (F + U + M), F / (F + U), F + U + M


def crit_e5(key, **kw):
    """Least value of key (0.01 grid on 0 to 1) for which the system tips from f = 0.02; None if it never does."""
    grid = np.linspace(0, 1, 101)
    f = end_state_e5(P_(**{**dict(e7=True, lam=1.0), **kw, key: grid}))[0]
    return round(float(grid[f > 0.5][0]), 2) if (f > 0.5).any() else None


E5_CASES = {"none": {}, "phi 0.3": dict(ell=1.0, phi=0.3), "phi 1": dict(ell=1.0, phi=1.0),
            "phi 1, rho 3": dict(ell=1.0, phi=1.0, rho=3.0)}


def a_star_e5(ref, strict=True, **kw):
    base = {**dict(e7=True, lam=1.0, nu=0.5), **ref, **(dict(e8=True, Pmax=0.3, w=0.1) if strict else dict(P=0.0)), **kw}
    return crit_e5("A", **base)


def section_e5():
    print("E5 (filtering of marked AI content; base E1 lam = 1 + E7), from f = 0.02")
    for al in (1.0, 4.0):
        print(f"  alpha = {al:g}: strict use without marking, critical P at A = 0.2: {crit_e5('P', alpha=al, A=0.2)}")
        for A in (0.0, 0.2, 0.4):
            alone = {"filter": crit_e5("ell", alpha=al, A=A, phi=1.0)}
            alone.update({f"removal {r:g}": crit_e5("ell", alpha=al, A=A, rho=r) for r in (1.0, 3.0, 10.0)})
            strict = {f"ell {l:g}, rho {r:g}": crit_e5("P", alpha=al, A=A, ell=l, phi=1.0, rho=r) for l in (0.5, 1.0) for r in (0.0, 3.0)}
            print(f"    A = {A}: critical ell alone {alone} | critical P of strict use {strict}")
    for fam in "HLM":
        for name, ref in REFERENCES.items():
            print(f"  A*, responses {fam}, {name}:", {k: dict(alone=a_star_e5(ref, False, fam=fam, **c), with_strict_use=a_star_e5(ref, True, fam=fam, **c))
                                                       for k, c in E5_CASES.items()})


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--section", default="all", choices=["core", "e1", "e7", "e3", "e8", "e6", "sensitivity", "e2", "e5", "all"])
    a = ap.parse_args()
    for name, fn in (("core", section_core), ("e1", section_e1), ("e7", section_e7), ("e3", section_e3), ("e8", section_e8), ("e6", section_e6), ("sensitivity", section_sensitivity), ("e2", section_e2), ("e5", section_e5)):
        if a.section in (name, "all"):
            fn()


if __name__ == "__main__":
    main()
