# Agentic AI: two viewpoints

> **In one line:** [The harness lesson](06-the-harness.md) compares the two views part by part. This page adds the other concepts of the section.

New to the idea? [The two viewpoints](../TWO-VIEWPOINTS.md) explains who does what, and why.

## Who builds what

| Concept | Software developer | Platform engineer |
| --- | --- | --- |
| **Agent loop** | Decides when to stop, and what to do on errors | Runs it in workers fed by a queue, and restarts them |
| **Tools and MCP** | Writes tools with clear names and errors | Runs an approved catalog of MCP servers, with versions and owners |
| **Memory** | Decides what's worth remembering | Runs the store: separate for each user, encrypted, with an expiry date |
| **Multi-agent** | Splits the work, and defines messages | Gives each agent an identity, and traces across all of them |
| **LangGraph checkpoints** | Designs the state, and makes steps repeatable | Runs the database that holds the checkpoints |
| **Server or client side** | Decides what runs on the device | Keeps keys on the server, and offers a safe way in |
| **Human approval** | Writes the message the person sees | Delivers it by chat or email, records the answer, and handles timeouts |
| **Sandbox** | Lists the packages and files needed | Starts a fresh one in seconds, closed to the network, then destroys it |
| **A2A** | Writes the card and handles questions in the middle of a task | Publishes approved agents in a registry, and checks who's calling |
| **Screens (A2UI, AG-UI)** | Builds the catalog of parts, and checks what comes back | Keeps long connections open through the balancer |
| **Load** | Keeps the start of the prompt stable, and steps repeatable | Scales by the age of waiting tasks, and limits calls to each tool |
| **Agent identity** | Asks for the smallest permission, for a short time | Runs the login service, and replaces tokens |
| **Deep agents** | Writes the plan's rules, the helpers' jobs, and what "finished" means | Provides the sandbox, storage for files, resuming, and one budget for all helpers |
| **Voice agents** | Keeps answers short, and handles interruptions | Measures the time to the first sound, and runs all parts in one region |
| **Long-term memory** | Decides which facts are kept, with key, date and source | Runs the store, filters by user in code, deletes on request |
| **Long chats** | Writes the summary prompt, and tests that limits survive | Watches the share of cached input, and labels the cost of summaries |
| **Skills** | Writes them, tests whether they load, and keeps them short | Keeps approved ones in one place, with versions and a review |
| **Coding agents** | Writes the project file, reads the plan and the diff | Provides sandbox, hooks for everyone, and safe rights in CI |
| **Tool calls** | Writes descriptions and helpful errors | Limits calls side by side, and watches errors by tool |
| **Agents by role** | Writes each role's job and criteria, and compares the team with a single agent | Limits rounds and budget for the whole team, and traces who did what |
| **Agent cards** | Writes skills that others can choose by, and keeps the card in step with the code | Signs cards in the pipeline, sets caching, and checks foreign cards before they enter the registry |
| **Workflow or agent** | Draws the steps, and chooses for each part who decides | Runs both: short jobs with fixed steps, and long loops with limits for steps, time and money |

## How it fits together

```mermaid
graph TD
    U["User"] --> API["Developer: API"]
    API --> Q["Platform: queue"]
    Q --> W["Developer's agent, in the platform's workers"]
    W --> GW["Platform: model gateway"]
    W --> TG["Platform: tool gateway"]
    W --> SB["Platform: sandbox"]
    W --> DB[("Checkpoints")]
    W -.-> TR["Platform: traces"]
    TG --> X["Company systems"]
```

## The same thing, from both sides

**The developer's half: a tool that is hard to misuse:**

```python
@tool
def refund(order_id: str, reason: str) -> str:
    """Refund one order of the current customer. Use only after look_up_order.
    Amounts over $100 are sent to a person for approval."""
    order = orders.get(order_id, owner=current_user())     # not any order
    if order.amount > 100:
        return ask_person("refund", order, reason)
    payments.refund(order.id, key=f"refund-{order.id}")    # safe to repeat
    return f"Refunded ${order.amount} for order {order.id}."
```

**The platform engineer's half: the agent can reach two places, and no others:**

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: refund-agent-egress
spec:
  podSelector:
    matchLabels: {app: refund-agent}
  policyTypes: [Egress]
  egress:
    - to:
        - podSelector:
            matchLabels: {app: ai-gateway}
        - podSelector:
            matchLabels: {app: tool-gateway}
    - to:                                  # name lookups
        - namespaceSelector: {}
          podSelector:
            matchLabels: {k8s-app: kube-dns}
      ports:
        - {protocol: UDP, port: 53}
        - {protocol: TCP, port: 53}
```

*These are sketches with invented names, to show the split. They haven't been run.*

## Agree on this first

What happens when a worker stops in the middle. The developer saves after each step, and the platform gives it time to do so.

---

[Section overview](README.md) · [All viewpoints](../TWO-VIEWPOINTS.md) · [Home](../README.md)
