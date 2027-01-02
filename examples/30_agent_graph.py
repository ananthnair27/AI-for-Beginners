"""An agent workflow as a graph, with a saved state, in about 30 lines.

Frameworks such as LangGraph do this with many more features. Here you can see
the idea: steps are functions, arrows say what comes next, and the state is
saved after each step, so that a crash or a question to a person is no problem.

Run: python examples/30_agent_graph.py
"""
import json

END, PAUSE = "end", "pause"


def classify(state):                       # a model would do this
    return {"kind": "refund" if "money back" in state["message"] else "question"}


def answer(state):
    return {"reply": "Our opening hours are on the website."}


def check_order(state):
    return {"amount": 250}


def ask_person(state):
    return {} if "approved" in state else {"waiting_for": "approval"}


def refund(state):
    return {"reply": f"Refunded ${state['amount']}." if state["approved"] else "Sorry, not possible."}


NODES = {"classify": classify, "answer": answer, "check_order": check_order,
         "ask_person": ask_person, "refund": refund}
EDGES = {
    "classify": lambda s: "check_order" if s["kind"] == "refund" else "answer",
    "check_order": lambda s: "ask_person",
    "ask_person": lambda s: "refund" if "approved" in s else PAUSE,
    "refund": lambda s: END,
    "answer": lambda s: END,
}


def run(saved):
    """Continue from a saved state. Returns the new saved state, as text."""
    data = json.loads(saved)
    while data["next"] not in (END, PAUSE):
        name = data["next"]
        data["state"].update(NODES[name](data["state"]))
        data["next"] = EDGES[name](data["state"])
        data["done"].append(name)
        saved = json.dumps(data)           # a real one writes this to a database
    return saved


def start(message):
    return json.dumps({"next": "classify", "done": [], "state": {"message": message}})


def show(title, saved):
    data = json.loads(saved)
    print(f"{title}\n  steps: {' > '.join(data['done'])}\n  next: {data['next']}"
          f"\n  reply: {data['state'].get('reply')}")


def main():
    show("A question", run(start("When do you open?")))
    saved = run(start("I want my money back"))
    show("\nA refund, which has to wait for a person", saved)

    data = json.loads(saved)               # days later, perhaps on another machine
    data["state"]["approved"], data["next"] = True, "ask_person"
    show("\nThe same refund, after the person said yes", run(json.dumps(data)))


if __name__ == "__main__":
    main()
