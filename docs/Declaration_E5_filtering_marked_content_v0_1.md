<!--
SPDX-FileCopyrightText: 2026 Erik Schultes
SPDX-License-Identifier: CC-BY-4.0
AUTHOR: Erik Schultes (ORCID: 0000-0001-8888-635X)
SESSION: Making MAC FAIR/White paper - FAIR AI ecosystems
DATE: 2026-12-23
SOURCE_SESSION: https://claude.ai/chat/db4d47e0-d55e-3abe-856f-79c98a49788c (identifier of the originating chat; access restricted to the author)
CREATED_AT: P/R013
DESCRIPTION: Declaration of extension E5 (filtering of marked AI content) before any result was computed: equations, assumptions, tests, expected outcomes and the criterion for overturning the ranking of levers.
FAIA: AAC; activity: Co-Creation; system: Anthropic Claude Opus 5.6
STATUS: v0.1, written before the extension was coded or run. Results are recorded in the register, not here.
-->

# Declaration of extension E5: filtering of marked AI content

## 1. Why

In the model, marking AI output has no effect, because a marked record is still unverifiable and nothing acts on the mark. Other work finds that detecting and removing marked content can stop contamination (Wang, X.-Y. 2026, arXiv:2606.05168). E5 lets the mark be used. It replaces the planned row "filtering asymmetry" in part: the cost side (verify once, filter cheaply) is not included.

## 2. Equations

The unverifiable stock S is split into marked AI output M and unmarked content U. F is the verifiable stock, u = F + U + M, f = F/u. Time is in turnover times; a, Y, N and T are as in the model.

- dF/dt = a + Y + T + s a S − (1 + μ) F
- dU/dt = (1 − a) + (1 − ℓ) N − (T + s a S) U/S − U
- dM/dt = ℓ N − (T + s a S) M/S − (1 + ρ) M

New parameters:

- **ℓ**, effective marking: the share of unverifiable AI output that carries a mark that survives distribution (compliance times survival).
- **φ**, input filter: the share of ordinary (not strict) AI work that ignores marked content. Its responses use the visible share g = F/(F + U) in place of f.
- **ρ**, removal: extra removal rate of marked content from the record.

With ℓ = 0 the model reduces to the existing one.

## 3. Assumptions

1. Marks are never false: no human or verifiable content is marked.
2. Filtering is free, and ignoring marked content does not reduce the amount of AI work. Both favour E5.
3. Stewardship cost, conversion cost and strict use depend on f, not g, because a mark does not supply sources.
4. Unverifiable human content is not marked.

## 4. Tests

Base: core + E1 (λ = 1) + E7, start f = 0.02 with nothing marked. "Tips" means f > 0.5 at the end of a long run.

1. **Check.** With ℓ = 0, the critical shares of strict use (0.42 and 0.17 at A = 0.2, α = 1 and 4) must be recovered.
2. **Marking and filtering alone** (P = 0, φ = 1, ρ = 0): critical ℓ at A = 0, 0.2, 0.4 and α = 1, 4.
3. **Marking and removal alone** (P = 0, φ = 0, ρ = 1, 3, 10): critical ℓ at the same settings.
4. **With strict use:** critical P of S3 at ℓ = 0.5 and 1, for φ = 1, ρ = 0 and for φ = 1, ρ = 3.
5. **Combined model:** A* at both references for four cases: neither, E5 only, strict use only, both. E5 is taken at three strengths: φ = 0.3 (the same share of AI work as strict use), φ = 1, and φ = 1 with ρ = 3, all at ℓ = 1.
6. **Response shapes:** test 5 with linear and saturating responses.

## 5. Expected outcomes (not yet computed)

- Filtering alone does not tip the record at α = 1. At α = 4 it may, but only at high ℓ.
- Removal is stronger than filtering, because it raises f directly.
- E5 lowers the critical share of strict use.
- Strict use remains the stronger lever, because E5 adds no verifiable records.

## 6. Criterion

The ranking "strict use is the dominant lever" is **overturned** if, at either reference, E5 only gives an A* equal to or lower than strict use only. It is **qualified** if this happens only at the strongest setting (φ = 1, ρ = 3, ℓ = 1). Either result is reported in the white paper.
