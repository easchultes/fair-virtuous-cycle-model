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
DOCUMENT_TYPE: pre-registration (study design), formerly the drafting prompt Prompt_virtuous_cycle_model_v0_2.md
REGISTRATION_STATUS: written 2026-12-20, before any model was built, and held in the author's project; first public timestamp is this repository's initial commit (6a890b6, 2026-12-21), made after the core results existed. It is therefore a declared design, not an independently time-stamped pre-registration. The structure it pre-registers (Figure 1 and text) carries the earlier, external timestamp of the manuscript submission (2026-11-14).
CREATED_AT: P/R115
DESCRIPTION: Prompt v0.2 for a minimal dynamical model of the virtuous and vicious cycles in the Scientific Data commentary: a pre-registered core from the submitted Figure 1 and text, then declared extensions one at a time, with a traceability table throughout.
STATUS: v0.2; supersedes Prompt_virtuous_cycle_model_v0_1.md (2026-12-18).
-->

# Prompt: a minimal model of the virtuous cycle (v0.2)

Session Logger continues; index each exchange in the running P/R### sequence.

## Purpose

The submitted commentary states the virtuous cycle (R3) as a conjecture, names the vicious cycle it opposes (R2, AI slop), gives one mechanism (attributable output can be traced and withdrawn with its derivatives; unattributable error accumulates) and one condition ("Whether AI feeds R2 or R3 depends, we argue, on agreement"). Figure 1 fixes the structure as a signed causal loop diagram. The task is to turn that structure into a minimal mathematical model and establish its qualitative behaviour: whether it implies two attracting states separated by a threshold, which parameters move the threshold, and therefore where intervention has leverage and where it has none. The question is not whether the cycle will happen. A parameter region in which the virtuous cycle fails is as much a result as one in which it succeeds, and a core model that cannot produce a threshold is a finding about the commentary.

## Design: pre-registered core, then declared extensions

1. **Core.** Built only from elements of the submitted manuscript (Figure 1 and text, 14 November 2026), plus functional forms that the diagram leaves open, each declared as an assumption.
2. **Diagnosis and pause.** The core result is reported with a diagnosis of what, if anything, prevents a threshold or a failure region. The author confirms the order of extensions before they are run.
3. **Declared extensions.** Added one at a time. Each is declared (term, source, tag) before it is run, compared with the core, and ablated in the final model to show whether the result depends on it.

No element may enter the model silently. An element added to obtain a result is an extension and is reported as one.

## Inputs and their source tags

| Tag | Meaning | Inputs |
|---|---|---|
| **P** | Pre-registered: submitted 14 Nov 2026 | Submitted manuscript (`Schultes_FAIR_AI_SciData_2026-11-14.pdf`; markdown export `FAIR_data_management_and_stewardship_in_the_age_of_AI.md`), its Figure 1 and legend as submitted |
| **I** | Internal analysis written before submission, not published | `Figure1_CLD_analysis_v0_1.md` (11 Nov): loop inventory, leverage table, gaps, candidate balancing loops B1 to B3 |
| **R** | Revision draft | Figure 1 v3 and legend v3 (24 Nov): numbered levers; dotted link Agreement → AI output, non-FAIR (−) |
| **L** | Later concepts (December) | Metric of 6 December (FDO share of the record, with FAIA-flag coverage and the share of records carrying a human attestation or a check); stipulative definitions (*verifiable*, *verifying*, *filtering*, *slop*); the filtering asymmetry; admission policy; minting cost |

## Tasks, in order

**T0. Traceability table (maintained throughout).** One row per model element: node, link, sign, mechanism, functional form, parameter, initial condition. Fields:

- `element_id`; `element` (symbol and plain name); `role` (stock, flow, parameter, function, output variable);
- `source_locus` (Figure 1 node or link, or manuscript section and sentence, quoted briefly); `source_tag` (P, I, R, L, or A for an assumption with no source);
- `evidence_grade` as drawn in Figure 1 (solid: evidenced; dashed: argued or expected; dotted: proposed or conjectured), where applicable;
- `model_term` (where it enters the equations); `tier` (core or extension E1 to E6);
- `necessary_for_result` (filled after ablation: yes, no, not tested).

Deliver the table in the note and as `virtuous_cycle_traceability_v0_1.json`, so that it can later be processed with the citation warrant records.

**T1. Translation of the submitted Figure 1.** Map every node to a stock, flow, parameter or output variable, and every link to a term with its sign; list every link omitted, with the reason. State the translation choices explicitly, at least these:

- the verifiability deficit as the unverifiable share, D = S/(F+S) = 1 − f, with F the verifiable and S the unverifiable stock;
- AI capability as an exogenous parameter (constant or slowly rising), unless the diagram makes it endogenous;
- undetectable AI error as an output variable (it feeds no loop in Figure 1);
- agreement as the moderator named in the text and legend: it acts on the AI → cost link and is the condition for FAIR AI output; AI → agreement (±) treated as stated or omitted with a reason.

**T2. Core model (P elements only).** Required content:

- R1: deficit → cost of stewardship (+) → adoption (−) → deficit (−);
- R2: deficit → non-FAIR AI output (+) → deficit (+);
- R3: deficit → FAIR AI output (−) → deficit (−); the split of AI output between R2 and R3 governed by agreement A;
- the competition stated in the legend: R2 and R3 pass through the same deficit with opposite signs;
- the stated mechanism, the correction asymmetry, as a difference in removal: errors in F are traced and withdrawn with their derivatives; errors in S remain;
- loss or turnover of both stocks only if needed for a bounded state, declared as an assumption.

Functional forms: where the diagram gives only a sign, use three monotone families, each consistent with the sign: linear, saturating (Michaelis–Menten type) and sigmoidal (Hill type). Report results for each family. A threshold that appears in only one family is reported as dependent on that form. Non-dimensionalise; name each dimensionless group and the Figure 1 link it carries.

**T3. Analysis of the core.** For each family:

- fixed points and their stability;
- existence and location of an unstable threshold f* as a function of A and of one further P parameter (AI capability or the strength of the correction asymmetry);
- a phase diagram over that pair, showing the basin boundary;
- time courses from a few initial states, including today's (f near 0, A low).

State analytically what can be stated, including a replicator-type reduction if one exists, and note where the bound 0 ≤ f ≤ 1 itself acts as a balancing term. Confirm numerically and print every fixed point and threshold the note quotes. Check the necessary condition for multistationarity (a positive feedback circuit; Thomas's rule) against the diagram, and state whether it is met and whether the chosen forms make it sufficient. Verify the references for Thomas's rule before they are cited.

**T4. Verdict on the core and pause.** Answer three questions, each graded shown, argued or expected:

1. Does the pre-registered structure produce bistability?
2. Does agreement move the threshold?
3. Is there a failure region, and what is it in the diagram's terms?

If any answer is no, identify the missing ingredient precisely: a term, a nonlinearity or a bound. Propose the order of extensions this diagnosis implies. **Stop and report to the author;** proceed to T5 only after confirmation.

**T5. Declared extensions, one at a time.** Default order, to be revised by the T4 diagnosis:

| ID | Extension | Tag | Note |
|---|---|---|---|
| E1 | Agreement → non-FAIR output (−) | R | The v3 dotted link |
| E2 | Balancing loops B1 (regulatory response), B2 (market for stewardship), B3 (capacity limit) as saturations | I | One at a time |
| E3 | Admission policy p (fraction of consumption restricted to FDOs), with a starvation cost: restricting consumption when f is small reduces the volume consumed | L | Without the cost, p = 1 is trivially optimal; the cost term is part of the extension, not optional |
| E4 | Minting cost c(q) = c₀ g(q), decreasing in model quality q (AI-assisted creation) | L | c₀ is the parameter; g is a declared form |
| E5 | Filtering asymmetry: verification paid once per record, filtering near free per query | L | Stated distinctly from the P correction asymmetry |
| E6 | Two communities: two copies of the core, each with its own A_i and f_i, coupled by a cross-consumption fraction ε | L | Questions: can a high-agreement community tip alone; over what range of ε does tipping spread, and over what range is it reversed |

For each extension report: the term added; its traceability row; what changes (fixed points, f*, basin boundary, leverage); and, in the final model, an ablation showing whether the result needs it. Note, without building them, results that would need a stochastic or many-community model, and the three levels of the Interdata framing.

**T6. Sensitivity and failure.** Vary each parameter over an order of magnitude. Report which move f* and which do not. Describe the region in which the virtuous cycle does not close, in the diagram's terms; for example, agreement absent; correction asymmetry too weak to outweigh the inflow to S; filtering free but admission absent (E3, E5).

**T7. Mapping to measurement.**

- Distinguish the stock share (the 6 December metric: FDO share of the record) from the flow share named in the commentary's prediction ("the share of new verifiable records"); state the expected lag between them in terms of the turnover time of the record.
- Treat the np-FDO count as a lower bound on F (content can meet the definition of verifiable without being an np-FDO).
- State which time series of each measure would be consistent with each regime, what observation would refute the mechanism as modelled, and what is not measurable today.
- Relate the results to the commentary's other testable statements: corrections reaching derived records faster; fewer near-duplicates from agents directed to declared vocabularies; falling effort per FAIR record.

**T8. Note and code.**

- Markdown note in the house style: header block; UK spelling; no em dashes; assumptions explicit; claims graded as shown, argued or expected.
- The first paragraph states that parameters are dimensionless and uncalibrated, and that time courses are not forecasts.
- Contents: equations; traceability table; parameter table; core results by function family; T4 verdict; extensions with ablation; failure region; measurement; limits.
- Figures:
  1. core phase diagram;
  2. bifurcation of f* against A, and against the second P parameter;
  3. time courses from today's state;
  4. effect of each extension on the threshold;
  5. if E6 is run, the two-community regimes over ε.
- Code as a single runnable Python script with pinned dependencies, Apache 2.0. Note CC BY 4.0. FAIA statement in the header.

## Constraints

- The core contains only P elements and declared functional-form assumptions. If it cannot produce a threshold, report that as a finding about the commentary; do not repair it silently.
- Mean-field ODEs first, for the core and for E1 to E5.
- Use the analysis tools of this chat for all computation.
- Verify every literature reference used in the note before citing it.
- One question at a time where a choice is the author's; otherwise take the simplest reading and record it in the traceability table as an assumption.

## Deliverables

`Virtuous_cycle_model_v0_1.md`, `virtuous_cycle_model.py`, `virtuous_cycle_traceability_v0_1.json`, figures as PNG:

- `vc_fig1_phase_core.png`
- `vc_fig2_bifurcation.png`
- `vc_fig3_timecourses.png`
- `vc_fig4_extensions.png`
- `vc_fig5_two_communities.png` (if E6 is run)

## Changes from v0.1

- Mechanism corrected to the one stated in the submitted text (correction asymmetry), with agreement as the control variable. The filtering asymmetry, admission policy and minting cost move to declared extensions (tag L).
- The conflict between "nothing the diagram does not contain" and the balancing loops resolved: B1 to B3 are extension E2 (tag I).
- Functional forms tested across three families, so that a threshold is not an artefact of one choice.
- A starvation cost added to the admission policy, without which the result is trivial.
- Minting cost split into a base parameter and a dependence on quality.
- A pause added after the core verdict.
- Stock and flow shares distinguished in the mapping to measurement.
- Two-community model added as optional extension E6.
