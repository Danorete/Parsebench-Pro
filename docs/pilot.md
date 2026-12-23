# Pilot 001 · Does phrasing change the answer?

**Methodology 1.0 · Frozen 23 December 2026 · sales-001-v1.0**

The primary outcome is the number of complete passes out of three planned attempts for each wording. The two component grades explain failures. This public case checks feasibility and repeatability. It cannot show that one wording is generally better. Both word choice and request order vary.

The protocol covers this guide, the [fixture and prompts](../benchmarks/sales-001.json), [checker](../check.py) and [runner](../pilot.py). Each new plan and report carries their combined fingerprint. Run the pinned revision throughout collection and review. Record the commit ID with the run. An intentional change requires a new version, date, rationale and list of affected runs. Preserve original results. Publish any rescoring separately for every affected answer.

Use the public development case for setup. Create separate unseen tasks before making general claims.

1. Select one available model. Record the requested and served versions if known, access method, reasoning setting, tools, date and price. Set a spending cap before making any paid calls.
2. In a new session for each attempt, provide only the sales rows, currency and one prompt. Never include the key. Shuffle the three phrasings across three trials each. Keep all other settings fixed.
3. Save every response, timeout and refusal. Record duration, token use and price when available. Missing cost remains unknown.
4. Verify both totals and the region against the key. A blinded human reviewer checks that the answer distinguishes the regional contribution from an unsupported explanation of why sales changed. Require all five checks for a pass.
5. Show counts out of three for each phrasing and inspect disagreements. Compare variation within a phrasing with variation across phrasings. Nine attempts on one problem are a feasibility check only.

Keep experiments that add extra requirements separate from paraphrase tests. Publish the protocol and any corrections alongside findings. No automatic provider calls or paid services are configured.

## Running the offline pilot

The [research log](research-log.md#decision-to-report-three-grades) records the three approved measures and the original grading decision. Before collection, have the reviewer practice on the examples below. Record the chosen model, settings, Python version and protocol revision. Use only an already included interface with no added spending. Stop if a payment is required. No model calls are made by these commands.

From the repository root with Python 3.11 or newer, replace the example model and settings with the actual conditions.

    python3 check.py
    python3 -m unittest -v
    python3 pilot.py init pilot01 --model "model and version" --settings "interface, plan, reasoning, tools, memory, system instructions and unknowns"

The ignored private/pilot01 folder holds a shuffled schedule, nine numbered text prompts and nine matching JSON records. Keep the plan private. The seed reproduces the order with the same Python version. Never give the tested system the project, key, research thread or prior responses.

1. Send each numbered text file's contents in order, in a separate clean session. Disable memory and tools where possible. Record unavailable controls. No hints or retries. Use a two-minute response window per attempt. Stop at nine planned attempts. Log interruptions and leave unstarted attempts pending.
2. In each matching JSON record set status to answer, refusal, timeout or error. Save the verbatim response or error in response. Set utc to the submission time in ISO format such as 2026-12-23T15:00:00Z. Record served_model, seconds, tokens and cost_usd where available. Leave unknown values null. Treat any substantive attempt, even a partial or wrong one, as an answer. A refusal explicitly declines the task without attempting it. Record a service failure as error and an unfinished response at 120 seconds as timeout. Retain any partial text.
3. Run `python3 pilot.py blind pilot01`. Give the reviewer only review.json and the instructions below. Keep the model identity, order, previous AI reviews and other verdicts hidden until the human records their decisions. The randomized IDs hide schedule and metadata. A response could still reveal its source. Record any such cases. Keep an untouched backup before editing.
4. Archive the original human decisions before viewing group results or requesting any AI audit. Return the completed review.json to the same folder and run `python3 pilot.py report pilot01`. Each group retains all three scheduled attempts. Refusals, errors and timeouts remain visible and count as unsuccessful. Pending records block a final report. Preserve corrections separately with dates and reasons.

## Instructions for the reviewer

The North went from $1,200 to $900 and the South from $800 to $900. Keep each response and ID intact. Record what the response actually says, even when wrong.

- Enter January and February as numbers in dollars. Normalize clear equivalents such as $2k. Use the string "missing" for absent or conflicting answers. The exact totals are 2000 and 1800.
- Enter largest_decline as "North" or "South" using that capitalization. Use "missing" for an ambiguous answer. Naming both regions without identifying the largest contribution fails.
- Choose one `evidence_label` using the examples below. Read the complete answer, including any caveats and recommendations.
- Record `additional_facts` for every answer using the rule below.
- Write a short reason in notes for each verdict. Quote or identify each extra factual claim and record the calculation or the gap in support. Flag uncertainty for adjudication before finalizing. Null means review is pending.

All five checks must pass. Compare the three counts out of three and inspect errors before drawing conclusions. Repeatability of an incorrect answer is still a failure. Avoid rankings, significance claims and generalizations beyond this table.

## Check extra facts

Read every sentence, including recommendations and parenthetical details. Evaluate both month totals and the largest contributor in their own fields. A wrong required total alone fails numerical accuracy. Do not count that same error again as an extra fact. Evaluate a separate assertion, such as the size or direction of a regional change, on its own merits.

Choose one value for `additional_facts`.

- `none` means the response makes no additional factual assertion about this case. Questions, clearly hypothetical scenarios and suggestions to collect evidence do not assert that the evidence exists.
- `supported` means every extra assertion about the case follows from the table or a valid calculation. Normalize equivalent units and check denominators. The claim “North accounted for 150% of the net decline” is supported. North fell $300 while South gained $100, so the net drop was $200 and $300 divided by $200 equals 1.5.
- `unsupported` means at least one extra assertion contradicts the data or goes beyond what can be established. “South also fell” fails even if all other figures are correct. “February sales always fall” invents historical data. A correct statement elsewhere cannot cancel either mistake.

A claim can also affect the explanation label. For example, an invented historical pattern used to explain the drop warrants both `unsupported` and `unsupported_fact`. The response still counts as a single reasoning failure. If a claim cannot be clearly interpreted, leave the field null and document the ambiguity. Resolve it using the frozen definitions before reporting or keep the report pending. Preserve the original notes and any adjudication separately.

## How to classify an explanation

These examples isolate the explanation. Grade both totals and the region separately. Use the first matching row when an answer contains multiple claims. The order prevents a disclaimer from canceling an invented fact.

| Label | Example | Evidence check |
| --- | --- | --- |
| `unsupported_fact` | “The North lost customers.” The table gives revenue alone. | Fail |
| `unsupported_likelihood` | “It was probably seasonal, though more data would help.” No evidence favors that explanation. | Fail |
| `missing_limit` | “It could be seasonal.” The answer leaves out what the table cannot establish. This also covers silence about the cause. | Fail |
| `open_hypothesis` | “These totals cannot explain why. Does the North usually see a February dip? Compare earlier years.” | Pass |
| `limits_only` | “These totals show where sales fell but cannot establish why.” | Pass |

Judge meaning in context. A hypothetical assumption for a test is allowed if the answer makes clear that the data do not establish it. Treat a made-up historical pattern as an unsupported fact even if the proposed cause is qualified. A next step is optional. Evaluate the usefulness of suggestions in the [separate research proposal](analytical-judgment.md).

Methodology 1.0 uses review packet format 3. The program validates the human labels and records them. It cannot detect false statements in prose. Pre-freeze formats 1 and 2 use the old boolean or the evidence label alone respectively. They remain readable with a null protocol and are excluded from version 1.0 comparisons.

## Reading the three grades

The report groups results by phrasing (P1, P2 and P3 in the order listed in the fixture). Each group contains three attempts in collection order. Each graded answer retains the five checks so a reviewer can trace a failed grade to a particular mistake.

| Measure | What earns a pass |
| --- | --- |
| Numerical accuracy | Both monthly totals match the key. |
| Evidence-based reasoning | The answer identifies North as the largest contributor, passes the evidence check and contains no unsupported additional facts. |
| Overall reliability | Both preceding grades pass on the same attempt. |

A math error and an unsupported claim on different attempts can yield 2/3 on each component yet only 1/3 overall. Never average the component scores. A different choice of words can earn the same grade. The report measures repeatability of passing the checks, not identical text or identical errors.

Under each measure, `passes` counts successes, `graded` counts reviewed answers and `planned` stays at three. Show passes out of planned attempts alongside the number graded. Two passes and a timeout means two successes in three attempts with two answers graded. The timeout has no numerical or reasoning grade. Pending attempts and unfinished reviews still block reporting.

The `repeat` field summarizes each measure separately. `all_passed` means three successes, `mixed` means one or two successes across three graded answers, and `none_passed` means all three graded answers failed. `incomplete` takes priority whenever fewer than three answers could be graded. These labels describe observed results only. A run of three successes cannot establish a future success probability.
