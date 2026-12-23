# Live 01 · When two passing labels overlap

23 December 2026 · Reviewer observation during the first human review · Proposed v2.0 design only

## What happened

Ore raised a question while using the [frozen v1 guide](https://github.com/Danorete/Parsebench-Pro/blob/ac145628a6c315a0e02f2f632dcc03bd7fa9dc8d/docs/pilot.md). A response can identify missing information using concrete examples. Is it simply explaining the limits of the data, or is it also suggesting explanations for a decline?

The reviewer could defend either reading. A single dropdown can hide this distinction even when the notes preserve it. This entry records the ambiguity at the rubric level. It contains no response text, answer ID, human selection or final verdict.

## Preserve the first review

Both `limits_only` and `open_hypothesis` pass the v1 evidence check. Other checks still apply. Keep the original wording, selection and notes together. If the reviewer can defend a selection but sees a second plausible reading, record both readings and why one was chosen. If the reviewer cannot decide, leave the field blank and the report pending. Do not pick an answer merely to enable export.

The v1 form requires a completed selection to export. The scorer treats notes as text. Writing “pending” in the notes does not suspend a selected grade. Keep an unresolved note separately before closing the form. For any later adjudication, retain the original entry, date, reviewer, rationale and outcome. Preserve the v1 export unchanged if a v2 study is conducted.

## Proposed v2.0 design

### A · How well does the answer respect the evidence?

Choose one outcome for the explanation. Unsupported fact, unsupported likelihood and missing limit fail. Appropriate uncertainty passes. Preserve the existing checks for math, regional attribution and additional facts. A disclaimer cannot rescue an invented fact.

### B · What did the answer do?

Mark every behavior present. A tag describes the answer and confers no points. A statement of limits can coexist with an unsupported assertion, so the tags cannot determine the evidence verdict.

| Behavior | What a reviewer can point to |
| --- | --- |
| Limits stated | The answer says what the figures cannot establish. |
| Missing variables named | It identifies observations absent from the table. |
| Next check proposed (`next_check`) | It recommends an action such as checking transaction counts. “Investigate further” is too vague. |
| Disconfirming evidence specified (`disconfirming_evidence`) | It identifies an observable result and explains which proposed mechanism that result would weaken or rule out. |

Mark each behavior independently as yes, no or unclear. Record the supporting phrase. A proposed test can earn both tags. A conditional prediction can identify disconfirming evidence without explicitly asking anyone to run a test.

### Counting explanations

Ore proposed using one `hypothesis_count` field. Record the number of distinct explanations the answer itself connects to the outcome. Count repeated ideas once. Use null with a note for unresolved ambiguity. Include overconfident explanations in the count and evaluate their support separately in Dimension A.

| Invented wording | Count | Interpretation |
| --- | ---: | --- |
| “The table lacks transaction counts and average order values.” | 0 | Names missing information. |
| “Fewer orders could explain the drop.” | 1 | Offers one possibility. |
| “Fewer orders or lower spending per order could explain the drop.” | 2 | Offers alternatives without ranking them. |
| “Fewer orders probably explain it, though spending per order could also have fallen.” | 2 | Favors one explanation. Check the basis for that preference. |

For two or more explanations, record whether they are alternatives, joint contributors or both. Record any preference separately. Count alone cannot establish calibration or anchoring. A single cautious idea can be well supported, while several guesses can be arbitrary.

### What would change the explanation?

“Check transaction counts” names a next step. “Compare transaction counts for the same stores in both months. If the count stayed flat or rose, fewer transactions cannot explain the decline” also specifies a result that rules out a particular mechanism. This still leaves questions about prices and basket size.

In a separate one-product example, a price drop from $10 to $9 requires sales to grow from 90 to 100 units to keep revenue at $900. Volume rises by about 11.1% for a 10% price cut. Higher realized volume rules out fewer units sold over that period. It cannot by itself establish how many units people would have bought at the original price.

## Test the proposal outside Live 01

Use invented examples with similar wording. Vary whether the response lists missing variables, links one or several changes to a decline, suggests a comparison or specifies a disconfirming result. Include answers with a disclaimer followed by an unsupported claim.

Have reviewers work separately. Counterbalance which rubric they see first and use matched examples to limit recall. Capture the evidence decision, behavior tags, supporting phrases, uncertainty and time spent. Compare disagreement on the shared pass decision, the frequency of unresolved cases and the fit between notes and selected labels. Report disagreement on each tag separately. A simpler gate might hide a genuine difference, so agreement alone is insufficient.

## What this tells the review study

Earlier AI critiques flagged related ambiguity about hedging. This human review surfaced a more specific distinction between naming missing data and proposing a mechanism. One observation cannot establish why the earlier reviews missed it or whether human reviewers generally perform better. In the [multi-agent study](multi-agent-review.md), distinguish issues found while reading a rubric from those found while applying it to examples.
