# Agent workflows as graphs

> **In one line:** A graph of steps makes an agent's path visible, and lets it pause, branch and resume, which is a great help for complicated work and a burden for simple work.

## Two graphs, often confused

| | **Agent graph** (this lesson) | **[Knowledge graph](../07-rag/07-knowledge-graphs.md)** |
| --- | --- | --- |
| **A dot is** | A step: a function, a model call, an agent | A thing: a person, a company, a part |
| **An arrow is** | "Then do this" | A fact: "is supplied by" |
| **It answers** | What happens next? | What's connected to what? |
| **Like** | A flowchart | A map |
| **Typical tools** | LangGraph, Google ADK, Microsoft Agent Framework | Neo4j, Neptune, GraphDB |

They're independent. An agent graph may have one step that asks a knowledge graph.

## An analogy: a board game

The squares are steps, and the lines say where you may go. Some squares say "roll the dice": there the *model* chooses, but only among the lines that exist. And you can stop, take a photo of the board, and go on tomorrow.

**Where the analogy breaks:** in a game, everyone moves one piece. Here several steps can run at the same time, and then somebody has to merge the results.

## The parts

| Part | What it is |
| --- | --- |
| **State** | The shared notebook that each step reads and changes |
| **Node** | A step. Ordinary code, a model call, or a whole agent |
| **Edge** | The next step. Fixed, or chosen by looking at the state |
| **Checkpoint** | The state, saved after each step |
| **Interrupt** | A stop, to wait for a person |

```mermaid
graph TD
    S(("Start")) --> C["Classify: model"]
    C -->|"question"| A["Answer: model"]
    C -->|"refund"| O["Check the order: code"]
    O --> P{"Ask a person"}
    P -->|"yes or no"| R["Refund: code"]
    P -.->|"no answer yet"| W["Pause, and save"]
    A --> E(("End"))
    R --> E
```

Notice how little of it is a model. The dangerous steps are plain code.

## By hand

[examples/30_agent_graph.py](../examples/30_agent_graph.py) builds this graph without any framework. The steps and arrows are two dictionaries, and the state is saved as text after each step:

```text
A refund, which has to wait for a person
  steps: classify > check_order > ask_person
  next: pause
  reply: None

The same refund, after the person said yes
  steps: classify > check_order > ask_person > ask_person > refund
  next: end
  reply: Refunded $250.
```

Look closely: `ask_person` ran twice. Frameworks do the same. After a pause, the step starts again from its beginning, so don't put a payment *before* the question in the same step.

## With LangGraph

The same idea with the best-known tool. This runs without a model, and prints `Refund $250?` and then `Refunded.`:

```python
from typing import TypedDict
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt

class State(TypedDict, total=False):
    message: str
    amount: int
    reply: str

def classify(state):                                   # a model would do this
    return "check_order" if "money back" in state["message"] else "answer"

def answer(state):      return {"reply": "See our website."}
def check_order(state): return {"amount": 250}

def refund(state):
    approved = interrupt(f"Refund ${state['amount']}?")     # stops here, and saves
    return {"reply": "Refunded." if approved else "Sorry, not possible."}

graph = StateGraph(State)
for step in (answer, check_order, refund):
    graph.add_node(step.__name__, step)
graph.add_conditional_edges(START, classify, ["check_order", "answer"])
graph.add_edge("check_order", "refund")
graph.add_edge("refund", END)
graph.add_edge("answer", END)
app = graph.compile(checkpointer=InMemorySaver())       # a database, in real life

run = {"configurable": {"thread_id": "customer-17"}}
print(app.invoke({"message": "I want my money back"}, run)["__interrupt__"][0].value)
print(app.invoke(Command(resume=True), run)["reply"])   # later, with the answer
```

[The LangGraph lesson](08-langchain-langgraph-langfuse.md) has more.

## The tools

| Tool | Style | Fits when |
| --- | --- | --- |
| **LangGraph** | State, nodes and edges, with checkpoints | You want the most used one, in Python or TypeScript |
| **[Google ADK](https://adk.dev/graphs/index.md)** | Graph workflows since 2.0. Nodes pass results on | You work on Google Cloud, or in Java, Go or Kotlin |
| **[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/)** | Workflows that connect agents and functions | You work with .NET or Azure |
| **[Pydantic Graph](https://pydantic.dev/docs/ai/graph/graph/)** | Steps with strict types | You like types, and already use Pydantic AI |
| **Temporal, DBOS and others** | Ordinary code that survives crashes | Work lasts for hours or days. See [durable execution](17-load-balancing-and-scaling-agents.md) |
| **n8n and similar** | Drawn with the mouse | Connecting services, without much code |

There's no single industry standard. LangGraph is the name you'll hear most in interviews.

## When is a graph right, and when is it overkill?

| Your case | Use |
| --- | --- |
| One model call | **A function** |
| Three steps in a row | **A function that calls three functions** |
| The model chooses tools until it's done | **[A simple loop](01-the-agent-loop.md)**, or a ready-made agent |
| Some branches, all done in a minute | **Ordinary `if` and `else`** |
| Waiting for a person, for hours | **A graph with checkpoints** |
| Branches, loops back, and several steps at once | **A graph** |
| Auditors want to see each possible path | **A graph** |
| The path can't be drawn in advance | **An agent loop**, perhaps inside one node |

The makers of these tools agree. Microsoft writes: ["If you can write a function to handle the task, do that instead of using an AI agent."](https://learn.microsoft.com/agent-framework/overview/) And Pydantic: ["If you're not confident a graph-based approach is a good idea, it might be unnecessary."](https://pydantic.dev/docs/ai/graph/graph/)

**A quick test:** draw it. If the drawing is a straight line, you don't need a graph. If it needs more than about 15 boxes, split it. If you can't draw it, let a model choose the steps.

## Common mistakes

- **Everything in the state.** Whole documents in the notebook make each save slow. Store them elsewhere, and keep the address.
- **No limit on loops.** "Improve until good" needs a number.
- **Two steps write the same field at once.** Say how to merge, or one of them is lost.
- **Changing the graph while old runs are paused.** They wake up in a step that no longer exists. Keep versions.
- **A model decides what a rule could.** "Is the amount over $100?" is an `if`.

## Key points

- An agent graph shows steps. A knowledge graph shows facts.
- Graphs earn their place with pauses, branches, loops and audits.
- Start with a function. Move to a graph when you miss something.

---

**Next:** [section 9. Evaluating AI systems](../09-evaluation/README.md) · [Section overview](README.md) · [Home](../README.md)
