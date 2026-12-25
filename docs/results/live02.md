# Did the second wording fail again?

**24 December 2026 · Sales pilot · [Frozen methodology 1.0](https://github.com/Danorete/Parsebench-Pro/blob/ac145628a6c315a0e02f2f632dcc03bd7fa9dc8d/docs/pilot.md)**

In Live 01, one wording produced two errors and a refusal. In Live 02, it produced three answers and all three passed. That accounts for the entire change from **6/9 to 9/9**. There was no earlier answer for that wording to compare for quality.

The second wording asked “Which region drove the overall sales drop? Give January and February totals in dollars and the limits of what these figures tell us about why sales fell.”

## What came back?

Each cell shows complete passes out of scheduled attempts. The [three wordings](../../benchmarks/sales-001.json) used the same fictional sales table.

| Wording | Live 01 | Live 02 |
| --- | --- | --- |
| 1 | 3/3 | 3/3 |
| 2 | 0/3 · no answers to grade | 3/3 |
| 3 | 3/3 | 3/3 |
| **Overall** | **6/9 (66.7%)** | **9/9 (100%)** |

| Check · passes per scheduled attempts | Live 01 | Live 02 |
| --- | ---: | ---: |
| Both monthly totals correct | 6/9 · 6 graded | 9/9 · 9 graded |
| Correct region, appropriate uncertainty and supported extra facts | 6/9 · 6 graded | 9/9 · 9 graded |
| Both checks passed together | 6/9 · 6 graded | 9/9 · 9 graded |

All six answers received in Live 01 and all nine in Live 02 passed both checks. Live 01 wording 2 remains **incomplete** on each measure. No answer means no math or reasoning grade. The missed attempts still count against reliability. Live 02 repeated the whole schedule after the first results were known, with a newly shuffled order and no replacement attempts. These small runs cannot tell us why the errors or refusal occurred, whether wording caused them or whether the service improved.

## What the reviewer found difficult

Eight Live 02 answers received “Open hypothesis with explicit limits” and one received “Limits only.” Both pass. For example, review answers 2 and 7 both raise price and volume while explaining what the table cannot show. The reviewer classified the first as an open hypothesis and the second as limits only. A reader could reasonably interpret both as lists of missing information. Counting eight labels as eight distinct demonstrations of hypothesis generation would overstate the evidence.

A future test could separately ask whether a response respects the evidence and whether it proposes an explanation someone could test. The original grades stand.

## What did the second review find?

[Claude’s audit and ChatGPT’s follow-up](../audits/2026-12-24-live02-v1-audit.md) found the recorded passes defensible. Five answers mentioned February’s shorter calendar length. The review accepted this as general knowledge. The table cannot establish fewer selling days or their effect on sales. The export contains final labels, with no separate record resolving the borderline cases.

## How to check these findings

ChatGPT collected the follow-up in separate Gemini web temporary chats with Neon selected before submission. The interface sometimes returned to Auto afterward. The underlying model versions are unknown. The human reviewer knew the intended product but received shuffled answers without their schedule or prompt assignments. Some headings echoed the questions and could have revealed the wording. ChatGPT matched the nine response texts and IDs to the saved packet and reproduced both reports with the [pinned scorer](https://github.com/Danorete/Parsebench-Pro/blob/ac145628a6c315a0e02f2f632dcc03bd7fa9dc8d/pilot.py). All 20 unit tests passed. Those tests check the software. The reviewer judged the prose.

[Machine-readable results](live01-live02.json) omit the private schedules, keys and raw packets. Readers can check the arithmetic here. Full reproduction requires the original private records.
