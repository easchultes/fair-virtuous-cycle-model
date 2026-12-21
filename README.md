<!--
SPDX-FileCopyrightText: 2026 Erik Schultes
SPDX-License-Identifier: CC-BY-4.0
-->

# A minimal model of the virtuous and vicious cycles of FAIR data and AI

This repository holds a minimal dynamical model of the feedback structure between FAIR data stewardship and AI. The structure is taken from a causal loop diagram (Figure 1) in a commentary by the author (manuscript submitted, 2026). In the diagram, three reinforcing loops pass through one node, the verifiability deficit:

- **R1, the stewardship adoption trap:** the deficit raises the cost of stewardship, which slows adoption.
- **R2, AI slop:** unverifiable AI output enlarges the deficit.
- **R3, FAIR AI (conjectured):** AI output that is itself verifiable reduces the deficit.

The model asks which parameters move the threshold between a slop-dominated state and a verifiable state, and therefore where intervention has leverage.

**Status.** Work in progress (v0.x). All parameters are dimensionless and uncalibrated. Results describe the structure of the model, not forecasts. Each claim in the documents is graded as shown (computed here), argued, or expected (not yet computed).

## Design: a pre-registered core, then declared extensions

1. **Core.** The core uses only elements of the submitted Figure 1 and text, plus functional forms that the diagram leaves open. Each form is declared as an assumption and tested across linear, saturating and sigmoidal families.
2. **Declared extensions.** Extensions are added one at a time. Each is tagged by source (submitted, internal analysis, revision draft, later, assumption) and recorded with what it changed.
3. **Traceability.** Every model element is traced to a node, link or sentence of the manuscript, or marked as an assumption.

The design is set out in `docs/Preregistration_virtuous_cycle_model_v0_2.md`, written before the model was built. Its first public timestamp is this repository's initial commit, made after the core results existed; the document states this. The structure it pre-registers (Figure 1 and text of the manuscript) carries the earlier, external timestamp of the manuscript submission.

## Contents

| Path | Content |
|---|---|
| `model/virtuous_cycle_model.py` | Model: core plus extensions E1, E7 and E3. Reproduces the numbers in the register |
| `docs/Virtuous_cycle_model_v0_1.md` | Note on the core model: translation, equations, results and verdict |
| `docs/Virtuous_cycle_extension_register_v0_1.md` | Register of extensions, scenario ladder and decisions |
| `docs/virtuous_cycle_traceability_v0_1.json` | Traceability table for the core model, machine-readable |
| `docs/Preregistration_virtuous_cycle_model_v0_2.md` | Design of the study (pre-registration; see its header for status) |
| `figures/` | Figures referred to in the note and the register |

## Reproduce

```bash
python -m pip install -r requirements.txt
python model/virtuous_cycle_model.py --section all     # or core | e1 | e7 | e3
```

The E7 section takes about a minute on a laptop. The scripts that draw the figures are not yet in the repository; they will be added before the first release.

## Licences

The repository follows the [REUSE](https://reuse.software) specification. Each file states its licence in an SPDX header, or in `REUSE.toml` for files that cannot carry one.

- **Code:** Apache License 2.0 (`LICENSE`, `LICENSES/Apache-2.0.txt`).
- **Text, figures and data** (`docs/`, `figures/`, this README): Creative Commons Attribution 4.0 International (`LICENSES/CC-BY-4.0.txt`).

## Citation

See `CITATION.cff`. A DOI will be minted through Zenodo with the first release.

## Use of AI

The model translation, code, computation and drafting were done with an AI assistant under the author's direction. See `AI_DISCLOSURE.md`.
