# Parsebench Pro

How reliably can AI help people do everyday work, and how much does the way we ask matter?

Parsebench Pro is a new research project. The original [Parsebench résumé study](https://github.com/Danorete/llm-judge-experiment) remains separate. Its results are not evidence for the tasks here.

[Read the origin story](docs/origin.md) · From six fictional résumés to everyday AI decisions.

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
