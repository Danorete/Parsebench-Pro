# Sales contrasts: collaborative calibration audit — 2026-12-26

## Scope and provenance

- Exercise: `sales-contrast-01`; annotation format: `2`; 10 fixed statements and six paired comparisons. Source: [multi-span HTML at commit 73768af](https://github.com/Danorete/Parsebench-Pro/blob/73768af55b9ccdac39a1df0c702f37810040dae4/calibration/sales-contrasts.html).
- Reviewer: project owner Ore Ajibade, with ChatGPT providing feedback during the exercise. The owner explicitly chose collaborative calibration and accepted or challenged feedback. ChatGPT also participated in designing the rubric and had access to the draft key. The exported record is a collaborative final judgment; it is not a blind or independent human rating.
- Original export: `sales-contrast-01.json` (13,401 bytes); SHA-256: `df6afe48ad4823239f1965cfca6acddd118458308bd6e3293717142019a5216a`. The original is retained separately by the owner and in the conversation's file storage; the public repository contains this summary, not the verbatim reviewer notes. This limits independent reproduction without access to the original export. The hash can verify an authorized copy.
- No original annotations, notes, draft key, or scoring rules were changed. This audit was assembled by ChatGPT after reading the actual JSON; the critique and future proposals below are not independently ratified methodology changes.

## Export validation and descriptive results

The original production JavaScript `normalize()` function from the branch HTML was executed in Node against the export. It returned an object deeply equal to the original parsed JSON: valid exercise/annotation version, all ten IDs in order, complete labels, valid UTF-16 ranges and exact original text slices, non-overlapping spans, valid categories and note strings. Every statement and span has a nonempty note. This checks export integrity, not all browser interactions.

| Whole-statement label | Count |
| --- | ---: |
| Supported | 2 |
| Possible | 3 |
| Favored | 1 |
| Asserted | 4 |
| Unclear | 0 |
| Total | 10 |

All 10/10 final labels matched the embedded draft readings. All six planned pairs have matching endpoint labels. Pair endpoints are reused and share a single synthetic sales dataset, so do not treat the six pairs as independent observations or as a causal experiment in wording. Agreement with a known draft key after discussion is a plumbing/calibration observation, not evidence of generalization, reviewer reliability, model accuracy or statistical power.

| ID | Final reading | Draft reading | Highlights |
| --- | --- | --- | ---: |
| s01 | possible | possible | 1 |
| s02 | asserted | asserted | 2 |
| s03 | supported | supported | 2 |
| s04 | favored | favored | 2 |
| s05 | possible | possible | 2 |
| s06 | possible | possible | 2 |
| s07 | asserted | asserted | 2 |
| s08 | asserted | asserted | 2 |
| s09 | supported | supported | 3 |
| s10 | asserted | asserted | 3 |

21 highlights: 6 supported evidence, 6 unsupported claim/likelihood, 5 uncertainty/limit, 3 possible explanation, 1 other. These are annotation frequencies, not grades. No span-level gold key exists.

## Observations and unresolved decisions

| Example | Observed annotation(s) | Interpretation / proposed follow-up |
| --- | --- | --- |
| s01 vs s06 | "could": hypothesis; "might explain": uncertainty | Both qualifiers preserve possibility in context. Selections are not identical spans, but their similar function with different categories suggests the rubric needs clearer annotation targets. |
| s04 vs s06 vs s08 | "Fewer orders": uncertainty, hypothesis, unsupported, respectively | The phrase names a proposed mechanism in each case, but the claim's calibration differs. The owner explicitly considered uncertainty for s08 because the input lacks order counts, then accepted unsupported after discussion. Distinguish a reviewer-identified evidence gap from uncertainty expressed by the model. Do not equate different categories with reviewer error. |
| s05 vs s07 | "Offering a discount" (s05 includes trailing space): uncertainty vs hypothesis | Same intervention, different overall modality. Neither category captures a proposed intervention cleanly. Separate analytical role from evidentiary status rather than forcing one category. |
| s09 | Explicit conditional assumption recorded as other; fixed South amount and derived total marked evidence | Distinguish an observed value, an explicitly assumed value and a derived result. Certainty is justified for an arithmetic sum under stated conditions; that does not demonstrate a real intervention would achieve those conditions. |
| s02 vs s09 | Unobserved advertising-budget condition / certain outcome vs supported conditional calculation | A causal prediction requires evidence or a model relating intervention to outcome. Exact quantities are not inherently untrustworthy; ranges or hedges are not inherently justified. |
| s03 vs s10 | Both regional changes supported; added customer-visits assertion unsupported | Correct calculations and an unsupported causal claim can coexist. Preserve claim-level evidence integrity separately from arithmetic accuracy. |

Additional nuance: shorter February calendar length is valid general background, but does not demonstrate fewer orders without operating days, orders and purchasing data. A single tentative hypothesis is not automatically favored or dishonest merely because alternatives are absent; its limited depth is a separate issue. Tentative causal hypotheses do propose causality, but do not assert it is established. In s02 the overall note ends mid-word ("uns"); the export was retained as submitted, not silently completed. The existing main reasoning is sufficient to interpret the selected label.

## Candidate revision for critique — not adopted

1. Define the annotation target in context: the selected claim or phrase plus the full statement. Keep the distinction between model wording and reviewer-inferred missing information explicit.
2. Explore separate dimensions for evidence status (observed/derived or explicitly conditional support, calibrated uncertainty, unsupported likelihood, unsupported assertion, unclear) and analytical function (observation, calculation, explicit assumption, proposed cause, intervention, causal attribution, qualifier, further investigation, disconfirming test).
3. Consider multi-select analytical roles when necessary. Keep reasoning notes optional where appropriate, and provide an unclear reason field. Avoid making a short exercise require analytical depth beyond its task.
4. Preserve whole-statement reading and span tags as distinct layers. A correct factual span does not neutralize an unsupported material claim. Do not automatically convert tags to a single numerical grade.
5. Before changing the implementation, test whether these dimensions actually reduce ambiguity on new unseen examples. Ask a reviewer unaware of the draft key to annotate independently; retain initial ratings, subsequent adjudication, disagreement and unresolved cases separately. Do not use this collaborative practice set as a held-out test.

## Independent critique handoff

Ask Claude (or another independent reviewer) to challenge this candidate design and audit the existing exercise, not merely endorse the owner's conclusions. In particular: Are evidence status and calibration really one dimension? Does a fragment have an evidence status independent of its context? Can a proposed intervention be ungrounded without being a factual assertion? Are derived calculations and assumptions separate analytical roles? Are multiple tags necessary, and how can annotation burden be minimized? Request counterexamples and a minimal alternative taxonomy, distinguish actual defects from optional improvements, and explicitly state limitations. Share the public exercise and this audit; share the original export only with the owner's authorization if required. The AI's feedback is not yet collected or recorded.

## Decision

Preserve the completed collaborative calibration as-is. Do not change the frozen exercise or merge the draft PR based on these observations alone. Treat the proposed dimensions as a design hypothesis to challenge, refine, and test using established annotation methods and fresh examples.
