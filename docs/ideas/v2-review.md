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
| Competing hypotheses floated | It links two or more possible explanations to the outcome without needing to favor one. |
| Falsification or next check proposed | It suggests a concrete comparison or describes evidence that would weaken a proposed explanation. |

Two design questions remain. Where does a single tentative explanation belong? Can reviewers distinguish asking for more information from specifying what would weaken a hypothesis? Test these boundaries before adopting the tags.

## Test the proposal outside Live 01

Use invented examples with similar wording. Vary whether the response lists missing variables, links one or several changes to a decline, suggests a comparison or specifies a disconfirming result. Include answers with a disclaimer followed by an unsupported claim.

Have reviewers work separately. Counterbalance which rubric they see first and use matched examples to limit recall. Capture the evidence decision, behavior tags, supporting phrases, uncertainty and time spent. Compare disagreement on the shared pass decision, the frequency of unresolved cases and the fit between notes and selected labels. Report disagreement on each tag separately. A simpler gate might hide a genuine difference, so agreement alone is insufficient.

## What this tells the review study

Earlier AI critiques flagged related ambiguity about hedging. This human review surfaced a more specific distinction between naming missing data and proposing a mechanism. One observation cannot establish why the earlier reviews missed it or whether human reviewers generally perform better. In the [multi-agent study](multi-agent-review.md), distinguish issues found while reading a rubric from those found while applying it to examples.
