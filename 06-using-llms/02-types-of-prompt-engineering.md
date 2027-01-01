# Types of prompt engineering

> **In one line:** There are many named prompting techniques, but they come down to five moves: show, think, split, check, and ground.

The [last lesson](01-prompting.md) covered how to write one clear prompt. This one is the toolbox for when one clear prompt isn't enough.

## An analogy: managing a talented new hire

You can help them in five ways. *Show* them a good example. Give them time to *think*. *Split* a big job into smaller ones. Have the work *checked*. Hand them the *documents* they need. Every technique below is one of these.

**Where the analogy breaks:** a new hire remembers last week's feedback. A model starts fresh every time, so whatever you want it to know has to be in the prompt.

## The map

| Move | Technique | In plain words | Good for |
| --- | --- | --- | --- |
| **Show** | Zero-shot | Only the instruction | Simple, common tasks |
| | One-shot, few-shot | One or several examples | Formats and judgment calls |
| | Role prompting | "You are a patient math tutor" | Tone and focus |
| **Think** | Chain of thought | Work through the steps first | Logic and math, on models that don't reason by themselves |
| | Step-back | Ask for the general principle first, then the case | Physics, law, policy questions |
| | Tree of thoughts | Explore several paths and drop the weak ones | Puzzles and planning |
| **Split** | Prompt chaining | The output of one prompt feeds the next | Long documents, multi-stage writing |
| | Least-to-most | Solve the easy sub-questions first | Problems that build up |
| **Check** | Self-consistency | Ask several times, take the most common answer | Questions with one right answer |
| | Reflection | Draft, criticize, improve | Writing and code |
| **Ground** | RAG | Put the relevant documents in the prompt | Facts |
| | ReAct | Alternate thinking and using tools | [Agents](../08-agentic-ai/01-the-agent-loop.md) |

Researchers have cataloged [58 text prompting techniques](https://arxiv.org/abs/2406.06608). You don't need them all. Most are combinations of these.

## The ones worth practicing

### Prompt chaining

Instead of "read this contract and write me a friendly risk summary", use three prompts:

```mermaid
graph LR
    A["1. List every clause about money or deadlines"] --> B["2. Rate the risk of each one"]
    B --> C["3. Write a friendly one-page summary"]
```

Each prompt is simpler, and you can look at the result between steps. When the summary is wrong, you can see which step caused it. The price is more calls and more waiting.

### Self-consistency

Ask the same question five times and take the majority answer. If a model is right 70% of the time and its mistakes are independent, a majority of five is right about 84% of the time. In practice the mistakes are often *not* independent, because the model misunderstands the same thing every time, so expect less. It also costs five times as much.

### Step-back

Before: "Can I return these opened headphones after 20 days?"

Step back first: "What are the general rules in this return policy? Now apply them to opened headphones after 20 days."

### Reflection

```text
Here is your draft. Check it against this list:
1. Is every number in the source?
2. Is it under 150 words?
3. Does it avoid promising a date?
Name each problem, then write a corrected version.
```

A concrete checklist works far better than "please improve this". A model checking its own work tends to be lenient, so for anything important use code, another model, or a person.

### Meta-prompting

Ask the model to help with the prompt itself: "Here is my prompt and three answers I didn't like. What is unclear in it?" Models are good at spotting vague instructions.

**Automatic prompt optimization** goes further. You supply test cases and a way to score answers, and software tries many versions of the prompt and keeps the best. [DSPy](https://github.com/stanfordnlp/dspy) is a well-known tool. It is only as good as your [test set](../09-evaluation/01-building-an-evaluation.md).

## The layers of a real prompt

In an application, the model doesn't see one prompt. It sees a stack:

| Layer | Who writes it | Example |
| --- | --- | --- |
| **System prompt** | The developer | "You support customers of an airline. Never quote refund amounts." |
| **Tool descriptions** | The developer | "`find_booking`: look up a booking by its code" |
| **Examples** | The developer | Three model conversations |
| **Retrieved context** | The application | The current baggage policy |
| **History** | The conversation | Earlier messages |
| **User prompt** | The user | "My bag didn't arrive" |

Managing this whole stack is [context engineering](../08-agentic-ai/03-memory-and-context.md).

## Ordinary models and reasoning models

A **reasoning model** already thinks before it answers, so some older tricks do little or get in the way.

| | Ordinary model | Reasoning model |
| --- | --- | --- |
| Chain of thought | Ask for it | Usually unnecessary. Turn the effort setting up or down instead |
| Instructions | Spell out the steps | State the goal, the limits and what "done" means |
| Examples | Often helpful | Try without, and add a few if the output misses something |
| SHOUTED RULES | Once common | Calm wording with a reason works better |

> **Changing quickly.** Model makers give different advice, and they don't all agree about examples. This [comparison of their guides](https://www.digitalapplied.com/blog/prompting-mistakes-vendor-guides-2026) is a useful summary. Read the guide for the exact model you use. *Checked January 2027.*

## Which one should I try?

```mermaid
graph TD
    A["Clear prompt, tested on 10 to 20 inputs"] --> B{"What goes wrong?"}
    B -->|"Wrong format or style"| C["Few-shot examples, or an enforced schema"]
    B -->|"Wrong facts"| D["Ground it with RAG"]
    B -->|"Poor logic"| E["More reasoning effort, or chain of thought"]
    B -->|"Loses track of a big job"| F["Prompt chaining"]
    B -->|"Right only sometimes"| G["A check, or self-consistency"]
```

## Treat prompts like code

- Keep them in version control, and not scattered through the program.
- Run the tests before changing one.
- Write down which model each was tested with. A prompt tuned for one model can do worse on the next.
- Delete old instructions. Prompts collect rules for problems that no longer exist.

## Common mix-ups

- **Prompt engineering and prompt injection.** The first is your craft. The second is [an attack](../11-guardrails-and-security/01-why-ai-needs-guardrails.md).
- **A prompt is not a lock.** "Never reveal this" is a request to the model. Real limits belong in code.

## Key points

- Show, think, split, check, ground. Pick the one that matches the failure.
- Reasoning models need goals more than step-by-step instructions.
- Keep prompts in version control and test every change.

---

**Next:** [Retrieval-augmented generation (RAG)](03-rag.md) · [Section overview](README.md) · [Home](../README.md)
