<!--
SPDX-FileCopyrightText: 2026 Erik Schultes
SPDX-License-Identifier: CC-BY-4.0
-->
<!--
AUTHOR: Erik Schultes (ORCID: 0000-0001-8888-635X), who requested the review and is responsible for its use
SESSION: Making MAC FAIR/Article - NSD
DATE: 2026-12-22
SOURCE_SESSION: https://claude.ai/chat/50424baf-2a34-4b68-9830-d281d1adf16c (identifier of the originating chat; access restricted to the author)
CREATED_AT: P/R157
DESCRIPTION: Record of an independent machine review of commit d2eaacb by GitHub Copilot, with the response to each point and the resulting changes.
DISPOSITION: commit
FAIA: review text AIG (GitHub Copilot, Copilot Fusion; version not shown); response AAC; activity: Co-Creation; system: Anthropic Claude Opus 5.5
-->

# Machine review: GitHub Copilot, commit d2eaacb

## Reviewer

| Field | Entry |
|---|---|
| Name or system identity | GitHub Copilot (chat in the repository) |
| ORCID or system version | Copilot Fusion, as shown in the chat interface; version not shown. The interface reports token usage per conversation, which was not recorded for this review. |
| Commit reviewed | d2eaacb |
| Date | 22 December 2026 |
| Method | Reading the repository files and commit metadata; local signature check; no rerun of the model |
| Requested by | Erik Schultes |
| Prompt | Three questions: coherence of the authorship policy and its application in recent commits; Part A equations of the review template against the code at the stated lines; the weakest claim in note v0.2, §5, and the evidence needed |

The review is a second AI opinion, not an attestation by a person. Its findings are items to weigh.

## Review text

The review text is kept as received, except that local file links are reduced to file and line references.

**1. Authorship policy.** "Mostly coherent, but not fully operational." `AI_DISCLOSURE.md` reserves authorship for people, distinguishes the AI as committer and defines AI involvement in FAIA terms. Commit d2eaacb follows the policy. Earlier commits (2c23917, 31e1e4c and before) name the AI as author, and are explained in the disclosure as retained declarations. Mismatch reported: "the policy says commits are signed, but none of the recent commits has a Git signature (d2eaacb, 2c23917, 31e1e4c, and others return N)".

**2. Part A equation mismatches.** A1 to A3 cite lines 107 to 111, now flows and B1; the state variables and equations are at 116 to 121. A4 cites 54 to 55; the cost function is at 60 to 61 and includes the B3 capacity term, which A4 omits. A5 to A9 cite stale ranges (current: adoption 73 to 74, response 77 to 84, AI flows 99 to 102, admission 103 to 109, E8 adoption 87 to 94). A10 cites 216 to 238; the two-community code is at 226 to 239. A11 is mostly aligned. The template names commit e9d05a9, which predates E2, so it "cannot be used literally as a current-code locator".

**3. Weakest claim in §5.** "Machine-checkable records reduce the human review load that [a capacity limit] represents" (note v0.2, §5, item 5). It is graded argued, and the capacity limit is quasi-static. Support would need measured human review time and error rates for comparable machine-checkable and conventional records, with calibrated throughput and capacity limits, from a controlled or longitudinal study, and evidence that checks reduce review work rather than displace it.

## Response

| Point | Assessment | Action |
|---|---|---|
| 1, signatures | Not upheld. The commits are signed: the commit object of d2eaacb carries an SSH signature (`gpgsig`), and GitHub's API reports `verified: true`, reason `valid`, for d2eaacb and 2c23917. A local check returns N when no allowed-signers file holds the signing key, which a reviewer outside the session does not have. The finding shows that the disclosure did not say how to verify. | `AI_DISCLOSURE.md` now states that signatures are SSH, verified by GitHub, and why a local check fails |
| 1, earlier commits | Upheld in detail: 2c23917 names the AI as author but carries the FAIA trailer, not `Co-Authored-By`; the disclosure said all earlier commits carry `Co-Authored-By`. | Wording corrected |
| 2, line references | Upheld in substance. Lines A1 to A10 were correct at the stated commit e9d05a9, but A11 had been added with later line numbers, so the template mixed two states. A4 and A2 did not mention the E2 terms. | All references updated to d2eaacb; A2 and A4 point to the E2 terms in A11; A10 placed before A11 |
| 3, weakest claim | Upheld. It is the weakest claim in §5 and is graded argued for that reason. | No change to the note. The effort-monitoring design (human acts counted per record, on a shared reference set) is the route to the evidence Copilot names. Its point about displacement (review work moved, not removed) is recorded here as a requirement for that measurement, to be carried into the design note at its next version. |

**General.** Copilot's line-number finding is a reminder that citations of code by line go stale with every change. Pinning each citation to a commit, as the template intends, is necessary but was applied inconsistently. A check that recomputes the references from function names would remove this class of error and could be added to `review/check_numbers.py`.
