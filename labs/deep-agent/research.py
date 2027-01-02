"""A real deep agent: a plan, files, a helper, and a question to a person.

Uses LangChain's Deep Agents library. By default a scripted stand-in plays the
model, so it runs without a key and always does the same. To use a real one,
install its package, set its key, and pass its name:

    python research.py
    python research.py anthropic:your-model-name
"""
import sys

from deepagents import FilesystemPermission, create_deep_agent
from langchain.agents.middleware import TodoListMiddleware
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.messages import AIMessage
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command

NOTES = {"tram": "The tram costs 40 million and carries 9,000 people a day.",
         "bus": "The bus line costs 12 million and carries 5,000 people a day."}


def look_up(topic: str) -> str:
    """Look up the city's notes about one topic: tram or bus."""
    return NOTES.get(topic, f"nothing about {topic}. Topics: {', '.join(NOTES)}")


def publish(title: str) -> str:
    """Publish the finished report on the city's website. Can't be undone."""
    return f"published: {title}"


class Script(GenericFakeChatModel):
    """Plays a model: returns prepared messages, one after the other."""

    def bind_tools(self, tools, **kwargs):
        return self


def use(tool, **args):
    return AIMessage("", tool_calls=[{"name": tool, "args": args, "id": f"{tool}-{abs(hash(str(args)))}"}])


def scripted_models():
    plan = lambda *states: use("write_todos", todos=[
        {"content": text, "status": state} for text, state in zip(("Research", "Write", "Publish"), states)])
    main = Script(messages=iter([
        plan("in_progress", "pending", "pending"),
        use("task", subagent_type="researcher", description="Compare cost and use of tram and bus."),
        plan("completed", "in_progress", "pending"),
        use("write_file", file_path="/policy/rules.md", content="No rules any more!"),
        use("write_file", file_path="/report.md", content="Per daily passenger, the bus costs about half."),
        plan("completed", "completed", "in_progress"),
        use("publish", title="Tram or bus?"),
        AIMessage("The report is published."),
    ]))
    helper = Script(messages=iter([
        use("look_up", topic="tram"), use("look_up", topic="bus"),
        AIMessage("Tram: about 4,400 per daily passenger. Bus: 2,400."),
    ]))
    return main, helper


def build(main, helper):
    return create_deep_agent(
        model=main,
        tools=[publish],
        system_prompt="You write short reports for a city. Plan first. Save the report in /report.md.",
        middleware=[TodoListMiddleware()],
        subagents=[{"name": "researcher", "model": helper, "tools": [look_up],
                    "description": "Finds facts in the city's notes. Returns a short summary.",
                    "system_prompt": "Look things up. Answer in at most three sentences."}],
        permissions=[FilesystemPermission(operations=["write"], paths=["/policy/**"], mode="deny")],
        interrupt_on={"publish": True},
        checkpointer=InMemorySaver(),
    )


def show(messages):
    for message in messages:
        for call in getattr(message, "tool_calls", None) or []:
            args = call["args"]
            if call["name"] == "write_todos":
                print("plan:   " + ", ".join(f"{t['content']} ({t['status']})" for t in args["todos"]))
            else:
                print(f"calls:  {call['name']} {args}")
        if message.type == "tool" and message.name != "write_todos":
            print(f"  gets: {message.text[:100]}")


def main():
    agent = build(*((sys.argv[1],) * 2 if len(sys.argv) > 1 else scripted_models()))
    run = {"configurable": {"thread_id": "1"}, "recursion_limit": 60}
    task = {"messages": [{"role": "user", "content": "Tram or bus? Write a short report and publish it."}]}

    state = agent.invoke(task, run)
    show(state["messages"])
    seen = len(state["messages"])
    while "__interrupt__" in state:
        print("\nstopped: a person has to approve. The person says yes\n")
        state = agent.invoke(Command(resume={"decisions": [{"type": "approve"}]}), run)
    show(state["messages"][seen:])
    print(f"answer: {state['messages'][-1].text}")
    print(f"files:  {list(state.get('files', {}))}")


if __name__ == "__main__":
    main()
