# Six more designs, in brief

> **In one line:** Most design questions are one of a few patterns, so learn to see what makes each one *special*.

Use these for practice: take one, work for 40 minutes with [the method](02-a-method-for-ml-system-design.md), and then compare. For each you get the trap, the core, and the follow-up.

```mermaid
graph TD
    A["What's being asked?"] --> B["Choose from many: ranking in stages"]
    A --> C["Find the rare bad one: fraud, harm"]
    A --> D["Create or answer: LLM, RAG, agent"]
    A --> E["Run it for others: platform"]
    B --> B1["Feed, ads, places, notifications"]
    C --> C1["Labels are late, the enemy adapts"]
    D --> D1["Sources, safety, cost"]
    E --> E1["Sharing, limits, failures"]
```

## 1. Find harmful posts

**What's special:** harm is rare, its kinds differ, and mistakes hurt in both directions.

- **Task:** one chance for each kind of harm (violence, scams, self-harm...), in text, image and their *combination*. A harmless picture with a harmless sentence can be cruel together.
- **Labels:** trained people with written rules. Measure how often two of them agree. User reports are noisy, and sometimes an attack themselves.
- **Design:** known bad images by fingerprint, then a small model on everything, a large one for uncertain cases, then people. Order the queue by *chance × number of viewers*.
- **Actions in steps:** remove, show to fewer, add a warning, ask a person.
- **Metric:** share of *views* of harmful posts, and not share of posts. And the rate of successful appeals.
- **Follow-up:** "A new kind appears today." Rules and examples in an LLM prompt within hours, collect labels, and train the small model within days.

## 2. Detect card fraud

**What's special:** 1 in 1,000, the truth comes after weeks, and the enemy learns.

- **Time:** 50 to 100 ms, while the card is in the machine.
- **Features:** compared with the person's habits, such as amount against their normal one, distance from the last purchase, number in the last 10 minutes. The fresh ones come from a stream.
- **Model:** boosted trees are hard to beat. Then a graph of cards, devices and addresses, because fraud comes in groups.
- **Cost:** a missed fraud costs the amount. A wrongly blocked customer costs trust. So the limit depends on the *amount*, and there's a middle way: ask for a confirmation.
- **Trap:** blocked payments never get a label. Let a small random share through, and learn from it.
- **Metric:** money saved at a fixed rate of wrongly blocked customers. Never accuracy: "all fine" is 99.9% right.

## 3. Predict ad clicks

**What's special:** the predicted chance is multiplied by a price, so it must be *right*, and not only well ordered.

- **Order by** bid × P(click), plus quality. An advertiser pays according to the auction.
- **Calibration** is the key word: if the model says 2% and the truth is 1%, people pay wrong prices.
- **Data:** billions of rows a day, and features with millions of values (ad, page). So embeddings, with *hashing* to limit memory.
- **Fresh:** continuous training. A model one day old loses money measurably.
- **Delay:** purchases come days after the click.
- **Serving:** 10 ms for hundreds of ads. Embedding tables are too large for one machine, so they're spread out.
- **Follow-up:** "Revenue rises, and users leave." Count bad experiences as a cost in the auction.

## 4. An LLM gateway for 500 teams

**What's special:** it's infrastructure. Everybody depends on it, and they all behave differently.

- **Estimate:** 2,000 requests per second, each open for 10 seconds, is 20,000 open connections. The gateway waits nearly all the time, so it needs few processors and many connections.
- **Core:** [the seven steps](../14-mlops-and-the-ai-platform/10-llm-gateway.md). Without state, in three zones, with counters in Redis.
- **Fairness:** limits in *tokens*, and not only in requests. Reserve an estimate before the call, and correct it afterward.
- **Providers fail:** timeouts for the first token, a circuit breaker for each provider and region, fallback to a tested second model.
- **Trap:** retries at three levels multiply. Three each means 27 calls. Retry in *one* place, with a limit for the total.
- **Follow-up:** "Redis is down." Each copy allows a share of the limit from its own memory, and raises an alarm. A short time of slightly wrong limits is better than an outage.

## 5. A training platform for 50 teams

**What's special:** expensive machines, people in a hurry, and jobs that run for weeks.

- **Ask:** how many GPUs, how large is a typical job, and is anyone training from nothing?
- **Core:** [data, scheduler, jobs, checkpoints, tracking, registry](../14-mlops-and-the-ai-platform/02-training-architecture.md).
- **Scheduler:** all or nothing, quotas with borrowing, priorities, and interruption with saved state.
- **Experience:** one command, from a notebook to 64 GPUs. If it's hard, people keep GPUs "just in case".
- **Metric:** *goodput*, waiting time, and share of GPUs that are reserved and idle.
- **Trap:** the average use is 60%, and everyone complains about queues. Look for idle notebooks with a GPU. Free them after an hour.
- **Follow-up:** "A job is slow, and nobody knows why." One slow GPU holds up all. Compare step times by machine, and replace it automatically.

## 6. An agent that fixes bugs

**What's special:** it acts, for a long time, in code that others depend on.

- **Input:** a bug report. **Output:** a pull request, and never a change to the main branch.
- **Loop:** find the place, write a test that fails, repair, run the tests, explain.
- **Where:** a fresh container for each task, without secrets and with a limited network, since the repository's own code is run there.
- **Limits:** steps, money, time. After three failed attempts, stop and report what was found. That's useful too.
- **Evaluate:** old bugs with known repairs and hidden tests. Measure solved tasks, cost for each *solved* one, and whether people accept the pull request.
- **Trap:** it makes the test pass by changing the test. Forbid that in code, and check the difference.
- **Attack:** a bug report from a stranger can contain instructions. It can't reach secrets, so the damage is small.
- **Follow-up:** "10 or 10,000 at once?" A queue, workers, saved state after each step, and limits for each team.

## Only about RAG

Eight more: [four on real platforms](11-four-rag-designs-on-real-platforms.md), and [four with a catch](12-four-rag-designs-with-a-catch.md).

## Make your own

Take an app that you used today, and ask: where's the ML, what's the label, what's wrong with that label, and what happens when it's down? Three of these a week are better than reading thirty.

## Key points

- Find the pattern quickly, then say what's special here.
- For rare events: late labels, costs of both mistakes, and an enemy who adapts.
- For platforms: fairness, limits and failures matter more than models.

---

**Next:** [ML coding](08-ml-coding.md) · [Section overview](README.md) · [Home](../README.md)
