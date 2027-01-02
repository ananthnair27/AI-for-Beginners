# Agents by role: router, planner, executor and the rest

> **In one line:** In a team of agents, each has one job: one sorts, one plans, one carries out, several do the work, one checks, and one decides what happens next.

[Types of agent](13-types-of-agent.md) sorts agents by what starts them and what they touch. Here we sort them by their **role in a team**.

## An analogy: a building site

The **receptionist** sends the caller to the right office. The **architect** draws the plan, and doesn't lay a brick. The **foreman** works through the plan in the right order. **Electrician and plumber** each do what they're good at. The **inspector** compares the result with the rules. And the **site manager** decides whether to go on, change the plan, or call the client.

**Where the analogy breaks:** on a building site, these are six people. In software, a role can be a prompt, a few lines of code, or a whole agent. Often code is the best choice.

## The roles at a glance

| Role | Question | Gets | Returns | Often best as |
| --- | --- | --- | --- | --- |
| **Router** | Who should handle this? | The request | One name from a list | A small model, or a rule |
| **Planner** | Which steps, in which order? | Goal, and who's available | A list of steps | A strong model |
| **Executor** | What's next? | The plan | Results of the steps | **Code** |
| **Worker** or specialist | How do I do *this* part? | One task | One result | A small agent with few tools |
| **Critic** or evaluator | Is it good enough? | Result and criteria | Passed, or what's missing | **Code** for facts, a model for style |
| **Supervisor** or orchestrator | What happens now? | Goal and results so far | The next order, or "done" | A strong model, with limits in code |

```mermaid
graph TD
    Q["Request"] --> R{"Router"}
    R -->|"simple"| F["Fixed answer, or one agent"]
    R -->|"sensitive"| H["Person"]
    R -->|"large"| S["Supervisor"]
    S -->|"goal"| P["Planner"]
    P -->|"steps"| E["Executor"]
    E --> W1["Worker: research"]
    E --> W2["Worker: research"]
    W1 --> W3["Worker: write"]
    W2 --> W3
    W3 --> C{"Critic"}
    C -->|"passed"| A["Answer"]
    C -->|"missing something"| S
    S -->|"no progress"| H
```

All of them work together in [examples/44_agent_roles.py](../examples/44_agent_roles.py). It runs without a key, and has a marked place for each real model.

## 1. Router

**One cheap decision from a fixed list.** It doesn't answer anything.

```text
Sort the message into exactly one group:
faq: opening hours, address, prices
team: comparisons, or questions that need several sources
person: refunds, complaints, anything about a contract
unclear: none of these fits, or two fit equally well
```

Have the list enforced as an `enum`, with [structured output](../06-using-llms/09-structured-output.md).

- **Always include "unclear".** Otherwise it guesses, and everything after that is wrong.
- **Rules first.** If the message comes from the "refund" button, you don't need a model.
- **Two subjects in one message?** Return a *list*, or ask back.
- **Measure** with a table: sent where, belonged where. The [confusion matrix](../02-machine-learning/04-evaluating-models.md) again.

There's also a router for *models*: easy questions to a small one, and hard ones to a large one.

**Use it** when requests differ clearly. **Leave it out** when one agent with five tools handles them all.

If specialists come and go, let the router read their [agent cards](28-agent-cards.md) instead of a list in the prompt.

## 2. Planner

**It writes steps as data, and does nothing itself.**

```python
[{"id": "s1", "worker": "research", "input": "train to Oslo", "needs": []},
 {"id": "s2", "worker": "research", "input": "plane to Oslo", "needs": []},
 {"id": "s3", "worker": "write",    "input": "compare",       "needs": ["s1", "s2"]}]
```

The field `needs` is the valuable part. It shows that s1 and s2 can run at the same time.

Tell the planner which workers exist, what they can do, and how many steps are allowed. Then **check the plan with code** before anything runs:

```python
assert s["worker"] in WORKERS          # planners like to invent colleagues
assert set(s["needs"]) <= seen         # nothing may wait for something later
assert len(steps) <= 8
```

A person can read the plan, too. It's the cheapest moment for a correction.

**Use it** when there are many steps, some of them independent, or when somebody has to approve. **Leave it out** when each step depends on what the last one *found*. Then an ordinary [agent loop](01-the-agent-loop.md) is better, because the plan would be outdated after step one.

## 3. Executor

**It carries out the plan, and doesn't think about it.** That's why it's usually code:

```python
while waiting:
    ready = [s for s in waiting if all(n in done for n in s["needs"])]
    ...run all of `ready` at the same time, and store the results
```

```text
together: s1 research, s2 research
together: s3 write
```

Its duties are the dull ones that matter: order, parallel work, time limits, trying again after a [temporary error](26-tool-calling-in-depth.md), and saving after each step. If something *unexpected* happens, it doesn't improvise, but reports back, and a new plan is made.

In some systems, "executor" means an agent that carries out *one* step with tools. That's what we call a worker here. Ask which is meant.

**Plan and execute** is the name for planner and executor together. A strong model plans *once*, and small ones do the rest.

## 4. Worker, or specialist

**One skill, few tools, and an empty desk.** It sees only its task, and not the whole conversation.

So the order has to be complete. Anthropic [found](https://www.anthropic.com/engineering/multi-agent-research-system) that vague orders led to double work and gaps. Four things belong in each:

```text
Goal:    price, travel time and CO2 for the train to Oslo, one way, in May
Return:  three numbers with units, and a source for each. Say "not found" if it's missing
Use:     the search tool. Prefer the railway's own site
Not:     no hotels, no recommendation. Somebody else does the plane
```

**Use one** when a part needs other tools or rights, or would fill the context. **Don't** invent a worker for each job title. "Marketing expert" and "senior marketing expert" are the same model with a different hat.

## 5. Critic, or evaluator

**It compares with fixed points, and says exactly what's missing.**

| Weak | Good |
| --- | --- |
| "Is this good?" | "Does it give price, time and CO2 for both?" |
| "7 out of 10" | "CO2 is missing for both" |
| The same model, in the same conversation | Code, or a fresh conversation with its own instructions |

What can be calculated or looked up is checked by **code**: tests, sources, sums, formats. In a [study](https://arxiv.org/pdf/2402.08115) with puzzles and planning tasks, GPT-4 as its own critic made results *worse* in three of four tasks, while a reliable outside checker improved all four. It was an older model, but the lesson remains: a critic without evidence is only a second opinion.

**Writer and critic in a loop** is called *evaluator and optimizer*. Limit it to two or three rounds. After that, texts get longer and not better. See also [LLM as a judge](../09-evaluation/03-llm-as-a-judge.md).

**Use it** when there are clear criteria and improving really helps. **Leave it out** if you can't write the criteria down.

## 6. Supervisor, or orchestrator

**It keeps the goal, hands out work, and decides after each round:** go on, change the plan, finish, or call a person.

The simplest way to build one is to make each worker a *tool*. With LangChain, for example:

```python
researcher = create_agent(small_model, [search],
    system_prompt="Find the facts you're asked for. Answer in three sentences, with sources.")

@tool
def research(task: str) -> str:
    """Find facts about one option. Say what you need, in which units, and what isn't part of the job."""
    return researcher.invoke({"messages": [("user", task)]})["messages"][-1].content

supervisor = create_agent(large_model, [research],
    system_prompt="Split the job, delegate, and combine. Don't research yourself.")
```

Without limits, a supervisor is the most expensive role. Early versions of Anthropic's system started 50 helpers for a simple question. So code watches over it:

```text
critic: missing comfort
critic: missing comfort
handed to a person: no progress on comfort
```

Twice the same gap means that the third round won't close it either.

| Supervisor | Planner |
| --- | --- |
| Decides *again* after each result | Decides once, in advance |
| Flexible, more calls | Cheaper, and easy to check |
| For work where you learn on the way | For work that you can foresee |

Many systems have both: the supervisor calls the planner when a new plan is needed. In small ones, a single agent plays both roles.

## More roles you'll hear about

| Role | Does |
| --- | --- |
| **Aggregator** or synthesizer | Makes one answer out of many results |
| **Guard** | Checks input and output for [harm and attacks](../11-guardrails-and-security/03-layers-of-guardrails.md) |
| **Memory keeper** | Decides what's [worth keeping](22-building-agent-memory.md) |
| **Citation agent** | Finds the source for each sentence |
| **User proxy** | Stands in for the user: asks, approves, or plays a customer in tests |
| **Retriever** | A worker that only searches. See [agentic RAG](../07-rag/09-agentic-rag-in-depth.md) |

## What a team costs

From the example, where a call to the large model costs ten points, and one to the small model costs one:

| Request | Calls | Points |
| --- | --- | --- |
| "What are your opening hours?" | 1 | 1 |
| "Compare train and plane", right at the second try | 11 | 29 |

That's the value of the *router*: most requests never see the team. And of 29 points, 20 went to two plans. If you want to save, start with the number of *rounds*, and not with the workers.

LangChain [compared](https://docs.langchain.com/oss/python/langchain/multi-agent) ways of organizing agents, on a question about three subjects: with helpers or a router, 5 calls and about 9,000 tokens. With handoffs from one agent to the next, over 7 calls and 14,000 tokens, because each one reads the whole conversation. For a *simple* request, the differences are small.

## Which roles do I need?

```mermaid
graph TD
    A["Start: one agent with good tools"] --> B{"What goes wrong in your tests?"}
    B -->|"very different kinds of requests"| C["Add a router"]
    B -->|"loses the thread in long tasks"| D["Add a plan"]
    B -->|"context fills up, or too many tools"| E["Add workers"]
    B -->|"mistakes that could be checked"| F["Add a critic, if possible as code"]
    B -->|"several workers, and the plan keeps changing"| G["Add a supervisor"]
    B -->|"nothing"| H["Leave it as it is"]
```

**Add a role to repair a failure that you've seen,** and never because it looks good in a drawing.

## Common mistakes

- **Six agents for a job with two steps.** The most common one.
- **A router without a way out.**
- **A planner that doesn't know its workers,** and plans with tools that don't exist.
- **A critic that always finds something.** "Passed" must be a possible answer.
- **Everyone sees everything.** Then you pay for the same conversation six times.
- **Limits in the prompt.** Rounds, steps and money are counted by code.

## Test each role by itself

| Role | Measure |
| --- | --- |
| **Router** | Share of right decisions, for each group |
| **Planner** | Valid plans, steps that weren't needed, steps that were forgotten |
| **Executor** | Ordinary software tests |
| **Worker** | Right results for a clear order |
| **Critic** | Mistakes found, and false alarms. Put in mistakes on purpose |
| **Supervisor** | Rounds per task, tasks finished, how often a person was called, and whether that was right |

And then the whole team against **one single agent** with the same tools. If the team doesn't win, keep the single agent.

## Key points

- Roles are jobs: sort, plan, carry out, do, check, decide. Not every job needs a model.
- Executor and limits are code. Critics need criteria, and if possible evidence.
- Begin with one agent, and add a role for each failure that you've really seen.

---

**Next:** [Agent cards in depth](28-agent-cards.md) · [Section overview](README.md) · [Home](../README.md)
