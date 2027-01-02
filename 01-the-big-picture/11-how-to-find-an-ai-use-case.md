# How to identify an AI use case

> **In one line:** Look for work that hurts, describe it in one sentence, drop what has a stop sign, score the rest, and test the best one with real cases.

[Is AI the right tool?](07-is-ai-the-right-tool.md) checks *one* idea. This lesson comes before it: where do ideas come from, and which one goes first?

A **use case** is one task, for one group of people, with a result you can measure. "AI in customer service" is a topic. "Draft replies to questions about deliveries, so that customers wait 1 hour and not 1 day" is a use case.

## An analogy: looking for a leak

A plumber doesn't walk in and ask "where could I install a new pipe?" They ask where it's wet, follow the water to its source, and repair the worst leak first. Good AI projects start the same way, with the place where time, money or patience drips away.

**Where the analogy breaks:** a leak is a fault, and everybody agrees on it. Slow work often looks normal to the people who do it. You have to watch, and ask.

## The way from a complaint to a project

```mermaid
graph TD
    A["1. Collect: watch the work, and list what hurts"] --> B["2. Describe: one sentence for each"]
    B --> C{"3. A stop sign?"}
    C -->|Yes| D["Drop it, or solve it without AI"]
    C -->|No| E["4. Score: value, doable, wanted"]
    E --> F["5. Calculate the best three"]
    F --> G["6. Try one with 20 to 50 real cases"]
    G -->|"good enough"| H["7. Choose the simplest design"]
    G -->|"not good enough"| E
```

## 1. Collect: where to look

Sit beside people for a day, and don't ask "where could we use AI?" Ask these:

- What do you do again and again?
- Where do you copy things from one place to another?
- What are people waiting for?
- What do you look up, and where? Whom do you ask?
- What is left undone, because nobody has time?

The answers usually fall into one of these families:

| You hear | The task behind it | What often fits |
| --- | --- | --- |
| "I read hundreds of these and sort them" | **Sorting** | Classic ML, or an LLM that labels |
| "I type the figures from the PDF into the system" | **Extracting** | An LLM with fixed output, and checks in code |
| "I search five folders for the rule" | **Finding and answering** | [RAG](../07-rag/README.md) |
| "I write nearly the same letter every day" | **Drafting** | An LLM, and a person who approves |
| "We never know how many we'll need" | **Predicting** | [Classic ML, forecasting](../02-machine-learning/README.md) |
| "I read 40 pages to get the three points" | **Summarizing** | An LLM, with references to the page |
| "I look here, then there, and it's different each time" | **Doing, step by step** | Perhaps an [agent](../08-agentic-ai/29-workflow-agent-or-agentic-ai.md) |
| "I add up the same three cells every Monday" | **Calculating** | A formula or a script. No AI |

## 2. Describe: one sentence

> **When** *something happens*, **who** has to *do a task* with *this information*, which takes *this long* and happens *this often*. **Better would be** *a result that we can measure*.

For example: *When an invoice arrives, accounting types eight figures into the system. It takes 4 minutes, 3,000 times a month. Better would be 1 minute, with no more errors than today.*

If you can't fill a gap, that's your next question. The sentence doesn't mention AI, and that's on purpose.

## 3. Stop signs

Check these *before* you give points. A high score can't repair them:

| Stop sign | Do this instead |
| --- | --- |
| An exact rule exists | Write the rule |
| You may not use the data for this | Clear the rights first, or choose another task |
| Mistakes do real harm, and nobody checks | Let AI prepare, and a person decide |
| Nobody owns the process | Find an owner first |
| The process itself is broken | Repair or delete it. AI would only make it faster |
| Nobody can say what a good result is | Collect 20 good examples. If people disagree about them, a model can't learn it from you |

Some uses need more than a check. Hiring, credit and health can fall under strict laws. See [Governance and rules](../13-responsible-ai/README.md).

## 4. Score what's left

Give 1 to 5 points for three questions:

| | 1 point | 5 points |
| --- | --- | --- |
| **Value:** does it matter? | Saves one person a few minutes | Moves a number that the company watches |
| **Doable:** can we build it, with our data? | No examples, no access, mistakes stay hidden | Hundreds of past cases, easy to check, easy to undo |
| **Wanted:** will people use it? | Ordered from above | They ask every week when it's coming |

Then **multiply** them. When you add, 5 + 5 + 1 looks like a good 11. Multiplied it's 25 out of 125, and that's fair, because a product that nobody wants has no value.

Microsoft's guide for agents uses nearly the same three: [business impact, technical feasibility and user desirability](https://learn.microsoft.com/en-nz/azure/cloud-adoption-framework/ai-agents/business-strategy-plan).

Let three people score alone and compare. Where they differ by more than one point, they know different things, and the talk about it is worth more than the number.

## 5. Calculate the best ones

[`52_score_use_cases.py`](../examples/52_score_use_cases.py) does steps 3 to 5 for six invented ideas:

```text
Stopped before any points were given
  Decide on loans alone       nobody checks, and mistakes do harm
  Validate tax numbers        an exact rule exists, so write the rule

The rest, best first      points   saved a month   pays back after   needs at least
  Read figures from invoices  80        5,900 $         3 months   16% usable
  Draft replies to customers  80        3,133 $         8 months   41% usable
  Check contracts for risks   24          -40 $            never   61% usable
  Write the yearly report     18          350 $        43 months   28% usable
```

Look at the contracts. The task is important, and experts are expensive. But checking a result takes 45 of the 90 minutes, so nothing is saved. **Long checking is what ruins most of these calculations.** It might still be right if the AI finds risks that people miss. But then that's the goal, and you measure found risks, not minutes.

The last column is the useful one: it says what your test must show.

## 6. Try it, before you build it

Take 20 to 50 **real** cases, including ugly ones, and try them in an existing tool that you're allowed to use with this data. Count the usable results. Above your minimum? Go on. Far below? Take the next idea from the list. Write down beforehand where the limit is.

Gartner expected in June 2025 that [over 40% of agentic AI projects will be canceled by the end of 2027](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027), because of costs, unclear value or weak control of risks. That's a forecast, and not a count. But all three reasons can be seen in steps 3 to 6, before any code is written.

## 7. Choose the design last

Only now ask *how*: a rule, one prompt, RAG, a workflow, an agent, or more. [Workflow, agent or agentic AI?](../08-agentic-ai/29-workflow-agent-or-agentic-ai.md) helps you choose. If someone begins with "we need an agent for...", go back to step 2.

## A good first use case

- happens often, and is a little boring
- has past cases with known results
- is easy to check, and easy to undo
- stays inside the company at first
- has one owner, who wants it
- shows a result in weeks

The most impressive idea is rarely a good first one. Trust grows from a small thing that works.

## One page to fill in

```text
Name and owner:
When ..., who ... has to ..., with ...
Today:            times a month, minutes each, share of errors
Better would be:  (a number)
Worst mistake:    what happens, who notices, can it be undone?
Data:             where, may we use it, how many past cases?
Stop signs:       none / which
Value, doable, wanted:   _ x _ x _ =
Must reach:       _% usable     Test with: _ real cases, by (date)
We stop if:
```

## Key points

- Start with work that hurts. Write the sentence without the word AI.
- Stop signs come before points, and points are multiplied.
- The time for checking often decides whether anything is saved.
- Test with real cases, and choose the design last.

---

**Next:** [section 2. Machine learning](../02-machine-learning/README.md) · [Section overview](README.md) · [Home](../README.md)
