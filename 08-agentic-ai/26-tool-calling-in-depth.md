# Tool calling in depth

> **In one line:** Decide when the model may, must or mustn't call a tool, let independent calls run together, and write errors that say what to do next.

[Tools and MCP](02-tools-and-mcp.md) explains what a tool is. This is about the details that make the difference in practice.

## An analogy: ordering at the counter

"Would you like anything?" You *may* order. "One drink minimum": you *must*. "The kitchen is closed": you *can't*. And if the soup is out, a good waiter doesn't say "Error 86". They say "The soup is out, but we have a stew."

**Where the analogy breaks:** a guest who wants nothing says so. A model that *must* order will order something.

## May, must, mustn't

This setting is called **tool choice**:

| Setting | OpenAI | Claude | Gemini | Use it for |
| --- | --- | --- | --- | --- |
| **May** (normal) | `auto` | `auto` | `auto` | Conversations, agents |
| **Must use one, whichever** | `required` | `any` | `any` | A step that never ends in plain text |
| **Must use this one** | name of the function | `tool` and a name | `any`, with only that one allowed | Extracting data in a fixed form |
| **Mustn't** | `none` | `none` | `none` | The final summary |

*From the documentation of [OpenAI](https://developers.openai.com/api/docs/guides/function-calling), [Claude](https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use) and [Gemini](https://ai.google.dev/gemini-api/docs/function-calling). Checked January 2027.*

Three traps:

- **"Must" in a loop never ends.** After the first call, go back to "may".
- **"Must" produces inventions.** If the order number is missing, the model makes one up. Offer a way out, such as a tool `ask_user`, or allow `null`.
- **Not every model can do it.** Some newer ones refuse a forced call, and with others, forcing switches off the thinking before the call.

## Several at once

**Parallel tool calls:** "Is it raining in Oslo, Bergen, Paris and Rome?" The model can ask for four calls in *one* answer. From [examples/43_tool_calls.py](../examples/43_tool_calls.py):

```text
Four cities, one after the other (0.8 s)
Four cities at once (0.2 s)
```

It also saves three rounds through the model, and that's the larger part.

```mermaid
graph TD
    M["Model asks for several calls"] --> Q{"Do all of them only read?"}
    Q -->|"yes"| P["Run them together"]
    Q -->|"no"| S["One after the other. Stop at the first failure"]
    P --> R["One answer for each call, all in one message"]
    S --> R
    R --> M
```

- **Every call gets an answer,** also the failed and the skipped ones. Otherwise, many APIs refuse the next request.
- **Match by ID,** and not by order.
- **All results in one message.** With Claude, for example, sending them one by one [teaches the model](https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use) to stop asking for several.
- **Writing isn't for parallel.** Two calls that change the same order get in each other's way.
- **Limit it.** Forty calls at once will overrun somebody's service.
- You can also **switch it off,** if each step depends on the one before.

## Errors that help

An error is a *prompt*. The model reads it, and decides what to do:

```text
c4 get_weather  not_found: No city 'Atlantis'. Ask the user which city they mean.
c1 book         conflict: The price is now 89 euros. Show it to the user again.
c2 send_mail    skipped: Not carried out, because book failed before.
```

Say the kind, what happened, and whether trying again makes sense:

```json
{"kind": "conflict", "message": "The price is now 89 euros. Show it to the user again.", "retry": false}
```

| Kind | Example | Who does what |
| --- | --- | --- |
| **Temporary** | Service busy | The *program* tries again, with pauses. The model needn't know |
| **Wrong input** | Date in the wrong form | The model corrects it. Show a right example |
| **Not found** | No such order | The model searches, or asks the user |
| **Not allowed** | No right to refund | Stop, and hand over to a person. Don't look for a way around |
| **Conflict** | The price has changed | Back to the user |
| **Unknown outcome** | Timeout while paying | **Check first** whether it happened, and only then repeat |

**An empty list isn't an error.** "No orders in May" is an answer. "The database didn't respond" is something else, and if both look like `[]`, the model tells the customer that there are no orders.

Never return secrets, whole error logs or internal addresses. Mark errors with the field that your API has for it, such as `is_error`.

**Repeating safely:** give each writing call a key of its own, so that the second attempt doesn't pay twice. See [surviving failures](../12-sre-for-ai/03-surviving-failures.md).

## Schemas for input

[Structured output](../06-using-llms/09-structured-output.md) applies here as well:

- **Switch on strict checking,** if your provider has it. Then the form is right. Whether the *value* is, your code checks.
- **Lists of choices** instead of free text: `"unit": ["celsius", "fahrenheit"]`.
- **Explain the format** in the description: "date as 2027-01-31".
- **Make wrong calls impossible.** `start` and `end` as two fields that can contradict each other are worse than `start` and `days`.
- **Don't ask for what the program knows.** The user's ID comes from the login, and never from the model.

**Tools as a form:** if you only want data in a fixed shape, you can define a tool `save_invoice`, force it, and never run anything. It was *the* way before structured output existed, and is still useful where that's missing.

## Too many tools

Each description is sent with every call, and similar tools get mixed up. OpenAI suggests [fewer than 20](https://developers.openai.com/api/docs/guides/function-calling) at the start of a turn, as a soft rule.

| Way out | How |
| --- | --- |
| **Combine** | `find_order(by, value)` instead of four search tools |
| **Show only what fits** | By role, page or step. But changing the list can break the [cache](23-long-chats-and-their-cost.md). Some APIs let you *allow* only some of them instead |
| **Search for tools** | The model sees one tool, "find tools", and loads the rest when needed |
| **Helpers** | Each with its own few tools |
| **Code** | The model writes a short program that calls ten tools, and returns only the result. Needs a sandbox |

## Measure it

- The right tool? The right values? Called when not needed, or not called when needed?
- Errors by tool and kind. Many "wrong input" errors mean a bad *description*.
- Rounds per task, and how many calls ran together
- Tokens per result. The tool with the longest results is your first repair

## Key points

- "May" is the normal case. If you force a call, leave a way out.
- Reading in parallel, writing in order, and an answer for every call.
- Errors tell the model what to do next. Keep "nothing found" and "it broke" apart.

---

**Next:** [Agents by role: router, planner, executor and the rest](27-agents-by-role.md) · [Section overview](README.md) · [Home](../README.md)
