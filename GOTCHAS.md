# Gotchas

> **In one line:** The mistakes that are easy to make and hard to see, for every section, each with the sign you'd notice and a way out.

Errors with a red message are the friendly ones. This page is about the other kind: everything runs, the numbers look fine, and it's wrong.

## Seven families

There are 291 short gotchas in the pages below. Nearly all of them belong to one of seven families. Learn the families, and you'll recognize new ones that nobody has written down.

```mermaid
graph LR
    G["It runs, and it's wrong"] --> A["1. It saw the answer"]
    G --> B["2. It was luck"]
    G --> C["3. The average hides it"]
    G --> D["4. Small things multiply"]
    G --> E["5. Two places, two ways"]
    G --> F["6. Text was trusted"]
    G --> H["7. Nobody tried it"]
```

| Family | Examples | The question that finds it |
| --- | --- | --- |
| **1. It saw the answer** | Leaks in the data, test questions in the prompt | Would I know this at that moment? |
| **2. It was luck** | Best of 20 prompts, stopping a test when it looks good | Does it still hold on cases that nobody looked at? |
| **3. The average hides it** | 99.5% accuracy, average of percentiles, one group treated badly | What does it look like for the worst part? |
| **4. Small things multiply** | Steps of an agent, retries of retries, rows after a join, filters in a row | What happens after 10 of them? |
| **5. Two places, two ways** | Training and product, question and passages, two definitions of revenue | Is it the same code? |
| **6. Text was trusted** | Hidden instructions, a model's own report, rules in a prompt | Who could have written this, and what can it cause? |
| **7. Nobody tried it** | Backups, replacement models, the off switch | When did we last do it for real? |

## The ten numbers to remember

All from [`50_gotchas.py`](examples/50_gotchas.py), which you can run and change. The data is made up, and the effect is real.

| What | It looks like | In truth | Section |
| --- | --- | --- | --- |
| A "model" that always says "no fraud" | 99.5% right | Finds 0% | [2](02-machine-learning/gotchas.md) |
| Columns chosen before the split, on random labels | 93% right | 52%, a coin flip | [2](02-machine-learning/gotchas.md) |
| An A/B test of two identical versions, looked at 20 times | A winner | False in 24% of tests | [9](09-evaluation/gotchas.md) |
| Best of 20 equal prompts, on 50 questions | 90% right | 80% | [6](06-using-llms/gotchas.md) |
| Average of two servers' 95th percentiles | 3.2 seconds | 5.7 seconds | [10](10-production/gotchas.md) |
| Three layers that each try 3 times | "3 tries" | 27 calls | [10](10-production/gotchas.md) |
| An agent with 20 steps, each 95% reliable | 95% | 36% | [8](08-agentic-ai/gotchas.md) |
| A filter that's right 99% of the time, 1 attack in 1,000 | Nearly perfect | 91% of its alarms are false | [11](11-guardrails-and-security/gotchas.md) |
| A training loop that forgets to clear old gradients | It runs | It never settles | [4](04-deep-learning/gotchas.md) |
| A table without names | Anonymous | 84% of people stand alone | [13](13-responsible-ai/gotchas.md) |

## By section

| Section | The one that costs the most |
| --- | --- |
| [1. The big picture](01-the-big-picture/gotchas.md) | A demo isn't a product |
| [2. Machine learning](02-machine-learning/gotchas.md) | Peeking: the test rows helped to choose |
| [3. Data engineering](03-data-engineering/gotchas.md) | A pipeline that's green, and delivers wrong data |
| [4. Deep learning](04-deep-learning/gotchas.md) | Bugs that only make the network a bit worse |
| [5. Generative AI and LLMs](05-generative-ai-and-llms/gotchas.md) | Sure and wrong sound the same |
| [6. Using LLMs](06-using-llms/gotchas.md) | The best of many tries was lucky |
| [7. RAG in depth](07-rag/gotchas.md) | Another embedding model for questions than for passages |
| [8. Agentic AI](08-agentic-ai/gotchas.md) | Small errors multiply with each step |
| [9. Evaluating AI systems](09-evaluation/gotchas.md) | Looking at a test until it wins |
| [10. Running AI for real](10-production/gotchas.md) | Retries of retries |
| [11. Guardrails and security](11-guardrails-and-security/gotchas.md) | A filter that's 99% right, and mostly raises false alarms |
| [12. SRE for AI](12-sre-for-ai/gotchas.md) | A backup that was never restored |
| [13. Responsible AI](13-responsible-ai/gotchas.md) | "We removed the names" |
| [14. MLOps and the AI platform](14-mlops-and-the-ai-platform/gotchas.md) | The same input, calculated twice in two ways |
| [15. Interviews at big tech level](15-big-tech-interviews/gotchas.md) | Answering before asking |

Two lessons go deeper into one subject: [Gotchas in embeddings and RAG](07-rag/13-embedding-and-rag-gotchas.md), measured with real models, and the [traps of business numbers](03-data-engineering/14-semantic-layer.md#gotchas).

## How to use this

- **Before a release:** each page ends with a short list to check.
- **When something is odd:** read the middle column, "What you notice".
- **Before an interview:** pick three per section, and tell each as a short story. What did you see, what was it, what do you do now? Interviewers believe people who know how things break.

---

[Two viewpoints](TWO-VIEWPOINTS.md) · [Interview prep](INTERVIEW-PREP.md) · [Glossary](GLOSSARY.md) · [Home](README.md)
