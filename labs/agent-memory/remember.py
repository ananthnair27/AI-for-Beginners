"""Agent memory with LangChain: a summary of a long chat, and facts that outlive it.

No API key: scripted models play the assistant and the one that writes summaries.

Run: python remember.py
"""
from langchain.agents import create_agent
from langchain.agents.middleware import SummarizationMiddleware
from langchain.tools import ToolRuntime, tool
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
from langchain_core.messages import AIMessage
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.store.memory import InMemoryStore
from dataclasses import dataclass


class Scripted(GenericFakeChatModel):
    def bind_tools(self, tools, **kwargs):
        return self


@dataclass
class User:
    user_id: str                          # set by your login, and never by the model


@tool
def save_fact(key: str, value: str, runtime: ToolRuntime[User]) -> str:
    """Save a lasting fact about this user. An old fact with the same key is replaced."""
    runtime.store.put((runtime.context.user_id, "facts"), key, {"value": value})
    return f"saved: {key} = {value}"


@tool
def read_facts(runtime: ToolRuntime[User]) -> str:
    """Read what is known about this user."""
    found = runtime.store.search((runtime.context.user_id, "facts"))
    return ", ".join(f"{f.key} = {f.value['value']}" for f in found) or "nothing known"


def call(name, **args):
    return AIMessage("", tool_calls=[{"name": name, "args": args, "id": name}])


def facts_across_chats():
    store = InMemoryStore()               # in real life, a database
    script = iter([call("save_fact", key="city", value="Oslo"), AIMessage("Noted."),
                   call("save_fact", key="city", value="Bergen"), AIMessage("Updated."),
                   call("read_facts"), AIMessage("done"), call("read_facts"), AIMessage("done")])
    agent = create_agent(Scripted(messages=script), [save_fact, read_facts], store=store,
                         context_schema=User, checkpointer=InMemorySaver())
    for chat, user, text in [("1", "ana", "I live in Oslo"), ("2", "ana", "I moved to Bergen"),
                             ("3", "ana", "Where do I live?"), ("4", "ben", "Where does Ana live?")]:
        result = agent.invoke({"messages": [("user", text)]}, {"configurable": {"thread_id": chat}},
                              context=User(user))
        print(f"  chat {chat}, {user}: {text:<22} -> {result['messages'][-2].content}")


def summary(trim):
    """One long chat. The very first message holds the most important rule."""
    read = []

    def write_summary(text):              # stands in for a small model
        read.append("allergic to nuts" in str(text))
        return "The user is allergic to nuts." if read[-1] else "They talked about recipes."

    settings = {} if trim == "default" else {"trim_tokens_to_summarize": trim}
    middleware = SummarizationMiddleware(Scripted(messages=iter([])), trigger=("tokens", 8000),
                                         keep=("messages", 4), summarizer=write_summary, **settings)
    agent = create_agent(Scripted(messages=iter([AIMessage("Here you go.")])), [], middleware=[middleware])
    history = [("user", "I'm allergic to nuts. Never forget that."), ("assistant", "Understood.")]
    for i in range(20):
        history += [("user", f"Recipe {i}, please. " + "More details. " * 60),
                    ("assistant", f"Recipe {i}: " + "stir and wait. " * 60)]
    result = agent.invoke({"messages": history + [("user", "And a cake?")]})["messages"]
    print(f"  {len(history) + 1} messages became {len(result)}, and the summary says:")
    print("   ", result[0].content.splitlines()[-1])


if __name__ == "__main__":
    print("Facts that outlive a chat, kept apart for each user:")
    facts_across_chats()
    print("\nA summary with the default setting:")
    summary("default")
    print("\nThe same with trim_tokens_to_summarize=None:")
    summary(None)
