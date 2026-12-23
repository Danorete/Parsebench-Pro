# Research charter · Phase 1

**Draft for review · 22 December 2026**  
[Origin](origin.md) · [Methods and sources](research-notes.md) · [First pilot](pilot.md)

Parsebench Pro asks what a person can reliably accomplish with an AI system under conditions they can actually access. User control matters. Report evidence favoring either hosted or local options. An experiment can end without a winner.

## Can readers check the answer?

Apply these three checks to every result, chart and feature before publication. The [origin story](origin.md#the-growing-iceberg-of-knowledge) explains why. The [sales example](../README.md#first-experiment) shows the approach.

1. **Can someone understand it on first reading?** Lead with the everyday question, what happened, how many cases were tested and the most important limitation. Label examples and pending reviews up front. Use words alongside color.
2. **Can someone investigate it?** Let readers open the supporting numbers, then the inputs, method and steps to repeat the check. Explain what each check misses. Flag any evidence that cannot be shared.
3. **Can someone challenge it?** Show what would change the conclusion, link to a place to report a concern and keep a public record of corrections. A reader should be able to dispute the scoring rule even if the arithmetic is right.

## What counts as evidence

| Label | What readers should be able to inspect |
| --- | --- |
| Provider claim | Original wording, speaker, link, date, comparator, settings and denominator |
| External finding | Research question, method, funding or access relationships, limitations and original source |
| Parsebench measurement | Frozen protocol, inputs where safe, attempts, version, scores, failures and review status |
| User report | Dated observation, access tier and context, with permission and identifying information removed |
| Hypothesis or unknown | Plausible alternatives and what would distinguish them |

Do not pool incompatible numbers. Ask whether the workload, versions, tools, sample, budget and scoring match. Label a similar test as an adaptation. If the original conditions are inaccessible, leave the exact claim unverified. Separate a measured change from explanations about company motives.

## Before a run

1. Commit the question, task version, primary outcome, scoring rubric, exclusion rules, trial count, cost limit and stopping rule. Mark later changes as amendments.
2. Separate model API, consumer application and tool-using agent results. Record requested and reported model IDs, date, plan, system instructions, tools, settings and any unknown routing. For local runs add hardware, runtime, precision, memory and context settings.
3. Separate public development fixtures from held-out cases. Supply the model only its permitted inputs. Keep answer keys and unreleased cases out of public commits. Use synthetic or authorized material.
4. Identify the unit of evidence. Repeating one case estimates variability on that case. It does not increase the number of distinct problems tested.

## During review and publication

- Preserve failed attempts, refusals, timeouts and retries with distinct labels. Log corrected attempts separately. Include all planned attempts in the main success denominator and flag incomplete runs.
- Check exact answers independently. Blind human reviewers to model and prompt identity where feasible. State when blinding was impossible. Flag same-family judging and publish disagreements. Without required human review, mark the result pending.
- Report raw counts with rates. Use zero-based bars, full percentage scales by default and visible labels for any zoom. Show missing prices as unknown. Report cost per success only when coverage and the denominator permit it.
- Separate model performance from the user's time spent checking and correcting the answer. Do not claim statistical or practical superiority from the setup pilot.
- Keep a dated correction history with the original result, the reason, affected runs and replacement. Publish negative findings with the same scrutiny as positive ones.

## Who built and checked this?

ChatGPT assisted with the initial fixture, arithmetic checker, origin story and this research draft. No independent model review or human sign-off is claimed. Record contributor, tool, model and reasoning level when verifiable, assignment, proposed change, evidence checked, reviewer, unresolved disputes and commit. Request independent proposals before cross-review. Never use a vote among assistants as the answer key.

Disclose sponsorship, student benefits actually used, free inference and any provider role in task design. Keep account records, secrets and private conversations out of public artifacts.

## Scope boundary

**Now** — One synthetic sales task, one model, three equivalent requests and three repeats each. Check that a reader can reproduce the arithmetic and distinguish a contribution from a cause.

**Next** — Add unseen business tasks, instruction following and context retention once the procedure works. Compare within-model variability before comparing releases.

**Preserved for later** — Model history, claims tracking, local hardware fit, local versus cloud comparisons, subscription changes, user recommendations, governance, resource use and a separate study of AI-assisted development. Each needs its own evidence and feasibility check.
