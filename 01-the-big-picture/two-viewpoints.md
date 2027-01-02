# The big picture: two viewpoints

> **In one line:** Before anything is built, both people help decide whether AI is the right answer, and how much of it.

New to the idea? [The two viewpoints](../TWO-VIEWPOINTS.md) explains who does what, and why.

## Who builds what

| Concept | Software developer | Platform engineer |
| --- | --- | --- |
| **Should we use AI?** | Builds the simplest version first, and compares it with a rule or a search | Says what already exists to build on, and what a new service would cost to run |
| **Finding use cases** | Watches the work, describes the task, and tests 20 to 50 real cases | Knows which data may be used, and offers the approved tool for the test |
| **Classic ML** | Trains a model on tables, and calls it from the app | Runs the training jobs and the model registry |
| **Generative AI** | Writes prompts, and handles wrong or odd answers in the app | Offers one approved way to reach models, with keys, limits and logs |
| **Agentic AI** | Writes tools, the loop and approval steps | Provides identity, sandboxes, queues and an off switch |
| **Trying ideas** | Makes a throwaway prototype in a few days | Offers a safe playground with fake data and a small budget |
| **The AI stack** | Works mostly in layers 6 to 9: gateway, context, agents, product | Works mostly in layers 3, 4 and 6: platform, serving, gateway |

## How it fits together

```mermaid
graph LR
    A["Idea"] --> B["Developer: prototype"]
    B --> C{"Useful?"}
    C -->|No| D["Stop, cheaply"]
    C -->|Yes| E["Platform: a supported path to production"]
    E --> F["Both: run it, measure it"]
```

## Agree on this first

Who owns the service after launch. Ideas are easy to start, and hard to look after.

---

[Section overview](README.md) · [All viewpoints](../TWO-VIEWPOINTS.md) · [Home](../README.md)
