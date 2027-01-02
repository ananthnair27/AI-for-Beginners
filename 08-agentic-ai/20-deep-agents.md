# Deep agents

> **In one line:** A deep agent is an ordinary agent loop with four additions, a plan, a file system, helpers and detailed instructions, so that it can work on one big task for a long time without losing the thread.

## An analogy: a cook and a caterer

A cook makes one dish and keeps everything in their head. A caterer does a wedding for 200. Nobody can keep *that* in their head. So there's a list on the wall, shelves with labels, helpers who each do one thing, and a thick folder on how this company works. The cooking is the same.

**Where the analogy breaks:** a caterer knows when the party is over. A deep agent needs to be told what "finished" means, or it goes on, or stops too early.

## Shallow and deep

| | Shallow agent | Deep agent |
| --- | --- | --- |
| **Task** | "What's the weather in Oslo?" | "Compare our five competitors and write a report" |
| **Steps** | 1 to 15 | 50 to 500 |
| **Memory** | The conversation | Files, and the conversation only for the present |
| **Plan** | In its head | Written down, and changed on the way |
| **Work** | Alone | Hands out parts |
| **Fails by** | Choosing the wrong tool | Losing the goal, or filling up its context |

The term became popular through [an article by LangChain](https://www.langchain.com/blog/deep-agents), which looked at what Claude Code, Deep Research and Manus have in common. It isn't a scientific term. Another word for the same thing is a [harness](06-the-harness.md) for long tasks.

**Don't mix it up** with *deep learning* (networks with many layers) or *Deep Research* (one product that is a deep agent).

## Why a simple loop breaks

After 60 steps, the context is full of old search results. The goal stands at the very top, 150,000 tokens ago. The agent repeats searches, forgets a part of the task, and declares success. More capable models move this point further away, and don't remove it.

## The four additions

```mermaid
graph TD
    G["Goal"] --> L["Agent loop"]
    L <--> P["1. Plan: a to-do list"]
    L <--> F["2. Files: notes, drafts, large results"]
    L --> S1["3. Helper: research A"]
    L --> S2["3. Helper: research B"]
    S1 -->|"short summary"| L
    S2 -->|"short summary"| L
    I["4. Instructions, skills, memory"] --> L
    L --> R["Result"]
```

### 1. A plan

The tool `write_todos` does *nothing* except write down a list. The trick is that writing it puts the goal back at the *end* of the context, where the model pays attention. It also shows people what's going on.

### 2. Files

A search returns 30 pages. Instead of reading all of them into the conversation, the agent saves them, reads the part it needs, and keeps only the file's name. Files are its notebook: large, cheap, and still there when the conversation is shortened.

They don't have to be real files. Often they're entries in a database that look like files to the model.

### 3. Helpers (subagents)

A helper gets one job and an *empty* context. It may read 100,000 tokens, and it returns 200 words. This is the main reason for helpers: **keeping the main context clean**. That they can work at the same time is a bonus.

The price: a helper knows only what you tell it. "Research the second one" is useless to somebody who hasn't seen the list.

### 4. Detailed instructions

The instructions of a good coding agent are many pages long: when to plan, when to ask, how to use each tool, with examples. In addition come **[skills](24-skills.md)**, loaded only if needed, and a memory file with facts about this project.

## Build one

The quickest way is LangChain's [Deep Agents](https://docs.langchain.com/oss/python/deepagents/overview), a library on top of LangGraph. This is the heart of [labs/deep-agent/research.py](../labs/deep-agent/research.py):

```python
agent = create_deep_agent(
    model=main,
    tools=[publish],
    system_prompt="You write short reports for a city. Plan first. Save the report in /report.md.",
    middleware=[TodoListMiddleware()],                                # 1. the plan
    subagents=[{"name": "researcher", "model": helper, "tools": [look_up],        # 3. a helper
                "description": "Finds facts in the city's notes. Returns a short summary.",
                "system_prompt": "Look things up. Answer in at most three sentences."}],
    permissions=[FilesystemPermission(operations=["write"], paths=["/policy/**"], mode="deny")],
    interrupt_on={"publish": True},                                   # ask a person first
    checkpointer=InMemorySaver(),                                     # survive a pause
)
```

Files (2) are built in. The lab runs without a key, because a script plays the model. What it prints, shortened:

```text
plan:   Research (in_progress), Write (pending), Publish (pending)
calls:  task {'subagent_type': 'researcher', 'description': 'Compare cost and use of tram and bus.'}
  gets: Tram: about 4,400 per daily passenger. Bus: 2,400.
plan:   Research (completed), Write (in_progress), Publish (pending)
calls:  write_file {'file_path': '/policy/rules.md', 'content': 'No rules any more!'}
  gets: Error: permission denied for write on /policy/rules.md
calls:  write_file {'file_path': '/report.md', ...}
  gets: Updated file /report.md
calls:  publish {'title': 'Tram or bus?'}

stopped: a person has to approve. The person says yes

  gets: published: Tram or bus?
```

Look at the third line. The helper made several calls, and the main agent sees *one sentence*. And the forbidden file was refused by code, and not by a polite request in the prompt.

> **Two traps in this library.** Everything that no rule forbids is *allowed*, so write your "deny" rules. And these rules don't apply inside a [sandbox or a shell](https://docs.langchain.com/oss/python/deepagents/overview), where a command can change any file it reaches. In the version we used, 0.7, the to-do list has to be switched on, as above. *Checked January 2027.*

### Or without a library

You need about 200 lines around [the agent loop](01-the-agent-loop.md):

1. Three file tools on a dictionary: write, read (with a start and an end), list.
2. A tool that stores the plan, and returns it.
3. A tool `delegate(job)` that calls *your own loop* with an empty history, and returns the last message.
4. If a tool's result is longer than about 2,000 words, save it, and give the model the name and the first lines.
5. If the context is 80% full, replace the old part with a summary that names the goal, the decisions and the files.
6. Limits: steps, money, time, and how deep helpers may start helpers.

Building it once teaches more than any article.

### Other ways

The Claude Agent SDK, the OpenAI Agents SDK and Google ADK offer most of these parts as well. [Agent frameworks](07-agent-frameworks.md) compares them.

## What it costs

Anthropic [reported](https://www.anthropic.com/engineering/multi-agent-research-system) that its agents used about 4 times as many tokens as a chat, and its research system with helpers about **15 times** as many. So the task must be worth it. What helps:

- a smaller model for helpers
- [caching](../10-production/01-speed-and-cost.md), since the beginning of each call is the same
- one [budget](../10-production/02-cost-control-and-budgets.md) for the agent *and* all its helpers
- a plan that a person looks at before the expensive part starts

## Is it the right thing?

| Your task | Use |
| --- | --- |
| One question, a few tools | A simple agent |
| The same steps each time | A [workflow](05-workflows-and-multi-agent.md) |
| A conversation with quick answers | A simple agent. Nobody waits ten minutes in a chat |
| Hours of a person's work: research, moving code to a new version, going through many documents | **A deep agent** |
| The result can't be checked | Nothing with "deep" in it |

## Test it

- **The result:** does a checklist of 10 to 20 points hold? Each one can be checked by a program, a person or [a judge](../09-evaluation/03-llm-as-a-judge.md).
- **Was the plan finished,** or only ticked off?
- **Handovers:** did the helper get what it needed?
- **Cost and steps** per finished task, and how they spread.
- **Resume:** stop it in the middle, and start it again.

## Common mistakes

- **Helpers for everything.** Three helpers for a job with two steps cost three times as much and know less.
- **Helpers that write the same file.** Let them read and report, and let one agent write.
- **No definition of finished.** Write it into the task: "done when all five companies have a price with a source".
- **Trusting the plan.** A tick is the model's opinion.
- **Files from the web are still untrusted.** An [injected instruction](../11-guardrails-and-security/02-attack-vectors.md) now sits in the notebook, and is read again tomorrow.

## Key points

- Deep agents add a plan, files, helpers and good instructions to the same old loop.
- Helpers mainly protect the context of the main agent.
- They're for hours of work, and cost accordingly. Set limits before the first run.

---

**Next:** [Voice agents](21-voice-agents.md) · [Section overview](README.md) · [Home](../README.md)
