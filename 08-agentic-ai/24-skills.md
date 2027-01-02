# Skills: know-how on demand

> **In one line:** A skill is a folder with instructions for one kind of task, of which the agent sees only the title until the task comes up.

## An analogy: the recipe binder

A restaurant has a binder with 100 recipes. New cooks don't learn it by heart. They know the *table of contents*, and when somebody orders fish soup, they open that page. On the page it says: "For the stock, see the back. Use the scale on the shelf."

**Where the analogy breaks:** a cook remembers the soup after the tenth time. The agent opens the page again every time.

## What's in the folder

```text
release-notes/
  SKILL.md                  required: title, description, instructions
  scripts/group.py          optional: programs to run
  references/breaking.md    optional: to read only in special cases
  assets/template.docx      optional: templates, pictures
```

And the heart of it, from [examples/skills/release-notes](../examples/skills/release-notes/SKILL.md):

```markdown
---
name: release-notes
description: Writes release notes for customers from a list of changes. Use when someone
  asks for release notes, a changelog, or "what's new" for a version.
---

1. Run `python scripts/group.py` with the list of changes.
2. Leave out everything internal.
3. Write one sentence for each change: what the customer can do now. No ticket numbers.
...
```

That's all. No program, no server. Whoever can write a good guide for a new colleague can write a skill.

The [format is open](https://agentskills.io/specification). It began at Anthropic, and many agent products can read it today. So a skill can move from one tool to another, as long as it doesn't depend on that tool's special features.

## Three steps: why it's cheap

```mermaid
graph TD
    A["1. At the start: name and description of every skill, about 100 tokens each"] --> B{"Does one fit the task?"}
    B -->|"no"| C["Nothing more is loaded"]
    B -->|"yes"| D["2. Read the whole SKILL.md, under 5,000 tokens"]
    D --> E{"Special case, or a script?"}
    E -->|"yes"| F["3. Read that file, or run the script"]
    E -->|"no"| G["Do the work"]
    F --> G
```

This is called **progressive disclosure**. [examples/41_skills.py](../examples/41_skills.py) plays it through with two real folders:

```text
1. Always in the context, 73 tokens:
   expense-report
   release-notes

> Write the release notes for version 2.4
2. Loads release-notes, 162 tokens
3. Runs its script. The model sees only the output:
   new: dark mode
   fixed: null check in export job (#812)
   internal: new linter
   new (breaks something): old API removed
4. Something breaks, so it also reads breaking.md, 40 tokens

> What's the capital of Peru?
   no skill fits, so nothing is loaded

With 100 skills of 800 tokens each:
   everything in the prompt: 80,000 tokens in every call
   as skills:                 4,450 tokens, with one of them loaded
```

The *script* is a quiet advantage: its code never enters the context, and it sorts the same way every time. What must be exact belongs in a script. What needs judgment belongs in the text.

## Skill, tool, prompt, memory: which one?

| You want... | Use | Because |
| --- | --- | --- |
| The agent to *be able* to do something new: read the calendar | A [tool or MCP server](02-tools-and-mcp.md) | It needs access |
| The agent to know *how you do it*: our way of writing release notes | **A skill** | It needs a guide |
| Something to hold for *every* task: answer in Spanish | [Project instructions](25-coding-agents.md) | It's always true |
| Something to happen *without fail*: no push to main | [A hook](25-coding-agents.md) or a right | A guide can be ignored |
| Facts that *change*: prices, staff | [RAG](../06-using-llms/03-rag.md) or a tool | Nobody updates a skill daily |
| Things about *this user* | [Memory](22-building-agent-memory.md) | It's personal |
| A side task that fills the context | [A helper](20-deep-agents.md) | It needs its own space |

They work together: the skill says "first get the sales figures with the tool `query_sales`, then...".

## Write a good one

**1. Start from a task that went wrong.** Do it once together with the agent, and note every correction that you make. These corrections *are* the skill.

**2. The description decides everything.** It's the only thing the agent sees beforehand.

| Weak | Good |
| --- | --- |
| "Helps with PDFs" | "Fills in PDF forms and reads tables from PDFs. Use when the user mentions a PDF, a form or a scanned table" |

Say what it does *and when to use it*, with words that people really say.

**3. Write only what the agent doesn't know.** It knows what a PDF is. It doesn't know that your logo goes on the left.

**4. Give reasons.** "No ticket numbers, because customers can't open them" also helps in a case that you didn't think of.

**5. Show one example,** and say when the task is done.

**6. Keep it short.** Under 500 lines. Move special cases into files of their own, and link them directly from `SKILL.md`.

**7. One skill, one job.** "Everything about marketing" never fits quite right.

## Test it

| Question | How |
| --- | --- |
| Is it loaded when it should be? | 10 requests in different words |
| Does it stay away otherwise? | 10 similar requests that it *isn't* for |
| Does it help? | The same 5 tasks with and without it. Compare quality, time and tokens |
| Does it still help? | Again with each new model. Some skills become unnecessary |

If it isn't loaded, change the description. If it's loaded and the result is bad, change the text.

## Skills are software

A skill tells an agent with *your* rights what to do. A [study of 31,132 public skills](https://arxiv.org/html/2601.10338) found weaknesses in 26%, and in 5% patterns that suggest bad intent. Those with scripts were affected about twice as often. So:

- **Read it completely** before you install it, scripts as well. It's short.
- **Look for** web addresses, passwords, encoded text, "don't tell the user".
- **Fix the version.** An update can change everything.
- **Keep the company's skills in one place,** with an owner, reviewed like code.
- **Rights stay outside.** A field such as `allowed-tools` makes things more convenient. It isn't a wall.

## Common mistakes

- **A hundred skills nobody tidies up.** Similar descriptions compete, and the wrong one wins.
- **Copying the manual.** Three pages of background, and the two important lines drown.
- **Rules that must always hold** hidden in a skill that isn't loaded today.
- **Old skills.** The program has changed, and the guide hasn't.

## Key points

- A skill is know-how in a folder: a description that's always there, and instructions that are loaded when needed.
- Tools give access, skills give a method, and hooks and rights enforce.
- Treat skills from strangers like programs from strangers.

---

**Next:** [Coding agents: instructions, hooks and plans](25-coding-agents.md) · [Section overview](README.md) · [Home](../README.md)
