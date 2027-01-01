# Evaluating AI systems: two viewpoints

> **In one line:** The developer knows what "good" means. The platform engineer makes sure nobody can forget to check it.

New to the idea? [The two viewpoints](../TWO-VIEWPOINTS.md) explains who does what, and why.

## Who builds what

| Concept | Software developer | Platform engineer |
| --- | --- | --- |
| **Test sets** | Collects cases, and adds each failure | Stores them with versions and access rights |
| **Graders** | Writes checks and judge prompts | Runs judges cheaply: batch prices, saved answers, limits |
| **Offline evaluation** | Reads the failures | Runs it on each change, and blocks a bad release |
| **Online evaluation** | Chooses what to sample | Samples live traffic, masks private data, draws the charts |
| **Agent tests** | Describes the goal and the allowed actions | Provides a fresh copy of the world for each run |
| **Judge health** | Compares the judge with people | Warns when the judge's version changes |

## How it fits together

```mermaid
graph TD
    A["Developer changes a prompt"] --> B["Platform: runs the tests"]
    B --> C{"Gate"}
    C -->|"safety fails, or quality drops"| D["Blocked, with the failing cases"]
    C -->|"good"| E["Canary"]
    D --> A
    E --> F["Live sample scored"]
    F -->|"new failures"| G["Test set grows"]
```

## The same thing, from both sides

**The developer's half: the gate's rule:**

```python
def gate(new, old):
    if new.safety_failures:
        return "block: " + ", ".join(new.safety_failures)
    if new.pass_rate < old.pass_rate - 0.03:
        return f"block: {old.pass_rate:.0%} to {new.pass_rate:.0%}"
    if new.cost_per_success > old.cost_per_success * 1.25:
        return "block: over 25% more expensive"
    return "pass"
```

**The platform engineer's half: it runs on each pull request:**

```yaml
name: evaluation
on:
  pull_request:
    paths: ["prompts/**", "agent/**", "evals/**"]
jobs:
  evaluate:
    runs-on: ubuntu-latest
    timeout-minutes: 45
    steps:
      - uses: actions/checkout@v4
      - run: pip install -r requirements.txt
      - run: python -m evals.run --suite release --compare-with main
        env:
          MODEL_BASE_URL: ${{ vars.AI_GATEWAY_URL }}
          MODEL_API_KEY: ${{ secrets.EVAL_GATEWAY_KEY }}   # small budget of its own
```

*These are sketches with invented names, to show the split. They haven't been run.*

## Agree on this first

The gate's numbers, decided before the first argument about them.

---

[Section overview](README.md) · [All viewpoints](../TWO-VIEWPOINTS.md) · [Home](../README.md)
