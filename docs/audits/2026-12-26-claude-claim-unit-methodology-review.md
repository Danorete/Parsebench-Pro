# Claude challenge: claim unit versus annotation taxonomy — 2026-12-26

## Provenance and status

- External reviewer: Claude, UI model selector displayed **Opus 5.6 Medium**. Fresh conversation, one submitted prompt and one completed response.
- [Claude conversation](https://claude.ai/chat/10ed3acb-8465-3a59-9c1f-aa455c692a1a) (requires authorized access; not a public evidence source).
- Input: a compact packet of the synthetic sales context, current rubric and observed contrasts from [the collaborative calibration audit](2026-12-26-sales-contrast-collaborative-calibration.md). It explicitly disclosed the draft key was co-designed by ChatGPT and the 10/10 match was collaborative. Private raw reviewer export and verbatim notes were not transmitted. No web research or external actions were requested from Claude.
- Task: actively challenge the proposed evidence-status / analytical-function split, provide counterexamples, compare a simpler alternative, propose a pre-registerable low-budget test, specify measurable adoption criteria and limitations. Not a blind grading run. Claude was asked not to edit the project. This document reports its critique and ChatGPT's assessment; not an adopted protocol, empirical results, or user approval to change the rubric.

## Claude response (transcribed from the completed chat)

> Verdict: Reject the A/B split as written, defer implementation, and test a simpler claim level alternative first. The packet shows that the labels overlap, but it doesn’t show that more labels would fix it.
>
> 1. Is A still conflated?
>
> Yes. “Supported” describes the relation between claim and evidence, “unsupported likelihood” combines that relation with the wording’s strength, and “appropriately uncertain” is a calibration verdict. B leaks too: “possible cause” and “causal attribution” differ mainly in modality, and “qualifier” is itself a stance marker.
>
> The minimal design asks two questions per claim. Is it entailed by the figures or stated assumptions, contradicted, or not established? Is it worded as possible, likely, or certain? For claims that are not established, those answers reproduce your possible, favored, and asserted readings. The existing whole statement scheme already does most of A’s work; it just isn’t applied claim by claim.
>
> 2. Fragments versus propositions
>
> Evidence labels need something that can be true or false. “Fewer orders” alone is not a claim, so its three different tags may reflect an undefined unit rather than a bad taxonomy.
>
> Three examples break the split:
>
> “South might have risen by $100” is entailed yet hedged, so both “supported” and “appropriately uncertain” fit.
>
> “South fell by $100” is contradicted, but A can only call it an unsupported assertion.
>
> “Fewer orders might explain the decline” hedges the explanation while arguably presupposing that orders fell, which no data shows. One span carries two claims with different statuses.
>
> To separate the disagreement types, have each reviewer paraphrase the claim before rating it. Different paraphrases indicate scope ambiguity. Matching paraphrases with different ratings indicate substantive disagreement.
>
> 3. Comparing the options
>
> The current dropdown is cheap but mixes evidence, wording, and function. The split describes more, but adds decisions and new overlaps. The simpler option applies the five existing readings to preselected claims, with optional unscored tags.
>
> I disagree with two inferences. The “could” versus “might explain” difference involved different selected spans, so it cannot be blamed on categories alone. And the lack of an intervention label matters only if some decision uses that label.
>
> The justifying improvement is higher independent agreement on whether a claim exceeds its evidence, without unacceptable extra time. The hypothesis fails if agreement doesn’t improve once every condition uses identical preselected claims. That would suggest any apparent benefit came from segmentation, not labels.
>
> 4. Low budget test
>
> Compare the current dropdown with the simpler option. Leave the split out unless the simpler option fails in a way the split specifically addresses.
>
> Write 24 fresh statements using new figures: 16 with one claim and 8 with two, giving 32 preselected claims. Include contradictions, hedged truths, and statements where modal words don’t reveal the answer. Freeze the items, intended key, and analysis plan first.
>
> Recruit four outside reviewers in two pairs. Split the items into balanced halves of 16 claims. Each pair rates one half per condition, with the assignment reversed for the other pair. Within pairs, reviewers take the conditions in opposite orders. Randomize items and separate contrast partners. This yields 32 claim pairs and 64 ratings per condition.
>
> Map both conditions to one outcome: exceeds evidence, does not, or unresolved. Report raw agreement out of 32, counting any pair with an unresolved rating as not agreeing. Add positive and negative specific agreement, unresolved ratings out of 64, and median time per statement. Treat chance corrected coefficients as secondary because sparse categories make them unstable. For tags, report per tag positive agreement with counts, and list pairs where both left tags empty separately.
>
> Lock original ratings before adjudication, and never use adjudicated labels to compute agreement.
>
> Proposed rule: adopt the simpler option only if it gains at least 4 agreeing pairs of 32, median time stays within 1.25 times the current approach, and unresolved ratings don’t increase. Otherwise keep the current approach. These are feasibility tolerances I chose, not empirical estimates, and passing would not establish general reliability.
>
> 5. What stays, and hard limits
>
> Keep the ten statements, whole statement labels, scores, and 21 highlights unchanged as development material. Keep describing 10/10 as a collaborative match to a draft key.
>
> One person can measure only their own consistency over time. AI agents can stress test instructions, but their errors may be correlated, so their agreement cannot substitute for human reliability or be pooled with it. This critique is also AI output. Overlapping contrast pairs are not independent evidence, and one small synthetic scenario supports no broad generalization.
>
> 6. Recommendation: defer
>
> Blockers are a written claim unit rule, a rule for combining claims into a whole statement label, a decision on contradicted claims, a frozen outcome mapping, and four outside reviewers. If you can’t recruit them, keep the current approach and make no reliability claim.
>
> Optional enhancements are B tags, reviewer notes, chance corrected coefficients, and a delayed self retest.

## ChatGPT assessment and pushback

- Accept the central criticism: the unit being scored is not well-defined. A highlight is a pointer to text, not necessarily an independently evaluable claim. The owner should continue to select evidence spans and record reasoning, but an evaluable proposition needs context, including its intended scope and conditions.
- Do not discard the analytical depth questions from the broader v2 methodology. A factual gate, analytical function, and usefulness serve different purposes, but extra span labels are not justified just because the phenomenon exists. Keep the taxonomy revision deferred, with optional tags as an exploratory feature only if useful.
- Claude's example about presupposition is intentionally ambiguous: a hypothetical cause may be read as entertaining the premise rather than asserting it happened. Record alternate readings without treating an arguable presupposition as a proven assertion. A proposition paraphrase should preserve negation, modality, and conditions; matching paraphrases help diagnose scope disagreements but do not prove all remaining disagreement is substantive.
- The suggested two questions answer a different issue from the suggested five-reading single-dropdown alternative. Write both conditions explicitly before testing. For a taxonomy-only comparison use the identical preselected claim units in both conditions; if testing manual segmentation versus preselection, report that separately rather than attribute a bundled improvement to the labels.
- Design must distinguish supported but hedged claims from unsupported causal certainty, contradiction from absence of evidence, and exact conditional arithmetic from real-world intervention predictions. Retain an unresolved status without penalizing a reviewer merely for flagging ambiguity.
- Calling unresolved pairs non-agreeing describes **resolved agreement**, not ordinary raw three-class agreement. Report both, plus coverage and per-class agreement. The numeric adoption thresholds are proposed feasibility tolerances (4/32 = 12.5 percentage points, 1.25× median time), not observed outcomes or statistically powered criteria. With only two reviewer pairs, pair effects and item clustering remain substantial; keep paired differences and denominators transparent. Improvement against a frozen independent adjudicated reference (where defensible) should also be considered so higher agreement is not merely shared error.
- Four external reviewers may be a reasonable pilot target, not a prerequisite for continuing development. If recruitment is infeasible, run a small single-owner delayed consistency check and separate AI stress tests instead, clearly disclosing that neither establishes independent human inter-rater reliability. Preserve the existing grading and original data while planning.

## Decision checkpoint

Claude recommends deferring the additional split. ChatGPT agrees that defining the unit and testing the simplest claim-level design should precede further implementation; the adoption rule and study conditions still require owner approval. No new run, taxonomy changes, score changes, recruitment, or merge has occurred.
