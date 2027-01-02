# From software to a team of agents

> **In one line:** Each stage repairs what the one before couldn't do, and each costs more and needs more control.

One wish, five ways to get it: **"Dinner for six on Saturday. One guest can't eat nuts."**

![A one-page illustration. Software is a vending machine, a chatbot is a cook on the phone, RAG is the same cook with your recipe book, an AI agent is a cook in your kitchen, and a multi-agent system is a kitchen crew. Below, an AI agent is compared to a cook, and agentic AI to the whole restaurant.](../images/from-software-to-agent-teams.png)

*Click the picture to see it in full size. You're welcome to print it.*

## The five stages in words

| Stage | In the kitchen | What's new | What's still missing |
| --- | --- | --- | --- |
| **1. Software** | A vending machine: press B4, get B4 | Quick, cheap, always the same | Can't understand a wish that nobody programmed |
| **2. Chatbot with an LLM** | A well-read cook on the phone, answering from memory | Understands everyday language | Your facts. It may also be wrong, and sound sure |
| **3. RAG + LLM** | The same cook, with your recipe book open | Answers from your documents, and names the page | It only talks |
| **4. AI agent** | A cook who comes to your kitchen | Uses tools, looks at the result, decides what's next | One pair of hands, and long jobs get muddled |
| **5. Multi-agent system** | A crew: head chef, cook, baker, taster | Specialists, parallel work, a second pair of eyes | Costs more, and mistakes can be passed along |

**RAG** is short for *retrieval-augmented generation*: search first, then let the model answer from what was found. [More on RAG](../06-using-llms/03-rag.md).

What changes at each step isn't always the model. The same LLM can sit in stages 2 to 5. What grows is everything *around* it: documents, then tools, then colleagues.

```mermaid
graph TD
    A["Software: fixed rules"] -->|"+ language"| B["Chatbot with an LLM"]
    B -->|"+ your documents"| C["RAG"]
    C -->|"+ tools and a loop"| D["AI agent"]
    D -->|"+ colleagues"| E["Multi-agent system"]
```

**These aren't steps that everybody must climb.** An agent doesn't need RAG, and a good restaurant still has a vending machine in the hall. Ordinary software stays the best choice for anything with clear rules.

## AI agent or agentic AI?

**An AI agent is a cook. Agentic AI is the restaurant.**

| | AI agent | Agentic AI |
| --- | --- | --- |
| **Is** | A thing: one worker | A way of working: the whole operation |
| **Consists of** | A model, tools, memory, a loop | One or more agents, plus goals, shared memory, rules, checks and people |
| **You can say** | "We have three agents" | "Our support works in an agentic way" |
| **In customer support** | Handles one customer's refund | Runs cases from first message to solved, and calls a person when unsure |
| **When it fails** | The dish is bad | Perhaps every cook did well, and the order got lost between them |

A restaurant with a single cook is still a restaurant. So agentic AI doesn't require many agents, and **it isn't the same as multi-agent**. Multi-agent only says how *many* cooks there are.

People use both terms loosely, and some use them for the same thing. In a meeting or an interview, say in one sentence what you mean by them.

**Where the analogy breaks:** a cook knows that nuts can kill, and feels responsible. An agent follows what's in its instructions and its context. If nobody wrote down the allergy, no one in the whole kitchen will worry about it. And cooks learn on the job, while a model usually doesn't.

## Which stage do I need?

| Your task | Stage |
| --- | --- |
| The rules are clear, such as calculating tax | 1 |
| Writing, summarizing, ideas | 2 |
| Questions about your own documents | 3 |
| Several steps that depend on what's found on the way | 4 |
| So large or varied that one agent loses track, and you've *measured* that | 5 |

You don't need a restaurant to make toast. Start low, and climb only when the stage below fails.

Five questions and ten worked cases: [Workflow, agent or agentic AI?](../08-agentic-ai/29-workflow-agent-or-agentic-ai.md)

## Key points

- Language, then documents, then tools, then colleagues: that's what each stage adds.
- An agent is a thing. Agentic is a way of working.
- Use the simplest stage that does the job.

---

**Next:** [The AI stack, layer by layer](10-the-ai-stack.md) · [Section overview](README.md) · [Home](../README.md)
