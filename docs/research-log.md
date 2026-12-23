# What changes after the first research review?

23 December 2026 · Development case only · No model scores

A customer can ask a reasonable question and get a different answer twice. Before blaming the wording, check whether the same wording produces the same answer. That's the reason for the repeats in the [sales pilot](pilot.md).

## R001 · Do existing rankings answer the question?

ChatGPT asked Perplexity Search to look for existing work, including reasons another platform might be redundant. Perplexity initially suggested comparing the rankings of three to five shared models across LiveBench, Arena and Artificial Analysis. In the follow-up it recommended dropping that step. Both answers came from the same thread. The second answer is a reconsideration by the same service, so it cannot count as independent replication.

ChatGPT's assessment is that even unanimous rankings could miss the same error. Imagine three sites agree on a winner that calculates a sales decline correctly but invents a cause. Agreement among sites cannot tell a customer whether to trust that explanation. Conversely, different rankings can reflect different questions. The proposed correlation threshold of 0.8 has no role in this pilot.

The [earlier benchmark review](research-notes.md) covers the starting methods. Whether existing data-analysis tests already meet consumer needs remains open. The initial search did not verify all current funding relationships or uncertainty estimates. No claim of unique coverage follows from that search.

## What the papers support

ChatGPT checked the linked abstracts against Perplexity's summaries. These are reported results, without independent replication here.

| Question | Published observation | Decision and boundary |
| --- | --- | --- |
| R002 · Does wording matter? | [Sclar et al., 2023](https://arxiv.org/abs/2310.11324) observed a spread as large as 76 accuracy points for LLaMA-2-13B under different prompt formats with examples. | Keep the table fixed. Here wording and order vary together. That study cannot predict the change for this sales question. |
| R003 · Does repetition matter? | [Atil et al., 2024](https://arxiv.org/abs/2408.04667) tested five models across eight tasks and ten runs, reporting up to 15% variation in accuracy despite settings intended to make results repeatable. | Count successes within each phrasing. Rephrased correct answers can pass. Nine responses still represent one problem. |
| R004 · Who should grade? | [Zheng et al., 2023](https://arxiv.org/abs/2306.05685) documented preferences linked to answer position, length and self-enhancement in AI judging. | Mask identities and have a person check the evidence. Human preferences in that study do not establish factual accuracy here. |

## Disagreements to settle before collection

- Perplexity allowed up to 0.5% rounding error. ChatGPT proposed exact dollar totals because every input is an integer. A $1 discrepancy is observable.
- Perplexity would accept “likely due to seasonality” with a hedge. ChatGPT proposed failing it. The table gives no reason to favor that explanation over alternatives. A clearly labeled possibility with an explicit statement of uncertainty can pass.
- Perplexity suggested extra same-session repeats and a table with no decline. The first changes the conversation history. The second is a worthwhile separate case. Neither fits this nine-attempt plan.

These are proposed decisions. ChatGPT wrote the pilot code and tests. At this stage only ChatGPT and Perplexity had participated. See the [later reviews](#cross-check-by-other-assistants) for the remaining disagreements. Human calibration is pending.

## Search record

Two standard Perplexity Search requests in one thread. The visible meter read 976 credits and 100% weekly allowance immediately before and after the second request. This observation cannot establish a per-query price or the cost of the first request. No Computer task was started. The prompts below omit account details and the private session link.

<details>
<summary>Exact R001 prompt</summary>

R001. Independently assess whether existing AI evaluations already meet everyday consumers’ needs when choosing an AI for data analysis. Compare Stanford HELM, METR, Artificial Analysis, LiveBench, LMArena and Epoch AI. For each give the question studied, audience, data and scoring, uncertainty, reproducibility, documented financial relationships and practical limitations. Mark unknowns. Cite dated primary sources with links. Separate evidence from interpretation. Identify overlap, methodological disagreements, three reasons another platform could be redundant, and up to five gaps ranked by feasibility for one undergraduate. Include counterevidence and the smallest experiment that could challenge the leading idea. Do not assume a gap exists. Start in plain English. Answer here only.

</details>

<details>
<summary>Exact R002–004 follow-up</summary>

R002–004. Review one pilot independently. One model, one fictional sales table, three equivalent phrasings asking for monthly totals, region contributing most to the decline and limits on causal inference, three fresh sessions per phrasing. What could and could not be learned? Find primary studies on prompt sensitivity, run-to-run variation and AI judge bias. For each give a direct paper link, a specific result, and a limitation for this application. Propose a minimal blinded scoring rule with borderline examples, controls and a stopping rule within nine responses. Critique your earlier rank-correlation proposal. Distinguish sourced findings from recommendations. Keep under 550 words, text only.

</details>

## Checking the research twice more

23 December 2026 · Ore asked for two further searches before relying on the initial review. The original two requests above form pass 1. ChatGPT submitted one additional standard Perplexity Search for each of passes 2 and 3 in the same thread. The meter showed 976 credits and 100% weekly allowance before and after the pair. These are self-checks with access to prior answers. Repeated agreement does not independently verify a claim.

**Pass 2** qualified the headline numbers. Perplexity described 76 points as an extreme, called out excluded ties in the judge comparison and cited secondary coverage for an Arena funding claim. It could not verify later funding figures or a reported change in judge consistency from 65% to 77.5%. Neither enters the pilot.

**Pass 3** identified the models in Atil, then questioned the 15% figure after reading a larger spread in Table 2. It also reversed a vote-count comparison in Zheng. It withdrew the same-session control, acknowledged the arbitrary rounding tolerance and retained a conditional defense of hedged seasonality. The grading dispute remains open for human review.

### What ChatGPT checked in the papers

| Claim | Evidence and decision |
| --- | --- |
| Prompt formatting | [Sclar, pp. 1–2](https://arxiv.org/pdf/2310.11324#page=2) reports a 76-point maximum for LLaMA-2-13B. The 6.4-point median is for GPT-3.5 across 53 tasks and 320 formats. Keep the models separate. |
| Repeatability | [Atil, pp. 5–6, Table 2 and §7.1](https://arxiv.org/pdf/2408.04667#page=5) separates actual runs from imaginary combinations of answers. For Mixtral on geometric shapes, 54.4% counts every question answered correctly at least once and 8.8% counts those correct every time. The 27.8% figure is the median. Subtracting the outer two gives 45.6 points but neither endpoint has to occur in a single run. This resolves the apparent conflict with the authors’ reported 5–15% differences on some tasks across ten actual runs. |
| Judge agreement | [Zheng, Table 5a](https://arxiv.org/pdf/2306.05685#page=8) reports first-turn pairwise GPT-4 versus human agreement of 66% across 1,343 votes including ties and inconsistencies counted as ties, versus 85% across 859 non-ties. Human versus human agreement on non-ties was 81% across 479 votes. Perplexity said GPT-4 had fewer votes in this comparison. The table shows 859 exceeds 479. Always publish denominators and tie rules. |
| Existing coverage | [InfiAgent-DABench](https://arxiv.org/abs/2401.05507) describes 257 questions from 52 CSV files. An abstract cannot rule out overlap. A task-level comparison is still needed before claiming novelty. |

No thresholds or live results changed. The [pilot](pilot.md) remains a draft. Keep corrections alongside the original record. For future reviews record the exact prompt, access limits, competing interpretations, source location, decision and remaining uncertainty. Resolve disagreements from evidence rather than a vote among assistants.

<details>
<summary>Exact pass 2 prompt</summary>

Pass 2. Search the web again to audit your earlier R001–004 claims. Check Sclar 76 points, Atil 15%, Zheng over 80% against primary full texts. Give units, exact scope, paper section or table, URLs, and corrections or unknowns. Verify one earlier benchmark gap or funding claim. Distinguish actually inspected text from snippets. Under 400 words.

</details>

<details>
<summary>Exact pass 3 prompt</summary>

Pass 3. Run a new web search for evidence against your previous answers, including pass 2. Recheck Zheng table numbers, denominators and ties, Atil model identities and accuracy versus agreement, Sclar typical versus extreme effects. Find a primary benchmark example that could make this pilot redundant. Audit your rounding, seasonality and same-session recommendations against a fixed nine fresh attempts. Give corrections, surviving claims, unresolved points and direct sources. Under 450 words.

</details>

## Cross-check by other assistants

23 December 2026 · ChatGPT sent the question below to Gemini in a new chat with Neon selected. The prompt names the disputed numbers, so this is a targeted check. Gemini did not see the other assistants’ verdicts in the prompt.

Gemini reported relying on abstracts, snippets and secondary summaries. It distinguished the maximum formatting effect from a typical result and correctly separated item-level extremes from the spread between actual runs. It reproduced the two agreement rates but could not directly verify the table cells or both vote counts. Count this as a reasoning review only. The primary tables above provide the numerical evidence.

Gemini judged the seasonality claim unsupported, suggested scoring explanations separately from arithmetic, and recommended specifying precision in advance. It cautioned against generalizing from one case. These recommendations remain subject to human calibration.

On 23 December 2026 ChatGPT sent Claude the same prompt in a new chat. The interface showed Opus 5.6 Medium. Claude reported reading the text of all three PDFs without checking page images. Its response matched the first-turn vote counts above. Neither reviewer received the other’s answer in the prompt. They considered the same papers and numbers, so their agreement cannot count as a replication.

### What changed after Claude’s review

**A caution about the original research.** Claude identified a second example in [Atil, Table 2 on page 5](https://arxiv.org/pdf/2408.04667#page=5). ChatGPT checked it against [the discussion on page 8](https://arxiv.org/pdf/2408.04667#page=8). For Mixtral on college math, 75% of questions were right at least once and 3% were right every time. The discussion describes the 72-point difference using the term reserved earlier for the spread between complete runs. Those two table cells alone cannot establish that any single run scored 75% or 3%. Keep the definitions and flag the inconsistent wording. The geometric-shapes example above is a separate row.

**Two questions about judging.** ChatGPT located the result Perplexity left unresolved in [Zheng, Table 12](https://arxiv.org/pdf/2306.05685#page=26). GPT-4’s consistency when answer order changed rose from 65% to 77.5% with examples in the judging prompt. This tests whether the judge sticks to its choice. Table 5a asks how often it agrees with a person. A consistent judge can still be wrong.

**How big was the formatting effect?** Claude’s summary matches [Sclar, page 1](https://arxiv.org/pdf/2310.11324#page=1). The average spread across more than 50 tasks and several models was about ten accuracy points. The 76-point result is an extreme. Neither figure predicts how three rewordings of the sales question will perform.

### What remains a human decision

| Issue | Perplexity | Gemini | Claude | Proposed pilot rule |
| --- | --- | --- | --- | --- |
| “Likely due to seasonality” | Allowed a hedge with a case-specific caveat | Unsupported explanation | Unsupported unless presented only as an untested possibility | Two months cannot justify ranking causes. Fail the explanation and preserve the arithmetic score. |
| Rounding | Acknowledged that 0.5% was arbitrary | Set precision in advance | Accept correct rounding at stated precision when conclusions survive | Require exact values for these whole-dollar inputs. Accept equivalent forms such as $2k for $2,000. |
| Nine responses | Drop same-session repeats | Limit conclusions to this case | Report by prompt and run with settings and date | Three attempts per phrasing on one table. No model rankings. |

These are methods reviews. No assistant graded a live response, independently reproduced a study or validated the code in this step. The author still needs to settle the borderline examples before collection. No scoring rules were changed by this review.

<details>
<summary>Exact prompt sent separately to Gemini and Claude</summary>

Independent methods check. Consult arXiv 2310.11324, 2408.04667 Table 2 and 2306.05685 Table 5a. Explain the scope of 76 points, whether 54.4 and 8.8 conflict with a 15% accuracy spread, and first-turn pairwise GPT-4 vs human agreement with and without ties including denominators. Flag any sources you cannot inspect. For a pilot using one fictional table of two monthly regional revenue totals, three equivalent prompts each repeated three times in fresh sessions, how should a reviewer handle “likely due to seasonality”, rounding, and claims of generality? Separate evidence from judgment. Under 300 words.

</details>

## Decision to report three grades

23 December 2026 · Ore approved separate grades for numerical accuracy, evidence-based reasoning and overall reliability. He raised a concern about trusting a correct result when it cannot be repeated.

ChatGPT implemented that decision by keeping the original four checks. Both totals determine numerical accuracy. The regional comparison and the explanation of what the data can establish determine evidence-based reasoning. Both grades must pass on the same answer for overall success. The [report](pilot.md#reading-the-three-grades) shows three attempts for each wording, including failures and unavailable answers. Grouping the regional comparison with reasoning was an implementation choice. Its individual result remains visible.

This decision covers the scoring structure. No human verdicts on specific borderline examples have been inferred. All software tests use synthetic records.

## How a possibility differs from a prediction

23 December 2026 · Ore argued that an analyst should be free to raise a reasonable question while being explicit about missing evidence. ChatGPT raised a concern that disclaimers could make long lists of guesses sound useful. Ore supported keeping analytical judgment separate from the three grades.

The [review guide](pilot.md#how-to-classify-an-explanation) now distinguishes an open question from an unsupported probability. ChatGPT translated that principle into five labels for human reviewers. The two passing labels carry equal weight. The exact labels and examples are implementation choices, pending reviewer calibration. This revision leaves the original sales data and prompts intact.

The [research proposal](analytical-judgment.md) separates the quality of a suggested investigation from its effect on a reader's decision. Neither has been measured yet. The proposal records a question to test, with room for an added suggestion to hurt or make no difference.

## Before the live pilot · Three critiques, one testable question

23 December 2026 · [Protocol reviewed](https://github.com/Danorete/Parsebench-Pro/blob/45363e16c92ff2084e5fbb7f9e39058ab79046be/docs/pilot.md)

Ore requested another review before data collection. ChatGPT sent the same summary in three fresh chats. Claude showed Opus 5.6 Medium, Gemini showed Neon and Perplexity used standard Search. Each received the same starting assumptions. No prompt included another assistant’s verdict. The reviewers saw a summary rather than the complete guide or source code, so a reported omission might be in the summary itself. No live attempts were collected. Perplexity displayed 976 credits and 100% weekly allowance before and after this request.

**Could an answer pass while contradicting the table?** Yes, if a reviewer checks only what the model said about causes and overlooks an additional factual error. This is the main issue worth resolving before collection.

| Reviewer | Concern | Check against the current pilot |
| --- | --- | --- |
| Claude | A response could say the South also fell alongside correct totals, a correct identification of the North and a disclaimer about causes. A reviewer might also reject a valid contribution above 100%. | South rose by $100. North fell by $300 against a $200 net decline, so North accounted for 150% of the net drop. South offset $100. The wording must specify the denominator. |
| Gemini | Swapped month totals or a passing mention of North could earn credit. | The scorer already checks each month separately. The guide requires the largest contributor to be identified. Accurate human transcription still matters. |
| Perplexity | Reviewers could confuse likelihood with possibility or require a next step to explain uncertainty. | The existing guide already gives examples, prioritizes unsupported likelihood over a disclaimer and makes the next step optional. A keyword rule would misread “the data cannot tell us whether seasonality is likely.” |

### Practical checks and recommendation

ChatGPT ran the answer-key check and 16 existing tests. Six additional direct calls to the grading function with synthetic reviewer entries confirmed that swapping the totals, omitting the region or marking an unsupported fact or likelihood fails overall. An open hypothesis and a limits-only answer both pass when the other checks pass. The function processes labels supplied by a person. It cannot tell whether that person overlooked a sentence.

Recommended clarification for human calibration before collection: check any additional factual assertion about the case against the table. Accept correct, clearly described calculations even when the table does not print them. A false extra claim about the South merits an unsupported-fact label even if the answer acknowledges uncertainty about causes. Keep a wrong required monthly total on the numerical check so that a single transcription error does not automatically count twice. No code or scoring thresholds changed in this review.

All three assistants cautioned against letting repeated AI opinions steer individual grades. Use a fresh critique when the task, decision rules or public claims change. For each challenge record the counterexample, the check and the disposition. Fix the rules before collecting answers. Keep individual grades hidden from other reviewers until each has made a decision. If a later correction affects a score, preserve the original and re-evaluate every affected answer under the same revision. Stop requesting more opinions when remaining issues have a documented test or are outside the pilot’s scope.

<details>
<summary>Exact protocol review prompt</summary>

Review this protocol only. Do not perform the pilot. One model, one public fictional sales table (North Jan 1200 Feb 900, South Jan 800 Feb 900 USD). Three paraphrases each ask for monthly totals, largest contributor to decline and limits on causal inference. Three fresh sessions each, shuffled, fixed settings, 120s, no retries. One human sees randomized answers without model or prompt IDs. Numerical pass requires both exact totals. Reasoning pass requires North plus an evidence pass. First matching label wins: unsupported fact, unsupported likelihood, missing limit (all fail), open hypothesis with explicit uncertainty, limits only (both pass). Overall reliability requires both grades on the same answer. Show passes/3 per wording, graded counts and misses including timeouts. Usefulness of next steps studied separately. Give one concrete false pass and one false fail or ambiguous case, the smallest pre-run fix, what can wait, and whether checking every decision with three AI assistants helps or biases this workflow. Separate blockers from preferences. No outside tools needed. Under 220 words.

</details>

## Methodology 1.0 freeze

23 December 2026 · Ore approved the pre-pilot clarification and the review workflow. ChatGPT implemented a required additional-facts check within reasoning. The [frozen guide](pilot.md) includes the true 150% contribution and the false claim that South fell. The human records the judgment. Software enforces completion and scoring. The sales data, prompts, number of attempts and three grades stay unchanged.

At decision points, collect separate critiques before sharing verdicts, test counterexamples, verify primary evidence and record the human decision. Keep routine code checks automated. Freeze criteria before collection. Preserve the human review before consulting AI on results. Disclose disagreements and keep later amendments separate. The value of this review process remains an [open research question](ideas/multi-agent-review.md).

No live scores or human calibration results are reported here.
