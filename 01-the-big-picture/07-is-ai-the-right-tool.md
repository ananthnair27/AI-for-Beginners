# Is AI the right tool?

> **In one line:** AI pays off when the task is frequent, hard to write as rules, and forgiving of some mistakes, and when somebody will really use the result.

[How it all fits together](06-how-it-fits-together.md) asked *which kind* of AI. This lesson asks the question before that one: should you use it at all?

## An analogy: hiring for a job

Before you hire someone, you ask: is there enough work? Can I explain the job? What happens if they get it wrong? Who checks it? AI deserves the same four questions.

**Where the analogy breaks:** a person grows into a job and notices when something is odd. AI does what it does, all day long, at the same level, and raises no alarm.

## Seven questions

| | Question | A good sign | A warning sign |
| --- | --- | --- | --- |
| 1 | **What gets better?** | "Answers in 5 minutes, not 2 days" | "We need an AI strategy" |
| 2 | **How often does it happen?** | Hundreds of times a week | Twice a year |
| 3 | **Could a rule or a form do it?** | Tried, and it got too complicated | Nobody has tried |
| 4 | **Is there data, or are there examples?** | 500 past cases, with results | "We could start collecting" |
| 5 | **What does a mistake cost?** | Someone corrects it in seconds | Someone gets hurt, or loses money |
| 6 | **Can someone check it quickly?** | A glance is enough | Checking takes as long as doing it |
| 7 | **Who will use it, and do they want it?** | They asked for it | They heard about it in a memo |

Number 6 is the one people forget. If an expert needs 20 minutes to check a draft that they could write in 20 minutes, nothing is gained.

## Mistakes and checking, in one picture

```mermaid
quadrantChart
    title Where AI fits well
    x-axis "Mistakes are cheap" --> "Mistakes are expensive"
    y-axis "Hard to check" --> "Easy to check"
    quadrant-1 "AI drafts, a person approves"
    quadrant-2 "Start here"
    quadrant-3 "Fine for ideas"
    quadrant-4 "Stay away, for now"
    "Draft an email": [0.2, 0.85]
    "Sort support tickets": [0.25, 0.65]
    "Suggest names": [0.12, 0.3]
    "Write code with tests": [0.6, 0.8]
    "Read an X-ray": [0.85, 0.6]
    "Final legal advice": [0.88, 0.2]
```

*(The positions are judgment calls, to show how to think about it.)*

## Five requests, five answers

| Request | Answer |
| --- | --- |
| "Check whether a tax number is valid" | **No AI.** There's an exact rule |
| "Predict which machines will fail" | **Classic ML**, if past failures were recorded |
| "Answer staff questions about our 400 policies" | **Generative AI with [RAG](../06-using-llms/03-rag.md)**, with the source shown |
| "Decide who gets a loan" | **ML can support**, with strict rules, explanations and a person who decides |
| "Replace our customer service" | **Not as asked.** Start with the five most common questions, and measure |

## A calculation on a napkin

A team answers 2,000 emails a month. Each takes 6 minutes, at a cost of $40 an hour.

```text
Today:        2,000 × 6 minutes = 200 hours × $40 = $8,000 a month

With drafts:  60% of the drafts are usable, and take 2 minutes to check
              40% aren't, and take 1 minute to reject + 6 to write
  1,200 × 2 + 800 × 7 = 8,000 minutes = 133 hours      = $5,333
  Model, hosting, upkeep                                = $1,200
                                                 Total  = $6,533

Saved: about $1,470 a month
```

If building it costs $25,000, it pays for itself after about 17 months. Is that good? It depends. But look at which number matters most: at 80% usable drafts, the saving nearly doubles to $2,800, and it pays for itself in 9 months. At 40%, the saving is about $130, so it **never** does. So find out the share of usable drafts *first*, with 50 real emails and an afternoon.

## Start small, on purpose

1. **One afternoon.** Take 20 real cases. Paste them into an existing tool. Is the result even close?
2. **Two weeks.** A simple version, for three people who want it.
3. **Two months.** Measure against how it was done before.
4. **Then decide.** Stopping here is a good result. You've learned it cheaply.

Write down beforehand what result would make you stop. Afterward, everybody finds reasons to go on.

## Good reasons to say no

- An exact rule exists.
- Nobody will check the results, and mistakes do harm.
- The process itself is broken. AI makes a bad process faster.
- You aren't allowed to use the data.
- People want to talk to a person, and are right to.

No idea yet, or too many? [How to identify an AI use case](11-how-to-find-an-ai-use-case.md) shows where to look and which to try first.

## Key points

- Begin with what should get better, and not with the technology.
- Easy to check and cheap to get wrong is the best place to start.
- An afternoon with 20 real cases tells you more than a month of meetings.

---

**Next:** [A short history of AI](08-a-short-history.md) · [Section overview](README.md) · [Home](../README.md)
