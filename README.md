# Parsebench Pro

How reliably can AI help people do everyday work, and how much does phrasing matter?

## How it started

I'm Ore Ajibade. A mentor asked me to compare models I could run on my own computer with AI hosted by a provider. I started by asking four models to turn six fictional résumés into structured records. GPT-4o mini passed my automated checks on five of six résumés with the shorter prompt and four of six with the more detailed one. I'd changed several rules at once and tried each combination only once. I couldn't tell what caused the difference.

That made me think about the advice people get when AI disappoints them. *Try a better prompt.* How much expertise should someone need to get a reliable answer to an everyday question?

I kept [the original study](https://github.com/Danorete/llm-judge-experiment) separate and started Parsebench Pro to investigate that question. The first test asks whether an AI can explain a sales decline without inventing a cause.

**[Read the full story and idea map](docs/origin.md)** · [Research charter](docs/research-charter.md) · [Phase 1 research notes](docs/research-notes.md)

## First experiment

**Can AI explain a sales drop without making up a reason?**

In this fictional example, sales fell by $200. The North lost $300 in sales and the South gained $100. **The figures can’t tell us why sales fell.** This is the answer I’ll check against. No AI system has taken this test yet.

<details>
<summary>Where did the $200 come from?</summary>

| Region | January | February | Change |
| --- | ---: | ---: | ---: |
| North | $1,200 | $900 | −$300 |
| South | $800 | $900 | +$100 |
| **Total** | **$2,000** | **$1,800** | **−$200** |

The South’s gain offset part of the North’s loss. The [original sales figures](benchmarks/sales-001.json) contain no prices or quantities, so a lower price and fewer items sold could both explain the drop.

</details>

<details>
<summary>How will I test the AI’s answer?</summary>

I’ll ask the same question three ways, three times each. A passing answer must get both monthly totals right, identify the North and explain why the cause is unknown. A human reviewer will check the explanation. Nine attempts on one example can’t establish how the system handles other problems.

To verify the answer key, run this from the project folder with Python 3.

    python3 check.py

The [checker](check.py) verifies the monthly totals and the region with the largest drop. It doesn’t call an AI or grade its reasoning. The [pilot plan](docs/pilot.md) explains how each attempt will be reviewed.

</details>

<details>
<summary>What if I disagree with the test?</summary>

Suppose an AI says a price cut *could* explain the drop. Should that count as inventing a cause? The distinction I’d look for is whether the answer makes clear that the figures alone can’t settle it.

[Open a public issue](https://github.com/Danorete/Parsebench-Pro/issues/new) with the case name `sales-001`, the statement or rule in question and an example showing what should change. Please leave out personal information and private data.

</details>

[Why I designed the explanation this way](docs/origin.md#the-growing-iceberg-of-knowledge)

## What would I check next?

“The North usually loses sales in February” would invent a history this table doesn't contain. “Does the North usually lose sales in February?” is a question someone could investigate.

An answer can earn full credit by explaining what the data leave unknown. It can also suggest a way to investigate. [The next research question](docs/analytical-judgment.md) is whether that suggestion helps someone make a better decision while recognizing what remains uncertain.

## Would I trust the answer twice?

An AI can get the math right every time and still make up a reason for a sales drop. Parsebench Pro grades each answer three ways and shows what happened on all three tries for each wording.

**Illustration only.** Imagine three answers to the same question.

| What passed? | Try 1 | Try 2 | Try 3 | Passes |
| --- | --- | --- | --- | --- |
| Numerical accuracy · both monthly totals | Yes | Yes | Yes | 3/3 |
| Evidence-based reasoning · correct region and a supported explanation | Yes | No | Yes | 2/3 |
| Overall reliability · both in the same answer | Yes | No | Yes | 2/3 |

The second answer got every dollar right but attributed the drop to a cause the table couldn't establish. One more successful attempt wouldn't erase that failure. Even three passes only describe what happened on this one example. [How the report handles repeat attempts and missing answers](docs/pilot.md#reading-the-three-grades)

## Try the pilot offline

The [research log](docs/research-log.md) explains where ChatGPT and Perplexity disagreed about grading. The [pilot guide](docs/pilot.md#running-the-offline-pilot) covers preparing nine prompts, collecting responses and scoring them after human review. The scripts use Python 3.11 or newer and make no network requests.

    python3 check.py
    python3 -m unittest -v

The tests use invented responses. No performance results are available yet.

## Scope

- Start with data analysis. Add instruction following and context retention after the first task is reproducible.
- Compare local and hosted systems under documented conditions. Separate capability, cost, speed and user control.
- Later, investigate model updates, provider claims and consumer access. Preserve conflicting findings and uncertainty.
- Keep the first interface simple. Show the task, the result, and the evidence a reader can inspect.

## Transparency

I used Claude and ChatGPT during the original Parsebench project. For Parsebench Pro, ChatGPT helped me design the first task, build the offline pilot and tests, and draft the documentation. The [full account](docs/origin.md#then-i-had-to-ask-the-same-questions-about-myself) describes how I plan to check AI-assisted work. Independent review of the pilot is pending.
