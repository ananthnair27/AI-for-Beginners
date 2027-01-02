# Gotchas: MLOps and the AI platform

> **In one line:** Most platforms fail from too much too early, or from one small thing that was calculated in two places.

A *gotcha* is a mistake that is easy to make and hard to see. Each one here has the sign you'd notice, and a way out.

## The one that costs the most: calculated twice, and differently

In training, "average of the last 30 days" was calculated in SQL, at midnight. In the product, a developer wrote it again in another language, up to this second, and with 0 for new customers. Both are reasonable. Together, they make the model worse for everyone, and nothing reports an error.

**Use one piece of code for both,** or save what the live system really used, and train on that. And compare: take 100 live cases, calculate their inputs the training way, and look at the differences. See [What is MLOps?](01-what-is-mlops.md)

## Starting

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **A platform before the first model** | Nine months of Kubernetes, no user | One model by hand, then automate what hurt. [What is MLOps?](01-what-is-mlops.md) |
| **Kubeflow for three people** | Somebody is busy full-time with the platform | Start with a scheduler and MLflow. [Kubeflow: the workshop](05-kubeflow.md) |
| **A notebook as the source of truth** | It only runs in the order that one person knows | Move it into code, and run it from zero. [What is MLOps?](01-what-is-mlops.md) |

## Training

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **"Which data was it?"** | A model can't be repeated | Save data version, code, settings and packages with each run. [MLflow: the lab notebook](04-mlflow.md) |
| **Automatic retraining, automatic release** | A broken day in the data reaches everyone | A gate: better than the current one, on a fixed test. [One model through everything](06-one-model-through-everything.md) |
| **Retraining by the calendar** | Money spent, or too late | Look at quality and drift, and then decide. [What is MLOps?](01-what-is-mlops.md) |
| **A cached step** | The pipeline is quick, and uses last week's data | Put the data's version into the step's input. [Kubeflow: the workshop](05-kubeflow.md) |
| **The best run of 200** | It was luck, again | A last test that the search never saw. [MLflow: the lab notebook](04-mlflow.md) |

## Serving

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **"Production" is moved by hand** | Nobody knows what runs | One name for the version in use, changed by a release. [MLflow: the lab notebook](04-mlflow.md) |
| **Tested without the real format** | The live system sends text, the model wants numbers | Save an example input, and test with it. [MLflow: the lab notebook](04-mlflow.md) |
| **Large batches** | Good for the GPU, slow for people | Limit how long a request waits. [The architecture of inference](03-inference-architecture.md) |
| **Drift alarms for everything** | 40 alarms a day, and none matters | Watch the few inputs that matter, and the result. [One model through everything](06-one-model-through-everything.md) |

## Observability

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **A user ID as a label in Prometheus** | It eats all the memory | Labels with few values. Details belong in traces. [Prometheus and Grafana](08-prometheus-and-grafana.md) |
| **Average of averages on a dashboard** | A nice and wrong line | Add up buckets first, then calculate the percentile. [Prometheus and Grafana](08-prometheus-and-grafana.md) |
| **Traces end at the queue** | Half the story is missing | Pass the trace ID along with the message. [Observability: knowing what's going on](07-observability-foundations.md) |
| **Everything is recorded** | Costly, and full of personal data | Keep errors and slow ones, and a share of the rest. [Observability best practices](12-observability-best-practices.md) |
| **A dashboard for each person** | 60 of them, and nobody looks | One for users, one for causes. [Observability best practices](12-observability-best-practices.md) |

## Gateway

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **The gateway is the only door** | It falls, and everything falls | At least two copies, and a plan without it. [The LLM gateway](10-llm-gateway.md) |
| **It retries, and the apps do too** | See [retries of retries](../10-production/gotchas.md) | Decide who retries. [The LLM gateway](10-llm-gateway.md) |
| **One key for all teams** | Nobody knows who spent it | A key and a budget for each team. [The LLM gateway](10-llm-gateway.md) |
| **Going around it** | One team calls the vendor directly | Make the gateway easier, and block the other way. [The LLM gateway](10-llm-gateway.md) |
| **The guardrail only sees the question** | The answer, or a tool's text, isn't checked | Check each direction, and streaming too. [Responsible AI in the gateway, and NVIDIA NeMo](11-responsible-ai-and-nemo.md) |

## Before you move on, check

- [ ] Training and product calculate inputs with the same code.
- [ ] Any model in use can be built again from what we saved.
- [ ] A release needs to pass a gate.
- [ ] Labels have few values, and traces carry the details.
- [ ] Somebody has tried what happens without the gateway.

Found another one? [Add it](../CONTRIBUTING.md).

---

[All gotchas](../GOTCHAS.md) · [Two viewpoints](two-viewpoints.md) · [Interview questions](interview-questions.md) · [Section overview](README.md) · [Home](../README.md)
