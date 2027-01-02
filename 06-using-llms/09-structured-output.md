# Structured output: answers a program can use

> **In one line:** When code reads the answer, ask for fixed fields, have the provider enforce them, and still check whether the values are true.

## An analogy: a form at the doctor's

"Tell us about yourself" on a blank page gives you essays. A form gives you a date of birth in the same box every time. But a form can't stop anyone from writing the *wrong* date of birth.

That's the whole lesson. Structure guarantees the **shape**, and never the **truth**.

**Where the analogy breaks:** people leave a box empty when they don't know. A model that's forced to fill every box will fill it with something. You have to give it a way to say "unknown".

## Three levels

| Level | How | How dependable |
| --- | --- | --- |
| **Ask** | "Reply in JSON with these fields" | Usually works, sometimes adds "Sure! Here is..." |
| **JSON mode** | A setting that ensures valid JSON | Valid, but maybe with other fields |
| **Schema enforced** | You send a schema, and the service holds the model to it | The right shape, with few exceptions |

Use the third where you can.

## How can it be enforced?

[Generation](../05-generative-ai-and-llms/04-how-llms-write-answers.md) picks one token at a time from a list of odds. With **constrained decoding**, software blocks every token that would break the schema:

```mermaid
graph LR
    A["Written so far: 'amount':"] --> B["Odds for the next token"]
    B --> C["Block everything that isn't part of a number"]
    C --> D["Choose from the rest"]
```

After `"amount":`, the model *can't* write "forty". It's like a phone keypad that shows only digits when it asks for a number.

Providers differ in which parts of a schema they enforce. For instance, several [don't enforce limits](https://www.developersdigest.tech/blog/structured-outputs-across-ai-apis-2026) such as "at most 100" or a maximum length. A safe common ground: every field required, unknown values allowed as `null`, no extra fields, and little nesting. *Checked January 2027.*

## Designing a good schema

```json
{
  "type": "object",
  "properties": {
    "evidence": {"type": "string", "description": "The exact words in the message that show the reason"},
    "reason": {"type": "string", "enum": ["broken", "late", "wrong item", "other", "unclear"]},
    "order_id": {"type": ["string", "null"], "description": "Like A-1234. null if it isn't in the message"},
    "needs_person": {"type": "boolean"}
  },
  "required": ["evidence", "reason", "order_id", "needs_person"],
  "additionalProperties": false
}
```

Why it looks like this:

- **Evidence first.** The model writes in order, so whatever comes first can guide what follows. Put the thinking before the verdict.
- **A fixed list** in place of free text. Otherwise you get "broken", "Broken" and "damaged on arrival".
- **A way out:** `"unclear"` and `null`. Without them, you're ordering it to guess.
- **Descriptions** on each field. They're part of your prompt.
- **Few fields.** Fifteen fields at once lower the quality. Split the job.

Don't ask for a "confidence: 0 to 100" and trust it. Such numbers are rarely [calibrated](../02-machine-learning/05-metrics-in-depth.md). Use the evidence field to check.

## Check the values

[`22_structured_output.py`](../examples/22_structured_output.py) checks in three steps, and sends a useful note back when something fails:

```text
try 1: Reply with JSON only, and nothing before or after it.
try 2: amount must be a number above 0, such as 40.
try 3: There is no order A-9999. Copy the ID from the message.
try 4: accepted
{'order_id': 'A-1001', 'reason': 'broken', 'amount': 40}
```

| Step | Question | Who can answer it |
| --- | --- | --- |
| 1 | Is it valid JSON? | Any parser |
| 2 | Does it fit the schema? | A validation library, such as Pydantic or Zod |
| 3 | Is it *true*? | Only your own data and rules |

Enforced schemas make steps 1 and 2 nearly automatic. Step 3 is always yours: the order exists, the date isn't in the past, the sum is right, the quoted evidence really appears in the message.

**Write error messages for the model.** "Invalid input" teaches nothing. "There is no order A-9999. Copy the ID from the message" usually fixes it at the next try. Allow two or three tries, and then hand over to a person.

## When there's no answer at all

Even with an enforced schema, handle these:

- **Cut off.** The answer reached the token limit, and the JSON ends in the middle. Look at the *stop reason* before you parse.
- **Refused.** The model declined for safety reasons, and sends something else.
- **Empty input.** Given an empty message, a model may invent an order. Check the input first.

## Structured output and tool calls

They're the same mechanism. A [tool call](../08-agentic-ai/02-tools-and-mcp.md) is a structured answer that says "please run this function with these values".

| Use | When |
| --- | --- |
| **Structured output** | The answer *is* the result: extracting, classifying, scoring |
| **Tool call** | Something should *happen*, and the model chooses whether and what |

For calls in particular, see [Tool calling in depth](../08-agentic-ai/26-tool-calling-in-depth.md).

## Key points

- Enforce the shape, and then check the truth yourself.
- Evidence first, fixed lists, and always a way to say "unknown".
- Error messages are prompts. Say how to fix it.

---

**Next:** [Building an LLM application](10-building-an-llm-application.md) · [Section overview](README.md) · [Home](../README.md)
