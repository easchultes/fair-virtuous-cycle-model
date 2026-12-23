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
CREATED_AT: P/R143 (worked example and prospective costing added at P/R146)
DESCRIPTION: Explanatory companion to Virtuous_cycle_model_v0_2.md for readers new to the model and without a background in dynamical systems: what was modelled, how to read the results, what they mean and what they do not.
STATUS: v0.2 (adds §8, a worked example from MAC with a protocol for measuring conversion cost); sister document to the technical note v0.2 (numbers as at commit e3432b4). Corrected 22 Dec 2026 (session Making MAC FAIR/White paper - FAIR AI ecosystems, P/R003 to P/R008): §5.6 (half-strength push) and §6 items 2 and 6. Not yet checked by the author.
LICENCE: text CC BY 4.0.
FAIA: AI-assisted (Claude Opus 5.5, Anthropic). Drafted by the AI under the author's direction from the technical note; not yet checked by the author.
-->

# FAIR data and AI as a system of feedback loops: a guide to the model

This guide explains, for readers without a background in modelling, what the model in `Virtuous_cycle_model_v0_2.md` does and what it finds. The technical note remains the reference: every number here is taken from it, and every result is graded there. This guide adds the reasoning that the note leaves out for brevity. It is not a white paper; it makes no recommendations beyond what the model supports.

## 1. The question

Science keeps a record: data, papers, code, protocols and the links between them. AI systems now read this record and write into it. The commentary on which this work builds ("FAIR data management and stewardship in the age of AI", submitted to *Scientific Data* in November 2026) proposes that AI can push the record in one of two directions:

- **A virtuous cycle.** AI works from records that can be checked, produces output that can be checked, and makes careful data management cheaper. The checkable part of the record grows.
- **A vicious cycle.** AI works from records whose origin is unknown, produces more such records, and the uncheckable part of the record grows faster than anyone can clean it up. The commentary's Figure 1 calls this outcome "slop".

The figure is a diagram of causes and effects: boxes connected by arrows marked "increases" or "decreases". Such diagrams are useful for thinking but cannot, by themselves, say what will happen. Arrows can point in opposite directions, and the outcome depends on how strong each effect is. The model turns the diagram into equations so that this can be tested.

The question the model answers is therefore modest: **given the structure the commentary proposes, under what conditions does the record end up mostly checkable, mostly uncheckable, or either, depending on where it starts?** And which interventions change the answer?

## 2. The central quantity: the verifiable share

The model tracks one number, the **verifiable share** (written f). It is the fraction of the record that can be checked, between 0 (nothing) and 1 (everything).

"Checkable" has a precise meaning here, taken from the commentary's Box 1. A record is **verifiable** if a machine can determine its identity, who or what produced it, what sources it was derived from, when, whether AI was involved, and under what conditions it may be reused. Operationally, this means the record passes a fixed set of automatic checks: its identifier resolves, its signature is valid, and the required fields are present and filled in. Nanopublication-based FAIR Digital Objects (npFDOs) are one way to provide such records.

Three levels are kept apart:

| Level | Meaning | In the model? |
|---|---|---|
| Verifiable | The record carries what is needed to check it | Yes: this is f |
| Verified | Someone has actually checked it, and that check is recorded | Not modelled directly |
| True | The content is correct | Not claimed |

A verifiable record can be wrong. The point is that when it is wrong, the error can be traced to its source and everything derived from it can be found. A record that merely says "this was produced by AI" without naming its sources is **labelled**, not verifiable: one knows to be careful, but one cannot check it.

The model's starting point, f = 0.02, is **illustrative**: a small share, chosen to represent "most of today's record is not verifiable in this sense". It is not a measurement.

## 3. How the model is built

### 3.1 Stocks and flows

Think of the record as two containers: one of verifiable records (F) and one of the rest (S). Records flow in and out:

- **People** add records. A fraction of them are made verifiable at the moment of creation ("FAIR at the source"). This fraction is called **adoption**.
- **AI** adds records. Some AI output is verifiable (it cites verifiable sources and records its own provenance); the rest is not.
- **Stewardship** converts some existing records from the second container into the first, after the fact.
- **Turnover.** Records age and are replaced, so both containers are slowly renewed. Time in the model is measured in **turnover times**: the time over which the record is substantially renewed. This is a relative unit; no calendar time is implied.
- **Withdrawal.** Verifiable records found to be wrong can be traced and withdrawn. Unverifiable ones cannot.

The verifiable share is the size of the first container divided by the total. The equations in the technical note say nothing more than this: how fast each flow runs, and how each flow depends on the current state of the record.

### 3.2 Feedback loops

What makes the system interesting is that the flows depend on the share itself. The commentary names three **reinforcing loops**, in which a change feeds on itself:

- **R1, the cost loop.** The less of the record is verifiable, the more it costs to make new work verifiable (one must reconstruct sources that were never recorded). Higher cost means lower adoption, which keeps the share low. Run in reverse: a mostly verifiable record makes stewardship cheap, which keeps it verifiable.
- **R2, the slop loop.** AI working from unverifiable inputs produces unverifiable output, which lowers the share further, which means more AI works from unverifiable inputs.
- **R3, the virtuous loop.** AI working from verifiable inputs can produce verifiable output, which raises the share, which means more AI works from verifiable inputs.

A fourth loop (R4) appears in one of the extensions (§5.4), and three **balancing loops**, which push back against change, are added in another (§5.6).

### 3.3 Two stable outcomes and a threshold

When reinforcing loops are strong enough, a system can have **two stable outcomes**. A common picture is a ball in a landscape with two valleys separated by a ridge. Wherever the ball starts, it rolls into one valley or the other and stays there. Which valley it ends up in depends on which side of the ridge it starts on. The ridge is the **threshold**.

In the model, one valley is a mostly verifiable record and the other a mostly unverifiable one. The technical term is **bistability**. Two consequences follow, and both matter for policy:

1. **History matters.** Two identical systems can end in opposite states because they started in different places.
2. **Small, temporary interventions can have large, lasting effects**, if they carry the system over the ridge. Once over, the system stays there without further help. Conversely, an intervention that does not reach the ridge has no lasting effect at all.

The landscape itself changes with conditions. An intervention can lower the ridge, move it, or remove one valley entirely, so that only one outcome remains. Much of the analysis is about which conditions do which.

### 3.4 Agreement

The commentary makes **agreement** (communities settling on shared vocabularies, formats and standards) the condition for AI to produce verifiable output. In the model agreement is a fixed setting between 0 (none) and 1 (complete), not something that changes by itself. One of the findings (§6, point 6) is that agreement matters less than the commentary assumed, because verifiability can be provided without it: a record can say exactly where it came from without anyone having agreed on how to describe its contents. Agreement matters for **interoperability** (combining records), which is a separate question.

## 4. How to read the results

### 4.1 Uncalibrated means structural

None of the model's parameters has been measured. Costs, rates and shares are all on arbitrary scales. The model can therefore not say *when* anything will happen, or *how likely* it is. What it can say is:

- which elements are **necessary** for an outcome (remove the element; does the outcome disappear?);
- in which **direction** an intervention moves a threshold;
- which **interventions dominate** others, across a wide range of settings.

Numbers in the results, such as "a critical share of 0.17", should be read in this light: they show that a threshold exists and how it compares with other thresholds in the same model, not what its value is in the world.

### 4.2 Three shapes of response

The diagram says only that one thing increases or decreases another, not how. The model therefore tries three shapes for each effect:

- **Linear:** twice the cause, twice the effect.
- **Saturating:** strong at first, then levelling off.
- **Threshold-type (sigmoidal):** little effect until a level is crossed, then a steep change. For example, a group adopts a practice only once its cost falls below what it is worth to them.

A result that holds for all three shapes is robust. A result that holds for only one depends on an assumption that must be stated and, eventually, tested.

### 4.3 Grading

Every result in the technical note is graded:

- **Shown:** computed or derived in the model.
- **Argued:** reasoned from the model's structure, but not computed.
- **Expected:** a hypothesis not yet tested.

"Shown" always means "shown within the model". It is a statement about the consequences of the assumptions, not about the world.

### 4.4 Why a pre-registered core

Models can be tuned to produce any desired conclusion. To guard against this, the work was done in two tiers. The **core** uses only what the submitted commentary contains (its Figure 1 and text, as submitted on 14 November 2026), and its specification was written down before any results were computed (`Preregistration_virtuous_cycle_model_v0_2.md`). Everything added afterwards is an **extension**, declared one at a time, with its source recorded and a test of whether any result depends on it. The register (`Virtuous_cycle_extension_register_v0_1.md`) keeps the full record.

## 5. What was found, step by step

### 5.1 The commentary's diagram on its own (the core)

**The diagram allows a tipping point but does not guarantee one.** Two stable outcomes appear only when the effects are threshold-type. With linear or saturating effects there is a single outcome. The commentary's conjecture therefore rests on an unstated assumption: that some effects in the system switch steeply. This is plausible (adoption decisions often behave this way) but it needs saying.

**The tipping point is a contest between the slop loop and the virtuous loop.** Remove either, and the two outcomes collapse into one. The cost loop matters mainly when AI output is small.

**Agreement helps, but cannot rescue the record when AI output is large.** When AI writes several times as much as people (in the model, four times), the unverifiable outcome survives even complete agreement. The reason is structural: in the submitted diagram nothing weakens the slop loop. Agreement strengthens the virtuous loop only.

**The commentary's own mechanism does not drive the system.** The text argues that verifiable records are better because errors in them can be traced and withdrawn. The model confirms that the verifiable outcome contains less undetected error. But withdrawing records shrinks the verifiable container slightly, so this mechanism makes the good outcome *better*, not *more likely*.

![Regime maps of the core](../figures/vc_fig1_phase_core.png)

*How to read this figure.* Each point on the map is one combination of settings: agreement across, and the volume of AI output relative to human output (left) or AI capability (right) up, both on a scale that multiplies by ten per step. The colour shows which outcomes are possible there: only the unverifiable outcome (light), both (middle, where the starting point decides), or only the verifiable one (dark). On the left, above about three and a half times human output, the dark region never appears, even at complete agreement.

The core therefore identifies three gaps in the diagram: nothing weakens the slop loop; nothing connects verifiability to what AI actually reads; and nothing determines how much AI writes. The extensions address these in turn.

### 5.2 Agreement reduces unverifiable output (E1)

The revised draft of the commentary adds an arrow: agreement reduces unverifiable AI output, because tools built on shared standards produce output that conforms to them. With this arrow, complete agreement removes the unverifiable outcome even when AI output is large, and partial agreement lowers the threshold. This repairs the most serious gap in the core, but still requires very high agreement (about two-thirds or more) to guarantee the verifiable outcome.

### 5.3 More capable AI writes more (E7)

In the core, more capable AI only makes stewardship cheaper. In practice it also writes more, of both kinds. With this effect added, capability cuts both ways, and the result has a sweet spot: the agreement needed is lowest at intermediate capability. At high capability the range of conditions under which both outcomes are possible widens. In plain terms: **more capable AI makes the outcome depend more on where the record starts.** This last result depends on output growing in proportion to capability; if output levels off, the penalty at high capability disappears.

### 5.4 Who insists on verifiable inputs (E3)

This is the extension that changes the picture most. Suppose some share of AI work follows a rule about its inputs. Four rules were compared:

- **Strict, with conversion:** use only verifiable inputs; when an input is not verifiable, make it so before use (for example, mint an npFDO recording what the document is and where it came from). The converted record is then available to everyone.
- **Strict, without conversion:** use only verifiable inputs; if there are none, do not do the work.
- **Where possible:** prefer verifiable inputs, but use anything when they are lacking, and label the output.
- **Output filter only:** let AI read anything, but refuse to accept unverifiable output.

The result is clear. **Strict use with conversion tips the record when a minority of AI work adopts it**: at low agreement, between about one-sixth and two-fifths of AI work, depending on AI capability. The other rules need far larger shares or do not work at all. Strict use without conversion works mainly by stopping AI work, which is costly. A label does not make a record verifiable, so labelling changes nothing unless the labels are used. If AI work ignores labelled content, labels do help, but less than strict use (extension E5 in the register).

The mechanism is simple once stated. Each strict user who converts an input adds a verifiable record that every later user can draw on. Conversion is cumulative and shared; filtering and labelling are not. Keeping converted records private weakens the effect (the required share rises from 0.14 to 0.24 in one setting).

![Policies compared](../figures/vc_fig5_E3_policies.png)

*How to read this figure.* Three rules, one per panel, at one level of AI capability. Each point is a combination of agreement (across) and the share of AI work that follows the rule (up). The colour shows which outcomes are possible there: only the unverifiable outcome (light), both (middle), or only the verifiable outcome (dark). The smaller the light and middle regions, the less commitment and agreement the rule needs. Strict use with conversion (right) reaches the dark region at the lowest shares.

### 5.5 Why would anyone adopt strict use? (E8)

Strict use costs effort: converting inputs takes time, including the human time to check what was converted. The model now lets users adopt it only if it pays, comparing its value (for example, findings that can be audited) with the cost of conversion. Two features follow:

- **Conversion gets cheaper as the record improves**, because fewer inputs need converting. This is a new reinforcing loop (R4).
- **AI-assisted minting** lowers the cost further.

Two conditions must both hold for the record to tip. First, enough AI work must need auditable results that, if all of it adopted strict use, that would exceed the share found in §5.4. Second, the first conversions must nearly pay for themselves, because early adopters receive no extra reward in the model.

Between these conditions lies an **adoption barrier**: settings in which a verifiable record would sustain itself if it existed, but is never reached from today's starting point, because early adopters bear costs that only later adopters recover. This is the classic shape of a coordination problem.

![Adoption of strict use](../figures/vc_fig6_E8_adoption.png)

### 5.6 A committed community, and a temporary push (E6)

Two variations show how such a barrier can be crossed.

**A committed community.** Suppose one community (for example, a regulated sector producing 10% of the record) uses strict inputs for all its AI work. It maintains a largely verifiable record of its own, whatever the rest of the world does. But it barely changes the rest of the world unless the world draws heavily on its records: in the model, at least about 28% of the world's use must come from the committed community. A committed minority must therefore also be an **authoritative source** whose records others rely on far beyond its own size.

**A temporary push.** Suppose strict use is made free for a period (a subsidy of conversion, or a pioneer who bears the cost). If the push is large enough to exceed the share in §5.4, and lasts long enough, the record crosses the barrier and stays verifiable after the push ends. The required duration grows with the cost gap: from under one turnover time when conversion is nearly affordable to several when it is far from it. **A push at half strength fails, except where conversion is already close to affordable**, and there it takes about nine times as long (7 turnover times instead of 0.75). This is the practical meaning of a threshold: away from that edge, the size of an intervention matters more than its duration.

![Communities and push](../figures/vc_fig7_E6_communities.png)

### 5.7 Forces that push back (E2)

Finally, three balancing loops were added, each a response to the state of the record:

- **Regulation:** as unverifiable output becomes a visible problem, rules require AI output to name its sources. This helps. Rules that only require AI output to be marked as AI-generated help only where marked content is then filtered out (extension E5 in the register), since a marked record is still uncheckable.
- **A market for stewardship:** as the problem grows, services that convert records become profitable. This also helps.
- **A limit on review capacity:** as the verifiable record grows, so does the work of checking it, and stewardship becomes more expensive. This hurts, and is the only mechanism found in the model that can remove the verifiable outcome altogether.

The first two roughly halve the agreement needed. The third can more than triple it. All three were modelled as responding immediately; real regulation and markets respond with delay, so their present effect is probably overstated.

![Balancing loops](../figures/vc_fig9_E2_balancing.png)

*How to read this figure.* Each panel shows the possible outcomes (vertical) as agreement increases (horizontal), without the balancing loop (grey) and with a weaker and a stronger version (blue). Where a curve has an S-shape, both outcomes are possible over that range; faint points mark the threshold between them.

## 6. What it adds up to

Putting the extensions together and varying every parameter over a wide range (technical note, §4), six statements hold within the model:

1. **The virtuous cycle is reachable, but not by the mechanisms in the submitted diagram alone.** Something must weaken the slop loop or connect verifiability to what AI reads.
2. **Strict commitment needs far fewer adopters than softer rules.** Where there is some agreement, a minority of AI work that insists on verifiable inputs and converts the rest tips the record. Without any agreement it can take a majority (up to 62% when AI capability is low). At low agreement, the softer rules need more than half of AI work or do not work at all.
3. **Conversion, and sharing what is converted, carry the effect.** Filtering and labelling do not accumulate; conversion does.
4. **There is an adoption barrier, and a temporary push of sufficient size can cross it.** After crossing, the verifiable record sustains itself.
5. **Pressure from visible problems helps; limited review capacity hurts.** Machine-checkable records reduce the human review that such capacity limits represent (argued, not shown).
6. **Agreement matters less than commitment.** Without strict use, the agreement needed rises by between a quarter and two-fifths of the full scale (0.25 to 0.40 on a scale from 0 to 1) in every case tested without filtering of marked content, and by 0.15 to 0.37 with it (extension E5); at the reference setting, from 0.15 to 0.43.

The result about strict use does not depend on threshold-type effects: it holds with linear effects too. The existence of a tipping point and of the adoption barrier does depend on them.

## 7. What the model does not say

- **It does not forecast.** No parameter is measured; no dates or probabilities follow.
- **It does not single out FAIR Digital Objects.** Any record type that passes the same checks counts equally. Whether npFDOs pass them at lower cost than alternatives is a separate, empirical question.
- **It does not price interventions.** It shows the shape a successful intervention must have (large enough, long enough), not what it costs.
- **It treats each community as uniform**, apart from the two-community extension, and holds agreement fixed.
- **It leaves out delays.** Adoption, regulation and markets respond instantly in the model.

## 8. A worked example: the MAC records, and how conversion cost will be measured

The model's terms can be made concrete with records from the Metabolomics and Analytics Centre (MAC) at Leiden University, published as npFDOs for the FDO Forum workshop of 9 December 2026 ("FDOs for content, permission and operations"). The description below follows the specification of that demonstration (MCP FAIR Endpoint brief, 3 December 2026); it describes mechanisms, not measurements.

### 8.1 The model's terms in the MAC records

| Model term | In the MAC demonstration |
|---|---|
| A verifiable record (counted in f) | A MAC npFDO record that the MCP FAIR Endpoint admits: it carries the npFDO marker, is not an example and has not been invalidated. A client recomputes its Trusty URI to confirm it is the record that was signed. 17 such records were live by 3 December. |
| Labelled, not verifiable | The earlier (2025) MAC records. They are draft nanopublications without the npFDO marker, so the endpoint does not admit them, although they have not been invalidated. |
| Strict use | An AI agent connected to the endpoint finds only admitted records (`fep_find_records`), checks what it reads (`fep_resolve`) and is told when a draft does not conform (`fep_validate`). It cannot read the unadmitted records through the endpoint. |
| Conversion on read | Re-minting a legacy record as an npFDO that describes the same thing and points back to the old record (`prov:wasRevisionOf`). The old record is kept; nothing is edited. |
| Shared conversion | The new record is on the public nanopublication network, so every later user, human or agent, can draw on it. |
| Verifiable is not the same as open | Three MAC records describe restricted data. They are fully verifiable (identity, provenance and conditions of use can be checked), while access to the files themselves stays with the repository that holds them. |

### 8.2 What the example shows and what it does not

The example shows that each mechanism the model assumes exists and works on real research records: a deterministic admission check, an agent restricted to admitted records, conversion that preserves the old record, and verifiability without openness.

It does not show the dynamics. Seventeen records cannot tip a record of any size; there is no adoption decision, no cost and no turnover in the demonstration. Nor does it show that npFDOs are cheaper than alternatives (§7). It should be read as evidence that the model's assumptions are implementable, not as evidence for the model's conclusions.

### 8.3 Measuring conversion cost prospectively

The quantity the model is most sensitive to, and which the MAC work can supply, is the **cost of conversion**: the effort to turn an unverifiable input into a verifiable record, including the human time to check what was produced. It has not been measured. Reconstructing it from the work done so far would mix one-off set-up (templates, shapes, keys, tests) with the cost per record, which is what the model needs. It will therefore be measured going forward, at the next batch of MAC records.

**What is recorded for each record:**

1. Start and end time of minting, with AI assistance as used in practice.
2. Human checking time, recorded separately.
3. Record type, and whether the input already had structured metadata (for example an instrument log) or had to be read from free text.
4. The outcome: admitted at the first attempt, after correction, or abandoned.
5. Any set-up work in the same session (new template, new shape), logged separately and excluded from the per-record cost.

**How it enters the model.** The model compares the cost of converting the inputs of one unit of AI work with the value of making that work auditable. For MAC the natural unit is one AI-assisted analysis of a dataset. Its conversion cost is the number of input records it needs times the cost per record; its value is the time saved, or the risk avoided, by having findings that can be traced. The entry condition of §5.5 then reads: adoption begins only if the first analyses cost no more than roughly 1.4 times what their auditability is worth to the user (at the model's reference spread among users). Measuring the cost per record gives one side of this comparison; the value side requires the user's own estimate and is the purpose of the planned pilot (register, decision 4).

**Limits of the measurement.** One expert operator, one research group and one type of data give an order of magnitude, not a calibration. Costs for a first-time user will be higher; costs will fall as templates are reused and as more inputs are already verifiable (the model's fourth reinforcing loop). A second, independent operator would be the first test of how far the number generalises.

## 9. Questions a sceptical reader might ask

**Isn't the tipping point built in?** Partly, and the model says so. Two stable outcomes appear only with threshold-type effects, which is an assumption. The main policy result (strict use by a minority dominates) does not depend on it.

**Couldn't any conclusion be produced by choosing parameters?** The core was specified before results were computed, every extension is declared with its source, and every parameter was varied from a third to three times its reference value. The conclusions above are those that survived; the sensitive parameters are listed in the technical note as priorities for measurement.

**Why should a share of AI work insist on verifiable inputs?** Because some users cannot use AI otherwise. Where findings must be audited (regulated work, due diligence, clinical decisions), AI output whose sources cannot be traced is of little use. For such users the comparison is not "AI with or without verifiable inputs" but "AI with verifiable inputs, or no AI".

**What would test the model?** Measurements of the quantities it is most sensitive to: how fast the cost of stewardship rises as records lack provenance; what conversion costs per record, with and without AI assistance; and what share of AI use requires auditable results. A pilot that records conversion and audit time separately, over successive reports, would measure the second directly; §8.3 sets out how this begins with the MAC records.

## 10. Glossary

| Term | Meaning in this model |
|---|---|
| Verifiable share (f) | Fraction of the record whose identity, sources, provenance and reuse conditions a machine can check |
| Adoption | Fraction of new human work made verifiable at creation |
| Stewardship | Making existing records verifiable after the fact |
| Conversion | Making an input verifiable at the moment an AI user needs it |
| Agreement (A) | Extent of shared vocabularies and standards; acts on interoperability |
| Reinforcing loop | A chain of effects that amplifies a change |
| Balancing loop | A chain of effects that counteracts a change |
| Bistable | Two stable outcomes are possible; the starting point decides |
| Threshold | The dividing line between the two outcomes |
| Adoption barrier | Conditions in which a verifiable record would sustain itself but is not reached from today |
| Critical share | The share of AI work that must adopt a rule before the record tips |
| A* | The least agreement at which the record tips from today's starting point |
| Turnover time | Time over which the record is substantially renewed; the model's unit of time |
| Shown / argued / expected | Computed in the model / reasoned / not yet tested |
