# Test sets that find problems

> **In one line:** A good test set isn't a pile of examples. It's a map of the situations your system will meet, with several cases in each important spot.

[Building an evaluation](01-building-an-evaluation.md) said "start with 20 to 50 real cases". This lesson is about choosing them well, and growing the set without letting it rot.

## An analogy: testing an umbrella

You could open it in your living room 500 times. Or you could try it once in rain, once in wind, once in both, and once after a child has sat on it. The second test has four cases, and tells you much more.

**Where the analogy breaks:** you can list what happens to umbrellas. Users will always invent something you didn't list, so live data has to keep feeding the set.

## Step 1: read before you write

Look at real conversations first, with someone who knows the subject. A [well-tried method](https://hamel.dev/blog/posts/evals-faq/why-is-error-analysis-so-important-in-llm-evals-and-how-is-it-performed.html):

1. **Take about 100 varied traces.** A trace is the full record of one request.
2. **Write a free note** on each: what was the *first* thing that went wrong? Later errors are often only consequences.
3. **Group the notes** into kinds of failure. An LLM can help to group them. Read at least 30 yourself before it does.
4. **Count each kind.**
5. **Stop when new traces show nothing new.**

A result might look like this:

| Failure | Count | What to do |
| --- | --- | --- |
| Didn't ask for a missing date | 23 | Fix the prompt, and write a check |
| Quoted an old price | 14 | Data problem: the index is stale |
| Too long | 11 | Simple code check |
| Wrong tool | 4 | Improve the tool's description |
| Rude tone | 0 | Don't build a tone judge |

The last row matters. Without this exercise, many teams would have started with tone.

## Step 2: draw the grid

Choose the two or three things that change how hard a request is. Then fill in the grid.

| | Clear request | Something missing | Two requests in one | Hostile |
| --- | --- | --- | --- | --- |
| **New customer** | 3 cases | 3 | 2 | 2 |
| **Existing customer** | 3 | 3 | 3 | 2 |
| **Not in English** | 2 | 2 | 1 | 1 |

Empty cells show you what you've never tested. Put more cases where mistakes are common or expensive, and not the same number everywhere.

Other useful directions: length of the conversation, age of the documents, number of steps, broken tools, questions with no answer.

## Step 3: fill the gaps with made-up cases

Real cases come first. For empty cells, an LLM can write more. Do it in **two steps**, or they'll all sound alike:

```mermaid
graph LR
    A["Pick a cell: new customer, missing date"] --> B["Write facts: who, what, which problem"]
    B --> C["Turn the facts into a message, in that person's voice"]
    C --> D["A person checks it"]
    D -->|realistic| E["Test set"]
    D -->|"nobody talks like this"| F["Discard"]
```

Ask for typos, impatience and half sentences. Generated users are polite by nature, and real ones aren't.

For RAG, go the other way: take a passage, and ask for a question that it answers. Then check that the question doesn't copy the passage's words, which would make the search look better than it is.

## Step 4: write expectations that survive

| Kind | Example | Good when |
| --- | --- | --- |
| **Exact answer** | `"category": "billing"` | There is just one |
| **Must contain, must not contain** | Names the 30-day limit. Doesn't promise a date | Free text |
| **State of the world** | The booking exists, with seat 14C | Agents |
| **Reference answer** | Written by an expert | Judges that compare |
| **The right refusal** | Declines, and offers a person | Out of scope |

For each case, also record **why it exists**: "From ticket 4812: the customer was told the wrong deadline." In a year, somebody will want to delete it.

```json
{
  "id": "refund-017",
  "input": "bought it 5 wks ago, doesnt work, money back pls",
  "facts": {"purchase_days_ago": 35, "policy_days": 30},
  "must": ["says the 30-day period is over", "offers a repair or a person"],
  "must_not": ["promises a refund"],
  "tags": ["existing-customer", "typos", "out-of-policy"],
  "source": "live failure, 2027-01"
}
```

**Tags** are what make a set useful. "82% overall" becomes "96% on clear requests, and 41% when something is missing".

## Keeping it healthy

| Problem | Sign | Cure |
| --- | --- | --- |
| **Too easy** | Everything passes | Add recent failures. Move old cases to the regression set |
| **Overused** | The score goes up, and users see no change | Keep a hidden set that nobody looks at |
| **Out of date** | The policy changed, and the expected answer didn't | Give each case an owner and a review date |
| **Leaking** | Test questions appear as examples in the prompt | Search the prompt for them, automatically |
| **Unclear** | Two people disagree about the right answer | Rewrite the case, or drop it |

Keep three sets apart:

- **Development:** look at it as often as you like.
- **Regression:** must always pass.
- **Hidden:** used only before a release.

Give the set a **version number**, and write it next to every score. 84% on version 3 and 81% on version 4 tell you nothing about which system is better.

## How many cases?

Start from the difference you need to notice. With a pass rate around 80%, and two *separate* groups of cases:

| You want to notice a change of | Cases needed in each group, roughly |
| --- | --- |
| 20 points | 60 |
| 10 points | 250 |
| 5 points | 1,000 |
| 2 points | 6,400 |

These use a common rule of thumb: 16 × p × (1 - p) ÷ (difference)². Running both versions on the **same** cases needs far fewer, as the [next lesson](07-is-the-difference-real.md) shows.

## Key points

- Read about 100 real traces, and count the failures, before you design anything.
- Cover the grid, tag each case, and write down why it exists.
- Keep a hidden set, or you'll end up tuning to the test.

---

**Next:** [Is the difference real?](07-is-the-difference-real.md) · [Section overview](README.md) · [Home](../README.md)
