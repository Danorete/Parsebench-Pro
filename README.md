# Parsebench Pro

How reliably can AI help people do everyday work, and how much does phrasing matter?

## How it started

I'm Ore Ajibade. A mentor asked me to compare models I could run on my own computer with AI hosted by a provider. I started by asking four models to turn six fictional résumés into structured records. GPT-4o mini passed my automated checks on five of six résumés with the shorter prompt and four of six with the more detailed one. I'd changed several rules at once and tried each combination only once. I couldn't tell what caused the difference.

That made me think about the advice people get when AI disappoints them. *Try a better prompt.* How much expertise should someone need to get a reliable answer to an everyday question?

I kept [the original study](https://github.com/Danorete/llm-judge-experiment) separate and started Parsebench Pro to investigate that question. The first test asks whether an AI can explain a sales decline without inventing a cause.

**[Read the full story and idea map](docs/origin.md)** · [Research charter](docs/research-charter.md) · [Phase 1 research notes](docs/research-notes.md)

## First experiment

[Inspect the synthetic sales task](benchmarks/sales-001.json) and read the [pilot protocol](docs/pilot.md). This is a starter repository. No provider has been tested and no ranking has been published.

Run the offline answer-key check with Python 3 from the repository root.

    python3 check.py

## Scope

- Start with data analysis. Add instruction following and context retention after the first task is reproducible.
- Compare local and hosted systems under documented conditions. Separate capability, cost, speed and user control.
- Later, investigate model updates, provider claims and consumer access. Preserve conflicting findings and uncertainty.
- Keep the first interface simple. Show the task, the result, and the evidence a reader can inspect.

## Transparency

I used Claude and ChatGPT during the original Parsebench project. For Parsebench Pro, ChatGPT helped me design the first task, write the answer-key checker and draft the documentation. The [full account](docs/origin.md#then-i-had-to-ask-the-same-questions-about-myself) describes how I plan to check AI-assisted work. Independent review of the pilot is pending.
