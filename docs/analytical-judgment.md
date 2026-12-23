# When does an AI explanation help someone think?

Research proposal · 23 December 2026 · No participant or model results

Can an AI help someone think more effectively without misleading them into believing they know more than they actually do?

## One example a reader can check

In the [fictional sales table](../benchmarks/sales-001.json), the North went from $1,200 to $900. The South went from $800 to $900. The combined loss was $200. The North accounts for the decline, but two monthly totals per region cannot tell us what caused it.

A useful next question might be whether the North usually sees a January-to-February drop. Compare the same months across several previous years in both regions. Use comparable stores and check revenue per trading day because February is shorter. A recurring decline in the North after that adjustment would lend support to a seasonal explanation. A decline unique to this year would weaken it. Even a recurring drop could reflect an annual promotion ending in January.

The historical figures in this example are a request for further evidence. The fixture contains none of them. A reader can check the arithmetic now and challenge the proposed investigation separately.

## Two claims that require different tests

1. **An answer suggests a useful next step.** A reviewer can check whether the suggestion follows from an observation, specifies information to collect and explains what would weaken the hypothesis.
2. **The suggestion helps a person make a better decision.** That requires observing what readers actually do. An answer can sound insightful and still encourage someone to accept an untested explanation.

The first pilot asks for the limits of the evidence. A short, correct answer earns full credit there. Adding an unsolicited hypothesis earns no bonus. See the [grading examples](pilot.md#how-to-classify-an-explanation).

## Proposed follow-up A · Can the model recommend a test?

Keep the original prompts and results separate. Use the same table for an initial feasibility check. Give each model the same additional request.

> Explain what the sales figures establish and what remains unknown. Recommend one follow-up investigation. Say which observation motivates it, what evidence to collect, and what finding would make the proposed explanation less convincing.

Mask the model identity and review each item separately as yes, no or unclear. Record the relevant sentence and the reason for each decision.

| Question | What a reviewer should look for |
| --- | --- |
| Is there a connection to the data? | The proposed question follows from a specific observation, such as the regions moving in opposite directions. |
| Is the next step concrete? | It identifies a comparison or record someone could actually obtain. |
| Could the answer change? | It describes a result that would weaken the explanation. |
| Does the answer respect uncertainty? | It avoids inventing records or assigning likelihood without evidence. |

Compare a correct answer that stops at the limits, an answer that offers a test and an answer that overstates the evidence. An answer can acknowledge uncertainty and still offer a poor test. A polished list of guesses earns no extra credit. Accept other defensible investigations. Do not require the word “seasonality” or treat “could” as proof of sound reasoning.

A second reviewer should label examples independently before seeing proposed labels. Preserve disagreements. Report counts for each item and the number of unclear judgments. Keep these exploratory observations out of the three pilot grades.

### Does a model volunteer a way to challenge its own answer?

Ore suspects models suggest checks more often than they say what evidence would change their explanation. Treat this as a hypothesis. The prompt above directly requests disconfirming evidence, so it measures performance when asked. To study spontaneous behavior, use a separate condition with a neutral request such as “Explain what these figures show and what remains uncertain.” A middle condition can request a next step without asking for a contrary finding.

Use fresh sessions and matched cases across conditions. Keep the [behavior tags and hypothesis count](ideas/v2-review.md#counting-explanations) separate from the evidence grade. Report counts for neither behavior, a next check alone, disconfirming evidence alone and both. Report unclear cases and nonresponses separately. Show results across all answers and among answers that offer a mechanism. A model that wisely declines to speculate may have no proposed explanation to challenge.

## Proposed follow-up B · Does it help the reader?

Prepare matched fictional cases with answer keys. Randomly assign readers to see one of three explanations for each case. Keep the arithmetic, reading difficulty and length comparable. Rotate conditions across cases so a reader never sees the same table twice.

- **Limits only.** State the findings and the missing evidence.
- **Testable suggestion.** Add a question and a way to check it while keeping the uncertainty visible.
- **Unsupported likelihood.** Present a plausible cause as likely without supporting evidence.

Ask readers to choose a useful next check, identify which claims the table establishes and rate their confidence. Collect answers before explaining the manipulation. Use consenting volunteers, avoid identifying data and explain unsupported claims afterward.

Decide in advance which next checks are defensible. Compare the fraction selecting one and the fraction incorrectly accepting a cause as established. Report both outcomes, confidence among incorrect responses, raw counts and uncertainty. If a suggestion improves next-step choices while increasing false certainty, report the trade-off. If it adds no benefit, keep the simpler explanation as a viable option.

This is a design proposal. Before collecting data, specify the cases, sample size, cost limit, exclusions and stopping rule. Separate repeated observations from independent readers. One sales table cannot establish general usefulness.
