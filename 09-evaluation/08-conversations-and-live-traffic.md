# Conversations and live traffic

> **In one line:** Single questions in a test are the easy part. Real users take several turns, change their minds, and never tell you whether the answer helped.

## Why conversations are harder

Researchers compared giving a model the whole task at once with revealing it over several turns. Performance [dropped by 39% on average](https://arxiv.org/abs/2505.06120), for every leading model they tried. The models made an early guess, held on to it, and didn't recover.

So a system that scores 90% on single questions may do much worse in a chat.

## An analogy: a job interview and the first month

A test question is an interview: short, prepared, on good behavior. Live use is the first month at work. You need both, and only the second shows how someone copes with an unclear request on a Friday afternoon.

**Where the analogy breaks:** a new colleague can tell you what went wrong. Your system can't, and users mostly leave without a word.

## What to check in a conversation

| Level | Question | Example failure |
| --- | --- | --- |
| **Turn** | Was this reply fine? | Ignored the question |
| **Memory** | Does it still know what was said? | Asks for the order number twice |
| **Repair** | After a correction, does it change? | Repeats the same answer |
| **Consistency** | Does it contradict itself? | 30 days, then 14 |
| **Scope** | Does it stay on its job after ten turns? | Slowly becomes a general chatbot |
| **Ending** | Did the person get what they came for? | Polite, and useless |

Grade the **whole conversation** first: did it succeed? Only then find the first turn that went wrong.

## Three ways to test conversations

**1. Replay.** Take a real conversation up to turn 6, and let the new version write turn 7. It's cheap and realistic, but only tests one step, because the user's next message was an answer to the *old* reply.

**2. Scripted.** Write fixed messages for the user. Good for regression tests: "on turn 5, change the delivery address".

**3. Simulated users.** An LLM plays the customer, with a goal and a character:

```text
You are Maria. You ordered a lamp 12 days ago, and it hasn't arrived.
You want a refund, and not a new lamp. You don't know your order number until
you are asked for it. You write short messages, and you are annoyed.
Stop when you have a refund or a clear no.
```

```mermaid
graph LR
    S["Simulated user: goal and character"] <-->|"messages"| A["Your agent, in a sandbox"]
    A --> W["Test world: orders, payments"]
    W --> C["Check the final state"]
    S --> T["The whole conversation"]
    A --> T
    T --> J["Judge: was it well handled?"]
```

**Be careful with simulated users.** In a [study with 451 people](https://arxiv.org/html/2603.11245v1), most simulators made agents look better than real people did: up to 78% success against 64%. They were too polite, and wrote too much. Use them to compare versions and to find crashes. Don't quote the score as if customers had produced it.

## Measuring live use

### Signals you get for free

| Signal | May mean | Watch out |
| --- | --- | --- |
| Thumbs up or down | Opinion | Few people click, mostly the unhappy |
| Asks the same thing again | The answer didn't help | Or they're curious |
| Copies the answer, accepts the edit | It was useful | Or they fix it later |
| Edits it heavily | Nearly right | Count how much they change |
| Asks for a human | It failed | Or they never wanted a bot |
| Leaves | Solved, **or** gave up | You can't tell which without asking |
| Writes again within 3 days | Not really solved | The most honest signal in support |

No single signal is trustworthy. Two or three that move together usually are.

### Sampling for review

Score a share of live answers with your [judge](03-llm-as-a-judge.md), and let people read some of them. Take them from two piles:

- **A random sample**, for an honest average.
- **A suspicious sample**: long conversations, thumbs down, low search scores, high cost. This is where new failures are found.

Never mix the two when you calculate the average. The second pile is bad on purpose.

Mask private data *before* anyone, or any judge, reads it.

## A/B tests with AI

Half the users get version A, and half get B. The special points for AI:

- **Split by user, and not by message.** Otherwise one person sees two different personalities.
- **Choose a result that matters:** solved without a second contact, and not "number of messages". More messages can mean more interest, or more trouble.
- **Mind the saved answers.** A cache shared by both groups mixes the results.
- **Decide the length beforehand**, and include at least one full week.
- **Expect it to take many users.** If 60% of problems are solved today, and you want to notice 62%, you need about 9,600 people in each group (16 × 0.6 × 0.4 ÷ 0.02²).

With less traffic, compare in pairs offline, release gradually, and watch for harm.

## Closing the loop

```mermaid
graph LR
    A["Live use"] --> B["Random and suspicious samples"]
    B --> C["People read, and name the failure"]
    C --> D["New test cases"]
    D --> E["Fix, and test offline"]
    E --> F["Release to a few"]
    F --> A
```

A good habit is one hour a week in which the team reads 20 conversations together. It's the cheapest quality tool there is, and people stop arguing about opinions once they've read the same twenty.

## Key points

- Test whole conversations, and not only single answers.
- Simulated users are useful, and too kind.
- Sample live traffic twice: at random for the average, and by suspicion for the discoveries.

---

**Next:** [A full evaluation, start to finish](09-a-full-evaluation.md) · [Section overview](README.md) · [Home](../README.md)
