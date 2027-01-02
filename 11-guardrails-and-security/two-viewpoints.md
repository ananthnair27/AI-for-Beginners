# Guardrails and security: two viewpoints

> **In one line:** The developer knows what the feature should never do. The platform engineer makes it impossible for all features at once.

New to the idea? [The two viewpoints](../TWO-VIEWPOINTS.md) explains who does what, and why.

## Who builds what

| Concept | Software developer | Platform engineer |
| --- | --- | --- |
| **Prompt injection** | Marks untrusted text, separates reading from acting | Runs shared detection at the gateway, and limits where data can go |
| **Staying on topic** | Writes the scope, and tests refusals | Offers a topic checker as a service |
| **Input and output checks** | Chooses which checks matter here, and what the user sees | Runs the common ones for everyone: personal data, secrets, links |
| **Action rules** | Writes the limits for this feature | Enforces policy at the tool gateway, outside the agent |
| **Permissions** | Uses the *user's* rights | Issues short-lived keys, and can cancel them at once |
| **MCP safety** | Asks only for the tools needed | Approves servers, pins versions, and notices changed descriptions |
| **Red teaming** | Attacks their own feature | Runs scans on a schedule, and keeps the findings |
| **Cost of checks** | Sends each check only what it needs, and asks for one word | Labels guardrail calls, and shows their share of the bill |

## How it fits together

```mermaid
graph LR
    A["Request"] --> B["Platform: shared input checks"]
    B --> C["Developer: scope and prompt"]
    C --> D["Model"]
    D --> E["Developer: feature rules"]
    E --> F["Platform: policy at the tool gateway"]
    F --> G["Tool"]
    D --> H["Platform: shared output checks"]
    H --> I["Answer"]
```

## The same thing, from both sides

**The developer's half: a rule for this feature:**

```python
def before_tool(call, session):
    if session.read_untrusted and call.tool in {"send_email", "post_comment"}:
        return Ask("This session has read outside content. Send anyway?")
    if call.tool == "refund" and call.args["amount"] > 100:
        return Ask(f"Refund ${call.args['amount']}?")
    return Allow()
```

**The platform engineer's half: rules for every agent (invented format):**

```yaml
policy: agent-tools
default: deny
rules:
  - agent: refund-agent
    tools: [look_up_order, refund]
    conditions:
      refund.amount: {max: 500}        # a second limit, above the feature's own
      calls_per_minute: {max: 30}
  - agent: "*"
    tools: [send_email]
    conditions:
      recipient_domain: {in: [example.com]}
on_error: deny                         # fail closed
audit: always
```

*These are sketches with invented names, to show the split. They haven't been run.*

## Agree on this first

Which checks live where. A check in both places is fine. A check that each thought the other had is how accidents happen.

---

[Section overview](README.md) · [All viewpoints](../TWO-VIEWPOINTS.md) · [Home](../README.md)
