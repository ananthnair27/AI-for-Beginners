# Prompting

> **In one line:** A prompt is a briefing, and a model, like a new colleague, does better work with a clear one.

## An analogy: a taxi

"Take me somewhere nice" might work, if you're lucky. "Take me to the Italian restaurant on Mill Road, avoid the highway, I need to be there by seven" works nearly every time. The driver didn't get better. The instruction did.

## Before and after

**Vague**

```text
Write about our new app.
```

**Clear**

```text
Write a 100-word announcement of our new budgeting app for existing customers.

Context: The app is free, launches on 3 March, and shows spending by category.
Tone: friendly and plain, no exclamation marks.
Format: one headline, then two short paragraphs.
Do not promise features that are not listed above.
```

## What to include

| Part | Question it answers |
| --- | --- |
| **Task** | What exactly should it do? |
| **Context** | What does it need to know? |
| **Audience and purpose** | Who is it for, and why? |
| **Format** | How long, and in what shape? |
| **Limits** | What should it avoid, and what should it do when unsure? |
| **Examples** | What does good look like? |

You won't need all six every time. A test: would a capable person who has never met you understand what you want?

## Techniques worth knowing

### Zero-shot, one-shot and few-shot

The "shot" is the number of examples you give. With none, you're relying on the instruction. A few examples often help when the format or the judgment is hard to describe:

```text
Classify each message as BUG, QUESTION or PRAISE.

"The export button does nothing" → BUG
"Can I use this offline?" → QUESTION
"This saved me hours!" → PRAISE
"It crashes when I rotate my phone" →
```

Choose varied examples. If they all look alike, the model copies the likeness too.

### Chain of thought

Ask the model to work through the steps before answering. For a puzzle with several parts, this leaves room to get the middle right first, like showing your working in math.

Reasoning models do this on their own, so "think step by step" adds little for them. For those, state the goal and the constraints clearly and let them plan. Also be aware that the written reasoning isn't always a faithful account of how the model reached its answer.

### Roles and system prompts

A **system prompt** sets standing instructions for a whole conversation: the role, the tone, the rules. It is where an application's developer describes how the assistant should behave. The **user prompt** is the individual request.

A role such as "you are a patient math tutor" mostly changes style and focus. It doesn't add knowledge the model lacks.

### Separate instructions from material

Mark where pasted material begins and ends, so the model doesn't mistake it for instructions:

```text
Summarize the article between the tags in three bullet points.

<article>
...
</article>
```

### Ask for structured output

If a program will read the answer, ask for a fixed format such as JSON. Many APIs can enforce a schema, which is more dependable than asking politely. Check the values anyway, because valid JSON can still contain wrong facts.

## Improving a prompt

Treat it like an experiment:

1. Collect 10 to 20 realistic inputs, including awkward ones.
2. Run the prompt on all of them.
3. Look at what failed, and change **one** thing.
4. Run them all again, since a fix for one case can break another.

```mermaid
graph LR
    A["Prompt"] --> B["Run on 10 to 20 inputs"]
    B --> C["Read the failures"]
    C --> D["Change one thing"]
    D --> B
    C -->|"good enough"| E["Save the prompt and the inputs"]
```

## From prompts to context engineering

As applications grow, the wording matters less than *what you put in the context window*: which documents, how much history, which tools, which examples. This is called **context engineering**, and it becomes central once you build [agents](../08-agentic-ai/03-memory-and-context.md).

## Key points

- Be specific about the task, context, format and limits.
- Examples often teach better than descriptions.
- Test prompts on a set of inputs, not on one lucky case.

---

**Next:** [Types of prompt engineering](02-types-of-prompt-engineering.md) · [Section overview](README.md) · [Home](../README.md)
