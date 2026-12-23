# Why I started Parsebench Pro

*An account of the project’s origins and the ideas behind it · December 2026*

*Written in the founder’s voice from planning conversations, the saved project map and the original study. ChatGPT helped reconstruct and edit this account. It is a narrative, not a verbatim transcript. The experiments described as proposals have not been run.*

[The first experiment](#a-question-from-my-mentor) · [The pivot](#why-i-started-over) · [Local AI](#what-i-meant-by-local) · [Research integrity](#who-checks-the-people-doing-the-checking) · [The idea map](#where-the-ideas-live-now)

## A question from my mentor

A mentor asked me to compare AI models I could run locally with models I could access through the cloud. If I gave them the same job, what would they get right? How many tokens would they use? What would I be paying for?

At first, that sounded like a project I could finish and put on my résumé. I could collect the results, write some Python, build a dashboard and explain the findings. I study computer information systems with a concentration in data analytics. One of the things I enjoy most is taking information that looks complicated and explaining it to someone who has a decision to make.

I needed a job where I could tell whether the model had actually done the work. I chose résumé extraction. I could write the documents, create the answer keys and compare the output field by field. If a résumé said someone graduated in 2022 and the model put down January 2022, I could point to the exact place where the evidence ran out.

That small detail ended up having a lot to do with where this project went.

## Six résumés, 48 calls and 192 judgments

The [original Parsebench study](https://github.com/Danorete/llm-judge-experiment/tree/afebcbf083e4dbbf5fb19d3726ee95fad89fb54b) used six fictional résumés. I wanted to know how models handled the things people actually put on a page. Someone gets promoted and holds two titles at one company. Someone works at a client through a staffing agency. A two-column layout turns into a confusing block of text. A phone number is missing. A person gives a year without a month.

Four models processed those documents with two prompt versions. I collected 48 extractions. A human reviewed the outputs, and four AI judges produced 192 judgments. Those numbers sound much larger than six. They still came from six documents.

The first thing I learned was that the definition of success mattered. Forty-five extractions passed the strict checks. A human accepted 42. Some of the information a person cared about fell outside what the automated checks required. A dashboard showing only 93.8% strict success would have left that part out.

Then there was cost. I had recorded prices for 36 calls. Treating the other 12 as free would have made a model look artificially economical. I also had to be careful with metric names. We had enough information to calculate job-level F1, while the other fields were scored as matches or mismatches. Calling every field measure F1 would have suggested we'd collected information we didn't have.

I started wanting to see the individual cases behind the charts. If a model's score went down, which document changed? If the human rejected something the automated checks accepted, what did they see? That's how the Case Inspector became important to me.

The same thing happened with AI judges. Overall agreement with the human was 82.3%, but the chance-adjusted measure, Cohen's kappa, was 0.292. Most human verdicts were accepts. A judge could agree fairly often just by usually saying yes.

I was also curious whether models favored their own work. In this sample, GPT-4o mini accepted four of its own 12 outputs and 19 of 36 from other models. It went in the opposite direction from the easy story about favoritism. The outputs could have differed in quality. The sample was small. What interested me was how quickly a result could challenge the question I thought I was asking.

The [original golden tests](https://github.com/Danorete/llm-judge-experiment/blob/afebcbf083e4dbbf5fb19d3726ee95fad89fb54b/src/lib/metrics.golden.test.ts) preserve the study's reference results. They belong to that project.

## The advice I kept hearing

Whenever someone showed an impressive AI design online and another person couldn't reproduce it, one explanation kept coming up. You have to prompt it better.

I've been on the other side of that experience. You see what somebody else managed to make. You open what looks like the same product. You ask for something similar. Your result looks nothing like theirs. How much of that difference is your skill? How much is the model? Did the other person use extra tools, a different plan or several rounds of revision? Were you seeing the best attempt out of twenty?

I had a small version of that question sitting in my own data.

| Strict checks passed | Baseline v1 | Explicit v2 |
| --- | ---: | ---: |
| Claude Haiku 4.5 | 6 of 6 | 6 of 6 |
| Gemini 3.6 Flash | 6 of 6 | 6 of 6 |
| Hermes Chat | 6 of 6 | 6 of 6 |
| GPT-4o mini | 5 of 6 | 4 of 6 |

One additional résumé failed for GPT-4o mini. It was the case with year-only dates. A human note also flagged a January graduation date that the source didn't support. The note alone doesn't explain the automated failure. Those are two separate observations.

I went back to [the prompts](https://github.com/Danorete/llm-judge-experiment/tree/afebcbf083e4dbbf5fb19d3726ee95fad89fb54b/prompts). The second one gave more detailed instructions about dates, employer names, promotions and staffing arrangements. I'd changed several things together and had only one attempt per combination. I couldn't isolate which instruction mattered. I didn't even know how often the exact same prompt would have produced a different result.

That left me with two different experiments I wanted to do.

- **Same job, different words.** Keep the requirements identical. Repeat each phrasing and see how often the answers change.
- **Same goal, different amounts of help.** Give one model a casual request, a structured request and an expert specification. Score their shared requirements separately from anything the expert prompt added.

The second experiment asks something I think matters to ordinary users. How much of the work do you have to know how to do yourself before the software can do it well for you?

## Why I started over

I kept seeing demonstrations of new AI releases, followed by reviews questioning what the demonstrations actually showed. I'd see people leave one service because they felt it was getting worse, its limits had changed or it couldn't keep up with a project. A competitor would release something new. Then the original company would announce another model and people would consider switching back.

I didn't have data showing how common that cycle was. It was something I was noticing, and I recognized the feeling behind it. I wanted a record I could consult before deciding whether to switch.

Suppose I told you my assistant had become worse at working with a long document. I might be describing several different things.

- The underlying model may have changed.
- The application may have changed how much of the conversation it retained.
- My plan may have hit a limit or switched which model handled the request.
- An integration may have stopped working.
- The task itself may have become harder as my project grew.
- I might remember the unusually good runs more clearly than the ordinary ones.

I needed to separate the **model**, the **product people pay for**, and the **agent using tools to finish a job**. A strong API result doesn't tell me whether I'll finish a project in the app before I run out of messages. An agent completing a task with a browser, code execution and three retries doesn't tell me what the model could have done alone.

For a while, the plan was to keep adding features to the résumé dashboard. We had an Overview, a Judge Audit, and a way to inspect cases. We even drafted a three-screen design exercise for Google Stitch around the prompt comparison. I wanted to see what a design tool would produce, compare it with what I had in mind and decide what I could realistically build.

Then I realized I was still organizing the entire product around résumés. The first study had already done its job. I wanted my next question to determine the benchmark.

That's why I chose a separate repository and the name **Parsebench Pro**. The original work stays available on its own terms. This project starts with a different question.

> How reliably can AI help someone do everyday work, and how much does that person have to bring to the interaction?

## How a chart can tell three stories

Imagine a fictional evaluation in which accuracy rises from 65% to 85%. I can describe that as a 20 percentage-point increase, about a 31% relative improvement in accuracy, or about a 57% reduction in errors. All three calculations work. Each one leaves a different impression.

I could also start the axis of a bar chart at 60%. Now the second bar looks five times as tall as the first. A reader skimming the graphic could walk away with an idea that the actual numbers don't support.

I kept thinking about that when I saw companies publish results from their own benchmarks. Who chose the problem? What were they trying to demonstrate? Was the model given more time, tools or attempts than the previous version? Did the benchmark change between releases? Would someone on the plan I can afford get that same setup?

One example in our early research was an [Anthropic announcement](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) describing an outside tester's document audit. It reported that one model found 94% of planted errors versus 65% for its predecessor. That's a claim worth recording with its source, date and conditions. I would also want to know how many correct statements the models flagged as mistakes and how long someone spent checking those flags.

I could create a set of fictional business documents, introduce known errors and measure both missed errors and false alarms. Without the same documents and conditions, I'd be testing a related capability. I couldn't honestly say I'd reproduced or disproved the original study.

That's the idea behind **Claims vs. Evidence**. I want readers to see the original claim, the methods behind it, relevant outside research, what we could test ourselves and the parts we still don't know. I also want them to see the history. A score from a launch announcement should have a date and a comparison point.

## What I meant by local

I initially talked about cloud AI as if it represented corporate interests and local AI as if it represented ordinary people. I could hear my own preference coming through. I asked for pushback because I didn't want the whole project to inherit that assumption.

The example that made me reconsider it was Meta. In [a public explanation of its Llama strategy](https://about.fb.com/news/2024/07/open-source-ai-is-the-path-forward/), Mark Zuckerberg described why distributing models openly could help Meta avoid depending on another company's platform. Those same models can give individuals more control over where they work. A company and a consumer can benefit from the same decision for different reasons.

What I was trying to describe was **individual autonomy**. Can I keep a version that works for me? Can I use it without sending a document away? Can I keep working when a subscription changes? Can I switch tools without losing the project I've spent months building?

I tried explaining it through a comparison with residential solar power. Owning equipment at home gives you a different relationship with a central provider. You trade an ongoing dependence for some upfront cost, maintenance and control. That's where the analogy helped. It broke down when I tried to carry it over to environmental impact. Running a model at home tells you where the computation happened. It doesn't tell you where the electricity came from or how efficiently the equipment was used.

Centralized infrastructure can be efficient and still give a user little control. Local hardware can give a user more control and still be expensive, slow or dependent on a vendor's drivers and license. I want those trade-offs visible at the same time.

### The question my own computer raised

I have a Mac with 32 GB of memory. I was interested in running a model myself, but I didn't know which one I could run comfortably while still using the computer for everything else.

Then I caught myself repeating another assumption. People say local models are weaker. What, exactly, are we comparing?

If I compare a compressed model on a laptop with a large hosted model that can search, run code and spend more time reasoning, I've changed nearly everything at once. I might learn which setup works better for me. I haven't learned how much of the difference came from running locally.

I want to separate four comparisons.

| Question | What to hold steady |
| --- | --- |
| Does the deployment environment matter? | Same weights, precision, prompt, context and tools where possible |
| What do I lose by compressing the model? | Same model and task, different numerical precision |
| What changes with model size? | Related versions in one family with comparable settings |
| What should I actually use? | Same user workload and realistic limits on money, time and hardware |

For the last comparison, I want to know whether a model fits comfortably, whether it slows down other apps, how long the answer takes and how much fixing it needs. A hardware recommendation should say which chip, available memory, context length and software were tested. A memory number alone isn't a promise.

That brings the project back to my mentor's original question, with a clearer idea of what the answer would mean to someone.

## Who gets access, and who decides?

Some of my interest in this comes from watching debates about AI restrictions. I wondered whether institutions could gain access to capabilities that ordinary people could no longer use. I was also concerned about how much authority a small number of providers could have over tools people increasingly rely on.

Those are reasons to investigate access. A government contract by itself tells me nothing conclusive about an undisclosed model. A few people switching services can't establish a monopoly. I'd need to define the market, examine switching costs, document which capabilities are actually available and leave gaps in the record where I don't have evidence.

I also wanted to hear the strongest business explanation. A company serving millions of people has to manage computing capacity, reliability, abuse prevention, customer commitments and the cost of each request. A fixed monthly price and unpredictable demand create a real tension. As a customer, I can understand that and still ask whether the limits were disclosed before I paid and whether I was told when they changed.

An [Anthropic engineering postmortem](https://www.anthropic.com/research/a-postmortem-of-three-recent-issues) gave me a useful example. The company described infrastructure problems, including routing errors, that affected response quality. A person observing worse responses might have been right about the experience while being wrong about the reason. The postmortem is the company's account. I'd keep that distinction visible too.

If this part of the project grows, I'd want a timeline that puts product changes next to release notes, public statements, pricing, incident reports and independent measurements. A CEO's stated strategy, a product team's decision and an engineering incident answer different questions. When internal reasoning isn't public, the honest entry is “unknown.”

I raised environmental costs in that discussion because computers, chips, electricity and infrastructure all matter. I don't assume the net impact of every application is negative. Measuring it properly would require a comparison with what the work replaced, comparable energy data and a way to account for failed attempts. I chose to leave that as a future investigation.

## Who checks the people doing the checking?

I started out skeptical of benchmarks published by companies selling their own models. Then I had to ask why I'd automatically accept a score from an outside organization or a university.

What did the researchers set out to learn? Who paid for the work or supplied computing resources? How did they choose the tasks? What did they exclude? Could someone else repeat the study? Would they have collected the same data if their question had been different?

Four projects gave me different starting points. Stanford HELM made me think about measuring several qualities on the same task. METR made me ask how much work an agent could finish without help. Artificial Analysis made me look beyond the price of a token to the cost of doing a job. LiveBench raised a difficult problem for historical comparisons. I need stable tasks to measure change, and I also need fresh tasks the models are unlikely to have seen.

I want to keep both kinds of tasks and label them separately. The [research notes](research-notes.md) explain which parts of those methods fit the first experiment.

### Then I had to ask the same questions about myself

I'm learning to code, and I use AI assistants extensively. Building this alone at the level I imagine would take me a long time. I'd rather be specific about where I needed help than let someone assume I wrote and independently verified every line.

That puts me in an unusual position. What if someone asks which model helped write the code that judged its own performance?

I've used ChatGPT and Claude to compare approaches and look for mistakes. I'd like to try a more deliberate process with other assistants, including Gemini, research tools such as Perplexity and local models when available. Give them the same written question separately. Save their initial answers. Let them challenge one another, then check the disagreement against a known result, a source document or an independent calculation.

Imagine two assistants disagree about the judge agreement score. I want to be able to count the four cells of the confusion matrix myself, calculate the result on a small example and turn that example into a permanent test. If I can't explain the number, I'm not ready to ask someone else to trust it.

There's another study hiding in that process. Does a second reviewer catch enough genuine defects to justify the extra time? How often does an assistant flag something that was already correct? Did I finish faster once I count the time I spent explaining, debugging and checking? Ordinary development logs could help me form hypotheses. Ranking assistants fairly would require comparable assignments.

For now, I'm responsible for understanding the question, checking the data and deciding what conclusions the evidence supports. Keeping a record of AI assistance is part of that responsibility.

## Why I decided to keep the big map

I enjoy following a question until I can see how it connects to everything else. I can also reach a point where the project in my head needs an entire organization. Once I realize how far away that is, it's tempting to stop.

I ran into some of that with an earlier career project. Building a useful prototype was one challenge. Getting an institution to review, adopt or fund it was another. I wanted to carry that lesson forward without letting it shut down the part of me that likes imagining what could exist.

I don't need every idea to become a feature this semester. I do want the ideas somewhere another person can read them, question them or build on them. I can keep a map for years and still choose one small thing to finish today.

## Where the ideas live now

| Research direction | Question worth keeping | What would make it feasible |
| --- | --- | --- |
| Everyday capability | Can it analyze data, follow constraints, retain context, research sources, solve problems and produce usable files? | Start with one checkable task, then add new domains one at a time |
| Model evolution | Did an update improve the work I care about or break a previously reliable case? | Versioned prompts, model identities, dated pricing and repeated reference cases |
| Claims and evidence | Can we observe the advertised gain under comparable conditions? | Original claim, comparable protocol, false-alarm counts and source disclosures |
| Local and hosted AI | What can I keep doing independently on hardware I already own? | Measured device profiles and controlled comparisons |
| Product access | What did a paying user gain or lose? | Dated plan limits, incidents, routing evidence and permitted observations |
| Consumer recommendations | Should I switch, upgrade, run locally or keep what I have? | Tested workloads, user priorities, costs and room for “insufficient evidence” |
| Governance and resources | Who controls access, and what does completing a task consume? | Public records, comparable measurements and clear limits on inference |
| AI-assisted development | Which kinds of review actually improve this project? | Contribution records, independent verification and comparable tasks |

Eventually I'd like a person to be able to pick the kind of work they do, set a budget and say how much they care about privacy or working offline. They should see the trade-offs in plain language. A researcher should be able to open the same result and inspect the raw evidence. Sometimes the most useful recommendation might be to keep what they already have.

## The first question I can answer

The [first sales task](../benchmarks/sales-001.json) has two regions and two months. January sales total $2,000. February sales total $1,800. The North lost $300 while the South gained $100. I can check that with a pencil.

What I can't tell from those numbers is whether customers left, prices changed or a shipment arrived late. A model could calculate everything correctly and still make up the most important part of its explanation.

That's where I want to begin. Ask for the same analysis three ways. Repeat each question. Check the numbers. Look for invented explanations. Then show somebody exactly what happened, including the parts I still can't explain.

*Continue to the [research charter](research-charter.md) and [pilot protocol](pilot.md).*
