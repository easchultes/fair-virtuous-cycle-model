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
CREATED_AT: P/R122
DESCRIPTION: Register of declared extensions to the core model of Figure 1 (virtuous and vicious cycles), the scenario ladder for a later white paper, and decisions taken; one row per extension, updated as each is run.
STATUS: v0.4 (21 Dec); core, E1, E7, E3 and E8 run (figures vc_fig4 to vc_fig6); definition of f adopted; E9 and E10 candidates; E6 next.
-->

# Virtuous cycle model: extension register

Companion to `Virtuous_cycle_model_v0_1.md` (core, T0 to T4) and `virtuous_cycle_traceability_v0_1.json`. All parameters are dimensionless and uncalibrated. Results are graded *shown* (computed here), *argued* or *expected* (not yet computed).

## 1. Extensions

Source tags: P submitted (14 Nov 2026); I internal analysis before submission; R revision draft; L later (December); A assumption.

| ID | Extension | Tag | Term added | Status | Result | Result depends on it? |
|---|---|---|---|---|---|---|
| core | Submitted Figure 1 and text only | P | see note | run | Bistable only under sigmoidal responses; threshold set by R2 against R3; at large AI output (m = 4) the slop state survives full agreement (f = 0.208 at A = 1); stated correction asymmetry lies on no loop (shown) | n/a |
| E1 | Agreement → non-FAIR output (−) | R | n = m(1 − λA) r(D) | run | At m = 4: full agreement now removes the slop state; verifiable-only from A = 0.80 (λ = 0.5) or 0.64 (λ = 1); threshold at A = 0.6 falls from 0.583 to 0.320 (λ = 1); bistable range persists (0.34 to 0.63 at λ = 1); still needs sigmoidal responses; 6 of 1,500 linear samples bistable, not yet inspected (shown) | To be tested by ablation in the final model |
| E7 | AI capability → AI output volume | I | m = α (linear, assumption) | run (21 Dec, P/R125) | AI capability acts twice: through cheaper stewardship where agreement exists, and through the volume of both outputs. The agreement needed for a verifiable-only outcome is non-monotone in α. Without E1: least A = 0.590 at α = 1.77; A = 0.82, 0.645, 0.59, 0.86 at α = 0.5, 1, 2, 5; no verifiable-only region at α ≥ 10. With E1: least A = 0.415 at α = 2.77; A = 0.68, 0.51, 0.43, 0.455, 0.54, 0.645 at α = 0.5, 1, 2, 5, 10, 20. The lowest A at which a verifiable state exists falls steadily (0.98 at α = 0.1; 0.14 to 0.15 at α = 20), so the bistable range widens with α: more capable AI makes the outcome depend more on the starting state (shown; figure vc_fig4_E1_E7.png) | To be tested by ablation |
| E3 | Admission policy for AI work, on base core + E1 (λ = 1) + E7 (m = α). A share P of AI work follows the policy: S1, verifiable inputs where available, otherwise fall back to unfiltered work (labelled output, no blocking); S2, as S1 but output passes the checks with probability ω = 0.5 (assumption for citation-based auditability); S3, strict inputs with conversion on read (missing inputs converted; ν records per unit of work added to the shared record); S3x, strict inputs without conversion (work without verifiable inputs is not done). Separately, a world-level output filter p_out refuses non-FAIR AI output | L | Y, N per unit work by policy; transfer ν M P (1 − f) from S to F | run (21 Dec, P/R126) | Critical share P that tips the system from f = 0.02 (S3, strict + conversion): at A = 0, 0.2, 0.4: 0.62, 0.42, 0.14 (α = 1); 0.36, 0.17, 0.02 (α = 4). S3x (starvation) at A = 0.2: 0.94 (α = 1), 0.40 (α = 4): works mainly by withholding AI output when verifiable inputs are scarce. S1 at A = 0.2: none (α = 1), 0.56 (α = 4); at A = 0.4: 0.51, 0.07. S2 at A = 0.2: none; at A = 0.4, α = 4: 0.19. Output filter alone (P = 0): critical p_out 0.78 (α = 4, A = 0.2); none at α = 1 for A ≤ 0.2. Shared residue: S3 critical P at α = 4, A = 0.2 falls from 0.24 (ν = 0, conversion kept private) to 0.14 (ν = 1); at α = 1 from 0.58 to 0.33. Labelling (S1) has no dynamic effect in a two-stock model, since labelled content is in S like unlabelled (argued, by construction) (shown unless stated) | Conversion is free here (cost in E8); mean-field: outputs of strict users enter the common record; if outputs are also private, the effect needs E6 |
| E8 | Adoption of strict use (S3) set by value against conversion cost, quasi-static (assumption): among the share Pmax of AI work that requires auditability, P = Pmax / (1 + exp(−(v − K)/w)), with K = K0 (1 − f)/(1 + α) (only unconverted inputs cost; AI-assisted minting lowers the cost), v = 1, w = 0.1 (spread across users); base core + E1 + E7 + S3, A = 0.2 | L | P(f) | run (21 Dec, P/R133) | Tipping from f = 0.02 needs two conditions. (i) Market: Pmax must exceed the E3 critical share, which sets a minimum AI capability: tipping first appears between α = 2.1 and 3.8 (Pmax 0.2), 1.0 and 2.1 (Pmax 0.3), 0.5 and 1.0 (Pmax 0.5); below it, cheap conversion does not help. (ii) Cost: the first conversion must nearly pay: K(0)/v up to 1.42 (w = 0.1), 1.2 (w = 0.02), 1.67 (w = 0.3); heterogeneity among users relaxes the entry condition. A new reinforcing loop R4 (more verifiable records, cheaper conversion, more strict use) creates an adoption barrier: for K(0)/v from about 1.4 to 4.7 (Pmax 0.3), a verifiable state exists but is not reached from today (shown; figure vc_fig6_E8_adoption.png). Inside the barrier, a temporary push (subsidised conversion, a pioneer) should suffice, since the high state is self-sustaining (expected; not yet simulated) | To be tested by ablation; adoption is quasi-static and w stands in for heterogeneity of v and K |
| E6 | Two communities: regulated (strict, from the start) inside an unfiltered world | L | coupling ε; private or shared converted records | planned (brought forward) | Boot-up phase: finite or permanent (expected) | |
| E5 | Filtering asymmetry (verify once, filter cheaply) | L | | planned | | |
| E4 | Minting cost decreasing in model quality | L | c(q) = c₀ g(q) | planned | | |
| E2 | Balancing loops B1 to B3 | I | saturations | planned | | |
| E9 | Metadata ladder L0 (none), L1 (human-readable), L2 (FAIR, not FDO), L3 (FDO), with content provenance asserted, inferred or unknown; AI and deterministic processes move records up (inference flagged) or down (metadata stripped) | L | stocks by level; transition rates | candidate | Tests whether AI inference alone can raise f | |
| E10 | Agreement split into publication (resolvable enabling resources, no coordination) and convergence (collective choice, FIP); agreement moved off the FAIR-output term and onto reuse cost and output quality | L | A_pub, A_conv | candidate | Tests the revision implied by decision 2a | |

## 2. Scenario ladder (for the white paper)

| Scenario | Policy | Model setting |
|---|---|---|
| S0 | No filter | Core: no input or output filter |
| S1 | FDO where possible, anything where necessary | Inputs preferred by verifiability; unverified parts of the output labelled. Labelled content counts as unverifiable (in S) but is filterable: labelling acts on what filters can exclude (E3, E5), not on f (corrected 21 Dec; the P/R122 proposal to count it as verifiable was inconsistent with Box 1) |
| S2 | Citation-based auditability | Sources named but not persistent or machine-actionable; intermediate filter strength |
| S3 | Strict FDO in and out, with pre-analysis FAIRification | Strict filters, conversion on read, v against K (due-diligence pilot scenario) |

## 3. Decisions and findings recorded

1. **Pre-registration.** The core uses only the submitted Figure 1 and text; every later element is declared and tagged (prompt v0.2).
2. **Verifiability is not agreement.** Under the 6 December definition, verifiability (identity, origin, producers, sources, reuse conditions machine-determinable) can be provided by minting an np-FDO without community agreement on vocabularies; agreement is needed for interoperability. The submitted text makes agreement the condition for FAIR AI output.
2a. **Definition of f (adopted 21 Dec, P/R125).** Verifiability remains the hub concept. Conceptually, f is the verifiable share in the sense of Box 1 of the submitted text (data carry "the identity, provenance and conditions of use that would let people and machines verify them"; to verify is to check identity, sources and provenance, not to establish truth). Operationally, f is the share of records that pass the deterministic np-FDO checks (identifier resolves, signature validates, creator, sources, time, AI involvement and licence present with content) with the provenance of their content asserted. Three levels are kept apart: verifiable (measured by the checks: FDO share), verified (a recorded check: attestation share), true (not claimed). Records stating that content provenance is unknown are labelled content in S. Inferred provenance counts as verifiable only after a recorded verification act (strict default); the alternative is tested in E9. The FDO share is a lower bound on f (verifiable non-FDO metadata is not counted); hollow records are guarded against by requiring field content and by the attestation share. Agreement acts on reuse and interoperability, not on f; moving agreement off the FAIR-output term of the core is tested in E10.
3. **Due-diligence pilot scenario (anonymised).** A consultancy considering a pilot will use AI only if its findings are auditable. The FDO route is therefore compared with no AI (17 h per report, illustrative target), not with AI without FDOs; v = 9 h per report (targets for a pilot not yet commissioned). Adoption condition: conversion time K, including human checking of minted FDOs, below 9 h from the first report. Reuse of recurring public documents lowers K over successive reports; it is not required for adoption.
4. **Pilot design (proposed).** Three arms: no AI; AI with citation-based auditability; AI with FDOs via the MCP FAIR Endpoint. Record report, conversion and audit hours separately, and conversion hours per report over successive reports.
5. **Strict output filter in the core.** Discarding non-FAIR output removes the slop basin but leaves f low without agreement (0.03 to 0.09); minting all AI output as FDOs gives f of 0.46 to 0.73 at A = 0, which lies outside the core assumptions (shown, P/R118).

## 4. Open items

- References for Thomas's rule verified against bibliographic records (21 Dec 2026); listed in the note.
- Inspect the six linear-family bistable samples under E1.
- E7 uses m = α (output volume proportional to capability); a saturating volume would weaken the high-α result and should be tested.
