"""A small team of agents: router, planner, executor, workers, critic and supervisor.

Each role is a small function with one job. Short rules stand in for the models, so it
runs without a key. To use real models, replace the marked functions, and keep the rest:
the limits, the checks and the order belong in code.

Run: python examples/44_agent_roles.py
"""
from concurrent.futures import ThreadPoolExecutor
from threading import Lock

FACTS = {"train": {"euros": 89, "hours": 6, "kg_co2": 4}, "plane": {"euros": 120, "hours": 4, "kg_co2": 130}}
PRICE = {"small": 1, "large": 10}                # invented: what one call costs, in points


class Budget:
    def __init__(self, points):
        self.left, self.log, self.lock = points, [], Lock()

    def call(self, role, model):
        with self.lock:                          # workers run at the same time
            if self.left < PRICE[model]:
                raise RuntimeError("the budget is used up")
            self.left -= PRICE[model]
            self.log.append(role)


# --- router: one cheap decision from a fixed list
def router(question, budget):
    budget.call("router", "small")               # a model goes here
    text = question.lower()
    if "refund" in text:
        return "person"
    if "compare" in text:
        return "team"
    return "faq" if "opening hours" in text else "unclear"


# --- planner: writes steps as data, and carries out nothing
def planner(goal, budget, problem=None):
    budget.call("planner", "large")              # a model goes here
    fields = ["euros", "hours"] + (["kg_co2"] if problem else [])
    steps = [{"id": f"s{i}", "worker": "research", "input": (way, fields), "needs": []}
             for i, way in enumerate(FACTS, 1)]
    return steps + [{"id": "s3", "worker": "write", "input": goal, "needs": ["s1", "s2"]}]


def check_plan(steps):
    """Code, and not a model: do the workers exist, and can the order work at all?"""
    seen = set()
    for s in steps:
        assert s["worker"] in WORKERS, f"no worker called {s['worker']}"
        assert set(s["needs"]) <= seen, f"{s['id']} needs something that comes later"
        seen.add(s["id"])
    assert len(steps) <= 8, "too many steps"


# --- workers: each has one skill, and sees only its own task
def research(task, _, budget):
    budget.call("worker: research", "small")     # a model with a search tool goes here
    way, fields = task
    return {way: {f: FACTS[way][f] for f in fields}}


def write(goal, found, budget):
    budget.call("worker: write", "small")        # a model goes here
    return "; ".join(f"{way}: " + ", ".join(f"{v} {k}" for k, v in facts.items())
                     for part in found for way, facts in part.items())


WORKERS = {"research": research, "write": write}


# --- executor: carries out the plan, side by side where possible
def executor(steps, budget):
    done, waiting = {}, list(steps)
    while waiting:
        ready = [s for s in waiting if all(n in done for n in s["needs"])]
        with ThreadPoolExecutor() as pool:
            results = list(pool.map(
                lambda s: WORKERS[s["worker"]](s["input"], [done[n] for n in s["needs"]], budget), ready))
        print("   together:", ", ".join(f"{s['id']} {s['worker']}" for s in ready))
        done.update({s["id"]: r for s, r in zip(ready, results)})
        waiting = [s for s in waiting if s["id"] not in done]
    return done[steps[-1]["id"]]


# --- critic: compares with fixed points, and says what's missing
def critic(text, must_have, budget):
    budget.call("critic", "small")               # facts by code, and style by a model
    return [point for point in must_have if point not in text]


# --- supervisor: decides after each round what happens next
def supervisor(goal, must_have, budget, rounds=3):
    problem = None
    for n in range(1, rounds + 1):
        steps = planner(goal, budget, problem)
        check_plan(steps)
        print(f"  round {n}: {len(steps)} steps")
        text = executor(steps, budget)
        missing = critic(text, must_have, budget)
        print("   critic:", "missing " + ", ".join(missing) if missing else "all points are there")
        if not missing:
            return text
        if missing == problem:
            return "handed to a person: no progress on " + ", ".join(missing)
        problem = missing
    return "handed to a person: too many rounds"


def answer(question, must_have=(), points=60):
    budget = Budget(points)
    print(f"\n> {question}")
    way = router(question, budget)
    print("  router:", way)
    try:
        text = {"faq": lambda: "We're open from 9 to 5.",
                "person": lambda: "handed to a person",
                "unclear": lambda: "Could you tell me a little more?",
                "team": lambda: supervisor(question, must_have, budget)}[way]()
    except RuntimeError as e:
        text = f"stopped: {e}"
    print(f"  {text}\n  {len(budget.log)} calls, {points - budget.left} points")


if __name__ == "__main__":
    answer("What are your opening hours?")
    answer("It's about that thing")
    answer("Compare train and plane to Oslo", ["euros", "hours", "kg_co2"])
    answer("Compare train and plane to Oslo", ["euros", "comfort"])
    answer("Compare train and plane to Oslo", ["euros", "hours", "kg_co2"], points=20)
