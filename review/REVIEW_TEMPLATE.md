<!--
SPDX-FileCopyrightText: 2026 Erik Schultes
SPDX-License-Identifier: CC-BY-4.0
AUTHOR: Erik Schultes (ORCID: 0000-0001-8888-635X)
SESSION: Making MAC FAIR/Article - NSD
REPOSITORY: https://github.com/easchultes/fair-virtuous-cycle-model
SOURCE_SESSION: https://claude.ai/chat/50424baf-2a34-4b68-9830-d281d1adf16c (identifier of the originating chat; access restricted to the author)
CREATED_AT: P/R139
DESCRIPTION: Review and sign-off template for the model: each equation, assumption, numerical method, number and claim, with a description and justification by the authors and empty fields for the reviewer.
-->

# Review template: minimal model of the virtuous and vicious cycles

## How to use this template

1. Copy this file to `review/REVIEW_<reviewer>_<commit>.md`, where `<commit>` is the short hash of the commit you review (`git log --oneline -1`).
2. Fill in the header below.
3. For each item, fill in **Verdict** (agree, disagree, or cannot judge) and **Comment**. Leave an item blank only if you did not review it, and say so in the summary.
4. Run `python review/check_numbers.py` and record its result in part D. It reruns every number cited there and reports PASS or FAIL.
5. Sign at the end, and submit the copy by pull request or by email to the author.

A review attests to one commit only. Machine reviewers (another model, an automated test) use the same form and declare their identity, version and method in the header.

Line numbers refer to `model/virtuous_cycle_model.py` at commit d2eaacb (updated 22 December 2026 after the GitHub Copilot review; the previous version cited commit e9d05a9 and, for A11, a later state). Source tags: P submitted manuscript (14 Nov 2026); I internal analysis before submission; R revision draft; L later (December); A assumption. Traceability rows (TR01 to TR22) are in `docs/virtuous_cycle_traceability_v0_1.json`.

## Reviewer

| Field | Entry |
|---|---|
| Name or system identity | |
| ORCID or system version | |
| Commit reviewed | |
| Date | |
| Method (reading, rerunning, independent reimplementation) | |
| Competing interests | |

## A. Equations

| ID | Item | Code | Description and justification | How to check | Verdict | Comment |
|---|---|---|---|---|---|---|
| A1 | State variables | 116 to 121 | f = F/(F + S), the verifiable share; u = total stock in units of the human-only steady state. The deficit node of Figure 1 is represented as 1 − f (TR01, a translation choice). | Derive df/dτ from dF/dt and dS/dt with turnover δ and check the u-normalisation. | | |
| A2 | Share equation | 120 | df/dτ = [(a − f) + Y(1 − f) − N f + T]/u + s a (1 − f) − μ f (1 − f), plus the market term of B2 under E2 (A11). Inflows to F raise f in proportion to (1 − f); inflows to S lower it in proportion to f; the transfer T moves records from S to F without changing the total. | Expand d(F/(F + S))/dt; confirm each term's sign and factor. | | |
| A3 | Total equation | 121 | du/dτ = 1 + Y + N − u − μ f u: human inflow 1, AI inflows, turnover, withdrawal of erroneous verifiable records. | As A2. | | |
| A4 | Stewardship cost (R1) | 60 to 61 | K = (1 + κ D)/(1 + α A): rises with the deficit (Figure 1: "deferred description costs more", TR04); AI capability lowers it only where agreement exists (TR07). The multiplicative form is an assumption. Under E2 the cost is further multiplied by (1 + B3 f) (A11). | Signs match Figure 1; consider whether an additive moderation would change results. | | |
| A5 | Adoption | 64 to 75 | a = ½(1 + A) ψ(K), with ψ decreasing and ψ(K₅₀) = ½ in all three families (linear, saturating, sigmoidal). Agreement raises adoption (Figure 1, solid line, TR09); the factor ½(1 + A) is an assumption. | Signs; the normalisation ψ(K₅₀) = ½ is the same in every family. | | |
| A6 | Response function | 77 to 85 | r(z) increasing on [0, 1] with r(0) = 0 and r(1) = 1; linear, saturating or Hill-type (n = 4, θ = 0.5). Figure 1 gives signs only, so the form is tested across families (TR20). | Endpoints and monotonicity of each family. | | |
| A7 | AI output (R2, R3, E1) | 97 to 102 | Per unit of unfiltered AI work: FAIR output y₁ = A r(f) (TR10, TR13); non-FAIR output n₁ = (1 − λA) r(1 − f) (TR11; λ = 0 in the core, λ > 0 is E1, the v3 link). Volume M = m (core) or α (E7). | Core and E1 terms; whether agreement as a multiplier on FAIR output is the right reading of "the condition for FAIR AI output". | | |
| A8 | Admission policies (E3) | 103 to 109 | A share P of AI work follows a policy: with verifiable inputs (share f) it yields output that passes the checks with probability ω; without them it converts (q = 1, S3), falls back to unfiltered work (fb = 1, S1 and S2) or is not done (S3x). Output filter p_out removes non-FAIR output. Conversion transfer T = ν M P q (1 − f). | Each policy reduces to the core when P = 0; S3x reduces AI volume when inputs are scarce. | | |
| A9 | Adoption of strict use (E8) | 87 to 95 | P = Pmax / (1 + exp(−(v − K)/w)), K = K₀(1 − f)/(1 + βα), v = 1. Quasi-static adoption; w stands for heterogeneity of value and cost across users. | Whether quasi-static adoption is acceptable given the turnover time of the record. | | |
| A10 | Two communities (E6) | 226 to 240 | Each community follows A1 to A9 with its consumed share f_eff = (1 − x) f_R + x f_W (R) or (1 − y) f_W + y f_R (W) in the response functions and its own share in the balance terms. Shared conversions move records within W (scaled by σ/(1 − σ)); private ones add records to R. | Units of the cross-community transfer; whether consumption is the only coupling that matters. | | |
| A11 | Balancing loops (E2) | 61, 110 to 112, 119 to 120 | B1 makes a fraction ρ(D) of non-FAIR AI output verifiable; B2 adds S → F conversion rising with the deficit; B3 multiplies stewardship cost by (1 + B3 f). All three default to zero, so earlier results are unchanged (checks N01 to N18). | Each reduces to the earlier model at zero; signs make each a balancing loop. | | |

## B. Assumptions without a source in the manuscript

| ID | Assumption | Where | Why it was made | Effect, where tested | Verdict | Comment |
|---|---|---|---|---|---|---|
| B1 | Equal turnover δ for F and S | TR19 | Needed for bounded stocks; no basis to differ | Not tested | | |
| B2 | AI output volume m (core) or m = α (E7) | TR18, E7 | Figure 1 has no driver for AI volume (layout gap) | E7's high-α penalty disappears if volume saturates (register, E7 row) | | |
| B3 | Functional-form families | TR20 | Signs only in Figure 1 | Bistability only with threshold-type forms; the policy result holds with linear forms (register §5) | | |
| B4 | AI capability → agreement (±) omitted; A exogenous | TR08 | Two opposed effects with no stated balance | Not tested | | |
| B5 | Illustrative present share f = 0.02 | TR22 | The 6 December metric is not yet measured | Outcomes from today depend on it only through the basin | | |
| B6 | S2 output passes the checks with probability ω = 0.5 | E3 | Placeholder for citation-based auditability | Not tested beyond ω = 0.5 | | |
| B7 | Conversion cost-free in E3 and E6 (i to iii) | E3, E6 | Isolates the dynamics; cost enters in E8 | E8 | | |
| B8 | Quasi-static adoption and logistic spread w | E8 | Simplest form for heterogeneous adoption | w varied 0.02 to 0.3 (register, E8 row) | | |
| B9 | Coupling of communities only through consumption | E6 | Simplest coupling | Not tested | | |
| B10 | Balancing loops quasi-static, saturating, with thresholds 0.5 | E2 | Simplest forms; no delays | Two strengths each (register, E2 row) | | |

## C. Numerical methods

| ID | Method | Code | Description and justification | How to check | Verdict | Comment |
|---|---|---|---|---|---|---|
| C1 | Equilibria | 114 to 135 | Zeros of df/dτ on the u-nullcline, located by sign changes on a grid in f (401 to 1201 points) and refined with Brent's method. Equilibria closer than the grid spacing could be missed. | Refine the grid at a few parameter points; compare with direct integration from several starts. | | |
| C2 | Stability | 130 to 134 | Eigenvalues of the 2 × 2 Jacobian of the full system (central differences, h = 10⁻⁶). | Spot-check against analytic derivatives. | | |
| C3 | Outcome from today | 179 to 180 | The lowest stable equilibrium, on the premise that f = 0.02 lies below the lowest threshold. | Integrate from f = 0.02 at a few points and compare. | | |
| C4 | Regime classes | 138 to 141 | Slop only (one stable state, f < 0.5), bistable, verifiable only (one stable state, f > 0.5). The cut at 0.5 is a convention. | Check that no class changes with a cut at 0.4 or 0.6 for the figures. | | |
| C5 | Time integration (E6, pushes) | 233 to 260 | Adaptive Runge–Kutta (scipy solve_ivp), rtol 10⁻⁷, 80 to 150 turnover times. | Halve the tolerances and lengthen the run; compare final values. | | |

## D. Numbers cited in the documents

Run `python review/check_numbers.py`. Each line reports PASS or FAIL for one number below.

| ID | Number | Where cited | Expected | Verdict | Comment |
|---|---|---|---|---|---|
| N01 | Core equilibria, m = 4, A = 0.6 | note §3.2 | 0.078, 0.583, 0.938 | | |
| N02 | Core, slop state at full agreement, m = 4 | note §3.3 | 0.208, 0.328, 0.999 | | |
| N03 | Core equilibria, m = 1, A = 0.6 | note §3.3 | 0.223, 0.488, 0.853 | | |
| N04 | Core ablation, κ = 0 | note §3.2 | 0.250, 0.508, 0.940 | | |
| N05 | Core ablation, μ = 0 | note §3.2, §3.6 | 0.082, 0.568, 0.941 | | |
| N06 | Linear family, default parameters | note §3.1 | 0.085 | | |
| N07 | E1, m = 4, A = 0.6 | register E1 | 0.158, 0.320, 0.938 | | |
| N08 | E7 with E1, least A at α = 2 | register E7 | 0.43 | | |
| N09 | E3, critical share S3, α = 4, A = 0.2 | register E3 | 0.17 | | |
| N10 | E3, critical share S3, α = 1, A = 0.2 | register E3 | 0.42 | | |
| N11 | E3, private conversion (ν = 0), α = 4 | register E3 | 0.24 | | |
| N12 | E8, α = 4, K₀/v = 6 | register E8 | 0.875 | | |
| N13 | E8, largest K(0)/v that tips, w = 0.1 | register E8 | 1.36 | | |
| N14 | E6, W at y = 0.3, shared | register E6 | 0.747 | | |
| N15 | E6, critical y, shared, R = 10% | register E6 | 0.28 | | |
| N16 | E6, minimal push at K(0)/v = 2 | register E6 | 1.25 | | |
| N17 | Sensitivity, A* at the near-boundary reference | register §5 | 0.15 | | |
| N18 | Ablation, A* without strict use | register §5 | 0.43 | | |
| N19 | E2, regulation B1 = 0.5: core m = 4, A = 0.6 | register E2 | 0.938 (single state) | | |
| N20 | E2, capacity limit B3 = 3: combined A* | register E2 | 0.47 | | |
| N21 | E2, capacity limit B3 = 3: E8 barrier case | register E2 | 0.057 (verifiable state lost) | | |

The script also runs checks W01 to W50: further model numbers cited in the white paper, and extension E5, described in the script.

Result of `check_numbers.py` (paste the last line):

## E. Claims

Grades: shown (computed here, within the model), argued (reasoned, not computed), expected (not yet computed).

| ID | Claim | Grade | Basis | Verdict | Comment |
|---|---|---|---|---|---|
| E-1 | Figure 1 permits but does not imply two stable states; bistability requires threshold-type responses. | shown | note §3.1; register E1 | | |
| E-2 | In the submitted Figure 1, agreement strengthens R3 but nothing weakens R2, so with large AI output the slop state survives full agreement. | shown | note §3.3; N02 | | |
| E-3 | The stated correction asymmetry lies on no loop of Figure 1; it improves the verifiable state but does not move the system towards it. | shown | note §3.6 | | |
| E-4 | Strict AI use with conversion is the dominant lever; a minority of such use tips the system at low agreement. | shown | register E3, §5; N09, N18 | | |
| E-5 | The policy result does not depend on steep responses. | shown | register §5 | | |
| E-6 | Adoption of strict use faces an entry condition (first conversion nearly pays) and, beyond it, a barrier that a temporary push can cross if it exceeds the critical share. | shown | register E8, E6; N13, N16 | | |
| E-7 | A regulated community sustains a high share alone but moves the world only if the world draws heavily on its records. | shown | register E6; N14, N15 | | |
| E-8 | How strongly stewardship cost rises with the deficit is the first quantity to measure. | argued from shown sensitivity | register §5 | | |

## Summary and sign-off

| Field | Entry |
|---|---|
| Items not reviewed | |
| Errors found (item IDs) | |
| Overall assessment | |
| I attest that I reviewed the items marked above at the commit stated | yes / no |
| Signature (name or system identity) and date | |
