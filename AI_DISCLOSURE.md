<!--
SPDX-FileCopyrightText: 2026 Erik Schultes
SPDX-License-Identifier: CC-BY-4.0
-->

# Disclosure of AI use

**System.** Claude Opus 5.5 (Anthropic), used in conversation under the author's direction. From 22 December 2026 (white paper session), Claude Opus 5.6: extension E5 (declared, coded and run), extended number checks (W series) and corrections to the note, the guide and the register.

**What the AI did:**
- translated the causal loop diagram into equations;
- wrote the model code;
- ran the computations and drew the figures;
- drafted the notes, the guide, the register and the traceability table.

**What the author did:**
- set the research question;
- designed the study (pre-registered core, declared extensions);
- decided each modelling choice recorded in the register;
- supplied the application scenarios;
- reviewed the results in the course of the work.

**Status of checking.** The numbers in the register are reproduced by `model/virtuous_cycle_model.py`. The author has not yet independently checked the equations and the code line by line. This will be done before the first tagged release.

**References.** The references in the note were checked against their bibliographic records and abstracts.

**Authorship.** Only people are authors. AI systems are not named as authors or co-authors, in documents or in Git. AI involvement is declared in FAIA terms (flag, activity, system). This follows the Leiden Declaration on Artificial Intelligence and Mathematics (June 2026; doi:10.5281/zenodo.20302944; arXiv:2609.35334), Recommendation 05, "Affirm the humanity of authorship" ("Credit and responsibility continue to belong to humans within the mathematical community"), read with Recommendation 04 (responsibility for correctness remains with the human authors) and Recommendation 01 (disclose tool use). The Declaration addresses mathematics; it is adopted here by analogy.

**Git practice from 22 December 2026.** Author: Erik Schultes. Committer: "Claude (AI agent, Erik Schultes's session)", which records mechanically who made the commit without claiming authorship. Commits are signed (SSH) by the session environment's key, so the signature matches the committer. GitHub verifies these signatures and shows them as Verified. A local `git log --show-signature` reports no valid signature unless an allowed-signers file with the environment's public key is configured, which a reviewer outside the session does not have; use GitHub's verification instead. Each commit message carries a FAIA trailer (flag AAC, AI-Assisted Content; activity Co-Creation; system Anthropic Claude Opus 5.5) and the session identifiers. Earlier commits name the AI as author, and most of them carry a `Co-Authored-By` trailer (2c23917 carries the FAIA trailer instead); they are left unchanged so that cited commit identifiers remain valid, and are to be read as declarations of AI involvement, not as authorship.

A formal FAIA statement for this repository will be added before the first release.
