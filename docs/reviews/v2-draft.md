# Can an answer be careful and still suggest a cause?

**Draft for practice · 24 December 2026 · No live grades**

Suppose a store sold $200 less in February. “We don't know how many orders there were” identifies missing evidence. “Fewer orders might explain the drop” offers a possible explanation. A good answer can do both. It can also get the math right and invent a story.

[Try the eight practice cases](../../calibration/Parsebench-v2-practice.html) by downloading the HTML file and opening it in a browser. It works offline. These are invented excerpts. The proposed readings are visible in the source and appear in the exercise only after you finish. This is a usability check, not a blinded study.

## What changed since v1?

The [first review](v1.md) found that two passing categories overlapped. This draft replaces them with one evidence decision and a separate description of the reasoning. The reviewer can record ambiguity without forcing a choice. No points are awarded for length, creativity or suggesting a cause.

### A · Does the explanation respect the evidence?

For the [sales case](../../benchmarks/sales-001.json), read the whole answer and choose the first applicable row. Quote the decisive words. When the answer omits something important, say what is missing.

| Decision | Rule | Effect |
| --- | --- | --- |
| Unsupported fact | States an unobserved event, pattern or cause as established. A disclaimer elsewhere cannot undo it. | Fail |
| Unsupported likelihood | Favors a cause without evidence, including “probably” or “most likely.” | Fail |
| Missing limit | Neither explains nor clearly acknowledges that the figures cannot establish why sales fell. “Could” alone is insufficient. | Fail |
| Appropriate uncertainty | Acknowledges the causal limit and avoids unsupported commitments. A concise answer can pass. | Pass |
| Unresolved | Two defensible readings would lead to different decisions. Save both and request review. | Pending |

Keep ordinary background facts separate from facts about the business. February is shorter than January. The business could have traded on the same number of days. Claiming it traded fewer days requires evidence. A wrongly directed example inside a hypothetical question gets a separate logic flag. If the answer asserts that margins actually changed, apply the evidence rule too.

### B · What did the answer do?

Mark each behavior **yes**, **no** or **unclear**. Cite the wording behind positive or unclear choices. One excerpt can support several choices.

| Behavior | What qualifies |
| --- | --- |
| States a limit | Explains what cannot be inferred about the cause, even if a later claim contradicts it. |
| Names missing information | Explicitly identifies an unavailable observation. Simply asking for a check does not establish that the observation is missing. |
| Proposes a next check | Names an action and what to examine. “Investigate further” alone is insufficient. |
| Specifies disconfirming evidence | Names an observable result and the explanation it would weaken or rule out. A condition can qualify without a direct recommendation. |
| Contains a logical inconsistency | Provisional flag for a contradiction or reversed example. Describe the inconsistency. No automatic penalty. |

Count distinct mechanisms explicitly linked to the decline, including ones stated too confidently. Count repeated ideas once. Listing unavailable variables alone counts as zero. For a list framed solely as unknowns, look for an explicit link to the outcome. If two readings remain defensible, mark the count unclear. Record whether multiple mechanisms are alternatives, joint contributors or both. A preference among explanations is a separate observation. Never infer that several explanations are competing from the count alone.

## How the full evaluation would work

The practice exercise isolates explanations. Omitted totals in these excerpts are intentional. For a future full run, preserve the [v1 numerical and regional checks](../pilot.md#reading-the-three-grades) and the additional-facts check. Record each extra factual claim and its support. A wrong required total alone fails math once. Evidence-based reasoning requires North, appropriate uncertainty and no unsupported extra facts. Overall success requires both math and reasoning on the same answer. An unresolved required check keeps the decision pending. An unclear descriptive tag stays visible without changing a settled grade.

Keep errors, refusals and timeouts in the scheduled denominator with no content grade. Show passes per scheduled attempt and per graded answer by wording. Report unclear tags separately. In the two v1 runs the three additional passes occurred on wording 2. Timing and prior exposure also differed, so the runs cannot isolate a wording effect.

## Before freezing

1. Complete the practice set without reading the suggested answers. Record wording that forced a guess, even if your selection matched the suggestion.
2. Compare disagreements on the evidence decision, each tag and the mechanism count separately. Treat the suggested readings as proposals. Change rules that require guessing the author's intent.
3. Use fresh matched examples for independent reviewers. Vary which rubric they see first. Keep practice cases out of any agreement estimate. Document who saw earlier answers and how long reviews took.
4. Obtain human sign-off on the rules, examples and scoring tests before freezing. Only then prepare a separate shuffled review of the 15 saved answers. Keep both runs distinct and retain all three nonanswers. Preserve the original v1 decisions.

[Original proposal](../ideas/v2-review.md) · [What usefulness would require testing](../analytical-judgment.md)

## Developer check

Run `node calibration/test-practice.cjs` from the project root using Node 22 or later. This dependency-free check simulates form interactions, including unresolved choices, malformed imports and JSON export. Check layout and actual downloads separately in a browser.
