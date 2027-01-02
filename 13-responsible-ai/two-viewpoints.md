# Responsible AI: two viewpoints

> **In one line:** Principles become real only when somebody builds them into the product and somebody else can prove it.

New to the idea? [The two viewpoints](../TWO-VIEWPOINTS.md) explains who does what, and why.

## Who builds what

| Concept | Software developer | Platform engineer |
| --- | --- | --- |
| **Fairness** | Measures results for each group | Offers the breakdown by group in every evaluation report |
| **Privacy** | Collects less, and masks before sending | Keeps data in its region, deletes on time, controls who can read traces |
| **Transparency** | Tells users it's AI, and shows sources | Records which model and version made each decision |
| **Human oversight** | Builds the approval and appeal screens | Keeps the record of who approved what |
| **Records for the rules** | Writes what it's for and what it isn't | Keeps an inventory of every AI system, with owner and risk level |
| **Off switch** | Makes the product useful without AI | Runs the switch, and tests it |
| **Privacy methods** | Leaves out or masks what isn't needed | Runs masking at the gateway, and keeps the privacy budget for statistics |
| **Inventory and risk level** | Fills in the record, and updates it with each change | Gives no key without a record, and checks it before release |
| **Governing agents** | States what the agent must never do | Enforces limits, end dates, and a stop that has been tested |

## How it fits together

```mermaid
graph LR
    A["Developer: purpose, limits, test results"] --> B["Inventory of AI systems"]
    C["Platform: versions, logs, approvals"] --> B
    B --> D["Review by risk level"]
    D -->|"fine"| E["Live"]
    D -->|"not yet"| A
    E -->|"changes, complaints"| D
```

## Agree on this first

What gets recorded from the first day. Proof can't be collected afterward.

---

[Section overview](README.md) · [All viewpoints](../TWO-VIEWPOINTS.md) · [Home](../README.md)
