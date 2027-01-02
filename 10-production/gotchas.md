# Gotchas: Running AI for real

> **In one line:** In production, the average is fine, and the trouble sits in the slowest, longest and most expensive few percent.

A *gotcha* is a mistake that is easy to make and hard to see. Each one here has the sign you'd notice, and a way out.

## The one that costs the most: retries of retries

The model is down. The app tries 3 times, the gateway tries 3 times for each of those, and the library inside it 3 times for each of *those*. One click makes **27** calls, to a service that is already struggling. Now imagine a thousand users, who also press "reload".

Retry in **one** place, with growing and slightly random pauses. Cap the share of retries, such as 10% of all calls. And stop trying for a while when everything fails. See [Surviving failures](../12-sre-for-ai/03-surviving-failures.md).

## Speed

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Averages of percentiles** | In our example, 3.2 seconds on the dashboard, 5.7 in reality | Keep the distribution, and calculate the percentile from all requests. [Monitoring and tracing](03-monitoring-and-tracing.md) |
| **Only the total time** | Users complain, and the number is fine | Measure the time to the first word, and the speed after it. [Speed and cost](01-speed-and-cost.md) |
| **Measured with one user** | Slow as soon as ten arrive | Test with real traffic, at the same time. [Speed and cost](01-speed-and-cost.md) |
| **Streaming breaks on the way** | The text arrives in one piece | A proxy collects it. Switch buffering off, and test through the real path. [Speed and cost](01-speed-and-cost.md) |
| **Unsafe text is already on the screen** | The check at the end comes too late | Check in portions, or hold back for risky topics. [Speed and cost](01-speed-and-cost.md) |

## Cost

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **The bill arrives at the end of the month** | A loop ran for two weeks | Count in code, and stop at a limit. [Cost control and budgets](02-cost-control-and-budgets.md) |
| **An alert as a brake** | It was sent on Saturday night | Alerts inform, limits stop. [Cost control and budgets](02-cost-control-and-budgets.md) |
| **Hidden calls** | The answer is cheap, and five helpers around it aren't | Count checks, rewriting, summaries, judges and retries. [Cost control and budgets](02-cost-control-and-budgets.md) |
| **A few users cost most** | The average looks fine | Cost per user and per task. [Cost control and budgets](02-cost-control-and-budgets.md) |
| **Cost per call, and not per success** | The cheap model needs four tries | Divide by solved tasks. [Speed and cost](01-speed-and-cost.md) |
| **A cache that mixes people** | Somebody sees another person's answer | The user or their rights belong in the cache's key. [Speed and cost](01-speed-and-cost.md) |

## Watching

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Status 200, wrong answer** | All green, and users are leaving | Measure quality on a sample, all the time. [Monitoring and tracing](03-monitoring-and-tracing.md) |
| **Only the final answer is logged** | Nobody can say why it happened | Record each step, with an ID for the whole request. [Monitoring and tracing](03-monitoring-and-tracing.md) |
| **Everything is logged** | Passwords and health data in the traces | Mask before saving, and delete after a fixed time. [Monitoring and tracing](03-monitoring-and-tracing.md) |
| **Only errors are kept** | Nothing to compare with | Keep all errors, and a random share of the rest. [Monitoring and tracing](03-monitoring-and-tracing.md) |

## Containers

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **"latest" as a version** | Two machines run different code | Exact versions. [Containers and Kubernetes](04-containers-and-kubernetes.md) |
| **Memory limit too tight** | The container stops without a message | Look for "OOMKilled", and measure with real load. [Containers and Kubernetes](04-containers-and-kubernetes.md) |
| **Ready too early** | The first users get errors, while the model is still loading | A check that says "ready" only when a real answer works. [Containers and Kubernetes](04-containers-and-kubernetes.md) |
| **Stopped in mid-sentence** | Each release cuts off conversations | Take no new requests, finish the old ones, then stop. [Containers and Kubernetes](04-containers-and-kubernetes.md) |
| **Scaling by CPU** | The queue grows, the CPU sleeps | Scale by waiting requests. [Containers and Kubernetes](04-containers-and-kubernetes.md) |

## Before you move on, check

- [ ] Retries happen in one place, and have a cap.
- [ ] A limit in code stops a runaway cost.
- [ ] We measure quality, and not only errors.
- [ ] Percentiles come from all requests.
- [ ] Sensitive text is masked before it's stored.

Found another one? [Add it](../CONTRIBUTING.md).

---

[All gotchas](../GOTCHAS.md) · [Two viewpoints](two-viewpoints.md) · [Interview questions](interview-questions.md) · [Section overview](README.md) · [Home](../README.md)
