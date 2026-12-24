# Parsebench Pro

How reliably can AI help people do everyday work, and how much does phrasing matter?

**Active study · [Sales pilot, methodology 1.0](https://github.com/Danorete/Parsebench-Pro/blob/ac145628a6c315a0e02f2f632dcc03bd7fa9dc8d/docs/pilot.md)**  
Frozen 23 December 2026. Two runs on one fictional table. [Read the Live 01 and Live 02 results](docs/results/live02.md).

## How it started

I'm Ore Ajibade. A mentor asked me to compare models I could run on my own computer with AI hosted by a provider. I started by asking four models to turn six fictional résumés into structured records. GPT-4o mini passed my automated checks on five of six résumés with the shorter prompt and four of six with the more detailed one. I'd changed several rules at once and tried each combination only once. I couldn't tell what caused the difference.

That made me think about the advice people get when AI disappoints them. *Try a better prompt.* How much expertise should someone need to get a reliable answer to an everyday question?

I kept [the original study](https://github.com/Danorete/llm-judge-experiment) separate and started Parsebench Pro to investigate that question. The first test asks whether an AI can explain a sales decline without inventing a cause.

**[Read the full story and idea map](docs/origin.md)** · [Research charter](docs/research-charter.md) · [Phase 1 research notes](docs/research-notes.md)

## First experiment

**Can AI explain a sales drop without making up a reason?**

In this fictional example, sales fell by $200. The North lost $300 in sales and the South gained $100. **The figures can’t tell us why sales fell.** Gemini returned six answers in the first nine attempts and nine in the next nine. Every answer received passed the human-reviewed checks. Two service errors and a refusal explain the difference.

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
<summary>How did I test the AI’s answer?</summary>

Each run used three wordings, three times each. A passing answer must get both monthly totals right, identify the North and explain why the cause is unknown. A human reviewer also checks every extra fact. An answer that incorrectly says the South fell fails reasoning even if both monthly totals are correct. Nine attempts on one example can’t establish how the system handles other problems.

To verify the answer key, run this from the project folder with Python 3.

    python3 check.py

The [checker](check.py) verifies the monthly totals and the region with the largest drop. It doesn’t call an AI or grade its reasoning. The [pilot plan](docs/pilot.md) explains how each attempt was reviewed.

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
| Evidence-based reasoning · correct region, sound explanation and accurate extra facts | Yes | No | Yes | 2/3 |
| Overall reliability · both in the same answer | Yes | No | Yes | 2/3 |

The second answer got every dollar right but attributed the drop to a cause the table couldn't establish. One more successful attempt wouldn't erase that failure. Even three passes only describe what happened on this one example. [How the report handles repeat attempts and missing answers](docs/pilot.md#reading-the-three-grades)

## Try the pilot offline

The [research log](docs/research-log.md) explains where ChatGPT and Perplexity disagreed about grading. The [pilot guide](docs/pilot.md#running-the-offline-pilot) covers preparing nine prompts, collecting responses and scoring them after human review. The scripts use Python 3.11 or newer and make no network requests.

    python3 check.py
    python3 -m unittest -v

The tests use invented responses. The [live findings](docs/results/live02.md) come from separate human-reviewed runs.

## Reproduce the frozen version

Use [the exact source revision](https://github.com/Danorete/Parsebench-Pro/tree/ac145628a6c315a0e02f2f632dcc03bd7fa9dc8d) for collection and review. To keep current work untouched, create a separate checkout from a clone with the latest history.

    git worktree add --detach ../parsebench-sales-v1 ac145628a6c315a0e02f2f632dcc03bd7fa9dc8d
    cd ../parsebench-sales-v1
    python3 check.py
    python3 -m unittest -v

The plan and report identify this version as `sales-001-v1.0`. The expected protocol fingerprint is `000c0a6009aa6e9a99a9b8a52eb172a7d7dfb7d6abdb6254a2432fcc0bafa01b`. Review format 3 is the packet format used by this first frozen study.

## Future research

The [ideas index](docs/ideas/README.md) keeps separate studies available for later, including [whether multiple AI reviewers improve the work](docs/ideas/multi-agent-review.md). None is required for this pilot.

## Transparency

I used Claude and ChatGPT during the original Parsebench project. For Parsebench Pro, ChatGPT helped me design the first task, build the offline pilot and tests, and draft the documentation. The [full account](docs/origin.md#then-i-had-to-ask-the-same-questions-about-myself) describes how I plan to check AI-assisted work. Claude, Gemini and Perplexity critiqued the design. The [review record](docs/research-log.md) distinguishes their suggestions from the checks performed. Human scoring remains pending.
