# Parsebench Pro

How reliably can AI help people do everyday work, and how much does the way we ask matter?

## How it started

A mentor asked me to compare local and cloud AI on résumé extraction. I gave four models six fictional résumés and tried two prompts. When I made the instructions more detailed, one model passed one fewer résumé. I'd changed several rules at once. I couldn't tell what caused the difference.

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

ChatGPT assisted with this initial design, documentation and verification code. Human review and independent replication are pending. Record the model, settings and role of each assistant when known. Agreement between assistants does not establish ground truth.
