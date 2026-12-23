<!--
SPDX-FileCopyrightText: 2026 Erik Schultes
SPDX-License-Identifier: CC-BY-4.0
-->
<!--
AUTHOR: Erik Schultes (ORCID: 0000-0001-8888-635X)
SESSION: Making MAC FAIR/Article - NSD
DATE: 2026-12-21
REPOSITORY: https://github.com/easchultes/fair-virtuous-cycle-model
SOURCE_SESSION: https://claude.ai/chat/50424baf-2a34-4b68-9830-d281d1adf16c (identifier of the originating chat; access restricted to the author)
CREATED_AT: P/R142
DESCRIPTION: Consolidated note on the dynamical model of Figure 1 (virtuous and vicious cycles): pre-registered core, declared extensions E1, E7, E3, E8, E6 and E2, combined model, sensitivity and ablation, and what the results do and do not support.
STATUS: v0.2; supersedes v0.1 (core only), which is kept for the record. Numbers as at commit 925dabc. Corrected 22 Dec 2026 (session Making MAC FAIR/White paper - FAIR AI ecosystems, P/R002 to P/R008): §2.1 item 1, §3.5, §5 items 2 and 6, reference 1. Not yet checked by the author (review/REVIEW_TEMPLATE.md).
LICENCE: text CC BY 4.0; code Apache 2.0.
FAIA: AI-assisted (Claude Opus 5.5, Anthropic). Model, code, computation and drafting by the AI under the author's direction; not yet checked by the author.
-->

# A dynamical model of the virtuous and vicious cycles of FAIR and AI

**Status.** All parameters are dimensionless and uncalibrated. The model tests which elements are needed for the outcomes the commentary describes, and in which direction thresholds move; its time courses are not forecasts. Claims are graded *shown* (computed or derived here, within the model), *argued* (reasoned, not computed) or *expected* (not yet tested). Every element carries a source tag: P submitted (14 November 2026), I internal analysis before submission, R revision draft, L later (December), A assumption. The register (`Virtuous_cycle_extension_register_v0_1.md`) holds the full row for each extension; this note states the argument.

## 1. Question and approach

Figure 1 of the submitted commentary conjectures that AI can drive the record of science towards one of two states: a verifiable state, sustained by a virtuous cycle, or a state dominated by unverifiable AI output ("slop"), sustained by a vicious one. Three reinforcing loops pass through one node, the verifiability deficit: R1 (deficit raises the cost of stewardship, lowering adoption), R2 (deficit feeds non-FAIR AI output) and R3 (verifiable inputs feed FAIR AI output). The text names agreement as the condition that decides which loop AI feeds.

The approach has two tiers (pre-registration, `Preregistration_virtuous_cycle_model_v0_2.md`):

1. **Core.** A translation of the submitted figure and text only, with three families of response function (linear, saturating, sigmoidal), because the figure gives signs, not forms.
2. **Extensions.** Declared one at a time, each traced to its source, each tested for whether a result depends on it.

The state variable is the verifiable share f = F/(F + S) of the record, defined operationally as the share of records that pass the deterministic npFDO checks with the provenance of their content asserted (register, decision 2a). Labelled content of unknown provenance stays in S. Agreement A acts on interoperability and reuse, not on f.

## 2. The core model

With time in turnover times, u the total stock and D = 1 − f:

df/dτ = [(a − f) + Y(1 − f) − N f + T]/u + s a (1 − f) − μ f (1 − f)

du/dτ = 1 + Y + N − u − μ f u

- Stewardship cost K = (1 + κD)/(1 + αA); adoption a = ½(1 + A) ψ(K), with ψ(K₅₀) = ½.
- FAIR AI output Y = mA r(f); non-FAIR AI output N = m r(1 − f); T is a conversion transfer (zero in the core).
- μ withdraws erroneous verifiable records (the correction asymmetry of the text).
- Reference values: κ = 3, α = 1, K₅₀ = 2, s = 0.1, μ = 0.05, sigmoidal responses with θ = 0.5, n = 4.

Each loop is a positive circuit, so the necessary condition for two stable states is met (Thomas's rule¹, proved in special cases²⁻⁴ and in general⁵). Whether they occur depends on the forms.

### 2.1 Core results (shown)

1. **Two stable states require threshold-type responses.** In 3,000 random parameter sets per family: sigmoidal 461 bistable (15%), saturating none, linear 3 (all at the corner f = 0, where clipped adoption has a kink). The script for this sample was not kept; a seeded resample with declared ranges (`review/check_numbers.py`, W40) gives 16.4%, none and none. The figure permits two states; it does not imply them.
2. **The threshold is set by R2 against R3.** Removing either loop removes bistability (m = 4, A = 0.6: full core 0.078, 0.583 (threshold), 0.938; without R2, 0.938 only; without R3, 0.077 only).
3. **Agreement opens the window but cannot close the slop basin at large AI output.** At m = 1 the bistable window is A ∈ [0.500, 0.645]; at m = 4 it is A ∈ [0.365, 1.000], and the slop state survives full agreement (f = 0.208 at A = 1). In the submitted figure, nothing weakens R2.
4. **The stated mechanism lies on no loop.** Withdrawal of erroneous verifiable records slightly raises the threshold (0.568, 0.583, 0.622 for μ = 0, 0.05, 0.2). It makes the verifiable state better (less undetected error); it does not move the system towards it.

Missing ingredients, as diagnosed: a link that weakens R2; a feedback from verifiability to what is produced or consumed; a driver for the volume of AI output. These set the order of the extensions.

![Regime maps of the core](../figures/vc_fig1_phase_core.png)

Figure 1. Regime maps of the core (sigmoidal family): (a) agreement against AI output scale; (b) agreement against AI capability at m = 4.

![Bifurcation diagrams of the core](../figures/vc_fig2_bifurcation.png)

Figure 2. Equilibrium verifiable share against agreement at m = 1 and m = 4. The dotted line marks an illustrative present share of 0.02 (not a measurement).

## 3. Extensions

### 3.1 E1: agreement weakens non-FAIR output (R)

N = m(1 − λA) r(1 − f). At m = 4, full agreement now removes the slop state; a verifiable-only outcome begins at A = 0.80 (λ = 0.5) or 0.64 (λ = 1). The threshold at A = 0.6 falls from 0.583 to 0.320 (λ = 1). Bistability still requires threshold-type responses (shown).

### 3.2 E7: AI capability drives output volume (I)

m = α (linear, assumption). Capability acts twice: through cheaper stewardship where agreement exists, and through the volume of both outputs. With E1, the agreement needed for a verifiable-only outcome is least (A = 0.415) at α = 2.77 and rises on either side; the bistable range widens with α, so more capable AI makes the outcome depend more on where the record starts (shown). The rise at high α depends on volume growing linearly with capability; with saturating volume the least A levels off at 0.30 to 0.40 (shown).

![E1 and E7](../figures/vc_fig4_E1_E7.png)

Figure 3. Effect of E1 and E7 on the regime map.

### 3.3 E3: admission policy for AI work (L)

A share P of AI work follows a policy; the rest is unfiltered. The critical share that tips the system from f = 0.02 (shown):

| Policy | α = 1, A = 0.2 | α = 4, A = 0.2 | α = 4, A = 0.4 |
|---|---|---|---|
| S3: strict inputs, conversion on read | 0.42 | 0.17 | 0.02 |
| S3x: strict inputs, no conversion | 0.94 | 0.40 | |
| S1: verifiable where possible, else anything | none | 0.56 | 0.07 |
| Output filter alone (P = 0), critical p_out | none | 0.78 | |

- Conversion on read is what makes strict use effective: S3x works mainly by withholding AI output when verifiable inputs are scarce.
- Shared conversion matters: at α = 4, A = 0.2 the S3 critical share is 0.24 if converted records stay private (ν = 0) and 0.14 if all enter the shared record (ν = 1).
- Labelling alone has no dynamic effect in a two-stock model, since labelled content is in S (argued, by design). Labels that are used to filter do have one: see extension E5 in the register (23 Dec).

![E3 policies](../figures/vc_fig5_E3_policies.png)

Figure 4. Critical share of AI work under each admission policy.

### 3.4 E8: adoption of strict use set by value against conversion cost (L)

Among the share Pmax of AI work that requires auditability, P = Pmax/(1 + exp(−(v − K)/w)), with conversion cost K = K₀(1 − f)/(1 + α): only unconverted inputs cost, and AI-assisted minting lowers the cost. Tipping from f = 0.02 needs two conditions (shown):

1. **Market:** Pmax must exceed the E3 critical share. This sets a minimum AI capability (between α = 1.0 and 2.1 at Pmax = 0.3).
2. **Entry:** the first conversion must nearly pay: K(0)/v up to 1.36 to 1.42 at w = 0.1 (α = 4 to 8). A wider spread of value and cost among users (larger w) relaxes this.

A new reinforcing loop, R4 (more verifiable records, cheaper conversion, more strict use), creates an **adoption barrier**: for K(0)/v from about 1.4 to 4.7 (Pmax = 0.3), a verifiable state exists but is not reached from today.

![E8 adoption](../figures/vc_fig6_E8_adoption.png)

Figure 5. Adoption of strict use: entry condition and adoption barrier.

### 3.5 E6: two coupled communities and a time-limited push (L)

A regulated community R (10% of production, all AI work strict) is coupled to the world W through consumption (shown):

- R sustains a high share on its own (f_R = 0.86 to 0.99), whatever share of its inputs it draws from W.
- R alone barely moves W (f_W at most 0.144). W tips only when it draws at least 0.28 (shared conversions) or 0.31 (private) of its use from R: R must be used far beyond its size, as an authoritative source.
- A **time-limited push** (adoption held at Pmax with conversion free) crosses the E8 barrier if it lasts at least 0.75, 1.25, 2.25, 3.0 and 4.5 turnover times for K(0)/v = 1.6, 2, 3, 4 and 6. A half-strength push, below the critical share, fails for K(0)/v of 1.7 and above (up to 40 turnover times tested); at 1.6, the lower edge of the barrier, it succeeds after 7 turnover times. Away from that edge the push must exceed the critical share; its length then grows with the cost gap.

![E6 communities and push](../figures/vc_fig7_E6_communities.png)

Figure 6. Two coupled communities, and the minimum duration of a push.

### 3.6 E2: balancing loops (I)

Three quasi-static, saturating loops from the November CLD analysis (shown):

| Loop | Core, m = 4, A = 0.6 | Combined A* (without strict use) | E8 barrier case |
|---|---|---|---|
| none | 0.078 / 0.583 / 0.938 | 0.15 (0.43) | 0.089 / 0.512 / 0.875 |
| B1 regulation, 0.5 | 0.938 only | 0.07 (0.32) | 0.875 only |
| B2 stewardship market, 0.3 | 0.283 / 0.469 / 0.940 | 0.07 (0.34) | 0.261 / 0.461 / 0.881 |
| B3 capacity limit, 1 | 0.064 / 0.721 / 0.853 | 0.29 (0.55) | 0.074 / 0.568 / 0.823 |
| B3 capacity limit, 3 | 0.049 only | 0.47 (0.75) | 0.057 only |

- B1 (visible slop triggers provenance requirements) and B2 (a market for stewardship that grows with the deficit) raise the slop state, narrow the bistable range and roughly halve A*; B1 at 0.5 dissolves the adoption barrier. Regulation that marks AI origin without sources has no effect here, by design; its effect through filtering is tested in E5 (register, section 5, item 9).
- B3 (stewardship cost rising with the verifiable share) works the other way: it lowers the verifiable state, raises A* and, when strong, removes the verifiable state.
- All three respond without delay to today's deficit, which overstates B1 and B2 now.

![E2 balancing loops](../figures/vc_fig9_E2_balancing.png)

Figure 7. Core equilibria against agreement, without and with each balancing loop.

## 4. The combined model: sensitivity and ablation

Combined model: core + E1 (λ = 1) + E7 + E3 (S3) + E8 (Pmax = 0.3, w = 0.1, ν = 0.5). Measure: A*, the least agreement at which the system tips from f = 0.02. References: near the boundary (α = 2, K(0)/v = 1; A* = 0.15) and easier (α = 4, K(0)/v = 0.4; A* = 0.06). All shown.

| Removed or changed | A* near boundary | A* easier |
|---|---|---|
| nothing | 0.15 | 0.06 |
| strict use (P = 0) | 0.43 | 0.43 |
| E1 | 0.19 | 0.08 |
| E7 (m = 1) | 0.21 | 0.14 |
| R1 closure (κ = 0) | 0 | 0 |
| linear responses | 0.15 | 0.05 |
| saturating responses | 0.23 | 0.15 |

- **Strict use is the dominant lever.** No other removal raises A* by more than 0.08.
- **The policy result does not rest on steep responses**: linear responses give the same A*. Bistability and the adoption barrier do.
- **R1 works against tipping everywhere**: a stewardship cost that rises with the deficit is what holds the system in the slop basin.
- **Most sensitive parameters:** AI capability α, the cost scale of adoption K₅₀, the rise of cost with the deficit κ, conversion cost K₀, the share of AI work requiring auditability Pmax, and shared conversion ν. These are the calibration priorities.

![Sensitivity and ablation](../figures/vc_fig8_sensitivity_ablation.png)

Figure 8. Sensitivity of A* to each parameter, and ablation of model elements.

## 5. What the model supports

Each statement holds within the model and its assumptions (§6).

1. **The virtuous cycle is reachable, but the submitted figure alone does not show it (shown).** In the core, the slop state persists at large AI output whatever the agreement. A route to the verifiable state needs a mechanism the submitted figure lacks: either agreement that weakens non-FAIR output (E1), or, far more strongly, a share of AI work that admits only verifiable inputs and converts the rest on read (E3).
2. **Strict commitment needs far fewer adopters than softer rules, and with some agreement a minority suffices (shown).** Strict use by 17% to 42% of AI work tips the system at A = 0.2 (α = 4 and 1), and by 2% to 14% at A = 0.4. Without any agreement (A = 0) it takes 36% to 62%, so a minority is not always enough; a regulated community of 10% sustains itself and tips the world if the world draws at least 28% of its use from it. Partial measures need larger shares or never suffice at A = 0.2: verifiable inputs where possible (S1) needs 56% at α = 4 and fails at α = 1, an output filter alone needs 78% or fails, and labelling has no effect by design.
3. **Conversion, and sharing what is converted, carry the effect (shown).** Strict inputs without conversion work by starvation; conversion kept private needs a larger committed share.
4. **Adoption faces an entry condition and a barrier that a push can cross (shown).** A temporary subsidy of conversion suffices if it exceeds the critical share and lasts long enough; the verifiable state then sustains itself.
5. **Pressure created by slop helps; review capacity hurts (shown, quasi-static).** Regulation requiring provenance and a market for stewardship both lower the agreement needed. A capacity limit is the one mechanism found that can remove the verifiable state. Machine-checkable records reduce the human review load that such a limit represents (argued).
6. **Agreement is secondary to commitment (shown).** Without strict use, A* is 0.25 to 0.40 higher in every case tested: 0.25 to 0.28 near the boundary, with and without balancing loops; 0.37 at the easier reference; and 0.28 to 0.40 over both references with linear or saturating responses. This holds without filtering of marked content; where marked content is filtered (E5, 23 Dec), the rise is 0.15 to 0.37.

What the model does not support:

- **The FDO as such.** f counts records that pass deterministic checks of identity, sources, provenance and conditions of use. npFDOs are one implementation; the model does not distinguish them from any other record type that passes the same checks. A case for FDOs specifically rests on whether other implementations can pass those checks at comparable cost, which is outside the model.
- **Budgets or their size.** The model has no budget variable. It shows the shape a successful intervention must have (above the critical share; long enough for the cost gap), not what it would cost.
- **Timing or probabilities.** No parameter is calibrated; the present share 0.02 is illustrative.

## 6. Assumptions and limits

- Mean-field, single record per community; A is exogenous; the ± effect of AI on agreement is omitted.
- Response forms are chosen from three monotone families; bistability and the barrier depend on threshold-type forms.
- Adoption and the balancing loops are quasi-static (no delays). Real regulation and markets lag.
- Conversion is cost-free in E3 and E6; its cost enters only through E8.
- Output volume grows linearly with capability (E7); the high-capability penalty disappears with saturating volume.
- Coupling between communities is through consumption only.
- Candidate extensions not yet run: E4 (minting cost decreasing with model quality), E9 (metadata ladder), E10 (agreement split into publication and convergence).

## 7. Reproduction

`model/virtuous_cycle_model.py --section all` reproduces the core and every extension; `figures/make_figures.py` redraws Figures 1 to 9 (about 4 minutes); `review/check_numbers.py` reruns the numbers cited in the review template and the white paper (71 checks, about two minutes). Requirements are pinned in `requirements.txt`.

## References

1. Thomas, R. On the relation between the logical structure of systems and their ability to generate multiple steady states or sustained oscillations. *Springer Series in Synergetics* **9**, 180–193 (1981). https://doi.org/10.1007/978-3-642-81703-8_24
2. Plahte, E., Mestl, T. & Omholt, S. W. Feedback loops, stability and multistationarity in dynamical systems. *J. Biol. Syst.* **3**, 409–413 (1995). https://doi.org/10.1142/S0218339095000381
3. Snoussi, E. H. Necessary conditions for multistationarity and stable periodicity. *J. Biol. Syst.* **6**, 3–9 (1998). https://doi.org/10.1142/S0218339098000042
4. Gouzé, J.-L. Positive and negative circuits in dynamical systems. *J. Biol. Syst.* **6**, 11–15 (1998). https://doi.org/10.1142/S0218339098000054
5. Soulé, C. Graphic requirements for multistationarity. *ComPlexUs* **1**, 123–133 (2003). https://doi.org/10.1159/000076100
