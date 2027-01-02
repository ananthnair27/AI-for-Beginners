# What people mean by "harness"

> **In one line:** The harness is everything around the model that turns it into an agent: the loop, the tools, the memory, the rules and the records.

You'll hear it as a formula: **agent = model + harness**.

## An analogy: a horse and its harness

A horse is strong, and by itself it won't plow your field. The harness connects its strength to the work: straps, reins, a plow. The horse provides the power. The harness gives it direction and lets you stop it.

**Where the analogy breaks:** a harness only holds a horse back or steers it. An agent's harness also gives the model things it lacks, such as hands, a memory and a way to check its work.

## What's inside

```mermaid
graph TD
    subgraph H["The harness"]
        I["Instructions and context"]
        L["The loop"]
        T["Tools and permissions"]
        S["State and memory"]
        C["Checks and limits"]
        R["Records: traces, cost"]
    end
    M["Model: text in, text out"]
    I --> M
    M --> L
    L --> T
    T --> S
    S --> I
    C -.-> L
    L -.-> R
```

| Part | Job | Without it |
| --- | --- | --- |
| **Loop** | Calls the model, runs the tool, returns the result, and decides when to stop | The model answers once, and that's it |
| **Context builder** | Picks what the model sees: instructions, files, history | It forgets, or drowns in text |
| **Tools** | Files, search, code, APIs | It can only talk |
| **Sandbox** | A safe place for actions | A mistake hits the real world |
| **Permissions and approval** | Who may do what | A tricked model has free rein |
| **State** | Saved progress | A crash means starting over |
| **Checks** | Tests, schemas, reviewers | It believes its own mistakes |
| **Limits** | Steps, time, money | Endless loops |
| **Traces** | What happened | Guessing |

The model itself is the small box on the side. It reads text and writes text, and nothing else.

## One request, seen from inside

```mermaid
sequenceDiagram
    participant U as User
    participant H as Harness
    participant M as Model
    participant T as Tool, in a sandbox
    U->>H: Fix the failing test
    H->>H: Load rules, memory, relevant files
    H->>M: Context and tool list
    M->>H: Please run the tests
    H->>H: Allowed? Budget left?
    H->>T: Run
    T->>H: 1 failed, with 400 lines of output
    H->>H: Shorten, save state, record
    H->>M: The useful 20 lines
    M->>H: Please edit this file
    H->>T: Edit, then run the tests again
    T->>H: All passed
    H->>U: Done, and here is what changed
```

Count the lines that begin with the harness. That's where the engineering is.

## The word is used for four things

| Someone says | They mean |
| --- | --- |
| "**Agent harness**" | The code around the model, as on this page |
| "We use Claude Code / Codex / Deep Agents as our harness" | A **ready-made** one that you configure |
| "**Evaluation harness**" or "test harness" | Software that runs a model through tests and scores it. The older meaning |
| "**Harness engineering**" | The work of improving the code around the model, and not the model |

If you aren't sure, ask: "the thing that runs the agent, or the thing that tests it?"

(Harness is also the name of a software delivery company, which has nothing to do with this.)

## Its neighbors

| | Is | Example |
| --- | --- | --- |
| **Model** | The brain | GPT, Claude, Gemini, Qwen |
| **Framework** | Parts for *building* a harness | LangChain, LangGraph, Pydantic AI |
| **Harness** | The working thing around the model | Claude Code, Deep Agents, or your own |
| **Runtime, platform** | The place where harnesses *run* | Kubernetes, Bedrock AgentCore, Foundry Agent Service |
| **Prompt** | One part of the harness | The system prompt |

The borders are soft, and vendors stretch the words. The question "which part does this do for me?" always works.

## Why everybody talks about it now

Models have become good enough that the code around them often decides the result. LangChain reports that it moved its coding agent [from the top 30 to the top 5](https://www.langchain.com/blog/the-anatomy-of-an-agent-harness) of a public benchmark by changing only the harness. That's a company describing its own work, but the same effect shows up whenever one model gets different scores in different tools.

When an agent fails, look at the harness first:

| It did this | Fix in the harness |
| --- | --- |
| Forgot a rule | Put the rule where it's always loaded, or check it in code |
| Used the wrong tool | Fewer tools, clearer descriptions |
| Said "done" when it wasn't | Run the tests, and refuse to finish until they pass |
| Got lost after an hour | Save a plan, shorten the history, restart fresh from notes |
| Repeated the same error | Return an error message that says what to do |
| Did something dangerous | Take the permission away |

Each mistake can become a rule, a check or a tool. That's [harness engineering](https://www.oreilly.com/radar/agent-harness-engineering/) in practice. Remove things too: a crutch for last year's model may hold this year's back.

## Two people build it

The same harness looks different depending on your job.

| Part | Software developer | Platform engineer |
| --- | --- | --- |
| **Loop** | Writes or configures it: when to stop, what to do on an error | Runs it: queues, workers, restarts, long-running jobs |
| **Context** | Chooses what goes in, and writes the prompts | Keeps the search index, memory store and prompt store fast and available |
| **Tools** | Writes the function, its description and its tests | Offers a catalog of approved tools and MCP servers behind a gateway |
| **Sandbox** | Says what the code needs | Provides isolated, short-lived spaces with no open network |
| **Permissions** | Decides which action needs which right | Gives each agent an identity and short-lived keys |
| **State** | Decides what to save, and makes steps repeatable | Runs the database, backups and expiry |
| **Checks** | Writes the evals and validators | Runs them on each change, and blocks a bad release |
| **Limits** | Sets sensible limits for each task | Enforces limits for teams and the company |
| **Traces** | Adds useful names and details | Collects, stores, masks and displays them |

### The developer's side

```python
# The harness is the code around one line: model.decide(...)
def run(task, user):
    state = load_or_start(task)                         # resume after a crash
    while not state.done:
        check_limits(state, steps=25, dollars=2.00)     # raises when used up
        context = build_context(state, max_tokens=30_000)
        decision = model.decide(context, tools=TOOLS[task.kind])
        if decision.is_final:
            state.finish(verify(decision.answer, task)) # don't just believe it
        else:
            verdict, reason = gate(user, decision.tool, decision.args, state)
            result = act(decision, state) if verdict == "allow" else reason
            state.add(decision, shorten(result))
        save(state)                                     # after every step
    return state.answer
```

### The platform engineer's side

```yaml
# What the harness runs in. The developer's code never sees a provider key.
apiVersion: apps/v1
kind: Deployment
metadata:
  name: refund-agent
spec:
  replicas: 3
  selector:
    matchLabels: {app: refund-agent}
  template:
    metadata:
      labels: {app: refund-agent}
    spec:
      serviceAccountName: refund-agent          # its own identity
      terminationGracePeriodSeconds: 120        # time to finish a step and save
      containers:
        - name: agent
          image: registry.example/refund-agent:2027-01-15.2
          env:
            - {name: MODEL_BASE_URL, value: "http://ai-gateway/v1"}
            - {name: OTEL_EXPORTER_OTLP_ENDPOINT, value: "http://otel-collector:4317"}
          resources:
            requests: {cpu: 250m, memory: 512Mi}
            limits: {memory: 1Gi}
          securityContext:
            runAsNonRoot: true
            readOnlyRootFilesystem: true
```

*Both are sketches to show the split, and not complete programs.* Notice where they meet: the gateway address, the trace endpoint, the image version and the identity. Those four are the agreement between the two people.

Each section of this repository has a page like this. Start with [the two viewpoints](../TWO-VIEWPOINTS.md).

A harness made for very long tasks is often called a [deep agent](20-deep-agents.md).

## Build or take?

| Take a ready-made harness | Build your own |
| --- | --- |
| General work with files and code | A narrow job with fixed steps |
| You want results this week | You need control of each step |
| You can live with its choices | Strict rules, or an unusual environment |

Most teams start from a ready-made one or a [framework](07-agent-frameworks.md), and put their effort into tools, checks and context. Write the [small loop](01-the-agent-loop.md) yourself once anyway.

> **Changing quickly.** The word became popular in 2026, and its edges are still moving. *Checked January 2027.*

## Key points

- Agent = model + harness. The harness is everything that isn't the model.
- When an agent fails, repair the harness before you blame the model.
- Developers decide what the harness does. Platform engineers give it a safe place to run.

---

**Next:** [Agent frameworks](07-agent-frameworks.md) · [Section overview](README.md) · [Home](../README.md)
