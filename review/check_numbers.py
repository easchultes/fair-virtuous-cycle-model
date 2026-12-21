#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Erik Schultes
# SPDX-License-Identifier: Apache-2.0
#
# AUTHOR: Erik Schultes (ORCID: 0000-0001-8888-635X)
# SESSION: Making MAC FAIR/Article - NSD
# REPOSITORY: https://github.com/easchultes/fair-virtuous-cycle-model
# CREATED_AT: P/R139
# DESCRIPTION: Reruns the numbers cited in review/REVIEW_TEMPLATE.md (part D) and reports PASS or FAIL for each.
# FAIA: AI-assisted (Claude Opus 5.5, Anthropic), under the author's direction.
# USAGE: python review/check_numbers.py            (about one minute)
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
]


def same(a, b, tol=0.005):
    if isinstance(b, list):
        return isinstance(a, list) and len(a) == len(b) and all(abs(x - y) <= tol for x, y in zip(a, b))
    return a is not None and abs(a - b) <= tol


if __name__ == "__main__":
    failed = 0
    for cid, desc, fn, expected in CHECKS:
        got = fn(); ok = same(got, expected); failed += not ok
        print(f"{cid} {'PASS' if ok else 'FAIL'}  {desc}: expected {expected}, got {got}")
    print(f"\n{len(CHECKS) - failed} of {len(CHECKS)} checks pass")
    sys.exit(1 if failed else 0)
