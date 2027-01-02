# Gotchas: Interviews at big tech level

> **In one line:** Good people mostly fail for reasons that have little to do with knowledge, and those can be practiced.

A *gotcha* is a mistake that is easy to make and hard to see. Each one here has the sign you'd notice, and a way out.

## The one that costs the most: answering too early

"Design a recommendation system." After ten seconds, many candidates draw a neural network. The interviewer writes down: *didn't ask what it's for*.

Use the first five minutes for four questions: **Who uses it, and what should get better? How many, how quickly? What data do we have? What would be a harmful mistake?** Then say your assumptions aloud, and go on. See [A method for ML system design](02-a-method-for-ml-system-design.md).

## Design rounds

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Thinking in silence** | The notes say "stuck" | Say what you're weighing up, also when you're unsure. [How these interviews work](01-how-these-interviews-work.md) |
| **The newest technology first** | "An agent", and no reason why | The simplest version first, then what forces you to go further. [A method for ML system design](02-a-method-for-ml-system-design.md) |
| **Forty minutes on the model** | No time for data, evaluation and watching it | Keep an eye on the clock, and announce each part. [A method for ML system design](02-a-method-for-ml-system-design.md) |
| **No numbers** | "It scales" | One estimate: requests, storage, cost. [Estimating out loud](03-estimating-out-loud.md) |
| **A number without a meaning** | "400 terabytes", and on to the next topic | Say what follows from it. [Estimating out loud](03-estimating-out-loud.md) |
| **Good on paper, and no metric** | "We'd see whether it's better" | One number for the business, one offline, and one that mustn't get worse. [A method for ML system design](02-a-method-for-ml-system-design.md) |
| **Hints treated as attacks** | You defend your idea for five minutes | A hint is help. Take it, and say what it changes. [How these interviews work](01-how-these-interviews-work.md) |
| **Only the sunny day** | "And if the model is down?" and silence | Name two failures yourself, before they ask. [Design: a chat assistant for millions](05-design-a-chat-assistant.md) |

## RAG and agents

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Permissions come up at minute 40** | It sounds like an afterthought | Say early who may see what. [Design: an assistant for company documents](06-design-a-company-assistant.md) |
| **"We'd use a vector database"** | That's a product, and not a design | Parsing, splitting, filters, ranking, freshness, evaluation. [Design: an assistant for company documents](06-design-a-company-assistant.md) |
| **The same design for every case** | News and contracts treated alike | Ask what is special here: speed, place, scale or form. [Four RAG designs with a catch](12-four-rag-designs-with-a-catch.md) |
| **"Guardrails" as one box** | No idea what happens inside | Name two checks, where they sit, and what they cost. [Design: a chat assistant for millions](05-design-a-chat-assistant.md) |

## Coding

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Coding before understanding** | The right solution to another problem | Repeat the task, with a small example. [ML coding](08-ml-coding.md) |
| **No test** | The interviewer finds the bug | Run through an example, then the empty and the largest case. [ML coding](08-ml-coding.md) |
| **Learned by heart** | One changed detail, and it falls apart | Explain each line while practicing. [ML coding](08-ml-coding.md) |
| **Dividing by zero, and taking the log of 0** | It works, except for the one they try | Say where numbers can break, and protect them. [ML coding](08-ml-coding.md) |

## Depth and stories

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Bluffing** | The third "why?" finds out | "I don't know. I'd find out like this". [Depth: when they keep asking why](09-depth-when-they-keep-asking.md) |
| **Everything on your résumé is fair game** | You can't explain your own project's loss function | Prepare three whys for each line. [Depth: when they keep asking why](09-depth-when-they-keep-asking.md) |
| **"We" in every sentence** | Nobody knows what *you* did | "The team built X, and I did Y". [Your stories, and a plan for eight weeks](10-your-stories-and-a-plan.md) |
| **A story without a result** | It just ends | What changed, in numbers, and what you'd do differently. [Your stories, and a plan for eight weeks](10-your-stories-and-a-plan.md) |
| **No failure to tell** | It sounds unlikely | One real mistake, and what you do since then. [Your stories, and a plan for eight weeks](10-your-stories-and-a-plan.md) |
| **Practicing alone, in your head** | Out loud, it takes twice as long | Practice with a person and a clock. [Your stories, and a plan for eight weeks](10-your-stories-and-a-plan.md) |

## Before you move on, check

- [ ] I ask four questions before I draw.
- [ ] I say one number, and what follows from it.
- [ ] I name failures before they ask.
- [ ] I've explained my project out loud, with three whys.

Found another one? [Add it](../CONTRIBUTING.md).

---

[All gotchas](../GOTCHAS.md) · [Section overview](README.md) · [Home](../README.md)
