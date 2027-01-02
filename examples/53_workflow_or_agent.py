"""The same 10,000 customer requests, handled by five designs. Which one is cheapest in the end?

Three kinds of work: routine questions, known cases with fixed steps, and tangled ones
where each step depends on what the last one found. All figures are invented, to show how
to compare. People's time is part of the price, and so is repairing mistakes.

Run: python examples/53_workflow_or_agent.py
"""

KINDS = {"routine": 6000, "known": 3000, "tangled": 1000}  # requests a month
PRICE_IN, PRICE_OUT = 3 / 1e6, 15 / 1e6  # dollars for a token
PERSON = 6.00   # a person handles one request
MISTAKE = 15.00  # finding and repairing a wrong action
START, NEW, WRITTEN = 2500, 800, 200  # tokens: instructions and tools, added by each step, written by each step
STEP_OK = 0.99  # how often one decision of the model is right


def tokens_cost(steps, loop):
    """In a loop, each call reads everything again that came before. In a workflow, each gets only its part."""
    read = sum(START + NEW * s for s in range(steps)) if loop else steps * (600 + NEW)
    return read * PRICE_IN + steps * WRITTEN * PRICE_OUT


# design -> kind -> (model decisions, loop?, how many times the tokens of one agent) or "person"
WORKFLOW = {"routine": (2, False, 1), "known": (3, False, 1)}
AGENT = {"routine": (4, True, 1), "known": (6, True, 1), "tangled": (10, True, 1)}
DESIGNS = {
    "People only": {},
    "Workflow, rest to people": WORKFLOW,
    "One agent for everything": AGENT,
    "Team of agents for everything": {k: (s, l, 5) for k, (s, l, _) in AGENT.items()},
    "Workflow, agent for tangled": {**WORKFLOW, "tangled": AGENT["tangled"]},
}


def month(design, step_ok=STEP_OK, kinds=KINDS):
    model = people = repairs = 0.0
    for kind, count in kinds.items():
        if kind not in design:
            people += count * PERSON
            continue
        steps, loop, times = design[kind]
        model += count * tokens_cost(steps, loop) * times
        repairs += count * (1 - step_ok ** steps) * MISTAKE
    return model, people, repairs


if __name__ == "__main__":
    print(f"{'Dollars a month':<32}{'model':>8}{'people':>9}{'mistakes':>10}{'total':>9}")
    for name, design in DESIGNS.items():
        parts = month(design)
        print(f"{name:<32}{parts[0]:>8,.0f}{parts[1]:>9,.0f}{parts[2]:>10,.0f}{sum(parts):>9,.0f}")

    print("\nIs the agent worth it for the tangled ones? It depends on how often a step is right")
    only = {"tangled": KINDS["tangled"]}
    for ok in (0.99, 0.97, 0.95, 0.93):
        agent = sum(month({"tangled": AGENT["tangled"]}, ok, only))
        print(f"  {ok:.0%} a step, {ok ** 10:.0%} of requests right: agent {agent:>6,.0f}, people {only['tangled'] * PERSON:,.0f}")

    total = {n: sum(month(d)) for n, d in DESIGNS.items()}
    assert min(total, key=total.get) == "Workflow, agent for tangled"
