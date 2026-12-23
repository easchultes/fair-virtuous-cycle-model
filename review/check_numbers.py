#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Erik Schultes
# SPDX-License-Identifier: Apache-2.0
#
# AUTHOR: Erik Schultes (ORCID: 0000-0001-8888-635X)
# SESSION: Making MAC FAIR/Article - NSD
# REPOSITORY: https://github.com/easchultes/fair-virtuous-cycle-model
# CREATED_AT: P/R139
# UPDATED: 2026-12-22, session Making MAC FAIR/White paper - FAIR AI ecosystems, P/R002 (W checks added); 2026-12-23, P/R013 (W41 to W50, E5)
# DESCRIPTION: Reruns the numbers cited in review/REVIEW_TEMPLATE.md (part D; checks N) and the further model
#   numbers cited in the white paper (checks W), and reports PASS or FAIL for each.
# FAIA: AAC; activity: Co-Creation; system: Anthropic Claude Opus 5.5 (N checks), Claude Opus 5.6 (W checks)
# USAGE: python review/check_numbers.py            (about two minutes)
import importlib.util
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("vcm", ROOT / "model" / "virtuous_cycle_model.py")
vcm = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(vcm)
S3 = vcm.POLICIES["S3"]


def eq(p):
    """All equilibria, rounded to three decimals."""
    return [round(f, 3) for f, _ in vcm.fixed_points(p, 1201)]


def least_A_verifiable_only(**kw):
    Af = np.linspace(0, 1, 201)
    R = np.array([vcm.regime(vcm.P_(**kw, A=A), 401) for A in Af])
    return round(float(Af[R == 2].min()), 3) if (R == 2).any() else None


def largest_tipping_K0v(alpha, w):
    b = dict(e7=True, lam=1.0, e8=True, A=0.2, alpha=alpha, w=w, **S3)
    ks = [K0 for K0 in np.linspace(1, 30, 146) if vcm.from_today(vcm.P_(**b, K0=K0)) > 0.5]
    return round(max(ks) / (1 + alpha), 2) if ks else None


def crit_y(sigma, shared):
    return next((round(float(y), 2) for y in np.linspace(0, 1, 101) if vcm.run_two(0.7, y, shared, sigma=sigma)[1] > 0.5), None)


SAMPLED = [16.4, 0.0, 0.0]      # another seed gives 15.8, 0.1, 0.0; the unscripted run of 20 December gave 15, 0.1, 0
NEAR, EASY = vcm.REFERENCES["near boundary"], vcm.REFERENCES["easier"]
E3 = dict(e7=True, lam=1.0)
E8B = dict(e7=True, lam=1.0, e8=True, A=0.2, alpha=4.0, K0=10.0, Pmax=0.3, **S3)      # adoption barrier, K(0)/v = 2


def share(policy, alpha, A, **kw):
    return vcm.crit_share({**E3, "alpha": alpha, "A": A, **vcm.POLICIES[policy], **kw})


def out_filter(alpha, A):
    return vcm.crit_share({**E3, "alpha": alpha, "A": A}, key="pout")


def rise(ref, **kw):
    """Rise in A* when strict use is removed."""
    return round(vcm.a_star(ref, e8=False, P=0.0, **kw) - vcm.a_star(ref, **kw), 2)


def other_rise():
    """Greatest rise in A* from removing E1 or E7 at either reference, for each response family."""
    return [round(max(vcm.a_star(r, fam=fam, **kw) - vcm.a_star(r, fam=fam) for r in (NEAR, EASY) for kw in (dict(lam=0.0), dict(e7=False, m=1.0))), 2) for fam in "HLM"]


def without_r3(p):
    """Equilibria with FAIR AI output (R3) set to zero."""
    keep = vcm.flows
    vcm.flows = lambda f, q: (0.0, *keep(f, q)[1:])
    try:
        return eq(p)
    finally:
        vcm.flows = keep


def e6_range(which, y=0.0):
    v = [vcm.run_two(x, y, sh)[which] for x in (0.0, 0.5, 0.9, 1.0) for sh in (True, False)]
    return [round(float(min(v)), 2), round(float(max(v)), 2)]


def sampled_bistable(n=3000, seed=20261222):
    """Per cent of random core parameter sets with two stable states: sigmoidal, linear, saturating.
    Ranges (log-uniform unless stated): kappa 0.3-10, alpha 0.1-10, K50 0.5-8, s 0.01-1, m 0.1-10, mu 0.005-0.5;
    A uniform 0-1, theta uniform 0.25-0.75; Hill exponent 4. The same sets are used for each family."""
    rng = np.random.default_rng(seed)
    lo = np.array([0.3, 0.1, 0.5, 0.01, 0.1, 0.005]); hi = np.array([10, 10, 8, 1, 10, 0.5])
    X = np.exp(rng.uniform(np.log(lo), np.log(hi), (n, 6))); A = rng.uniform(0, 1, n); th = rng.uniform(0.25, 0.75, n)
    out = []
    for fam in "HLM":
        k = sum(sum(st for _, st in vcm.fixed_points(vcm.P_(fam=fam, A=A[i], theta=th[i], **dict(zip(("kappa", "alpha", "K50", "s", "m", "mu"), X[i]))), 201)) >= 2 for i in range(n))
        out.append(round(100 * k / n, 1))
    return out


def e5_rise():
    v = [vcm.a_star_e5(r, False, fam=f, **k) - vcm.a_star_e5(r, True, fam=f, **k)
         for f in "HLM" for r in (NEAR, EASY) for n, k in vcm.E5_CASES.items() if n != "none"]
    return [round(min(v), 2), round(max(v), 2)]


CHECKS = [
    ("N01", "core, m = 4, A = 0.6: equilibria", lambda: eq(vcm.P_(m=4.0, A=0.6)), [0.078, 0.583, 0.938]),
    ("N02", "core, m = 4, A = 1: slop state survives full agreement", lambda: eq(vcm.P_(m=4.0, A=1.0)), [0.208, 0.328, 0.999]),
    ("N03", "core, m = 1, A = 0.6: equilibria", lambda: eq(vcm.P_(m=1.0, A=0.6)), [0.223, 0.488, 0.853]),
    ("N04", "core ablation, kappa = 0 (m = 4, A = 0.6)", lambda: eq(vcm.P_(m=4.0, A=0.6, kappa=0.0)), [0.25, 0.508, 0.94]),
    ("N05", "core ablation, mu = 0 (m = 4, A = 0.6)", lambda: eq(vcm.P_(m=4.0, A=0.6, mu=0.0)), [0.082, 0.568, 0.941]),
    ("N06", "core, linear family at default parameters", lambda: eq(vcm.P_(fam="L")), [0.085]),
    ("N07", "E1 (lam = 1), m = 4, A = 0.6: equilibria", lambda: eq(vcm.P_(lam=1.0, m=4.0, A=0.6)), [0.158, 0.32, 0.938]),
    ("N08", "E7 with E1: least A for verifiable-only at alpha = 2", lambda: least_A_verifiable_only(e7=True, lam=1.0, alpha=2.0), 0.43),
    ("N09", "E3: critical share S3, alpha = 4, A = 0.2", lambda: vcm.crit_share(dict(e7=True, lam=1.0, alpha=4.0, A=0.2, **S3)), 0.17),
    ("N10", "E3: critical share S3, alpha = 1, A = 0.2", lambda: vcm.crit_share(dict(e7=True, lam=1.0, alpha=1.0, A=0.2, **S3)), 0.42),
    ("N11", "E3: critical share S3, private conversion (nu = 0), alpha = 4", lambda: vcm.crit_share(dict(e7=True, lam=1.0, alpha=4.0, A=0.2, **{**S3, 'nu': 0.0})), 0.24),
    ("N12", "E8: alpha = 4, K0/v = 6: single verifiable equilibrium", lambda: eq(vcm.P_(e7=True, lam=1.0, e8=True, A=0.2, alpha=4.0, K0=6.0, **S3)), [0.875]),
    ("N13", "E8: largest K(0)/v that tips, alpha = 4, w = 0.1", lambda: largest_tipping_K0v(4.0, 0.1), 1.36),
    ("N14", "E6: W draws 0.3 of its use from R (shared): final f_W", lambda: round(vcm.run_two(0.7, 0.3, True)[1], 3), 0.747),
    ("N15", "E6: critical y, shared, R = 10% of production", lambda: crit_y(0.1, True), 0.28),
    ("N16", "E6: minimal push length at K(0)/v = 2", lambda: vcm.min_push(2.0), 1.25),
    ("N17", "Sensitivity: A* at the near-boundary reference", lambda: vcm.a_star(vcm.REFERENCES["near boundary"]), 0.15),
    ("N18", "Ablation: A* without strict use (P = 0)", lambda: vcm.a_star(vcm.REFERENCES["near boundary"], e8=False, P=0.0), 0.43),
    ("N19", "E2: core m = 4, A = 0.6 with B1 = 0.5 (regulation): single state", lambda: eq(vcm.P_(m=4.0, A=0.6, B1=0.5)), [0.938]),
    ("N20", "E2: combined A* with B3 = 3 (capacity limit)", lambda: vcm.a_star(vcm.REFERENCES["near boundary"], B3=3.0), 0.47),
    ("N21", "E2: E8 barrier case with B3 = 3: verifiable state lost", lambda: eq(vcm.P_(e7=True, lam=1.0, e8=True, A=0.2, alpha=4.0, K0=10.0, Pmax=0.3, B3=3.0, **S3)), [0.057]),
    ("W01", "core: largest m (0.1 grid) with a verifiable-only outcome at A = 1", lambda: round(max(m for m in np.arange(1, 6, 0.1) if vcm.regime(vcm.P_(m=m, A=1.0)) == 2), 1), 3.5),
    ("W02", "core, m = 4, A = 0.6 without R2: single state", lambda: eq(vcm.P_(m=4.0, A=0.6, pout=1.0)), [0.938]),
    ("W03", "core, m = 4, A = 0.6 without R3: single state", lambda: without_r3(vcm.P_(m=4.0, A=0.6)), [0.077]),
    ("W04", "E1 (lam = 1), m = 4: least A for verifiable-only", lambda: least_A_verifiable_only(lam=1.0, m=4.0), 0.64),
    ("W05", "E1 (lam = 0.5), m = 4: least A for verifiable-only", lambda: least_A_verifiable_only(lam=0.5, m=4.0), 0.80),
    ("W06", "E7 with E1: least A at alpha = 0.5, 2, 5, 20", lambda: [least_A_verifiable_only(alpha=a, **E3) for a in (0.5, 2.0, 5.0, 20.0)], [0.68, 0.43, 0.455, 0.645]),
    ("W07", "E3, S3: critical share at A = 0, 0.2, 0.4; alpha = 1", lambda: [share("S3", 1.0, A) for A in (0.0, 0.2, 0.4)], [0.62, 0.42, 0.14]),
    ("W08", "E3, S3: critical share at A = 0, 0.2, 0.4; alpha = 4", lambda: [share("S3", 4.0, A) for A in (0.0, 0.2, 0.4)], [0.36, 0.17, 0.02]),
    ("W09", "E3, strict without conversion, A = 0.2, alpha = 4", lambda: share("S3x", 4.0, 0.2), 0.40),
    ("W10", "E3, strict without conversion, A = 0.2, alpha = 1", lambda: share("S3x", 1.0, 0.2), 0.94),
    ("W11", "E3, S1, A = 0.2, alpha = 4", lambda: share("S1", 4.0, 0.2), 0.56),
    ("W12", "E3, S1, A = 0.2, alpha = 1 (never)", lambda: share("S1", 1.0, 0.2), None),
    ("W13", "E3, output filter alone, A = 0.2, alpha = 4", lambda: out_filter(4.0, 0.2), 0.78),
    ("W14", "E3, output filter alone, A = 0.2, alpha = 1 (never)", lambda: out_filter(1.0, 0.2), None),
    ("W15", "E3, S3, all conversions shared (nu = 1), alpha = 4, A = 0.2", lambda: share("S3", 4.0, 0.2, nu=1.0), 0.14),
    ("W16", "E8: largest K(0)/v that tips, alpha = 8, w = 0.1", lambda: largest_tipping_K0v(8.0, 0.1), 1.42),
    ("W17", "E8 barrier case, K(0)/v = 2: two stable states", lambda: eq(vcm.P_(**E8B)), [0.089, 0.512, 0.875]),
    ("W18", "E6: range of f_R (y = 0)", lambda: e6_range(0), [0.86, 0.99]),
    ("W19", "E6: range of f_W (y = 0)", lambda: e6_range(1), [0.09, 0.14]),
    ("W20", "E6: critical y, private, R = 10% of production", lambda: crit_y(0.1, False), 0.31),
    ("W21", "E6: minimal push length at K(0)/v = 1.6", lambda: vcm.min_push(1.6), 0.75),
    ("W22", "E6: minimal push length at K(0)/v = 6", lambda: vcm.min_push(6.0), 4.5),
    ("W23", "E6: half-strength push at K(0)/v = 1.6 succeeds, slowly", lambda: vcm.min_push(1.6, 0.5), 7.0),
    ("W24", "E6: half-strength push at K(0)/v = 1.7 (fails, up to 40 turnover times)", lambda: vcm.min_push(1.7, 0.5), None),
    ("W25", "E6: half-strength push at K(0)/v = 2 (fails, up to 40 turnover times)", lambda: vcm.min_push(2.0, 0.5), None),
    ("W26", "E2: A* with B1 = 0.5 and with B2 = 0.3", lambda: [vcm.a_star(NEAR, B1=0.5), vcm.a_star(NEAR, B2=0.3)], [0.07, 0.07]),
    ("W27", "E2: A* with B3 = 1", lambda: vcm.a_star(NEAR, B3=1.0), 0.29),
    ("W28", "E2: E8 barrier case with B1 = 0.5: barrier gone", lambda: eq(vcm.P_(**E8B, B1=0.5)), [0.875]),
    ("W29", "Rise in A* without strict use, near boundary: least and greatest over E2 cases", lambda: (lambda v: [min(v), max(v)])([rise(NEAR, **kw) for kw in vcm.E2_CASES.values()]), [0.25, 0.28]),
    ("W30", "Rise in A* without strict use, easier reference", lambda: rise(EASY), 0.37),
    ("W31", "Ablation, easier: reference, strict use, E1, E7, R1", lambda: [vcm.a_star(EASY), vcm.a_star(EASY, e8=False, P=0.0), vcm.a_star(EASY, lam=0.0), vcm.a_star(EASY, e7=False, m=1.0), vcm.a_star(EASY, kappa=0.0)], [0.06, 0.43, 0.08, 0.14, 0.0]),
    ("W32", "Ablation, near boundary: E1, E7, R1", lambda: [vcm.a_star(NEAR, lam=0.0), vcm.a_star(NEAR, e7=False, m=1.0), vcm.a_star(NEAR, kappa=0.0)], [0.19, 0.21, 0.0]),
    ("W33", "A* with linear responses: near boundary, easier", lambda: [vcm.a_star(NEAR, fam="L"), vcm.a_star(EASY, fam="L")], [0.15, 0.05]),
    ("W34", "A* with saturating responses: near boundary, easier", lambda: [vcm.a_star(NEAR, fam="M"), vcm.a_star(EASY, fam="M")], [0.23, 0.15]),
    ("W35", "Rise in A* without strict use, linear: near boundary, easier", lambda: [rise(NEAR, fam="L"), rise(EASY, fam="L")], [0.33, 0.40]),
    ("W36", "Rise in A* without strict use, saturating: near boundary, easier", lambda: [rise(NEAR, fam="M"), rise(EASY, fam="M")], [0.28, 0.33]),
    ("W37", "Greatest rise in A* from removing E1 or E7, by response shape (sigmoidal, linear, saturating)", other_rise, [0.08, 0.14, 0.11]),
    ("W38", "E7 with E1, saturating volume m = alpha/(1 + alpha/5): least A at alpha = 5, 20", lambda: [least_A_verifiable_only(lam=1.0, alpha=a, m=a / (1 + a / 5)) for a in (5.0, 20.0)], [0.36, 0.40]),
    ("W39", "E3: critical share of S3 below that of every other rule at A = 0.2 (alpha = 1, 4)", lambda: [min(x for x in (share("S3x", a, 0.2), share("S1", a, 0.2), out_filter(a, 0.2)) if x is not None) - share("S3", a, 0.2) > 0 for a in (1.0, 4.0)] == [True, True] and 1.0, 1.0),
    ("W40", "Core, 3,000 random parameter sets: % bistable, sigmoidal, linear, saturating", sampled_bistable, SAMPLED),
    ("W41", "E5 check: no marking recovers the E3 critical shares (alpha = 1, 4; A = 0.2)", lambda: [vcm.crit_e5("P", alpha=a, A=0.2) for a in (1.0, 4.0)], [0.42, 0.17]),
    ("W42", "E5: filtering alone at alpha = 1, A = 0.4, all output marked and all work filtering (never)", lambda: vcm.crit_e5("ell", alpha=1.0, A=0.4, phi=1.0), None),
    ("W43", "E5: critical marking, filtering alone, alpha = 4, A = 0.2 and 0.4", lambda: [vcm.crit_e5("ell", alpha=4.0, A=A, phi=1.0) for A in (0.2, 0.4)], [0.87, 0.11]),
    ("W44", "E5: critical marking, removal alone (rho = 10), alpha = 4, A = 0.2 and 0.4", lambda: [vcm.crit_e5("ell", alpha=4.0, A=A, rho=10.0) for A in (0.2, 0.4)], [0.86, 0.13]),
    ("W45", "E5: critical share of strict use with full marking and filtering, A = 0.2, alpha = 1, 4", lambda: [vcm.crit_e5("P", alpha=a, A=0.2, ell=1.0, phi=1.0) for a in (1.0, 4.0)], [0.38, 0.0]),
    ("W46", "E5: A* without strict use, near boundary (none; phi 0.3; phi 1; phi 1 and rho 3)", lambda: [vcm.a_star_e5(NEAR, False, **k) for k in vcm.E5_CASES.values()], [0.43, 0.37, 0.29, 0.25]),
    ("W47", "E5: A* without strict use, easier (same cases)", lambda: [vcm.a_star_e5(EASY, False, **k) for k in vcm.E5_CASES.values()], [0.43, 0.31, 0.19, 0.15]),
    ("W48", "E5: A* with strict use, near boundary and easier (same cases)", lambda: [vcm.a_star_e5(r, True, **k) for r in (NEAR, EASY) for k in vcm.E5_CASES.values()], [0.15, 0.12, 0.08, 0.01, 0.06, 0.02, 0.0, 0.0]),
    ("W49", "E5: A* at its strongest without strict use, linear and saturating (near boundary, easier)", lambda: [vcm.a_star_e5(r, False, fam=f, **vcm.E5_CASES["phi 1, rho 3"]) for f in "LM" for r in (NEAR, EASY)], [0.31, 0.21, 0.31, 0.23]),
    ("W50", "E5: rise in A* without strict use where marked content is filtered, least and greatest over cases, shapes and references", e5_rise, [0.15, 0.37]),
]


def same(a, b, tol=0.005):
    if b is None:
        return a is None
    if isinstance(b, list):
        return isinstance(a, list) and len(a) == len(b) and all(round(abs(x - y), 6) <= tol for x, y in zip(a, b))
    return a is not None and round(abs(a - b), 6) <= tol


if __name__ == "__main__":
    failed = 0
    for cid, desc, fn, expected in CHECKS:
        got = fn(); ok = same(got, expected); failed += not ok
        print(f"{cid} {'PASS' if ok else 'FAIL'}  {desc}: expected {expected}, got {got}")
    print(f"\n{len(CHECKS) - failed} of {len(CHECKS)} checks pass")
    sys.exit(1 if failed else 0)
