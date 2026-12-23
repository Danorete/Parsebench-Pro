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

These are proposed decisions. Human calibration and independent review are still pending. ChatGPT wrote the pilot code and tests. No local PPLX, Claude or Gemini review is claimed.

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
