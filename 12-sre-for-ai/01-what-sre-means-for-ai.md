# What SRE means for AI

> **In one line:** SRE treats running a system as an engineering problem, and AI adds a new question to it: not only "is it up?" but "is it right?"

## An analogy: a restaurant

A restaurant can be open, quick and friendly, and still serve food that makes people ill. Checking that the door is open isn't enough. Someone has to taste the food.

Ordinary monitoring checks the door. SRE for AI also tastes the food.

**Where the analogy breaks:** a chef can taste every dish. You'll check a sample, mostly with an imperfect taster.

## SRE in one minute

Google started SRE in the early 2000s by asking software engineers to run its services. Its main ideas:

| Idea | In plain words |
| --- | --- |
| **100% is the wrong target** | It costs a fortune, and users can't tell 99.99% from 100% |
| **Service level objectives** | Choose a number, and manage to it |
| **Error budgets** | The allowed failures are there to be *spent* on moving fast |
| **Less toil** | Repetitive manual work gets automated |
| **Blameless reviews** | Fix the system, and not the person |
| **Gradual change** | Most outages come from changes, so make them small and reversible |

### Its relatives

| Name | Cares most about |
| --- | --- |
| **DevOps** | Builders and operators working as one team |
| **SRE** | Reliability, with numbers |
| **Platform engineering** | Good shared tools for other teams |
| **MLOps** | Getting models trained, released and watched |
| **LLMOps, AgentOps** | The same for prompts, LLMs and agents |

They overlap a lot. Ask what a team *does*, and not what it's called.

## What's different with AI

| | Ordinary service | AI service |
| --- | --- | --- |
| **Failure looks like** | An error | A polite, wrong answer |
| **Same input, same output?** | Yes | Not always |
| **Time per request** | Milliseconds, fairly even | One second to several minutes |
| **Cost per request** | Tiny | Large, and very uneven |
| **Changes without a release?** | Rarely | Yes: provider, data and users all change |
| **Test** | Pass or fail | A score, with a margin |
| **Scarce thing** | Usually nothing | GPUs and token limits |
| **Worst case** | It's down | It's up, and doing harm |

## What to watch

Classic SRE has four **golden signals**. AI needs four more.

| Signal | For an AI service |
| --- | --- |
| **Latency** | Time to first token, total time, time per task |
| **Traffic** | Requests *and* tokens |
| **Errors** | Failures, timeouts, limits hit, broken formats |
| **Saturation** | GPU memory, queue length, share of the provider's limit used |
| **Quality** | Share of sampled answers that pass |
| **Cost** | Money per request, and per successful task |
| **Safety** | Blocks, declined approvals, attacks noticed |
| **Freshness** | Age of the index and the features |

Quality is the hard one, so combine several weak signals:

- an [LLM judge](../09-evaluation/03-llm-as-a-judge.md) on a sample
- checks in code: does the cited source exist? Is the format right?
- what users do: rephrase, give up, ask for a person, copy the answer
- a few **golden questions** with known answers, asked every ten minutes. These are called **synthetic checks** or canaries, and they notice trouble even at 4 a.m. with no traffic

```mermaid
graph LR
    subgraph NEW["New for AI"]
        Q["Quality"]
        C["Cost"]
        S["Safety"]
        F["Freshness"]
    end
    subgraph OLD["Classic golden signals"]
        L["Latency"]
        T["Traffic"]
        E["Errors"]
        SA["Saturation"]
    end
```

## Who does what

| Problem | First to act |
| --- | --- |
| Slow, down, out of capacity | SRE or platform |
| Answers got worse | The AI engineers, with the SRE leading the incident |
| Wrong or old facts | The data team |
| Harmful output or an attack | Security, and the product owner |

Agree on this beforehand. At 3 a.m., "the model is being weird" belongs to everybody and therefore to nobody.

## AI that helps SREs

It works the other way around too. Agents can summarize alerts, search logs, suggest causes and draft reviews. Google [describes](https://sre.google/resources/practices-and-processes/ai-engineering-reliable-operations/) how it lets them go further step by step: levels from fully manual to fully independent, each one earned with measured accuracy, and always with least privilege, dry runs, and a red button for people to stop them.

The sensible order is: **read**, then **suggest**, then **act with approval**, then **act alone** on small, reversible things. That's [human in, on and out of the loop](../08-agentic-ai/10-human-in-the-loop.md), applied to operations.

One warning: don't let your recovery depend on the thing that's broken. If the AI provider is down, an AI assistant that runs on it can't help you fix that.

## Key points

- An AI service can be up, fast and wrong, so measure quality all the time.
- Things change even when you release nothing.
- Decide who owns which kind of failure before it happens.

---

**Next:** [SLOs and error budgets](02-slos-and-error-budgets.md) · [Section overview](README.md) · [Home](../README.md)
