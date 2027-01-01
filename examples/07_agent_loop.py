"""The agent loop: think, act, observe, repeat.

The "model" here is a scripted stand-in, so this runs offline and always does
the same thing. Everything around it is what a real agent needs: a tool
registry, a loop, a step limit, error handling, and a human approval gate for
the action that cannot be undone.

To make it real, replace scripted_model() with a call to an LLM that supports
tool calling, and pass it the message history and the tool descriptions.

Run: python examples/07_agent_loop.py
"""
CALENDAR = {"Tuesday": ["10:00 Design review"], "Wednesday": []}


def read_calendar(day):
    if day not in CALENDAR:
        raise ValueError(f"unknown day: {day}")
    return CALENDAR[day] or "free all day"


def send_email(to, body):
    return f"sent to {to}"


TOOLS = {"read_calendar": read_calendar, "send_email": send_email}
NEEDS_APPROVAL = {"send_email"}
MAX_STEPS = 6


def scripted_model(history):
    """Pretends to be an LLM: picks the next step from what has happened so far."""
    steps_done = sum(1 for m in history if m["role"] == "tool")
    script = [
        ("I should check Tuesday first.", "read_calendar", {"day": "Tuesday"}),
        ("Tuesday is busy. Try Wednesday.", "read_calendar", {"day": "Wednesday"}),
        ("Wednesday is free. Propose it.", "send_email",
         {"to": "sam@example.com", "body": "Does Wednesday at 10:00 work?"}),
    ]
    if steps_done < len(script):
        thought, tool, args = script[steps_done]
        return {"thought": thought, "tool": tool, "args": args}
    return {"thought": "Everything is done.", "answer": "I proposed Wednesday at 10:00 to Sam."}


def run_tool(name, args, approve):
    if name not in TOOLS:
        return f"error: no tool called {name}"
    if name in NEEDS_APPROVAL and not approve(name, args):
        return "error: a person declined this action"
    try:
        return TOOLS[name](**args)
    except Exception as problem:          # report the failure so the model can adapt
        return f"error: {problem}"


def run_agent(goal, model, approve):
    history = [{"role": "user", "content": goal}]
    for step in range(1, MAX_STEPS + 1):
        decision = model(history)
        print(f"[{step}] think:   {decision['thought']}")
        if "answer" in decision:
            return decision["answer"]
        print(f"    act:     {decision['tool']}({decision['args']})")
        result = run_tool(decision["tool"], decision["args"], approve)
        print(f"    observe: {result}")
        history.append({"role": "assistant", "content": decision})
        history.append({"role": "tool", "content": result})
    return "Stopped: step limit reached."


if __name__ == "__main__":
    def auto_approve(name, args):
        print(f"    (approval requested for {name}: approved for this demo)")
        return True

    print("answer:", run_agent("Find a time to meet Sam this week.", scripted_model, auto_approve))
