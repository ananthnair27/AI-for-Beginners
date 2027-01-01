# Observability best practices

> **In one line:** Record enough to answer tomorrow's questions, protect what you record, and alert only when a person should act.

## An analogy: a car's dashboard

A car has hundreds of sensors, and the driver sees about six things. The rest is stored for the mechanic. And a red light means *stop now*, and is very rare. A dashboard with 200 lamps, 30 of them always red, would be less safe than none.

**Where the analogy breaks:** the carmaker knew in advance what can fail. With AI, you'll meet failures that nobody has a lamp for, so you also need to look at single requests.

## Twenty rules

### Recording

1. **Start with the questions.** "Can I see why Ana's answer was wrong, an hour later?" Then record what that needs.
2. **Use OpenTelemetry**, and hide its names behind one helper of your own.
3. **One trace for the whole task**, from the click to the last tool, with queues included.
4. **Attach versions to everything:** release, prompt, model, index, rules. Most investigations end with "what changed?"
5. **Write logs as data** (JSON with fields), with the trace ID in each line.
6. **Never let it break the product.** Send in the background. If the collector is down, drop traces, and answer the user.

### Measuring

7. **Measure what users feel:** time to first token, whole time, errors, quality.
8. **Percentiles, not averages.** And the count next to them.
9. **Measure quality live**, on a sample, as its own number. It's the one that most teams lack.
10. **Few label values** in metrics. Details belong in traces.
11. **Show money** by feature and team, next to speed. People fix what they can see.

### Protecting

12. **Mask private data before storing**, in the collector or earlier. Deleting it afterward from three systems is misery.
13. **Limit who can read prompts**, and log who did.
14. **Delete by age:** for example, full text after 30 days, traces after 90, numbers after 13 months.

### Cost

15. **Sample at the end:** keep all errors, slow ones and bad scores, and a small part of the rest.
16. **Watch the cost of watching.** More than about a tenth of the system's own cost deserves a question. Judges that score each answer can cost as much as the answers.

### Alerting

17. **Alert on symptoms**, with an action and a runbook.
18. **Use two levels:** wake somebody, or write a ticket. Nothing in between.
19. **Test the alarm.** Break something on purpose and see whether it rings.
20. **Delete alerts that nobody acts on.** Each false alarm teaches people to ignore the next one.

## What to record for each LLM call

| Always | Often | Only with care |
| --- | --- | --- |
| Model and its version | Temperature and limits | The full prompt |
| Prompt version | Cache hit or not | The answer |
| Tokens in, out and cached | Which documents were found, and their scores | User's ID: use a scrambled one |
| Time to first token, total | Retries, fallback used | Tool inputs and results |
| Why it stopped: done, too long, blocked | Judge's score | |
| Cost, feature, release | Thumbs up or down | |

## Four dashboards, for four kinds of people

| For | Shows |
| --- | --- |
| **On call** | Are users fine? SLOs, errors, times, quality, last releases |
| **Developers** | Times by step, tool failures, worst traces, scores by prompt version |
| **Product** | Use, success rate, topics, thumbs, questions without answers |
| **Money** | Cost by team, feature and model. Cost of one *solved* task |

## The whole stack on your computer

Everything from the last lessons is in [labs/observability](../labs/README.md):

```bash
cd labs/observability
docker compose up --build
```

```mermaid
graph TD
    A["app.py: a pretend assistant"] -->|"traces"| C["collector: masks, samples"]
    C --> J["Jaeger: localhost:16686"]
    P["Prometheus: localhost:9090"] -->|"every 5 seconds"| A
    G["Grafana: localhost:3000"] --> P
    G --> J
```

**Six exercises.** Doing them gives you stories to tell in an interview:

1. In Grafana, compare P50 and P95. In Jaeger, find a slow trace. Which step is to blame?
2. Change the quality in `app.py` from `0.94` to `0.80`, and restart. How long until the alert in Prometheus fires? Why not sooner?
3. Stop the app: `docker compose stop app`. Which alert fires? What do the *other* charts show, and why is that dangerous?
4. Add the user's number as a label to `REQUESTS`, with 10,000 invented users. Watch the number of series: `count({__name__=~"assistant.*"})`. Then remove it.
5. Stop the collector. Does the app keep working? Should it?
6. Jaeger shows far more errors than Grafana's error rate. Why? *(Look at the sampling.)*

## Common mistakes

| Mistake | What it leads to |
| --- | --- |
| "We log everything" | A large bill, private data everywhere, and nobody finds anything |
| Only technical numbers | All green, and the answers are wrong |
| Each team chooses its own tools | No trace across two teams |
| An alert for each metric | People mute the channel |
| Dashboards made by hand | Lost with the next update |
| Starting after the first incident | No data about the first incident |

## How mature are we?

| Level | You can say |
| --- | --- |
| **1** | "Users tell us when it's broken" |
| **2** | "We have logs, and search them" |
| **3** | "An alert tells us before users do, and a trace shows where" |
| **4** | "We see quality and cost for each release" |
| **5** | "Bad answers turn into tests, and the same failure doesn't come twice" |

Most AI teams are at 2. Getting to 3 takes weeks, and not years.

## Key points

- Versions on everything, one trace for the whole task, quality as a number.
- Mask early, sample late, delete on time.
- An alert is a request for action. If there's no action, there's no alert.

---

**Next:** [section 15. Interviews at big tech level](../15-big-tech-interviews/README.md) · [Section overview](README.md) · [Home](../README.md)
