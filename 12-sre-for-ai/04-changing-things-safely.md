# Changing things safely

> **In one line:** In an AI system a sentence can be a release, so give prompts, models and data the same care as code.

## An analogy: changing a recipe in a chain of restaurants

You don't send a new recipe to 500 kitchens overnight. You cook it in the test kitchen, offer it in one restaurant, ask the guests, then ten restaurants, then all of them. And you keep the old recipe.

**Where the analogy breaks:** recipes stay as you wrote them. A model behind an API can change without telling you.

## What counts as a change?

| Part | Example | Easy to overlook? |
| --- | --- | --- |
| **Code** | | No |
| **Prompt** | One added sentence | Yes, "it's only text" |
| **Model** | A new version, or "latest" moving by itself | Yes |
| **Settings** | Temperature, thinking effort, top-k | Yes |
| **Tools** | A new description, another result format | Yes |
| **Index** | New documents, new chunk size, new embedding model | Yes |
| **Guardrails** | A stricter threshold | Yes |
| **Judge** | The model that scores quality | Very: the chart moves, and nothing changed for users |

Any of them can break the product. So treat each *combination* as one **release** with one number:

```yaml
release: 2027-01-15.2
code: 8f3c1e2
prompt: support-v41
model: provider/model-name-2026-11-20     # an exact version, never "latest"
settings: {temperature: 0.2, top_k: 6}
index: policies-2027-01-14
guardrails: v9
judge: judge-v5
```

Write this number into every trace. Then "what was different on Tuesday?" has an answer.

## The path

```mermaid
graph LR
    A["Change in Git, with review"] --> B["Fast tests"]
    B --> C["Evaluation gate"]
    C --> D["Shadow"]
    D --> E["Canary: 1 to 5%"]
    E --> F["Half, then everyone"]
    E -.->|"worse"| G["Roll back"]
    F -.->|"worse"| G
```

| Step | Asks | Time |
| --- | --- | --- |
| **Fast tests** | Does it run? Are formats and tools right? | Minutes |
| **Evaluation gate** | Is quality at least as good? Safety tests all passed? Cost and speed fine? | 10 to 60 minutes |
| **Shadow** | The new version answers real questions, and nobody sees the answers | Hours to days |
| **Canary** | A few real users | Hours to days |
| **Everyone** | Watch closely for a day | |

Not each change needs every step. A typo doesn't need three days. A new model does.

### The gate

Block the release automatically when:

- any **safety** test fails
- quality drops by more than chance would explain
- an important *group* gets worse, even if the average rises
- the cost or the P95 time rises more than agreed

Compare the new version with the old one **on the same questions**, and read the ones that changed. "12 better, 9 worse, 179 the same" tells you more than "up 1.5%".

## Rolling back

Rolling back must take **minutes, and no thinking**.

- Keep the old version *running*, and move traffic with a switch (**feature flag**).
- Keep prompts where they can be changed without releasing the code, and record who changed what.
- Keep the last index until the new one has proved itself.
- **Practice it.** Roll back once a month when nothing is wrong.

Some things can't be rolled back: a changed database, sent emails, memories the agent saved. Plan for these separately. For memories, record which release wrote them, so you can remove them.

**During an incident, roll back first and investigate later.**

## Moving to a new model

1. **Read** the notes: price, limits, settings that changed.
2. **Evaluate** with the old prompt. Then adapt the prompt, because the best prompt for one model is rarely the best for another.
3. **Check the quiet things:** output length (and therefore cost), refusals, tool use, format, languages.
4. **Run your [red team](../11-guardrails-and-security/07-red-teaming.md) tests.** A smarter model can also be better at understanding disguised attacks.
5. **Shadow, canary, everyone.**
6. **Keep the old one** as the fallback until it's switched off.

## When nobody changed anything

And yet the answers are worse. Check in this order:

1. Did the provider change the model, or move "latest"? Your **golden questions** will show it.
2. Did a [data pipeline](../03-data-engineering/12-watching-data-for-ai.md) fail or deliver something odd?
3. Did someone edit an important document?
4. Are users asking about something new, after a product launch or a news story?
5. Did the *judge* change?

## Key points

- Prompt, model, settings, tools and index together are one release, with one number.
- Let a gate, and not a mood, decide what goes out.
- Practice rolling back until it's boring.

---

**Next:** [Capacity and GPUs](05-capacity-and-gpus.md) · [Section overview](README.md) · [Home](../README.md)
