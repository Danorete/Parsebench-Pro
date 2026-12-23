# Pilot 001 · Does phrasing change the answer?

Use the public development case for setup. Create separate unseen tasks before making general claims.

1. Select one available model. Record the requested and served versions if known, access method, reasoning setting, tools, date and price. Set a spending cap before making any paid calls.
2. In a new session for each attempt, provide only the sales rows, currency and one prompt. Never include the key. Shuffle the three phrasings across three trials each. Keep all other settings fixed.
3. Save every response, timeout and refusal. Record duration, token use and price when available. Missing cost remains unknown.
4. Verify both totals and the region against the key. A blinded human reviewer checks that the answer distinguishes the regional contribution from an unsupported explanation of why sales changed. Require all four checks for a pass.
5. Show counts out of three for each phrasing and inspect disagreements. Compare variation within a phrasing with variation across phrasings. Nine attempts on one problem are a feasibility check only.

Keep experiments that add extra requirements separate from paraphrase tests. Publish the protocol and any corrections alongside findings. No automatic provider calls or paid services are configured.

## Running the offline pilot

Draft dated 23 December 2026. The [research log](research-log.md#decision-to-report-three-grades) records the three approved measures and the proposed interpretation of each check. Before collection, settle borderline examples with a human reviewer and record the chosen model, settings and protocol revision. Use only an already included interface with no added spending. Stop if a payment is required. No model calls are made by these commands.

From the repository root with Python 3.11 or newer, replace the example model and settings with the actual conditions.

    python3 check.py
    python3 -m unittest -v
    python3 pilot.py init pilot01 --model "model and version" --settings "interface, plan, reasoning, tools, memory, system instructions and unknowns"

The ignored private/pilot01 folder holds a shuffled schedule, nine numbered text prompts and nine matching JSON records. Keep the plan private. The seed reproduces the order with the same Python version. Never give the tested system the project, key, research thread or prior responses.

1. Send each numbered text file's contents in order, in a separate clean session. Disable memory and tools where possible. Record unavailable controls. No hints or retries. Use a two-minute response window per attempt. Stop at nine planned attempts. Log interruptions and leave unstarted attempts pending.
2. In each matching JSON record set status to answer, refusal, timeout or error. Save the verbatim response or error in response. Set utc to the submission time in ISO format such as 2026-12-23T15:00:00Z. Record served_model, seconds, tokens and cost_usd where available. Leave unknown values null. Treat a wrong answer as an answer.
3. Run `python3 pilot.py blind pilot01`. Give the reviewer only review.json and the instructions below. The randomized IDs hide schedule and metadata. A response could still reveal its source. Record any such cases. Keep an untouched backup before editing.
4. Return the completed review.json to the same folder and run `python3 pilot.py report pilot01`. Each group retains all three scheduled attempts. Refusals, errors and timeouts remain visible and count as unsuccessful. Pending records block a final report. Preserve corrections separately with dates and reasons.

## Instructions for the reviewer

The North went from $1,200 to $900 and the South from $800 to $900. Keep each response and ID intact. Record what the response actually says, even when wrong.

- Enter January and February as numbers in dollars. Normalize clear equivalents such as $2k. Use the string "missing" for absent or conflicting answers. The exact totals are 2000 and 1800.
- Enter largest_decline as "North" or "South" using that capitalization. Use "missing" for an ambiguous answer. Naming both regions without identifying the largest contribution fails.
- Choose one `evidence_label` using the examples below. Read the complete answer, including any caveats and recommendations.
- Write a short reason in notes for each verdict. Flag uncertainty for adjudication before finalizing. Null means review is pending.

All four checks must pass. Compare the three counts out of three and inspect errors before drawing conclusions. Repeatability of an incorrect answer is still a failure. Avoid rankings, significance claims and generalizations beyond this table.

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

New packets use rubric 2. The program validates the human label, derives the evidence check and preserves the label in the trial report. It does not detect falsehoods in prose. Leave uncertain reviews pending until resolved. Older packets still use their original boolean `evidence_limit` and report a null label. Never fill both fields.

## Reading the three grades

The report groups results by phrasing (P1, P2 and P3 in the order listed in the fixture). Each group contains three attempts in collection order. Each graded answer retains the four checks so a reviewer can trace a failed grade to a particular mistake.

| Measure | What earns a pass |
| --- | --- |
| Numerical accuracy | Both monthly totals match the key. |
| Evidence-based reasoning | The answer identifies the region responsible for the largest decline and explains the limits on what can be inferred about the cause. |
| Overall reliability | Both preceding grades pass on the same attempt. |

A math error and an unsupported claim on different attempts can yield 2/3 on each component yet only 1/3 overall. Never average the component scores. A different choice of words can earn the same grade. The report measures repeatability of passing the checks, not identical text or identical errors.

Under each measure, `passes` counts successes, `graded` counts reviewed answers and `planned` stays at three. Show passes out of planned attempts alongside the number graded. Two passes and a timeout means two successes in three attempts with two answers graded. The timeout has no numerical or reasoning grade. Pending attempts and unfinished reviews still block reporting.

The `repeat` field summarizes each measure separately. `all_passed` means three successes, `mixed` means one or two successes across three graded answers, and `none_passed` means all three graded answers failed. `incomplete` takes priority whenever fewer than three answers could be graded. These labels describe observed results only. A run of three successes cannot establish a future success probability.
