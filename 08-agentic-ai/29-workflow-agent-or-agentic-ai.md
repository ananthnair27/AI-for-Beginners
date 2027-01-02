# Workflow, agent or agentic AI?

> **In one line:** If you can draw the steps, build a workflow. If the next step depends on what was just found, use an agent. If a whole process with several parts must reach a goal, build an agentic system around both.

First be sure that the task is worth it: [How to identify an AI use case](../01-the-big-picture/11-how-to-find-an-ai-use-case.md).

## An analogy: train, taxi, travel agency

- A **workflow** is a train. The rails are fixed. It's cheap and on time, and it goes only where there are rails.
- An **agent** is a taxi driver. You name the destination. They choose the streets, and turn around when a road is closed. It costs more, and each trip is different.
- **Agentic AI** is a travel agency that looks after your whole trip. It books trains where trains run, calls taxis for the rest, watches for delays, and phones you before it spends a lot.

**Where the analogy breaks:** a taxi driver knows when they're lost. An agent may drive confidently to the wrong town, so you have to check where it arrived.

## The words

| | Simple workflow | AI agent | Agentic AI |
| --- | --- | --- | --- |
| **Who decides the next step?** | Your code | The model | Both: code sets the frame, agents decide inside it |
| **What you give it** | An input | A goal and tools | A goal for a whole process, with rules, checks and people |
| **The path** | The same each time | Different each time | Fixed in parts, free in parts |
| **Models inside** | None, one or several | One, in a loop | One or more agents, usually with workflows beside them |
| **Memory** | Little | For the task | Shared, for days or weeks |
| **Testing** | Each step alone | The result, over many runs | Each part, *and* the handoffs |
| **Example** | Read invoice, check total, file it | Find out why this invoice doesn't match | Look after all invoices, from arrival to payment |

A workflow with an LLM in it is still a workflow, as long as the code decides what comes next. Anthropic draws [the same line](https://www.anthropic.com/research/building-effective-agents). For "agentic AI" there's no agreed definition, and some people use it for anything with an agent. We use it for [the whole way of working](../01-the-big-picture/09-from-software-to-agent-teams.md), which isn't the same as multi-agent. So say which one you mean.

## Six questions, in this order

```mermaid
graph TD
    A{"1. Exact rule?"} -->|Yes| B["Ordinary code"]
    A -->|No| C{"2. One answer, nothing to do?"}
    C -->|Yes| D["One prompt, or RAG"]
    C -->|No| E{"3. Can you draw the steps?"}
    E -->|Yes| F["Workflow"]
    E -->|No| G{"4. Can a mistake be noticed and undone?"}
    G -->|No| H["Workflow, and a person decides the hard part"]
    G -->|Yes| I{"5. Is it one task?"}
    I -->|Yes| J["One agent"]
    I -->|"No, a whole process"| K["6. Agentic system: workflow outside, agents inside"]
```

The third question has a simple test. **Ask an expert to draw the steps for ten real cases.** If the ten drawings look alike, it's a workflow. If each looks different, and they say "it depends on what I find", it's work for an agent. If eight look alike and two don't, build both.

## When each one fits

**A workflow**, when
- the steps are known, even if there are many, and even if some need an LLM
- it must be the same each time, and somebody will ask you to prove it
- there's a lot of it, and it should be quick and cheap

**An agent**, when
- nobody can say beforehand how many steps it takes
- the rules have so many exceptions that nobody can maintain them
- the information is free text, and has to be interpreted on the way
- a wrong step is noticed, by a test, a check or a person, and can be undone

**An agentic system**, when
- the goal covers a whole process, and not one task
- parts of it are fixed and others are open
- it runs for days, waits for events, and calls people when needed
- somebody owns it, with limits, logs, tests and an off switch

**Several agents** are a separate choice, inside any of these. Good reasons are parts that are independent, separate rights, or a context that overflows. Anthropic wrote that teams of agents [typically use 3 to 10 times as many tokens](https://www.claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them) as one agent for the same task. So first get the best out of one, as [OpenAI's guide](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/) also advises.

## When it's overkill

| Design | Overkill when | Use instead |
| --- | --- | --- |
| **Workflow with an LLM** | A rule or a form would do it | Code |
| **Agent** | It takes the same four steps every time | Write these four steps as a workflow |
| **Agent** | You check every step anyway | One prompt, and you do the steps |
| **Agentic system** | It has one task, a few times a day | One agent, or a workflow |
| **Team of agents** | The roles are only different prompts, and they wait for each other | One agent with a good prompt |

The second row is easy to check. Look at the traces of your agent from last week. If most runs take the same path, you can turn that path into a workflow, and keep the agent for the rest.

## One task, three ways

**"A customer wants their money back."**

| | How it runs | Good at | Breaks when |
| --- | --- | --- | --- |
| **Workflow** | Read the order, check 30 days, check the amount, pay or refuse | 9 of 10 cases | "You sent two parcels, one was a gift, and I've moved" |
| **Agent** | Has tools for orders, parcels and policies, and looks until it understands | The tangled case | It's used for all of them: slower, and sometimes wrong on easy ones |
| **Agentic system** | The workflow takes the easy cases. An agent examines the rest, and proposes. Code checks the amount. Above $200, a person approves. Each week, the causes are counted and reported | The whole process, from first message to fewer refunds | Nobody owns it, and cases get lost between the parts |

```mermaid
graph LR
    A["Request"] --> B{"Known kind?"}
    B -->|Yes| C["Workflow: fixed steps"]
    B -->|No| D["Agent: examines, proposes"]
    C --> E{"Checks in code"}
    D --> E
    E -->|"small and allowed"| F["Pay"]
    E -->|"large or unclear"| G["A person decides"]
    G --> F
```

Notice that the payment itself is **never** decided by the model. Microsoft counts [payments and other actions that are hard to undo](https://learn.microsoft.com/en-nz/azure/cloud-adoption-framework/ai-agents/business-strategy-plan) among the signs of a weak task for an agent.

## What the choice costs

[`53_workflow_or_agent.py`](../examples/53_workflow_or_agent.py) sends the same 10,000 requests through five designs. 6,000 are routine, 3,000 are known cases, and 1,000 are tangled. All prices are invented, and each step of a model is right 99% of the time:

```text
Dollars a month                    model   people  mistakes    total
People only                            0   60,000         0   60,000
Workflow, rest to people             151    6,000     3,128    9,279
One agent for everything             848        0     7,614    8,462
Team of agents for everything      4,242        0     7,614   11,856
Workflow, agent for tangled          364        0     4,562    4,926
```

- **The mix wins.** Fixed steps for the known work, and an agent only where the path is open.
- **The model is the small part.** Mistakes cost more than tokens here. Fewer decisions mean fewer mistakes.
- **The team got no bonus for quality** in this calculation. In real life it must *earn* its price: measure whether it's right more often.

And the agent is worth it only if it's reliable enough:

```text
  99% a step, 90% of requests right: agent  1,647, people 6,000
  97% a step, 74% of requests right: agent  4,152, people 6,000
  95% a step, 60% of requests right: agent  6,232, people 6,000
```

At 95% a step, people are cheaper. So measure this with your own cases before you decide.

## Ten cases

Cover the right column, and decide first.

| Task | Choice |
| --- | --- |
| Calculate overtime pay | **Code.** An exact rule |
| Translate product texts, check terms, publish | **Workflow.** The steps are fixed |
| Answer questions about the staff handbook | **RAG.** Nothing to do, only to answer |
| Sort incoming mail to seven teams | **Workflow**, with a model that labels |
| Find out why a server is slow | **Agent**, with tools that can only read |
| Fix a failing test in a codebase | **Agent.** The test shows whether it worked |
| Compare 30 suppliers on public facts | **Several agents.** 30 independent parts |
| Onboard a new employee over three weeks | **Agentic system.** Mostly a workflow, with an agent for questions and exceptions |
| Transfer money to new suppliers | **Workflow**, and a person approves |
| Plan and run a marketing campaign | **Agentic system**, with approval before anything is published |

## Moving up, and moving down

Start at the lowest level that could work, and move up only with a reason you've *measured*: "the workflow passes on 30% of the cases, and these are their kinds". Moving down is just as good. When a path repeats, make it code.

> **Changing quickly.** Models get better at long tasks, so what needed a workflow last year may suit an agent now. The questions stay the same, the answers move. Repeat your test with new models. *Sources checked January 2027.*

## Key points

- Ask who decides the next step: your code, or the model.
- Let an expert draw ten cases. Same drawing: workflow. Different drawings: agent.
- Agentic AI is the whole process, and its skeleton is usually a workflow.
- The best design is often a mix, and the risky action stays in code or with a person.

---

**Next:** [section 9. Evaluating AI systems](../09-evaluation/README.md) · [Section overview](README.md) · [Home](../README.md)
