# The two viewpoints

> **In one line:** A software developer builds *what the AI feature does*, and a platform engineer builds *the place where every AI feature can run safely*.

Each section of this repository has a page that shows its ideas from both sides. This page explains the two jobs, and follows one feature through both.

## An analogy: a theater

The **software developer** puts on the play: the story, the actors, the lines. The **platform engineer** runs the building: the stage, the lights, the fire exits, the ticket office. The audience sees only the play. But one bad fuse ends the evening, and ten different plays share the same stage.

**Where the analogy breaks:** in a theater, the jobs stay apart. In software, the same person often does both, particularly in a small team. Even then it helps to know which hat you're wearing.

## Side by side

| | Software developer (AI engineer) | Platform engineer |
| --- | --- | --- |
| **Works for** | The people who use the product | The developers inside the company |
| **Asks** | Is the answer good? | Can every team do this safely, without asking me? |
| **Builds** | Prompts, tools, the agent loop, tests, screens | Gateways, clusters, pipelines, identity, tracing, templates |
| **Proud when** | Users come back | Nobody notices the platform |
| **Worries about** | Wrong answers | One team's mistake hurting the others |
| **Typical tools** | Python or TypeScript, an agent framework, Ragas | Kubernetes, Terraform, Argo CD, Prometheus, an AI gateway |
| **Changes things** | Many times a day | Carefully, because everyone depends on it |

**Where do the others fit?** A *data engineer* does both for data. An *SRE* concentrates on reliability, close to the platform side. An *ML engineer* stands between the two, with models.

## The picture

```mermaid
graph LR
    subgraph P["Platform engineer: shared by all teams"]
        GW["AI gateway: models, keys, limits"]
        TG["Tool gateway: approved tools, policy"]
        RT["Runtime: Kubernetes, queues, sandboxes"]
        OB["Tracing, cost, alerts"]
        CI["Pipelines: tests, evaluation gate, release"]
        ID["Identity and secrets"]
    end
    subgraph D["Software developer: one feature"]
        UI["Screen and API"]
        AG["Agent: prompt, tools, loop"]
        EV["Test cases"]
    end
    UI --> AG
    AG --> GW
    AG --> TG
    AG --> RT
    AG -.-> OB
    EV --> CI
    ID --> TG
```

## One feature, both sides

**The wish:** "Customers should be able to get a refund by chatting."

| Step | Software developer | Platform engineer |
| --- | --- | --- |
| **1. Decide** | Writes what it may and may not do. Limit: $100 | Checks the risk level, the data and the region |
| **2. Prototype** | Builds the loop and two tools with fake orders | Gives a playground with a $20 budget |
| **3. Data** | Chooses the policy documents, tests the search | Keeps the index fresh, and filters by reader |
| **4. Safety** | Codes the $100 rule, writes the approval message | Gives the agent its own identity, allows it just two tools |
| **5. Test** | 60 cases, including tricks and refusals | Runs them on each change, and blocks failures |
| **6. Release** | Watches the first answers, reads traces | Sends 2% of the traffic to it, with one-click rollback |
| **7. Run** | Adds each failure to the tests | SLOs, alerts, cost for the team, on-call duty |
| **8. Improve** | Better prompt, smaller model | Turns what this team needed into a template for the next |

Step 8 is what makes a platform. The second team should start at step 3.

## The golden path

A **golden path** is the easy, supported way to do a common thing. For AI, a good one gives a developer all this from one command:

```mermaid
graph TD
    A["New project from a template"] --> B["Working agent with one tool"]
    B --> C["Gateway access and a budget"]
    C --> D["Traces from the first call"]
    D --> E["An evaluation gate with 10 sample cases"]
    E --> F["A canary release and a rollback"]
```

Make it the easiest way, and not the only one. If people avoid the path, treat that as feedback, and not as disobedience.

## Who is responsible?

| | Developer | Platform |
| --- | --- | --- |
| The answer is wrong | **Leads** | Helps with traces |
| The gateway is down | Shows a planned message | **Leads** |
| The bill explodes | Finds the loop | **Enforces the cap**, and raises the alarm |
| Private data leaks | Fixes the feature | Cuts access, and helps to find out what was exposed |
| A model is being switched off | Tests the next one | **Warns early**, and offers the next one |

Write your own version of this table in the first week.

## Two traps

- **Everyone builds their own.** Ten teams have ten gateways, ten ways of logging, and ten keys in ten places.
- **The platform does everything.** Developers wait three weeks for a ticket, and then use a private credit card.

The cure for both is **self-service with limits built in**. Developers help themselves, and the platform makes the safe way the quick way.

## The pages

| Section | |
| --- | --- |
| 1. The big picture | [Two viewpoints](01-the-big-picture/two-viewpoints.md) |
| 2. Machine learning | [Two viewpoints](02-machine-learning/two-viewpoints.md) |
| 3. Data engineering | [Two viewpoints](03-data-engineering/two-viewpoints.md) |
| 4. Deep learning | [Two viewpoints](04-deep-learning/two-viewpoints.md) |
| 5. Generative AI and LLMs | [Two viewpoints](05-generative-ai-and-llms/two-viewpoints.md) |
| 6. Using LLMs | [Two viewpoints](06-using-llms/two-viewpoints.md) |
| 7. RAG in depth | [Two viewpoints](07-rag/two-viewpoints.md) |
| 8. Agentic AI | [Two viewpoints](08-agentic-ai/two-viewpoints.md) |
| 9. Evaluating AI systems | [Two viewpoints](09-evaluation/two-viewpoints.md) |
| 10. Running AI for real | [Two viewpoints](10-production/two-viewpoints.md) |
| 11. Guardrails and security | [Two viewpoints](11-guardrails-and-security/two-viewpoints.md) |
| 12. SRE for AI | [Two viewpoints](12-sre-for-ai/two-viewpoints.md) |
| 13. Responsible AI | [Two viewpoints](13-responsible-ai/two-viewpoints.md) |
| 14. MLOps and the AI platform | [Two viewpoints](14-mlops-and-the-ai-platform/two-viewpoints.md) |

Also read [what people mean by "harness"](08-agentic-ai/06-the-harness.md), where the two viewpoints meet most closely.

## Key points

- Developers own the answer. Platform engineers own the place where it's made.
- They meet at a few agreements: model names, trace labels, tool rules, release steps.
- A good platform makes the safe way the easy way.

---

[Interview prep](INTERVIEW-PREP.md) · [Glossary](GLOSSARY.md) · [Home](README.md)
