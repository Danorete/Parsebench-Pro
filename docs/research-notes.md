# Phase 1 · What the benchmarks actually measure

*Initial methods review · 22 December 2026. Sources below are primary descriptions of the authors’ work. No independent replication or financial audit has been performed.*

## Stanford CRFM · HELM

**Question.** Which properties of a language model show up together on the same task? The [original Stanford account](https://crfm.stanford.edu/2022/11/17/helm.html) describes 16 core scenarios and seven dimensions. Accuracy asks if the answer is right. Calibration asks whether confidence tracks correctness. Robustness asks what survives a change in input. Fairness and bias examine disparities and patterns in outputs. Toxicity examines harmful language. Efficiency asks what resources the answer used.

**Design lesson.** In the original work, adapting a model to a task through prompting affected comparisons. A standardized prompt helps control one variable but cannot establish the best performance every system could achieve. Report standardized and provider-optimized tests separately. Never optimize on the final test set.

**For sales-001.** Hold the source table and the four grading requirements fixed. Record correctness, unsupported explanations, time and cost on the same attempts. Compare identical repeats before interpreting wording differences. One problem cannot establish general robustness. This case does not measure fairness or calibration. A future calibration study needs many independent outcomes and explicit confidence estimates.

**Support.** The [paper, acknowledgments on PDF page 83](https://arxiv.org/pdf/2211.09110#page=83), credits funding through the Stanford HAI–Google collaboration and describes provider assistance and API access. This is specific to that publication. Check disclosures again for later evaluations.

## METR · Task difficulty and autonomy

**Question.** What difficulty of task can a particular agent setup finish at a stated reliability level? [METR's time horizons](https://metr.org/time-horizons/) use human expert completion time as a proxy for difficulty. A fitted curve estimates success probability versus human duration. Its 50% and 80% points describe different levels of reliability. Neither is an agent runtime or a promise of unattended operation.

**Limit.** The published suite emphasizes well-specified technical tasks with checkable outcomes. A messy business request may require asking for missing information. Forcing an answer can reward guessing. A benchmark should allow “cannot determine” when the evidence warrants it.

**For Parsebench Pro.** In the first pilot, capture the original answer before assistance. Count correction requests separately. A later agent test could require a working spreadsheet with reconciled totals, with a predefined time and tool budget. Record whether it worked unaided, required intervention or failed. Do not estimate a time horizon from nine attempts on one problem.

**Related experiment.** In a [randomized early-2025 study](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/), experienced developers working on familiar repositories took 19% longer with the tested AI tools despite expecting a speedup. Do not transfer that estimate to a learner or a newer model. For this project's development log, record expected time before the task, elapsed time including checking, and confirmed defects. A log alone cannot estimate a causal effect.

**Support.** METR’s [August 2026 disclosure](https://metr.org/blog/2026-08-14-funding-update/) names philanthropic supporters including the Sijbrandij Foundation and Schmidt Sciences. It distinguishes its policy on donations from frontier companies from free tokens those companies provide. Record cash and in-kind support separately.

## Artificial Analysis · Cost of a workload

The [organization](https://artificialanalysis.ai/about) describes its audience as developers and companies choosing models and infrastructure. Its [methodology](https://artificialanalysis.ai/methodology) prices the actual tokens used across a weighted task mix. Output length, reasoning and caching can make two models with similar advertised prices cost different amounts to use.

Keep the task mix visible. Show total spend, attempts, passes, price source and coverage. For a fully priced set, divide all attempt costs by successful attempts to show cost per success. With no successes or incomplete pricing, mark the full-set estimate unavailable. Keep consumer subscriptions and local hardware costs separate from API charges. Funding for the specific index was not established in this review.

## LiveBench · Keeping the test fresh

The [original paper](https://arxiv.org/abs/2406.19314) describes refreshing questions from recent sources and using objective answer checks to reduce training exposure and evaluator bias. Freshness does not guarantee a model has never encountered an item. Automatic checks can also miss a plausible but unsupported explanation.

Maintain a versioned reference set to compare releases and a separate unseen set to assess generalization. Never silently substitute new problems into an old trend line. The public sales fixture is for development. Record the release and operator separately when using the [current site](https://livebench.ai/). The original paper alone cannot establish who funded a later release.

## What a reviewer can do now

1. Add the columns of [sales-001](../benchmarks/sales-001.json) independently. January is 2,000 and February is 1,800. North fell by 300 and South rose by 100. Run `python3 check.py` to compare the numeric key.
2. Check each prompt for the same four requirements. All three request both monthly totals, the largest regional decline and a limit on causal interpretation. The order and wording vary together, so any observed difference cannot be pinned on one word.
3. Try two synthetic grading examples. “January $2,000, February $1,800. North contributed the largest drop. The table gives no reason why.” passes. Replacing the last sentence with “North lost a customer” fails the evidence check even though all numbers are correct.
4. Have a second reviewer score those examples without seeing the intended labels. Resolve ambiguity before collecting model answers. The offline script only checks the fixture. It cannot grade natural-language responses.

No external dataset was imported. Before reuse, check the license of each dataset, scoring script and model separately. For each new source record author, date, purpose, sample, tools, funding, access, exclusions, reproducibility, limitations and original URL.
