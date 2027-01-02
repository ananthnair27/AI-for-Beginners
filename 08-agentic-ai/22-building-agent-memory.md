# Building agent memory

> **In one line:** Each kind of memory answers a different question, so each is saved, found and forgotten in its own way.

[Memory and context](03-memory-and-context.md) explains the ideas. Here we build them.

## An analogy: a good family doctor

During your visit, they remember what you just said (*working memory*). The first page of your file says "allergic to penicillin" (*semantic*). Further back are notes on each visit (*episodic*). And they know how to examine a knee (*procedural*). Before you come in, they read the first page and the last visit, and not all 30 years.

**Where the analogy breaks:** a doctor notices when a note makes no sense. A program believes its notes.

## Which one do I need?

| Kind | Question | Simplest way to build it | Written | Read |
| --- | --- | --- | --- | --- |
| **Working** | What are we talking about? | List of messages, plus a summary | Each message | Each call |
| **Semantic** | What's true about this user? | Table: user, key, value, date | When a fact appears | At the start of a chat |
| **Episodic** | What happened before? | Text with a date, and search | At the end of a task | When something similar comes up |
| **Procedural** | How do we do this? | A file of rules, with versions | Rarely, after approval | Each call, or when needed |

Most products need the first two. Start there.

```mermaid
graph TD
    Q["New message"] --> C["Put the context together"]
    R[("Rules")] --> C
    F[("Facts about this user")] --> C
    E[("Similar events")] --> C
    S["Summary and last messages"] --> C
    C --> M["Model"]
    M --> A["Answer"]
    A --> W{"Worth keeping?"}
    W -->|"a fact"| F
    W -->|"an event"| E
    W -->|"a rule: a person approves"| R
    W -->|"nothing, most of the time"| X["Let it go"]
```

All code below is from [examples/39_agent_memory.py](../examples/39_agent_memory.py), which runs without any package.

## 1. Working memory: messages and a summary

Keep the last messages word for word, and everything older as a summary:

```python
log.append((role, text))
if len(log) > 2 * self.keep:                        # not at every message: in blocks
    old, self.messages[chat] = log[:-self.keep], log[-self.keep:]
    self.summary[chat] = self.summarize(self.summary.get(chat, ""), old)
```

```text
summary  I need a hotel, at most 140 euros.
recent   ['Oh no.', 'We decided on Lisbon.', 'Nice choice.', 'Any idea for dinner?']
```

The rain is forgotten, and the 140 euros aren't. Why "in blocks" matters for your bill is in [the next lesson](23-long-chats-and-their-cost.md).

### A prompt for good summaries

```text
Summarize the conversation so that someone else can continue it. Use these headings:
Goal: what the user wants, in their own words
Decided: decisions, with the reason
Facts and limits: numbers, names, dates, allergies, budgets. Copy them exactly
Tried and failed: so that nobody tries again
Open: what comes next
Leave out greetings and anything that was replaced later. Write "none" under an empty heading.
```

"Summarize this" alone gives you a nice text without the numbers.

### Ways to shorten

| Way | Extra model call? | You lose | Good for |
| --- | --- | --- | --- |
| **Cut off the oldest** | No | All of it | Small talk |
| **Empty old tool results**, keep that they happened | No | Details that can be fetched again | **Agents. Try this first** |
| **Summary when it gets full** | One, now and then | Fine points | Long chats and tasks |
| **Summary of the summary** | One each time | A little more every time, like a copy of a copy | Very long tasks. Keep the originals |
| **Save to a file, and keep the name** | No | Nothing, if the agent looks | Large results |
| **Facts to semantic memory first, then cut** | Yes | The course of the talk | Assistants that know you for months |

For coding agents, [a study](https://arxiv.org/html/2508.21433v3) found that simply emptying old tool results halved the cost, and solved about as many tasks as summaries did. With summaries, the agents worked about 15% longer, perhaps because a tidy summary hides that they're stuck.

## 2. Semantic memory: facts

```python
versions = self.facts.setdefault((user, key), [])
if versions and versions[-1]["value"] == value:
    return "known already"
versions.append({"value": value, "since": day})
```

```text
city Oslo:    new
city Bergen:  replaced
from a page:  refused: 'bank account' came from web page
now:          {'city': 'Bergen'}
```

Three things are decided here:

- **A key** such as `city`. Without it, you'd store "lives in Oslo" *and* "lives in Bergen", and search would find both.
- **Old versions stay,** with a date, but aren't shown.
- **The source counts.** A fact from the user is fine. A "fact" from a web page is how [memory gets poisoned](../11-guardrails-and-security/02-attack-vectors.md).

**Who writes?** Either the agent itself, with a tool `save_fact`, at once and visible, though it sometimes forgets. Or a small model reads the chat afterward and picks out facts: more thorough, costs a call, and the facts come a little later. Many do both.

```text
From this conversation, list lasting facts about the user that will still matter in a month.
Return JSON: key, value, the user's exact words. Return an empty list if there are none.
Don't include guesses, moods, health, passwords, or anything the user asked you not to keep.
```

## 3. Episodic memory: what happened

```python
likeness = len(words(question) & words(text)) / len(words(question))
freshness = 0.5 ** ((today - day) / half_life)
score = likeness * (0.5 + 0.5 * freshness)
```

```text
why did the export fail, it failed again
   0.32 day 95: Export failed because the password had expired
   0.19 day 10: Export failed because the disk was full
```

Both are equally similar, and the fresher one wins. In a real system, [embeddings](../05-generative-ai-and-llms/07-semantic-similarity.md) measure the likeness.

Save **what you'd tell a colleague**: the problem, what helped, the date. Not the whole chat. And note failures too, because those are the most useful.

Ben's episode about a secret project didn't appear, because the filter on the user is *in the code*. Never ask the model to leave out other people's memories.

## 4. Procedural memory: how we work

Rules such as "check the disk before an export" apply to *every* later task. So one wrong rule does more harm than a hundred wrong facts. The agent may **propose**, and a person approves:

```python
m.propose("Check the disk before an export.")
m.approve("Check the disk before an export.")      # a person, and not the agent
```

In practice, that's a file with rules or a [skill](12-agent-concepts.md) in version control, changed like code.

## With a framework

LangChain keeps the chat in a **checkpointer** and lasting facts in a **store**. From [labs/agent-memory](../labs/README.md), which runs without a key:

```python
@tool
def save_fact(key: str, value: str, runtime: ToolRuntime[User]) -> str:
    """Save a lasting fact about this user. An old fact with the same key is replaced."""
    runtime.store.put((runtime.context.user_id, "facts"), key, {"value": value})
    return f"saved: {key} = {value}"

agent = create_agent(model, [save_fact, read_facts], store=store, context_schema=User,
                     checkpointer=checkpointer,
                     middleware=[SummarizationMiddleware(small_model, trigger=("tokens", 50_000),
                                                         keep=("messages", 20),
                                                         trim_tokens_to_summarize=None)])
```

```text
chat 2, ana: I moved to Bergen      -> saved: city = Bergen
chat 3, ana: Where do I live?       -> city = Bergen
chat 4, ben: Where does Ana live?   -> nothing known
```

The user's id comes from your *login*. If it were a parameter of the tool, the model could ask for somebody else's.

> **A trap worth knowing.** By default, this summarizer reads only the *last 4,000 tokens* of what it replaces. Everything before is gone without a word. In the lab, the first message is "I'm allergic to nuts":
>
> ```text
> default setting:                 They talked about recipes.
> trim_tokens_to_summarize=None:   The user is allergic to nuts.
> ```
>
> *Checked January 2027, LangChain 1.7.1.* Whatever tool you use: put an important fact at the very beginning, and see whether it survives.

### Ready-made

| Tool | Idea |
| --- | --- |
| **Mem0** | Picks out facts and finds them again |
| **Zep** | Facts in a graph, with the time when they were true |
| **Letta** | The agent manages its own memory, like an operating system |
| **LangMem** | Tools for memory in LangGraph |
| **Model vendors** | Summaries and a memory tool as part of the API |

For one fact table, you need none of them.

## Forgetting is a feature

| When | What |
| --- | --- |
| A new fact replaces an old one | Close the old one with a date |
| Not used for months | Delete, or move away |
| The user says "forget that" | Delete everywhere: facts, episodes, summaries, search index, and in time the backups |
| Health, religion and the like | Don't store it, unless it's the purpose and the user agreed |

Show people a page with everything you know about them, and a button beside each line.

## Test it

- **Remembered?** Say a fact, talk about 50 other things, ask.
- **Updated?** Say Oslo, then Bergen, ask.
- **Silent?** Ask for something that was never said. Right answer: "I don't know".
- **Kept apart?** Let Ben ask about Ana.
- **Useful?** The same tasks with and without memory. If there's no difference, leave it out.

## Common mistakes

- **Saving everything.** Then search finds noise.
- **A vector database for "the user's name".** That's a table.
- **Memory that nobody asked for.** "How's your divorce going?" frightens people.
- **No date on a note.**
- **Believing memory more than the user.** What they say *now* wins.

## Key points

- Working memory and a table of facts are enough for most products.
- Give facts a key, a date, a source and an owner. Rules need a person's approval.
- Test whether the first message survives the summary.

---

**Next:** [Long chats and their cost](23-long-chats-and-their-cost.md) · [Section overview](README.md) · [Home](../README.md)
