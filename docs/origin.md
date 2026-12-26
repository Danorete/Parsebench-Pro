# Why I started Parsebench Pro

*An account of the project’s origins and the ideas behind it · December 2026*

*I’m Ore Ajibade, the person behind Parsebench Pro. I developed the ideas in this story through conversations with ChatGPT, OpenAI’s AI assistant. I also used Anthropic’s assistant, Claude, during development of the original project. ChatGPT helped draft and edit this account. I’ve identified the questions I brought to those conversations, the feedback I received and the decisions I made. I’ve paraphrased the exchanges below except for the short quotation from my request for pushback.*

[The first experiment](#a-question-from-my-mentor) · [The pivot](#why-i-started-over) · [Local AI](#what-i-meant-by-local) · [Research integrity](#who-checks-the-people-doing-the-checking) · [The growing iceberg](#the-growing-iceberg-of-knowledge) · [The idea map](#where-the-ideas-live-now) · [The first live review](#when-my-notes-and-the-dropdown-disagreed)

## A question from my mentor

A mentor asked me to compare AI models I could run on my own computer with models I could use over the internet through a provider. If I gave both the same job, which would do it better? How much would each one cost? My mentor also wanted me to track tokens, the small pieces of text a model processes when it reads a request and writes an answer. Many providers use those counts to calculate the bill.

At first, that sounded like a project I could finish and put on my résumé. I could collect the results, write some Python, build a dashboard and explain the findings. I study computer information systems with a concentration in data analytics. One of the things I enjoy most is taking information that looks complicated and explaining it to someone who has a decision to make.

I chose a task I could check myself. I wrote fictional résumés and an answer key, then asked AI models to turn the text into an organized record of names, employers, job titles and dates. That's what I mean by résumé extraction.

I thought the hard part would be getting a model to find everything on the page. I ended up just as interested in what it added.

## Six résumés, 48 calls and 192 judgments

The [original Parsebench study](https://github.com/Danorete/llm-judge-experiment/tree/afebcbf083e4dbbf5fb19d3726ee95fad89fb54b) used six fictional résumés. I wanted to know how models handled the things people actually put on a page. Someone gets promoted and holds two titles at one company. Someone works at a client through a staffing agency. A two-column layout turns into a confusing block of text. A phone number is missing. A person gives a year without a month.

In September 2026, I gave each of four models the same six résumés twice, once with a short set of instructions and once with a more detailed version. Those instructions are what I call a prompt. That gave me 48 completed records. A human reviewer assessed each one. Four models also acted as judges, each deciding whether to accept or reject all 48 records. That's where the 192 AI judgments came from. I still had only six different documents.

I had to decide what counted as getting a résumé right. My automated check required the name, email and complete set of jobs to match the answer key. It let a record pass even if the model got the education section wrong. Forty-five records passed that check. The human reviewer accepted 42. If I'd stopped at the automated pass rate of 93.8%, I would have missed some of the mistakes a person cared about.

I ran into the same problem trying to compare costs. I had prices for 36 calls and no recorded price for the 12 Hermes Chat calls. Putting a zero in those empty cells would have made Hermes look free.

Even the names of the scores needed attention. For work history, I could count which jobs a model got right, missed or added. That let me calculate F1, a score that balances how many of the jobs it listed were correct with how many of the real jobs it found. For fields like education, I only knew whether the answer matched. I called that field accuracy so the label would reflect what I had actually measured.

I wanted to click a number and see the documents behind it. That became the Case Inspector. I also wanted to check the judges themselves. That became the Judge Audit.

The AI judges agreed with the human reviewer 82.3% of the time. At first glance, that sounded encouraging. Then I considered what would happen if a judge simply accepted everything. Since the human accepted 42 of 48 records, that judge would agree **87.5%** of the time without reading a single résumé. It would also miss every rejection.

That’s why I show the individual mistakes alongside agreement. I also report Cohen’s kappa, which adjusts for the agreement expected by chance given how often each side accepts or rejects. In this study it was 0.292.

I was also curious whether models favored their own work. In this sample, GPT-4o mini accepted four of its own 12 outputs and 19 of 36 from other models. It went in the opposite direction from the easy story about favoritism. The outputs could have differed in quality. The sample was small. What interested me was how quickly a result could challenge the question I thought I was asking.

The [original tests](https://github.com/Danorete/llm-judge-experiment/blob/afebcbf083e4dbbf5fb19d3726ee95fad89fb54b/src/lib/metrics.golden.test.ts) preserve the study's reference results. They belong to that project.

## The advice I kept hearing

I'd see somebody post a design they had made with AI. I'd open what looked like the same product, try to describe what I wanted and get something that looked nothing like the example. The advice I kept hearing was to write a better prompt.

Maybe my instructions were the problem. But I hadn't seen the other person's first attempt. Did they have a different plan? Had they used other tools? How many revisions had it taken to get the result they decided to post?

In a conversation with ChatGPT, I brought up how frustrating it was to hear that explanation every time somebody struggled to reproduce a demonstration. ChatGPT suggested comparing a casual request with a structured one and an expert one. I liked the idea, but it raised another question. If the expert supplied a checklist and the beginner didn't, was I measuring the wording or the extra information?

I had a small version of that question sitting in my own data.

| Strict checks passed | Baseline v1 | Explicit v2 |
| --- | ---: | ---: |
| Claude Haiku 4.5 | 6 of 6 | 6 of 6 |
| Gemini 3.6 Flash | 6 of 6 | 6 of 6 |
| Hermes Chat | 6 of 6 | 6 of 6 |
| GPT-4o mini | 5 of 6 | 4 of 6 |

Each number counts résumés that passed the automated checks. For GPT-4o mini, the extra failure was a résumé that listed some dates by year alone. In the [second run’s record](https://github.com/Danorete/llm-judge-experiment/blob/afebcbf083e4dbbf5fb19d3726ee95fad89fb54b/data/runs/2026-09-17_resumes_v2.json), the work history failed to match the answer key. That was enough to fail the automated check.

The human reviewer pointed out something else. The résumé said the person graduated in 2022. The model supplied January 2022. For someone reading the finished record, the invented month looked just as certain as the year.

That was the kind of detail I wanted people to be able to find for themselves. A drop of nearly 17 percentage points sounds dramatic. In this experiment, it meant one more résumé failed.

I went back to [the prompts](https://github.com/Danorete/llm-judge-experiment/tree/afebcbf083e4dbbf5fb19d3726ee95fad89fb54b/prompts). The second one gave more detailed instructions about dates, employer names, promotions and staffing arrangements. I'd changed several things together and had only one attempt per combination. I couldn't isolate which instruction mattered. I didn't even know how often the exact same prompt would have produced a different result.

That left me with two different experiments I wanted to do.

- **Same job, different words.** Keep the requirements identical. Repeat each phrasing and see how often the answers change.
- **Same goal, different amounts of help.** Give one model a casual request, a structured request and an expert specification. Score their shared requirements separately from anything the expert prompt added.

The second experiment gets at the question that interests me most. How much does a person already have to know about a job to get an AI assistant to do it well?

## Why I started over

I kept seeing demonstrations of new AI releases, followed by reviews questioning what the demonstrations actually showed. I'd see people leave one service because they felt it was getting worse, its limits had changed or it couldn't keep up with a project. A competitor would release something new. Then the original company would announce another model and people would consider switching back.

I didn't have data showing how common that cycle was. It was something I was noticing, and I recognized the feeling behind it. I wanted a record I could consult before deciding whether to switch.

Take a problem I might describe as “my assistant keeps losing track of this document.” Even if I could reproduce it, I'd still have several possibilities to check.

- The underlying model may have changed.
- The application may have changed how much of the conversation it retained.
- My plan may have hit a limit or switched which model handled the request.
- An integration may have stopped working.
- The task itself may have become harder as my project grew.
- I might remember the unusually good runs more clearly than the ordinary ones.

When I described this cycle to ChatGPT, it suggested separating three things I'd been talking about as if they were interchangeable.

- The **model** generates the answer. I can test it directly by sending a request from a program.
- The **product** is the app I pay for. Its rules determine which tools I can use and when I run out of messages.
- An **agent** can take several steps to finish a job, such as searching for a source, running a calculation and correcting a mistake.

That distinction changed what I wanted to measure. If I ask an assistant for a report and it gets the right answer after running a spreadsheet calculation twice, I care that the report is right. If I'm trying to understand how it got there, I also need to know that it used a spreadsheet and tried twice.

For a while, I planned to keep adding features to the résumé dashboard. Claude had helped with the early development work. I then handed the project to ChatGPT to review the code, fix issues and build the Overview and Judge Audit pages. I set the direction and reviewed what the assistants produced.

I asked ChatGPT to put together a design brief for Google Stitch, a tool that generates interface prototypes. The proposed screens led from a chart to a prompt comparison to an individual résumé. Looking at that plan made something click.

Even after all that discussion about how people choose AI tools, the entire design still led back to a résumé. I asked ChatGPT what it would look like to step away from extraction entirely. It suggested starting with everyday tasks such as analyzing data, following instructions and remembering details in a long conversation. I decided to give that idea a project of its own.

That's why I chose a separate repository and the name **Parsebench Pro**. The original work stays available on its own terms. This project starts with a different question.

> How reliably can AI help someone do everyday work, and how much does that person have to bring to the interaction?

## How a chart can tell three stories

Imagine a fictional evaluation in which accuracy rises from 65% to 85%. I can describe that as a 20 percentage-point increase, about a 31% relative improvement in accuracy, or about a 57% reduction in errors. All three calculations work. Each one leaves a different impression.

I could also start the axis of a bar chart at 60%. Now the second bar looks five times as tall as the first. A reader skimming the graphic could walk away with an idea that the actual numbers don't support.

I kept thinking about that when I saw companies publish results from their own benchmarks. Who chose the problem? What were they trying to demonstrate? Was the model given more time, tools or attempts than the previous version? Did the benchmark change between releases? Would someone on the plan I can afford get that same setup?

During that conversation, ChatGPT pointed me to [Anthropic’s December 21, 2026 announcement](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6). Anthropic announced two models that day, Claude Opus 5.6 and Claude Sonnet 5.6. The document example compared **two versions of Sonnet**.

According to Anthropic, an outside tester asked the models to audit 540 pages of company documents containing deliberately inserted errors. **Claude Sonnet 5.6 found 94% of those errors. Claude Sonnet 5.5 found 65%.** That's a difference of 29 percentage points. The percentages describe errors detected, so 540 pages doesn't tell me how many mistakes either model actually found.

I wanted to know how many errors the tester had planted, how often each model flagged correct information and how long a person spent following up. If I’m the one responsible for reviewing those documents, every false alarm is another thing I have to check.

I could create a set of fictional business documents, introduce known errors and measure both missed errors and false alarms. Without the same documents and conditions, I'd be testing a related capability. I couldn't honestly say I'd reproduced or disproved the original study.

That's the idea behind **Claims vs. Evidence**. I want to put the dated claim beside the exact comparison, outside evidence, my own findings and any unanswered questions. The Sonnet figures above come from Anthropic. I haven't run that audit myself.

## What I meant by local

I caught myself talking about cloud AI as if it served companies and local AI as if it served ordinary people. I knew which side I was rooting for. I told ChatGPT, “I would like some pushback on this entire idea.” I wanted to hear how a researcher might challenge my assumptions and how a company might defend its choices.

ChatGPT brought up Meta. I could download a model from Meta's Llama family and run it on a computer I controlled. Why would a company with its own AI products help me do that?

I wanted a more specific answer than “it benefits Meta.” Was I talking about Meta's assistant, a newer model like Muse Spark, or something else?

In [a July 2024 essay](https://about.fb.com/news/2024/07/open-source-ai-is-the-path-forward/), Meta CEO Mark Zuckerberg explained the business case. If enough developers use Llama, software companies have a reason to build tools that work with it, and chipmakers have a reason to make it run more efficiently. Meta can use those improvements in its own services. It also has less reason to depend on a competitor that could change the price or terms of access.

There’s a concrete product example. In April 2025, [Meta introduced its standalone Meta AI app](https://about.fb.com/news/2025/04/introducing-meta-ai-app-new-way-access-ai-assistant/) built with **Llama 4**. Meta AI is the assistant people interact with. Llama 4 was the model behind that version of the app.

Later, [Meta introduced Muse Spark](https://ai.meta.com/blog/introducing-muse-spark-msl/) as the first model in a new family, also available through Meta AI. That clears up a distinction I had missed. The same app can give people access to different models over time. I haven't found evidence in those announcements that releasing Llama directly improved Muse Spark.

The part that stuck with me was that Meta wanted some of the same independence I wanted. Meta wanted room to build its products without another company dictating the terms. I wanted to keep using a tool without depending on a company's next decision. Those interests can overlap even when the reasons are different.

What I was trying to describe was **individual autonomy**. Can I keep a version that works for me? Can I use it without sending a document away? Can I keep working when a subscription changes? Can I switch tools without losing the project I've spent months building?

I tried explaining my thinking to ChatGPT by comparing a local model with solar panels on a house. I was thinking about what it means to own equipment instead of depending entirely on a central provider. Owning the equipment gives me more control, along with the upfront expense and the responsibility for keeping it working.

ChatGPT pointed out where the analogy broke down. Installing solar panels changes how electricity is generated. Running a model on my Mac changes where the electricity is used. A data center might even use less energy per request by processing many requests together. I had been trying to answer a question about control with an analogy that also implied something about efficiency.

Centralized infrastructure can be efficient and still give a user little control. Local hardware can give a user more control and still be expensive, slow or dependent on a vendor's drivers and license. I want those trade-offs visible at the same time.

### The question my own computer raised

I have a Mac with 32 GB of memory. I was interested in running a model myself, but I didn't know which one I could run comfortably while still using the computer for everything else.

I asked ChatGPT why local models were weaker. Its first challenge was to the premise. Which models was I comparing, and what else had I changed besides where they ran?

If I compare a compressed model on a laptop with a large hosted model that can search, run code and spend more time reasoning, I've changed nearly everything at once. I might learn which setup works better for me. I haven't learned how much of the difference came from running locally.

A common way to fit a model on a laptop is to store the numbers it learned during training with fewer digits of precision. That saves memory and can change the answers. I'd like to separate four questions that I had originally rolled into one.

| Question | Comparison I'd make |
| --- | --- |
| Does the location matter? | Run the same model files locally and remotely with matching instructions, tools and settings wherever possible. |
| What do I lose by compressing the model? | Run the same tasks before and after reducing numerical precision. |
| Does a larger version help? | Compare sizes within one model family under similar conditions. |
| What should I actually use? | Give each affordable setup the same work and count the time, expense and corrections. |

For that last comparison, I want to know whether a model fits comfortably, whether it slows down other apps, how long the answer takes and how much fixing it needs. A hardware recommendation should say which chip, available memory, context length and software were tested. A memory number alone isn't a promise.

That brings the project back to my mentor's original question, with a clearer idea of what the answer would mean to someone.

## Who gets access, and who decides?

Some of my interest in this comes from watching debates about AI restrictions. I wondered whether institutions could gain access to capabilities that ordinary people could no longer use. I was also concerned about how much authority a small number of providers could have over tools people increasingly rely on.

Those are reasons to investigate access. A government contract by itself tells me nothing conclusive about an undisclosed model. A few people switching services can't establish a monopoly. I'd need to define the market, examine switching costs, document which capabilities are actually available and leave gaps in the record where I don't have evidence.

When I asked ChatGPT to argue the company's side, it offered a possible explanation for usage limits. A customer pays a fixed monthly price, but the cost of serving that customer can vary with every task. A short answer and an hour of tool use put different demands on the system. That was ChatGPT's hypothetical business argument. I had no evidence that it explained a particular provider's decision.

I came away with a question I could investigate as a customer. What did the company promise when I signed up, what could I actually do, and how much warning did I get when the terms changed?

ChatGPT also pointed me to [Anthropic's September 2025 account of three technical failures](https://www.anthropic.com/research/a-postmortem-of-three-recent-issues). Anthropic said some requests went to servers set up for the wrong conversation length, which hurt the quality of the answers. Someone could accurately describe a decline in Claude's performance and still be mistaken about why it happened. I'd want to label that explanation as Anthropic's account and keep it separate from anything I could measure myself.

If this part of the project grows, I'd want a timeline that puts product changes next to release notes, public statements, pricing, incident reports and independent measurements. A CEO's stated strategy, a product team's decision and an engineering incident answer different questions. When internal reasoning isn't public, the honest entry is “unknown.”

I raised environmental costs in that discussion because computers, chips, electricity and infrastructure all matter. I don't assume the net impact of every application is negative. Measuring it properly would require a comparison with what the work replaced, comparable energy data and a way to account for failed attempts. I chose to leave that as a future investigation.

## Who checks the people doing the checking?

I started out skeptical of benchmarks published by companies selling their own models. Then I had to ask why I'd automatically accept a score from an outside organization or a university.

What did the researchers set out to learn? Who paid for the work or supplied computing resources? How did they choose the tasks? What did they exclude? Could someone else repeat the study? Would they have collected the same data if their question had been different?

I asked ChatGPT to look beyond company announcements. It suggested four places to start, and I took a different question from each.

- **Stanford's Holistic Evaluation of Language Models (HELM).** If an answer is accurate, does it stay accurate when I rephrase the question?
- **Model Evaluation & Threat Research (METR).** How difficult a task can an agent finish without someone stepping in? How does that compare with the time a person would need?
- **Artificial Analysis.** If a model is cheaper per token but takes many more tokens to finish, what did the whole job cost?
- **LiveBench.** If a test has been online for years, how can I tell whether a model has seen the questions before?

That last question creates a problem for a project about change over time. I need familiar tasks to compare releases and fresh tasks to see whether the results hold up on new material.

I want to keep both kinds of tasks and label them separately. The [research notes](research-notes.md) explain which parts of those methods fit the first experiment.

### Then I had to ask the same questions about myself

I'm learning to code, and I use AI assistants extensively. Building this alone at the level I imagine would take me a long time. I'd rather be specific about where I needed help than let someone assume I wrote and independently verified every line.

That puts me in an unusual position. What if someone asks which model helped write the code that judged its own performance?

I've used Claude and ChatGPT to compare approaches and look for mistakes in each other's work. In the conversation that shaped this project, I told ChatGPT I wanted to go further. What if I gave the same problem to several assistants and had them challenge each other's reasoning?

ChatGPT raised an objection I want to keep in the record. Several assistants can repeat the same mistake. If I show the second one the first one's answer, I might also influence the review before it begins.

My plan is to collect separate answers first. If two assistants disagree about the judge agreement score, I can sort the verdicts into four groups. I can count how often both accepted, both rejected, only the human accepted or only the AI accepted. I can add up the two groups that agreed, divide by the total and check the program against my own calculation.

I'd like to involve Google's Gemini, Perplexity for finding sources and models I can run locally. Those are proposed roles. None of them independently verified this story or the new sales benchmark.

There's another study hiding in that process. Does a second reviewer catch enough genuine defects to justify the extra time? How often does an assistant flag something that was already correct? Did I finish faster once I count the time I spent explaining, debugging and checking? Ordinary development logs could help me form hypotheses. Ranking assistants fairly would require comparable assignments.

For now, I'm responsible for understanding the question, checking the data and deciding what conclusions the evidence supports. Keeping a record of AI assistance is part of that responsibility.

## Why I decided to keep the big map

I enjoy following a question until I can see how it connects to everything else. I can also reach a point where the project in my head needs an entire organization. Once I realize how far away that is, it's tempting to stop.

I ran into that with Link, a career companion app I had been working on. I could picture students trying it, giving me feedback and helping me make a case for wider adoption. Then I started thinking through what it would actually take to get a university to review, approve and pay for a tool. Building the prototype answered only the first of those questions.

When ChatGPT pointed out that my growing list of research ideas could keep an entire organization busy, I recognized the pattern. I agreed about the scope. I pushed back on the timeline. I have time to work on this for years, and I don't want an idea to disappear just because I can't build it by myself right now.

That’s why I asked ChatGPT to save the larger map while I picked one experiment I could finish. If someone else sees a question here and knows how to take it further, that’s part of the reason I wanted it written down.

I don't need every idea to become a feature this semester. I do want the ideas somewhere another person can read them, question them or build on them. I can keep a map for years and still choose one small thing to finish today.

## The growing iceberg of knowledge

I caught myself doing something while I was reading an earlier draft of this story.

I had asked ChatGPT to explain how releasing Llama could benefit Meta. I also wanted to know which two models Anthropic was comparing when it reported an improvement. I could follow the conversation because I’d been there for every question that led up to it. Someone opening this page for the first time hadn’t.

Once those gaps were filled in, I read it again and thought about how easily I could still lose someone in the first two or three sentences. Even explaining what a model is can turn into a conversation about the difference between the AI someone talks to every day and the technology running behind it. By then, I might have forgotten the question that person actually asked. Is it worth switching?

I don’t think there’s anything wrong with getting lost there. I’m studying Computer Information Systems with a concentration in Data Analytics, and I still have to stop and ask what somebody meant by a number. The more I learn, the easier it gets to forget which parts I needed somebody to explain to me in the first place. And while I’m catching up, the iceberg of knowledge continues to grow.

That’s the part of data analytics I keep coming back to. I want to be able to sit down with somebody who has a decision to make and explain what I found in a way that helps them make it. I also want them to feel comfortable asking me how I know.

When I brought that up, ChatGPT suggested letting readers choose how deep to go. I started thinking about what that would mean for the first sales example. Somebody might only have time to read that sales fell by $200. If I leave out the fact that I don’t know why, they could walk away thinking I’ve figured out more than I have. That part needs to be in the first answer, too.

Somebody else might want to check my math. And the person I’m most interested in hearing from might agree with every number and still ask whether I’m giving an AI too much credit for getting the math right when it made up the explanation.

I want all three people to have a way into the same conversation. That’s what [making the research accessible](research-charter.md#can-readers-check-the-answer) means to me.

## Where the ideas live now

| Research direction | Question worth keeping | What would make it feasible |
| --- | --- | --- |
| Everyday capability | Can it analyze data, follow constraints, retain context, research sources, solve problems and produce usable files? | Start with one checkable task, then add new domains one at a time |
| Model evolution | Did an update improve the work I care about or break a previously reliable case? | Versioned prompts, model identities, dated pricing and repeated reference cases |
| Claims and evidence | Can I observe the advertised gain under comparable conditions? | Original claim, comparable protocol, false-alarm counts and source disclosures |
| Local and hosted AI | What can I keep doing independently on hardware I already own? | Measured device profiles and controlled comparisons |
| Product access | What did a paying user gain or lose? | Dated plan limits, incidents, routing evidence and permitted observations |
| Consumer recommendations | Should I switch, upgrade, run locally or keep what I have? | Tested workloads, user priorities, costs and room for “insufficient evidence” |
| Governance and resources | Who controls access, and what does completing a task consume? | Public records, comparable measurements and clear limits on inference |
| AI-assisted development | Which kinds of review actually improve this project? | Contribution records, independent verification and comparable tasks |

Eventually I'd like a person to be able to pick the kind of work they do, set a budget and say how much they care about privacy or working offline. They should see the trade-offs in plain language. A researcher should be able to open the same result and inspect the raw evidence. Sometimes the most useful recommendation might be to keep what they already have.

## The first question I can answer

The [first sales task](../benchmarks/sales-001.json) has two regions and two months. January sales total $2,000. February sales total $1,800. Sales in the North fell by $300 while sales in the South rose by $100. I can check that with a pencil.

What I can't tell from those numbers is whether customers left, prices changed or a shipment arrived late. A model could calculate everything correctly and still make up the most important part of its explanation.

I want to ask for the same analysis three ways, repeat each question and check both the arithmetic and the explanations. Then I can show someone exactly what happened, including the parts I still can't explain.

## When my notes and the dropdown disagreed

When I opened the first live review, I had to ask ChatGPT if I was supposed to be grading the code on the left side of the screen.

I’d spent all this time talking about how easily somebody could get lost in the first two or three sentences of an explanation. Then I opened a tool I’d helped design and got lost in it myself.

Once I understood that I was grading the answer, I ran into a question that was harder to explain. The form asked me to choose between *Limits only* and *Open hypothesis with explicit limits*. I could make a case for either one. Every time I tried to explain my choice in the notes, I could hear the argument for picking the other one.

Here’s an invented example to show the difference.

> The sales table doesn’t tell me how many customers made a purchase or how much each customer spent.

Now compare that with a slightly different explanation.

> Sales could have fallen because fewer customers made a purchase or because each customer spent less. The table doesn’t tell me which, if either, happened.

Reading the first one, I’m already thinking about whether fewer people came in. But who came up with that explanation? Did the AI suggest it, or did I make the connection because of the way I think about the numbers?

That was the part I kept coming back to. If I picked *Open hypothesis*, I might be giving the AI credit for a thought I finished myself. If I picked *Limits only*, somebody reading that label might assume the answer stopped at *I can’t tell*. They’d miss the fact that it had pointed me toward two specific things worth checking.

ChatGPT pushed back on one part of my reasoning. An analyst can put several possible explanations on the table without picking a favorite. I agreed. What I still wanted to know was whether naming a gap in the data was enough to say the analyst had offered an explanation at all.

Both choices passed the evidence check. I could have picked either one and moved on without changing the score. That almost made it easier to overlook what was bothering me. If I came back six months later to count how often an AI suggested possible explanations, I’d be treating that click as evidence of something I wasn’t sure I’d seen.

Before the pilot, I’d asked ChatGPT, Claude, Perplexity and Gemini to help me think through the rules. Some of that feedback had already touched on the difference between saying something was possible and saying it was likely. I didn’t see this particular problem until I had to explain my own choice. That made me wonder how much of the difference came from the job I’d given each reviewer. Critiquing a set of instructions and trying to use them are two different experiences. I’d like to give people and AI assistants the same examples to grade and see which problems each catches.

I decided to keep the rules for this run and [record the ambiguity](ideas/v2-review.md). For a future version, I want to ask two questions separately. Did the answer stay honest about what the evidence supports? What did it do with the uncertainty? An answer can acknowledge a limit, name missing information, suggest an explanation and propose a way to test it. I want to be able to record each thing I actually saw.

I started this experiment worried that an AI might make a claim the numbers couldn’t support. I hadn’t thought about how easily I could do the same thing with a dropdown.

## What I want to remember six months from now

When ChatGPT suggested building a way for other people to reproduce the experiment, my first thought was about time. I already had the files. Why spend hours organizing them after every experiment when I could finish building the project and come back to them?

Then I looked at what I actually had. In my first review, five answers had the exact same note. I’d picked one explanation label four times and a different one the fifth time. Claude caught that in its audit. I could open the file and see what I picked. The note couldn’t tell me why I made a different choice.

GitHub Copilot pointed out a second gap. Someone reading the public project could see six answers that passed. How would they know I’d asked nine times? The records of the other three attempts were in a separate private archive. That difference matters to someone deciding whether they can count on getting an answer.

I still want time to build. The compromise I reached with ChatGPT is to save the evidence as I go and [review the method](reviews/v1.md) when I’m ready to change how I grade. If I find something that could change a result, I’ll look at it sooner.

There are two questions I want a reader to be able to ask. “If I use your rules on the answers you saved, do I get your numbers?” And “If I ask the AI again today, will it do the same thing?” I can check the first one with the files I have. The second takes another experiment.

## When the reviewers challenged the measurement itself

In the next calibration exercise, I could highlight more than one phrase in a statement and explain why each mattered. The task looked simple. I was reading ten variations of sales explanations and checking what the numbers could actually support.

Then I got stuck on two words: *fewer orders*. That could explain a decline in revenue, but nothing in the table told me how many orders there had been. I could make a case for calling it a possible explanation or a limitation. ChatGPT explained that the missing information was something I had noticed as a reviewer, while the statement's wording determined whether the AI was presenting the explanation as a possibility or a fact.

I wanted to preserve both insights. We discussed several more examples, including a discount that *could* increase orders versus one that *will* increase orders. We ended up proposing two separate ways to describe a highlight: what the AI was doing analytically and what the evidence supported. In the [completed calibration](audits/2026-12-26-sales-contrast-collaborative-calibration.md), all ten final judgments matched our draft key, but some of my highlighted phrases had different categories. ChatGPT had helped design the key and had discussed the judgments with me, so that agreement was not an independent validation.

I asked Claude to challenge the proposal instead of agreeing with it. It found something that ChatGPT and I had both missed. *Fewer orders* is a fragment, not necessarily a complete claim I can judge as true or false. Giving the dropdown more categories did not fix the fact that I was sometimes trying to grade two words without the rest of the sentence. Claude also pointed out that evidence and confidence were still mixed in our proposed categories. There is a difference between saying South fell by $100 when the table says it rose, and saying that we don't know why sales fell.

That distinction matters to me because I don't want cautious wording to hide a contradiction, and I don't want an AI penalized for pointing out something that is genuinely unknown. A reviewer should still be able to highlight what led them to a judgment. The highlighted words don't all have to become separately scored claims.

Claude initially suggested a comparative study with four outside reviewers. ChatGPT pushed back on the feasibility of that for a solo researcher, and on combining disagreement with unresolved judgments. I agreed that uncertainty should not be discouraged and asked ChatGPT to take its own objections back to Claude. I also asked why Gemini had not been part of that round of review.

Claude changed part of its position: outside reviewers weren't necessary just to see whether the instructions worked for me. It also challenged ChatGPT's suggested solo crossover study. Once I learn a new way to grade, I can't necessarily forget it when I return to the older method. Gemini, reviewing the same development problem separately without Claude's answers, agreed about the risk of hedged contradictions but recommended a different approach to the size of the pilot and the amount of detail in the confidence categories.

The [second-round audit](audits/2026-12-26-claim-methodology-round2.md) records those disagreements, including the proposals we have not adopted. These are AI critiques, not independent human reliability results. The next decision is still mine. I want to find out whether the simpler structure actually helps before adding it to the tool.

This is another reason I want to tell the full story of how Parsebench Pro is being built. I use AI to help me build and reason about a project that evaluates AI. I don't want that to be hidden, but I also don't want agreement between assistants to be mistaken for evidence. The point of having another reviewer challenge the work is that sometimes the first answer, including an answer I agree with, misses something important.

*Continue to the [research charter](research-charter.md) and [pilot protocol](pilot.md).*
