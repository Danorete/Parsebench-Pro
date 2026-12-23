# Why I started Parsebench Pro

*Founder’s account · December 2026 · Reconstructed from project planning conversations and the original experiment, with writing assistance from ChatGPT.*

A mentor asked me to compare models I could run locally with ones I could access through the cloud. How well would they do the same job? How long would they take, and how many tokens would they use?

I started with résumés because I could write the answer key myself. If a résumé said someone graduated in 2022 and a model filled in January, I could point to the exact place where the evidence ran out.

## One résumé changed the question

In the [September experiment](https://github.com/Danorete/llm-judge-experiment/tree/afebcbf083e4dbbf5fb19d3726ee95fad89fb54b), I used six fictional résumés, four models and two prompts. That's 48 calls, but only six different documents. I wanted to see whether more detailed instructions would help.

GPT-4o mini passed five of six strict checks with the first prompt and four of six with the second. The [comparison test](https://github.com/Danorete/llm-judge-experiment/blob/afebcbf083e4dbbf5fb19d3726ee95fad89fb54b/src/lib/overview.test.ts) preserves that one-document difference. The second prompt changed several rules together, and each combination ran once. I couldn't tell whether a particular instruction mattered or whether running the same prompt again would have changed the outcome.

I kept thinking about the advice people get when AI gives them a disappointing answer. *You just have to prompt it better.* How much expertise should someone need to get a reliable answer to an ordinary question?

## Why I moved beyond résumés

I was watching people switch AI subscriptions after an impressive demo, hit a usage limit, then switch back when another release came out. When someone says their AI got worse, I want to know what changed. Was it the model, the application around it, the plan they paid for, or the work they asked it to do?

My background is in computer information systems and data analytics. The part I care about most is explaining what a number means to somebody making a decision. In the résumé example, a drop of almost 17 percentage points sounds dramatic. “One more résumé failed” gives you a way to judge the size of the evidence.

That is why I kept the original project intact and started Parsebench Pro separately. The [first new task](../benchmarks/sales-001.json) asks an AI to explain a sales decline. The numbers can tell us which region accounted for the drop. They can't tell us why customers bought less. I want to see whether a model knows where to stop.

## What I bring to the question

I value being able to keep a version I trust, work offline and decide where my data goes. That gives me a reason to investigate local AI. It also gives me a bias to watch. A hosted service may be easier to use, faster or cheaper for a particular person. A company can benefit from releasing model weights while giving users more control. Both outcomes belong in the record.

I'm learning to code while using AI assistants to build this project. That creates a fair question. If an assistant helped write the scoring code, how can anyone trust the score? I want readers to be able to inspect the task, check the arithmetic, see who reviewed the result and find corrections. A second assistant agreeing with the first is no substitute for those checks.

## What comes next

The immediate question is small enough to test on my own. If I ask for the same analysis three ways, does the answer change more than it does when I repeat the exact same question?

Longer term, I want someone to be able to ask whether an upgrade is worth paying for, whether a local alternative would meet their needs, and what evidence supports a company's claim. Those are open questions.
