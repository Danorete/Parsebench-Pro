# Claim methodology: round 2 challenge and Gemini review — 2026-12-26

## Provenance

This follows the [collaborative sales calibration](2026-12-26-sales-contrast-collaborative-calibration.md) and [Claude's initial critique](2026-12-26-claude-claim-unit-methodology-review.md). The owner agreed that highlights should remain evidence pointers, not automatically scored claims, and that evidence relation should be distinguished from expressed confidence. He asked ChatGPT to challenge Claude's recommendations, particularly their practicality for a solo student, and to bring Gemini back into the review. No rubric revision or pilot has been authorized by this discussion alone.

- [Claude conversation](https://claude.ai/chat/10ed3acb-8465-3a59-9c1f-aa455c692a1a): UI displayed Opus 5.6 Medium; second round in the same chat, one completed response.
- [Gemini conversation](https://gemini.google.com/app/9fa6bf9444b8b116): UI displayed Neon; new chat with the synthetic examples and proposed design but not Claude's replies. The first response was stopped before text appeared; one follow-up asked it to complete the original request. One completed response. This is separate elicitation, not statistical independence or blind evaluation of models.
- Both were asked for critique only, no browsing, tools, external actions or edits. No private raw reviewer export was sent. Model names are UI labels, not verified API build IDs. Usage/cost was not exposed.
- ChatGPT summarizes and critiques the reviewers here; neither is a human external reviewer. Their agreement is not validation.

## The counterproposal sent to Claude

1. Agreement can be shared error; independently check mechanical claims against a frozen reference, and handle interpretation-sensitive cases separately.
2. Four outside humans are desirable for human reliability but not a blocker for a solo feasibility pilot. Proposed delayed single-owner crossover/retest with random ordering, hidden key, locked ratings, disclosed memory and order effects; separate fresh-chat AI stress tests.
3. Report ordinary three-class agreement, resolved agreement and coverage separately. Distinguish justified ambiguity, avoidable confusion and missing responses.
4. Compare identical preselected propositions to isolate label design. Ask which exact baseline/alternative is intended; preserve scope, negation, conditions and modality; retain unscored highlights. A hypothetical premise need not be asserted as fact.
5. Decide feasibility thresholds before collection; do not tune them to results or infer population reliability from one reviewer.

Claude was explicitly instructed to disagree or qualify when warranted, offer counterexamples and determine whether the proposed experiment would earn its cost.

## Claude's reply

Claude's verdict: **ChatGPT is right on most of the measurement points, but its solo crossover won't earn its cost. A smaller, one-pass usability check might.**

- Correctness: agrees shared error is a problem; arithmetic can verify some reference entries without a second human. Counterexample: both formats might classify a clear false regional change perfectly but fail on the apparent presupposition in "The drop in orders might explain the decline." Mechanical items alone may not be sensitive to the intended distinction.
- Feasibility: retracts its earlier outside-human blocker for development. Rejects the proposed crossover: the owner knows the design hypothesis, cannot unlearn a new labeling scheme, and later baseline judgments are contaminated by learning, memory, practice and item effects. A retest could show consistent mistakes. Fresh AI review cannot establish human inter-rater reliability.
- Unresolved: agrees that its earlier metric conflated disagreement and abstention. Suggests reporting both plus coverage. Warns against free credit for unclear; suggests identifying ambiguous items in advance and requiring the reviewer to name both readings; distinguishes confusion on determinate cases and skipped/lost data.
- Unit and labels: acknowledges its first alternatives were muddled. Baseline = the five existing whole-statement readings applied to each preselected claim; candidate = evidence relation (entailed, contradicted, not established, unclear) plus wording confidence (possible, likely, certain). Entailed maps to follows; not established maps by modality; unclear stays unclear; contradictions lack a distinct baseline home; hedged true statements lose underclaiming information in the baseline. Evaluate conditionals as conditionals rather than treating their premises as asserted. Retracts universal presupposition claim: "Fewer orders might explain the decline" may entertain the premise, whereas "the drop in orders" more strongly presupposes it.
- Thresholds: agrees numeric tolerances must be set before data, using counts. Its original 4/32 and 1.25× were judgments, not empirical values.
- Minimal check: paper mapping first, then 12 new claims (new figures; contradictions, hedged truths, conditions, hypotheses, overclaims, at least two deliberate ambiguities) with hidden proposed key. Owner rates once, paraphrases, locks results; verify arithmetic and rules, log key corrections. Suggested go rule: no contradictions or hedged-truth errors, at most one other determinate error, both readings named for justified unclear, no determinate claim impossible to place after rereading. Passing means worth further testing, not adoption or comparative superiority. If information about contradiction or underclaiming will not be used, skip even this.
- Outside humans: required before asserting others can apply the scheme consistently, claiming comparative benefit for reviewers, or relying on ambiguous judgments as dependable reference. Two independent human raters are minimum to observe inter-rater agreement, not enough to generalize.

## Gemini's separate critique

Gemini received the same development facts, the candidate two-field design, and the solo feasibility constraints, not Claude's answers. Its additional examples and recommendations:

- "North’s drop in foot traffic drove total sales down $200": net change supported, foot-traffic premise and causal attribution not established.
- "South might have fallen $100 in February": core direction contradicted by the table despite possibility wording. A one-axis rubric could mistakenly classify this as a harmless hypothesis.
- Preselect identical propositions for both conditions. Gemini suggests splitting compound sentences when verifiable data and an unestablished cause/presupposition coexist, and precedence for contradiction and unsupported causality.
- Preserve the evidence field and modality, but **collapse certainty to hedged / assertive / unclear** rather than possible / likely / certain / unclear.
- Unlike Claude, recommends a 20–30-proposition A/B pilot with 7–14-day washout, shuffled order and hidden key. Explicitly acknowledges carryover and bias. Reports all and resolved denominators separately. Correctness applies to objective reference items; intra-rater repeatability requires repeated ratings; AI review is not human IRR.
- Suggested go/no-go: 100% mechanical correctness, repeatability at least baseline, unclear rate neither zero nor >30%, and time cap such as 60 seconds per proposition. These figures are proposed tolerances, not observed results.
- Warns that excluding unclear from agreement can inflate it, penalizing unclear encourages guessing, and human-AI agreement can be shared error.
- Keep unscored highlights and proposition-level evidence/stance; defer tags, response-level usefulness ratings and reliability claims; stop expanding the taxonomy and move toward real model testing.

## ChatGPT's assessment: genuine disagreements still matter

| Issue | Claude round 2 | Gemini | ChatGPT's position for owner discussion |
| --- | --- | --- | --- |
| Minimum pilot | One-pass 12 claims, not crossover | 20–30 claims, delayed A/B | Start with Claude's low-cost one-pass instruction check after paper mapping. It cannot establish superiority. Defer comparative test until a specific need is established. |
| Modality granularity | possible / likely / certain | hedged / assertive / unclear | Keep possible vs likely as a candidate distinction: "might" and "probably" are not equivalent and this project already found their difference valuable. Gemini's suggestion could erase unsupported likelihood. Allow unclear when scope or stance cannot be resolved. Test costs before adoption. |
| Unclear | Predesignated ambiguity + identify both readings | Proposed 0–30% band | Do not require a fixed unclear percentage. Appropriate unresolved rate depends on item composition; do not make the reviewer hit a quota. Document explanations and a separate provisional reference. A newly discovered defensible reading may challenge the predesignated key. Preserve original data and log an adjudication later. |
| Correctness | Mechanical key insufficient for pragmatics | 100% mechanical correctness | Keep objectively verifiable calculations separate from interpretation-specific judgments and test hard cases, not only easy arithmetic. A frozen draft reference is not independently validated gold. Report corrections and denominators. |
| Claim unit | Complete propositions retaining condition/stance | Split mixed clauses, precedence rule | Do not use "any contradicted element" as blind precedence across scopes: a statement can reject, quote, negate or condition on a false proposition without asserting it. Extract separately evaluable material claims if warranted, preserve context and distinguish presupposition from explicitly entertained premise. |
| Usefulness | No mandatory per-claim behavior tags | Defer even response-level usefulness | Retain prior response-level exploratory measures in existing development methodology. Defer expansion/testing of them, not their existence. |

Important correction: two passes with different rubrics do not by themselves measure **within-rubric** repeatability. A comparative design would need repeated ratings under each rubric, equivalent units and clear order/learning limitations. This further raises the cost of the Gemini proposal. Claude's single-pass design instead asks whether the instructions are usable at all.

A proposed minimal next check, pending owner approval: write a short claim unit and mapping specification; freeze a small fresh set of 12 propositions with a separate key; balance clear contradictions, hedged known truth, conditional calculation, tentative mechanism, unjustified likelihood/certainty and at least two genuinely ambiguous cases; collect one unassisted human first pass (with key not shown), time and reasons for uncertainty, then audit. Time cap and error tolerances must be decided before launch; do not assert improvement over baseline. For ambiguous items, assess whether the reasoning identifies plausible competing readings rather than treating the draft key as unquestionable.

The current ten statements, 21 annotations, scoring, and previous live research remain untouched. No new method adopted, no pilot run, and no merge. Future human recruitment is a requirement for public claims about human inter-rater reliability, not for learning the limits of a personal tool.

## Why this matters to the project story

The owner and ChatGPT thought separating evidence status from analytical function resolved their disagreement. Claude exposed another conflation: evidence relation and expressed confidence were still mixed, and the object being labeled was ill-defined. The next challenge made ChatGPT's own proposed study smaller; Gemini independently corroborated the hedged contradiction risk but introduced a new disagreement on confidence detail, unclear rate and the cost of a comparative test. This is not a story of AI consensus or agents validating themselves. It is a record of a human identifying a problem, an AI suggesting an imperfect solution, another AI challenging it, and the owner retaining control of the next decision. The failure mode is part of the evidence, not something to hide. 
