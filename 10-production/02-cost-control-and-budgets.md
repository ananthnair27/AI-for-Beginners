# Cost control and budgets

> **In one line:** An alert tells you that money was spent. A budget in code stops it being spent, and an agent needs both.

The [last lesson](01-speed-and-cost.md) showed how to make each request cheaper. This one is about never being surprised by the total.

## An analogy: a teenager's phone

- **An alert** is a text message from the phone company: "You have used $400." Useful, and too late.
- **A budget** is a prepaid card. When it's empty, the calls stop.

**Where the analogy breaks:** a phone call cut off halfway is merely annoying. An agent cut off halfway may leave work half done, so it has to stop *cleanly*.

## Why agents need this more than chatbots

A chatbot makes one call per question. An agent decides for itself how many calls to make, and each call reads the whole history again. From [`12_agent_budget.py`](../examples/12_agent_budget.py), with invented prices:

```text
case                         steps     cost   ending
healthy, no budget               8    $0.32   finished
healthy, $0.50 budget            8    $0.27   finished
stuck in a loop, no budget     200  $123.30   still looping when the demo ended
stuck in a loop, $0.50          27    $0.50   stopped by the budget
```

The task is the same. One stuck loop cost as much as almost 400 healthy tasks. And look at how cost grows with steps:

```text
   5 steps: $0.16
  10 steps: $0.46
  20 steps: $1.53
  40 steps: $5.46
```

Eight times the steps, and 34 times the cost.

## Know your costs

The model is only one part of the bill:

| Cost | Easy to forget |
| --- | --- |
| **Input tokens** | Tool descriptions and history, sent again at every step |
| **Output tokens** | Hidden *thinking* tokens from reasoning models usually count as output |
| **Tools** | Web searches, paid APIs, sandbox time |
| **Search and storage** | Vector databases billed by the hour |
| **Long chats, and shortening them** | The whole history is sent again each time, and [a summary is another call](../08-agentic-ai/23-long-chats-and-their-cost.md) |
| **Guardrails** | Each check with a model is another call, with its own rules and input. For agents, at every step |
| **Evaluation** | LLM judges also cost money |
| **Failures and retries** | You pay for those too |
| **People** | Reviewing, correcting, maintaining |

### The number that matters

```text
cost per successful task = total cost ÷ tasks that really succeeded
```

Model A costs $0.05 a try and succeeds 50% of the time: **$0.10** per success. Model B costs $0.08 and succeeds 95% of the time: about **$0.084**. The "expensive" one is cheaper, before you even count the trouble caused by failures.

Then compare with the value. An agent that costs $2 and saves an hour is cheap. One that costs $0.02 and saves nothing isn't.

### The calls that protect you

A bot answers 1,000 messages for $21.60. Around each answer stand four checks: attack, topic, harm, and "is this backed by the documents?". From [examples/37_guardrail_cost.py](../examples/37_guardrail_cost.py), with invented prices:

| The checks | Per 1,000 messages | On top of the answer |
| --- | --- | --- |
| The same large model, reading everything and explaining itself | $46.20 | **214%** |
| A small model | $3.85 | 18% |
| It also reads only what it needs, and says one word | $1.62 | 8% |
| A guard model takes over the three simple checks | $1.25 | 6% |

So carelessly built checks cost *twice as much as the answers*. And an agent with 12 steps and two checks at each makes 24 extra calls per task.

Give guardrail calls their own label in your traces, count them in the limit per task, and never switch them off to save money when the budget runs out. Stop the answer instead. [What guardrails cost](../11-guardrails-and-security/09-what-guardrails-cost.md) has the prices of cloud services, and seven ways to pay less.

## Making a budget

1. **Measure** 30 to 50 typical tasks. Note the average and the expensive end (P95).
2. **Multiply** by the expected number of tasks, and add room for growth and testing.
3. **Set a cap per task** a little above the expensive end, such as 2 to 3 times P95.
4. **Divide the total** by team, feature and customer, so that every dollar has an owner.
5. **Compare each month**, and ask about the surprises.

For example, if the average task is $0.30 and you expect 10,000 a month, the plan is $3,000, plus perhaps 30% room, so $3,900. If P95 is $0.70, a cap per task of around $2 stops runaways and leaves normal work alone.

## Limits at every level

| Level | Example limit | Stops |
| --- | --- | --- |
| **One call** | Maximum output tokens | An endless answer |
| **One task** | 25 steps, $2, 10 minutes | A loop |
| **One user** | $5 a day | Abuse, or one enthusiastic person |
| **One feature or team** | $1,000 a month | A bad release |
| **The whole account** | A spending limit at the provider | Everything else, including a stolen key |

The limit per **task** is the one people miss. A monthly limit still lets one stuck agent eat the whole month by Tuesday.

### How to enforce it

```mermaid
graph TD
    A["Agent wants to call the model"] --> B{"Would this call pass the cap?"}
    B -->|"No, plenty left"| C["Make the call, record the cost"]
    B -->|"Getting close"| D["Steer: smaller model, shorter context, wrap up"]
    B -->|"Yes"| E["Stop: save the work, tell the user, alert the team"]
    D --> C
```

- **Check before the call**, using the most it could cost. Checking afterwards is always one call late.
- **Steer first, stop second.** The healthy task above became cheaper, because it moved to a smaller model at half its budget. Test that quality survives the switch.
- **Share one count.** If an agent starts three helpers, all of them must draw from the same budget. Otherwise a $2 limit quietly becomes $8. Microsoft engineers [describe this very bug](https://commandline.microsoft.com/tokenops-real-time-run-scoped-cost-control-ai-agents/).
- **Detect loops.** The same tool with the same inputs three times in a row means it's stuck.
- **Don't let the model enforce it.** "Please don't spend more than $2" is a wish. Put the limit in code.

### Where to put it

- **In the agent's loop:** knows about the task. This is where the cap per task goes.
- **In a gateway**, one door for all model calls: knows about users, teams and keys. [LiteLLM](https://github.com/BerriAI/litellm) is an open-source example, and cloud providers and API gateways offer their own.
- **At the provider:** the last line of defense. Check whether the setting really blocks calls or only sends an email.

## Watch it

Add the task, user, feature and model to every [trace](03-monitoring-and-tracing.md). Then you can answer: which feature costs the most? Which tasks are the top 1%? Did Tuesday's release change the cost per task?

Alert on a *change in the rate* ("three times the usual spend this hour"), and not only on the monthly total.

Managing cloud costs as a team habit is called **FinOps**. Applying it to tokens is the newest part.

## When costs are too high

1. Look at the ten most expensive tasks. Often one bug explains most of it.
2. Shorten what's sent: history, tool results, unused tools.
3. Turn on prompt caching.
4. Send easy work to a smaller model.
5. Lower the thinking effort where it doesn't help.
6. Ask whether an agent is needed. A [fixed workflow](../08-agentic-ai/05-workflows-and-multi-agent.md) is cheaper and steadier.

Run your [evaluation](../09-evaluation/README.md) after each change. Saving money by giving worse answers isn't saving.

## Key points

- Alerts inform, and budgets stop. Enforce them in code, before each call.
- Put a cap on every task, shared by all its helpers.
- Judge by cost per *successful* task.

---

**Next:** [Monitoring and tracing](03-monitoring-and-tracing.md) · [Section overview](README.md) · [Home](../README.md)
