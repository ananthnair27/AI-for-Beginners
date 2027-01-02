# Generative AI and LLMs: two viewpoints

> **In one line:** Few teams train an LLM. Most must still understand how it behaves, in order to build on it and to run it.

New to the idea? [The two viewpoints](../TWO-VIEWPOINTS.md) explains who does what, and why.

## Who builds what

| Concept | Software developer | Platform engineer |
| --- | --- | --- |
| **Tokens** | Counts them before sending, and cuts sensibly | Measures them for each team, and turns them into money |
| **Embeddings** | Chooses the model, and tests it on real questions | Serves it, and never mixes two versions in one index |
| **Context window** | Decides what gets in when not everything fits | Knows that long contexts eat GPU memory, and plans for it |
| **Temperature** | Sets it low for facts, higher for ideas | Records the setting with each request, so that a result can be explained |
| **Streaming** | Shows words as they arrive, and handles a break in the middle | Allows long connections through every proxy on the way |
| **Model versions** | Tests on the next version early | Pins versions, and keeps the list of end dates |
| **Speech** | Writes text that sounds right when spoken | Streams sound both ways, in a region near the user |
| **Training with rewards** | Writes the grader, and tries to cheat it | Runs many sandboxes for attempts, beside the GPUs |

## How it fits together

```mermaid
sequenceDiagram
    participant A as Developer's app
    participant G as Platform's gateway
    participant M as Model
    A->>G: Prompt, and a limit on tokens
    G->>G: Who is it? Within the limit?
    G->>M: Same prompt, company key
    M-->>G: Words, one after another
    G-->>A: Words, one after another
    G->>G: Record tokens, cost, time
```

## Agree on this first

One way to call models for everyone, so nobody has private keys in their code.

---

[Section overview](README.md) · [All viewpoints](../TWO-VIEWPOINTS.md) · [Home](../README.md)
