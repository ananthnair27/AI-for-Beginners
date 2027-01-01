# The agent loop

> **In one line:** An agent is an LLM in a loop that can use tools, sees what happens, and stops when the goal is met.

## An analogy: cooking without a recipe

You want to make soup with whatever is in the kitchen. You look in the fridge, find carrots, start chopping, taste, notice it needs salt, add some, and taste again. You didn't plan every step at the start. Each step depended on the last result.

That cycle has three parts: **think, act, observe**.

```mermaid
graph TD
    G["Goal"] --> M["Model decides the next step"]
    M -->|"use a tool"| C{"Allowed?"}
    C -->|Yes| T["Run the tool"]
    C -->|No| R["Report the refusal"]
    T --> O["Add the result to the history"]
    R --> O
    O --> L{"Step limit reached?"}
    L -->|No| M
    L -->|Yes| S["Stop and report"]
    M -->|"finished"| F["Final answer"]
```

**Where the analogy breaks:** tasting tells you the truth about the soup. An agent's observation can be wrong, incomplete, or even planted by an attacker.

## It's less code than you'd think

The heart of [`07_agent_loop.py`](../examples/07_agent_loop.py), slightly shortened:

```python
def run_agent(goal, model, approve):
    history = [{"role": "user", "content": goal}]
    for step in range(MAX_STEPS):
        decision = model(history)                 # think
        if "answer" in decision:
            return decision["answer"]
        result = run_tool(decision["tool"], decision["args"], approve)   # act
        history.append({"role": "assistant", "content": decision})
        history.append({"role": "tool", "content": result})              # observe
    return "Stopped: step limit reached."
```

Running it gives:

```text
[1] think:   I should check Tuesday first.
    act:     read_calendar({'day': 'Tuesday'})
    observe: ['10:00 Design review']
[2] think:   Tuesday is busy. Try Wednesday.
    act:     read_calendar({'day': 'Wednesday'})
    observe: free all day
[3] think:   Wednesday is free. Propose it.
    act:     send_email({'to': 'sam@example.com', 'body': 'Does Wednesday at 10:00 work?'})
    (approval requested for send_email: approved for this demo)
    observe: sent to sam@example.com
[4] think:   Everything is done.
answer: I proposed Wednesday at 10:00 to Sam.
```

The model in that script is a scripted stand-in, so you can run it with no API key. The loop around it is the real thing.

## The parts that keep it safe

The code around the model matters as much as the model. People call it the [**harness**](06-the-harness.md).

| Part | Why it's there |
| --- | --- |
| **Step limit** | A confused agent could loop forever and run up a bill |
| **Error handling** | A failed tool becomes an observation, so the model can try something else |
| **Approval gate** | A person confirms anything that can't be undone |
| **Full history** | The model can see what it has tried, and you can see why it did what it did |

## ReAct

This pattern of mixing reasoning with actions was described in the 2022 paper [ReAct](https://arxiv.org/abs/2210.03629). Before it, models mostly either reasoned without acting, or acted without explaining. Combining the two lets facts from the outside correct the reasoning along the way.

## When an agent is the right choice

**Good fit:** the steps can't be known in advance, progress can be checked, and mistakes can be undone. Coding is a great example, since tests show whether it worked and version control lets you go back.

**Poor fit:** the steps are always the same (write a [workflow](05-workflows-and-multi-agent.md)), one prompt would do, or a mistake would be serious and hard to spot.

## Small errors add up

If each step works 95% of the time, and nothing catches the failures:

| Steps | Chance that all succeed |
| --- | --- |
| 1 | 95% |
| 5 | 77% |
| 10 | 60% |
| 20 | 36% |

Keep tasks short, check results along the way, and let the agent recover from errors.

## Key points

- Think, act, observe, repeat, with a limit.
- The harness around the model is what makes an agent dependable.
- Use an agent only when the path can't be known in advance.

---

**Next:** [Tools and MCP](02-tools-and-mcp.md) · [Section overview](README.md) · [Home](../README.md)
