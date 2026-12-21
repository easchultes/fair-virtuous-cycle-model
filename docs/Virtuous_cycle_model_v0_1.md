<!--
SPDX-FileCopyrightText: 2026 Erik Schultes
SPDX-License-Identifier: CC-BY-4.0
-->
<!--
AUTHOR: Erik Schultes (ORCID: 0000-0001-8888-635X)
SESSION: Making MAC FAIR/Article - NSD
DATE: 2026-12-20
REPOSITORY: https://github.com/easchultes/fair-virtuous-cycle-model
SOURCE_SESSION: https://claude.ai/chat/50424baf-2a34-4b68-9830-d281d1adf16c (identifier of the originating chat; access restricted to the author)
CREATED_AT: P/R117
DESCRIPTION: Core (pre-registered) model of the virtuous and vicious cycles of Figure 1 in the Scientific Data commentary: translation, equations, analysis and verdict (tasks T0 to T4 of prompt v0.2). Extensions not yet run.
STATUS: v0.1, core only; superseded by Virtuous_cycle_model_v0_2.md (21 Dec), kept for the record.
LICENCE: text CC BY 4.0; code (virtuous_cycle_model.py) Apache 2.0.
FAIA: AI-assisted (Claude Opus 5.5, Anthropic). Translation, model, code, computation and drafting by the AI under the author's direction; not yet checked by the author.
-->

# A minimal model of Figure 1: the pre-registered core

**Status.** All parameters are dimensionless and uncalibrated. The model establishes the qualitative structure implied by the submitted Figure 1 and text (14 November 2026); its time courses are not forecasts. Claims are graded *shown* (computed or derived here, within the model), *argued* (reasoned, not computed) or *expected* (not yet tested).

## 1. What was pre-registered

The submitted Figure 1 has eight nodes and twelve signed links. Three reinforcing loops pass through one node, the verifiability deficit: R1 (deficit → cost of stewardship + → adoption − → deficit −), R2 (deficit → non-FAIR AI output + → deficit +) and R3 (deficit → FAIR AI output − → deficit −). Agreement acts on three links: it moderates the effect of AI capability on cost, raises adoption (solid line) and is the condition for FAIR AI output (dotted). AI capability also acts on agreement (±). Undetectable AI error is an end node. The submitted legend states that R1 and R2 rest on evidence for their individual links and that their closure into loops is argued; R3 is conjectured. The text names one mechanism, a correction asymmetry ("When output that is attributable at creation is found to be wrong, it can be traced and withdrawn together with what was derived from it"), and one condition ("Whether AI feeds R2 or R3 depends, we argue, on agreement").

Two features of the submitted figure matter below. No link runs from agreement to non-FAIR output (that link is in the v3 draft only), and no link drives the volume of AI output (AI capability acts only on cost and agreement).

## 2. Translation and equations

Every element and its source are listed in `virtuous_cycle_traceability_v0_1.json` (22 rows; tags P submitted, A assumption, L later). In summary:

- The deficit is the unverifiable share of two stocks, verifiable F and unverifiable S: D = 1 − f, with f = F/(F + S). Both stocks turn over at rate δ (assumption).
- Human records arrive at rate h; a fraction a (adoption, "FAIR at the source") enters F. Retrospective stewardship moves S to F at rate σa (text, R1 sentence).
- Cost K = (1 + κD)/(1 + αA): rising with the deficit, lowered by AI capability α only where agreement A exists (form assumed).
- Adoption a = ½(1 + A) ψ(K), with ψ decreasing in K and ψ(K₅₀) = ½.
- FAIR AI output y = mA r(f) enters F; non-FAIR AI output n = m r(1 − f) enters S. r is increasing with r(0) = 0, r(1) = 1. m is the scale of AI output relative to human output: an assumption, since the figure has no driver for it.
- Correction asymmetry: erroneous verifiable records are withdrawn at rate μ; unverifiable ones are not. The end node is the density of undetected error, E(f) = e[(1 − f) + f/(1 + c)].
- AI capability → agreement (±) is omitted; A is an exogenous parameter. The figure gives no balance between the two opposed effects.

With time in units of 1/δ, u the total stock in units of h/δ and s = σ/δ:

df/dτ = [(a − f) + y(1 − f) − n f]/u + s a (1 − f) − μ f (1 − f)

du/dτ = 1 + n + y − u − μ f u

Equilibria are the zeros of df/dτ on the u-nullcline; stability is from the Jacobian of the full two-variable system.

The diagram gives signs only, so each response (ψ, r) was taken from three monotone families: linear (L), saturating (M) and sigmoidal (H, Hill exponent 4). Reference values: κ = 3, α = 1, K₅₀ = 2, s = 0.1, μ = 0.05, θ = 0.5.

## 3. Results

**3.1 The figure permits two stable states but does not imply them (shown).** Each loop is a positive circuit, so the necessary condition for multiple equilibria is met: a positive circuit in the interaction graph is necessary for multistationarity (Thomas's rule¹, proved for special cases²⁻⁴ and in general⁵). Whether two stable states exist depends on the functional forms:

- Linear family with s = μ = 0: the fixed-point condition is the quadratic H(f) = a₀ + (a₁ − 1)f − m(1 − A) f(1 − f). It is convex, with H(1) ≤ 0, so for H(0) > 0 there is exactly one equilibrium (derived). Where clipped adoption gives a₀ = 0, f = 0 also becomes an equilibrium; with s = μ = 0, sampling found no bistable case of this kind.
- Random sampling of 3,000 parameter sets per family, over one to two decades per parameter:
  - linear: 3 bistable cases, all at the corner f = 0, where clipped adoption falls to zero (a kink);
  - saturating: none;
  - sigmoidal: 461 (15%).
- The same holds on the (A, m) grid: linear and saturating forms give no bistable cell.

A threshold therefore requires responses that switch steeply, for example adoption collapsing once cost passes a level, or AI output becoming verifiable only once most of its inputs are. That is a substantive assumption, which the commentary does not state.

**3.2 Bistability needs R2 and R3 together (shown, sigmoidal family).** Ablation at m = 4, A = 0.6:

| Removed | Equilibria |
|---|---|
| none (full core) | 0.078, 0.583 (threshold), 0.938 |
| R2 (non-FAIR output) | 0.938 only |
| R3 (FAIR output) | 0.077 only |
| R1 closure (κ = 0) | 0.250, 0.508 (threshold), 0.940 |
| retrospective stewardship | 0.050, 0.613 (threshold), 0.932 |
| withdrawal (μ = 0) | 0.082, 0.568 (threshold), 0.941 |

At m = 1, removing the R1 closure also removes bistability. The threshold is set by the competition between R2 and R3, which the legend states ("each turn of one loop works against the other"). R1 contributes only where AI output is small.

**3.3 Agreement moves the threshold (shown).**
- m = 1: the bistable window is A ∈ [0.500, 0.645]. Below it only the slop state exists; above it only the verifiable state. At A = 0.6 the states are 0.223 and 0.853, with threshold 0.488.
- m = 4: the window is A ∈ [0.365, 1.000]. The threshold falls from about 0.76 at the fold to 0.328 at A = 1. **The slop state survives full agreement (f = 0.208 at A = 1).**

The cause is structural. In the submitted figure agreement strengthens R3 but does not weaken R2, so large non-FAIR AI output sustains the deficit whatever the agreement.

![Regime maps](vc_fig1_phase_core.png)

Figure 1. Regime maps of the core model, sigmoidal family, reference parameters. (a) Agreement A against AI output scale m. (b) A against AI capability α at m = 4. Regions: slop only (one stable state, f < 0.5), bistable, verifiable only (one stable state, f > 0.5). Linear and saturating families give no bistable cell on the same grids.

![Bifurcation diagrams](vc_fig2_bifurcation.png)

Figure 2. Equilibrium verifiable share f against agreement A at m = 1 (a) and m = 4 (b). Stable states are solid, the threshold f* is dashed, and the dotted line marks an illustrative present share of 0.02 (not a measurement).

**3.4 AI capability lowers the agreement needed (shown).** At m = 4, the lowest A at which a verifiable state exists falls from 0.46 (α = 0.1) to 0.30 (α = 20). A verifiable-only region appears for α of about 1 to 2 and above, at A of about 0.7 and above (Figure 1b). In the core, AI capability acts only through cheaper stewardship (R1), and only where agreement exists.

**3.5 From an illustrative present state, the system stays in the slop basin (shown, conditional on parameters).** At m = 4, starting at f = 0.02, f settles at 0.021, 0.078 and 0.161 for A = 0.2, 0.6 and 0.9. Starting at f = 0.6, it settles at 0.021, 0.938 and 0.988 (Figure 3). In the bistable range, the starting point decides the outcome.

![Time courses](vc_fig3_timecourses.png)

Figure 3. Verifiable share f over time (turnover times) at m = 4, for A = 0.2, 0.6 and 0.9, starting at 0.02 (solid) and 0.6 (dashed). Uncalibrated; shows basins, not a forecast.

**3.6 The stated mechanism lies on no loop (shown).** The correction asymmetry withdraws erroneous verifiable records, so it removes F and slightly raises the threshold: at m = 4, A = 0.6, f* = 0.568, 0.583 and 0.622 for μ = 0, 0.05 and 0.2. Its benefit appears only in the end node. With error rate e = 0.05 and correction rate c = 1, undetected error density is 0.048 in the slop state and 0.027 in the verifiable state. Undetectable error feeds nothing back in the submitted figure. The asymmetry therefore explains why the verifiable state is better, not why the system would move towards it.

**3.7 Two calibration notes (argued).**
- Without AI output (m = 0) the human-only system sits at f = 0.092 (A = 0.2) or 0.739 (A = 0.6). The second is high for any present-day share, so the adoption parameters are optimistic.
- In the linear family at A = 1, the R2 and R3 terms cancel exactly (s = μ = 0). This is an artefact of symmetric forms and is not interpreted.

## 4. Verdict on the core (T4)

1. **Does the pre-registered structure produce bistability?** Only under sigmoidal responses (shown). The figure allows it; it does not imply it. The steepness of the responses is a hidden assumption of the conjecture, and it should be stated as such.
2. **Does agreement move the threshold?** Yes (shown): it opens the bistable window and lowers f*. When AI output is large, it cannot remove the slop state.
3. **Is there a failure region?** Yes (shown):
   - low agreement at any AI output scale (slop only);
   - large AI output at any agreement (the slop state persists);
   - in diagram terms, R2 cannot be weakened by any lever in the submitted figure.

**Missing ingredients, as diagnosed.**
- (i) A link by which agreement, or anything else, weakens R2. This is E1, the v3 link Agreement → non-FAIR output (−).
- (ii) A feedback from verifiability or error to what is produced or consumed. Without one, the correction asymmetry, the commentary's stated mechanism, cannot act on the loops. This is E3 (admission policy with a starvation cost) or E5 (filtering asymmetry).
- (iii) A driver for the volume of AI output. m is an assumption: the link from AI capability to the outputs was dropped from Figure 1 for layout (gap 1 of the November CLD analysis, tag I).

**Proposed order of extensions:**
1. E1;
2. a new E7, AI capability → output volume (tag I);
3. E3;
4. E5;
5. E4;
6. E2;
7. E6, the two-community model, only if the single-world results justify it.

## 5. Limits

- Single-world, mean-field model: heterogeneity between communities is deferred (E6).
- All parameters are uncalibrated. The results are about structure: which elements are necessary, and which way thresholds move.
- A is exogenous; the ± effect of AI on agreement is omitted.
- The references for Thomas's rule were checked against their bibliographic records and abstracts (21 December 2026); full texts were not reread.

Files: `virtuous_cycle_model.py` (reproduces the equilibria, ablation and threshold values of §3.2, §3.3 and §3.6; the sampling counts, regime maps, time courses and error values were computed in the analysis session), `virtuous_cycle_traceability_v0_1.json`, figures `vc_fig1_phase_core.png`, `vc_fig2_bifurcation.png`, `vc_fig3_timecourses.png`.

## References

1. Thomas, R. On the relation between the logical structure of systems and their ability to generate multiple steady states or sustained oscillations. Book chapter, pp. 180–193 (Springer, 1981; volume title to be confirmed from the DOI record). https://doi.org/10.1007/978-3-642-81703-8_24
2. Plahte, E., Mestl, T. & Omholt, S. W. Feedback loops, stability and multistationarity in dynamical systems. *J. Biol. Syst.* **3**, 409–413 (1995). https://doi.org/10.1142/S0218339095000381
3. Snoussi, E. H. Necessary conditions for multistationarity and stable periodicity. *J. Biol. Syst.* **6**, 3–9 (1998). https://doi.org/10.1142/S0218339098000042
4. Gouzé, J.-L. Positive and negative circuits in dynamical systems. *J. Biol. Syst.* **6**, 11–15 (1998). https://doi.org/10.1142/S0218339098000054
5. Soulé, C. Graphic requirements for multistationarity. *ComPlexUs* **1**, 123–133 (2003). https://doi.org/10.1159/000076100
