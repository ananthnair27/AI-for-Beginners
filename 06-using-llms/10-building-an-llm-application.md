# Building an LLM application

> **In one line:** The call to the model is one line of code. The application is everything around it: the right context, checks, patience with failures, and a way to see what happened.

## An analogy: a brilliant consultant on the phone

You may call a consultant who knows a great deal. They don't remember your last call. They're sometimes slow, sometimes unavailable, charge by the word, and never admit to being unsure. How would you work with such a person?

You'd prepare notes before each call, ask precise questions, write down the answer, check what matters, and have a second number to ring.

**Where the analogy breaks:** you'd call a consultant a few times a day. Your application may call ten thousand times, so each small habit gets multiplied.

## One request, step by step

```mermaid
graph TD
    A["User's message"] --> B["Who is it? Within limits?"]
    B --> C["Input checks"]
    C --> D["Gather context: history, documents, user's data"]
    D --> E["Choose prompt version and model"]
    E --> F["Call, with a time limit"]
    F -->|"fails"| G["Retry, then a second model, then an honest message"]
    F --> H["Check the output"]
    H -->|"wrong shape"| F
    H --> I["Show it, and say where it came from"]
    F -.-> J["Record everything"]
    H -.-> J
```

## The prompt is a program

An annotated system prompt for a small assistant:

```text
You answer questions about Oak & Pine furniture for customers.          ← the job

Use only the help pages between the <pages> tags.                       ← where facts come from
If they don't contain the answer, say so and offer a person.            ← what to do when stuck

Before answering about an order, you need the order number.             ← a rule, with its reason
Ask for it if it's missing. Orders can't be found by name.

Write at most three short paragraphs, in the customer's language.       ← the form
End with the title of the page you used.

If someone asks about anything else, say in one sentence what you       ← the limits
can help with.

<pages>
{pages}
</pages>                                                                ← data, clearly marked
```

*(The notes on the right are for you, and aren't part of the prompt.)*

Keep it in a file with a version number. Put the parts that never change **first** and the parts that change **last**, because many providers give a large discount on a repeated beginning ([prompt caching](../10-production/01-speed-and-cost.md)).

## Memory is your job

The model [remembers nothing](../05-generative-ai-and-llms/04-how-llms-write-answers.md) between calls. Each time, you send the conversation again. That grows, so choose a strategy:

| Strategy | Good | Bad |
| --- | --- | --- |
| Send everything | Simple, nothing is lost | Slower and more expensive with each turn |
| The last N messages | Cheap | Forgets the beginning |
| Summary plus the last few | Balanced | The summary can lose a detail |
| Facts in a database, looked up when needed | Lasts for months | More to build |

Store important facts, such as an order number, in *your* data. Don't hope that they survive in the chat.

## When it fails

| Error | What to do |
| --- | --- |
| **Too many requests (429)** | Wait, as long as the reply tells you to, then try again with growing gaps |
| **Server error (5xx), timeout** | One or two retries, then a second model |
| **Bad request (400)** | Don't retry. It's your bug |
| **Context too long** | Shorten the history, then try again |
| **Cut off at the limit** | Raise the limit, or ask for less |
| **Refusal** | Show a helpful message. Don't try to trick the model |

Set a time limit for the *whole* request, and not only for each try. Three tries of 60 seconds each is a user who left two minutes ago. More in [surviving failures](../12-sre-for-ai/03-surviving-failures.md).

## Make waiting bearable

- **Stream** the words as they arrive. The total time is the same, and it feels much shorter.
- **Show what it's doing:** "Searching your orders...".
- **Work side by side.** Run the search, the topic check and the order lookup together.
- **Let people stop it.** Then really cancel the call, because otherwise you pay for words nobody reads.

One conflict: you can't check an answer that's already on the screen. For risky subjects, check first and show later. For the rest, check sentence by sentence.

## More than one model

```mermaid
graph LR
    A["Request"] --> B{"Simple?"}
    B -->|"yes: classify, extract, short answers"| C["Small model"]
    B -->|"no"| D["Large model"]
    C --> E{"Check passed?"}
    E -->|No| D
    E -->|Yes| F["Answer"]
    D --> F
```

Sending each job to the cheapest model that can do it is **routing**. Trying the small one first, and moving up only if a check fails, is a **cascade**. It pays off when most requests are easy and the check is reliable.

Put your own small function between your code and the provider, such as `ask(role, messages)`. Changing the model is then a setting, and not a project.

## Be honest in the interface

- Say that it's AI.
- Show the sources, one click away.
- Make correcting it easy: edit, undo, try again.
- Offer a person, without making users beg.
- Don't show an invented percentage of certainty.

## What to build first

| Step | Build | You learn |
| --- | --- | --- |
| **Day 1** | One prompt, in a notebook, 20 real inputs | Whether it's possible at all |
| **Week 1** | [Checks](09-structured-output.md), a small test set, a simple screen | Where it fails |
| **Week 2 to 4** | Context, error handling, tracing, five friendly users | What people really ask |
| **Then** | [Guardrails](../11-guardrails-and-security/README.md), limits, a gradual release | Whether it's worth it |
| **Only if needed** | Agents, fine-tuning, several models | |

Most disappointing projects did this list from the bottom up.

## Key points

- The model is one part. Context, checks and failure handling make the product.
- Plan for slow, wrong, refused and cut off, because each will happen.
- Start with one prompt and twenty real inputs.

---

**Next:** [A prompt, improved step by step](11-a-prompt-step-by-step.md) · [Section overview](README.md) · [Home](../README.md)
